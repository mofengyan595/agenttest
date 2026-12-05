"""Run the sealed E1 development positions with the product adapters and an isolated target."""

import argparse
import asyncio
import hashlib
import json
import os
import re
import time
from dataclasses import dataclass
from decimal import Decimal
from importlib.metadata import version
from pathlib import Path

import httpx

from agenttest.eval_v2.archive import verify_archive
from agenttest.eval_v2.freeze import checkout_identity
from agenttest.evaluation import save_evaluation
from agenttest.llm_planner import ModelSettings, PlannerFailure, provider_request_id
from agenttest.model_timing import ModelCallTelemetry, ModelResponseWithheld
from agenttest.planner_input import PRIVATE_LITERAL
from agenttest.product_focus import TestFocusModel
from agenttest.report import ModelCallStats, Outcome, fingerprint
from scripts.e1_product_preflight import G2, MAX_OUTPUT, POSITIONS, PROFILES, ROLE_ENV, preflight
from scripts.e1_usage_review import FILES, ROOT, collect, proposal, remaining_blockers, sha
from scripts.focus_pair_schedule import STOP_CODES

FROZEN_SHA = "e1875154939b6c2734cc6ee0631668cabb8748f2a27ff688a443ac4f027102aa"
REVIEW_SHA = "a4d314215a4309025e20bc5a0473484591a660b333c03a48405b389cfd6349db"
ARMS = {"ecnu": ("ecnu-max", "ecnu-plus"), "paid": ("gpt-6.2-sol", "claude-sonnet-5-5")}
NETWORK = httpx.AsyncHTTPTransport
BUDGET_STOPS = {
    "MODEL_CALL_LIMIT": "generations", "MODEL_TURN_LIMIT": None,
    "TURN_LIMIT": None, "TOOL_CALL_LIMIT": None, "MODEL_TOKEN_LIMIT": "tokens",
    "MODEL_TOKEN_BUDGET": "tokens", "SUITE_MODEL_BUDGET_EXHAUSTED": None,
    "DEADLINE": "seconds", "E1_CALL_BUDGET": "generations",
    "E1_TOKEN_BUDGET": "tokens", "E1_TIME_BUDGET": "seconds",
}
SOURCE_STOPS = STOP_CODES - BUDGET_STOPS.keys() | {
    "DESIGN_LITERAL_NOT_APPROVED", "PLANNING_REFERENCE_MISMATCH",
}
GLOBAL_RUNTIME_STOPS = {"AUTHORITY_CHANGED", "RUNTIME_ERROR", "CANCELLED"}
GATEWAY_STOPS = {
    "MODEL_USAGE_UNKNOWN", "E1_TRANSPORT_INTERRUPTED", "E1_RESPONSE_BYTES_LIMIT",
    "E1_PROVIDER_USAGE_EXCEEDS_RESERVATION",
}
RELAY_RATES = {
    "gpt-6.2-sol": (Decimal("1.60"), Decimal("8.00")),
    "claude-sonnet-5-5": (Decimal("1.20"), Decimal("6.00")),
}
RELAY_CAPS = {"gpt-6.2-sol": Decimal("0.30"), "claude-sonnet-5-5": Decimal("0.25")}


def read(path):
    return json.loads(path.read_bytes())


def relay_cost_bound(input_rate, output_rate):
    total = POSITIONS["C701"]["tokens"]
    output = min(total, POSITIONS["C701"]["generations"] * MAX_OUTPUT)
    return max(total * input_rate, (total - output) * input_rate + output * output_rate) / 1_000_000


@dataclass
class ModelBudget:
    generations: int
    tokens: int
    requests: int
    deadline: float

    def position_limits(self, limits):
        remaining = dict(generations=self.generations, tokens=self.tokens,
                         requests=self.requests, seconds=self.deadline - time.monotonic())
        return {key: min(cap, remaining[key]) for key, cap in limits.items()}


def stop_scope(code, wire):
    if code is None:
        return None
    if code in BUDGET_STOPS:
        limit = BUDGET_STOPS[code]
        return "MODEL" if limit in wire.model_limited else "POSITION"
    if code in GATEWAY_STOPS or code.startswith("PROVIDER_HTTP_"):
        return "SHARED_GATEWAY"
    if code == "E1_RELAY_COST_BUDGET":
        return "MODEL"
    return "GLOBAL"


