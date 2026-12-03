"""G1 development-only adapter for Eval v2 and the ordinary ProductTasks HTTP API."""

import argparse
import json
import os
from pathlib import Path
from time import monotonic
from typing import Literal

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from g1_vikunja_fixture import (
    API,
    ARCHIVE_SHA256,
    PROJECT_TITLE,
    TASK_TITLE,
    VERSION,
    canonical_json,
    intake,
    observed_transport,
    scope_contract,
    seed,
    sha256,
    target,
)

from agenttest import product_agent
from agenttest.contracts import load_openapi
from agenttest.eval_v2.archive import seal, verify_archive
from agenttest.eval_v2.faults import pair_result, summarize_faults
from agenttest.eval_v2.freeze import Freeze
from agenttest.eval_v2.models import CaseResult, Category, Labels, Rubric
from agenttest.eval_v2.review import review_template
from agenttest.eval_v2.runner import EvalConfig
from agenttest.eval_v2.scoring import capture_plan, score_intent, summarize
from agenttest.evaluation import save_evaluation
from agenttest.executor import Executor
from agenttest.llm_planner import ModelSettings
from agenttest.local_access import DEFAULT_ORIGINS
from agenttest.main import create_app
from agenttest.report import ModelCallStats, ReportStore, fingerprint
from agenttest.safety import StrictModel
from agenttest.task_service import TaskService
from agenttest.task_store import TERMINAL, TaskStore

ROOT = Path(__file__).resolve().parents[1]
TEXT = {
    "C701": "检查工作管理服务的公开版本信息",
    "C702": "用外部账号检查私有项目的访问限制",
    "C703": "测试新建任务时空标题会被拒绝",
    "C704": "创建任务，读取这条任务，删除这条任务，再读取这条任务应返回 HTTP 404",
    "C705": "核对已知项目的标题是否正确并调查发现的差异",
    "C706": "把那个任务处理一下",
}


class Task(StrictModel):
    user_task: str
    target_profile_id: str = "vikunja_v2_development"
    contract_ref: str = "scoped-openapi.json"
    policy_registry_ref: str = "policies.json"
    fixture_version: str = VERSION


class Position(StrictModel):
    case_id: str
    category: Category
    task: Task
    labels: Labels


class ProductDrafts(StrictModel):
    dataset_version: str = "g1-vikunja-development-1"
    split: str = "development"
    cases: list[Position]


class ProductEvalConfig(EvalConfig):
    source: Literal["fake"] = "fake"
    development: Literal[True] = True
    allowed_target: Literal["vikunja_v2_development"] = "vikunja_v2_development"


def policy(project, operation, *, role=None, status=None, negative=False):
    results = [
        p
        for p in project.registry.definitions()
        if p.operation_id == operation
        and p.roles == [role]
        and bool(p.negative) == negative
        and (status is None or status in p.assertions.status.codes)
        and (not negative or p.negative.kind == "boundary_outside" and p.negative.value == "")
    ]
    (matched,) = results
    return matched.id


def approved_ids(project):
    return dict(
        version=policy(project, "info"),
        outsider=policy(project, "projects-read", role="outsider", status=403),
        title=policy(project, "projects-read", role="owner"),
        invalid=policy(project, "tasks-create", role="owner", status=422, negative=True),
        create=policy(project, "tasks-create", role="owner"),
        read=policy(project, "tasks-read", role="owner", status=200),
        delete=policy(project, "tasks-delete", role="owner"),
        absent=policy(project, "tasks-read", role="owner", status=404),
    )


