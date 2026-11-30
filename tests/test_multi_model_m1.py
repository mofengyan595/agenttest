"""Keyless wire and semantic checks for the frozen multi-model comparison."""

import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import httpx
import pytest
from jsonschema import Draft202012Validator
from test_focus_takeover import observatory_project as observatory_fixture
from test_focus_takeover import product_policies, scope_reply
from test_product_agent import requires_deep_agents, run_agent, session
from test_product_design import project
from test_product_design import settings as fixture_settings
from test_product_focus import focus_response
from test_product_tasks import response

from agenttest.llm_planner import ModelSettings, OpenAICompatiblePlanner, PlannerFailure
from agenttest.model_timing import ModelResponseWithheld
from agenttest.product_checks import check_index
from agenttest.product_design import TestDesignModel as DesignModel
from agenttest.product_design import propose_design, validate_design_case
from agenttest.product_focus import TestFocusModel as FocusModel
from agenttest.product_focus import select_focus
from agenttest.product_tasks import request_planning_ir
from agenttest.report import ReportStore
from agenttest.request_requirements import request_atoms
from agenttest.task_store import TaskStore

FIXTURES = Path(__file__).with_name("fixtures")
FROZEN = json.loads((FIXTURES / "multi-model-m1.json").read_bytes())
POSITIONS = {item["id"]: item for item in FROZEN["schedule"]}
PROTOCOLS = ["chatecnu", "openai_compatible"]


def arrays(value):
    if isinstance(value, dict):
        if value.get("type") == "array":
            yield value
        for child in value.values():
            yield from arrays(child)
    elif isinstance(value, list):
        for child in value:
            yield from arrays(child)


@pytest.fixture
def observatory():
    source = observatory_fixture.__wrapped__()
    return replace(source, registry=product_policies(source, source.target.business_scenario))


def settings(protocol):
    budget = FROZEN["budget"]
    return fixture_settings().model_copy(update=dict(protocol=protocol,
        timeout=budget["timeout_seconds"], max_input_tokens=budget["max_input_tokens"],
        max_output_tokens=budget["max_output_tokens"],
        max_total_tokens=budget["max_total_tokens_per_model"],
        max_response_bytes=budget["max_response_bytes"]))


def wire_request(request, config, *, structured):
    assert request.url.path == "/v1/chat/completions" and request.method == "POST"
    credential = config.api_key.get_secret_value()
    assert request.headers["Authorization"] == f"Bearer {credential}"
    assert credential.encode() not in request.content
    body = json.loads(request.content)
    assert body["model"] == config.model and not body.get("stream", False)
    if config.protocol == "chatecnu":
        assert body["thinking"] == {"type": "disabled"} and body["temperature"] == 0
        assert "max_completion_tokens" not in body
    else:
        assert "thinking" not in body
    field = ("max_completion_tokens" if structured and config.protocol == "openai_compatible"
             else "max_tokens")
    assert body[field] == config.max_output_tokens
    if structured:
        schema = body["response_format"]["json_schema"]
        assert body["response_format"]["type"] == "json_schema"
        if config.protocol == "openai_compatible":
            assert schema["strict"] is True and body["store"] is False
            root_validator = Draft202012Validator(schema["schema"])
            for node in arrays(schema["schema"]):
                if node.get("maxItems") == 0:
                    assert "items" in node
                    validator = root_validator.evolve(schema=node)
                    assert validator.is_valid([]) and not validator.is_valid(["extra"])
        else:
            assert "strict" not in schema and "store" not in body
    return body


