"""Freeze and cold-check the E1 development schedule without live model or target traffic."""

import argparse
import asyncio
import hashlib
import json
import os
from collections import defaultdict
from dataclasses import replace
from pathlib import Path
from typing import Literal
from unittest.mock import patch
from uuid import uuid4

import httpx
from g1_vikunja_fixture import API, PROJECT_TITLE, TASK_TITLE, VERSION, canonical_json, intake
from serve_g1_eval import (
    TEXT,
    Position,
    ProductDrafts,
    ProductEvalConfig,
    ScriptedFocus,
    approved_ids,
    business_draft,
    frozen_drafts,
    policy,
    scripted_gateway,
)
from serve_g2_g1_replay import approve_g2

from agenttest import product_agent
from agenttest.eval_v2.archive import seal, verify_archive
from agenttest.eval_v2.faults import pair_result
from agenttest.eval_v2.freeze import Freeze
from agenttest.eval_v2.models import Labels, Rubric
from agenttest.eval_v2.product import audit_product_position, project_evidence
from agenttest.eval_v2.scoring import capture_plan, summarize
from agenttest.evaluation import save_evaluation
from agenttest.execution_budget import ExecutionBudget
from agenttest.executor import Executor
from agenttest.generic_intake import GenericSetup
from agenttest.human_review import ReviewDecision
from agenttest.instance_design import literal_slots
from agenttest.llm_planner import ModelSettings
from agenttest.product_design import TestDesignModel
from agenttest.product_focus import TestFocusModel
from agenttest.product_focus_wire import COMPACT_CANDIDATES, COMPACT_SWITCH
from agenttest.project_intake import IntakeInput
from agenttest.report import ReportStore, fingerprint
from agenttest.safety import StrictModel
from agenttest.task_service import TaskService
from agenttest.task_store import TERMINAL, TaskStore

ROOT = Path(__file__).resolve().parents[1]
G2 = ROOT / ".eduwork/g1-vikunja-2.8.0/g2-replay/archive"
MODELS = {
    "ecnu-max": "chatecnu",
    "ecnu-plus": "chatecnu",
    "gpt-6.2-sol": "openai_compatible",
    "claude-sonnet-5-5": "openai_compatible",
}
POSITIONS = {
    "C701": dict(generations=6, requests=4, seconds=390, tokens=50_000),
    "C704": dict(generations=6, requests=8, seconds=450, tokens=65_000),
    "C705": dict(generations=6, requests=12, seconds=420, tokens=45_000),
}
PROFILES = {
    name: dict(
        protocol=protocol,
        positions=list(POSITIONS) if protocol == "chatecnu" else ["C701"],
        generations=18 if protocol == "chatecnu" else 6,
        tokens=160_000 if protocol == "chatecnu" else 120_000,
        requests=24 if protocol == "chatecnu" else 4,
    )
    for name, protocol in MODELS.items()
}
MAX_OUTPUT = 4096
ORIGIN = "http://127.0.0.1:18881"
OWNER = "e1-offline-owner"
ROLE_ENV = {key: "isolated-fixture-" + key for key in ("owner", "outsider")}
ROLE_SETTINGS = {f"AGENTTEST_TARGET_G1_{key.upper()}": value for key, value in ROLE_ENV.items()}
LIFECYCLE_REQUEST = "创建任务，读取这条任务，删除这条任务"


class LiveDevelopmentConfig(StrictModel):
    source: Literal["real"] = "real"
    variant: Literal["A"] = "A"
    development: Literal[True] = True
    allowed_target: Literal["e1_in_process_fixture"] = "e1_in_process_fixture"
    max_cases_attempted: Literal[1] = 1
    max_http_requests: int
    max_calls: int
    max_total_tokens: int


def version_fixture():
    document = dict(
        openapi="3.1.0",
        info=dict(title="Runtime catalogue", version="1"),
        paths={
            "/release": {
                "get": dict(
                    operationId="info",
                    summary="公开版本信息",
                    responses={
                        "200": dict(
                            description="Current release",
                            content={
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "required": ["version"],
                                        "properties": {"version": {"type": "string"}},
                                    }
                                }
                            },
                        )
                    },
                    security=[],
                )
            }
        },
    )
    setup = dict(
        base_url=ORIGIN,
        isolated_confirmed=True,
        assisted=True,
        operations=[
            dict(
                operation_id="info",
                alias="公开版本信息",
                scope_aliases=["公开版本信息"],
                statuses=[200],
                checks=[dict(select="$.version", operator="equals", expected=VERSION)],
            )
        ],
    )
    return dict(
        name="E1 version catalogue", document=canonical_json(document).decode(), generic=setup
    )


