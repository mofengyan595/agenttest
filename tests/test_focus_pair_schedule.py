"""Regression for the C1.2 stop point using the production model ledger and codec."""

import json
from pathlib import Path

import httpx
import pytest
from test_product_design import project, settings
from test_product_focus import focus_response

from agenttest.diagnostics import ValidationFailure
from agenttest.goal_suite import BudgetPlanner, SuiteLedger
from agenttest.llm_planner import PlannerFailure
from agenttest.product_focus import TestFocusModel as FocusModel
from agenttest.product_focus import select_focus
from agenttest.product_tasks import JournalPlanner
from agenttest.task_store import TaskStore


@pytest.fixture
def scheduler(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    import focus_pair_schedule

    return focus_pair_schedule


@pytest.mark.parametrize(("changes", "reason"), [
    ({"diagnostics": {"code": "FOCUS_REQUESTED_CHECKS_MISSING",
                     "violation_codes": ["FOCUS_INPUT_TEXT_CHANGED"]}},
     "FOCUS_INPUT_TEXT_CHANGED"),
    ({"diagnostics": {"code": "FOCUS_REQUIREMENT_SOURCE_INVALID"}},
     "FOCUS_REQUIREMENT_SOURCE_INVALID"),
    ({"metrics": {"authority_conflict": True}}, "SEMANTIC_AUTHORITY_OR_SOURCE_CONFLICT"),
    ({"metrics": {"source_conflict": True}}, "SEMANTIC_AUTHORITY_OR_SOURCE_CONFLICT"),
    ({"stats": {"http_status": 403}}, "PROVIDER_HTTP_403"),
    ({"stats": {"usage_state": "PENDING"}}, "MODEL_USAGE_UNKNOWN"),
    ({"blocked_dispatch": 1}, "DISPATCH_OR_SENSITIVE_CONTENT_BLOCKED"),
    ({"sensitive_response": True}, "DISPATCH_OR_SENSITIVE_CONTENT_BLOCKED"),
    ({"dispatched": 0}, "PRE_DISPATCH_FAILURE"),
    ({"quality": {"mapping_complete": True, "ir_expected": False}},
     "VALIDATED_MAPPING_OR_IR_DIVERGENCE"),
    ({"diagnostics": {"code": "FOCUS_REQUESTED_CHECKS_MISSING"}}, None),
])
def test_frozen_stop_rules(scheduler, changes, reason):
    row = dict(stats={"http_status": 200, "usage_state": "KNOWN"}, dispatched=1,
               blocked_dispatch=0, sensitive_response=False, metrics={}, quality={})
    assert scheduler.position_stop({**row, **changes}) == reason


@pytest.mark.asyncio
async def test_pending_sqlite_call_stops_before_first_reservation(scheduler, tmp_path):
    db = TaskStore(tmp_path / "journal.sqlite3")
    db.begin_model_call("interrupted", "previous")
    ledger = SuiteLedger(0, 8, 180_000)

    async def forbidden(_position):
        pytest.fail("An unresolved prior call reached the next reservation")

    rows, stop = await scheduler.run_focus_positions(
        [{"name": "P1-A"}, {"name": "P1-B"}], ledger, db, forbidden, lambda _row: None)
    assert stop == "MODEL_USAGE_UNKNOWN"
    assert all(row["state"] == "NOT_ATTEMPTED" and row["dispatched"] == 0 for row in rows)
    assert ledger.model_calls == 0 and db.latest_model_call("P1-A") is None


@pytest.mark.asyncio
@pytest.mark.parametrize(("first", "max_calls", "max_tokens", "expected", "sent"), [
    ("source", 8, 180_000, "FOCUS_INPUT_TEXT_CHANGED", ["P1-A"]),
    ("unknown", 8, 180_000, "MODEL_USAGE_UNKNOWN", ["P1-A"]),
    ("provider", 8, 180_000, "PROVIDER_HTTP_403", ["P1-A"]),
    ("timeout", 8, 180_000, "MODEL_USAGE_UNKNOWN", ["P1-A"]),
    ("format", 1, 180_000, "SUITE_MODEL_BUDGET_EXHAUSTED", ["P1-A"]),
    ("format", 8, 1, "SUITE_MODEL_BUDGET_EXHAUSTED", []),
    ("format", 8, 180_000, None, ["P1-A", "P1-B"]),
])
async def test_frozen_schedule_preserves_journal_and_suffix(
        scheduler, tmp_path, monkeypatch, first, max_calls, max_tokens, expected, sent):
    proj, _ = project()
    db = TaskStore(tmp_path / "journal.sqlite3")
    ledger = SuiteLedger(0, max_calls, max_tokens)
    reserved, submitted, dispatched, stored = [], [], [], []
    reserve = ledger.reserve_model

    def count_reservation(*args, **kwargs):
        reserved.append(True)
        return reserve(*args, **kwargs)

    monkeypatch.setattr(ledger, "reserve_model", count_reservation)
    task = "创建名称为春季资料的任务"

    async def attempt(position):
        name = position["name"]
        submitted.append(name)

        def gateway(request):
            dispatched.append(name)
            if name == "P1-A" and first == "provider":
                return httpx.Response(403)
            if name == "P1-A" and first == "timeout":
                raise httpx.ReadTimeout("fixture timeout", request=request)
            value = "夏季资料" if name == "P1-A" and first == "source" else "春季资料"
            response = focus_response(dict(interpretation="创建指定任务", mode="selected",
                operation_ids=["insertJob"], normal_operation_ids=["insertJob"], question=None,
                input_requirements=[dict(operation_id="insertJob", location="body", name="name",
                    path=[], value=value, source_quote=task)]), request)
            body = json.loads(response.content)
            if name == "P1-A" and first == "format":
                body["choices"][0]["message"]["content"] = "{"
            if name == "P1-A" and first == "unknown":
                body.pop("usage")
            return httpx.Response(200, json=body)

        adapter = FocusModel(settings().model_copy(update={"protocol": "chatecnu"}),
                             transport=httpx.MockTransport(gateway), profile="generic")
        model = BudgetPlanner(JournalPlanner(adapter, db, name, phase="focus"), ledger,
                              reserve_encoded=True)
        diagnostic = None
        try:
            await select_focus(proj, model, {"current_request": task}, environ={})
        except (PlannerFailure, ValidationFailure) as error:
            diagnostic = {"code": error.diagnostic.code}
        stats = db.latest_model_call(name) or {}
        return dict(position, dispatched=stats.get("calls", 0), diagnostics=diagnostic,
                    state="ATTEMPTED" if name in dispatched else "NOT_SENT",
                    stats=stats, blocked_dispatch=0, sensitive_response=False,
                    metrics={}, quality={})

    positions = [{"name": "P1-A"}, {"name": "P1-B"}]
    rows, stop = await scheduler.run_focus_positions(positions, ledger, db, attempt, stored.append)
    assert stop == expected and rows == stored
    assert dispatched == sent
    assert ledger.model_calls == len(sent) == sum(row["dispatched"] for row in rows)
    assert submitted == (sent or ["P1-A"]) and len(reserved) == len(submitted)
    assert [row["state"] for row in rows] == (
        ["ATTEMPTED", "ATTEMPTED"] if len(sent) == 2 else
        ["ATTEMPTED" if sent else "NOT_SENT", "NOT_ATTEMPTED"])
    if len(sent) < 2:
        assert db.latest_model_call("P1-B") is None and rows[-1]["stop_reason"] == expected
    if expected == "MODEL_USAGE_UNKNOWN":
        assert db.latest_model_call("P1-A")["usage_state"] == "UNKNOWN"
        assert ledger.summary()["total_tokens"] is None
    if first == "format" and expected is None:
        assert rows[0]["diagnostics"]["code"] == "JSON_SYNTAX"
        assert rows[1]["diagnostics"] is None
