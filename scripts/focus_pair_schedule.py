"""Stop a frozen Focus schedule before setting up the next position."""

from agenttest.product_tasks import NON_REPAIRABLE_FOCUS

STOP_CODES = NON_REPAIRABLE_FOCUS | {
    "FOCUS_SOURCE_CHOICE_INVALID", "FOCUS_REQUIREMENT_SOURCE_INVALID",
    "FOCUS_SOURCE_REFERENCE_INVALID", "FOCUS_NEGATIVE_SOURCE_INVALID",
    "FOCUS_INPUT_SOURCE_INVALID", "MODEL_SECRET_OUTPUT", "MODEL_INPUT_REJECTED",
    "SUITE_MODEL_BUDGET_EXHAUSTED", "MODEL_TOKEN_BUDGET",
}


def position_stop(row):
    """Apply C1.2's frozen stop rules to trusted telemetry and validator diagnostics."""
    stats = row["stats"]
    if stats.get("usage_state") in {"UNKNOWN", "PENDING"}:
        return "MODEL_USAGE_UNKNOWN"
    if row["blocked_dispatch"] or row["sensitive_response"]:
        return "DISPATCH_OR_SENSITIVE_CONTENT_BLOCKED"
    metrics = row["metrics"]
    if metrics.get("authority_conflict") or metrics.get("source_conflict"):
        return "SEMANTIC_AUTHORITY_OR_SOURCE_CONFLICT"
    diagnostic = row.get("diagnostics") or {}
    codes = [diagnostic.get("code"), *diagnostic.get("violation_codes", ())]
    if reason := next((code for code in codes if code in STOP_CODES), None):
        return reason
    status = stats.get("http_status")
    if status is not None and status != 200:
        return f"PROVIDER_HTTP_{status}"
    if not row["dispatched"]:
        return "PRE_DISPATCH_FAILURE"
    quality = row["quality"]
    if quality and not (quality["mapping_complete"] and quality["ir_expected"]):
        return "VALIDATED_MAPPING_OR_IR_DIVERGENCE"
    return None


async def run_focus_positions(positions, ledger, journal, attempt, record):
    """Keep suffix rows without creating a task, reservation or transport for them."""
    results = []
    stop = None
    for position in positions:
        if stop is None:
            if ledger.usage_unknown or journal.model_usage_blocked():
                stop = "MODEL_USAGE_UNKNOWN"
            elif (ledger.model_calls >= ledger.max_model_calls
                  or ledger.known_tokens >= ledger.max_total_tokens):
                stop = "SUITE_MODEL_BUDGET_EXHAUSTED"
        if stop is not None:
            row = dict(position, state="NOT_ATTEMPTED", dispatched=0)
        else:
            row = await attempt(position)
            stop = ("MODEL_USAGE_UNKNOWN" if journal.model_usage_blocked()
                    else position_stop(row))
        row["stop_reason"] = stop
        record(row)
        results.append(row)
    return results, stop
