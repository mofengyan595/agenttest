"""Contract scope preview retains operation semantics and never grants execution authority."""

import json
from pathlib import Path

import httpx
import pytest

from agenttest.contracts import load_openapi
from agenttest.diagnostics import ValidationFailure
from agenttest.main import create_app
from agenttest.openapi_subset import openapi_catalogue, preview_openapi_subset
from agenttest.report import ReportStore
from agenttest.task_service import TaskService
from agenttest.task_store import TaskStore

FIXTURE = Path(__file__).parent / "fixtures/g3-storage.openapi.json"
CREATE = "POST /accounts/{account}/leases"
READ = "GET /lease-views/{lease}"
DELETE = "DELETE /leases/{lease}"


def test_scope_keeps_effective_paths_parameters_media_and_security():
    raw = FIXTURE.read_text(encoding="utf-8")
    source = json.loads(raw)
    catalogue = openapi_catalogue(raw)
    assert len(catalogue["operations"]) == 4
    preview = preview_openapi_subset(raw, [CREATE, READ, DELETE])
    assert preview["importable"] and preview["unresolved"] == []
    assert preview["source_sha256"] == catalogue["source_sha256"]
    assert preview == preview_openapi_subset(raw, [DELETE, READ, CREATE])
    assert "#/components/pathItems/View" in preview["dependencies"]
    contract = load_openapi(preview["document"])
    before = {op.operation_id: op for op in load_openapi(raw).operations}
    after = {op.operation_id: op for op in contract.operations}
    assert set(after) == {"grantLease", "inspectLease", "releaseLease"}
    assert after["grantLease"].path == "/gateway/accounts/{account}/leases"
    assert after["inspectLease"].path == "/queries/v2/lease-views/{lease}"
    assert set(contract.security_schemes) == {"leaseBearer"}
    for key in after:
        assert before[key].model_dump(exclude={"path"}) == after[key].model_dump(exclude={"path"})
    selected = json.loads(preview["document"])
    assert selected["components"]["schemas"]["LeaseRequest"] == source["components"][
        "schemas"]["LeaseRequest"]
    assert "Unused" not in selected["components"]["schemas"]
    assert set(after["grantLease"].responses["201"]["content"]) == {
        "application/json", "application/problem+json"}


@pytest.mark.parametrize("ref,code", [
    ("#/components/schemas/LeaseRequest", None),
    ("#/components/schemas/Absent", "OPENAPI_UNRESOLVED_LOCAL_REFERENCE"),
    ("https://documentation.example.invalid/private.json", "OPENAPI_LOCAL_REFERENCE_REQUIRED"),
    ("file:///private.json", "OPENAPI_LOCAL_REFERENCE_REQUIRED"),
    ("#/paths/~1health/get", "OPENAPI_SUBSET_DEPENDENCY_OUTSIDE_SELECTION"),
])
def test_reference_safety_before_import(ref, code):
    source = json.loads(FIXTURE.read_bytes())
    schema = source["components"]["requestBodies"]["Lease"]["content"]["application/json"]
    schema["schema"]["$ref"] = ref
    raw = json.dumps(source)
    if ref.startswith("#/"):
        preview = preview_openapi_subset(raw, [CREATE])
        assert preview["importable"] == (code is None)
        if code:
            assert code in {item["code"] for item in preview["unresolved"]}
            assert preview["document"] is None
    else:
        with pytest.raises(ValidationFailure, match=code):
            openapi_catalogue(raw)


def test_recursive_and_fanout_limits_apply_only_to_selected_closure():
    source = json.loads(FIXTURE.read_bytes())
    schemas = source["components"]["schemas"]
    schemas["LeaseResult"]["properties"]["next"] = {"$ref": "#/components/schemas/LeaseResult"}
    raw = json.dumps(source)
    assert preview_openapi_subset(raw, ["GET /health"])["importable"]
    preview = preview_openapi_subset(raw, [READ])
    assert not preview["importable"]
    assert preview["unresolved"][0]["code"] == "OPENAPI_LOCAL_REFERENCE_REQUIRED"

    schemas["LeaseResult"] = {"type": "object", "properties": {"tree": {
        "$ref": "#/components/schemas/N0"}}}
    for index in range(13):
        schemas[f"N{index}"] = {"type": "object", "properties": {
            f"child_{n}": {"$ref": f"#/components/schemas/N{index + 1}"} for n in range(3)}}
    schemas["N13"] = {"type": "integer"}
    preview = preview_openapi_subset(json.dumps(source), [READ])
    assert not preview["importable"]
    assert "EXCEEDS_LIMIT" in preview["unresolved"][0]["code"]