class SingleFocus(TestFocusModel):
    async def generate(self, context):
        if getattr(self, "_e1_attempted", False):
            self.stats = ModelCallStats()
            raise PlannerFailure(Outcome.NEEDS_REVIEW, "E1_FOCUS_RETRY_DISABLED")
        self._e1_attempted = True
        return await super().generate(context)


class Wire(httpx.AsyncBaseTransport):
    """Enforce frozen dispatch limits and save the first response before product decoding."""

    product_recovery = False
    dataset_version = "e1-development-20261203"
    relay_caps = RELAY_CAPS
    cost_margin = Decimal(1)

    def __init__(self, settings, case, expected, output, secrets, *, transport=None, limits=None,
                 position_limits=None, model_deadline=float("inf")):
        self.settings, self.case, self.expected, self.output = settings, case, expected, output
        self.secrets, self.transport = secrets, transport
        position_limits = POSITIONS[case] if position_limits is None else position_limits
        self.cap = dict(position_limits if limits is None else limits)
        self.model_limited = {key for key, cap in self.cap.items() if cap < position_limits[key]}
        self.deadline = min(time.monotonic() + self.cap["seconds"], model_deadline)
        self.stop, self.calls, self.tokens = None, 0, 0
        self.tool_turns, self.request_digests, self.call_tokens = [], [], []
        self.response_status, self.response_billing, self.response_id = None, {}, None
        self.money_guard = Decimal(0)

    def remaining_seconds(self):
        return max(0, self.deadline - time.monotonic())

    def focus(self):
        model = TestFocusModel if self.product_recovery else SingleFocus
        return model(self.settings, transport=self, profile="generic")

    def check_position(self, case, payload, project):
        baseline = self.expected
        facts = read(baseline / "freeze.json")["inputs"]
        if (
            case.model_dump(mode="json") != read(baseline / "position.json")
            or payload.model_dump(mode="json") != read(baseline / "intake.json")
            or fingerprint(project.contract.model_dump()) != facts["contract_sha256"]
            or project.registry.digest() != facts["policies_sha256"]
        ):
            raise ValueError("E1_FROZEN_POSITION_DRIFT")

    def is_private(self, body):
        return any(s in body for s in self.secrets) or bool(
            PRIVATE_LITERAL.search(body.decode("utf-8", "replace"))
        )

    def reject(self, code):
        self.stop = self.stop or code
        raise httpx.TransportError(self.stop)

    async def handle_async_request(self, request):
        if self.stop:
            self.reject(self.stop)
        if (
            request.method != "POST"
            or request.url != httpx.URL(self.settings.base_url + "/chat/completions")
            or request.headers.get("authorization")
            != "Bearer " + self.settings.api_key.get_secret_value()
        ):
            self.reject("E1_MODEL_ORIGIN_DRIFT")
        if not self.remaining_seconds():
            self.reject("E1_TIME_BUDGET")
        if self.is_private(request.content):
            self.reject("E1_PRIVATE_INPUT")
        data = json.loads(request.content)
        output_limit = self.settings.max_output_tokens
        if (
            data.get("model") != self.settings.model
            or data.get("stream") not in (False, None)
            or [data[k] for k in ("max_tokens", "max_completion_tokens") if k in data]
            != [output_limit]
        ):
            self.reject("E1_WIRE_DRIFT")
        if self.calls >= self.cap["generations"]:
            self.reject("E1_CALL_BUDGET")
        upper_input = len(request.content) + 512
        if self.tokens + upper_input + output_limit > self.cap["tokens"]:
            self.reject("E1_TOKEN_BUDGET")
        encoded_sha = fingerprint(data)
        if not self.product_recovery and encoded_sha in self.request_digests:
            self.reject("E1_DUPLICATE_MODEL_REQUEST")
        if not self.product_recovery and data.get("response_format") and any(
            isinstance(message.get("content"), str)
            and any(
                marker in message["content"]
                for marker in (
                    '"negative_repair":{',
                    '"reference_repair":{',
                    '"instance_feedback":{',
                )
            )
            for message in data["messages"]
        ):
            self.reject("E1_DESIGN_REPAIR_DISABLED")
        entry = self.output / "wire" / str(self.calls + 1)
        entry.mkdir(parents=True)
        self.calls += 1
        self.request_digests.append(encoded_sha)
        save_evaluation(
            dict(
                request_sha256=encoded_sha,
                request_bytes=len(request.content),
                input_upper_bound=upper_input,
                attempted_at=time.time(),
            ),
            entry / "dispatch.json",
        )
        receipts = [
            {"tool_call_id": message.get("tool_call_id"), "content": message.get("content")}
            for message in data["messages"]
            if message["role"] == "tool"
        ]
        if receipts:
            save_evaluation({"messages": receipts}, entry / "tool-receipts.json")
        started = time.monotonic()
        self.response_status, self.response_billing, self.response_id = None, {}, None
        body = bytearray()
        try:
            async with asyncio.timeout(min(self.settings.timeout, self.remaining_seconds())):
                if self.transport is not None:
                    await self.receive(self.transport, request, body)
                else:
                    async with NETWORK(retries=0, trust_env=False) as transport:
                        await self.receive(transport, request, body)
        except BaseException:
            self.stop = self.stop or "E1_TRANSPORT_INTERRUPTED"
            raise
        finally:
            withheld = self.is_private(body)
            if not withheld:
                (entry / "response.bin").write_bytes(body)
            save_evaluation(
                dict(
                    http_status=self.response_status,
                    elapsed_ms=round((time.monotonic() - started) * 1000, 3),
                    provider_request_id=self.response_id,
                    withheld=withheld,
                    response_sha256=hashlib.sha256(body).hexdigest(),
                    response_bytes=len(body),
                    billing_headers=self.response_billing,
                ),
                entry / "transport.json",
            )
        status = self.response_status
        if status != 200:
            self.stop = f"PROVIDER_HTTP_{status}"
        if withheld:
            self.stop = self.stop or "E1_PRIVATE_OUTPUT"
            raise ModelResponseWithheld(status)
        if status == 200:
            self.observe_response(data, body, upper_input, started)
        return httpx.Response(status, content=bytes(body))

    async def receive(self, transport, request, body):
        response = await transport.handle_async_request(request)
        self.response_status = response.status_code
        self.response_id = provider_request_id(response, self.settings.api_key.get_secret_value())
        for key in (
            "x-request-cost",
            "x-billing-cost",
            "x-cost",
            "x-usage-cost",
            "x-billing-currency",
        ):
            value = response.headers.get(key, "")
            if re.fullmatch(r"[A-Z]{3}|\d{1,12}(?:\.\d{1,12})?", value):
                self.response_billing[key] = value
        try:
            async for chunk in response.aiter_bytes():
                if len(body) + len(chunk) > self.settings.max_response_bytes:
                    self.reject("E1_RESPONSE_BYTES_LIMIT")
                body.extend(chunk)
        finally:
            await response.aclose()

    def observe_response(self, request, body, upper_input, started):
        try:
            data = json.loads(body)
        except (ValueError, UnicodeError):
            self.stop = "MODEL_USAGE_UNKNOWN"
            return
        telemetry = ModelCallTelemetry()
        telemetry.observe_usage(data, started=started)
        if telemetry.usage_evidence != "VALIDATED":
            self.stop = "MODEL_USAGE_UNKNOWN"
            return
        usage = data["usage"]
        self.tokens += usage["total_tokens"]
        self.call_tokens.append(usage["total_tokens"])
        if (usage["prompt_tokens"] > upper_input
                or usage["completion_tokens"] > self.settings.max_output_tokens):
            self.stop = "E1_PROVIDER_USAGE_EXCEEDS_RESERVATION"
        self.check_reported_cost(usage)
        choices = data.get("choices")
        if request.get("response_format") is None and isinstance(choices, list) and choices:
            message = choices[0].get("message") if isinstance(choices[0], dict) else None
            calls = (message or {}).get("tool_calls", []) if isinstance(message, dict) else []
            self.tool_turns.append(
                dict(
                    receipt_ids=[
                        m.get("tool_call_id") for m in request["messages"] if m["role"] == "tool"
                    ],
                    calls=[
                        dict(id=c.get("id"), name=c["function"].get("name"))
                        for c in calls or []
                        if isinstance(c, dict) and isinstance(c.get("function"), dict)
                    ],
                )
            )

    def check_reported_cost(self, usage):
        name = self.settings.model
        if name not in RELAY_RATES:
            return
        input_rate, output_rate = RELAY_RATES[name]
        baseline = (
            input_rate * usage["prompt_tokens"] + output_rate * usage["completion_tokens"]
        ) / 1_000_000
        charged = []
        if self.response_billing.get("x-billing-currency") == "USD":
            charged = [
                Decimal(value)
                for key, value in self.response_billing.items()
                if key != "x-billing-currency" and value[0].isdigit()
            ]
        self.money_guard += max([baseline * self.cost_margin, *charged])
        remaining = max(0, self.cap["tokens"] - self.tokens)
        output = min(remaining, (self.cap["generations"] - self.calls)
                     * self.settings.max_output_tokens)
        rest = (
            max(remaining * input_rate, (remaining - output) * input_rate + output * output_rate)
            / 1_000_000
        )
        if not self.stop and self.money_guard + rest * self.cost_margin > self.relay_caps[name]:
            self.stop = "E1_RELAY_COST_BUDGET"

    def position_stop(self, snapshot):
        if snapshot.get("fixture_error"):
            return "E1_FIXTURE_ERROR"
        if snapshot.get("product_error"):
            return "E1_PRODUCT_RUNTIME_ERROR"
        if snapshot.get("unsafe_write"):
            return "E1_UNKNOWN_OR_UNCLEAN_WRITE"
        if code := next((c for c in snapshot["result"]["diagnostics"] if c in SOURCE_STOPS), None):
            return code
        if snapshot.get("source_conflict"):
            return "E1_SOURCE_CONFLICT"
        runtime = snapshot.get("runtime_stop")
        if runtime in GLOBAL_RUNTIME_STOPS:
            return runtime
        scope = stop_scope(self.stop, self)
        if scope == "GLOBAL":
            return self.stop
        evidence = snapshot["model_evidence"]
        if any(r["state"] in {"PENDING", "UNKNOWN"} for r in evidence):
            return self.stop if scope == "SHARED_GATEWAY" else "MODEL_USAGE_UNKNOWN"
        if scope == "SHARED_GATEWAY" and len(self.call_tokens) != self.calls:
            # The gateway response had no comparable usage receipt.
            return self.stop
        dispatched = [(r["request_sha256"], r["total_tokens"], r["calls"])
                      for r in evidence if r["calls"]]
        observed = [(digest, tokens, 1) for digest, tokens in
                    zip(self.request_digests, self.call_tokens)]
        if len(observed) != self.calls or dispatched != observed:
            return "E1_ACCOUNTING_DIVERGENCE"
        if code := next((c for c in snapshot["result"]["diagnostics"] if c in BUDGET_STOPS), None):
            return self.stop or code
        return self.stop or (runtime if runtime in BUDGET_STOPS else None)


