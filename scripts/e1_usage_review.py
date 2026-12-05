"""Inventory and batch-reviewed, per-call dispositions for historical E1 usage."""

import argparse
import hashlib
import json
import os
import re
import sqlite3
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit

from pydantic import ValidationError

from agenttest.evaluation import save_evaluation
from agenttest.llm_planner import ModelSettings
from agenttest.report import fingerprint
from agenttest.task_store import TERMINAL
from agenttest.usage_reconciliation import ProviderUsageEvidence, UnknownUsageAuthority

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "ecnu-max": ".env.ecnu-max",
    "ecnu-plus": ".env.ecnu-plus",
    "gpt-6.2-sol": ".env.gpt",
    "claude-sonnet-5-5": ".env.claude",
}
LEGACY = {
    ".eduwork/c1.2-focus-pairs/live/journal.sqlite3": ("ecnu-max", "C1.2"),
    ".eduwork/m21-ecnu/live/ecnu-max/journal.sqlite3": ("ecnu-max", "M2.1"),
    ".eduwork/m22-key-capabilities/sealed-20261130/live/claude-sonnet-5-5/journal.sqlite3": (
        "claude-sonnet-5-5",
        "M2.2",
    ),
}
CONFIRMED_MOCKS = {
    ".eduwork/m22-key-capabilities/redaction-502-control/journal.sqlite3",
    ".eduwork/m3-withheld-control/verified/run/journal.sqlite3",
}
SKIP = {
    "node_modules",
    ".git",
    "__pycache__",
    "site-packages",
    "target",
    "vendor",
    "dist",
    "Scripts",
    "bin",
    "share",
}
JOURNALS = {"tasks.sqlite3", "journal.sqlite3", "workspace.sqlite3"}
HEX64 = re.compile(r"^[a-f0-9]{64}$")
PENDING_FROZEN_LEDGER = (
    ".eduwork/p3a3-acceptance-holding/frozen/A/investigation-fixed-r1/lab/workspace/tasks.sqlite3"
)
PENDING_FROZEN_CALL = "9f3a2d58178d499ea2edb578aaae8893"
REVIEW_SCOPE = "E1_DEVELOPMENT_ONLY"


