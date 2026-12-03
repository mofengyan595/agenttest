"""Two contract families through the session-owned saved-test batch API."""

import json
import secrets
from pathlib import Path
from uuid import uuid4

import httpx
import pytest
from test_resource_lifecycle import lifecycle_project, plan
from test_task_service import settle

from agenttest.dsl import Scenario
from agenttest.generic_intake import GenericSetup, IntakeOperation, IntakeRole
from agenttest.main import create_app
from agenttest.project_intake import IntakeInput
from agenttest.report import Outcome, ReportStore, fingerprint
from agenttest.safety import ResourceCreation
from agenttest.task_service import TaskService
from agenttest.task_store import TaskConflict, TaskStore

BEARER_ENV = "AGENTTEST_TARGET_R1_BEARER"


def material(write):
    if write:
        project, setup = lifecycle_project()
        document = json.loads(project.document)
        document["components"] = {"securitySchemes": {"jobsBearer": {"type": "http",
                                                                    "scheme": "bearer"}}}
        document["security"] = [{"jobsBearer": []}]
        setup.operations[0].creation = ResourceCreation(id_selector="$.id",
            fresh_resource_basis="Isolated fixture always allocates a new resource.")
        setup.roles = [IntakeRole(alias="owner", bearer_env=BEARER_ENV)]
        scenario = plan()
        for operation, step in zip(setup.operations, scenario.steps):
            operation.role = step.role = "owner"
        return json.dumps(document), setup, scenario
    fixture = Path(__file__).parent / "fixtures/g3-storage.openapi.json"
    return (fixture.read_text(encoding="utf-8"),
            GenericSetup(base_url="http://127.0.0.1:18998", isolated_confirmed=True, assisted=True,
                operations=[IntakeOperation(operation_id="checkHealth", alias="健康状态",
                                            statuses=[200])]),
            Scenario.model_validate(dict(name="health", steps=[dict(id="health",
                operation_id="checkHealth", policy_id="web_rule_1")])))


async def verified_source(svc, project, scenario, transport):
    from agenttest.workflow import FakeLLM, Workflow, WorkflowBudget

    text = "使用隔离夹具核对批准的行为"
    task_id = uuid4().hex
    row, _ = svc.db.create(task_id, "owner", uuid4().hex, project.registration.id,
                           project.identity(), fingerprint(text), "RUNNING",
                           dict(mode="MODEL_DESIGNED"))
    report = await Workflow(project.document, project.target, project.registry, FakeLLM(""),
        svc.reports, transport=transport, environ=svc.environ, task_mode="model_designed",
        user_task=text,
        prepared_plan=scenario, budget=WorkflowBudget(max_model_calls=0)).run()
    assert report.outcome == Outcome.PASS and report.workflow_completed, report.reason
    case = dict(title="已验证的隔离回归", run_id=report.run_id)
    svc.product.retain(row, text, scenario, project, report, case)
    svc.db.transition(task_id, "owner", "RUNNING", "FINISHED",
                      summary=dict(mode="MODEL_DESIGNED", cases=[case]))
    svc.export_regression(task_id, "owner", report.run_id)
    return dict(task_id=task_id, run_id=report.run_id)