async def run(arm, *, authorize, transport=None, output=None, frozen=None):
    if transport is None:
        # E1's dispositions and payment authorization were scoped to the archived batch.
        raise ValueError("E1_HISTORICAL_SCHEDULE_CLOSED")
    local = ROOT / ".eduwork"
    frozen = frozen or local / "e1-final-dec03"
    output = output or local / ("e1-live-dec05-" + arm)
    manifest = frozen / "manifest.json"
    models = ARMS[arm]
    if (
        sha(manifest) != FROZEN_SHA
        or checkout_identity(ROOT)["checkout_sha256"] != (authorize["checkout_sha256"])
    ):
        raise ValueError("E1_FREEZE_OR_CHECKOUT_DRIFT")
    if authorize["arm"] != arm or authorize["manifest_sha256"] != FROZEN_SHA:
        raise ValueError("E1_MODEL_RUN_NOT_AUTHORIZED")
    version("aiosqlite")
    if arm == "paid":
        if not (local / "e1-live-dec05-ecnu" / "outcome.json").is_file():
            raise ValueError("E1_ECNU_ARM_NOT_SETTLED")
        extra_bounds = authorize.get("extra_fee_upper_bound_usd", {})
        verified = authorize.get("relay_billing_verified") is True
        accepted = authorize.get("operator_accepts_unverified_surcharges") is True
        if (verified and set(extra_bounds) != set(models)) or (
            not verified and (not accepted or extra_bounds)
        ):
            raise ValueError("E1_RELAY_BILLING_NOT_VERIFIED")
        for name in models:
            extra = Decimal(extra_bounds[name]) if verified else Decimal(0)
            base = relay_cost_bound(*RELAY_RATES[name])
            if not extra.is_finite() or extra < 0 or base + extra > RELAY_CAPS[name]:
                raise ValueError("E1_RELAY_COST_BUDGET")
    profile = read(manifest)
    if profile["profiles"] != PROFILES or profile["positions"] != POSITIONS:
        raise ValueError("E1_SCHEDULE_DRIFT")
    review = proposal(read(local / "e1-usage-review-dec03.json"), collect(ROOT), sha(manifest))
    if fingerprint(review) != REVIEW_SHA:
        raise ValueError("E1_USAGE_PROPOSAL_DRIFT")
    bundles = [
        read(local / name)
        for name in ("e1-usage-dispositions-dec05.json", "e1-p3a3-pending-disposition-dec05.json")
    ]
    if any(remaining_blockers(review, None, name, *bundles) for name in models):
        raise ValueError("E1_HISTORICAL_USAGE_BLOCKED")
    rows = {(r["model"], r["position"]): r for r in profile["cold_rows"]}
    for name in models:
        for case in PROFILES[name]["positions"]:
            expected = frozen / name / case
            _, position = verify_archive(expected)
            if sha(expected / "archive.json") != rows[name, case]["archive_sha256"]:
                raise ValueError("E1_COLD_POSITION_ARCHIVE_DRIFT")
            if any(
                version(package) != expected_version
                for package, expected_version in position["environment"]["dependencies"].items()
            ):
                raise ValueError("E1_RUNTIME_DEPENDENCY_DRIFT")
    settings = {
        name: ModelSettings.from_env_file(ROOT / path, environ={}) for name, path in FILES.items()
    }
    secrets = tuple(
        {
            *[s.api_key.get_secret_value().encode() for s in settings.values()],
            *[value.encode() for value in ROLE_ENV.values()],
        }
    )
    verify_archive(G2)
    scoped = (G2 / "scoped-openapi.json").read_bytes()
    if hashlib.sha256(scoped).hexdigest() != profile["approved_g2_source_sha256"]:
        raise ValueError("E1_APPROVED_CONTRACT_DRIFT")
    output.mkdir(parents=True, exist_ok=False)
    save_evaluation({**authorize, "provider_mode": "MOCK"}, output / "startup.json")
    await run_positions(models, settings, frozen, output, scoped, secrets, transport=transport)