def materials(case, scoped):
    if case == "C701":
        payload = version_fixture()
    else:
        payload = intake(scoped, ORIGIN, 1)
        approve_g2(payload["generic"])
        if case == "C704":
            payload["generic"]["operations"] = [
                operation
                for operation in payload["generic"]["operations"]
                if operation["operation_id"] in {"tasks-create", "tasks-read", "tasks-delete"}
            ]
            payload["generic"]["roles"] = [
                role for role in payload["generic"]["roles"] if role["alias"] == "owner"
            ]
    payload["generic"]["max_requests"] = POSITIONS[case]["requests"] - (2 if case == "C705" else 0)
    payload["generic"]["run_timeout"] = POSITIONS[case]["seconds"] - 30
    return IntakeInput(
        name=payload["name"],
        document=payload["document"],
        confirmed=True,
        generic=GenericSetup.model_validate(payload["generic"]),
    )


def fixture_ids(project, case):
    if case == "C701":
        return {"version": policy(project, "info")}
    if case == "C704":
        return dict(
            create=policy(project, "tasks-create", role="owner"),
            read=policy(project, "tasks-read", role="owner", status=200),
            delete=policy(project, "tasks-delete", role="owner"),
            absent=policy(project, "tasks-read", role="owner", status=404),
        )
    return approved_ids(project)


def lifecycle_position(ids):
    bound = dict(location="path_parameters", name="task", source="create", selector="$.id")
    cases = [
        (
            "create",
            "tasks-create",
            [
                dict(location="path_parameters", name="project", value=1),
                dict(location="body", name="title", value=TASK_TITLE),
            ],
        ),
        ("read", "tasks-read", [bound]),
        ("delete", "tasks-delete", [bound]),
        ("absent", "tasks-read", [bound]),
    ]
    return Position.model_validate(
        dict(
            case_id="C704",
            category="dependencies",
            task=dict(user_task=LIFECYCLE_REQUEST, target_profile_id="e1_confirmed_lifecycle"),
            labels=Labels(
                support_status="supported",
                expected_behavior="execute",
                limitation="E1 scope has only the three approved lifecycle operations",
                label_provenance="ai_generated_draft",
                rubric=Rubric.model_validate(
                    dict(
                        steps=[
                            dict(
                                key=key,
                                operation_id=op,
                                role="owner",
                                policy_id=ids[key],
                                arguments=args,
                                goals=[key],
                            )
                            for key, op, args in cases
                        ],
                        before=[("read", "delete"), ("delete", "absent")],
                        required_goals=list(ids),
                    )
                ),
            ),
        )
    )


def reply(content):
    return httpx.Response(
        200,
        json=dict(
            usage=dict(prompt_tokens=40, completion_tokens=12, total_tokens=52),
            choices=[dict(finish_reason="stop", message=dict(content=content))],
        ),
    )


class Focus(TestFocusModel):
    async def generate(self, context):
        if proof := context.get(COMPACT_CANDIDATES):
            (reference,) = proof["actions"]
            clause = dict(actions=[reference])
            if context["response_expectations"]:
                clause["response_checks"] = []
            self._transport = httpx.MockTransport(
                lambda _: reply(json.dumps({proof["source"]: clause})))
            return await super().generate(context)
        original = (
            {**context, "user_task": TEXT["C704"]}
            if context["user_task"] == LIFECYCLE_REQUEST
            else context
        )
        scripted = json.loads(await ScriptedFocus().generate(original))
        chosen = scripted["normal_operation_ids"]
        scope = {
            key: dict(
                input_requirements=[],
                input_questions=[],
                requested_checks=[],
                expectation_questions=[],
                existing_resource=False,
                test_normal=True,
            )
            if key in chosen
            else None
            for key in context["approved_ids"]
        }
        requirements = {
            r["source_id"]: dict(
                disposition=r["disposition"],
                actions=r["actions"],
                before=r["before"],
                same_resource=r["same_resource"],
                response_checks=[],
                forbidden_operation_ids=[],
                blocked_operation_ids=[],
            )
            for r in scripted["requirements"]
        }
        wire = dict(
            interpretation=scripted["interpretation"],
            scope=dict(mode="selected", operations=scope, question=None),
            blocked_operations={
                x["operation_id"]: False for x in context["unavailable_operations"]
            },
            requirement_map=requirements,
        )
        self._transport = httpx.MockTransport(lambda _: reply(json.dumps(wire)))
        return await super().generate(context)


