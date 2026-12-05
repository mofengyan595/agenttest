"""Freeze and run the five-position E3 development batch against the isolated E1 fixtures."""

import argparse
import asyncio
import os
import sys
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit

from agenttest.eval_v2.archive import verify_archive
from agenttest.eval_v2.freeze import checkout_identity
from agenttest.evaluation import save_evaluation
from agenttest.llm_planner import ModelSettings
from agenttest.report import fingerprint

# The archived G1 adapters use sibling imports when run as scripts.
SCRIPT_ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(SCRIPT_ROOT.parent), str(SCRIPT_ROOT)]
from scripts.e1_live import ARMS, FROZEN_SHA, RELAY_RATES, Wire, read, run_positions  # noqa: E402
from scripts.e1_product_preflight import G2, ROLE_ENV  # noqa: E402
from scripts.e1_product_preflight import POSITIONS as E1_POSITIONS  # noqa: E402
from scripts.e1_usage_review import (  # noqa: E402
    FILES,
    ROOT,
    collect,
    disposition_bundle,
    proposal,
    remaining_blockers,
    sha,
)

LOCAL = ROOT / ".eduwork"
FROZEN = LOCAL / "e1-final-dec03"
E2 = "75a40556cffddf2eb883c783cf0e6dc958a71048"
SCOPE = "E3_DEVELOPMENT_ONLY"
ORDER = {
    "ecnu-plus": ["C701"],
    "ecnu-max": ["C704", "C705"],
    "gpt-6.2-sol": ["C701"],
    "claude-sonnet-5-5": ["C701"],
}
OUTPUT_LIMIT = 8192
POSITIONS = {case: dict(generations=30, tokens=500_000, seconds=1800, requests=p["requests"])
             for case, p in E1_POSITIONS.items()}
PAID_POSITION = dict(generations=20, tokens=200_000, seconds=1200)


class E3Wire(Wire):
    product_recovery = True
    dataset_version = "e3-development-20261205"
    relay_caps = dict.fromkeys(RELAY_RATES, Decimal("2"))
    cost_margin = Decimal("1.25")


def profiles():
    result = {}
    for name, cases in ORDER.items():
        paid = name in RELAY_RATES
        overrides = PAID_POSITION if paid else {}
        limits = [dict(POSITIONS[case], **overrides) for case in cases]
        result[name] = dict(
            positions=cases, position_overrides=overrides, max_output=OUTPUT_LIMIT,
            max_input=80_000 if paid else 100_000, timeout=120 if paid else 180,
            **{key: sum(p[key] for p in limits) for key in ("generations", "tokens", "requests")},
        )
    return result


def reviewed_providers(schedule):
    settings = {}
    for name, profile in schedule.items():
        cfg = ModelSettings.from_env_file(ROOT / FILES[name], environ={})
        paid = name in RELAY_RATES
        expected = ("https://codex.dakeai.cc/v1" if paid
                    else "https://chat.ecnu.edu.cn/open/api/v1")
        if cfg.model != name or cfg.base_url != expected:
            raise ValueError("E3_MODEL_ORIGIN_DRIFT")
        settings[name] = ModelSettings.model_validate(dict(
            cfg.model_dump(), timeout=profile["timeout"], max_input_tokens=profile["max_input"],
            max_output_tokens=profile["max_output"], max_total_tokens=profile["tokens"],
        ))
    return settings


def checked_ci(path):
    ci = read(path)
    runs, jobs = ci["runs"], ci["jobs"]
    if (ci["head_sha"] != E2 or len(runs) != 2 or len(jobs) != 7
            or len({row["id"] for row in jobs}) != 7
            or any(row["status"] != "completed" or row["conclusion"] != "success"
                   for row in [*runs, *jobs])
            or {row["run_id"] for row in jobs} != {row["id"] for row in runs}):
        raise ValueError("E3_E2_CI_NOT_VERIFIED")
    return ci


def checked_termination(path):
    original = LOCAL / "e1-p3a3-pending-evidence-dec05.json"
    evidence = read(original)
    observation = read(path)
    if (evidence["local_lifecycle"] != "TERMINATED" or evidence["dispatch"] != "UNPROVEN"
            or evidence["launcher_exit_code"] != 1 or evidence["control_signal"] != "CTRL_C"
            or observation["historical_evidence_sha256"] != sha(original)
            or observation["matching_processes"] != []
            or any(sha(ROOT / relative) != expected
                   for relative, expected in evidence["supporting_artifacts"].items())):
        raise ValueError("E3_HISTORICAL_RESERVATION_STILL_BLOCKED")
    return evidence, observation


