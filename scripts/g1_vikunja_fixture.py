"""Disposable upstream Vikunja and an operator-scoped contract for the G1 development run."""

import hashlib
import json
import os
import secrets
import socket
import subprocess
import time
from contextlib import contextmanager
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import httpx

VERSION = "v2.8.0"
ARCHIVE_SHA256 = "a65637c960b5c88fc3be3fa26a1a96626285e32a0d6abdefb869c8e3c26096db"
BINARY_SHA256 = "37be525710b74c2b03f116828334f060c24a50b03a11a3455aa784f07ee7463f"
API = "/api/v2"
PROJECT_TITLE = "G1 release board"
TASK_TITLE = "G1 lifecycle check"
OPERATIONS = {
    ("/info", "get"): ((), ("version",), ()),
    ("/projects/{id}", "get"): ((), ("id", "title"), (403,)),
    ("/projects/{project}/tasks", "post"): (("title",), ("id", "title", "project_id"), (422,)),
    ("/tasks/{task}", "get"): ((), ("id", "title", "project_id", "done"), (403, 404)),
    ("/tasks/{task}", "delete"): ((), (), (404,)),
}


def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True).encode("utf-8")


def scope_contract(upstream):
    """Keep original paths, business fields and bounds. Record observed default error statuses."""
    if upstream["info"]["version"] != VERSION or not any(
        s["url"] == API for s in upstream["servers"]
    ):
        raise ValueError("Unexpected upstream API identity")
    schemas = upstream["components"]["schemas"]

    def narrow(schema, selected):
        if ref := schema.get("$ref"):
            prefix = "#/components/schemas/"
            if not ref.startswith(prefix):
                raise ValueError("Only upstream local schema references are accepted")
            schema = schemas[ref.removeprefix(prefix)]
        fields = schema["properties"]
        keys = set(selected) | set(schema.get("required", ()))
        properties = {field: deepcopy(fields[field]) for field in sorted(keys)}
        if any(
            value.get("type") not in {"string", "number", "integer", "boolean"}
            for value in properties.values()
        ):
            raise ValueError("A projected field must have an upstream scalar schema")
        result = {k: deepcopy(v) for k, v in schema.items() if k != "properties"}
        result["properties"] = properties
        return result

    document = dict(
        openapi=upstream["openapi"],
        info=deepcopy(upstream["info"]),
        security=deepcopy(upstream["security"]),
        components={"securitySchemes": deepcopy(upstream["components"]["securitySchemes"])},
        paths={},
    )
    for (path, method), (inputs, outputs, errors) in OPERATIONS.items():
        operation = deepcopy(upstream["paths"][path][method])
        if "parameters" in operation:
            operation["parameters"] = [
                p for p in operation["parameters"] if p["in"] == "path" or p.get("required")
            ]
        if inputs:
            body = operation["requestBody"]["content"]["application/json"]
            body["schema"] = narrow(body["schema"], inputs)
        responses = operation["responses"]
        for code, response in responses.items():
            for media in response.get("content", {}).values():
                selection = ("status", "title", "detail") if code == "default" else outputs
                raw = media["schema"]
                if code == "default":
                    # Upstream Huma error components can include recursively nested details.
                    original = schemas[raw["$ref"].rsplit("/", 1)[-1]]
                    selection = tuple(key for key in selection if key in original["properties"])
                media["schema"] = narrow(raw, selection)
        for code in errors:
            responses.setdefault(
                str(code),
                {
                    **deepcopy(responses["default"]),
                    "description": f"Vikunja {VERSION} fixture measurement for HTTP {code}",
                },
            )
        document["paths"].setdefault(API + path, {})[method] = operation
    return document


def loopback_port():
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


