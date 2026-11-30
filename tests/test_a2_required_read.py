"""Compare explicit required reads through the native graph and trusted product tool."""

import json

import httpx
import pytest
from test_a1_tool_context import CONTRACTS, make_scope
from test_product_agent import requires_deep_agents

from agenttest.deep_harness.loop import REQUIRED_READ_SOURCE
from agenttest.llm_planner import ModelSettings
from agenttest.planning_ir import build_planning_ir
from agenttest.product_agent import run_agent
from agenttest.product_durability import PAUSED, ProductDurability
from agenttest.product_tasks import ProductTasks, resolve_task_execution
from agenttest.report import ModelCallStats
from agenttest.request_requirements import request_atoms
from agenttest.step_recovery import EVIDENCE, tool_attempts
from agenttest.task_completion import evaluate


def configure_task(scope, operations, *, disposition="required"):
    """Freeze the explicit original request and use the real Planning IR builder."""
    group, = scope.summary["groups"]
    group.update(primary=operations, operations=operations)
    scope.summary["focus"]["mode"] = "selected"
    scope.text = "，".join(f"验证 {op}" for op in operations)
    atoms = request_atoms(scope.text)
    requirements = [dict(source_id=atom["source_id"], source_quote=atom["text"],
                         disposition=disposition, actions=[dict(operation_id=op, role=None)])
                    for atom, op in zip(atoms, operations, strict=True)]
    scope.planning_ir = build_planning_ir(
        requirements, atoms,
        operations=[dict(id=op.operation_id, method=op.method, path=op.path)
                    for op in scope.project.contract.operations],
        policies=[policy.model_dump() for policy in scope.project.registry.definitions()],
        read_operations=set(operations))


