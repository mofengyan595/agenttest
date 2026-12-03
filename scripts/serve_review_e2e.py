"""Serve the real Web/API with scripted planning and a disposable loopback parcel lab."""

import argparse
import json
import sys
from dataclasses import replace
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from typing import Literal

import uvicorn
from fastapi import HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from agenttest import product_agent, product_tasks
from agenttest.local_access import DEFAULT_ORIGINS
from agenttest.main import create_app
from agenttest.product_design import TestDesign
from agenttest.product_schema import encoded_literal
from agenttest.project_intake import IntakeInput
from agenttest.report import ReportStore
from agenttest.safety import ResourceLifecycle
from agenttest.step_recovery import RESPONSE, StepJournal, StepRecoveryBlocked
from agenttest.task_service import TaskService
from agenttest.task_store import TaskStore

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
from test_product_agent import scripted, tool_turn  # noqa: E402
from test_product_design import settings  # noqa: E402
from test_product_supervisor import lifecycle_project  # noqa: E402
from test_task_completion import project_with_absence  # noqa: E402

FAULTS = {"known": (RESPONSE, "POST", "W1_STOP_AFTER_RECEIPT"),
          "unknown": ("RESPONSE_RECEIVED", "DELETE", "DURABLE_WRITE_OUTCOME_REQUIRES_REVIEW")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--data", type=Path, required=True)
    args = parser.parse_args()
    web = ROOT / "web" / "dist"
    if not (web / "index.html").is_file():
        raise ValueError("Build web/dist before running the review browser fixture")
    args.data.mkdir(parents=True, exist_ok=False)
    events, inventory, stopped = [], set(), set()
    fault = "normal"

    def set_fault(value):
        nonlocal fault
        fault = value

    class Parcels(BaseHTTPRequestHandler):
        def reply(self, status, body=None):
            events.append(dict(method=self.command, path=self.path, status=status))
            self.send_response(status)
            self.send_header("content-type", "application/json")
            self.end_headers()
            if body is not None:
                self.wfile.write(json.dumps(body).encode())

        def do_POST(self):
            self.rfile.read(int(self.headers["content-length"]))
            key = f"parcel-{len(events) + 1}"
            inventory.add(key)
            self.reply(201, {"id": key})

        def do_DELETE(self):
            key = self.path.rsplit("/", 1)[-1]
            if key in inventory:
                inventory.remove(key)
                self.reply(204)
            else:
                self.reply(404, {})

        def do_GET(self):
            key = self.path.rsplit("/", 1)[-1]
            if key in inventory:
                self.reply(200, {"id": key})
            else:
                self.reply(404, {})

        def log_message(self, *_):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Parcels) as target:
        worker = Thread(target=target.serve_forever, daemon=True)
        worker.start()
        try:
            serve(args, target.server_address[1], web, events, inventory, stopped,
                  lambda: fault, set_fault)
        finally:
            target.shutdown()
            worker.join()