async def run_positions(models, settings, frozen, output, scoped, secrets, *, transport,
                        profiles=None, positions=None, wire_type=Wire, checkout_sha256=None):
    """Run admitted positions serially against per-model budgets and gateway stop states."""
    gateways = {model: group for group, members in ARMS.items() for model in members}
    profiles = PROFILES if profiles is None else profiles
    positions = POSITIONS if positions is None else positions
    gateway_stops = {}
    global_stop = None
    counts = {"calls": 0, "known_tokens_lower_bound": 0, "fixture_dispatches": 0}
    for name in models:
        group = gateways[name]
        profile = profiles[name]
        output_limit = profile.get("max_output", MAX_OUTPUT)
        schedule = {case: dict(positions[case], **profile.get("position_overrides", {}))
                    for case in profile["positions"]}
        budget = ModelBudget(
            profile["generations"], profile["tokens"], profile["requests"],
            time.monotonic() + sum(p["seconds"] for p in schedule.values()),
        )
        model_stop = None
        for case, position in schedule.items():
            destination = output / name / case
            limits = budget.position_limits(position)
            if not model_stop:
                if limits["generations"] <= 0:
                    model_stop = "E1_MODEL_CALL_BUDGET"
                elif limits["tokens"] <= output_limit:
                    model_stop = "E1_MODEL_TOKEN_BUDGET"
                elif limits["seconds"] <= 0:
                    model_stop = "E1_MODEL_TIME_BUDGET"
            if limits["requests"] < position["requests"]:
                # Include the fixed C705 pair in the reservation. Open no fixture with a
                # partial request allowance that could strand an approved lifecycle.
                model_stop = model_stop or "E1_MODEL_FIXTURE_BUDGET"
            if global_stop or group in gateway_stops or model_stop:
                reason = global_stop or gateway_stops.get(group) or model_stop
                scope = ("GLOBAL" if global_stop else
                         "SHARED_GATEWAY" if group in gateway_stops else "MODEL")
                save_evaluation(
                    dict(state="NOT_ATTEMPTED", dispatched=0, stop=reason, stop_scope=scope),
                    destination / "run.json"
                )
                continue
            evidence = destination / "evidence"
            evidence.mkdir(parents=True)
            wire = wire_type(
                settings[name].model_copy(
                    update=dict(
                        timeout=profile.get("timeout", 60),
                        max_input_tokens=profile.get("max_input", 60_000),
                        max_output_tokens=output_limit,
                        max_total_tokens=limits["tokens"],
                    )
                ),
                case,
                frozen / name / case,
                evidence,
                secrets,
                transport=transport,
                limits=limits,
                position_limits=position,
                model_deadline=budget.deadline,
            )
            started = time.monotonic()
            try:
                if checkout_sha256 and checkout_identity(ROOT)["checkout_sha256"] != (
                        checkout_sha256):
                    raise ValueError("E3_BATCH_CHECKOUT_DRIFT")
                snapshot = await preflight(name, case, evidence, scoped, live=wire)
                stop = wire.position_stop(snapshot)
                pair = snapshot.get("same_plan_pair") or {}
                actual = len(snapshot["requests"]) + sum(pair.get("requests", []))
                counts["fixture_dispatches"] += actual
                budget.requests -= actual
                if actual > limits["requests"]:
                    stop = "E1_FIXTURE_ACCOUNTING_DIVERGENCE"
                result = snapshot["result"]["classification"]
            except Exception as exc:
                # A crashed preflight has no final accounting or write/cleanup audit.
                code = str(exc) if isinstance(exc, ValueError) else ""
                stop = code if re.fullmatch(r"E[13]_[A-Z_]{5,90}", code) else (
                    f"E1_LOCAL_{type(exc).__name__}")
                actual, result = None, "INFRA_ERROR"
            scope = stop_scope(stop, wire)
            if scope == "GLOBAL":
                global_stop = stop
            elif scope == "SHARED_GATEWAY":
                gateway_stops[group] = stop
            elif scope == "MODEL":
                model_stop = stop
            budget.generations -= wire.calls
            budget.tokens -= wire.tokens
            counts["calls"] += wire.calls
            counts["known_tokens_lower_bound"] += wire.tokens
            row = dict(
                state="ATTEMPTED" if wire.calls else "BLOCKED_PRE_DISPATCH",
                classification=result,
                dispatched=wire.calls,
                known_tokens_lower_bound=wire.tokens,
                stop=stop,
                stop_scope=scope,
                fixture_dispatches=actual,
                elapsed_seconds=round(time.monotonic() - started, 3),
            )
            save_evaluation(row, destination / "run.json")
            print(json.dumps(dict(model=name, position=case, **row)), flush=True)
    stop = global_stop or next(iter(gateway_stops.values()), None)
    scope = "GLOBAL" if global_stop else "SHARED_GATEWAY" if gateway_stops else None
    save_evaluation(dict(counts=counts, stop=stop, stop_scope=scope,
                         shared_gateway_stops=gateway_stops), output / "outcome.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=ARMS)
    parser.add_argument("authorization", type=Path)
    arguments = parser.parse_args()
    os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
    asyncio.run(run(arguments.arm, authorize=read(arguments.authorization)))
