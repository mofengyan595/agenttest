"""Read-only review checks for the exact M3 identity and disposition rules."""

from pathlib import Path

import pytest

from agenttest.report import fingerprint
from scripts import e1_usage_review


@pytest.fixture
def archived_call(monkeypatch):
    row = dict(
        call_id="1" * 32,
        original_task_or_position="F1",
        state="UNKNOWN",
        task_state=None,
        original_request_sha256="2" * 64,
        eligible_methods=["provider_receipt", "explicit_one_call_exception"],
    )
    row["authorization_identity_sha256"] = fingerprint(row)
    monkeypatch.setattr(e1_usage_review, "collect", lambda _: {"calls": [row]})
    return row


def test_archived_exception_is_checked_without_applying_it(archived_call):
    decision = dict(
        method="explicit_one_call_exception",
        original_identity_sha256=archived_call["authorization_identity_sha256"],
        evidence=dict(
            source="EXPLICIT_OPERATOR_EXCEPTION",
            authorization_sha256="3" * 64,
            scope="THIS_CALL_ONLY_PRESERVE_UNKNOWN",
        ),
    )
    result = e1_usage_review.validate_decision(Path("."), archived_call, decision)
    assert result == dict(
        validated=True, persisted=False, call_id="1" * 32, method="explicit_one_call_exception"
    )
    assert archived_call["state"] == "UNKNOWN"
    with pytest.raises(ValueError, match="WRONG_IDENTITY"):
        e1_usage_review.validate_decision(
            Path("."), archived_call, {**decision, "original_identity_sha256": "4" * 64}
        )


def test_zero_requires_provider_proof_and_pending_keeps_blocking(archived_call):
    decision = dict(
        method="provider_receipt",
        original_identity_sha256=archived_call["authorization_identity_sha256"],
        evidence=dict(
            source="OPERATOR_VERIFIED_PROVIDER_RECORD",
            provider_reference="fixture",
            evidence_sha256="3" * 64,
            input_tokens=0,
            output_tokens=0,
            total_tokens=0,
        ),
    )
    with pytest.raises(ValueError, match="ZERO_USAGE_REQUIRES_PROVIDER_CONFIRMATION"):
        e1_usage_review.validate_decision(Path("."), archived_call, decision)
    archived_call.update(state="PENDING", eligible_methods=[])
    with pytest.raises(ValueError, match="IDENTITY_CHANGED_OR_UNCONFIRMED"):
        e1_usage_review.validate_decision(Path("."), archived_call, decision)


@pytest.fixture
def reviewed_pool(archived_call):
    def identity(row):
        row = {k: v for k, v in row.items() if k != "authorization_identity_sha256"}
        return dict(**row, authorization_identity_sha256=fingerprint(row))

    ecnu = ["ecnu-max", "ecnu-plus"]
    relay = ["gpt-6.2-sol", "claude-sonnet-5-5"]
    rows = [
        identity(dict(archived_call, call_id=f"{i:032x}", provider="ChatECNU", gateway_group=ecnu))
        for i in range(31)
    ]
    rows.append(
        identity(
            dict(
                archived_call,
                model="claude-sonnet-5-5",
                provider="configured relay",
                gateway_group=relay,
            )
        )
    )
    rows.append(
        identity(
            dict(
                archived_call,
                call_id=e1_usage_review.PENDING_FROZEN_CALL,
                state="PENDING",
                model=None,
                original_request_sha256=None,
                ledger=e1_usage_review.PENDING_FROZEN_LEDGER,
                wal_sha256=None,
                gateway_group=ecnu + relay,
                eligible_methods=[],
            )
        )
    )
    inventory = dict(calls=rows, integrity_errors=[], profile_groups={})
    review = e1_usage_review.proposal(inventory, inventory, "f" * 64)
    approval = dict(
        proposal_sha256=fingerprint(review),
        operator_authorization_sha256="a" * 64,
        choices=dict(
            ecnu_unknown="one_call_exceptions", claude_unknown="hold", p3a3_pending="hold"
        ),
        termination_evidence=None,
    )
    return inventory, review, approval