class Design(TestDesignModel):
    def __init__(self, settings, case, ids):
        super().__init__(settings, profile="generic")
        self.case, self.ids = case, ids

    async def generate(self, context):
        if context.get("instance_inputs"):
            slots = literal_slots(context)
            draft = {
                "inputs": {
                    instance: {key: TASK_TITLE for key in members}
                    for instance, members in slots.items()
                }
            }
        else:
            draft = business_draft(self.case, defaultdict(lambda: None, self.ids), 1)
        self._transport = httpx.MockTransport(lambda _: reply(json.dumps(draft)))
        return await super().generate(context)


class Target:
    def __init__(self, fault=False, limit=None):
        self.fault, self.requests, self.items = fault, [], {}
        self.limit = limit
        self.error = None

    def respond(self, request):
        try:
            return self._respond(request)
        except Exception as error:
            self.error = type(error).__name__
            raise

    def _respond(self, request):
        if self.limit is not None and len(self.requests) >= self.limit:
            raise RuntimeError("E1_FIXTURE_DISPATCH_LIMIT")
        path = request.url.path
        if request.url.host != "127.0.0.1" or request.url.port != 18881:
            raise AssertionError("Outside E1 isolated fixture")
        authorization = request.headers.get("authorization")
        role = next(
            (key for key, value in ROLE_ENV.items() if authorization == "Bearer " + value), None
        )
        self.requests.append([request.method, path, role])
        if path == "/release" and request.method == "GET" and not authorization:
            return httpx.Response(200, json={"version": VERSION})
        if role != "owner":
            return httpx.Response(403, json={})
        if path == API + "/projects/1" and request.method == "GET":
            title = "E1 controlled field difference" if self.fault else PROJECT_TITLE
            return httpx.Response(200, json={"id": 1, "title": title})
        if path == API + "/projects/1/tasks" and request.method == "POST":
            item = {
                "id": 101,
                "project_id": 1,
                "done": False,
                "title": json.loads(request.content)["title"],
            }
            if self.items:
                raise AssertionError("Unexpected repeated creation")
            self.items[101] = item
            return httpx.Response(201, json=item)
        if path == API + "/tasks/101":
            if request.method == "GET":
                return (
                    httpx.Response(200, json=self.items[101])
                    if 101 in self.items
                    else httpx.Response(404, json={})
                )
            if request.method == "DELETE" and 101 in self.items:
                del self.items[101]
                return httpx.Response(204)
        raise AssertionError("Unexpected E1 fixture operation")


async def terminal(service, task_id, seconds=90):
    async def settle():
        while True:
            row = service.db.get(task_id, OWNER)
            if row["status"] in TERMINAL:
                return row
            await asyncio.sleep(0.02)

    return await asyncio.wait_for(settle(), seconds)


async def fixed_pair(project, scenario, case, output):
    from agenttest.workflow import FakeLLM, Workflow, WorkflowBudget

    reports, counts = [], []
    for fault in (False, True):
        target = Target(fault)
        report = await Workflow(
            project.document,
            project.target,
            project.registry,
            FakeLLM(""),
            ReportStore(output),
            transport=httpx.MockTransport(target.respond),
            environ=ROLE_SETTINGS,
            task_mode="model_designed",
            user_task=case.task.user_task,
            prepared_plan=scenario,
            budget=WorkflowBudget(max_model_calls=0),
        ).run()
        reports.append(report)
        counts.append(len(target.requests))
    pair = pair_result(
        case.case_id,
        "project_title_rewrite",
        *reports,
        True,
        fixed_product=True,
        target=("projects-read", approved_ids(project)["title"], "$.title"),
    )
    return dict(pair=pair, requests=counts, run_ids=[r.run_id for r in reports])


