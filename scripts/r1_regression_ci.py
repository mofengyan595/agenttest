"""Execute the trusted export from the keyless browser fixture in three isolated pytest arms."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import httpx
import pytest

from agenttest.fixed_plan import load_saved_contract
from agenttest.regression import RegressionManifest, RegressionRuntime, load_regression
from agenttest.report import ReportStore
from agenttest.task_service import TaskService
from agenttest.task_store import TaskStore

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 200_000


def install_bundle(source, destination):
    """Only load the expected package members. Verify the template before pytest imports it."""
    destination.mkdir()
    with ZipFile(source) as archive:
        names = archive.namelist()
        if "manifest.json" not in names or len(names) != 4 or len(set(names)) != 4:
            raise ValueError("R1_CI_BUNDLE_FILE_SET")
        if any(info.file_size > LIMIT for info in archive.infolist()):
            raise ValueError("R1_CI_BUNDLE_FILE_SIZE")
        manifest = RegressionManifest.model_validate_json(archive.read("manifest.json"))
        if set(names) != {"manifest.json", "README.md", "scenario.json", manifest.test_module}:
            raise ValueError("R1_CI_BUNDLE_FILE_SET")
        for name in names:
            (destination / name).write_bytes(archive.read(name))
    return load_regression(destination)


@pytest.fixture
async def agenttest_regression_runtime(request):
    """A disposable CI target fixture, with no credentials and no network transport."""
    phase = os.environ["AGENTTEST_R1_PHASE"]
    output = Path(os.environ["AGENTTEST_R1_PHASE_OUTPUT"])
    data = Path(os.environ["AGENTTEST_R1_DATA"])
    manifest, scenario = load_regression(request.path.parent)
    db = TaskStore(data / "tasks.sqlite3")
    with db.connect() as connection:
        source = connection.execute("SELECT * FROM saved_tests WHERE run_id=?",
                                    (manifest.source_run_id,)).fetchone()
    if source is None:
        raise ValueError("R1_CI_SOURCE_NOT_SAVED")
    reports = ReportStore(output / "reports")
    svc = TaskService({}, db, ReportStore(data / "reports"), lambda _: None,
                      generic_intake=True, environ={})
    requests = []
    try:
        svc.saved.source_bundle(source["task_id"], source["run_id"])
        project = svc.project(source["project_id"])
        if (project.identity() != source["identity"] or project.target.roles
                or project.target.allow_mutations or project.target.credential_inputs
                or len(scenario.steps) != 1 or project.target.allowed_operations != ["info"]):
            raise ValueError("R1_CI_FIXTURE_SCOPE_MISMATCH")
        target = project.target
        if phase == "drift":
            target = target.model_copy(update={"max_requests": target.max_requests + 1})

        def respond(http_request):
            if (http_request.method, http_request.url.path) != ("GET", "/api/v2/info"):
                raise AssertionError("Unexpected CI fixture request")
            assert {"authorization", "cookie"}.isdisjoint(http_request.headers)
            requests.append([http_request.method, http_request.url.path])
            return httpx.Response(200, json={"version": "wrong" if phase == "fault" else "v2.8.0"})

        yield RegressionRuntime(project.document, target, project.registry,
            load_saved_contract(source["contract"]), {}, httpx.MockTransport(respond), reports)
    finally:
        (output / "requests.json").write_text(json.dumps(requests), encoding="utf-8")
        await svc.close()


def check(bundle, data, output):
    output.mkdir(parents=True, exist_ok=False)
    installed = output / "bundle"
    manifest, _ = install_bundle(bundle, installed)
    rows = []
    expected_arms = (("normal", 0, 1), ("fault", 1, 1), ("drift", 1, 0))
    for phase, expected_exit, expected_requests in expected_arms:
        phase_output = output / phase
        phase_output.mkdir()
        command = [sys.executable, "-m", "pytest", "-p", "scripts.r1_regression_ci",
            str(installed), "-q", "--asyncio-mode=auto", "--junitxml",
            str(phase_output / "junit.xml")]
        result = subprocess.run(command,
            cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace", timeout=120,
            env={**os.environ, "AGENTTEST_R1_PHASE": phase, "AGENTTEST_R1_DATA": str(data),
                 "AGENTTEST_R1_PHASE_OUTPUT": str(phase_output), "PYTEST_ADDOPTS": ""})
        log = result.stdout + result.stderr
        (phase_output / "pytest.log").write_text(log, encoding="utf-8")
        requests = json.loads((phase_output / "requests.json").read_text(encoding="utf-8"))
        if (result.returncode, len(requests)) != (expected_exit, expected_requests):
            raise ValueError(f"R1_CI_UNEXPECTED_RESULT_{phase.upper()}")
        reports = list((phase_output / "reports").glob("*/report.json"))
        row = dict(phase=phase, pytest_exit=result.returncode, requests=len(requests), report=None)
        if phase == "drift":
            if reports or "FIXED_PLAN_SNAPSHOT_CHANGED" not in log:
                raise ValueError("R1_CI_WRONG_DRIFT_REASON")
        else:
            report_file, = reports
            report = ReportStore(report_file.parent.parent).read(report_file.parent.name)
            expected = "PASS" if phase == "normal" else "ASSERTION_FAILED"
            if (report.outcome.value != expected or report.model_call is not None
                    or report.plan_derivation.get("source_run_id") != manifest.source_run_id):
                raise ValueError("R1_CI_WRONG_REPORT")
            if phase == "fault" and not any(not check.passed and check.selector == "$.version"
                                           for step in report.steps for check in step.checks):
                raise ValueError("R1_CI_WRONG_FAULT_ASSERTION")
            row.update(report=report.run_id, outcome=report.outcome.value)
        rows.append(row)
    summary = dict(source_run_id=manifest.source_run_id, real_model_calls=0, network_http=0,
                   arms=rows)
    (output / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(check(args.bundle.resolve(strict=True), args.data.resolve(strict=True),
                           args.output.resolve()), indent=2))