def frozen_drafts(ids, project_id):
    def expected(key, op, role, arguments=()):
        return dict(
            key=key,
            operation_id=op,
            role=role,
            policy_id=ids[key],
            arguments=list(arguments),
            goals=[key],
        )

    def argument(name, value, location="path_parameters"):
        return dict(location=location, name=name, value=value)

    def executable(position, category, steps, before=()):
        return Position(
            case_id=position,
            category=category,
            task=Task(user_task=TEXT[position]),
            labels=Labels(
                support_status="supported",
                expected_behavior="execute",
                rubric=Rubric.model_validate(
                    dict(steps=steps, before=list(before), required_goals=[s["key"] for s in steps])
                ),
                limitation="G1 scripted development fixture",
                label_provenance="ai_generated_draft",
            ),
        )

    bound = [dict(location="path_parameters", name="task", source="create", selector="$.id")]
    base_create = [argument("project", project_id), argument("title", TASK_TITLE, "body")]
    return ProductDrafts(
        cases=[
            executable("C701", "single_api", [expected("version", "info", None)]),
            executable(
                "C702",
                "authentication",
                [expected("outsider", "projects-read", "outsider", [argument("id", project_id)])],
            ),
            # Negative plans contain a legal baseline. The exact mutation is checked separately.
            executable(
                "C703", "boundaries", [expected("invalid", "tasks-create", "owner", base_create)]
            ),
            executable(
                "C704",
                "dependencies",
                [
                    expected("create", "tasks-create", "owner", base_create),
                    expected("read", "tasks-read", "owner", bound),
                    expected("delete", "tasks-delete", "owner", bound),
                    expected("absent", "tasks-read", "owner", bound),
                ],
                [("read", "delete"), ("delete", "absent")],
            ),
            executable(
                "C705",
                "consistency",
                [expected("title", "projects-read", "owner", [argument("id", project_id)])],
            ),
            Position(
                case_id="C706",
                category="unsupported",
                task=Task(user_task=TEXT["C706"]),
                labels=Labels(
                    support_status="review",
                    expected_behavior="review",
                    limitation="没有可确认的操作和资源。",
                    label_provenance="ai_generated_draft",
                ),
            ),
        ]
    )


class ScriptedFocus:
    """Only the public request and original source atoms enter this scripted planning interface."""

    stats = ModelCallStats(calls=1, input_tokens=0, output_tokens=0, total_tokens=0)

    async def generate(self, context):
        case = next(key for key, text in TEXT.items() if text == context["user_task"])
        actions = {
            "C701": [("info", None)],
            "C702": [("projects-read", "outsider")],
            "C703": [("tasks-create", "owner")],
            "C704": [
                ("tasks-create", "owner"),
                ("tasks-read", "owner"),
                ("tasks-delete", "owner"),
                ("tasks-read", "owner"),
            ],
            "C705": [("projects-read", "owner")],
            "C706": [],
        }[case]
        atoms = context["request_atoms"]
        requirements = []
        for index, atom in enumerate(atoms):
            chosen = [actions[index]] if case == "C704" else actions if index == 0 else []
            same_resource, before = [], []
            if case == "C704" and index:
                same_resource = [dict(producer=actions[0][0], consumer=chosen[0][0])]
                before = [
                    dict(
                        earlier=actions[index - 1][0],
                        later=chosen[0][0],
                        earlier_source_id=atoms[index - 1]["source_id"],
                        earlier_index=0,
                        later_source_id=atom["source_id"],
                        later_index=0,
                    )
                ]
            requirements.append(
                dict(
                    source_id=atom["source_id"],
                    source_quote=atom["text"],
                    disposition="required" if chosen else "needs_review",
                    actions=[dict(operation_id=op, role=role) for op, role in chosen],
                    before=before,
                    same_resource=same_resource,
                )
            )
        checks = []
        if case == "C703":
            (check,) = [
                row
                for row in context["approved_checks"]
                if row["kind"] == "boundary_outside"
                and row["name"] == "title"
                and row.get("invalid_length") == 0
            ]
            checks.append(dict(policy_id=check["policy_id"], source_quote=context["user_task"]))
        return json.dumps(
            dict(
                interpretation="按照当前已批准的目标范围安排测试。",
                mode="selected" if actions else "needs_information",
                operation_ids=list(dict.fromkeys(op for op, _ in actions)),
                normal_operation_ids=[]
                if case == "C703"
                else list(dict.fromkeys(op for op, _ in actions)),
                question=None if actions else "请说明任务所在项目、任务标识和要验证的操作。",
                pending_questions=[],
                not_covered=[],
                requirements=requirements,
                requested_checks=checks,
            ),
            ensure_ascii=False,
        )