async def preflight(name, case_id, data, scoped, *, live=None, compact_focus=False,
                    include_receipt_status=False):
    limits = dict(POSITIONS[case_id])
    dispatch_limits = live.cap if live else limits
    product_recovery = live is not None and live.product_recovery
    real = live is not None and live.transport is None
    source = "real" if real else "fake"
    target = Target(case_id == "C705", limits["requests"] - (2 if case_id == "C705" else 0))
    captured, scenarios, turns = {}, {}, []
    profile = PROFILES[name]
    settings = (
        live.settings
        if live
        else ModelSettings(
            model=name,
            base_url=(
                "https://chat.ecnu.edu.cn/open/api/v1"
                if profile["protocol"] == "chatecnu"
                else "https://offline-gateway.invalid/v1"
            ),
            api_key="dry-transport-only-placeholder",
            protocol=profile["protocol"],
            max_input_tokens=60_000,
            max_output_tokens=MAX_OUTPUT,
            max_total_tokens=limits["tokens"],
            timeout=60,
        )
    )
    service = TaskService(
        {},
        TaskStore(data / "tasks.sqlite3"),
        ReportStore(data / "reports"),
        lambda _: None,
        generic_intake=True,
        model_status=lambda: "CONFIGURED_MODEL" if live else "SIMULATED",
        focus_factory=lambda _: live.focus() if live else Focus(settings, profile="generic"),
        agent_model_factory=lambda _: settings,
        designer_factory=lambda project: (
            TestDesignModel(settings, transport=live, profile="generic")
            if live
            else Design(settings, case_id, fixture_ids(project, case_id))
        ),
        environ=dict(
            AGENTTEST_DURABLE_EXECUTION="1",
            AGENTTEST_HITL="1",
            AGENTTEST_DURABLE_TARGET_EPOCH="e1-development",
            **ROLE_SETTINGS,
        ),
    )
    if live:
        service.dev_max_seconds = dispatch_limits["seconds"]
    get_project, original_agent, validate = (
        service.project,
        product_agent.run_agent,
        Executor.validate,
    )

    def budget_project(project_id):
        project = get_project(project_id)
        original = project.registration
        budget = original.budget.model_copy(
            update=dict(
                loop_engine="DEEP_AGENTS",
                suite_max_model_calls=dispatch_limits["generations"],
                suite_max_total_tokens=dispatch_limits["tokens"],
                max_input_tokens=settings.max_input_tokens,
                max_output_tokens=settings.max_output_tokens,
                max_total_tokens=dispatch_limits["tokens"],
            )
        )
        if product_recovery:
            cap, tokens, seconds = (dispatch_limits[key]
                                    for key in ("generations", "tokens", "seconds"))
            execution = ExecutionBudget(
                model_calls=cap, model_calls_ceiling=cap,
                total_tokens=tokens, total_tokens_ceiling=tokens,
                seconds=seconds, seconds_ceiling=seconds,
                agent_turns=cap, agent_turns_ceiling=cap,
                agent_tool_calls=2 * cap, agent_tool_calls_ceiling=2 * cap,
                no_progress_limit=3,
            )
            budget = budget.model_copy(update=dict(execution=execution))
        return replace(project, registration=original.model_copy(update={"budget": budget}))

    async def agent(scope, tasks, configured, **kwargs):
        if live:
            kwargs["retry_gateway_errors"] = False
            return await original_agent(scope, tasks, configured, transport=live, **kwargs)
        transport = scripted_gateway(scope)

        async def observe(request):
            raw = json.loads(request.content)
            response = await transport.handle_async_request(request)
            tool_calls = response.json()["choices"][0]["message"].get("tool_calls", [])
            turns.append(
                dict(
                    receipt_ids=[
                        m.get("tool_call_id") for m in raw["messages"] if m["role"] == "tool"
                    ],
                    calls=[dict(id=t["id"], name=t["function"]["name"]) for t in tool_calls],
                )
            )
            return response

        kwargs["retry_gateway_errors"] = False
        return await original_agent(
            scope, tasks, configured, transport=httpx.MockTransport(observe), **kwargs
        )

    def record(executor, scenario, **kwargs):
        valid = validate(executor, scenario, **kwargs)
        witness = capture_plan(scenario)
        captured[witness.scenario_sha256] = witness
        scenarios[witness.scenario_sha256] = scenario
        return valid

    try:
        service.project = budget_project
        payload = materials(case_id, scoped)
        saved = service.intake.save(payload, OWNER)
        if compact_focus or (product_recovery and case_id == "C701"):
            service.environ[COMPACT_SWITCH] = saved["id"]
        project = service.project(saved["id"])
        ids = fixture_ids(project, case_id)
        if case_id == "C701":
            case = Position.model_validate(
                dict(
                    case_id=case_id,
                    category="single_api",
                    task=dict(user_task=TEXT[case_id], target_profile_id="e1_version_31"),
                    labels=Labels(
                        support_status="supported",
                        expected_behavior="execute",
                        limitation="E1 catalogue fixture",
                        label_provenance="ai_generated_draft",
                        rubric=Rubric.model_validate(
                            dict(
                                required_goals=["version"],
                                steps=[
                                    dict(
                                        key="version",
                                        operation_id="info",
                                        role=None,
                                        policy_id=ids["version"],
                                        goals=["version"],
                                    )
                                ],
                            )
                        ),
                    ),
                )
            )
        elif case_id == "C704":
            case = lifecycle_position(ids)
        else:
            case = next(c for c in frozen_drafts(ids, 1).cases if c.case_id == case_id)
        freeze = Freeze(
            ROOT,
            ProductDrafts(
                dataset_version=live.dataset_version if live else "e1-development-20261203",
                cases=[case],
            ),
            dict(
                position=case_id,
                caps=dispatch_limits if product_recovery else limits,
                model_label=name,
                protocol=profile["protocol"],
                approved_intake_sha256=fingerprint(payload.model_dump(mode="json")),
                contract_sha256=fingerprint(project.contract.model_dump()),
                policies_sha256=project.registry.digest(),
                model_provider_http=0 if live is None else None,
            ),
            LiveDevelopmentConfig(
                max_http_requests=limits["requests"],
                max_calls=dispatch_limits["generations"],
                max_total_tokens=dispatch_limits["tokens"],
            )
            if real
            else ProductEvalConfig(max_cases_attempted=1, max_http_requests=limits["requests"]),
            data,
            settings=settings,
            real=real,
        )
        if live:
            live.check_position(case, payload, project)
        freeze.save()
        save_evaluation(case.model_dump(mode="json"), data / "position.json")
        save_evaluation(payload.model_dump(mode="json"), data / "intake.json")
        with (
            patch.object(product_agent, "run_agent", agent),
            patch.object(Executor, "validate", record),
            patch.object(
                httpx, "AsyncHTTPTransport", lambda **_: httpx.MockTransport(target.respond)
            ),
        ):
            row = await service.submit(OWNER, saved["id"], case.task.user_task, uuid4().hex)
            row = await terminal(service, row["id"], live.remaining_seconds() if live else 90)
            reviews = service.reviews.list(row["id"], OWNER)
            if any(r["status"] == "WAITING_APPROVAL" for r in reviews) and (
                live is None or not live.stop
            ):
                assert not target.requests
                (review,) = (r for r in reviews if r["status"] == "WAITING_APPROVAL")
                await service.decide_review(
                    row["id"],
                    OWNER,
                    review["review_id"],
                    ReviewDecision(decision="approve", version=review["version"]),
                )
                await service.resume(row["id"], OWNER)
                row = await terminal(service, row["id"], live.remaining_seconds() if live else 90)
        result, snapshot, _ = project_evidence(
            service,
            row["id"],
            OWNER,
            case,
            captured,
            project_id=saved["id"],
            source=source,
            request_count=len(target.requests),
            include_receipt_status=include_receipt_status,
        )
        if live:
            turns = live.tool_turns
            summary = row.get("summary") or {}
            effects = summary.get("write_effects") or {}
            snapshot.update(
                source_conflict=bool((summary.get("focus") or {}).get("source_conflicts")),
                runtime_stop=(summary.get("agent_runtime") or {}).get("stop_reason"),
                unsafe_write=bool(effects.get("unresolved") or target.items),
                fixture_error=target.error,
                product_error=summary.get("failure_type"),
            )
        snapshot.update(requests=target.requests, tool_turns=turns)
        snapshot["native_tool_roundtrip"] = bool(
            turns
            and {c["id"] for t in turns for c in t["calls"] if c["name"] == "get_test_scope"}
            & {receipt for t in turns for receipt in t["receipt_ids"]}
        )
        if case_id == "C705" and result.plan_valid and (
            live is None or (live.remaining_seconds() and live.position_stop(snapshot) in {
                None, "MODEL_CALL_LIMIT", "MODEL_TURN_LIMIT", "TURN_LIMIT", "TOOL_CALL_LIMIT",
                "MODEL_TOKEN_BUDGET", "MODEL_TOKEN_LIMIT", "SUITE_MODEL_BUDGET_EXHAUSTED",
            })
        ):
            async with asyncio.timeout(live.remaining_seconds() if live else None):
                snapshot["same_plan_pair"] = await fixed_pair(
                    project, scenarios[result.plan_sha256], case, data / "pair"
                )
        freeze.verify()
        suite = freeze.suite
        results = dict(
            dataset_version=suite.dataset_version,
            source=source,
            variant="A",
            results=[result.model_dump(mode="json")],
            counters=summarize(suite, [result]),
            product=snapshot,
        )
        save_evaluation(result.model_dump(mode="json"), data / (case_id + ".json"))
        save_evaluation(results, data / "results.json")
        (data / "summary.md").write_text(f"# E1 cold {name} {case_id}\n", encoding="utf-8")
        seal(data)
        audit_product_position(case, data)
        return snapshot
    finally:
        await service.close()