def serve(args, target_port, web, events, inventory, stopped, get_fault, set_fault):
    project = project_with_absence()
    _, setup = lifecycle_project()
    setup.base_url = f"http://127.0.0.1:{target_port}"
    setup.resource_lifecycles = [ResourceLifecycle(create_operation="createParcel",
        delete_operation="deleteParcel", path_parameter="parcelId", id_selector="$.id",
        fresh_resource_basis="The isolated lab creates a new parcel for every request.")]
    policies = {policy.operation_id: policy.id for policy in project.registry.definitions()
                if policy.id != "web_rule_7"}
    proposal = TestDesign.model_validate(dict(interpretation="验证已批准的同资源生命周期",
        cases=[dict(title="删除后核对同一包裹", kind="flow", plan=dict(name="parcel lifecycle",
            steps=[dict(id="create", operation_id="createParcel", role=None,
                        policy_id=policies["createParcel"], arguments=[
                            dict(location="body", name="name", value=encoded_literal("fixture"),
                                 from_step=None, select=None),
                            dict(location="body", name="quantity", value=encoded_literal(1),
                                 from_step=None, select=None)]),
                   dict(id="delete", operation_id="deleteParcel", role=None,
                        policy_id=policies["deleteParcel"], arguments=[dict(
                            location="path_parameters", name="parcelId", from_step="create",
                            select="$.id", value=None)]),
                   dict(id="absent", operation_id="readParcel", role=None,
                        policy_id="web_rule_7", arguments=[dict(location="path_parameters",
                            name="parcelId", from_step="create", select="$.id", value=None)])]))],
        questions=[], not_covered=[]))
    run_agent = product_agent.run_agent
    calls = {"design": 0, "agent": 0}

    async def offline_agent(scope, *args, **kwargs):
        calls["agent"] += 1
        turns = [] if scope.recovery else [tool_turn("run_test_group", "review-tool",
                                                    group_id="group_1")]
        model, _ = scripted(*turns, ("已核对报告。", {}))
        return await run_agent(scope, *args, model=model, **kwargs)

    async def design(*_args, **_kwargs):
        calls["design"] += 1
        return proposal.model_copy(deep=True)

    def boundary(journal, phase, result):
        trigger = FAULTS.get(get_fault())
        if trigger and (phase, result.method) == trigger[:2]:
            key = (journal.scope.task_id, get_fault())
            if key not in stopped:
                stopped.add(key)
                raise StepRecoveryBlocked(trigger[2])

    product_agent.run_agent = offline_agent
    product_tasks.propose_design = design
    StepJournal.boundary = boundary
    service = TaskService({}, TaskStore(args.data / "tasks.sqlite3"),
        ReportStore(args.data / "reports"), lambda _: None,
        generic_intake=True, designer_factory=lambda _: object(),
        agent_model_factory=lambda _: settings(), model_status=lambda: "SIMULATED",
        environ=dict(AGENTTEST_DURABLE_EXECUTION="1", AGENTTEST_HITL="1",
                     AGENTTEST_DURABLE_TARGET_EPOCH="w1-fixture"))
    lookup = service.project
    service.project = lambda key: replace(lookup(key), registry=project.registry)
    record = service.intake.save(IntakeInput(name="W1 隔离包裹项目",
        document=project.document.decode(), generic=setup, confirmed=True), "fixture")
    origin = f"http://127.0.0.1:{args.port}"
    app = create_app(service.reports.root, task_service=service,
                     allowed_origins=DEFAULT_ORIGINS | {origin})

    @app.post("/api/w1-fixture/control")
    def control(mode: Literal["normal", "known", "unknown", "drift"]):
        set_fault(mode)
        service.environ["AGENTTEST_DURABLE_TARGET_EPOCH"] = (
            "w1-replacement" if mode == "drift" else "w1-fixture")
        return {"mode": mode}

    @app.get("/api/w1-fixture/evidence")
    def evidence(task_id: str | None = None):
        with service.db.connect() as db:
            rows = db.execute("SELECT run_id,step_id,attempt,phase,identity FROM http_execution "
                              "WHERE task_id=? ORDER BY rowid", (task_id,)).fetchall()
        return dict(project=record["id"], task=product_tasks.DEFAULT_ROUND,
            sequence=list(events), remaining=len(inventory), calls=dict(calls), ledger=[
                {**dict(row), "identity": json.loads(row["identity"])} for row in rows])

    app.mount("/assets", StaticFiles(directory=web / "assets"), name="assets")

    @app.get("/{page:path}")
    def frontend(page: str):
        if page.startswith("api/"):
            raise HTTPException(404)
        return FileResponse(web / "index.html", headers={"Cache-Control": "no-store"})

    uvicorn.run(app, host="127.0.0.1", port=args.port, proxy_headers=False)


if __name__ == "__main__":
    main()
