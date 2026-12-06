"""Eval v2 evidence adapter for one terminal, session-owned ProductTasks position."""

import json

from agenttest.eval_v2.archive import verify_archive
from agenttest.eval_v2.models import CaseResult
from agenttest.eval_v2.scoring import score_intent
from agenttest.report import Outcome, ReportStore, fingerprint
from agenttest.step_recovery import EVIDENCE, load_receipt
from agenttest.task_store import TERMINAL


def project_evidence(service, task_id, owner, case, capture, *, project_id, source, request_count,
                     include_receipt_status=False):
    row = service.db.get(task_id, owner)
    summary = row["summary"]
    task_hash = fingerprint(case.task.user_task)
    if (
        row["status"] not in TERMINAL
        or row["project_id"] != project_id
        or row["request_sha256"] != task_hash
        or summary.get("mode") != "MODEL_DESIGNED"
    ):
        raise ValueError("PRODUCT_EVAL_TASK_IDENTITY_MISMATCH")
    with service.db.connect() as db:
        receipts = [
            dict(r)
            for r in db.execute(
                "SELECT run_id,step_id,attempt,phase,identity,receipt FROM http_execution "
                "WHERE task_id=? ORDER BY rowid",
                (task_id,),
            )
        ]
        model_rows = [
            dict(r)
            for r in db.execute(
                "SELECT id,state,stats FROM model_usage_journal WHERE task_id=? ORDER BY rowid",
                (task_id,),
            )
        ]
    reports = [
        service.reports.read(c["run_id"])
        for c in summary.get("cases", [])
        if c.get("run_id") and c.get("status") != "REJECTED"
    ]
    project = service.project(project_id)
    if row["project_identity"] != project.identity():
        raise ValueError("PRODUCT_EVAL_PROJECT_IDENTITY_CHANGED")
    if (
        len(receipts) > request_count
        or (summary.get("context_usage") or {}).get("requests", 0) != request_count
    ):
        raise ValueError("PRODUCT_EVAL_REQUEST_COUNT_MISMATCH")
    indexed = {(r["run_id"], r["step_id"], r["attempt"]): r for r in receipts}
    observations = []
    for report in reports:
        plan = capture.get(report.scenario_sha256)
        structure = (
            [
                {
                    key: getattr(step, key)
                    for key in (
                        "step_id",
                        "operation_id",
                        "role",
                        "policy_id",
                        "argument_sha256",
                        "dependencies",
                    )
                }
                for step in plan.steps
            ]
            if plan
            else []
        )
        valid = bool(
            plan
            and report.plan_valid
            and report.dsl_valid
            and report.policy_authorized
            and report.user_task_sha256 == task_hash
            and report.contract_sha256 == fingerprint(project.contract.model_dump())
            and report.policy_registry_sha256 == project.registry.digest()
            and report.target_config_sha256 == fingerprint(project.target.model_dump())
            and structure == [step.model_dump() for step in report.plan_structure]
        )
        known_attempts = []
        for step in [*report.steps, *report.lifecycle_cleanup]:
            for attempt in step.attempts:
                event = indexed.get((report.run_id, step.step_id, attempt.attempt))
                known = bool(
                    event
                    and event["phase"] == EVIDENCE
                    and attempt.status_code
                    and json.loads(event["identity"])["operation_id"] == step.operation_id
                    and load_receipt(event)["attempt"]["status_code"] == attempt.status_code
                )
                known_attempts.append(known)
        intent = score_intent(case.labels.rubric, plan) if case.labels.rubric and plan else None
        cleanup = all(
            r["status"] in {"CLEANED", "NOT_CREATED"} for r in report.resource_lifecycle
        ) and all(
            r["status"] == "OWNED" and r["cleanup_result"] == "PASS"
            for r in report.created_resources
        )
        executed = (
            plan
            and len(report.steps) == len(plan.steps)
            and all(
                s.attempts and (s.step_id, s.operation_id) == (p.step_id, p.operation_id)
                for s, p in zip(report.steps, plan.steps)
            )
        )
        complete = bool(
            valid
            and intent
            and intent.passed
            and cleanup
            and executed
            and known_attempts
            and all(known_attempts)
            and report.completed
            and report.workflow_completed is True
            and report.outcome == Outcome.PASS
        )
        observations.append((report, plan, valid, intent, complete))

    # Never join unrelated case plans to manufacture one rubric witness.
    chosen = next(
        (item for item in observations if item[-1]),
        next(
            (item for item in observations if item[3] and item[3].passed),
            next(iter(observations), (None, None, False, None, False)),
        ),
    )
    report, plan, valid, intent, complete = chosen
    success = bool(
        complete
        and summary.get("complete") is True
        and all(r.outcome == Outcome.PASS for r in reports)
    )
    transcript = (summary.get("agent_runtime") or {}).get("transcript", [])
    usage = [json.loads(r["stats"]) for r in model_rows]
    unknown = any(r["state"] in {"UNKNOWN", "PENDING"} for r in model_rows)
    calls = sum(s.get("calls", 0) for s in usage)
    result = CaseResult(
        case_id=case.case_id,
        category=case.category,
        source=source,
        variant="A",
        attempted=True,
        executed=request_count > 0,
        plan_valid=valid,
        intent=intent,
        end_to_end_success=success,
        http_requests=request_count,
        model_calls=calls,
        real_api_calls=calls if source == "real" else 0,
        total_tokens=None if unknown else sum(s.get("total_tokens") or 0 for s in usage),
        usage_status=(
            "MODEL_USAGE_UNAVAILABLE"
            if unknown
            else "OBSERVED"
            if source == "real"
            else "NOT_APPLICABLE"
        ),
        classification=(
            "PASS"
            if success
            else "MODEL_USAGE_UNAVAILABLE"
            if unknown
            else "INTENT_MISMATCH"
            if valid and intent and not intent.passed
            else "TASK_MISMATCH"
            if report and report.outcome == Outcome.PASS
            else report.outcome.value
            if report
            else "NEEDS_REVIEW"
        ),
        run_id=report.run_id if report else None,
        report_sha256=fingerprint(report.model_dump(mode="json")) if report else None,
        plan_sha256=plan.scenario_sha256 if plan else None,
        plan_evidence=plan,
        diagnostics=[r["reason"] for r in summary.get("design_records", []) if r.get("reason")],
    )
    snapshot = dict(
        task_id=task_id,
        project_id=project_id,
        request_sha256=task_hash,
        project_identity=row["project_identity"],
        status=row["status"],
        result=result.model_dump(mode="json"),
        task_complete=summary.get("complete"),
        task_completion=summary.get("task_completion"),
        coverage=summary.get("coverage"),
        write_effects=summary.get("write_effects"),
        strict_rubric_case_pass=complete,
        investigation=[
            t
            for t in transcript
            if t.get("name") == "investigate_failure" and t.get("kind") == "TOOL_CALL"
        ],
        approvals=[
            {k: r[k] for k in ("status", "plan_sha256", "checkpoint_id")}
            for r in service.reviews.list(task_id, owner)
        ],
        receipt_identities=[
            dict(
                run_id=r["run_id"],
                step_id=r["step_id"],
                attempt=r["attempt"],
                phase=r["phase"],
                **json.loads(r["identity"]),
            )
            for r in receipts
        ],
        model_evidence=[
            dict(
                id=r["id"],
                state=r["state"],
                **{
                    key: s.get(key)
                    for key in (
                        "phase",
                        "request_sha256",
                        "input_token_upper_bound",
                        "request_bytes",
                        "calls",
                        "total_tokens",
                        "elapsed_ms",
                        "http_status",
                    )
                },
            )
            for r, s in zip(model_rows, usage)
        ],
    )
    if include_receipt_status:
        for identity, row in zip(snapshot["receipt_identities"], receipts):
            if row["phase"] == EVIDENCE:
                identity["status_code"] = load_receipt(row)["attempt"]["status_code"]
    return result, snapshot, reports