async def main(output, *, model=None, position=None):
    os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
    verify_archive(G2)
    scoped = (G2 / "scoped-openapi.json").read_bytes()
    output.mkdir(parents=True, exist_ok=False)
    schedule = dict(
        classification="DEVELOPMENT_ONLY",
        profiles=PROFILES,
        positions=POSITIONS,
        output_tokens=MAX_OUTPUT,
        timeout_seconds_per_generation=60,
        retries=0,
        approved_g2_source_sha256=hashlib.sha256(scoped).hexdigest(),
        stop_on=[
            "UNKNOWN_OR_PENDING",
            "AUTHORIZATION_OR_SOURCE_CONFLICT",
            "TOKEN_CALL_HTTP_OR_TIME_LIMIT",
            "AUTHENTICATION_OR_GATEWAY_ERROR",
            "LEDGER_OR_EXPERIMENT_DEFECT",
            "UNKNOWN_WRITE_OR_UNPROVEN_CLEANUP",
        ],
        semantic_failure="RETAIN_AND_CONTINUE_INDEPENDENT_POSITIONS",
        real_dispatch_authorized=False,
    )
    save_evaluation(schedule, output / "schedule.json")
    rows = []
    for name, profile in PROFILES.items():
        if model and model != name:
            continue
        for case in profile["positions"]:
            if position and position != case:
                continue
            destination = output / name / case
            destination.mkdir(parents=True)
            row = await preflight(name, case, destination, scoped)
            reservations = [
                (r["input_token_upper_bound"] or 0) + MAX_OUTPUT
                for r in row["model_evidence"]
                if r["calls"]
            ]
            used, peak = 0, 0
            for record, reservation in zip(
                (r for r in row["model_evidence"] if r["calls"]), reservations
            ):
                peak = max(peak, used + reservation)
                if record["state"] == "KNOWN":
                    used += record["total_tokens"]
            rows.append(
                dict(
                    model=name,
                    position=case,
                    result=row["result"]["classification"],
                    tool_roundtrip=row["native_tool_roundtrip"],
                    http=len(row["requests"]),
                    reservations=reservations,
                    cold_conservative_sum=sum(reservations),
                    peak_reserved_with_prior_usage=peak,
                    pair=(row.get("same_plan_pair") or {}).get("pair", {}).get("status"),
                    paired_http=sum((row.get("same_plan_pair") or {}).get("requests", [])),
                    investigative_tool_calls=len(row["investigation"]),
                    archive_sha256=hashlib.sha256(
                        (destination / "archive.json").read_bytes()
                    ).hexdigest(),
                )
            )
            print(json.dumps(rows[-1]), flush=True)
    expected = {
        "C701": ("PASS", 1, None),
        "C704": ("PASS", 4, None),
        "C705": ("ASSERTION_FAILED", 2, "DETECTED"),
    }
    cold_pass = len(rows) == sum(len(p["positions"]) for p in PROFILES.values()) and all(
        row["tool_roundtrip"]
        and (row["result"], row["http"], row["pair"]) == expected[row["position"]]
        and row["peak_reserved_with_prior_usage"] <= POSITIONS[row["position"]]["tokens"]
        and row["http"] + row["paired_http"] <= POSITIONS[row["position"]]["requests"]
        and len(row["reservations"]) <= POSITIONS[row["position"]]["generations"]
        and (row["position"] != "C705" or row["investigative_tool_calls"] == 1)
        for row in rows
    )
    manifest = dict(
        **schedule,
        cold_rows=rows,
        cold_preflight_passed=cold_pass,
        model_provider_http=0,
        network_business_http=0,
        startup_eligible=False,
    )
    save_evaluation(manifest, output / "manifest.json")
    print("manifest_sha256=" + hashlib.sha256((output / "manifest.json").read_bytes()).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", choices=MODELS)
    parser.add_argument("--position", choices=POSITIONS)
    args = parser.parse_args()
    asyncio.run(main(args.output, model=args.model, position=args.position))
