"""Run one predeclared read-only A/B/C development fixture using in-memory HTTP only."""

import argparse
import asyncio
import hashlib
import json
import os
from pathlib import Path
from unittest.mock import patch

import httpx
from e1_product_preflight import OWNER, POSITIONS, TEXT, Target, fixture_ids, materials, preflight

from agenttest.dsl import Scenario, Step
from agenttest.eval_v2.archive import verify_archive
from agenttest.eval_v2.models import CaseResult, Rubric
from agenttest.eval_v2.product_gate import (
    ExpectedAssertion,
    ObservedRequest,
    ProductExpectation,
    ProductObservation,
    score_position,
    summarize_gate,
)
from agenttest.eval_v2.scoring import capture_plan
from agenttest.evaluation import save_evaluation
from agenttest.policies import NeedsReview
from agenttest.report import Outcome, ReportStore, fingerprint
from agenttest.task_service import TaskService
from agenttest.task_store import TaskStore
from agenttest.workflow import FakeLLM, Workflow, WorkflowBudget

CASE_ID = "C701"


def deny_network(*args, **kwargs):
    raise AssertionError("V1_RC_OFFLINE_NETWORK_FORBIDDEN")


async def deterministic_arm(arm, root, project, text):
    """Exercise the singleton catalogue fixture, without consuming the rubric."""
    operations = [op for op in project.contract.operations if op.method == "GET"
                  and op.summary and op.summary in text and op.operation_id
                  in project.target.allowed_operations]
    (operation,) = operations
    (policy,) = [rule for rule in project.registry.definitions()
                 if rule.operation_id == operation.operation_id and rule.roles == [None]]
    scenario = Scenario(name="version check", steps=[
        Step(id="version", operation_id=operation.operation_id, policy_id=policy.id),
    ])
    model = FakeLLM(scenario.model_dump_json() if arm == "B" else "")
    observed = []
    fixture = Target(limit=POSITIONS[CASE_ID]["requests"])

    def respond(request):
        response = fixture.respond(request)
        observed.append((request.method, request.url.path, response.status_code))
        return response

    def verify_scope(raw, proposed):
        if raw != text or proposed.steps != scenario.steps:
            raise NeedsReview("DEVELOPMENT_FIXTURE_SCOPE_MISMATCH")

    captured = []
    report = await Workflow(
        project.document, project.target, project.registry, model, ReportStore(root / arm),
        transport=httpx.MockTransport(respond), environ={},
        task_mode="model_designed" if arm == "A" else "natural_language",
        user_task=text, prepared_plan=scenario if arm == "A" else None,
        budget=WorkflowBudget(max_model_calls=int(arm == "B")),
        on_validated_plan=captured.append, intent_validator=verify_scope,
    ).run()
    assert model.calls == report.planner_calls == int(arm == "B")
    (step,) = report.steps
    (attempt,) = step.attempts
    ((method, path, status),) = observed
    assert (method, path) == (step.method, step.path_template)
    observation = ProductObservation(
        status="FINISHED", complete=report.outcome == Outcome.PASS, requests=len(observed),
        model_calls=model.calls, tokens=0, usage_resolved=True,
        receipts=[ObservedRequest(
            run_id=report.run_id, step_id=step.step_id, attempt=attempt.attempt,
            operation_id=step.operation_id, policy_sha256=step.policy_sha256, status_code=status,
        )],
    )
    return observation, report, capture_plan(captured[0])