def test_frozen_sample_and_budget():
    for path, digest in FROZEN["fixture_sha256"].items():
        assert sha256((FIXTURES / path).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == digest
    assert list(POSITIONS) == ["F1", "F2", "D1", "T1"]
    assert FROZEN["candidate_switches"] == {"C1.1": False, "C2": False}
    for row in FROZEN["provider_profiles"]:
        assert row["max_generation_calls"] == 3 + row["agent_turn_limit"]
        assert row["max_generation_calls"] <= (5 if row["protocol"] == "chatecnu" else 4)


@pytest.mark.asyncio
@pytest.mark.parametrize("protocol", PROTOCOLS)
@pytest.mark.parametrize("position", ["F1", "F2"])
async def test_focus_schemas_and_semantics(protocol, position, observatory):
    sample = POSITIONS[position]
    oracle = sample["oracle"]
    closed = position == "F1"
    proj = observatory if closed else project()[0]
    env = {role.bearer_env: f"synthetic-identity-{name}"
           for name, role in proj.target.roles.items()}
    config = settings(protocol)
    sent = []

    def mock(request):
        body = wire_request(request, config, structured=True)
        sent.append(body)
        context = json.loads(body["messages"][1]["content"])
        assert "focus_check_protocol" not in context and context["user_task"] == sample["task"]
        if closed:
            selection = scope_reply(context, check_index(proj))
        else:
            envelope = focus_response(dict(interpretation="创建指定名称的任务", mode="selected",
                question=None, operation_ids=["insertJob"], normal_operation_ids=["insertJob"],
                input_requirements=[dict(operation_id="insertJob", location="body", name="name",
                    path=[], value=oracle["name"], source_quote="创建名称为春季资料的任务")]),
                request)
            selection = json.loads(json.loads(envelope.content)["choices"][0]["message"]["content"])
        for bundle in selection["scope"]["operations"].values():
            if bundle is not None:
                bundle.pop("existing_resource")
        Draft202012Validator(body["response_format"]["json_schema"]["schema"]).validate(selection)
        return response(selection)

    model = FocusModel(config, transport=httpx.MockTransport(mock), profile="generic")
    text = sample["task"]
    selected = await select_focus(proj, model, {"current_request": text}, environ=env,
        inventory={"operations": [dict(operation_id=op, state="READY")
                                   for op in proj.target.allowed_operations]})
    assert sorted(selected.normal_operation_ids) == sorted(oracle["operations"])
    policies = {check.policy_id for check in selected.requested_checks}
    assert policies == set(oracle["approved_checks"])
    assert model.stats.usage_state == "KNOWN" and len(sent) == 1
    ir = request_planning_ir(proj, selected, request_atoms(text), text, autonomous=True)
    assert not ir.ambiguities
    if closed:
        assert not selected.pending_questions and len(ir.instances) == 3
        assert all(x.role in oracle["roles"][x.operation_id] for x in ir.instances)
    else:
        literal, = selected.input_requirements
        assert literal.value == oracle["name"] and literal.name == "name"


@pytest.mark.asyncio
@pytest.mark.parametrize("protocol", PROTOCOLS)
async def test_design_preserves_producer_and_cleanup(protocol, tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(FIXTURES.parents[1] / "scripts"))
    from contract_tool_reuse_poc import IDENTITIES, policies, project, trusted_nodes

    sample = POSITIONS["D1"]
    oracle = sample["oracle"]
    folder = FIXTURES / "contract-tool-reuse-poc"
    proj = project(folder / "assets.json")
    subject = json.loads((folder / "positions.json").read_bytes())["subjects"]["B04"]
    policy = policies(proj)[subject["id"]]
    group = dict(id="m1-bound", primary=[policy.operation_id],
                 operations=proj.target.allowed_operations, policy_ids=[policy.id])
    before, check = trusted_nodes(subject, policies(proj), subject["proposal"])
    proposal = dict(interpretation="检查同一资源的评分上界", relevant=True, cases=[], questions=[],
        not_covered=[], required_cases={policy.id: dict(
            title="越界检查", before=before, check=check, after=[])})
    config = settings(protocol)
    sent = []

    def mock(request):
        body = wire_request(request, config, structured=True)
        Draft202012Validator(body["response_format"]["json_schema"]["schema"]).validate(proposal)
        sent.append(body)
        return response(proposal)

    model = DesignModel(config, transport=httpx.MockTransport(mock), profile="generic")
    requested = [dict(policy_id=policy.id, source_quote=sample["task"])]
    design = await propose_design(proj, sample["task"], group, model, environ=IDENTITIES,
        remaining_requests=12, inventory_total=len(group["operations"]), requested_checks=requested,
        available_identity_aliases=tuple(proj.target.roles), allow_optional_negatives=False,
        must_be_relevant=True)
    result, = design.cases
    scenario = validate_design_case(proj, result, ReportStore(tmp_path), environ=IDENTITIES,
                                    requested_checks=requested, verify_batch_cleanup=True)
    assert [step.policy_id for step in scenario.steps] == oracle["policy_order"]
    location, field, _, changed = oracle["change"]
    assert (policy.negative.location, policy.negative.name, policy.negative.value) == (
        location, field, changed)
    assert policies(proj)[scenario.steps[-1].policy_id].assertions.status.codes == [
        oracle["cleanup_status"]]
    producer, consumer, *cleanup = scenario.steps
    _, key, selector = oracle["binding"]
    assert all(s.role == oracle["role"] for s in scenario.steps)
    for step in (consumer, *cleanup):
        binding = step.path_parameters[key]
        assert binding.from_step == producer.id and binding.select == selector
    assert model.stats.usage_state == "KNOWN" and len(sent) == 1


@pytest.mark.asyncio
@requires_deep_agents
@pytest.mark.parametrize("protocol", PROTOCOLS)
@pytest.mark.parametrize("case", [
    "first_turn", "multi_turn", "unknown_usage", "invalid_content", "provider_error",
    "withheld_gateway_error", "withheld_model_output", "runtime_error",
])
async def test_deep_agents_wire_and_stops(protocol, case, tmp_path):
    sample = POSITIONS["T1"]
    config = settings(protocol)
    sent = []
    tool = sample["oracle"]["first_tool"]

    def mock(request):
        body = wire_request(request, config, structured=False)
        sent.append(body)
        if case == "provider_error":
            return httpx.Response(503)
        if case == "withheld_gateway_error":
            raise ModelResponseWithheld(502)
        if case == "withheld_model_output":
            raise ModelResponseWithheld(200)
        if case == "runtime_error":
            raise RuntimeError("synthetic runtime error")
        if len(sent) == 1:
            assert tool in [spec["function"]["name"] for spec in body["tools"]]
            selected = tool if case != "unknown_usage" else "run_test_group"
            args = "{}" if case != "unknown_usage" else '{"group_id":"group_1"}'
            message = dict(role="assistant", content=None, tool_calls=[dict(
                id="fixture-scope", type="function", function=dict(name=selected, arguments=args))])
            if case == "invalid_content":
                message["content"] = [{"type": "text", "text": "fixture"}]
            finish = "tool_calls"
        else:
            tool_result, = [row for row in body["messages"] if row["role"] == "tool"]
            assert tool_result["tool_call_id"] == "fixture-scope"
            assert json.loads(tool_result["content"])
            message = dict(role="assistant", content="已读取范围，尚无执行证据。")
            finish = "stop"
        usage = [1] if case == "unknown_usage" else dict(
            prompt_tokens=20, completion_tokens=5, total_tokens=25)
        return httpx.Response(200, json=dict(choices=[dict(message=message, finish_reason=finish)],
                                             usage=usage))

    session_, tasks, *_ = session(tmp_path, sample["task"])
    journal = TaskStore(tmp_path / "model-journal.sqlite3")
    session_.scope.svc.db = journal
    turn_limit = 1 if case == "first_turn" else 2
    result = await run_agent(session_.scope, tasks, config, max_model_calls=turn_limit,
                             retry_gateway_errors=case.startswith("withheld_"),
                             transport=httpx.MockTransport(mock))
    assert result.session.ledger.requests == 0 and not tasks.calls
    if case in {"first_turn", "multi_turn"}:
        assert len(sent) == turn_limit
        assert result.model_totals["total_tokens"] == turn_limit * 25
        assert [r["name"] for r in result.transcript if r["kind"] == "TOOL_CALL"] == [tool]
    else:
        assert len(sent) == 1
        if case == "unknown_usage":
            assert result.model_totals["unknown_usage_calls"] == 1
            assert result.call_trace[0]["usage_state"] == "UNKNOWN"
            assert result.call_trace[0]["error"] == "MODEL_USAGE_UNKNOWN"
            assert result.call_trace[0]["telemetry"]["usage_evidence"] == "USAGE_INVALID"
        elif case == "invalid_content":
            assert result.call_trace[0]["error"] == "MODEL_INVALID_RESPONSE"
        elif case.startswith("withheld_"):
            status, code = ((502, "MODEL_SERVICE_ERROR") if case == "withheld_gateway_error"
                            else (200, "MODEL_SECRET_OUTPUT"))
            assert result.stop_reason == "MODEL_ERROR"
            assert result.session.error == {"code": code, "http_status": status}
            trace, = result.call_trace
            assert trace["http_status"] == status and trace["error"] == code
            assert trace["telemetry"]["usage_evidence"] == "BODY_WITHHELD"
            assert "body_withheld" in trace["telemetry"]["stages_ms"]
            assert trace["usage_state"] == "UNKNOWN" and trace["total_tokens"] is None
            assert journal.model_usage_blocked()
        elif case == "runtime_error":
            assert result.stop_reason == "RUNTIME_ERROR"
            assert result.call_trace[0]["http_status"] is None
        else:
            assert result.call_trace[0]["http_status"] == 503
            assert result.call_trace[0]["error"] == "MODEL_SERVICE_ERROR"


@pytest.mark.asyncio
@pytest.mark.parametrize(("status", "code"), [(200, "MODEL_SECRET_OUTPUT"),
    (403, "MODEL_API_ERROR"), (502, "MODEL_SERVICE_ERROR")])
async def test_structured_transport_preserves_status_when_body_is_withheld(status, code):
    class WithheldStream(httpx.AsyncByteStream):
        def __aiter__(self):
            raise ModelResponseWithheld(status)

    model = OpenAICompatiblePlanner(settings("openai_compatible"),
        transport=httpx.MockTransport(lambda _: httpx.Response(status, stream=WithheldStream())))
    context = dict(operations=[dict(id="inspect")], policies=[dict(id="approved")],
                   roles=["reader"], user_task="读取合成登记记录")
    with pytest.raises(PlannerFailure, match=code):
        await model.generate(context)
    assert model.stats.http_status == status and model.stats.error_type == code
    assert model.stats.usage_state == "UNKNOWN" and model.stats.total_tokens is None
    assert model.stats.telemetry.usage_evidence == "BODY_WITHHELD"
    assert "json_parsed" not in model.stats.telemetry.stages_ms


@pytest.mark.asyncio
async def test_profile_settings_stay_with_the_selected_file(tmp_path, monkeypatch):
    from agenttest.goal_server import configured_task_service

    monkeypatch.setenv("OPENAI_API_KEY", "process-model-secret-fixture")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://override.invalid/v1")
    monkeypatch.setenv("AGENTTEST_MODEL", "default-model")
    monkeypatch.setenv("AGENTTEST_MODEL_TIMEOUT", "45")
    target_only = tmp_path / ".env"
    target_only.write_text("AGENTTEST_TARGET_TESTER=target-fixture\n", encoding="utf-8")
    proj, _ = project()
    for i, profile in enumerate(FROZEN["provider_profiles"]):
        path = tmp_path / profile["file"]
        base = ("https://chat.ecnu.edu.cn/open/api/v1" if profile["protocol"] == "chatecnu"
                else f"https://provider-{i}.invalid/v1")
        key = f"private-model-fixture-{i}"
        path.write_text(f"OPENAI_BASE_URL={base}\nAGENTTEST_MODEL={profile['model']}\n"
                        f"OPENAI_API_KEY={key}\nAGENTTEST_TARGET_TESTER=wrong-profile\n",
                        encoding="utf-8")
        assert ModelSettings.from_env_file(path).model == "default-model"
        service = configured_task_service(tmp_path / f"system-{i}", model_env=target_only,
            isolated_model_env=path, generic_intake=True)
        try:
            config = service.agent_model_factory(proj)
            focus, designer = service.focus_factory(proj), service.designer_factory(proj)
            assert config.model == profile["model"] and config.protocol == profile["protocol"]
            assert config.base_url == base and config.api_key.get_secret_value() == key
            assert all(client._settings.api_key.get_secret_value() == key
                       for client in (focus, designer))
            assert config.timeout == 30 and service.model_status() == "CONFIGURED_MODEL"
            assert service.environ["AGENTTEST_TARGET_TESTER"] == "target-fixture"
            assert "OPENAI_API_KEY" not in service.environ
            assert service.private_input_guard(key)
            path.write_text("", encoding="utf-8")
            assert service.agent_model_factory(proj) == config  # Pinned for this process.
        finally:
            await service.close()
    missing = configured_task_service(tmp_path / "missing", model_env=target_only,
        isolated_model_env=tmp_path / "unavailable.env")
    try:
        assert missing.model_status() == "UNAVAILABLE"
        with pytest.raises(ValueError, match="MODEL_PROFILE_UNAVAILABLE"):
            missing.agent_model_factory(proj)
    finally:
        await missing.close()