def sha(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def journal_files(root):
    """Read project workspaces and experimental archives, skipping offline pytest artifacts."""
    for base in (root / "runs", root / ".eduwork"):
        for parent, dirs, names in os.walk(base, followlinks=False):
            dirs[:] = sorted(
                x
                for x in dirs
                if x not in SKIP and not x.startswith((".venv", "test_", "pytest-", "dry"))
            )
            yield from (Path(parent) / name for name in sorted(set(names) & JOURNALS))


def read_pending(path):
    wal = path.with_name(path.name + "-wal")
    # Immutable mode is safe for archived files only when no WAL frames can hide a reservation.
    has_wal = wal.exists() and wal.stat().st_size > 32
    mode = "?mode=ro" if has_wal else "?mode=ro&immutable=1"
    with sqlite3.connect(path.resolve().as_uri() + mode, uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if "model_usage_journal" not in tables:
            return None
        statement = (
            "SELECT j.id,j.task_id,j.state,j.stats,"
            + ("(SELECT state FROM tasks WHERE id=j.task_id)" if "tasks" in tables else "NULL")
            + " FROM model_usage_journal j WHERE j.state IN ('PENDING','UNKNOWN')"
        )
        for table in ("model_usage_reconciliations", "model_usage_exceptions"):
            if table in tables:
                statement += f" AND NOT EXISTS (SELECT 1 FROM {table} WHERE call_id=j.id)"
        return list(db.execute(statement + " ORDER BY j.id"))


def profile_groups(root):
    try:
        settings = {
            model: ModelSettings.from_env_file(root / file, environ={})
            for model, file in FILES.items()
        }
    except (ValueError, OSError):
        raise ValueError("E1_MODEL_PROFILE_INVALID_OR_MISSING") from None
    if any(
        config.model != name
        or not urlsplit(config.base_url).path.endswith("/v1")
        or urlsplit(config.base_url).port not in {None, 443}
        or (config.protocol == "chatecnu") != name.startswith("ecnu-")
        for name, config in settings.items()
    ):
        raise ValueError("E1_MODEL_PROFILE_CHANGED")
    groups = {}
    for model, config in settings.items():
        groups[model] = dict(
            protocol=config.protocol,
            shared=[
                other
                for other, member in settings.items()
                if urlsplit(member.base_url).netloc == urlsplit(config.base_url).netloc
                or member.api_key == config.api_key
            ],
            shared_credentials=[
                other for other, member in settings.items() if member.api_key == config.api_key
            ],
        )
    return groups


def experiment_binding(path, row, stats):
    call_id, position, state, _, _ = row
    if not re.fullmatch(r"[A-Z0-9-]{1,16}", position):
        raise ValueError("E1_HISTORICAL_POSITION_INVALID")
    artifact = path.parent / position / "result.json"
    result = json.loads(artifact.read_bytes())
    historical = result["stats"]
    if (
        state != "UNKNOWN"
        or result["state"] != "ATTEMPTED"
        or result["dispatched"] < 1
        or not result.get("stop_reason")
        or (result.get("name") or result.get("id")) != position
        or historical.get("local_call_id") != call_id
        or historical.get("request_sha256") != stats.get("request_sha256")
    ):
        raise ValueError("E1_HISTORICAL_POSITION_MISMATCH")
    transport_status = None
    transport = path.parent / position / "1" / "transport.json"
    if transport.is_file():
        transport_status = json.loads(transport.read_bytes()).get("status")
    return sha(artifact), transport_status


def collect(root):
    groups = profile_groups(root)
    hashes = {fingerprint(model): model for model in FILES}
    rows, seen, errors = {}, set(), []
    count, unassigned = 0, 0
    for path in journal_files(root):
        relative = path.relative_to(root).as_posix()
        if relative in CONFIRMED_MOCKS:
            continue
        try:
            pending = read_pending(path)
            if pending is None:
                continue
            count += 1
            if relative in LEGACY:
                seen.add(relative)
            for item in pending:
                call_id, task, state, raw, terminal = item
                stats = json.loads(raw)
                model = hashes.get(stats.get("model_sha256"))
                if not model:
                    # Archived scripted fixtures with an explicitly noncandidate model do not
                    # share a supplier. Missing model identity on a workspace remains unresolved.
                    label = stats.get("model_name")
                    if isinstance(label, str) and re.search(
                        r"fake|mock|fixture|offline|scripted|unit|^test", label, re.I
                    ):
                        continue
                    if not stats.get("model_sha256") and not terminal:
                        unassigned += 1
                        continue
                experiment = LEGACY.get(relative)
                result_sha, transport_status = (
                    experiment_binding(path, item, stats) if experiment else (None, None)
                )
                if experiment and model != experiment[0]:
                    raise ValueError("E1_HISTORICAL_MODEL_CHANGED")
                status = stats.get("http_status")
                # Original T1 model row had its status withheld. The sealed M2.2 transport
                # records 502 separately. Never replace the original model row's field.
                row = dict(
                    call_id=call_id,
                    original_task_or_position=task,
                    state=state,
                    original_request_sha256=stats.get("request_sha256"),
                    provider="ChatECNU"
                    if model in ("ecnu-max", "ecnu-plus")
                    else "configured relay"
                    if model
                    else "UNCONFIRMED",
                    model=model,
                    gateway_group=groups[model]["shared"] if model else list(FILES),
                    reported_http_status=status,
                    transport_http_status=transport_status or status,
                    input_token_upper_bound=stats.get("input_token_upper_bound"),
                    historical_usage="UNKNOWN",
                    task_state=terminal,
                    history=experiment[1] if experiment else "product_workspace",
                    position_result_sha256=result_sha,
                    original_stats_sha256=fingerprint(stats),
                    ledger=relative,
                    ledger_sha256=sha(path),
                    wal_sha256=sha(wal)
                    if (wal := path.with_name(path.name + "-wal")).exists()
                    and wal.stat().st_size > 32
                    else None,
                    eligible_methods=["provider_receipt", "explicit_one_call_exception"]
                    if state == "UNKNOWN" and (result_sha or terminal in TERMINAL)
                    else [],
                )
                prior = rows.get(call_id)
                if prior is not None:
                    if any(
                        prior[key] != row[key]
                        for key in (
                            "original_request_sha256",
                            "model",
                            "state",
                            "original_stats_sha256",
                        )
                    ):
                        raise ValueError("E1_HISTORICAL_CALL_COLLISION")
                    if experiment or not prior.get("position_result_sha256"):
                        rows[call_id] = row
                else:
                    rows[call_id] = row
        except (ValueError, sqlite3.Error, OSError) as error:
            errors.append(dict(ledger=relative, error=type(error).__name__))
    for path in LEGACY.keys() - seen:
        errors.append(dict(ledger=path, error="REQUIRED_HISTORICAL_JOURNAL_MISSING"))
    calls = sorted(rows.values(), key=lambda r: (r["ledger"], r["call_id"]))
    for row in calls:
        row["authorization_identity_sha256"] = fingerprint(row)
    return dict(
        schema="agenttest.e1.usage-review.v1",
        profile_groups=groups,
        scanned_journals=count,
        unassigned_without_task=unassigned,
        integrity_errors=errors,
        blockers_by_model={
            model: sum(model in r["gateway_group"] for r in calls) for model in FILES
        },
        states=dict(Counter(r["state"] for r in calls)),
        calls=calls,
        decisions_recorded=0,
        real_model_http=0,
        startup_eligible=False,
    )


def validate_decision(root, original, decision):
    """Check a proposed decision against current archive identity. No ledger writes."""
    inventory = collect(root)
    latest = next(
        (row for row in inventory["calls"] if row["call_id"] == original["call_id"]), None
    )
    if inventory.get("integrity_errors") or latest != original:
        raise ValueError("E1_USAGE_IDENTITY_CHANGED_OR_UNCONFIRMED")
    validate_evidence(original, decision)
    return dict(
        validated=True, persisted=False, call_id=original["call_id"], method=decision["method"]
    )


def validate_evidence(original, decision):
    if (
        not original["eligible_methods"]
        or not HEX64.fullmatch(original.get("original_request_sha256") or "")
        or not re.fullmatch(r"[a-f0-9]{32}", original["call_id"])
    ):
        raise ValueError("E1_USAGE_IDENTITY_CHANGED_OR_UNCONFIRMED")
    method = decision["method"]
    if method not in original["eligible_methods"]:
        raise ValueError("E1_USAGE_METHOD_NOT_ELIGIBLE")
    archive_identity = original["authorization_identity_sha256"]
    if decision["original_identity_sha256"] != archive_identity:
        raise ValueError("E1_USAGE_DECISION_WRONG_IDENTITY")
    schema = ProviderUsageEvidence if method == "provider_receipt" else UnknownUsageAuthority
    try:
        schema.model_validate(decision["evidence"])
    except ValidationError as exc:
        codes = {str(item.get("ctx", {}).get("error")) for item in exc.errors(include_input=False)}
        safe_codes = codes & {
            "USAGE_RECEIPT_TOTAL_MISMATCH",
            "ZERO_USAGE_REQUIRES_PROVIDER_CONFIRMATION",
        }
        raise ValueError(
            next(iter(sorted(safe_codes)), "E1_USAGE_DECISION_FORMAT_REJECTED")
        ) from None


def proposal(frozen, current, manifest_sha256):
    """Bind the reviewed pool to the original E1.0 inventory and experiment freeze."""
    if (
        frozen["integrity_errors"]
        or current["integrity_errors"]
        or frozen["profile_groups"] != current["profile_groups"]
        or frozen["calls"] != current["calls"]
        or not HEX64.fullmatch(manifest_sha256)
    ):
        raise ValueError("E1_USAGE_INVENTORY_CHANGED")
    groups = {"ecnu_unknown": [], "claude_unknown": [], "p3a3_pending": []}
    for row in frozen["calls"]:
        if row["state"] == "UNKNOWN" and row["eligible_methods"]:
            if row["provider"] == "ChatECNU":
                groups["ecnu_unknown"].append(row)
                continue
            if row["model"] == "claude-sonnet-5-5":
                groups["claude_unknown"].append(row)
                continue
        if (
            row["state"] == "PENDING"
            and row["ledger"] == PENDING_FROZEN_LEDGER
            and row["call_id"] == PENDING_FROZEN_CALL
            and row["original_request_sha256"] is None
            and row["model"] is None
            and row["wal_sha256"] is None
        ):
            groups["p3a3_pending"].append(row)
            continue
        raise ValueError("E1_USAGE_UNEXPECTED_BLOCKER")
    if tuple(map(len, groups.values())) != (31, 1, 1):
        raise ValueError("E1_USAGE_UNEXPECTED_COHORT_COUNTS")
    return dict(
        schema="agenttest.e1.usage-proposal.v1",
        scope=REVIEW_SCOPE,
        manifest_sha256=manifest_sha256,
        groups=groups,
        allowed_choices={
            "ecnu_unknown": ["hold", "one_call_exceptions"],
            "claude_unknown": ["hold", "one_call_exceptions"],
            "p3a3_pending": ["hold", "accept_terminated_dispatch_unproven"],
        },
    )


def disposition_bundle(review, approval):
    """Expand one approval into audit records. Original usage, including PENDING, is untouched."""
    choices = approval.get("choices", {})
    proof = approval.get("operator_authorization_sha256", "")
    if (
        set(approval)
        != {"proposal_sha256", "operator_authorization_sha256", "choices", "termination_evidence"}
        or approval["proposal_sha256"] != fingerprint(review)
        or not HEX64.fullmatch(proof)
        or set(choices) != set(review["groups"])
        or any(choice not in review["allowed_choices"][group] for group, choice in choices.items())
    ):
        raise ValueError("E1_USAGE_APPROVAL_INVALID")
    termination = approval["termination_evidence"]
    if choices["p3a3_pending"] != "hold":
        if (
            not isinstance(termination, dict)
            or set(termination) != {"process_evidence_sha256", "operator_confirms_ended"}
            or termination["operator_confirms_ended"] is not True
            or not HEX64.fullmatch(termination["process_evidence_sha256"])
        ):
            raise ValueError("E1_USAGE_TERMINATION_EVIDENCE_REQUIRED")
    elif termination is not None:
        raise ValueError("E1_USAGE_APPROVAL_INVALID")
    records = []
    for group, rows in review["groups"].items():
        choice = choices[group]
        if choice == "hold":
            continue
        for row in rows:
            original_identity = row["authorization_identity_sha256"]
            if choice == "one_call_exceptions":
                evidence = dict(
                    source="EXPLICIT_OPERATOR_EXCEPTION",
                    authorization_sha256=proof,
                    scope="THIS_CALL_ONLY_PRESERVE_UNKNOWN",
                )
                method = "explicit_one_call_exception"
                validate_evidence(
                    row,
                    dict(
                        method=method, original_identity_sha256=original_identity, evidence=evidence
                    ),
                )
            else:
                method = "terminated_reservation_exception"
                evidence = dict(
                    **termination,
                    source="EXPLICIT_OPERATOR_EXCEPTION",
                    authorization_sha256=proof,
                    dispatch="UNPROVEN",
                    provider="UNCONFIRMED",
                )
            record = dict(
                original=row,
                method=method,
                evidence=evidence,
                proposal_sha256=approval["proposal_sha256"],
                scope=review["scope"],
                tokens_reconciled=False,
            )
            records.append(dict(**record, record_sha256=fingerprint(record)))
    return dict(schema="agenttest.e1.usage-dispositions.v1", approval=approval, records=records)


def write_dispositions(bundle, destination):
    """Publish a complete bundle once. A concurrent writer cannot replace existing authority."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=destination.parent, delete=False) as staging:
        temporary = Path(staging.name)
    try:
        with temporary.open("wb") as staging:
            staging.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode())
            staging.flush()
            os.fsync(staging.fileno())
        if os.name == "nt":
            # Windows rename refuses an existing destination. POSIX rename replaces it.
            temporary.rename(destination)
        else:
            os.link(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)


def remaining_blockers(review, bundle, model, *additional_bundles):
    if model not in FILES:
        raise ValueError("E1_USAGE_MODEL_NOT_IN_FREEZE")
    disposed = set()
    for candidate in (bundle, *additional_bundles):
        if candidate is None:
            continue
        if candidate != disposition_bundle(review, candidate["approval"]):
            raise ValueError("E1_USAGE_DISPOSITIONS_CHANGED")
        identities = {r["original"]["authorization_identity_sha256"] for r in candidate["records"]}
        if disposed.intersection(identities):
            raise ValueError("E1_USAGE_DISPOSITION_DUPLICATED")
        disposed.update(identities)
    return [
        row["call_id"]
        for rows in review["groups"].values()
        for row in rows
        if model in row["gateway_group"] and row["authorization_identity_sha256"] not in disposed
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--review-decision", type=Path)
    parser.add_argument("--call-id")
    parser.add_argument("--frozen-usage", type=Path)
    parser.add_argument("--experiment-manifest", type=Path)
    parser.add_argument("--approval", type=Path)
    parser.add_argument("--existing-dispositions", type=Path, action="append", default=[])
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a new review output")
    if bool(args.frozen_usage) != bool(args.experiment_manifest):
        parser.error("Frozen usage and experiment manifest must be supplied together")
    if args.approval and args.existing_dispositions:
        parser.error("Choose approval publication or existing disposition inspection")
    if (args.approval or args.existing_dispositions) and not args.frozen_usage:
        parser.error("Batch dispositions require the original freeze")
    if args.review_decision and args.frozen_usage:
        parser.error("Choose a single-call preflight or batch review")
    report = collect(ROOT)
    if args.frozen_usage:
        reviewed = proposal(
            json.loads(args.frozen_usage.read_bytes()), report, sha(args.experiment_manifest)
        )
        if args.approval:
            bundle = disposition_bundle(reviewed, json.loads(args.approval.read_bytes()))
            write_dispositions(bundle, args.output)
            print(json.dumps({"records": len(bundle["records"]), "scope": REVIEW_SCOPE}))
        else:
            bundles = [json.loads(path.read_bytes()) for path in args.existing_dispositions]
            result = dict(
                proposal=reviewed,
                proposal_sha256=fingerprint(reviewed),
                remaining_by_model={
                    m: remaining_blockers(reviewed, None, m, *bundles) for m in FILES
                },
                real_dispatch_authorized=False,
            )
            save_evaluation(result, args.output)
            print(result["proposal_sha256"])
        raise SystemExit(0)
    if args.review_decision:
        if not args.call_id:
            parser.error("Call ID required to verify a decision")
        record = next(r for r in report["calls"] if r["call_id"] == args.call_id)
        report["decision_preflight"] = validate_decision(
            ROOT, record, json.loads(args.review_decision.read_bytes())
        )
    save_evaluation(report, args.output)
    print(
        json.dumps(
            {
                key: report[key]
                for key in (
                    "scanned_journals",
                    "states",
                    "blockers_by_model",
                    "integrity_errors",
                    "unassigned_without_task",
                    "startup_eligible",
                )
            }
        )
    )