def test_one_review_expands_to_independent_no_clobber_dispositions(reviewed_pool, tmp_path):
    inventory, review, approval = reviewed_pool
    bundle = e1_usage_review.disposition_bundle(review, approval)
    records = bundle["records"]
    assert len(records) == len({r["record_sha256"] for r in records}) == 31
    assert all(r["original"] in inventory["calls"] and not r["tokens_reconciled"] for r in records)
    assert all(r["original"]["state"] == "UNKNOWN" for r in records)
    assert e1_usage_review.remaining_blockers(review, bundle, "ecnu-plus") == [
        e1_usage_review.PENDING_FROZEN_CALL
    ]
    assert len(e1_usage_review.remaining_blockers(review, bundle, "claude-sonnet-5-5")) == 2
    path = tmp_path / "dispositions.json"
    e1_usage_review.write_dispositions(bundle, path)
    before = path.read_bytes()
    with pytest.raises(FileExistsError):
        e1_usage_review.write_dispositions({}, path)
    assert path.read_bytes() == before
    assert set(tmp_path.iterdir()) == {path}


def test_wrong_approval_or_new_usage_cannot_grant_startup(reviewed_pool):
    inventory, review, approval = reviewed_pool
    with pytest.raises(ValueError, match="INVENTORY_CHANGED"):
        e1_usage_review.proposal(inventory, dict(inventory, calls=[]), "f" * 64)
    with pytest.raises(ValueError, match="APPROVAL_INVALID"):
        e1_usage_review.disposition_bundle(review, dict(approval, proposal_sha256="0" * 64))
    bundle = e1_usage_review.disposition_bundle(review, approval)
    bundle["records"].pop()
    with pytest.raises(ValueError, match="DISPOSITIONS_CHANGED"):
        e1_usage_review.remaining_blockers(review, bundle, "ecnu-max")


def test_pending_exception_does_not_claim_unsent_or_invent_identity(reviewed_pool):
    _, review, approval = reviewed_pool
    choices = dict(
        approval["choices"],
        claude_unknown="one_call_exceptions",
        p3a3_pending="accept_terminated_dispatch_unproven",
    )
    with pytest.raises(ValueError, match="TERMINATION_EVIDENCE_REQUIRED"):
        e1_usage_review.disposition_bundle(review, dict(approval, choices=choices))
    bundle = e1_usage_review.disposition_bundle(
        review,
        dict(
            approval,
            choices=choices,
            termination_evidence=dict(
                process_evidence_sha256="b" * 64,
                operator_confirms_ended=True,
            ),
        ),
    )
    pending = bundle["records"][-1]
    assert pending["original"]["state"] == "PENDING"
    assert pending["original"]["original_request_sha256"] is None
    assert pending["evidence"]["dispatch"] == "UNPROVEN"
    assert pending["evidence"]["provider"] == "UNCONFIRMED"
    assert not pending["tokens_reconciled"]
    assert len(bundle["records"]) == 33
    assert all(
        not e1_usage_review.remaining_blockers(review, bundle, m) for m in e1_usage_review.FILES
    )


def test_followup_pending_approval_preserves_prior_authority(reviewed_pool):
    _, review, approval = reviewed_pool
    original = e1_usage_review.disposition_bundle(review, approval)
    followup = e1_usage_review.disposition_bundle(
        review,
        dict(
            approval,
            operator_authorization_sha256="b" * 64,
            choices=dict(
                ecnu_unknown="hold",
                claude_unknown="hold",
                p3a3_pending="accept_terminated_dispatch_unproven",
            ),
            termination_evidence=dict(
                process_evidence_sha256="c" * 64,
                operator_confirms_ended=True,
            ),
        ),
    )
    assert len(followup["records"]) == 1
    assert e1_usage_review.remaining_blockers(review, original, "ecnu-max", followup) == []
    assert len(e1_usage_review.remaining_blockers(review, original, "gpt-6.2-sol", followup)) == 1
    with pytest.raises(ValueError, match="DISPOSITION_DUPLICATED"):
        e1_usage_review.remaining_blockers(review, original, "ecnu-max", original)