def test_rejects_ambiguous_server_and_retains_documented_security_fields():
    source = json.loads(FIXTURE.read_bytes())
    source["servers"].append({"url": "/different"})
    raw = json.dumps(source)
    entries = {row["key"]: row for row in openapi_catalogue(raw)["operations"]}
    assert entries[CREATE]["issue"] == "OPENAPI_SUBSET_AMBIGUOUS_SERVER_PREFIX"
    assert entries[READ]["effective_path"] == "/queries/v2/lease-views/{lease}"
    assert preview_openapi_subset(raw, [READ])["importable"]
    assert not preview_openapi_subset(raw, [CREATE])["importable"]


def test_path_server_precedence_and_unsafe_route_rejection():
    source = json.loads(FIXTURE.read_bytes())
    source["paths"]["/leases/{lease}"]["servers"] = [{"url": "/deletion"}]
    source["paths"]["/old/../new"] = source["paths"].pop("/health")
    raw = json.dumps(source)
    assert openapi_catalogue(raw)["issues"][0]["code"] == "OPENAPI_SUBSET_PATH_INVALID"
    scoped = preview_openapi_subset(raw, [READ, DELETE])
    assert scoped["importable"]
    paths = {operation.path for operation in load_openapi(scoped["document"]).operations}
    assert paths == {"/queries/v2/lease-views/{lease}", "/deletion/leases/{lease}"}


@pytest.mark.asyncio
async def test_confirm_rederives_subset_and_keeps_execution_disabled(tmp_path):
    service = TaskService({}, TaskStore(tmp_path / "tasks.sqlite3"),
                          ReportStore(tmp_path / "reports"),
                          lambda _: None, generic_intake=True, environ={})
    try:
        app = create_app(service.reports.root, task_service=service)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                     base_url="http://127.0.0.1:8000") as client:
            raw = FIXTURE.read_text(encoding="utf-8")
            route = "/api/project-intake/contract-scope"
            assert (await client.post(route, json={"document": raw})).status_code == 401
            session = await client.get("/api/task-session")
            assert session.is_success
            headers = {"x-agenttest-csrf": session.json()["csrf_token"],
                       "origin": "http://127.0.0.1:8000"}
            result = await client.post(route, json={"document": raw, "selection": ["GET /health"]},
                                       headers=headers)
            assert result.is_success, result.text
            preview = result.json()
            selection = {k: preview[k] for k in ("source_sha256", "subset_sha256", "selection")}
            payload = {"name": "Scoped health", "document": raw, "contract_subset": selection}
            stale = await client.post("/api/project-intake", json={
                **payload, "document": raw + "\n"}, headers=headers)
            assert stale.status_code == 409 and not service.intake.records()
            saved = await client.post("/api/project-intake", json=payload, headers=headers)
            assert saved.is_success and not saved.json()["ready"]
            record, = service.intake.records()
            assert record["contract_subset"]["source_sha256"] == selection["source_sha256"]
            assert record["document"] == preview["document"]
            assert not service.db.model_usage_blocked()

            # A large escaped JSON envelope needs explicit scoped confirmation.
            original = json.loads(raw)
            original["info"]["description"] = '"' * 280_000
            expanded = json.dumps(original, ensure_ascii=False)
            projected = preview_openapi_subset(expanded, ["GET /health"])
            confirmation = {k: projected[k] for k in selection}
            direct = json.dumps({"name": "Oversized direct intake", "document": expanded})
            assert len(direct) > 1_100_000
            headers["content-type"] = "application/json"
            assert (await client.post("/api/project-intake", content=direct,
                                      headers=headers)).status_code == 413
            scoped = json.dumps({"name": "Large scoped intake", "document": expanded,
                                 "contract_subset": confirmation})
            saved = await client.post("/api/project-intake", content=scoped, headers=headers)
            assert saved.status_code == 201, saved.text
    finally:
        await service.close()