async def read_task(tmp_path, name, *, runtime=run_agent, case="single"):
    statuses = {path: status for path, _, status in CONTRACTS[name][1]}
    operations = [op for _, op, _ in CONTRACTS[name][1]]
    selected = operations if case == "multiple" else operations[-1:]
    dispatched, payloads = [], []

    def target(request):
        assert request.method == "GET" and request.url.host == "127.0.0.1"
        dispatched.append(request.url.path)
        status = 418 if case == "assertion_failure" else statuses[request.url.path]
        return httpx.Response(status, json={"fixture": True} if status != 204 else None)

    scope = make_scope(tmp_path, name, target, max_requests=0 if case == "budget" else 6)
    configure_task(scope, selected, disposition="needs_review" if case == "optional" else
                   "required")
    if case in {"optional", "open_input"}:
        scope.summary["groups"][0]["supported"] = False
    if case == "open_input":
        scope.summary["pending_input_questions"] = [{"operation_id": selected[0]}]
    if case == "none":
        scope.summary["inventory"]["operations"][-1]["state"] = "NEEDS_INPUT"
    if case == "approval":
        scope.svc.environ["AGENTTEST_HITL"] = "1"
    if case == "write_enabled":
        scope.project.target.allow_mutations = True
    if case == "stale":
        def expire():
            scope.summary["inventory"]["operations"][-1]["state"] = "NEEDS_INPUT"

        scope.guard = expire
    if case == "stale_before_tool":
        usage_blocked = scope.svc.db.model_usage_blocked

        def expire_after_admission():
            scope.summary["inventory"]["operations"][-1]["state"] = "NEEDS_INPUT"
            return usage_blocked()

        scope.svc.db.model_usage_blocked = expire_after_admission
    if case == "unknown":
        scope.svc.db.begin_model_call("historical", scope.task_id)
        scope.svc.db.finish_model_call("historical", ModelCallStats(calls=1))

    def scripted(request):
        body = json.loads(request.content)
        payloads.append(body)
        replies = [(row["tool_call_id"], json.loads(row["content"]))
                   for row in body["messages"] if row["role"] == "tool"]
        selected_tool = None
        if not replies:
            selected_tool = ("get_test_scope", {})
        elif replies[-1][0] == "scope":
            candidates = replies[-1][1]["candidates"]
            if candidates and case not in {"optional", "open_input"}:
                selected_tool = ("run_open_obligation",
                                 {"candidate_id": candidates[0]["id"]})
        elif case == "multiple" and len(dispatched) == 1:
            selected_tool = next((row["tool"], row["arguments"])
                                 for row in replies[-1][1]["next_actions"]
                                 if row["tool"] == "run_open_obligation")
        elif case == "duplicate" and len(replies) == 1:
            selected_tool = ("run_open_obligation",
                             {"candidate_id": replies[-1][1]["candidate_id"]})
        usage = dict(prompt_tokens=31, completion_tokens=9, total_tokens=40)
        if not selected_tool:
            choice = dict(finish_reason="stop", message={"content": "已核对执行证据。"})
        else:
            tool, args = selected_tool
            choice = dict(finish_reason="tool_calls", message=dict(content=None, tool_calls=[
                dict(id="scope" if tool == "get_test_scope" else f"action-{len(payloads)}",
                     type="function", function=dict(name=tool, arguments=json.dumps(args)))]))
        return httpx.Response(200, json=dict(usage=usage, choices=[choice]))

    settings = ModelSettings(model="a2-fixture", base_url="https://unit.invalid/v1",
        api_key="offline-fixture-credential", max_input_tokens=60_000,
        max_output_tokens=512, max_total_tokens=70_000)
    async def invoke(execution=None):
        return await runtime(scope, ProductTasks(scope.svc), settings,
                             enable_skills=case == "skills",
                             obligations={}, max_model_calls=8, execution=execution,
                             transport=httpx.MockTransport(scripted))

    if case == "durable":
        svc = scope.svc
        scope.owner = "operator"
        scope.active_seconds = lambda: 0.0
        scope.executable_checks = []
        scope.state["runtime_limits"] = {"max_model_calls": 8}
        svc.project = lambda _identifier: scope.project
        svc.private_input_guard = lambda _value: False
        svc.environ.update(AGENTTEST_DURABLE_TARGET_EPOCH="fixture",
                           AGENTTEST_DURABLE_PAUSE_AFTER_TOOLS="1")
        row, _ = svc.db.create(scope.task_id, scope.owner, "submission", name,
                               scope.project.identity(), "test", "RUNNING", scope.summary)
        scope.durability = ProductDurability(svc, row, scope.owner)
        execution = resolve_task_execution(scope.project, scope.summary, scope.ledger)
        paused = await invoke(execution)
        assert paused.stop_reason == PAUSED and paused.checkpoint_id, paused.error
        assert len(dispatched) == 1 and not payloads
        before = svc.db.durable_state(scope.task_id, scope.owner)
        assert before["phase"] == "TOOL_DONE"
        receipts = tool_attempts(svc.db, scope.task_id, before["state"]["tool_key"])
        assert [row["phase"] for row in receipts] == [EVIDENCE]
        run_id, = [item["run_id"] for item in scope.summary["cases"]]
        scope.durability.publish("AGENT", summary=scope.summary,
            checkpoint_id=paused.checkpoint_id, state=before["state"])
        svc.db.interrupt_unfinished()
        row = svc.db.get(scope.task_id, scope.owner)
        scope.recovery = await ProductDurability(svc, row, scope.owner).load()
        row = svc.db.transition(scope.task_id, scope.owner, "INTERRUPTED", "RUNNING")
        scope.summary = row["summary"]
        scope.durability = ProductDurability(svc, row, scope.owner)
        del svc.environ["AGENTTEST_DURABLE_PAUSE_AFTER_TOOLS"]
        result = await invoke(execution)
        assert [item["run_id"] for item in scope.summary["cases"]] == [run_id]
        assert tool_attempts(svc.db, scope.task_id, before["state"]["tool_key"]) == receipts
    else:
        result = await invoke()
    return (result, evaluate(scope.project, scope.summary, scope.text), dispatched, payloads)


def choices(result):
    return [row for row in result.transcript if row["kind"] == "TOOL_CALL"]


