"""Disposable workspace with native or CI fixture targets and scripted product planning."""

import argparse
import json
import os
from contextlib import ExitStack
from pathlib import Path

import uvicorn
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from g1_vikunja_fixture import API, BINARY_SHA256, observed_transport, sha256, target
from serve_g1_eval import ScriptedFocus, business_draft, scripted_gateway

from agenttest import product_agent
from agenttest.instance_design import instance_response
from agenttest.llm_planner import ModelSettings
from agenttest.main import create_app
from agenttest.report import ModelCallStats, ReportStore
from agenttest.task_service import TaskService
from agenttest.task_store import TaskStore

ROOT = Path(__file__).resolve().parents[1]


def large_fixture():
    response = {"200": {"description": "Version", "content": {"application/json": {
        "schema": {"$ref": "#/components/schemas/Version"}}}}}
    paths = {f"/catalogue/{i}": {"get": {"operationId": f"item{i}",
                                        "responses": response}} for i in range(150)}
    paths["/info"] = {"get": {"operationId": "info", "responses": response, "security": []}}
    return json.dumps({"openapi": "3.0.3", "info": {"title": "Isolated catalogue", "version": "1",
                       "description": "Catalogue source. " * 8000},
                       "servers": [{"url": API}], "paths": paths, "components": {"schemas": {
                           "Version": {"type": "object", "required": ["version"],
                                       "properties": {"version": {"type": "string"}}}}}}).encode()


class VersionDesign:
    def __init__(self, project):
        policy, = project.registry.definitions()
        self.version_policy = policy.id
        self.stats = ModelCallStats(calls=1, input_tokens=0, output_tokens=0, total_tokens=0)

    async def generate(self, context):
        if context.get("instance_inputs"):
            return json.dumps(instance_response({"inputs": {}}, context))
        return json.dumps(business_draft("C701", {"version": self.version_policy}, 0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--port", type=int, required=True)
    args = parser.parse_args()
    if args.binary and sha256(args.binary.read_bytes()) != BINARY_SHA256:
        raise ValueError("Vikunja executable SHA-256 mismatch")
    data = args.data.resolve()
    data.mkdir(parents=True)
    os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
    settings = ModelSettings(model="offline-g3", base_url="https://model.invalid/v1",
                             api_key="fixture-only")
    run_agent = product_agent.run_agent

    async def scripted_agent(scope, tasks, configured, **kwargs):
        return await run_agent(scope, tasks, configured, transport=scripted_gateway(scope),
                               retry_gateway_errors=False, **kwargs)

    product_agent.run_agent = scripted_agent
    local = f"http://127.0.0.1:{args.port}"
    with ExitStack() as stack:
        if args.binary:
            upstream, client = stack.enter_context(
                target(args.binary.resolve(strict=True), data / "target"))
            response = client.get(API + "/openapi-3.0.json")
            response.raise_for_status()
            document = response.content
            origin, events, _ = stack.enter_context(observed_transport(upstream, {}, 0))
        else:
            document, origin, events = large_fixture(), local, []

        def serve():
            service = TaskService(
                {}, TaskStore(data / "tasks.sqlite3"), ReportStore(data / "reports"),
                lambda _: None,
                generic_intake=True, environ={"AGENTTEST_TARGET_G3_LEASE_BEARER": "test-fixture"},
                model_status=lambda: "SIMULATED", agent_model_factory=lambda _: settings,
                focus_factory=lambda _: ScriptedFocus(), designer_factory=VersionDesign,
            )
            web = ROOT / "web/dist"
            app = create_app(service.reports.root, task_service=service, allowed_origins={local})
            server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=args.port,
                                                  proxy_headers=False))

            @app.get("/api/g3-fixture")
            def evidence():
                return dict(origin=origin, source_sha256=sha256(document), requests=events)

            @app.get("/api/g3-fixture/document")
            def contract():
                return Response(document, media_type="application/json")

            if not args.binary:
                @app.get(API + "/info")
                def version():
                    events.append(dict(method="GET", path=API + "/info", status=200))
                    return {"version": "v2.8.0"}

            @app.post("/api/g3-fixture/stop")
            def stop():
                server.should_exit = True
                return {"stopping": True}

            app.mount("/assets", StaticFiles(directory=web / "assets"), name="assets")

            @app.get("/")
            @app.get("/tasks")
            @app.get("/saved")
            @app.get("/runs/{run_id}")
            def console(run_id: str | None = None):
                return FileResponse(web / "index.html", headers={"Cache-Control": "no-store"})

            server.run()

        serve()


if __name__ == "__main__":
    main()