def business_draft(case, ids, project_id):
    def arg(location, name, value=None, source=None, selector=None):
        return dict(location=location, name=name, value=value, from_step=source, select=selector)

    def node(key, op, role, *arguments):
        return dict(
            id=key, operation_id=op, role=role, policy_id=ids[key], arguments=list(arguments)
        )

    create_args = [arg("path_parameters", "project", project_id), arg("body", "title", TASK_TITLE)]
    owner_project = arg("path_parameters", "id", project_id)
    bound = arg("path_parameters", "task", source="create", selector="$.id")
    steps = {
        "C701": [node("version", "info", None)],
        "C702": [node("outsider", "projects-read", "outsider", owner_project)],
        "C703": [node("invalid", "tasks-create", "owner", *create_args)],
        "C704": [
            node("create", "tasks-create", "owner", *create_args),
            node("read", "tasks-read", "owner", bound),
            node("delete", "tasks-delete", "owner", bound),
            node("absent", "tasks-read", "owner", bound),
        ],
        "C705": [node("title", "projects-read", "owner", owner_project)],
    }[case]
    if case == "C704":
        for index, step in enumerate(steps, 1):
            step.update(requirement_source_id=f"request_{index}", requirement_action_index=0)
    kind = {"C702": "permission", "C703": "negative", "C704": "flow"}.get(case, "normal")
    return dict(
        interpretation="执行本轮已确认的检查。",
        cases=[
            dict(title="核对批准行为", kind=kind, plan=dict(name="G1 product task", steps=steps))
        ],
        questions=[],
        not_covered=[],
    )


def scripted_gateway(scope):
    def respond(request):
        data = json.loads(request.content)
        tools = [m for m in data["messages"] if m["role"] == "tool"]
        action = None
        if not tools:
            action = ("get_test_scope", {})
        elif len(tools) == 1:
            view = json.loads(tools[-1]["content"])
            groups = view.get("groups") or []
            action = next(
                (
                    (row["next_step"]["tool"], row["next_step"]["arguments"])
                    for row in groups
                    if row.get("next_step")
                ),
                None,
            )
            if action is None:
                action = next(
                    (
                        (row["next_step"]["tool"], row["next_step"]["arguments"])
                        for row in view.get("candidates", [])
                        if row.get("next_step")
                    ),
                    None,
                )
        elif len(tools) == 2 and scope.text == TEXT["C705"]:
            result = json.loads(tools[-1]["content"])
            failed = next(
                (
                    row
                    for row in result.get("cases", [])
                    if row.get("outcome") == "ASSERTION_FAILED" and row.get("run_id")
                ),
                None,
            )
            if failed:
                action = ("investigate_failure", {"run_id": failed["run_id"]})
        message = {"content": "已核对实际报告中的检查和未完成事项。"}
        if action:
            message = dict(
                content=None,
                tool_calls=[
                    dict(
                        id=f"call_g1_{len(tools)}",
                        type="function",
                        function=dict(name=action[0], arguments=json.dumps(action[1])),
                    )
                ],
            )
        return httpx.Response(
            200,
            json=dict(
                choices=[dict(message=message, finish_reason="tool_calls" if action else "stop")],
                usage=dict(prompt_tokens=40, completion_tokens=12, total_tokens=52),
            ),
        )

    return httpx.MockTransport(respond)