@requires_deep_agents
@pytest.mark.asyncio
@pytest.mark.parametrize("name", CONTRACTS)
async def test_one_required_read_reuses_the_native_tool_and_completion(tmp_path, name):
    result, verdict, dispatched, payloads = await read_task(tmp_path, name)
    choice, = choices(result)
    assert choice["source"] == REQUIRED_READ_SOURCE and choice["name"] == "run_open_obligation"
    assert len(payloads) == result.model_totals["calls"] == result.session.ledger.model_calls == 1
    assert dispatched == [CONTRACTS[name][1][-1][0]]
    assert verdict["complete"] and verdict["coverage"]["measured"] == 1
    assert result.termination["state"] == "COMPLETE"
    response, = [json.loads(row["content"]) for row in payloads[0]["messages"]
                 if row["role"] == "tool"]
    item, = response["cases"]
    assert response["requests"] == 1 and item["outcome"] == "PASS"
    assert result.session.svc.reports.read(item["run_id"]).outcome.value == "PASS"


@requires_deep_agents
@pytest.mark.asyncio
async def test_required_read_checkpoint_resumes_with_the_same_evidence(tmp_path):
    pytest.importorskip("langgraph.checkpoint.sqlite.aio")
    result, verdict, dispatched, payloads = await read_task(tmp_path, "assets", case="durable")
    assert dispatched == ["/registration/status"] and len(payloads) == 1
    assert result.model_totals["calls"] == result.session.ledger.model_calls == 1
    assert verdict["complete"] and verdict["coverage"]["measured"] == 1


@requires_deep_agents
@pytest.mark.asyncio
@pytest.mark.parametrize(("case", "outcome"), [("skills", "PASS"),
                                              ("assertion_failure", "ASSERTION_FAILED")])
async def test_required_read_retains_skills_and_real_assertion_outcomes(tmp_path, case, outcome):
    result, verdict, dispatched, payloads = await read_task(tmp_path, "assets", case=case)
    choice, = choices(result)
    assert choice["source"] == REQUIRED_READ_SOURCE
    assert len(dispatched) == len(payloads) == verdict["coverage"]["measured"] == 1
    case_row, = result.session.summary["cases"]
    assert case_row["outcome"] == outcome
    assert result.session.svc.reports.read(case_row["run_id"]).outcome.value == outcome
    assert verdict["checks_passed"] is (outcome == "PASS")


@requires_deep_agents
@pytest.mark.asyncio
@pytest.mark.parametrize(("case", "calls"), [
    ("multiple", 2), ("optional", 0), ("open_input", 0), ("none", 0),
    ("budget", 0), ("approval", 1), ("write_enabled", 1), ("unknown", 0),
])
async def test_noneligible_cases_keep_the_original_agent_or_stop(tmp_path, case, calls):
    result, verdict, dispatched, payloads = await read_task(tmp_path, "stations", case=case)
    assert len(dispatched) == result.session.ledger.requests == calls
    assert verdict["coverage"]["measured"] == calls
    if not calls:
        assert not verdict["complete"]
    assert not any(row.get("source") == REQUIRED_READ_SOURCE for row in choices(result))
    if case == "unknown":
        assert not payloads and result.session.svc.db.model_usage_blocked()
    else:
        assert choices(result)[0]["name"] == "get_test_scope"


@requires_deep_agents
@pytest.mark.asyncio
@pytest.mark.parametrize(("case", "calls", "code"), [
    ("stale", 0, "UNKNOWN_CANDIDATE_ID"),
    ("stale_before_tool", 0, "REQUIRED_READ_NO_LONGER_ADMISSIBLE"),
    ("duplicate", 1, "UNKNOWN_CANDIDATE_ID"),
])
async def test_stale_or_repeated_read_does_not_dispatch(tmp_path, case, calls, code):
    result, _, dispatched, payloads = await read_task(tmp_path, "assets", case=case)
    assert len(dispatched) == calls
    assert choices(result)[0]["source"] == REQUIRED_READ_SOURCE
    responses = [json.loads(row["content"]) for row in payloads[-1]["messages"]
                 if row["role"] == "tool"]
    assert responses[-1]["error"]["code"] == code and responses[-1]["requests"] == 0