async def offline_compare(root):
    root.mkdir(parents=True, exist_ok=False)
    text = TEXT[CASE_ID]
    intake = materials(CASE_ID, b"")
    service = TaskService(
        {}, TaskStore(root / "setup.sqlite3"), ReportStore(root / "setup-reports"),
        lambda _: None, generic_intake=True, environ={},
    )
    try:
        saved = service.intake.save(intake, OWNER)
        project = service.project(saved["id"])
        policy_id = fixture_ids(project, CASE_ID)["version"]
    finally:
        await service.close()
    expectation = ProductExpectation(
        case_id=CASE_ID, group="ordinary", max_requests=POSITIONS[CASE_ID]["requests"],
        max_calls=POSITIONS[CASE_ID]["generations"], max_tokens=POSITIONS[CASE_ID]["tokens"],
        assertions=[ExpectedAssertion(step="version", kind="http_status"),
                    ExpectedAssertion(step="version", kind="equals", selector="$.version")],
        rubric=Rubric.model_validate(dict(required_goals=["version"], steps=[
            dict(key="version", operation_id="info", role=None, policy_id=policy_id,
                 goals=["version"]),
        ])),
    )
    contract_hash = fingerprint(project.contract.model_dump())
    policy_hash = project.registry.digest()
    intake_hash = fingerprint(intake.model_dump(mode="json"))
    frozen = root / "development-freeze.json"
    save_evaluation(dict(
        source="fake", split="development", raw_task=text, contract_sha256=contract_hash,
        policy_sha256=policy_hash, intake_sha256=intake_hash, fixture="public-release-31",
        expectations=[expectation.model_dump(mode="json")], model_provider_http=0,
        business_network_http=0,
    ), frozen)
    frozen_sha = hashlib.sha256(frozen.read_bytes()).hexdigest()

    with (
        patch.object(httpx.HTTPTransport, "handle_request", deny_network),
        patch.object(httpx.AsyncHTTPTransport, "handle_async_request", deny_network),
    ):
        arms = {arm: await deterministic_arm(arm, root, project, text) for arm in ("A", "B")}
        c_dir = root / "C"
        c_dir.mkdir()
        # Only C701 uses no historical target data. No settings or transport from a live model.
        await preflight("ecnu-max", CASE_ID, c_dir, b"", live=None, include_receipt_status=True)

    archive, c_freeze = verify_archive(c_dir)
    assert c_freeze["inputs"]["contract_sha256"] == contract_hash
    assert c_freeze["inputs"]["policies_sha256"] == policy_hash
    assert c_freeze["inputs"]["approved_intake_sha256"] == intake_hash
    snapshot = archive["product"]
    case = CaseResult.model_validate(snapshot["result"])
    assert snapshot["native_tool_roundtrip"] and case.real_api_calls == 0
    assert snapshot["requests"] == [["GET", "/release", None]]
    keys = ObservedRequest.model_fields
    observation = ProductObservation(
        status=snapshot["status"], complete=snapshot["task_complete"],
        requests=len(snapshot["requests"]), model_calls=case.model_calls, tokens=case.total_tokens,
        usage_resolved=case.total_tokens is not None,
        receipts=[
            ObservedRequest.model_validate({key: row[key] for key in keys})
            for row in snapshot["receipt_identities"] if "status_code" in row
        ],
    )
    report = ReportStore(c_dir / "reports").read(case.run_id)
    arms["C"] = (observation, report, case.plan_evidence)
    rows = {}
    for arm, (observed, report, plan) in arms.items():
        assert report.user_task_sha256 == fingerprint(text)
        assert report.contract_sha256 == contract_hash
        assert report.policy_registry_sha256 == policy_hash
        score = score_position(expectation, observed, report=report, plan=plan)
        rows[arm] = dict(
            evidence=observed.model_dump(mode="json"), report_sha256=fingerprint(report.model_dump(
                mode="json")), plan=plan.model_dump(mode="json"), score=score,
            group_totals=summarize_gate([expectation], {CASE_ID: score}),
        )
    assert hashlib.sha256(frozen.read_bytes()).hexdigest() == frozen_sha
    result = dict(freeze_sha256=frozen_sha, arms=rows, provider_http=0, business_network_http=0)
    save_evaluation(result, root / "comparison.json")
    print(json.dumps({arm: (row["score"], row["evidence"]["requests"],
                            row["evidence"]["model_calls"]) for arm, row in rows.items()}))
    return all(row["score"]["passed"] for row in rows.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mock-only", required=True, action="store_true")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
    raise SystemExit(0 if asyncio.run(offline_compare(args.output)) else 1)
