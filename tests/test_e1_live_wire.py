from decimal import Decimal
from pathlib import Path

import httpx
import pytest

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


def test_reported_dollar_charge_reserves_remaining_cost(live, tmp_path):
    wire, _ = wire_example(live, tmp_path, lambda _: None)
    wire.settings = wire.settings.model_copy(update={"model": "gpt-6.2-sol"})
    wire.calls, wire.tokens = 1, 12
    wire.response_billing = {"x-cost": "0.11", "x-billing-currency": "USD"}
    wire.check_reported_cost({"prompt_tokens": 10, "completion_tokens": 2})
    assert wire.money_guard == Decimal("0.11")
    assert wire.stop == "E1_RELAY_COST_BUDGET"
