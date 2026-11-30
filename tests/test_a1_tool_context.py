"""Exercise model-facing receipts through the real Deep Agents graph and MockTransport."""

import json
from types import SimpleNamespace

import httpx
import pytest
from test_product_agent import requires_deep_agents
from test_product_supervisor import obligation_summary

from agenttest.contracts import load_openapi
from agenttest.generic_intake import GenericSetup, analyze_contract, build_generic_project
from agenttest.goal_suite import BudgetTransport, SuiteLedger
from agenttest.llm_planner import ModelSettings
from agenttest.product_agent import MAX_RESULT_BYTES, AgentSession, build_tools, run_agent
from agenttest.product_tasks import ProductTasks
from agenttest.report import ReportStore
from agenttest.task_completion import evaluate
from agenttest.task_store import TaskStore

CONTRACTS = {
    "stations": ("3.0.3", (("/stations", "listStations", 200),
                           ("/measurements", "listMeasurements", 200))),
    "assets": ("3.1.0", (("/assets", "listAssets", 200),
                        ("/registration/status", "registrationStatus", 204))),
}


def make_scope(tmp_path, name, target, *, max_requests=6):
    version, routes = CONTRACTS[name]
    document = json.dumps(dict(openapi=version, info=dict(title=name, version="1"), paths={
        path: {"get": {"operationId": op, "responses": {str(status): {"description": "ok"}}}}
        for path, op, status in routes}))
    contract = load_openapi(document)
    setup = GenericSetup.model_validate(dict(base_url="http://127.0.0.1:18998",
        isolated_confirmed=True,
        operations=[dict(operation_id=row["operation_id"], alias=row["alias"],
                         statuses=row["statuses"]) for row in analyze_contract(contract)]))
    project = build_generic_project(name, document, contract, setup)
    ops = [op for _, op, _ in routes]
    summary = obligation_summary(*ops)
    summary.update(design_records=[], focus={"mode": "all_ready"})
    svc = SimpleNamespace(reports=ReportStore(tmp_path / "reports"), environ={},
                          db=TaskStore(tmp_path / "tasks.sqlite3"))
    ledger = SuiteLedger(max_requests, 12, 120_000)
    return SimpleNamespace(project=project, summary=summary, ledger=ledger, svc=svc,
        text="验证两个已批准的查询接口。", state={}, task_id="a" * 32, max_seconds=0,
        guard=lambda: None, checkpoint=lambda: None,
        transport=BudgetTransport(httpx.MockTransport(target), ledger))


async def run_context_case(tmp_path, name, *, runtime=run_agent, fail_last=False):
    """The same scripted decision follows the receipt, using the legacy read when required."""
    path_status = {path: status for path, _, status in CONTRACTS[name][1]}
    dispatched, model_requests = [], []

    def target(request):
        assert request.method == "GET" and request.url.host == "127.0.0.1"
        status = path_status[request.url.path]
        dispatched.append(request.url.path)
        if fail_last and len(dispatched) == 2:
            status = 503
        return httpx.Response(status, json={"result": "fixture"} if status != 204 else None)

    def scripted(request):
        wire = json.loads(request.content)
        model_requests.append(wire)
        results = {row["tool_call_id"]: json.loads(row["content"])
                   for row in wire["messages"] if row["role"] == "tool"}
        if "scope" not in results:
            name_, call, args = "get_test_scope", "scope", {}
        elif "first" not in results:
            step = results["scope"]["candidates"][0]["next_step"]
            name_, call, args = step["tool"], "first", step["arguments"]
        elif "second" not in results:
            if "next_actions" in results["first"]:
                step = next(row for row in results["first"]["next_actions"]
                            if row["tool"] == "run_open_obligation")
                name_, call, args = step["tool"], "second", step["arguments"]
            elif "after-first" not in results:
                step = results["first"]["next_step"]
                name_, call, args = step["tool"], "after-first", step["arguments"]
            else:
                candidate, = results["after-first"]["candidates"]
                name_, call, args = "run_open_obligation", "second", {"candidate_id": candidate}
        elif "next_actions" not in results["second"] and "after-second" not in results:
            step = results["second"]["next_step"]
            name_, call, args = step["tool"], "after-second", step["arguments"]
        else:
            name_ = None
        usage = dict(prompt_tokens=50, completion_tokens=10, total_tokens=60)
        if name_ is None:
            return httpx.Response(200, json=dict(usage=usage, choices=[
                dict(finish_reason="stop", message=dict(content="已完成本轮观测。"))]))
        return httpx.Response(200, json=dict(usage=usage, choices=[
            dict(finish_reason="tool_calls", message=dict(content=None, tool_calls=[
                dict(id=call, type="function",
                     function=dict(name=name_, arguments=json.dumps(args)))]))]))

    scope = make_scope(tmp_path, name, target)
    settings = ModelSettings(model="a1-script", base_url="https://unit.invalid/v1",
        api_key="offline-fixture-credential", max_input_tokens=60_000,
        max_output_tokens=512, max_total_tokens=70_000)
    result = await runtime(scope, ProductTasks(scope.svc), settings, enable_skills=False,
                           max_model_calls=8, obligations={},
                           transport=httpx.MockTransport(scripted))
    results = {row["tool_call_id"]: json.loads(row["content"])
               for row in model_requests[-1]["messages"] if row["role"] == "tool"}
    verdict = evaluate(scope.project, scope.summary, scope.text)
    return result, results, verdict, dispatched, model_requests


