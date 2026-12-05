import json
from decimal import Decimal
from pathlib import Path

import httpx
import pytest
from test_product_agent import requires_deep_agents

from agenttest.llm_planner import ModelSettings
from agenttest.model_timing import ModelResponseWithheld


@pytest.fixture
def live(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    from scripts import e1_live

    return e1_live


def wire_example(live, output, respond):
    settings = ModelSettings(
        model="scope-control", base_url="https://offline.invalid/v1", api_key="mock-key"
    )
    wire = live.Wire(
        settings, "C701", None, output, (b"mock-key",), transport=httpx.MockTransport(respond)
    )
    request = httpx.Request(
        "POST",
        "https://offline.invalid/v1/chat/completions",
        headers={"Authorization": "Bearer mock-key"},
        json=dict(
            model="scope-control", max_tokens=4096, messages=[dict(role="user", content="x")]
        ),
    )
    return wire, request


@pytest.mark.asyncio
async def test_known_response_retained_duplicate_denied_before_dispatch(live, tmp_path):
    packet = {
        "choices": [{"message": {"tool_calls": [{"id": "one", "function": {"name": "read"}}]}}],
        "usage": {"prompt_tokens": 10, "completion_tokens": 2, "total_tokens": 12},
    }
    wire, req = wire_example(live, tmp_path, lambda _: httpx.Response(200, json=packet))
    response = await wire.handle_async_request(req)
    assert response.json() == packet
    assert wire.calls == 1 and wire.tokens == 12
    assert wire.tool_turns == [{"receipt_ids": [], "calls": [{"id": "one", "name": "read"}]}]
    with pytest.raises(httpx.TransportError, match="DUPLICATE_MODEL_REQUEST"):
        await wire.handle_async_request(req)
    assert wire.calls == 1


@pytest.mark.asyncio
async def test_withheld_service_error_keeps_status_and_stops(live, tmp_path):
    wire, req = wire_example(live, tmp_path, lambda _: httpx.Response(502, text="mock-key"))
    with pytest.raises(ModelResponseWithheld) as error:
        await wire.handle_async_request(req)
    assert error.value.status == 502
    entry = tmp_path / "wire" / "1"
    assert live.read(entry / "transport.json")["http_status"] == 502
    assert not (entry / "response.bin").exists()
    with pytest.raises(httpx.TransportError, match="PROVIDER_HTTP_502"):
        await wire.handle_async_request(req)
    assert wire.calls == 1


@pytest.mark.asyncio
async def test_no_usage_does_not_release_next_dispatch(live, tmp_path):
    wire, req = wire_example(live, tmp_path, lambda _: httpx.Response(200, json={"choices": []}))
    await wire.handle_async_request(req)
    with pytest.raises(httpx.TransportError, match="MODEL_USAGE_UNKNOWN"):
        await wire.handle_async_request(req)
    assert wire.calls == 1 and wire.tokens == 0


def test_relay_cost_uses_no_discount(live):
    assert live.relay_cost_bound(Decimal("1.60"), Decimal("8")) == Decimal("0.2372864")
    assert live.relay_cost_bound(Decimal("1.20"), Decimal("6")) == Decimal("0.1779648")


@pytest.mark.asyncio
async def test_historical_live_authorization_cannot_be_reused(live):
    with pytest.raises(ValueError, match="E1_HISTORICAL_SCHEDULE_CLOSED"):
        await live.run("ecnu", authorize={})


@pytest.mark.asyncio
async def test_e3_wire_uses_larger_envelope_and_allows_product_correction(live, tmp_path):
    from scripts.e3_live import E3Wire, profiles

    profile = profiles()["ecnu-max"]
    assert (profile["generations"], profile["tokens"], profile["timeout"]) == (60, 1_000_000, 180)
    settings = ModelSettings(model="ecnu-max", base_url="https://offline.invalid/v1",
        api_key="mock-key", timeout=profile["timeout"], max_output_tokens=profile["max_output"])

    def respond(_):
        return httpx.Response(200, json={"usage": {"prompt_tokens": 10,
            "completion_tokens": 5000, "total_tokens": 5010}, "choices": []})

    wire = E3Wire(settings, "C704", None, tmp_path, (b"mock-key",),
                  transport=httpx.MockTransport(respond))
    request = httpx.Request("POST", "https://offline.invalid/v1/chat/completions",
        headers={"Authorization": "Bearer mock-key"}, json=dict(model="ecnu-max", max_tokens=8192,
            response_format={"type": "json_schema"},
            messages=[dict(role="user", content='{"instance_feedback":{}}')]))
    await wire.handle_async_request(request)
    await wire.handle_async_request(request)
    assert wire.call_tokens == [5010, 5010]
    assert wire.stop is None
    assert type(wire.focus()) is live.TestFocusModel


def test_reported_dollar_charge_reserves_remaining_cost(live, tmp_path):
    wire, _ = wire_example(live, tmp_path, lambda _: None)
    wire.settings = wire.settings.model_copy(update={"model": "gpt-6.2-sol"})
    wire.calls, wire.tokens = 1, 12
    wire.response_billing = {"x-cost": "0.11", "x-billing-currency": "USD"}
    wire.check_reported_cost({"prompt_tokens": 10, "completion_tokens": 2})
    assert wire.money_guard == Decimal("0.11")
    assert wire.stop == "E1_RELAY_COST_BUDGET"


@pytest.mark.parametrize(("code", "scope"), [
    ("TURN_LIMIT", "POSITION"), ("TOOL_CALL_LIMIT", "POSITION"),
    ("MODEL_TOKEN_LIMIT", "MODEL"), ("CANCELLED", "GLOBAL"),
])
def test_runtime_stop_names_match_product(live, tmp_path, code, scope):
    wire, _ = wire_example(live, tmp_path, lambda _: None)
    wire.model_limited.add("tokens")
    snapshot = dict(model_evidence=[], result=dict(diagnostics=[]), runtime_stop=code)
    assert wire.position_stop(snapshot) == code
    assert live.stop_scope(code, wire) == scope


@pytest.mark.asyncio
@pytest.mark.parametrize("failure", [None, "unknown", "503", "source", "write", "ledger", "crash"])
async def test_schedule_stop_scope(live, monkeypatch, tmp_path, failure):
    models = (*live.ARMS["ecnu"], live.ARMS["paid"][0])
    attempted = []
    settings = {name: ModelSettings(model=name, base_url="https://offline.invalid/v1",
                                   api_key="mock-key") for name in models}
    profiles = {name: dict(positions=["C701", "C704", "C705"] if i < 2 else ["C701"],
                           tokens=160_000,
                           requests=24, generations=7 if i == 0 else 18)
                for i, name in enumerate(models)}
    monkeypatch.setattr(live, "PROFILES", profiles)

    def respond(_):
        if len(attempted) == 1 and failure == "503":
            return httpx.Response(503)
        usage = {"prompt_tokens": 100, "completion_tokens": 1, "total_tokens": 101}
        if len(attempted) == 1 and failure == "unknown":
            usage = None
        return httpx.Response(200, json={"usage": usage, "choices": []})

    async def preflight(name, case, evidence, scoped, *, live):
        attempted.append((name, case))
        first = len(attempted) == 1
        for number in range(live.cap["generations"] if name == models[0] else 1):
            await live.handle_async_request(httpx.Request(
                "POST", "https://offline.invalid/v1/chat/completions",
                headers={"Authorization": "Bearer mock-key"},
                json=dict(model=name, max_tokens=4096,
                          messages=[dict(role="user", content=str(number))]),
            ))
            if live.stop:
                break
        if first and failure == "crash":
            raise RuntimeError("preflight crashed before audit")
        totals = [*live.call_tokens]
        return dict(
            result=dict(diagnostics=[], classification="PASS"), requests=[],
            runtime_stop="MODEL_CALL_LIMIT" if name == models[0] else None,
            source_conflict=first and failure == "source",
            unsafe_write=first and failure == "write",
            model_evidence=[dict(state="KNOWN" if i < len(totals) else "UNKNOWN", calls=1,
                request_sha256=digest, total_tokens=(totals[i] + int(first and failure == "ledger")
                    if i < len(totals) else None))
                for i, digest in enumerate(live.request_digests)],
        )

    monkeypatch.setattr(live, "preflight", preflight)
    await live.run_positions(models, settings, tmp_path, tmp_path, b"", (b"mock-key",),
                             transport=httpx.MockTransport(respond))
    first = live.read(tmp_path / models[0] / "C701" / "run.json")
    second = live.read(tmp_path / models[0] / "C704" / "run.json")
    third = live.read(tmp_path / models[0] / "C705" / "run.json")
    if failure:
        expected_scope = "SHARED_GATEWAY" if failure in {"unknown", "503"} else "GLOBAL"
        assert first["stop_scope"] == second["stop_scope"] == third["stop_scope"] == expected_scope
        expected = [(models[0], "C701")]
        if expected_scope == "SHARED_GATEWAY":
            expected.append((models[2], "C701"))
        assert attempted == expected
    else:
        assert first["classification"] == "PASS"
        assert (first["dispatched"], first["stop_scope"]) == (6, "POSITION")
        assert (second["dispatched"], second["stop_scope"]) == (1, "MODEL")
        assert third["state"] == "NOT_ATTEMPTED"
        assert attempted == [(models[0], "C701"), (models[0], "C704"),
                             *((models[1], case) for case in profiles[models[1]]["positions"]),
                             (models[2], "C701")]


@pytest.mark.asyncio
async def test_cumulative_token_reservation_caps_each_wire(live, monkeypatch, tmp_path):
    model = "ecnu-max"
    monkeypatch.setitem(live.PROFILES, model, dict(
        positions=["C701", "C704"], tokens=5200, generations=12, requests=12))
    settings = {model: ModelSettings(model=model, base_url="https://offline.invalid/v1",
                                     api_key="mock-key")}
    dispatched = []

    def respond(request):
        dispatched.append(request)
        return httpx.Response(200, json={"usage": dict(
            prompt_tokens=500, completion_tokens=500, total_tokens=1000)})

    async def preflight(name, case, evidence, scoped, *, live):
        request = httpx.Request("POST", "https://offline.invalid/v1/chat/completions",
            headers={"Authorization": "Bearer mock-key"},
            json=dict(model=name, max_tokens=4096, messages=[dict(role="user", content=case)]))
        if case == "C701":
            assert live.cap["tokens"] == 5200
            await live.handle_async_request(request)
        else:
            assert live.cap["tokens"] == 4200
            with pytest.raises(httpx.TransportError, match="E1_TOKEN_BUDGET"):
                await live.handle_async_request(request)
        return dict(result=dict(diagnostics=[], classification="PASS"), requests=[],
                    model_evidence=[dict(state="KNOWN", calls=1, request_sha256=digest,
                                         total_tokens=1000) for digest in live.request_digests])

    monkeypatch.setattr(live, "preflight", preflight)
    await live.run_positions([model], settings, tmp_path, tmp_path, b"", (),
                             transport=httpx.MockTransport(respond))
    assert len(dispatched) == 1
    row = live.read(tmp_path / model / "C704" / "run.json")
    assert (row["state"], row["stop"], row["stop_scope"]) == (
        "BLOCKED_PRE_DISPATCH", "E1_TOKEN_BUDGET", "MODEL")


@pytest.mark.asyncio
@requires_deep_agents
async def test_c701_compact_product_roundtrip(live, monkeypatch, tmp_path, record_property):
    from agenttest.diagnostics import ValidationFailure
    from agenttest.product_focus_wire import COMPACT_CANDIDATES
    from agenttest.report import fingerprint
    from agenttest.task_store import TaskStore
    from scripts.e1_product_preflight import OWNER, Focus, reply

    original = Focus.prepare_request
    contexts = []
    ecnu = live.ROOT / ".eduwork/e1-live-dec05-ecnu/ecnu-max/C701/evidence/wire/1/response.bin"
    archived = live.read(ecnu)["choices"][0]["message"]["content"] if ecnu.is_file() else None
    original_generate = Focus.generate

    async def generate(model, context):
        if archived is None:
            return await original_generate(model, context)
        content = archived
        if proof := context.get(COMPACT_CANDIDATES):
            refs = json.loads(archived)["requirement_map"][proof["source"]]["response_checks"]
            content = json.dumps({proof["source"]: dict(actions=["a1"], response_checks=refs)})
        model._transport = httpx.MockTransport(lambda _: reply(content))
        return await super(Focus, model).generate(context)

    def prepare(model, context):
        body = original(model, context)
        contexts.append((model, context, body))
        return body

    monkeypatch.setattr(Focus, "prepare_request", prepare)
    monkeypatch.setattr(Focus, "generate", generate)
    snapshots = []
    for compact in (False, True):
        snapshots.append(await live.preflight("ecnu-max", "C701", tmp_path / str(compact), b"",
                                               compact_focus=compact))
    old, new = snapshots
    assert all(row["strict_rubric_case_pass"] and row["native_tool_roundtrip"] for row in snapshots)
    assert new["requests"] == old["requests"] == [["GET", "/release", None]]
    assert new["coverage"] == old["coverage"]
    assert new["result"]["plan_sha256"] == old["result"]["plan_sha256"]
    summaries = [TaskStore(tmp_path / str(compact) / "tasks.sqlite3").get(row["task_id"], OWNER)[
        "summary"] for compact, row in zip((False, True), snapshots, strict=True)]
    assert summaries[0]["planning_ir"] == summaries[1]["planning_ir"]
    old_focus, new_focus = (summary["focus"] for summary in summaries)
    assert {k: v for k, v in old_focus.items() if k != "interpretation"} == {
        k: v for k, v in new_focus.items() if k != "interpretation"}
    assert len(contexts) == 2
    assert COMPACT_CANDIDATES not in contexts[0][1] and COMPACT_CANDIDATES in contexts[1][1]
    baseline_model, old_context, baseline_encoded = contexts[0]
    candidate_model, new_context, encoded = contexts[1]
    schema = json.loads(encoded)["response_format"]["json_schema"]["schema"]
    assert schema["required"] == ["request_1"]
    assert set(schema["properties"]["request_1"]["anyOf"][0]["required"]) == {
        "actions", "response_checks",
    }
    assert len(encoded) < len(baseline_encoded)

    for arm, name in (("ecnu", "ecnu-max"), ("paid", "gpt-6.2-sol"),
                      ("paid", "claude-sonnet-5-5")):
        baseline_model._settings = candidate_model._settings.model_copy(update={
            "model": name, "protocol": live.PROFILES[name]["protocol"],
        })
        before = original(baseline_model, old_context)
        after = original(baseline_model, new_context)
        sizes = [len(json.dumps(json.loads(body)["response_format"]["json_schema"]["schema"],
                                ensure_ascii=False, separators=(",", ":")).encode())
                 for body in (before, after)]
        record_property(name + "_request_and_schema_bytes", ([len(before), len(after)], sizes))

        archive = live.ROOT / ".eduwork" / f"e1-live-dec05-{arm}" / name / "C701" / "evidence"
        if not archive.is_dir():
            continue
        live.verify_archive(archive)
        path = archive / "wire" / "1"
        dispatch = live.read(path / "dispatch.json")
        transport = live.read(path / "transport.json")
        assert len(before) == dispatch["request_bytes"]
        assert fingerprint(json.loads(before)) == dispatch["request_sha256"]
        assert live.sha(path / "response.bin") == transport["response_sha256"]
        content = live.read(path / "response.bin")["choices"][0]["message"]["content"]
        if arm == "ecnu":
            assert content == archived
            assert old_focus["requirements"][0]["response_checks"]
        else:
            expected = "FOCUS_WIRE_SHAPE_INVALID" if name.startswith("gpt") else "JSON_SYNTAX"
            with pytest.raises(ValidationFailure) as error:
                baseline_model._decode_output(content, old_context)
            assert error.value.diagnostic.code == expected
            with pytest.raises(ValidationFailure):
                candidate_model._decode_output(content, new_context)


@pytest.mark.asyncio
@requires_deep_agents
@pytest.mark.parametrize("case", ["C704", "C705"])
async def test_e1_open_cases_keep_original_focus(live, monkeypatch, tmp_path, case):
    from agenttest.product_focus_wire import COMPACT_CANDIDATES
    from scripts.e1_product_preflight import Focus

    scoped = live.G2 / "scoped-openapi.json"
    if not scoped.is_file():
        pytest.skip("The local E1 companion contract archive is not installed")
    live.verify_archive(live.G2)
    original = Focus.prepare_request
    requests = []

    def prepare(model, context):
        assert COMPACT_CANDIDATES not in context
        body = original(model, context)
        requests.append(body)
        return body

    monkeypatch.setattr(Focus, "prepare_request", prepare)
    snapshots = [await live.preflight("ecnu-max", case, tmp_path / str(compact),
                                      scoped.read_bytes(), compact_focus=compact)
                 for compact in (False, True)]
    original, candidate = snapshots
    assert len(requests) == 2 and requests[0] == requests[1]
    assert candidate["native_tool_roundtrip"]
    assert candidate["requests"] == original["requests"]
    assert candidate["coverage"] == original["coverage"]
    if case == "C704":
        assert candidate["strict_rubric_case_pass"]
        assert candidate["write_effects"]["created"] == candidate["write_effects"]["proven"] == 1
    else:
        assert candidate["result"]["classification"] == "ASSERTION_FAILED"
        assert len(candidate["requests"]) == 2
        assert [entry["name"] for entry in candidate["investigation"]] == ["investigate_failure"]
        assert candidate["same_plan_pair"]["pair"]["status"] == "DETECTED"
        assert candidate["same_plan_pair"]["requests"] == [1, 1]