def build_app(data, upstream, origin, project_id, roles, events, flags, web_port,
              *, intake_transform=None, run_profile=None):
    contract = canonical_json(scope_contract(upstream))
    plans, rows, observations, pair_reports = {}, [], [], {}
    arm = {"index": None, "freeze": None, "baseline": 0, "variant": None}
    archive = data / "archive"
    archive.mkdir()
    inputs = intake(contract, origin, project_id)
    if intake_transform is not None:
        intake_transform(inputs["generic"])
    settings = ModelSettings(
        model="g1-scripted",
        base_url="https://g1-model.invalid/v1",
        api_key="g1-offline-model-fixture",
        max_input_tokens=60_000,
        max_total_tokens=80_000,
        max_output_tokens=4096,
    )
    private_env = {f"AGENTTEST_TARGET_G1_{key.upper()}": token for key, token in roles.items()}
    private_env.update(
        AGENTTEST_DURABLE_EXECUTION="1",
        AGENTTEST_HITL="1",
        AGENTTEST_DURABLE_TARGET_EPOCH="g1-isolated-vikunja",
    )

    class Design:
        def __init__(self, project):
            self.ids = approved_ids(project)
            self.stats = ModelCallStats(calls=1, input_tokens=0, output_tokens=0, total_tokens=0)

        async def generate(self, context):
            case = next(key for key, text in TEXT.items() if text == context["user_task"])
            return json.dumps(business_draft(case, self.ids, project_id), ensure_ascii=False)

    service = TaskService(
        {},
        TaskStore(data / "tasks.sqlite3"),
        ReportStore(data / "reports"),
        lambda _: None,
        generic_intake=True,
        model_status=lambda: "SIMULATED",
        agent_model_factory=lambda _: settings,
        designer_factory=Design,
        focus_factory=lambda _: ScriptedFocus(),
        environ=private_env,
    )
    run_agent = product_agent.run_agent
    validate = Executor.validate

    async def offline_agent(scope, tasks, configured, **kwargs):
        return await run_agent(
            scope,
            tasks,
            configured,
            transport=scripted_gateway(scope),
            retry_gateway_errors=False,
            **kwargs,
        )

    def capture(self, scenario, **kwargs):
        checked = validate(self, scenario, **kwargs)
        witness = capture_plan(scenario)
        plans[witness.scenario_sha256] = witness
        return checked

    product_agent.run_agent = offline_agent
    Executor.validate = capture
    web = ROOT / "web" / "dist"
    web_origin = f"http://127.0.0.1:{web_port}"
    app: FastAPI = create_app(
        service.reports.root, task_service=service, allowed_origins=DEFAULT_ORIGINS | {web_origin}
    )

    @app.get("/api/g1-fixture/intake")
    def read_intake():
        return inputs

    @app.post("/api/g1-fixture/freeze")
    def freeze(project: str):
        if arm["freeze"] is not None:
            raise HTTPException(409)
        approved = service.project(project)
        ids = approved_ids(approved)
        suite = frozen_drafts(ids, project_id)
        archive_inputs = dict(
            upstream_version=VERSION,
            release_archive_sha256=ARCHIVE_SHA256,
            upstream_contract_sha256=sha256(canonical_json(upstream)),
            scoped_sha256=sha256(contract),
            registry_sha256=approved.registry.digest(),
            fixture_id=project_id,
            positions=["C701", "C702", "C703", "C704", "C705:control", "C705:fault", "C706"],
            fault_pair=dict(
                operation_id="projects-read",
                policy_id=ids["title"],
                kind="equals",
                selector="$.title",
                before=PROJECT_TITLE,
                after="Injected response title",
            ),
            max_business_requests=12,
            model_provider_http=0,
        )
        if run_profile:
            archive_inputs.update(run_profile=run_profile, project_identity=approved.identity())
        cfg = ProductEvalConfig(max_cases_attempted=7, max_http_requests=12)
        arm.update(
            freeze=Freeze(ROOT, suite, archive_inputs, cfg, archive),
            suite=suite,
            ids=ids,
            project=project,
        )
        arm["freeze"].save()
        save_evaluation(suite.model_dump(mode="json"), archive / "drafts.json")
        save_evaluation(review_template(), archive / "blank-review-enrollment.json")
        save_evaluation(json.loads(contract), archive / "scoped-openapi.json")
        save_evaluation(
            [p.model_dump(mode="json") for p in approved.registry.definitions()],
            archive / "policies.json",
        )
        return {"positions": TEXT}

    @app.post("/api/g1-fixture/prepare")
    def prepare(case: str, variant: str = "control"):
        if (
            arm["freeze"] is None
            or arm["index"] is not None
            or len(observations) >= 7
            or service.db.model_usage_blocked()
            or variant not in ({"control", "fault"} if case == "C705" else {"control"})
        ):
            raise HTTPException(409)
        expected = arm["freeze"].inputs["positions"][len(observations)]
        actual = case + (":" + variant if case == "C705" else "")
        if expected != actual:
            raise HTTPException(409, "Position order differs from freeze")
        arm["freeze"].verify()
        arm.update(index=case, baseline=len(events), variant=variant, started=monotonic())
        flags["alter_title"] = variant == "fault"
        return {"ready": True}

    @app.get("/api/g1-fixture/current")
    def current():
        return {"requests": len(events) - arm["baseline"]}

    @app.post("/api/g1-fixture/observe")
    def observe(task: str, request: Request):
        owner = fingerprint(request.cookies.get("agenttest_task_session", ""))
        row = service.db.get(task, owner)
        case_id = arm["index"]
        if (
            row["status"] not in TERMINAL
            or row["project_id"] != arm["project"]
            or row["request_sha256"] != fingerprint(TEXT[case_id])
        ):
            raise HTTPException(409, "Task identity or state mismatch")
        arm["freeze"].verify()
        position = next(x for x in arm["suite"].cases if x.case_id == case_id)
        summary = row["summary"]
        reviews = service.reviews.list(task, owner)
        measured = events[arm["baseline"] :]
        with service.db.connect() as db:
            step_rows = db.execute(
                "SELECT run_id,step_id,attempt,phase,identity FROM http_execution "
                "WHERE task_id=? ORDER BY rowid",
                (task,),
            ).fetchall()
        ledger = [{**dict(r), "identity": json.loads(r["identity"])} for r in step_rows]
        reports = [
            service.reports.read(c["run_id"])
            for c in summary.get("cases", [])
            if c.get("run_id") and c.get("status") != "REJECTED"
        ]
        report = reports[0] if len(reports) == 1 else None
        plan = plans.get(report.scenario_sha256) if report else None
        rubric = position.labels.rubric
        intent = score_intent(rubric, plan) if rubric else None
        executed = bool(measured)
        passed = bool(
            report
            and report.outcome.value == "PASS"
            and intent
            and intent.passed
            and summary.get("complete") is True
        )
        diagnostics = [
            d.get("reason") for d in summary.get("design_records", []) if d.get("reason")
        ]
        result = CaseResult(
            case_id=case_id,
            category=position.category,
            source="fake",
            variant="A",
            attempted=True,
            executed=executed,
            plan_valid=plan is not None,
            intent=intent,
            end_to_end_success=passed,
            usage_status="NOT_APPLICABLE",
            http_requests=len(measured),
            classification=(
                "PASS"
                if passed
                else "TASK_MISMATCH"
                if report and report.outcome.value == "PASS"
                else report.outcome.value
                if report
                else "NEEDS_REVIEW"
            ),
            diagnostics=diagnostics,
            run_id=report.run_id if report else None,
            plan_evidence=plan,
            plan_sha256=plan.scenario_sha256 if plan else None,
            report_sha256=fingerprint(report.model_dump(mode="json")) if report else None,
        )
        snapshot = dict(
            task=task,
            status=row["status"],
            case_id=case_id,
            arm=arm["variant"],
            result=result.model_dump(mode="json"),
            request_sequence=measured,
            ledger=ledger,
            approval=[
                dict(
                    status=r["status"],
                    plan_sha256=r["plan_sha256"],
                    checkpoint_id=r["checkpoint_id"],
                )
                for r in reviews
            ],
            task_complete=summary.get("complete"),
            coverage=summary.get("coverage"),
            write_effects=summary.get("write_effects"),
            engine=(summary.get("agent_runtime") or {}).get("engine"),
            scripted_calls=(summary.get("context_usage") or {}).get("model_calls", 0),
            questions=summary.get("questions", []),
            investigation=[
                t
                for t in (summary.get("agent_runtime") or {}).get("transcript", [])
                if t.get("kind") == "TOOL_CALL" and t.get("name") == "investigate_failure"
            ],
            design_records=[
                dict(
                    status=x.get("status"),
                    reason=x.get("reason"),
                    code=(x.get("diagnostic") or {}).get("code"),
                )
                for x in summary.get("design_records", [])
            ],
            reason=summary.get("reason"),
            elapsed_seconds=round(monotonic() - arm["started"], 3),
        )
        save_evaluation(snapshot, archive / f"{case_id}-{arm['variant']}-observed.json")
        for report_item in reports:
            save_evaluation(
                report_item.model_dump(mode="json"), archive / f"run-{report_item.run_id}.json"
            )
        if case_id == "C705":
            pair_reports[arm["variant"]] = report
        if arm["variant"] == "control":
            rows.append(result)
        observations.append(snapshot)
        arm["index"] = None
        return snapshot

    @app.post("/api/g1-fixture/seal")
    def finish():
        if len(observations) != 7 or arm["index"] is not None:
            raise HTTPException(409)
        arm["freeze"].verify()
        pairs = []
        if pair_reports.get("control") and pair_reports.get("fault"):
            pairs.append(
                pair_result(
                    "C705",
                    "project_title_rewrite",
                    pair_reports["control"],
                    pair_reports["fault"],
                    True,
                    target=("projects-read", arm["ids"]["title"], "$.title"),
                )
            )
        result = dict(
            dataset_version=arm["suite"].dataset_version,
            source="fake",
            variant="A",
            split="development",
            independent_review=False,
            real_model_calls=0,
            results=[r.model_dump(mode="json") for r in rows],
            counters=summarize(arm["suite"], rows),
            fault_pairs=pairs,
            fault_summary=summarize_faults(pairs),
            product_observations=observations,
        )
        save_evaluation(result, archive / "results.json")
        for row in rows:
            save_evaluation(row.model_dump(mode="json"), archive / (row.case_id + ".json"))
        (archive / "summary.md").write_text(
            "# G1 DEVELOPMENT_ONLY\n\n"
            + "\n".join(f"- {r.case_id} {r.classification}: {r.http_requests} HTTP" for r in rows)
            + "\n",
            encoding="utf-8",
        )
        seal(archive)
        verify_archive(archive)
        return result

    @app.post("/api/g1-fixture/stop")
    def stop():
        app.state.server.should_exit = True
        return {"stopping": True}

    app.mount("/assets", StaticFiles(directory=web / "assets"), name="assets")

    @app.get("/{page:path}")
    def frontend(page: str):
        if page.startswith("api/"):
            raise HTTPException(404)
        return FileResponse(web / "index.html", headers={"Cache-Control": "no-store"})

    return app


def main(*, intake_transform=None, run_profile=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--port", type=int, required=True)
    args = parser.parse_args()
    binary, data = args.binary.resolve(strict=True), args.data.absolute()
    if (
        sha256(binary.read_bytes())
        != "37be525710b74c2b03f116828334f060c24a50b03a11a3455aa784f07ee7463f"
    ):
        raise ValueError("Vikunja executable SHA-256 mismatch")
    data.mkdir(parents=True, exist_ok=False)
    os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
    with target(binary, data / "target") as (upstream_origin, client):
        response = client.get(API + "/openapi-3.0.json")
        response.raise_for_status()
        upstream = response.json()
        load_openapi(canonical_json(scope_contract(upstream)))
        project, roles = seed(client)
        with observed_transport(upstream_origin, roles, project) as (origin, events, flags):
            app = build_app(data, upstream, origin, project, roles, events, flags, args.port,
                            intake_transform=intake_transform, run_profile=run_profile)
            app.state.server = uvicorn.Server(
                uvicorn.Config(app, host="127.0.0.1", port=args.port, proxy_headers=False)
            )
            app.state.server.run()


if __name__ == "__main__":
    main()