@requires_deep_agents
@pytest.mark.asyncio
@pytest.mark.parametrize("name", CONTRACTS)
async def test_action_receipt_avoids_coverage_round_trips_on_two_contracts(tmp_path, name):
    result, replies, verdict, dispatched, wire = await run_context_case(tmp_path, name)
    assert list(replies) == ["scope", "first", "second"]
    assert len(dispatched) == len(set(dispatched)) == verdict["coverage"]["measured"] == 2
    assert verdict["coverage"]["obligations"] == 2 and result.stop_reason == "ANSWER"
    assert len(wire) == result.model_totals["calls"] == 4
    assert result.session.ledger.requests == 2
    for key in ("first", "second"):
        reply = replies[key]
        assert reply["action_state"] == "DISPATCHED" and reply["requests"] == 1
        run_id = reply["cases"][0]["run_id"]
        assert result.session.svc.reports.read(run_id).outcome.value == "PASS"
    assert not replies["second"]["next_actions"]
    assert result.termination["state"] == "COMPLETE"


@requires_deep_agents
@pytest.mark.asyncio
async def test_assertion_failure_and_budget_refusal_remain_distinct(tmp_path):
    _, replies, verdict, dispatched, _ = await run_context_case(
        tmp_path / "fail", "assets", fail_last=True)
    failure = replies["second"]
    assert len(dispatched) == 2 and verdict["coverage"]["measured"] == 2
    assert failure["action_state"] == "ASSERTION_FAILED" and failure["executed"]
    assert failure["cases"][0]["failed"][0]["actual"] == 503

    scope = make_scope(tmp_path / "budget", "stations", lambda _: pytest.fail("dispatched"),
                       max_requests=0)
    session = AgentSession(scope, ProductTasks(scope.svc))
    tools = {tool.name: tool for tool in build_tools(session)}
    scope_reply = json.loads(await tools["get_test_scope"].ainvoke({}))
    assert not scope_reply["candidates"]
    rejected = json.loads(await tools["run_open_obligation"].ainvoke(
        {"candidate_id": "probe:web_rule_1"}))
    assert rejected["action_state"] == "ADMISSION_REJECTED"
    assert rejected["error"]["code"] == "REQUEST_BUDGET_EXHAUSTED"
    assert not rejected["next_actions"] and rejected["requests"] == 0


@requires_deep_agents
@pytest.mark.asyncio
async def test_scope_pages_have_distinct_refresh_pointers(tmp_path):
    scope = make_scope(tmp_path, "stations", lambda _: pytest.fail("dispatched"))
    group, = scope.summary["groups"]
    scope.summary["groups"] = [dict(group, id=f"group_{i}") for i in range(8)]
    tools = {tool.name: tool for tool in build_tools(AgentSession(scope, ProductTasks(scope.svc)))}
    tool = tools["get_test_scope"]
    first = json.loads(await tool.ainvoke({}))
    assert first["groups_total"] == 8
    step = first["next_step"]
    raw = await tool.ainvoke(step["arguments"])
    second = json.loads(raw)
    assert len(raw.encode()) <= MAX_RESULT_BYTES
    assert [row["group_id"] for row in second["groups"]] == ["group_6", "group_7"]
    assert second["next_step"] is None
    pointer = json.loads(await tool.ainvoke(step["arguments"]))
    refresh = pointer["next_step"]["arguments"]
    assert refresh == {"refresh": True, "offset": 6}
    assert json.loads(await tool.ainvoke(refresh))["groups"] == second["groups"]


@requires_deep_agents
@pytest.mark.asyncio
async def test_catalog_filter_keeps_approval_and_refresh_identity(tmp_path):
    scope = make_scope(tmp_path, "assets", lambda _: pytest.fail("dispatched"))
    tools = {tool.name: tool for tool in build_tools(AgentSession(scope, ProductTasks(scope.svc)))}
    arg = {"operation_id": "listAssets"}
    for name in ("get_contract", "get_approved_policies"):
        full = json.loads(await tools[name].ainvoke({}))
        filtered = json.loads(await tools[name].ainvoke(arg))
        key = "operations" if name == "get_contract" else "policies"
        assert len(full[key]) == 2
        row, = filtered[key]
        assert row["operation_id"] == "listAssets"
        assert row.get("approved") is True if name == "get_contract" else row["statuses"] == [200]
        assert "target_origin" not in filtered
        pointer = json.loads(await tools[name].ainvoke(arg))
        assert pointer["next_step"]["arguments"] == {**arg, "refresh": True}