def audit_product_position(case, directory):
    """Cold-check the independent rubric and archived ProductTasks evidence without dispatch."""
    original, frozen = verify_archive(directory)
    if frozen["tasks_sha256"] != fingerprint([case.task.model_dump()]) or frozen[
        "labels_sha256"
    ] != fingerprint([case.labels.model_dump()]):
        raise ValueError("PRODUCT_EVAL_FROZEN_RUBRIC_CHANGED")
    (serialized,) = original["results"]
    result = CaseResult.model_validate(serialized)
    snapshot = original["product"]
    if (
        snapshot["result"] != serialized
        or snapshot["request_sha256"] != fingerprint(case.task.user_task)
        or result.case_id != case.case_id
    ):
        raise ValueError("PRODUCT_EVAL_ARCHIVE_IDENTITY_MISMATCH")
    if result.run_id is None:
        if result.end_to_end_success:
            raise ValueError("PRODUCT_EVAL_REPORT_MISSING")
        return result
    report = ReportStore(directory / "reports").read(result.run_id)
    if result.report_sha256 != fingerprint(report.model_dump(mode="json")):
        raise ValueError("PRODUCT_EVAL_REPORT_CHANGED")
    if result.plan_evidence:
        intent = score_intent(case.labels.rubric, result.plan_evidence)
        if (
            report.scenario_sha256 != result.plan_evidence.scenario_sha256
            or intent != result.intent
        ):
            raise ValueError("PRODUCT_EVAL_COLD_RUBRIC_MISMATCH")
    if result.end_to_end_success:
        receipts = {
            (r["run_id"], r["step_id"], r["attempt"])
            for r in snapshot["receipt_identities"]
            if r["phase"] == EVIDENCE
        }
        completion = snapshot.get("task_completion") or {}
        if (
            report.outcome != Outcome.PASS
            or not result.plan_valid
            or not result.intent
            or not result.intent.passed
            or not report.completed
            or completion.get("complete") is not True
            or snapshot["task_complete"] is not True
            or any(r["status"] not in {"CLEANED", "NOT_CREATED"} for r in report.resource_lifecycle)
            or any(
                (report.run_id, step.step_id, a.attempt) not in receipts
                for step in report.steps
                for a in step.attempts
            )
        ):
            raise ValueError("PRODUCT_EVAL_COLD_COMPLETION_EVIDENCE_MISMATCH")
    return result
