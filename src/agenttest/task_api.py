"""Session-protected local task API; browser inputs cannot supply targets or approvals."""

import asyncio
import hmac
import io
import json
import re
import secrets
import time
import zipfile

from fastapi import HTTPException, Request, Response
from fastapi.responses import StreamingResponse
from pydantic import Field

from agenttest.generic_intake import GenericSetup
from agenttest.human_review import ReviewDecision
from agenttest.openapi_subset import MAX_SELECTED, openapi_catalogue, preview_openapi_subset
from agenttest.plan_json import bounded_json
from agenttest.report import fingerprint
from agenttest.safety import StrictModel
from agenttest.task_store import TERMINAL, TaskConflict


class TaskSubmission(StrictModel):
    project_id: str = Field(pattern=r"^[a-z][a-z0-9_-]{0,39}$")
    user_task: str = Field(default="", max_length=2000)
    submission_id: str = Field(pattern=r"^[0-9a-f]{32}$")
    suite: bool = False
    parent_task_id: str | None = Field(default=None, pattern=r"^[0-9a-f]{32}$")
    replace_pending: bool = False


class StartRequest(StrictModel):
    plan_version: int = Field(ge=1)


class ExportRequest(StrictModel):
    run_id: str = Field(pattern=r"^[0-9a-f]{32}$")


class ContractIntakeRequest(StrictModel):
    document: str = Field(default="", max_length=1_000_000)
    project_id: str | None = Field(default=None, pattern=r"^[a-z][a-z0-9_-]{0,39}$")
    generic: GenericSetup | None = None


class ContractSelectionRequest(StrictModel):
    document: str = Field(min_length=1, max_length=1_000_000)
    selection: list[str] | None = Field(default=None, min_length=1, max_length=MAX_SELECTED)


class SavedTestReference(ExportRequest):
    task_id: str = Field(pattern=r"^[0-9a-f]{32}$")


class FixedRunRequest(SavedTestReference):
    submission_id: str = Field(pattern=r"^[0-9a-f]{32}$")


class FixedBatchRequest(StrictModel):
    assets: list[SavedTestReference] = Field(min_length=2, max_length=10)
    submission_id: str = Field(pattern=r"^[0-9a-f]{32}$")


class PermissionAnswer(StrictModel):
    question_id: str = Field(pattern=r"^question_[0-9a-f]{20}$")
    status: int = Field(ge=400, le=499)
    project_version: int = Field(ge=1)


async def body(request, model, limit=12_000, *, scoped_intake=False):
    if request.headers.get("content-type", "").split(";")[0] != "application/json":
        raise HTTPException(415, "JSON required")
    data = bytearray()
    async for part in request.stream():
        if len(data) + len(part) > limit:
            raise HTTPException(413, "Task input too large")
        data.extend(part)
    try:
        payload = bounded_json(data.decode("utf-8"), limit)
    except (ValueError, TypeError, RecursionError):
        if scoped_intake and len(data) > 1_100_000:
            raise HTTPException(413, "Task input too large") from None
        raise HTTPException(422, "Task input rejected") from None
    if scoped_intake and len(data) > 1_100_000:
        if not isinstance(payload, dict) or not isinstance(payload.get("contract_subset"), dict):
            raise HTTPException(413, "Task input too large")
    try:
        return model.model_validate(payload)
    except (ValueError, TypeError, RecursionError):
        raise HTTPException(422, "Task input rejected") from None