@contextmanager
def target(binary, data):
    port = loopback_port()
    origin = f"http://127.0.0.1:{port}"
    data.mkdir()
    config = data / "config.json"
    config.write_bytes(
        canonical_json(
            dict(
                service=dict(
                    interface=f"127.0.0.1:{port}",
                    publicurl=origin + "/",
                    rootpath=str(data),
                    enableregistration=True,
                    enablecaldav=False,
                    enablelinksharing=False,
                ),
                database=dict(type="sqlite", path=str(data / "vikunja.sqlite")),
                sentry=dict(enabled=False, frontendenabled=False),
                mailer=dict(enabled=False),
            )
        )
    )
    env = {
        k: v
        for k, v in os.environ.items()
        if k.upper() in {"SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "SYSTEMDRIVE", "PATHEXT"}
    }
    env["VIKUNJA_SERVICE_SECRET"] = secrets.token_hex(48)
    with (data / "server.log").open("wb") as log:
        proc = subprocess.Popen(
            [str(binary), "--config", str(config)],
            cwd=data,
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        try:
            with httpx.Client(base_url=origin, timeout=5, trust_env=False) as client:
                for _ in range(120):
                    if proc.poll() is not None:
                        raise RuntimeError("Vikunja stopped before readiness")
                    try:
                        response = client.get(API + "/info")
                        if response.is_success and response.json().get("version") == VERSION:
                            break
                    except httpx.TransportError:
                        pass
                    time.sleep(0.15)
                else:
                    raise RuntimeError("Vikunja readiness deadline")
                yield origin, client
        finally:
            proc.terminate()
            proc.wait(timeout=10)


def seed(client):
    roles = {}
    for role in ("owner", "outsider"):
        username = "g1" + role
        password = secrets.token_urlsafe(24)
        client.post(
            API + "/register",
            json=dict(username=username, password=password, email=f"{username}@example.invalid"),
        ).raise_for_status()
        result = client.post(API + "/login", json=dict(username=username, password=password))
        result.raise_for_status()
        roles[role] = result.json()["token"]
    project = client.post(
        API + "/projects",
        json={"title": PROJECT_TITLE},
        headers={"Authorization": f"Bearer {roles['owner']}"},
    )
    project.raise_for_status()
    return project.json()["id"], roles


def intake(document, origin, project_id):
    def literal(location, name, value, **options):
        return dict(location=location, name=name, value=value, **options)

    def bound_task():
        return dict(
            location="path_parameters",
            name="task",
            source_operation="tasks-create",
            selector="$.id",
        )

    def equals(selector, value):
        return dict(select=selector, operator="equals", expected=value)

    setup = dict(
        base_url=origin,
        isolated_confirmed=True,
        allow_mutations=True,
        assisted=True,
        max_requests=12,
        approve_negative_tests=True,
        roles=[
            dict(alias=role, bearer_env=f"AGENTTEST_TARGET_G1_{role.upper()}")
            for role in ("owner", "outsider")
        ],
        operations=[
            dict(
                operation_id="info",
                alias="公开版本",
                statuses=[200],
                checks=[equals("$.version", VERSION)],
                public_evidence=["$.version"],
            ),
            dict(
                operation_id="projects-read",
                alias="查看已知私有项目",
                role="owner",
                statuses=[200],
                arguments=[literal("path_parameters", "id", project_id)],
                checks=[equals("$.title", PROJECT_TITLE)],
                public_evidence=["$.title"],
                access_checks=[
                    dict(
                        role="outsider",
                        statuses=[403],
                        rule="本夹具没有授予外部账号这个私有项目的访问权限。",
                    )
                ],
            ),
            dict(
                operation_id="tasks-create",
                alias="新建任务",
                role="owner",
                statuses=[201],
                creation=dict(
                    id_selector="$.id",
                    fresh_resource_basis="Vikunja assigns a fresh task ID on successful creation.",
                ),
                arguments=[
                    literal("path_parameters", "project", project_id),
                    literal("body", "title", TASK_TITLE, negative_enabled=True),
                ],
            ),
            dict(
                operation_id="tasks-read",
                alias="读取任务",
                role="owner",
                statuses=[200],
                arguments=[bound_task()],
                checks=[
                    equals("$.title", TASK_TITLE),
                    equals("$.project_id", project_id),
                    equals("$.done", False),
                ],
                public_evidence=["$.title", "$.project_id", "$.done"],
                expectations=[
                    dict(statuses=[404], rule="删除后普通读取返回 404，资源处于垃圾箱。")
                ],
            ),
            dict(
                operation_id="tasks-delete",
                alias="删除本次任务",
                role="owner",
                statuses=[204],
                arguments=[bound_task()],
            ),
        ],
    )
    return dict(
        name="G1 Vikunja v2.8.0 隔离项目",
        document=document.decode("utf-8"),
        generic=setup,
        confirmed=True,
    )


@contextmanager
def observed_transport(origin, roles, project_id):
    """Forward only the five selected operations to the isolated server."""
    events = []
    flags = {"alter_title": False, "attempts": 0}

    class Proxy(BaseHTTPRequestHandler):
        def handle_request(self):
            from re import fullmatch

            method = self.command
            path = self.path
            allowed = (
                (method, path)
                in {
                    ("GET", f"{API}/info"),
                    ("GET", f"{API}/projects/{project_id}"),
                    ("POST", f"{API}/projects/{project_id}/tasks"),
                }
                or method in {"GET", "DELETE"}
                and fullmatch(API + r"/tasks/\d+", path)
            )
            if not allowed:
                self.send_error(403)
                return
            header = self.headers.get("Authorization")
            role = next((key for key, token in roles.items() if header == f"Bearer {token}"), None)
            if (header is not None and role is None) or (
                method in {"POST", "DELETE"} and role != "owner"
            ):
                self.send_error(403)
                return
            if flags["attempts"] >= 12:
                self.send_error(429)
                return
            flags["attempts"] += 1
            data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            empty_title = None
            if method == "POST":
                try:
                    value = json.loads(data)
                    empty_title = isinstance(value, dict) and value.get("title") == ""
                except (UnicodeDecodeError, ValueError):
                    empty_title = False
            request_headers = {
                k: self.headers[k] for k in ("Authorization", "Content-Type") if k in self.headers
            }
            with httpx.Client(base_url=origin, trust_env=False, timeout=5) as client:
                response = client.request(method, path, headers=request_headers, content=data)
            altered = bool(
                flags["alter_title"]
                and method == "GET"
                and path == f"{API}/projects/{project_id}"
                and response.status_code == 200
            )
            content = response.content
            if altered:
                content = canonical_json({**response.json(), "title": "Injected response title"})
            events.append(
                dict(
                    method=method,
                    path=path,
                    role=role,
                    status=response.status_code,
                    altered=altered,
                    empty_title=empty_title,
                )
            )
            self.send_response(response.status_code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            if content:
                self.wfile.write(content)

        do_GET = do_POST = do_DELETE = handle_request

        def log_message(self, *_):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Proxy) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}", events, flags
        finally:
            server.shutdown()
            worker.join()


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()