def freeze(ci, process_check, schedule, settings):
    e1_manifest = FROZEN / "manifest.json"
    if sha(e1_manifest) != FROZEN_SHA:
        raise ValueError("E3_HISTORICAL_FREEZE_DRIFT")
    previous = read(e1_manifest)
    verify_archive(G2)
    scoped_path = G2 / "scoped-openapi.json"
    scoped_sha = sha(scoped_path)
    if scoped_sha != previous["approved_g2_source_sha256"]:
        raise ValueError("E3_APPROVED_CONTRACT_DRIFT")
    cold = {(row["model"], row["position"]): row["archive_sha256"] for row in previous["cold_rows"]}
    sources = []
    for name, cases in ORDER.items():
        for case in cases:
            archive = FROZEN / name / case
            verify_archive(archive)
            archive_sha = sha(archive / "archive.json")
            if archive_sha != cold[name, case]:
                raise ValueError("E3_COLD_POSITION_ARCHIVE_DRIFT")
            sources.append(dict(model=name, position=case, archive_sha256=archive_sha))
    price_bounds = {}
    for name, (inp, out) in RELAY_RATES.items():
        tokens = schedule[name]["tokens"]
        output = min(tokens, schedule[name]["generations"] * OUTPUT_LIMIT)
        bound = max(inp * tokens, inp * (tokens - output) + out * output) / 1_000_000
        covered = bound * E3Wire.cost_margin
        if covered > E3Wire.relay_caps[name]:
            raise ValueError("E3_RELAY_ESTIMATED_BUDGET_EXCEEDED")
        price_bounds[name] = dict(base_usd=str(bound), reserved_usd=str(covered),
                                  limit_usd=str(E3Wire.relay_caps[name]))
    return dict(
        classification="DEVELOPMENT_ONLY", dataset_version=E3Wire.dataset_version,
        independent_reviews=0, checkout=checkout_identity(ROOT), delivered_e2=E2,
        e2_ci=ci, prior_position_archives=sources, approved_g2_source_sha256=scoped_sha,
        profiles=schedule, positions=POSITIONS, order=list(ORDER),
        approved_gateway_groups=ARMS, model_origins={name: urlsplit(cfg.base_url).netloc
                                                   for name, cfg in settings.items()},
        paid_cost=price_bounds, authority_sha256=sha(ROOT / "AGENTS.md"),
        historical_process_check_sha256=fingerprint(process_check),
    ), scoped_path.read_bytes()


def admit(manifest, termination, process_check):
    original = read(LOCAL / "e1-usage-review-dec03.json")
    current = collect(ROOT)
    if (current["unassigned_without_task"] != original["unassigned_without_task"]
            or any(set(current["profile_groups"][name]["shared"]) != set(group)
                   for group in ARMS.values() for name in group)):
        raise ValueError("E3_HISTORICAL_OR_GATEWAY_DRIFT")
    reviewed = dict(proposal(original, current, fingerprint(manifest)), scope=SCOPE)
    pending, = reviewed["groups"]["p3a3_pending"]
    if pending["call_id"] != termination["call_id"] or pending["original_task_or_position"] != (
            termination["task_id"]):
        raise ValueError("E3_HISTORICAL_RESERVATION_IDENTITY_CHANGED")
    approval = dict(
        proposal_sha256=fingerprint(reviewed),
        operator_authorization_sha256=manifest["authority_sha256"],
        choices=dict(ecnu_unknown="one_call_exceptions", claude_unknown="one_call_exceptions",
                     p3a3_pending="accept_terminated_dispatch_unproven"),
        termination_evidence=dict(process_evidence_sha256=fingerprint(process_check),
                                  operator_confirms_ended=True),
    )
    bundle = disposition_bundle(reviewed, approval)
    if any(remaining_blockers(reviewed, bundle, name) for name in ORDER):
        raise ValueError("E3_HISTORICAL_USAGE_BLOCKED")
    return bundle


async def run(output, ci_path, process_path):
    schedule = profiles()
    settings = reviewed_providers(schedule)
    termination, observation = checked_termination(process_path)
    manifest, scoped = freeze(checked_ci(ci_path), observation, schedule, settings)
    authorization = admit(manifest, termination, observation)
    output.mkdir(parents=True, exist_ok=False)
    save_evaluation(manifest, output / "manifest.json")
    save_evaluation(authorization, output / "usage-dispositions.json")
    save_evaluation(observation, output / "pending-process-check.json")
    save_evaluation(dict(provider_mode="REAL", manifest_sha256=fingerprint(manifest),
                         dispositions_sha256=fingerprint(authorization)), output / "startup.json")
    secrets = tuple({*[cfg.api_key.get_secret_value().encode() for cfg in settings.values()],
                     *[value.encode() for value in ROLE_ENV.values()]})
    await run_positions(ORDER, settings, FROZEN, output, scoped, secrets, transport=None,
                        profiles=schedule, positions=POSITIONS, wire_type=E3Wire,
                        checkout_sha256=manifest["checkout"]["checkout_sha256"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--e2-ci", type=Path, required=True)
    parser.add_argument("--process-check", type=Path, required=True)
    args = parser.parse_args()
    os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
    asyncio.run(run(args.output, args.e2_ci, args.process_check))