def install_task_api(app, service):
    from agenttest.main import run_contract_import

    sessions = {}

    def enabled():
        if service is None:
            raise HTTPException(503, "Task execution is not configured")
        return service

    def owner(request, mutate=False):
        enabled()
        session = sessions.get(request.cookies.get("agenttest_task_session", ""))
        if session is None or session[2] < time.monotonic():
            raise HTTPException(401, "Local task session required")
        if mutate and not hmac.compare_digest(
                request.headers.get("x-agenttest-csrf", "").encode(), session[1].encode()):
            raise HTTPException(403, "Local task session verification failed")
        return session[0]

    def lookup(task_id, who):
        try:
            return enabled().task_view(enabled().db.get(task_id, who))
        except KeyError:
            raise HTTPException(404, "Task not found") from None

    @app.get("/api/task-session")
    async def session(request: Request, response: Response):
        enabled()
        now = time.monotonic()
        for key in [key for key, value in sessions.items() if value[2] < now]:
            del sessions[key]
        cookie = request.cookies.get("agenttest_task_session", "")
        if cookie in sessions:
            response.headers["Cache-Control"] = "no-store"
            return dict(csrf_token=sessions[cookie][1])
        if len(sessions) >= 64:
            raise HTTPException(429, "Local session limit reached")
        # The opaque HttpOnly bearer survives a local service restart; only its hash is in SQLite.
        cookie = cookie if re.fullmatch(r"[A-Za-z0-9_-]{43}", cookie) else secrets.token_urlsafe(32)
        csrf = secrets.token_urlsafe(32)
        sessions[cookie] = (fingerprint(cookie), csrf, now + 3600)
        response.set_cookie("agenttest_task_session", cookie, httponly=True, samesite="strict",
                            max_age=365 * 24 * 3600, path="/api")
        response.headers["Cache-Control"] = "no-store"
        return dict(csrf_token=csrf)

    @app.get("/api/projects")
    def projects(request: Request):
        owner(request)
        return dict(projects=enabled().project_list())

    @app.get("/api/project-intake")
    def intake(request: Request):
        owner(request)
        svc = enabled()
        return dict(projects=svc.intake.list(), profiles=svc.intake.profiles(),
                    registered_projects=svc.intake.registered(),
                    model_source=svc.model_status(),
                    model_usage_blocked=svc.db.model_usage_blocked(),
                    generic_intake=svc.generic_intake,
                    execution_target=("SYNTHETIC_MEMORY" if svc.synthetic
                                      else "AUTHORIZED_TEST_ENVIRONMENT"))

    @app.post("/api/project-intake/analyze")
    async def analyze_project(request: Request):
        owner(request, True)
        if not enabled().generic_intake:
            raise HTTPException(409, "Generic intake requires the configured workspace")
        payload = await body(request, ContractIntakeRequest, 2_000_000)
        from agenttest.generic_intake import analyze_contract
        from agenttest.project_inventory import inventory

        try:
            document = payload.document
            if not document and payload.project_id:
                document = enabled().intake.record(payload.project_id)["document"]
            contract = enabled().intake.document(document)
            result = dict(operations=analyze_contract(contract), execution_authorized=False,
                          model_calls=0, http_requests=0)
            if payload.generic is not None:
                result['inventory'] = inventory(contract, payload.generic, enabled().environ)
            return result
        except (ValueError, OSError, KeyError):
            raise HTTPException(422, "Invalid or unsupported OpenAPI document") from None

    @app.post("/api/project-intake/contract-scope")
    async def contract_scope(request: Request):
        owner(request, True)
        svc = enabled()
        if not svc.generic_intake:
            raise HTTPException(409, "Generic intake requires the configured workspace")
        payload = await body(request, ContractSelectionRequest, 2_100_000)
        if svc.private_input_guard(payload.document):
            raise HTTPException(422, dict(code="PROJECT_CREDENTIAL_LITERAL"))
        try:
            if payload.selection is None:
                return await run_contract_import(openapi_catalogue, payload.document)
            return await run_contract_import(preview_openapi_subset, payload.document,
                                             payload.selection)
        except ValueError as exc:
            code = getattr(getattr(exc, "diagnostic", None), "code",
                           "OPENAPI_SUBSET_DOCUMENT_INVALID")
            raise HTTPException(422, dict(code=code)) from None

    @app.post("/api/project-intake", status_code=201)
    async def save_project(request: Request):
        return await save_intake(request)

    @app.post("/api/project-intake/{project_id}")
    async def update_project(project_id: str, request: Request):
        return await save_intake(request, project_id)

    async def save_intake(request, project_id=None):
        from agenttest.project_intake import IntakeInput

        who = owner(request, True)
        payload = await body(request, IntakeInput, 2_200_000, scoped_intake=True)
        try:
            return await run_contract_import(enabled().intake.save, payload, who, project_id)
        except TaskConflict as exc:
            if str(exc) == "OPENAPI_SUBSET_PREVIEW_CHANGED":
                raise HTTPException(409, dict(code=str(exc))) from None
            if str(exc) == "PROJECT_LIMIT_REACHED":
                raise HTTPException(409, "当前工作空间已接入100个项目，请联系操作员建立新的独立"
                                    "工作空间；现有记录会保留。") from None
            raise HTTPException(409, "项目版本已变化，请重新检查并确认当前配置。") from None
        except KeyError:
            raise HTTPException(422, "服务端没有此授权配置，请重新选择。") from None
        except ValueError as exc:
            code = getattr(getattr(exc, "diagnostic", None), "code", str(exc))
            if code in {"CSV_HEADER_EVIDENCE_REQUIRED", "CSV_ASSERTION_COLUMN_UNKNOWN"}:
                raise HTTPException(422, dict(code=code, fields=exc.diagnostic.fields)) from None
            public_codes = {
                "SELECT_UNIQUE_OPERATIONS", "ISOLATED_ENVIRONMENT_CONFIRMATION_REQUIRED",
                "TARGET_AUTHORIZATION_REQUIRED", "WRITE_AUTHORIZATION_REQUIRED",
                "ROLE_NOT_CONFIGURED", "PROTECTED_OPERATION_REQUIRES_ROLE",
                "LOGIN_IDENTITY_MISMATCH", "LOGIN_CONFIGURATION_REQUIRED",
                "RESOURCE_SOURCE_NOT_SELECTED", "RESOURCE_DEPENDENCY_CYCLE",
                "RESOURCE_ROLE_RELATION_REQUIRED", "REQUIRED_ARGUMENT_MISSING",
                "ARGUMENT_NOT_IN_CONTRACT", "PROJECT_CREDENTIAL_LITERAL", "OPENAPI_VALUE_TYPE",
                "OPENAPI_VALUE_ENUM", "OPENAPI_VALUE_LENGTH", "OPENAPI_VALUE_BOUND"}
            if code in public_codes or code in {"OPENAPI_SUBSET_NOT_IMPORTABLE",
                                               "OPENAPI_SUBSET_CONFIRMATION_REQUIRES_SOURCE"}:
                raise HTTPException(422, dict(code=code)) from None
            raise HTTPException(422,
                "无法保存：请检查项目名称、有效的 OpenAPI 文档及凭据配置。") from None
        except OSError:
            raise HTTPException(422,
                "无法保存：请检查项目名称、有效的 OpenAPI 文档及凭据配置。") from None

    @app.get("/api/tasks")
    def tasks(request: Request):
        return dict(tasks=[enabled().task_view(t) for t in enabled().db.list(owner(request))])

    @app.get("/api/saved-tests")
    def saved_tests(request: Request):
        return dict(tests=enabled().saved.list(owner(request)))

    @app.post("/api/saved-tests/run", status_code=202)
    async def fixed_run(request: Request):
        who = owner(request, True)
        payload = await body(request, FixedRunRequest)
        try:
            return await enabled().saved.submit(who, payload.task_id, payload.run_id,
                                                 payload.submission_id)
        except (TaskConflict, ValueError, OSError):
            raise HTTPException(409,
                "需使用配置未变化且具备完整准备与清理的写测试，或受支持的只读测试。") from None
        except KeyError:
            raise HTTPException(404, "Saved test not found") from None

    @app.post("/api/saved-tests/batch", status_code=202)
    async def fixed_batch(request: Request):
        who = owner(request, True)
        payload = await body(request, FixedBatchRequest)
        try:
            return await enabled().saved.submit_batch(who,
                [(a.task_id, a.run_id) for a in payload.assets], payload.submission_id)
        except TaskConflict as exc:
            raise HTTPException(409, detail={"code": str(exc)}) from None
        except KeyError:
            raise HTTPException(404, detail={"code": "SAVED_TEST_NOT_FOUND"}) from None
        except (ValueError, OSError):
            raise HTTPException(409, detail={"code": "REGRESSION_REVALIDATION_REQUIRED"}) from None

    @app.post("/api/tasks", status_code=202)
    async def submit(request: Request):
        who = owner(request, True)
        payload = await body(request, TaskSubmission)
        try:
            result = await enabled().submit(who, payload.project_id, payload.user_task,
                payload.submission_id, suite=payload.suite, parent=payload.parent_task_id,
                replace_pending=payload.replace_pending)
            return enabled().task_view(result)
        except TaskConflict as exc:
            code = str(exc)
            if code in {"TASK_CATALOG_LIMIT", "HITL_DURABLE_AGENT_REQUIRED"}:
                raise HTTPException(409, detail={"code": code}) from None
            raise HTTPException(409, "Task submission or context conflict") from None
        except (ValueError, OSError):
            raise HTTPException(422, "Project or task requires review") from None
        except KeyError:
            raise HTTPException(404, "Parent task not found") from None

    @app.get("/api/tasks/{task_id}")
    def task(task_id: str, request: Request):
        return lookup(task_id, owner(request))

    @app.get("/api/tasks/{task_id}/timeline")
    def timeline(task_id: str, request: Request):
        who = owner(request)
        lookup(task_id, who)
        return dict(events=enabled().db.events(task_id, who, latest=True))

    @app.get("/api/tasks/{task_id}/recovery")
    async def recovery_status(task_id: str, request: Request):
        who = owner(request)
        lookup(task_id, who)
        return await enabled().recovery_status(task_id, who)

    @app.post("/api/tasks/{task_id}/resume")
    async def resume(task_id: str, request: Request):
        who = owner(request, True)
        lookup(task_id, who)
        try:
            return await enabled().resume(task_id, who)
        except TaskConflict as exc:
            raise HTTPException(409, str(exc)) from None
        except ImportError:
            raise HTTPException(409, "DURABLE_CHECKPOINTER_UNAVAILABLE") from None

    @app.get("/api/tasks/{task_id}/reviews")
    async def task_reviews(task_id: str, request: Request):
        who = owner(request)
        lookup(task_id, who)
        return dict(reviews=enabled().review_records(task_id, who),
                    recovery=await enabled().recovery_status(task_id, who))

    @app.get("/api/tasks/{task_id}/reviews/{review_id}")
    def task_review(task_id: str, review_id: str, request: Request):
        try:
            return enabled().review_records(task_id, owner(request), review_id)
        except KeyError:
            raise HTTPException(404, detail={"code": "REVIEW_NOT_FOUND"}) from None

    @app.post("/api/tasks/{task_id}/reviews/{review_id}/decision")
    async def decide_review(task_id: str, review_id: str, request: Request):
        try:
            who = owner(request, True)
            decision = await body(request, ReviewDecision)
        except HTTPException as exc:
            raise HTTPException(exc.status_code, detail={"code": {
                403: "REVIEW_SESSION_FORBIDDEN", 422: "REVIEW_DECISION_INVALID",
            }.get(exc.status_code, "REVIEW_REQUEST_REJECTED")}) from None
        try:
            return await enabled().decide_review(task_id, who, review_id, decision)
        except KeyError:
            raise HTTPException(404, detail={"code": "REVIEW_NOT_FOUND"}) from None
        except TaskConflict as exc:
            raise HTTPException(409, detail={"code": str(exc)}) from None
        except ImportError:
            raise HTTPException(409, detail={"code": "DURABLE_CHECKPOINTER_UNAVAILABLE"}) from None
        except (ValueError, OSError):
            raise HTTPException(422, detail={"code": "REVIEW_DECISION_INVALID"}) from None

    @app.get("/api/tasks/{task_id}/reports/{run_id}")
    def owned_report(task_id: str, run_id: str, request: Request):
        who = owner(request)
        row = lookup(task_id, who)
        summary = row["summary"]
        runs = {summary.get("run_id"), *[c.get("run_id") for c in summary.get("cases", [])]}
        runs.update(item.get("run_id") for item in summary.get("fixed_results", []))
        runs.update((review.get("verification") or {}).get("run_id")
                    for review in enabled().reviews.list(task_id, who))
        if run_id not in runs:
            raise HTTPException(404, "Task report not found")
        from agenttest.report_queries import public_report

        try:
            project = enabled().project(row["project_id"])
            return public_report(enabled().reports.read(run_id), project.registry)
        except (ValueError, OSError, KeyError):
            raise HTTPException(404, "Task report not available") from None

    @app.post("/api/tasks/{task_id}/start")
    async def start(task_id: str, request: Request):
        who = owner(request, True)
        lookup(task_id, who)
        payload = await body(request, StartRequest)
        try:
            return await enabled().start(task_id, who, payload.plan_version)
        except TaskConflict:
            raise HTTPException(409, "Plan is stale or already started") from None

    @app.post("/api/tasks/{task_id}/permission-answer")
    async def answer_permission(task_id: str, request: Request):
        who = owner(request, True)
        payload = await body(request, PermissionAnswer)
        try:
            return enabled().intake.answer_permission(task_id, who, payload.question_id,
                                                      payload.status, payload.project_version)
        except TaskConflict:
            raise HTTPException(409, "规则或项目版本已变化，请重新核对。") from None
        except (ValueError, KeyError, OSError):
            raise HTTPException(422, "只可确认本项目当前补问中明确列出的只读身份预期。") from None

    @app.post("/api/tasks/{task_id}/cancel")
    async def cancel(task_id: str, request: Request):
        who = owner(request, True)
        lookup(task_id, who)
        return await enabled().cancel(task_id, who)

    @app.post("/api/tasks/{task_id}/regression")
    async def regression(task_id: str, request: Request):
        from agenttest.regression import read_regression_bundle

        who = owner(request, True)
        lookup(task_id, who)
        payload = await body(request, ExportRequest)
        try:
            directory = enabled().export_regression(task_id, who, payload.run_id)
            _, _, files = read_regression_bundle(directory)
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as archive:
                for name, contents in files.items():
                    archive.writestr(name, contents)
        except (TaskConflict, ValueError, OSError, KeyError):
            raise HTTPException(409, "Regression export requires an unchanged completed run"
                                ) from None
        return Response(data.getvalue(), media_type="application/zip",
            headers={"Content-Disposition": 'attachment; filename="agenttest-regression.zip"',
                     "Cache-Control": "no-store"})

    @app.post("/api/tasks/{task_id}/save-test")
    async def save_test(task_id: str, request: Request):
        who = owner(request, True)
        lookup(task_id, who)
        payload = await body(request, ExportRequest)
        try:
            enabled().export_regression(task_id, who, payload.run_id)
            return dict(saved=True, task_id=task_id, run_id=payload.run_id,
                        model_source="DISABLED_FOR_FIXED_RUN")
        except (TaskConflict, ValueError, OSError, KeyError):
            raise HTTPException(409, "Complete unchanged lifecycle or read-only run required"
                                ) from None

    @app.get("/api/tasks/{task_id}/events")
    async def events(task_id: str, request: Request, after: int = 0):
        who = owner(request)
        lookup(task_id, who)
        try:
            cursor = max(0, after, int(request.headers.get("last-event-id", "0")))
            if cursor > 2**63 - 1:
                raise ValueError("Invalid cursor")
        except ValueError:
            raise HTTPException(422, "Invalid event cursor") from None

        async def stream():
            nonlocal cursor
            deadline = time.monotonic() + 30
            while time.monotonic() < deadline:
                rows = enabled().db.events(task_id, who, cursor)
                for event in rows:
                    cursor = event["sequence"]
                    yield f"id: {cursor}\ndata: {json.dumps(event)}\n\n"
                if not rows and lookup(task_id, who)["status"] in TERMINAL:
                    return
                if await request.is_disconnected():
                    return
                if not rows:
                    yield ": waiting\n\n"
                    await asyncio.sleep(0.2)

        return StreamingResponse(stream(), media_type="text/event-stream",
                                 headers={"Cache-Control": "no-store"})