@pytest.mark.asyncio
@pytest.mark.parametrize("write", [False, True])
async def test_batches_scope_drift_and_write_boundaries(tmp_path, monkeypatch, write):
    pytest.importorskip("langgraph")
    document, setup, scenario = material(write)
    fixture_bearer = secrets.token_urlsafe(24)
    svc = TaskService({}, TaskStore(tmp_path / "tasks.sqlite3"), ReportStore(tmp_path / "reports"),
                      lambda _: pytest.fail("Fixed execution must not plan"),
                      generic_intake=True, environ={BEARER_ENV: fixture_bearer} if write else {})
    requests, issued = [], []
    resources = {"foreign": "ready"}
    flags = {"fail": False, "unknown": False}

    def target(request):
        if write:
            assert request.headers["authorization"] == "Bearer " + fixture_bearer
        requests.append((request.method, request.url.path))
        if request.method == "POST":
            key = f"job_{len(issued)}"
            issued.append(key)
            resources[key] = "ready"
            if flags["unknown"]:
                raise httpx.ReadTimeout("fixture uncertain after write", request=request)
            return httpx.Response(201, json={"id": key})
        if not write:
            return httpx.Response(500 if flags["fail"] else 200, json={})
        key = request.url.path.rsplit("/", 1)[-1]
        if request.method == "DELETE":
            assert key != "foreign"
            del resources[key]
            return httpx.Response(204)
        return httpx.Response(200, json={"state": "bad" if flags["fail"] else resources[key]})

    # Bind the HTTP dispatch seam to two local recorders. The default pytest network ban remains.
    monkeypatch.setattr(httpx, "AsyncHTTPTransport", lambda **_: httpx.MockTransport(target))
    try:
        saved = svc.intake.save(IntakeInput(name="Isolated asset authority", document=document,
                                          generic=setup, confirmed=True), "owner")
        project_id = saved["id"]
        project = svc.project(project_id)
        refs = [await verified_source(svc, project, scenario, httpx.MockTransport(target))
                for _ in range(2)]
        baseline = len(requests)
        app = create_app(svc.reports.root, task_service=svc)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                     base_url="http://127.0.0.1:8000") as client:
            # A different browser session may neither start nor retrieve the owner's assets.
            csrf = (await client.get("/api/task-session")).json()["csrf_token"]
            assert (await client.post("/api/saved-tests/batch", json={
                "assets": refs, "submission_id": uuid4().hex})).status_code == 403
            assert (await client.post("/api/saved-tests/batch", headers={"x-agenttest-csrf": csrf},
                json={"assets": refs, "submission_id": uuid4().hex})).status_code == 404
        assert len(requests) == baseline
        assert svc.saved.list("different-owner") == []
        assert all(item["batch_available"] and item["version"]["policy_sha256"]
                   for item in svc.saved.list("owner"))
        selected = [(r["task_id"], r["run_id"]) for r in refs]
        if write:
            svc.hitl = ()
            with pytest.raises(TaskConflict, match="FIXED_HITL_APPROVAL_REQUIRED"):
                await svc.saved.submit_batch("owner", selected, uuid4().hex)
            assert len(requests) == baseline
            svc.hitl = None
        key = uuid4().hex
        async with svc._serial:
            batch = await svc.saved.submit_batch("owner", selected, key)
            assert (await svc.saved.submit_batch("owner", selected, key))["id"] == batch["id"]
        settled = await settle(svc, batch["id"], "owner")
        result = settled["summary"]
        assert result["fixed_regression_passed"], result
        assert result["fixed_counts"] == dict(passed=2, failed=0, blocked=0, not_run=0, running=0)
        assert result["context_usage"]["model_calls"] == 0
        assert result["context_usage"]["requests"] == baseline
        assert all(item["history"][0]["task_id"] == batch["id"] for item in svc.saved.list("owner"))
        if write:
            assert resources == {"foreign": "ready"} and len(set(issued)) == 4
            for item in result["fixed_results"]:
                assert item["cleanup_status"] == "PROVEN"
                report = svc.reports.read(item["run_id"])
                assert report.resource_lifecycle[0]["owner_run_id"] == report.run_id
                assert fixture_bearer not in report.model_dump_json()
                files = svc.saved.directory(item["source_task_id"], item["source_run_id"])
                assert all(fixture_bearer.encode() not in path.read_bytes()
                           for path in files.iterdir())

        flags["fail"] = True
        failure = await svc.saved.submit_batch("owner", selected, uuid4().hex)
        failed = (await settle(svc, failure["id"], "owner"))["summary"]
        assert failed["fixed_counts"]["failed"] == 2 and not failed["fixed_regression_passed"]
        assert resources == {"foreign": "ready"}
        if write:
            flags["unknown"] = True
            before = len(requests)
            unknown = await svc.saved.submit_batch("owner", selected, uuid4().hex)
            blocked = await settle(svc, unknown["id"], "owner")
            assert blocked["status"] == "NEEDS_REVIEW"
            assert [item["status"] for item in blocked["summary"]["fixed_results"]] == [
                "BLOCKED", "NOT_RUN"]
            assert requests[before:] == [("POST", "/jobs")]

        before = len(requests)
        async with svc._serial:
            drift = await svc.saved.submit_batch("owner", selected, uuid4().hex)
            changed = setup.model_copy(update={"max_requests": setup.max_requests + 1})
            svc.intake.save(IntakeInput(name=saved["name"], document=document,
                generic=changed, confirmed=True, version=saved["version"]), "owner", project_id)
        blocked = await settle(svc, drift["id"], "owner")
        assert blocked["status"] == "NEEDS_REVIEW" and len(requests) == before
        assets = svc.saved.list("owner")
        assert all(not asset["available"] and "TARGET_AUTHORIZATION" in {
            change["field"] for change in asset["differences"]} for asset in assets)
    finally:
        await svc.close()
