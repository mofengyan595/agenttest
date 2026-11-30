"""The product's autonomous test runtime: Deep Agents drives the existing deterministic services.

P1 established that ``ecnu-max`` provides real native tool calling through the adapter, that
Deep Agents can be narrowed to exactly the domain tools, and that the deterministic
Planning IR / preflight / policy / Executor chain stays the single exit for business HTTP. P2
turns that experiment into the product path:

* the **only** agent loop is Deep Agents' graph (``create_deep_agent``). There is no Python
  ``while`` around the model and no second supervisor deciding the next action;
* every tool is a narrow door onto machinery the product already owns: ``run_test_group`` calls
  the *same* ``ProductTasks.run_group`` the deterministic round used, and the obligation view
  comes from ``product_obligations.supervision_facts`` -- no second coverage calculation;
* the model chooses *what to test next* from a server-computed candidate set, reacts to
  structured refusals (missing precondition, rejected plan, duplicate retest, budget) and
  stops. It never authors an expectation, a URL, a command or a file;
* completion is decided afterwards by :mod:`agenttest.task_completion`, from measured
  evidence only. The model's closing prose is stored as an answer and is never a verdict.

Migration note: ``ProductTasks.supervise`` / ``RoundSupervisor`` remain importable as the
explicit ``LEGACY_SUPERVISOR`` fallback, but they are no longer the default path and are never
started beside this runtime.
"""

from __future__ import annotations

import asyncio
import json
import re
import time
from copy import deepcopy
from dataclasses import dataclass

from agenttest.case_diagnostics import public_diagnostic, rejection_error
from agenttest.deep_harness.loop import (
    REQUIRED_READ_SOURCE,
    _final_answer,
    _turns,
    catalogue_of,
    install_narrow_profile,
    verify_enforcement,
)
from agenttest.deep_harness.product_tools import ProductSession
from agenttest.deep_harness.skills import SKILL_ROOT, skill_files, skill_filesystem
from agenttest.diagnostics import design_failure_kind
from agenttest.model_input import diagnostic_view, safe_code
from agenttest.model_retry import TRANSIENT_STATUSES, retry_delay
from agenttest.obligation_gate import (
    ObligationGate,
    cleanup_state,
    continuation_text,
    formal_code,
    obligation_state,
    repair_constraint,
)
from agenttest.planning_ir import ClauseRole
from agenttest.product_obligations import (
    approved_scope,
    executed_evidence,
    negative_dispatch_floor,
    probe_ready,
    supervision_facts,
)
from agenttest.report import fingerprint
from agenttest.step_recovery import StepRecoveryBlocked
from agenttest.task_completion import (
    FUNCTIONAL,
    PRE_RELEASE,
    classify_task,
    evaluate,
    public_view,
    subject_scope,
)

ENGINE = "DEEP_AGENTS"
LEGACY = "LEGACY_SUPERVISOR"
DETERMINISTIC = "DETERMINISTIC"
AUTO = "AUTO"

TOOL_NAMES = (
    "get_contract",
    "get_approved_policies",
    "get_test_scope",
    "get_test_coverage",
    "run_test_group",
    "run_open_obligation",
    "read_test_report",
    "investigate_failure",
)

STOP_ANSWER = "ANSWER"
STOP_MODEL_CALL_LIMIT = "MODEL_CALL_LIMIT"
STOP_TOOL_CALL_LIMIT = "TOOL_CALL_LIMIT"
STOP_TURN_LIMIT = "TURN_LIMIT"
STOP_MODEL_ERROR = "MODEL_ERROR"
STOP_RUNTIME_ERROR = "RUNTIME_ERROR"
STOP_CANCELLED = "CANCELLED"
STOP_AUTHORITY_CHANGED = "AUTHORITY_CHANGED"
STOP_DEADLINE = "DEADLINE"

MAX_GROUP_RUNS = 3          # one broad attempt, one informed redesign, one formal repair
MAX_RUNTIME_REPAIRS = 1     # self-authored repairs per group, from the structured diagnostic
MAX_DESIGN_NOTE = 300       # model-authored constraint, the design prompt re-sends it
MAX_REPAIR_NOTE = 900       # runtime-authored repair constraint (structured diagnostic)
MAX_RESULT_BYTES = 6_000    # one tool result, re-sent on every following model turn
SCOPE_PAGE_SIZE = 6
ACTION_CHOICES = 4
# Context editing threshold for old tool output. P2 re-sent the first contract/policy/scope
# reads on every later turn (~20 KB per request by turn 3). Eight thousand approximate tokens
# leaves the recent four results untouched and only drops what has already been superseded.
CONTEXT_CLEAR_TRIGGER_TOKENS = 8_000
CLEARED_TOOL_RESULT = "[旧工具结果已清理；按 run_id 或 refresh=true 重新读取]"

SYSTEM_PROMPT = """你是 AgentTest 的接口测试助手。根据原始目标选读相关 Skill。
首次没有动作回执时用 get_test_scope 获取已批准动作。已有回执时直接使用。
Skill 指导测试方法，授权、断言和完成判据以工具为准。
从 next_step 或 next_actions 选择合法参数。动作回执已提供结果、证据和当前候选，无需例行读覆盖。
需要覆盖明细或证据时再读 get_test_coverage 或 read_test_report。
refresh=true 可恢复已清理的读取。
按 action_state 与 error.code/hint 判断派发、断言失败或拒绝。预算允许时处理仍可执行的义务，
禁止等价重试；从多个合法方案中自行选择，遇待审时等待任务所有者决定。
只经受控测试工具执行 HTTP。遵守批准断言、身份、前置条件和资源清理。结果未知的写操作不得重放。
结束时用中文引用真实证据，说明发现、未覆盖项和清理状态。完成状态由确定性判据计算。
"""


class AgentRuntimeUnavailable(RuntimeError):
    """An explicitly requested runtime cannot be guaranteed, so it must not be replaced silently."""


def _harness_available() -> bool:
    import importlib.util

    return bool(importlib.util.find_spec("deepagents")
                and importlib.util.find_spec("langchain"))


def resolve_engine(project, service) -> tuple[str, str]:
    """Resolve the autonomous runtime once per task; the reason is always reportable.

    ``AUTO`` (the project default) uses Deep Agents whenever the deployment configured a
    model factory and the optional dependencies are installed; otherwise the deterministic
    round runs unchanged and the reason is recorded. A project that *explicitly* asks for
    Deep Agents fails closed when it cannot be honoured instead of silently degrading.
    """
    budget = getattr(project.registration, "budget", None)
    requested = (getattr(budget, "loop_engine", AUTO) or AUTO).upper()
    factory = getattr(service, "agent_model_factory", None)
    installed = _harness_available()
    if requested == DETERMINISTIC:
        return DETERMINISTIC, "PROJECT_REQUESTED_DETERMINISTIC"
    if requested == LEGACY:
        return LEGACY, "PROJECT_REQUESTED_LEGACY_SUPERVISOR"
    if requested == ENGINE:
        if factory is None:
            raise AgentRuntimeUnavailable("AGENT_RUNTIME_MODEL_NOT_CONFIGURED")
        if not installed:
            raise AgentRuntimeUnavailable("AGENT_RUNTIME_DEPENDENCIES_NOT_INSTALLED")
        return ENGINE, "PROJECT_REQUESTED_DEEP_AGENTS"
    if factory is not None and installed:
        return ENGINE, "DEFAULT_DEEP_AGENTS"
    return DETERMINISTIC, ("AGENT_RUNTIME_MODEL_NOT_CONFIGURED" if factory is None
                           else "AGENT_RUNTIME_DEPENDENCIES_NOT_INSTALLED")


def _transient_model_error(exc: Exception) -> bool:
    """Only a transient gateway failure may be retried; budgets and rejections never are."""
    code = str(getattr(exc, "code", "") or "")
    if code in {"MODEL_TOKEN_BUDGET", "MODEL_CALL_BUDGET", "MODEL_INPUT_REJECTED",
                "MODEL_TOOL_CATALOG_INVALID", "MODEL_SECRET_OUTPUT", "MODEL_REFUSAL",
                "MODEL_USAGE_UNKNOWN"}:
        return False
    text = f"{code} {exc}"
    return any(marker in text for marker in (
        "MODEL_SERVICE_ERROR", "MODEL_TIMEOUT", "MODEL_CONNECTION_ERROR",
        "concurrency", "429", "502", "503", "504", "timed out"))


def _json(payload, limit: int = MAX_RESULT_BYTES) -> str:
    """Keep structured decision facts first, measuring the final serialized UTF-8."""
    def encode(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"), default=str)

    def fits(value):
        return len(encode(value).encode("utf-8")) <= limit

    text = encode(payload)
    if len(text.encode("utf-8")) <= limit:
        return text
    head = {"truncated": True}
    if not isinstance(payload, dict):
        return encode(head)

    def keep(key, value, *, target=head):
        target[key] = value
        if not fits(head):
            target.pop(key)

    error = payload.get("error")
    if isinstance(error, dict):
        keep("error", {})
        if "error" in head:
            for key in ("code", "retryable"):
                if key in error:
                    keep(key, error[key], target=head["error"])
    for key in ("ok", "status", "action_state", "group_id", "candidate_id", "run_id", "outcome",
                "executed", "requests", "next_step", "next_actions_total", "groups_total",
                "candidates_total", "budget", "evidence_refs", "cases_total", "steps_total",
                "step_offset", "open_obligations_total", "cleanup_proven", "complete",
                "operations_total", "count"):
        if key in payload:
            keep(key, payload[key])
    if "error" in head:
        for key in ("fields", "detail", "hint", "cases_total", "cases", "message"):
            if key in error:
                keep(key, error[key], target=head["error"])
        if error.get("cases") and "cases" not in head["error"]:
            keep("cases", [{"case_id": row["case_id"], "code": row["code"]}
                           for row in error["cases"]], target=head["error"])
    for key, fields in (
        ("next_actions", ("tool", "arguments", "action", "policies", "policies_total",
                          "required_inputs")),
        ("groups", ("group_id", "status", "design_blocker", "policies", "next_step",
                    "remaining_policy_ids", "failed_policy_ids",
                    "remaining_case_repair_available")),
        ("candidates", ("id", "action", "policies", "next_step")),
        ("cases", ("case_id", "run_id", "outcome", "status", "cleanup")),
        ("steps", ("step_id", "operation_id", "outcome", "reason")),
        ("operations", ("operation_id", "method", "approved")),
        ("policies", ("id", "operation_id", "roles", "statuses")),
    ):
        if rows := payload.get(key):
            keep(key, rows)
            if key not in head:
                keep(key, [{field: row[field] for field in fields if field in row}
                           if isinstance(row, dict) else row
                           for row in rows[:12]])
    for key in ("resources", "completion", "open_obligations"):
        if key in payload:
            keep(key, payload[key])
    keep("note", "部分细节已省略。用 operation_id 缩小目录，或分页读取 read_test_report。")
    return encode(head)


def _refusal(code: str, message: str, *, retryable: bool = True, hint: str = "",
             **extra) -> dict:
    payload = dict(ok=False, error=dict(code=code, message=message, retryable=retryable,
                                        hint=hint))
    payload.update(extra)
    return payload


@dataclass
class AgentSession:
    """One authorised product task, driven by the model but bounded by deterministic code."""

    scope: object
    tasks: object
    max_turns: int = 16
    max_tool_calls: int = 24
    max_model_calls: int = 8
    execution: object | None = None
    obligations: object | None = None

    def __post_init__(self):
        svc = self.scope.svc
        self.svc = svc
        self.project = self.scope.project
        self.summary = self.scope.summary
        self.text = self.scope.text
        self.ledger = self.scope.ledger
        self.facts = ProductSession(project=self.project, store=svc.reports,
                                    text=self.text, environ=svc.environ,
                                    summary=self.summary)
        if self.execution is not None:
            self.max_turns = int(self.execution.limit("agent_turns") or self.max_turns)
            self.max_tool_calls = int(self.execution.limit("agent_tool_calls")
                                      or self.max_tool_calls)
            self.facts.max_requests = int(self.execution.limit("http_requests")
                                          or self.facts.max_requests)
            self.facts.max_executed_plans = int(
                self.execution.limit("obligation_runs") or self.facts.max_executed_plans)
        self.tool_calls: list[dict] = []
        self.business_action_lock = asyncio.Lock()
        self.group_runs: dict[str, int] = {}
        self.obligation_runs = 0
        self.group_notes: dict[str, str] = {}
        self.repair_runs: dict[str, int] = {}
        self.generation = 0
        self.seen: dict[str, dict] = {}
        self.stop = "RUNNING"
        self.error: dict | None = None
        self.started = time.monotonic()
        self.max_seconds = float(getattr(self.scope, "max_seconds", 0) or 0)
        if self.execution is not None:
            self.max_seconds = float(self.execution.limit("seconds") or self.max_seconds)
        self.answer = ""
        self.context_trace: list[dict] = []
        self.budget_trace: list[dict] = []
        self.gate_log: list[dict] = []
        # Publish the runtime identity before the first action so a cancel/timeout still has
        # an auditable owner even when no tool ever ran.
        self.flush()

    # ------------------------------------------------------------------ audit + budget
    def record(self, name: str, *, phase: str = "done", **fields) -> None:
        row = dict(tool=name, phase=phase, at=round(time.monotonic() - self.started, 3),
                   **fields)
        self.tool_calls.append(row)
        self.flush()

    def flush(self) -> None:
        """Keep the runtime audit on the task summary so a crash cannot erase it."""
        self.summary["agent_runtime"] = self.public_state()

    def durable_state(self) -> dict:
        return dict(tool_calls=self.tool_calls, group_runs=self.group_runs,
                    obligation_runs=self.obligation_runs, group_notes=self.group_notes,
                    repair_runs=self.repair_runs,
                    generation=self.generation, seen=self.seen, context_trace=self.context_trace,
                    budget_trace=self.budget_trace, gate_log=self.gate_log,
                    obligations=(self.obligations.public() if self.obligations else None),
                    active_seconds=time.monotonic() - self.started)

    def restore(self, state: dict) -> None:
        for key in ("tool_calls", "group_runs", "obligation_runs", "group_notes", "repair_runs",
                    "generation", "seen", "context_trace", "budget_trace"):
            setattr(self, key, state[key])
        # Added after the first durable checkpoints: a resumed run from before the obligation
        # gate has no gate log and no gate counters, and must not fail on the missing keys.
        self.gate_log = list(state.get("gate_log") or ())
        if self.obligations is not None:
            self.obligations.restore(state.get("obligations"))
        self.started -= state["active_seconds"]
        self.flush()

    def note_tool_error(self, tool: str, exc: BaseException) -> None:
        """Keep the traceback of a tool defect in the evidence, never in the model's view.

        The model only receives the class name; the full traceback is
        what a developer needs to repair the product, and losing it would make a tool crash
        indistinguishable from a legitimate refusal.
        """
        import traceback

        rows = self.summary.setdefault("tool_errors", [])
        if len(rows) < 8:
            rows.append(dict(tool=tool, error=type(exc).__name__,
                             message=str(exc)[:400],
                             traceback=traceback.format_exc()[-4000:]))

    def public_state(self) -> dict:
        return dict(engine=ENGINE, stop_reason=self.stop, error=self.error,
                    tool_calls=list(self.tool_calls),
                    group_runs=dict(self.group_runs),
                    repair_runs=dict(self.repair_runs),
                    attempts=list(self.scope.state.get("attempts") or ()),
                    elapsed_ms=round((time.monotonic() - self.started) * 1000, 3),
                    context_trace=list(self.context_trace),
                    budget_trace=list(self.budget_trace),
                    obligations=(self.obligations.public() if self.obligations else None),
                    gate_log=list(self.gate_log),
                    answer=self.answer[:2000],
                    tools=list(TOOL_NAMES))

    def _budget_view(self) -> dict:
        ledger = self.ledger
        view = dict(requests_left=max(0, ledger.max_requests - ledger.requests),
                    model_calls_left=max(0, ledger.max_model_calls - ledger.model_calls),
                    tokens_left=max(0, ledger.max_total_tokens - ledger.known_tokens),
                    tool_calls_left=max(0, self.max_tool_calls - len(self.tool_calls)),
                    turns_left=max(0, self.max_turns - len(
                        [row for row in self.tool_calls if row["tool"] in
                         ("run_test_group", "run_open_obligation")])),
                    seconds_left=(max(0.0, self.max_seconds - (time.monotonic() - self.started))
                                  if self.max_seconds else None))
        if self.execution is not None:
            view["mode"] = self.execution.plan.mode
            view["no_progress_rounds"] = self.execution.no_progress_rounds
            view["growths"] = len(self.execution.growths)
        return view

    # ------------------------------------------------------------------ adaptive budget
    def _sync_allowance(self) -> None:
        """Keep the shared ledger and the loop caps in step with the current allowance.

        The ledger is the single place ``BudgetPlanner``/``BudgetTransport`` read, so growth
        must land there; the business-HTTP number is deliberately never written here.
        """
        if self.execution is None:
            return
        self.execution.apply_allowance(self.ledger)
        self.max_turns = max(self.max_turns, int(self.execution.limit("agent_turns") or 0))
        self.max_tool_calls = max(self.max_tool_calls,
                                  int(self.execution.limit("agent_tool_calls") or 0))
        self.facts.max_executed_plans = max(self.facts.max_executed_plans,
                                            int(self.execution.limit("obligation_runs") or 0))
        self.max_seconds = float(self.execution.limit("seconds"))

    def observe_progress(self, *, trigger: str, active: bool = True) -> dict:
        """One deterministic observation point after a business action.

        It is called only at action boundaries (never after a read tool), so re-reading a
        page cannot be mistaken for progress and cannot spend the no-progress allowance.
        """
        if self.execution is None:
            return dict(progress=False, kinds=[], growths=[], no_progress_rounds=0)
        observed = self.execution.observe(self.summary, active=active)
        if observed.get("growths"):
            self._sync_allowance()
        if observed.get("progress") or observed.get("no_progress_rounds"):
            self.budget_trace.append(dict(
                trigger=trigger, elapsed_ms=round((time.monotonic() - self.started) * 1000, 3),
                progress=observed.get("progress"),
                kinds=observed.get("kinds") or [],
                growths=observed.get("growths") or [],
                no_progress_rounds=observed.get("no_progress_rounds"),
                model_calls=self.ledger.model_calls, requests=self.ledger.requests))
        if self.execution.stopped:
            self._stop(self.execution.stop_reason)
            observed["stopped"] = self.execution.stop_reason
        return observed

    def _stop(self, reason: str) -> None:
        if self.stop == "RUNNING":
            self.stop = reason

    def _operable(self) -> dict | None:
        """Deterministic gate before any business action; returns a refusal payload or None."""
        if self.stop != "RUNNING":
            return _refusal("RUNTIME_STOPPED", f"本轮已停止（{self.stop}），不再执行业务动作。",
                            retryable=False, hint="结束并总结已有证据。")
        if getattr(self.svc, "_shutting_down", False):
            self._stop(STOP_CANCELLED)
            return _refusal("TASK_CANCELLED", "操作者已取消本任务。", retryable=False,
                            hint="停止；保留已有证据，不重放请求。")
        try:
            self.scope.guard()
        except Exception:
            self._stop(STOP_AUTHORITY_CHANGED)
            return _refusal("AUTHORITY_CHANGED", "项目授权或版本在任务执行期间发生变化。",
                            retryable=False, hint="停止；重新检查授权后再提交新任务。")
        if self.ledger.requests >= self.ledger.max_requests:
            return _refusal("REQUEST_BUDGET_EXHAUSTED", "本轮 HTTP 请求预算已用尽。",
                            retryable=False, hint="停止并总结已获得的证据。")
        if (self.ledger.model_calls >= self.ledger.max_model_calls
                and not (getattr(self.scope, "tool", None) or {}).get("design")):
            return _refusal("MODEL_BUDGET_EXHAUSTED", "本轮模型调用预算已用尽。",
                            retryable=False, hint="停止并总结已获得的证据。")
        if sum(row["phase"] != "start" for row in self.tool_calls) >= self.max_tool_calls:
            return _refusal("TOOL_BUDGET_EXHAUSTED", "本轮工具调用次数已用尽。",
                            retryable=False, hint="停止并总结已获得的证据。")
        if self.execution is not None and self.execution.stopped:
            self._stop(self.execution.stop_reason)
            return _refusal(self.execution.stop_reason,
                            self.execution.stop_detail or "本轮已按预算停止。",
                            retryable=False, hint="停止并总结已获得的证据。")
        reserve = self._cleanup_reserve()
        if reserve and self.ledger.requests >= self.ledger.max_requests - reserve:
            return _refusal("CLEANUP_RESERVE_REACHED",
                            f"剩余请求只够清理仍未释放的 {reserve} 个资源，不能再开新测试。",
                            retryable=False,
                            hint="先用已批准删除策略清理本轮资源，或结束并报告待人工核实项。")
        if self.max_seconds and time.monotonic() - self.started > self.max_seconds:
            if self.execution is not None:
                # A round that is still producing evidence may earn one more time slice;
                # a stagnant one stops here instead of idling into the outer timeout.
                self.observe_progress(trigger="deadline")
                if self.stop == "RUNNING":
                    self.max_seconds = float(self.execution.limit("seconds")
                                             or self.max_seconds)
                    if time.monotonic() - self.started <= self.max_seconds:
                        return None
            self._stop(STOP_DEADLINE)
            return _refusal("TASK_DEADLINE", "本轮已达到时间上限。", retryable=False,
                            hint="停止并总结已获得的证据。")
        return None

    def _cleanup_reserve(self) -> int:
        """Requests kept back while a resource this round created is still not released."""
        if self.execution is None:
            return 0
        pending = sum(
            1 for case in self.summary.get("cases") or ()
            for row in case.get("resource_lifecycle") or ()
            if row.get("status") in {"OWNED", "CLEANUP_PENDING", "CLEANUP_OUTCOME_UNKNOWN",
                                     "MUTATION_OUTCOME_UNKNOWN"})
        return int(self.execution.limit("cleanup_reserve_requests") or 0) if pending else 0
        return None

    # ------------------------------------------------------------------ deterministic views
    def _facts(self, *, remaining: dict | None = None) -> dict:
        attempts = list(self.scope.state.get("attempts") or ())
        mode = (self.summary.get("focus") or {}).get("mode")
        evidence = executed_evidence(self.summary)
        unavailable = set()
        for group in self.summary.get("groups") or ():
            owned = group.get("policy_ids") or ()
            if owned:
                available = self._group_available(group)
                unavailable.update(key for key in owned if key in evidence or not available)
        return supervision_facts(
            project=self.project, summary=self.summary, text=self.text,
            remaining=remaining or self._budget_view(),
            allow_negatives=(mode != "selected" or self._classification()["kind"] == PRE_RELEASE
                             or self.text == getattr(self.tasks, "DEFAULT_ROUND", None)),
            attempts=attempts, unavailable_policies=unavailable,
            attempted=[item.get("target") for item in attempts if item.get("target")])

    def _classification(self) -> dict:
        return classify_task(self.text)

    def _subject(self) -> dict:
        return subject_scope(self.project, self.text, self._classification()["kind"])

    def _group_view(self) -> list[dict]:
        evidence = executed_evidence(self.summary)
        policies = {policy.id: policy for policy in self.project.registry.definitions()}
        presence = self._subject().get("optional_presence_policy")
        rows = []
        for group in self.summary.get("groups") or ():
            group_id = group.get("id")
            members = list(group.get("primary") or ())
            related = group.get("policy_ids") or [policy.id for policy in policies.values()
                       if policy.operation_id in members and policy.negative is None
                       and policy.id != presence]
            measured = [policy_id for policy_id in related if policy_id in evidence]
            failed = [policy_id for policy_id in measured
                      if not evidence[policy_id]["passed"]]
            status = group.get("status") or "PENDING"
            runs = self.group_runs.get(group_id, 0)
            blocker, repair = self._group_admission(group)
            runnable = (not blocker and self._group_has_budget(group)
                        and not (related and len(measured) == len(related)))
            row = dict(group_id=group_id, operations=members,
                       policy_ids=related,
                       status=status, runs=runs,
                       attempts_left=max(0, MAX_GROUP_RUNS - runs),
                       design_blocker=blocker,
                       remaining_case_repair_available=repair is not None,
                       reason=(group.get("reason") or "")[:200] or None,
                       measured_policy_ids=measured, failed_policy_ids=failed,
                       next_step=(dict(tool="run_test_group",
                                       arguments={"group_id": group_id})
                                  if runnable else None))
            if group.get("policy_ids"):
                row["remaining_policy_ids"] = [key for key in related if key not in evidence]
                row["obligation_coverage"] = self._batch_coverage(group_id, related, evidence)
                row["minimum_requests"] = negative_dispatch_floor(
                    self.project.target, policies, row["remaining_policy_ids"])
            if runnable and status in {"NOT_EXECUTED", "REJECTED"} and runs:
                if repair is None and self.formal_repair_note(group_id) is None:
                    row["next_step"]["required_inputs"] = ["design_note"]
                    row["retry_hint"] = "按当前诊断补充一条新的设计约束后再提交。"
            rows.append(row)
        return rows

    def _batch_coverage(self, group_id, policy_ids, evidence):
        rejected = {case["preflight_diagnostic"].get("detail", {}).get("obligation_id")
                    for case in self.summary.get("cases") or ()
                    if case.get("group_id") == group_id and case.get("preflight_diagnostic")}
        return [dict(obligation_id=key, state=(
            "MEASURED" if key in evidence else "PREFLIGHT_REJECTED" if key in rejected
            else "NOT_COVERED")) for key in policy_ids]

    def _candidate_view(self, facts: dict, groups: list[dict]) -> list[dict]:
        if not self._action_budget_available() or self._obligation_limit_reached():
            return []
        # Keep the owning group's actionable remainder ahead of other indications when paging.
        # This includes both same-design repair and an existing formal retry.
        owned = {key for group in groups if group["next_step"]
                 for key in group.get("remaining_policy_ids", ())}
        candidates = sorted(facts.get("candidates") or (),
                            key=lambda item: owned.isdisjoint(item["policies"]))
        return [dict(id=item["id"], action=item["action"], kind=item["kind"],
                     operations=item["operations"], policies=item["policies"],
                     next_step=dict(tool="run_open_obligation",
                                    arguments={"candidate_id": item["id"]}))
                for item in candidates]

    def required_initial_read(self) -> str | None:
        """Prove one mandatory, input-free GET independently of the candidate's uniqueness."""
        ir = getattr(self.scope, "planning_ir", None)
        target = self.project.target
        focus = self.summary.get("focus") or {}
        if (self.obligations is None or target.allow_mutations or self.ledger.requests
                or self.scope.state.get("attempts") or self.summary.get("cases")
                or self._obligation_limit_reached() or not self._action_budget_available()
                or self._classification()["kind"] != FUNCTIONAL or focus.get("mode") != "selected"
                or any(self.summary.get(key) for key in (
                    "questions", "pending_input_questions", "pending_negative_values",
                    "permission_requirements", "requested_checks", "response_requirements",
                    "http_status_requirements"))
                or any(focus.get(key) for key in ("pending_questions", "input_requirements",
                                                 "input_questions", "expectation_questions"))
                or not cleanup_state(self.project, self.summary)["proven"]):
            return None
        if (ir is None or len(ir.instances) != 1 or len(ir.clauses) != 1
                or len(ir.normalized_requirements) != 1 or ir.ambiguities or ir.resources
                or ir.edges or ir.constraints):
            return None
        step, = ir.instances
        clause, = ir.clauses
        requirement, = ir.normalized_requirements
        if (clause.role != ClauseRole.REQUEST or step.origin != "FOCUS"
                or requirement.get("disposition") != "required"
                or step.source_id != clause.source_id or step.source_quote != clause.text
                or step.source_quote not in self.text or step.role is not None
                or step.arguments or step.assertions or step.resource_id or step.phase
                or ir.order != [step.instance_id]
                or not re.fullmatch(r"(?:请\s*)?(?:测试|验证)\s*" + re.escape(step.operation_id)
                                    + r"(?:\s*接口)?[。.!！]?", self.text.strip())):
            return None
        state = obligation_state(self.project, self.summary)
        if state["approved"] != 1 or state["pending_total"] != 1:
            return None
        (pending,) = state["pending"]
        if (pending["operation_id"], pending["policy_id"]) != (step.operation_id, step.policy_id):
            return None
        operation = next((op for op in self.project.contract.operations
                          if op.operation_id == step.operation_id), None)
        policy = next((p for p in self.project.registry.definitions() if p.id == step.policy_id),
                      None)
        if (operation is None or operation.method != "GET" or operation.parameters
                or "{" in operation.path or operation.request_body or operation.security
                or step.operation_id in target.credential_inputs or policy is None
                or policy.roles != [None] or policy.required_bindings
                or not probe_ready(policy, operation) or policy.assertions.status is None
                or not all(200 <= code < 300 for code in policy.assertions.status.codes)):
            return None
        candidates = self._facts().get("candidates") or ()
        if len(candidates) != 1:
            return None
        candidate, = candidates
        if (candidate["action"] == "READ_PROBE" and candidate["policies"] == [step.policy_id]
                and candidate["operations"] == [step.operation_id]):
            return candidate["id"]
        return None

    def scope_view(self, *, offset: int = 0) -> dict:
        """Approved scope and action selection, with bounded group and candidate pages."""
        facts = self._facts()
        classification = self._classification()
        groups = self._group_view()
        candidates = self._candidate_view(facts, groups)
        subject = self._subject()
        subject = {key: subject[key] for key in ("basis", "operations", "resolved",
                                                "whole_project") if key in subject}
        inventory = (self.summary.get("inventory") or {}).get("operations") or []
        blocked = [dict(operation_id=item.get("operation_id"), state=item.get("state"),
                        reason=(item.get("reason") or "")[:200] or None,
                        next_step=(item.get("next_step") or "")[:200] or None)
                   for item in inventory if item.get("state") != "READY"]
        out_of_scope = [item.get("operation_id") for item in inventory
                        if item.get("state") == "READY"
                        and item.get("operation_id") not in {
                            operation for group in groups
                            for operation in group["operations"]}]
        end = offset + SCOPE_PAGE_SIZE
        next_step = (dict(tool="get_test_scope", arguments={"offset": end})
                     if end < max(len(groups), len(candidates)) else None)
        page = []
        for row in groups[offset:end]:
            group = {key: row[key] for key in ("group_id", "operations", "status", "design_blocker",
                         "reason", "minimum_requests", "attempts_left", "retry_hint", "next_step")
                     if key in row and row[key] is not None}
            group["next_step"] = row["next_step"]
            if "remaining_policy_ids" in row:
                # A repair consumer needs to distinguish untouched, failed and repairable.
                group.update({key: row[key] for key in ("remaining_policy_ids", "failed_policy_ids",
                                                       "remaining_case_repair_available")})
                group["policies_total"] = len(row["remaining_policy_ids"])
            else:
                policies = row["policy_ids"]
                group.update(policies=policies[:SCOPE_PAGE_SIZE], policies_total=len(policies))
            page.append(group)
        return dict(task=dict(kind=classification["kind"], subject=subject),
                    groups=page, candidates=candidates[offset:end],
                    groups_total=len(groups), candidates_total=len(candidates),
                    blocked_operations=blocked[:6] if offset == 0 else [],
                    out_of_scope_operations=out_of_scope[:6] if offset == 0 else [],
                    open_obligations_total=len(facts.get("open_obligations") or ()),
                    budget=self._budget_view(),
                    completion={"complete": self._completion_preview()["complete"]},
                    next_step=next_step)

    def coverage_view(self) -> dict:
        facts = self._facts()
        resources = facts["resources"]
        return dict(
            requests_used=self.ledger.requests,
            satisfied_total=len(facts.get("satisfied_obligations") or ()),
            open_obligations=[{key: row[key] for key in ("policy_id", "operation_id", "state")}
                              for row in facts["open_obligations"][:12]],
            open_obligations_total=len(facts.get("open_obligations") or ()),
            confirmed_anomalies=(facts.get("confirmed_anomalies") or [])[:6],
            unconfirmed_causes=(facts.get("unconfirmed_causes") or [])[:6],
            investigations=(facts.get("investigations") or [])[:6],
            resources={"total": resources["total"], "pending": resources["pending"][:6]},
            # A rejected design is the one fact a repair depends on. It is repeated here as a
            # bounded structured summary so trimming old tool output can never remove the code
            # and the missing dependency the model must act on.
            design_failures=[
                dict(group_id=row.get("group_id"), reason=row.get("reason"),
                     diagnostic=public_diagnostic(row.get("diagnostic")))
                for row in (self.summary.get("design_records") or ())[-4:]
                if row.get("status") == "REJECTED"],
            evidence_refs=self.evidence_refs(),
            completion=self._completion_preview())

    def _completion_preview(self) -> dict:
        report = evaluate(self.project, self.summary, self.text,
                          stop=dict(reason=self.stop if self.stop != "RUNNING"
                                    else "NO_FURTHER_ACTION"))
        return {key: report[key] for key in ("complete", "unmet", "flags", "coverage")}

    def action_view(self, payload: dict) -> dict:
        """One action receipt plus current choices, without re-sending the scope document."""
        view = dict(payload)
        error = view.get("error") or {}
        design = view.get("design") or {}
        requests = view.get("requests", 0)
        cases = view.get("cases") or ()
        all_rejected = bool(cases) and all(case["status"] == "REJECTED" for case in cases)
        outcomes = {case["outcome"] for case in cases} | {view.get("outcome")}
        if error.get("code") == "TOOL_ERROR":
            state = "TOOL_ERROR"
        elif requests:
            state = ("ASSERTION_FAILED" if "ASSERTION_FAILED" in outcomes else
                     "EXECUTION_FAILED" if outcomes - {"PASS", None} else "DISPATCHED")
        elif all_rejected or view.get("note") == "SUPERVISION_PROBE_REJECTED":
            state = "PREFLIGHT_REJECTED"
        elif design.get("status") == "REJECTED":
            state = "DESIGN_REJECTED"
        elif "requests" not in view:
            state = "ADMISSION_REJECTED"
        else:
            state = "NOT_DISPATCHED"
        view.update(action_state=state, executed=bool(requests), requests=requests,
                    ok=bool(requests) and state != "TOOL_ERROR")
        if requests:
            view["cleanup_proven"] = cleanup_state(self.project, self.summary)["proven"]
        view.pop("operations", None)  # already listed on the selected scope row
        if design:
            view["design"] = {key: value for key, value in design.items()
                              if value is not None and not (error and key in
                                                           {"code", "fields", "detail"})}
        view["cases"] = [{key: value for key, value in case.items()
                          if value is not None and value != [] and key != "operations"}
                         for case in cases]
        if view.get("run_id") and any(case.get("run_id") == view["run_id"] for case in cases):
            view.pop("run_id")
        budget = self._budget_view()
        view["budget"] = {key: budget[key] for key in ("requests_left", "model_calls_left")}
        facts = self._facts()
        view["open_obligations_total"] = len(facts.get("open_obligations") or ())
        view["complete"] = self._completion_preview()["complete"]
        # Never turn an authority/budget refusal into instructions to try a different write.
        choices = []
        local_refusal = error.get("code") in {
            "UNKNOWN_GROUP_ID", "UNKNOWN_CANDIDATE_ID", "GROUP_ALREADY_MEASURED",
            "GROUP_RUN_LIMIT", "GROUP_UNSUPPORTED", "REPAIR_NOTE_REQUIRED",
            "OBLIGATION_RUN_LIMIT",
        }
        can_suggest = state not in {"ADMISSION_REJECTED", "TOOL_ERROR"} or local_refusal
        if can_suggest and self._action_budget_available():
            groups = self._group_view()
            for row in groups:
                if row["next_step"]:
                    policies = row.get("remaining_policy_ids", row["policy_ids"])
                    action = dict(row["next_step"], operations=row["operations"],
                                  policies=policies[:SCOPE_PAGE_SIZE], policies_total=len(policies))
                    if row.get("retry_hint"):
                        action["hint"] = row["retry_hint"]
                    choices.append(action)
            choices.extend(dict(row["next_step"], action=row["action"],
                                policies=row["policies"], operations=row["operations"])
                           for row in self._candidate_view(facts, groups))
        view["next_actions"] = choices[:ACTION_CHOICES]
        view["next_actions_total"] = len(choices)
        if len(choices) > ACTION_CHOICES:
            view["next_step"] = dict(tool="get_test_scope", arguments={"refresh": True})
        return view

    def run_ids(self) -> dict[str, dict]:
        rows = {}
        for case in self.summary.get("cases") or ():
            run_id = case.get("run_id")
            if run_id:
                rows[run_id] = dict(case_id=case.get("case_id"),
                                    operations=case.get("executed_operations") or [],
                                    outcome=case.get("outcome"))
        for probe in self.scope.state.get("probes") or ():
            if probe.get("run_id"):
                rows[probe["run_id"]] = dict(case_id=None,
                                             operations=[probe.get("operation_id")],
                                             outcome=probe.get("outcome"))
        return rows

    def evidence_refs(self) -> list[dict]:
        return [dict(run_id=key, outcome=row["outcome"])
                for key, row in list(self.run_ids().items())[-8:]]

    def record_context(self, payload: dict, paths: set[str]) -> None:
        """Measure the actual adapter input without retaining raw message contents."""
        messages = payload["messages"]
        system = "\n".join(row["content"] for row in messages if row["role"] == "system")
        calls = {call["id"]: call["function"] for row in messages
                 for call in row.get("tool_calls", ())}
        offered = sorted(path for path in paths if f"`{path}`" in system)
        tool_bytes: dict[str, int] = {}
        loaded = set()
        cleared = 0
        for row in messages:
            if row["role"] != "tool":
                continue
            call = calls.get(row["tool_call_id"], {})
            name = call.get("name", "unknown")
            content = row["content"]
            tool_bytes[name] = tool_bytes.get(name, 0) + len(content.encode("utf-8"))
            cleared += content == CLEARED_TOOL_RESULT
            if name == "read_file":
                path = json.loads(call["arguments"]).get("file_path")
                if path in paths and "description:" in content and "# " in content:
                    loaded.add(path)
        self.context_trace.append(dict(
            turn=len(self.context_trace) + 1, skills_discovered=offered,
            skills_in_context=sorted(loaded), tool_result_bytes=tool_bytes,
            cleared_tool_results=cleared,
            tool_names=[item["function"]["name"] for item in payload.get("tools", ())]))

    # ------------------------------------------------------------------ obligation gate
    def gate_decision(self) -> dict:
        """Ask the deterministic gate whether this run may end; no model text is consulted."""
        if self.obligations is None:
            return dict(action="END", state="PARTIAL", code="GATE_DISABLED", detail="")
        execution_stopped = (self.execution.stop_reason
                             if self.execution is not None and self.execution.stopped else None)
        budget = self._budget_view()
        budget["requests_left"] = max(0, budget["requests_left"] - self._cleanup_reserve())
        decision = self.obligations.evaluate(
            budget=budget, stop=self.stop,
            execution_stopped=execution_stopped, runs=self.group_runs,
            attempt_limit=MAX_GROUP_RUNS, group_blocker=self._group_blocker)
        self.flush()
        return decision

    def obligation_step(self, state: dict) -> dict | None:
        """The in-loop gate: refuse a closing answer while an approved obligation is open.

        Called after every model turn. A turn that still calls tools is not a closing answer,
        so the gate only annotates the state (it clears its own ``jump_to`` so a previous
        refusal cannot become a permanent redirect). A closing turn either gets one deterministic
        continuation instruction naming the exact next group, or the run is allowed to end with
        the gate's own terminal recorded on the session.
        """
        if self.obligations is None:
            return None
        messages = state.get("messages") or ()
        last = messages[-1] if messages else None
        if last is None or getattr(last, "tool_calls", None):
            return {"jump_to": None}
        decision = self.gate_decision()
        if decision.get("action") != "CONTINUE":
            return {"jump_to": None}
        from langchain_core.messages import HumanMessage

        row = decision.get("next") or {}
        record = self._last_design_record(row.get("group_id"))
        diagnostic = self._diagnostic(record) if record is not None and formal_code(
            self._diagnostic_code(record)) else None
        text = continuation_text(self.project, row, row.get("policies") or (),
                                 self._budget_view(), diagnostic=diagnostic)
        self.record_context_note(text)
        return {"jump_to": "model", "messages": [HumanMessage(content=text)]}

    def record_context_note(self, text: str) -> None:
        """Keep the gate's own instruction in the audit trail (never a model claim)."""
        self.gate_log.append(dict(at=round(time.monotonic() - self.started, 3),
                                  characters=len(text)))
        self.gate_log = self.gate_log[-12:]
        self.flush()

    # ------------------------------------------------------------------ actions
    def _negative_repair(self, group, last_record) -> dict | None:
        """Use only a same-design, zero-dispatch witness for the sole remaining policy."""
        evidence = executed_evidence(self.summary)
        owned = set(group.get("policy_ids") or ())
        pending = owned - evidence.keys()
        if len(pending) != 1 or not owned & evidence.keys():
            return None
        key, = pending
        if any(row.get("policy_id") == key for row in
               self.summary.get("pending_negative_values") or ()):
            return None
        call_id = ((last_record or {}).get("model_call") or {}).get("local_call_id")
        if not call_id or last_record.get("status") != "PROPOSED":
            return None
        policy = next((p for p in self.project.registry.definitions() if p.id == key), None)
        if (policy is None or policy.operation_id not in self.project.target.allowed_operations
                or not any(row["policy_id"] == key for row in approved_scope(self.project,
                                                                            self.summary))):
            return None
        cases = [case for case in self.summary.get("cases") or ()
                 if case.get("group_id") == group["id"] and key in (
                     case.get("planned_policy_ids") or ())]
        if not cases or any(case.get("run_id") or case.get("http_requests") or case.get("evidence")
                            for case in cases):
            return None
        case = cases[-1]
        proof = case.get("negative_repair") or {}
        feedback = proof.get("feedback") or {}
        source = proof.get("sibling_policy_id")
        diagnostic = case.get("preflight_diagnostic") or {}
        if (case.get("status") != "REJECTED" or proof.get("call_id") != call_id
                or source not in owned or source not in evidence
                or not any(other.get("case_id") in evidence[source]["cases"]
                           and other.get("group_id") == group["id"]
                           and other.get("design_call_id") == call_id
                           for other in self.summary.get("cases") or ())
                or feedback.get("policy_id") != key
                or diagnostic.get("code") != feedback.get("code")
                or proof.get("policy_fingerprint") != fingerprint(policy.model_dump(mode="json"))
                or not cleanup_state(self.project, self.summary)["proven"]):
            return None
        if feedback.get("role") is not None:
            from agenttest.project_inventory import identity_ready

            role = self.project.target.roles.get(feedback["role"])
            if role is None or not identity_ready(role, self.svc.environ):
                return None
        return feedback

    def _group_admission(self, group) -> tuple[str | None, dict | None]:
        """The same attempt/repair decision for every view and entry to an owning group."""
        if not group.get("supported", True):
            return "GROUP_UNSUPPORTED", None
        if group.get("status") == "OUTSIDE_FOCUS":
            return "GROUP_OUTSIDE_FOCUS", None
        group_id = group["id"]
        runs = self.group_runs.get(group_id, 0)
        if runs >= MAX_GROUP_RUNS:
            return "GROUP_RUN_LIMIT", None
        owned = group.get("policy_ids") or ()
        if owned:
            operations = {p.id: p.operation_id for p in self.project.registry.definitions()
                          if p.id in owned}
            inventory = {row["operation_id"]: row["state"] for row in
                         (self.summary.get("inventory") or {}).get("operations") or ()}
            if (operations.keys() != set(owned)
                    or not set(operations.values()) <= set(self.project.target.allowed_operations)
                    or inventory and any(inventory.get(op) != "READY"
                                         for op in operations.values())):
                return "GROUP_AUTHORITY_LIMITED", None
            if all(key in executed_evidence(self.summary) for key in owned):
                return "GROUP_ALREADY_MEASURED", None
        last = self._last_design_record(group_id)
        previous = self._diagnostic(last)
        reference = (runs and owned and group.get("status") in {"NOT_EXECUTED", "REJECTED"}
                     and (last or {}).get("status") == "REJECTED"
                     and previous.get("code") == "CONSTRUCTION_REFERENCE_INVALID"
                     and (previous.get("detail") or {}).get("reference") == "SOURCE_UNKNOWN")
        spent = self.repair_runs.get(group_id, 0) >= MAX_RUNTIME_REPAIRS
        if reference and spent:
            return "REPAIR_NOTE_REQUIRED", None
        if runs < MAX_GROUP_RUNS - 1:
            return None, None
        if spent:
            return "GROUP_RUN_LIMIT", None
        repair = self._negative_repair(group, last) if owned else None
        if repair is None and not formal_code(self._diagnostic_code(last)):
            return "GROUP_RUN_LIMIT", None
        return None, repair

    def _group_blocker(self, group):
        return self._group_admission(group)[0]

    def _group_has_budget(self, group) -> bool:
        cached = (getattr(self.scope, "tool", None) or {}).get("design") or {}
        if cached.get("group_id") == group["id"]:
            # The durable HITL path restores an already charged design. It still validates
            # the review, authority and HTTP journal at the actual execution boundary.
            return True
        minimum = 1
        if group.get("policy_ids"):
            evidence = executed_evidence(self.summary)
            policies = {p.id: p for p in self.project.registry.definitions()}
            minimum = negative_dispatch_floor(self.project.target, policies, [
                key for key in group["policy_ids"] if key in policies and key not in evidence])
        return self._action_budget_available(minimum)

    def _action_budget_available(self, minimum: int = 1) -> bool:
        left = self._budget_view()
        return (self.stop == "RUNNING" and not getattr(self.svc, "_shutting_down", False)
                and not self.ledger.usage_unknown
                and not (self.execution is not None and self.execution.stopped)
                and left["tokens_left"] > 0
                and left["requests_left"] - self._cleanup_reserve() >= minimum
                and left["model_calls_left"] > 0 and left["tool_calls_left"] > 0
                and left["seconds_left"] != 0)

    def _obligation_limit_reached(self) -> bool:
        return bool(self.execution and self.obligation_runs >= self.execution.limit(
            "obligation_runs"))

    def _group_available(self, group) -> bool:
        return self._group_blocker(group) is None and self._group_has_budget(group)

    async def run_group(self, group_id: str, design_note: str = "") -> dict:
        """Design, preflight and execute one deterministic group; the only broad action."""
        refusal = self._operable()
        if refusal:
            return refusal
        group = next((item for item in self.summary.get("groups") or ()
                      if item.get("id") == group_id), None)
        if group is None:
            return _refusal("UNKNOWN_GROUP_ID", f"没有分组 {group_id!r}。", hint=
                            "使用范围页或动作回执给出的 group_id。",
                            valid_group_ids=[item.get("id") for item
                                             in self.summary.get("groups") or ()])
        blocker, negative_repair = self._group_admission(group)
        if blocker == "GROUP_UNSUPPORTED":
            return _refusal("GROUP_UNSUPPORTED", "该分组依赖超过一次可处理的接口数量。",
                            retryable=False,
                            hint="用 run_open_obligation 逐项处理候选义务。")
        runs = self.group_runs.get(group_id, 0)
        if blocker:
            hint = {
                "GROUP_ALREADY_MEASURED": "用 get_test_coverage 查看未测义务。",
                "GROUP_RUN_LIMIT": "第三次仅留给符合条件的修复；当前没有可用的组运行机会。",
                "REPAIR_NOTE_REQUIRED": "本组确定性修复机会已使用。",
            }.get(blocker, "分组当前不具备派发条件。请查看覆盖和阻塞原因。")
            return _refusal(blocker, f"分组 {group_id} 已执行 {runs} 次。",
                            retryable=False, hint=hint)
        if negative_repair and not self._group_has_budget(group):
            return _refusal("BATCH_REPAIR_BUDGET", "剩余预算不足以设计并执行该单项。",
                            retryable=False, hint="停止并总结已获得的证据。")
        last_record = self._last_design_record(group_id)
        evidence = executed_evidence(self.summary)
        policies = {policy.id: policy for policy in self.project.registry.definitions()}
        subject = self._subject()
        related = group.get("policy_ids") or [policy.id for policy in policies.values()
                   if policy.operation_id in (group.get("primary") or ())
                   and policy.negative is None
                   and policy.id != subject.get("optional_presence_policy")]
        if related and all(policy_id in evidence for policy_id in related) and (
                group.get("policy_ids") or subject.get("whole_project")
                or subject.get("optional_presence_policy")
                or not design_note):
            refusal_payload = _refusal(
                "GROUP_ALREADY_MEASURED", "该分组内所有已批准义务都已有执行证据。",
                hint="用 get_test_coverage 查看未测义务；通过候选动作补测独立检查。",
                unmeasured=[policy_id for policy_id in related if policy_id not in evidence])
            return refusal_payload
        note = self._note(design_note)
        repaired = False
        retrying = runs and group.get("status") in {"NOT_EXECUTED", "REJECTED"}
        previous = self._diagnostic(last_record)
        reference_repair = (retrying and bool(group.get("policy_ids"))
            and last_record is not None and last_record.get("status") == "REJECTED"
            and previous.get("code") == "CONSTRUCTION_REFERENCE_INVALID"
            and (previous.get("detail") or {}).get("reference") == "SOURCE_UNKNOWN")
        if reference_repair or negative_repair:
            # Free text cannot be safely merged with a verified binding requirement.
            note, repaired = "", True
        elif retrying and (not note or note == self.group_notes.get(group_id)):
            # A formal rejection never sent a request, so the runtime may repair it itself from
            # the structured diagnostic instead of waiting for the model to invent a new note.
            auto = self.formal_repair_note(group_id)
            if auto is None:
                return _refusal("REPAIR_NOTE_REQUIRED", "此分组已经拒绝过一次。",
                                hint="按上一轮结构化错误给出一条新的设计约束，或选择其他义务。")
            note, repaired = auto, True
        supervision = None
        if note or group.get("status") in {"NOT_EXECUTED", "REJECTED"}:
            round_number = self.tasks.next_supervision_round(self.scope)
            supervision = dict(round=round_number, target=f"agent:group:{group_id}",
                               text=self._design_text(group, note), preserve_focus=True,
                               design_note=note)
        if group.get("policy_ids"):
            remaining = [key for key in related if key not in evidence]
            minimum = negative_dispatch_floor(self.project.target, policies, remaining)
            if minimum > self.ledger.max_requests - self.ledger.requests:
                return _refusal("BATCH_REQUEST_BUDGET", "剩余授权不足以执行本批次。",
                                retryable=False, remaining_policy_ids=remaining,
                                minimum_requests=minimum)
            supplied = {row["policy_id"]: row for row in self.scope.executable_checks}
            supervision = dict(supervision or {}, preserve_focus=False,
                round=self.tasks.next_supervision_round(self.scope),
                text=self._design_text(group, note),
                approved_negative_checks=[supplied.get(key) or dict(
                    policy_id=key, source_quote=self.text[:300]) for key in remaining])
            if reference_repair:
                supervision["reference_repair"] = previous
            if negative_repair:
                supervision["text"] = self._design_text(group, "", policy_ids=remaining)
                supervision["negative_repair"] = negative_repair
        before_cases = len(self.summary.get("cases") or ())
        before_records = len(self.summary.get("design_records") or ())
        before_requests = self.ledger.requests
        self.group_runs[group_id] = runs + 1
        self.group_notes[group_id] = note
        if repaired:
            self.repair_runs[group_id] = self.repair_runs.get(group_id, 0) + 1
        self.record("run_test_group", phase="start", group_id=group_id,
                    design_note=bool(note), runtime_repair=repaired, status="STARTED")
        start = self.tool_calls[-1]
        try:
            await self.tasks.run_group(self.scope, group, supervision=supervision)
        except StepRecoveryBlocked:
            raise
        except Exception as exc:  # a defect is reported to the model, never fatal to the run
            if (getattr(self.scope, "tool", None) or {}).get("reviewing"):
                raise
            self.record("run_test_group", phase="error", group_id=group_id,
                        error=type(exc).__name__)
            self.note_tool_error("run_test_group", exc)
            self.generation += 1
            self.observe_progress(trigger="run_test_group_error")
            cases = (self.summary.get("cases") or ())[before_cases:before_cases + 8]
            return _refusal("TOOL_ERROR", type(exc).__name__, group_id=group_id,
                            requests=self.ledger.requests - before_requests,
                            cases=[self._case_summary(case) for case in cases])
        finally:
            if negative_repair:
                records = (self.summary.get("design_records") or ())[before_records:]
                call = (records[-1].get("model_call") or {}) if records else {}
                if call.get("calls") == 0 or not records:
                    self.repair_runs.pop(group_id, None)
                    start["runtime_repair"] = repaired = False
                    self.flush()
        self.generation += 1
        self.observe_progress(trigger="run_test_group")
        record = self._last_design_record(group_id, since=before_records)
        cases = (self.summary.get("cases") or ())[before_cases:]
        self.record("run_test_group", group_id=group_id, status=group.get("status"),
                    cases=len(cases), requests=self.ledger.requests - before_requests)
        diagnostic = self._diagnostic(record)
        # The stored diagnostic is audit evidence; the copy the model reads is projected, so a
        # producer that recorded a header, a value or a free-text error cannot put it on the wire.
        view = diagnostic_view(diagnostic)
        all_rejected = bool(cases) and all(case.get("status") == "REJECTED" for case in cases)
        payload = dict(ok=True, group_id=group_id, status=group.get("status"),
                       operations=list(group.get("primary") or ()),
                       design=dict(status=(record or {}).get("status"),
                                   reason=(record or {}).get("reason"),
                                   code=self._diagnostic_code(record),
                                   fields=view.get("fields") or [],
                                   detail=view.get("detail") or {},
                                   failure_kind=design_failure_kind(diagnostic)
                                   if diagnostic else None,
                                   attempt=self.group_runs.get(group_id, 0),
                                   runtime_repair=repaired,
                                   planning_engine=(record or {}).get("actual_planning_engine")
                                   or (record or {}).get("planning_engine")),
                       # When every case was refused, the facts that matter are stated once in
                       # ``error.cases``; repeating them per case row only spends the result budget.
                       cases=[self._case_summary(case, diagnostic=not all_rejected)
                              for case in cases][:8],
                       requests=self.ledger.requests - before_requests)
        if record and "design_compilation" in record:
            payload["design"].update(source=record.get("plan_source", "MODEL_SUGGESTION"),
                                     compilation=record["design_compilation"])
        if group.get("policy_ids"):
            payload["obligation_coverage"] = self._batch_coverage(
                group_id, group["policy_ids"], executed_evidence(self.summary))
        if group.get("status") == "NOT_EXECUTED":
            code = self._diagnostic_code(record) or "GROUP_NOT_DESIGNED"
            payload["ok"] = False
            payload["error"] = dict(
                code=code,
                message="设计未完成，详见诊断和派发记录。",
                fields=view.get("fields") or [],
                detail=view.get("detail") or {},
                # A formal defect is repairable by the runtime itself; anything else needs a new
                # constraint from the caller. ``retryable`` says which of the two it is.
                retryable=self._group_available(group),
                hint=(view.get("detail") or {}).get("hint") or self._repair_hint(code))
        elif cases and all_rejected:
            group["status"] = payload["status"] = "REJECTED"
            payload["ok"] = False
            # The stored precheck diagnostic already knows the offending field path, the field
            # names the approved schema allows and the owning step/obligation. Sending only the
            # code made the model resubmit the same shape, so the refusal carries those facts.
            payload["error"] = rejection_error(
                cases, retryable=self._group_available(group),
                message="方案未通过执行前校验，未发送业务请求。")
        return payload

    @staticmethod
    def _diagnostic(record) -> dict:
        """The deterministic rejection diagnosis, bounded and free of request values."""
        value = (record or {}).get("diagnostic")
        return value if isinstance(value, dict) else {}

    def _diagnostic_code(self, record) -> str:
        """The compiler/precondition code, which is more actionable than MODEL_INVALID_RESPONSE."""
        diagnostic = self._diagnostic(record)
        return str(diagnostic.get("code") or (record or {}).get("reason") or "")

    @staticmethod
    def _repair_hint(code: str) -> str:
        return {
            "PLANNING_INSTANCE_COVERAGE":
                "这些产生者实例不在本场景中：要么补上它们的步骤，要么去掉消费它们的步骤。",
            "PLANNING_INSTANCE_UNBOUND":
                "有步骤找不到可绑定的规划实例；按 operation_id/policy_id 选择真实实例，"
                "不要为同一操作臆造额外步骤。",
            "PLANNING_INSTANCE_AMBIGUOUS":
                "同一操作有多个实例且无法唯一确定；用 planning 字段或不同 policy_id 区分。",
            "PLANNING_UNSOURCED_STEP":
                "requirement_source_id 必须来自本轮可执行请求子句。",
            "DESIGN_SELECTED_CLEANUP_MISSING":
                "该目标有已批准的清理删除；创建资源的场景必须计划这一步，否则会遗留资源。",
            "DESIGN_ABSENCE_PRECONDITION_MISSING":
                "404/410 断言必须在同一资源已批准删除之后；补上删除步骤或去掉该断言。",
            "DESIGN_CLEANUP_READ_BACK_MISSING":
                "创建的资源已计划删除，但删除之后没有已批准的缺失回读：在删除步骤之后、用同一"
                "身份补上 detail 里 obligation_id/read_policy 指定的已批准 404/410 回读；"
                "DELETE 204 与最终库存为 0 都不算清理证明。",
            "MODEL_JSON_INVALID":
                "上一版方案不是合法 JSON：detail 给出了 position 和出错附近的 window，"
                "修正该处后重新提交，不要重复同一段输出。",
            "MODEL_OUTPUT_TRUNCATED":
                "上一版方案超过单次输出上限被截断：把这一组拆成更小的方案（更少的用例或"
                "更少的步骤）再调用一次。",
            "JSON_SYNTAX":
                "上一版方案不是合法 JSON：detail 的 position/line/column 给出位置，reason 与"
                " expected_structure 说明缺什么结构（缺冒号的成员会点名 after_key），repair "
                "给出可执行的改法；只修正该处语法后重新提交，不要重写策略、预期或清理步骤。",
            "CONSTRUCTION_REFERENCE_INVALID":
                "方案里有步骤引用了不存在的步骤：from_step 只能指向同一用例中已声明的步骤 id；"
                "detail 的 allowed_from_steps 是本方案可用的 id，reference 说明引用问题类型。",
            "MODEL_SCHEMA_EXTRA_FIELD":
                "方案里出现了 schema 之外的多余字段：detail 的 unknown_fields 给出字段名，"
                "删除它们后重新提交，保留其余方案内容。",
            "MODEL_SCHEMA_MISSING_FIELD":
                "方案缺少 schema 要求的字段：detail 的 missing_fields 给出字段名，补齐后重新提交。",
        }.get(code, "按 code 与 detail 调整设计方案；如无更具体的修复信息，请提供 design_note "
                    "说明一条新的设计约束。预检未通过时不会发送任何业务请求。")

    async def run_obligation(self, candidate_id: str, design_note: str = "") -> dict:
        """One obligation-level action, chosen from the server's candidate set."""
        refusal = self._operable()
        if refusal:
            return refusal
        if self._obligation_limit_reached():
            return _refusal("OBLIGATION_RUN_LIMIT", "本轮已达到单项补测次数上限。",
                            retryable=False, hint="可继续执行尚未测量的已批准分组。")
        candidates = {item["id"]: item for item in (self._facts().get("candidates") or ())}
        candidate = candidates.get(candidate_id)
        if candidate is None:
            return _refusal("UNKNOWN_CANDIDATE_ID", f"候选 {candidate_id!r} 当前不可执行。",
                            hint="使用 get_test_scope 或上次动作返回的 candidate_id；"
                                 "已满足或已尝试过的义务不会再出现。",
                            valid_candidate_ids=sorted(candidates)[:12])
        if candidate.get("kind") == "APPROVED_NEGATIVE":
            requested = set(candidate.get("policies") or ())
            batch = next((group for group in self.summary.get("groups") or ()
                          if requested and requested <= set(group.get("policy_ids") or ())), None)
            if batch:
                self.obligation_runs += 1
                self.record("run_open_obligation", candidate_id=candidate_id,
                            delegated_group=batch["id"])
                outcome = await self.run_group(batch["id"], design_note)
                return dict(outcome, candidate_id=candidate_id, delegated_group=batch["id"])
        before_cases = len(self.summary.get("cases") or ())
        before_records = len(self.summary.get("design_records") or ())
        before_requests = self.ledger.requests
        self.obligation_runs += 1
        self.record("run_open_obligation", phase="start", candidate_id=candidate_id,
                    action=candidate.get("action"), design_note=bool(design_note))
        note = self._note(design_note)
        try:
            if candidate.get("action") == "READ_PROBE":
                outcome = await self.tasks.supervise_read(self.scope, dict(candidate))
            else:
                scoped = dict(candidate)
                if note:
                    scoped["why"] = (str(candidate.get("why") or "")
                                     + " 本轮补充约束：" + note)[:400]
                outcome = await self.tasks.supervise_design(self.scope, scoped)
        except StepRecoveryBlocked:
            raise
        except Exception as exc:
            if (getattr(self.scope, "tool", None) or {}).get("reviewing"):
                raise
            self.record("run_open_obligation", phase="error", candidate_id=candidate_id,
                        error=type(exc).__name__)
            self.note_tool_error("run_open_obligation", exc)
            self.generation += 1
            self.observe_progress(trigger="run_open_obligation_error")
            cases = (self.summary.get("cases") or ())[before_cases:before_cases + 6]
            return _refusal("TOOL_ERROR", type(exc).__name__, candidate_id=candidate_id,
                            requests=self.ledger.requests - before_requests,
                            cases=[self._case_summary(case) for case in cases])
        cases = (self.summary.get("cases") or ())[before_cases:]
        self.generation += 1
        self.record("run_open_obligation", candidate_id=candidate_id,
                    executed=outcome.executed, requests=self.ledger.requests - before_requests)
        self.observe_progress(trigger="run_open_obligation")
        detail = outcome.detail or {}
        group_id = detail.get("group_id")
        record = (self._last_design_record(group_id, since=before_records)
                  if group_id and candidate.get("action") != "READ_PROBE" else None)
        diagnostic = diagnostic_view(self._diagnostic(record))
        code = (diagnostic.get("code") or safe_code(self._diagnostic_code(record))
                or safe_code(detail.get("reason")) or outcome.note or "ACTION_NOT_EXECUTED")
        obtained_evidence = bool(outcome.executed and outcome.requests)
        rejected = bool(cases) and all(case.get("status") == "REJECTED" for case in cases)
        error = None
        if rejected:
            error = rejection_error(cases, retryable=False, message="用例未通过派发前校验。")
        elif not obtained_evidence:
            error = dict(code=code, message="该候选没有产生执行证据。", retryable=False,
                         fields=diagnostic.get("fields") or [],
                         detail=diagnostic.get("detail") or {},
                         hint=((diagnostic.get("detail") or {}).get("hint")
                               or self._repair_hint(code)))
        return dict(ok=obtained_evidence, candidate_id=candidate_id,
                    action=candidate.get("action"), executed=outcome.executed,
                    status=detail.get("status"), group_id=group_id,
                    cases=[self._case_summary(case, diagnostic=not rejected) for case in cases][:6],
                    requests=self.ledger.requests - before_requests,
                    run_id=detail.get("run_id"), outcome=detail.get("outcome"),
                    design={"status": record.get("status")} if record else None,
                    note=outcome.note, error=error)

    # ------------------------------------------------------------------ read-only evidence
    def read_view(self, name: str, build, *, refresh: bool = False,
                  query: dict | None = None) -> dict:
        """Return a pointer within a revision and allow explicit recovery after compaction."""
        static = name in {"get_contract", "get_approved_policies"}
        revision = 0 if static else self.generation
        key = f"{name}:{fingerprint(query)}" if query else name
        previous = self.seen.get(key)
        repeated = previous is not None and previous["generation"] == revision
        if repeated:
            self.observe_progress(trigger="repeated_read")
        if not refresh and repeated:
            pointer = dict(ok=True, repeated=True, unchanged_since_previous_call=True,
                           **previous, note="复用上文。若旧结果已清理，传 refresh=true。",
                           next_step=dict(tool=name, arguments={"refresh": True, **(query or {})}))
            return pointer
        payload = build()
        self.seen[key] = dict(generation=revision, sha256=fingerprint(payload))
        return payload

    def report_view(self, run_id: str, *, step_offset: int = 0, step_limit: int | None = None,
                    operation_id: str | None = None) -> dict:
        known = self.run_ids()
        if run_id not in known:
            return _refusal("UNKNOWN_RUN_ID", f"没有本轮运行 {run_id!r} 的报告。",
                            hint="run_id 只能来自工具结果中的 cases[].run_id。",
                            available_run_ids=sorted(known)[:12])
        try:
            report = self.svc.reports.read(run_id)
        except (OSError, ValueError):
            # A case without a readable report is a real defect to report, never a success.
            return _refusal("REPORT_UNAVAILABLE", "该运行没有可读取的报告。", retryable=False,
                            hint="保留已有证据；报告缺失本身就是需要报告的异常。")
        steps = [step for step in report.steps
                 if operation_id is None or step.operation_id == operation_id]
        end = step_offset + step_limit if step_limit is not None else len(steps)
        next_step = (dict(tool="read_test_report", arguments=dict(
            run_id=run_id, step_offset=end, step_limit=step_limit, operation_id=operation_id))
            if end < len(steps) else None)
        return dict(ok=True, run_id=run_id, outcome=report.outcome.value,
                    completed=report.completed, cleanup=report.cleanup,
                    steps_total=len(steps), step_offset=step_offset, next_step=next_step,
                    resource_lifecycle=report.resource_lifecycle,
                    created_resources=report.created_resources,
                    failure_explanation=report.failure_explanation,
                    steps=[dict(step_id=step.step_id, operation_id=step.operation_id,
                                method=step.method, path=step.path_template,
                                outcome=step.outcome.value, reason=step.reason,
                                checks=[dict(kind=check.kind, selector=check.selector,
                                             expected=check.expected, actual=check.actual,
                                             passed=check.passed)
                                        for check in step.checks])
                           for step in steps[step_offset:end]])

    def investigate(self, run_id: str, operation_id: str | None = None) -> dict:
        view = self.report_view(run_id)
        if not view.get("ok"):
            return view
        failed = [step for step in view["steps"] if step["outcome"] != "PASS"]
        if not failed:
            return dict(ok=True, run_id=run_id, failed=False, read_only=True,
                        note="该报告没有失败步骤，无需排查。")
        chosen = [step for step in failed
                  if operation_id is None or step["operation_id"] == operation_id]
        if not chosen:
            return _refusal("NO_SUCH_FAILED_STEP", "该报告的失败步骤不包含指定接口。",
                            hint="operation_id 只能来自 read_test_report 的 steps。",
                            failed_operations=[step["operation_id"] for step in failed])
        step = chosen[0]
        from agenttest.product_probe import explain_failure

        report = self.svc.reports.read(run_id)
        return dict(ok=True, run_id=run_id, operation_id=step["operation_id"],
                    outcome=step["outcome"],
                    failing_checks=[check for check in step["checks"]
                                    if not check["passed"]],
                    conclusion=explain_failure(report), read_only=True,
                    evidence_source="STORED_REPORT")

    # ------------------------------------------------------------------ helpers
    @staticmethod
    def _note(value: str, limit: int = MAX_DESIGN_NOTE) -> str:
        text = " ".join(str(value or "").split())
        return text[:limit]

    def _last_design_record(self, group_id, *, since=0) -> dict | None:
        return next((row for row in reversed((self.summary.get("design_records") or ())[since:])
                     if row.get("group_id") == group_id), None)

    def formal_repair_note(self, group_id: str) -> str | None:
        """The runtime's own repair constraint when the last rejection was a formal defect.

        A design that never reached HTTP with invalid JSON, a wrong schema shape or an
        unconstructible step reference is repaired by re-sending the same approved batch with
        the structured diagnostic attached. Anything semantic (scope, expectation, an
        unapproved value) returns ``None`` and still needs the model to state a new constraint.
        """
        record = self._last_design_record(group_id)
        if record is None or not formal_code(self._diagnostic_code(record)):
            return None
        if self.repair_runs.get(group_id, 0) >= MAX_RUNTIME_REPAIRS:
            # One self-authored repair per group: a formal defect that repeats after an exact
            # constraint is not a formatting problem any more, and re-sending it would only
            # burn budget on the same bytes.
            return None
        group = next((item for item in self.summary.get("groups") or ()
                      if item.get("id") == group_id), None)
        if group is None:
            return None
        evidence = executed_evidence(self.summary)
        owned = list(group.get("policy_ids") or ())
        pending = ([key for key in owned if key not in evidence] if owned else [])
        if not pending:
            return None
        return self._note(repair_constraint(
            self.project, group, pending, self._diagnostic(record),
            attempt=self.group_runs.get(group_id, 0) + 1), limit=MAX_REPAIR_NOTE)

    def _design_text(self, group: dict, note: str, *, policy_ids=None) -> str:
        related = policy_ids if policy_ids is not None else sorted(
            policy.id for policy in self.project.registry.definitions()
            if policy.operation_id in (group.get("primary") or ()))
        base = (f"[本轮由自主运行时指定一个已批准分组] 分组 {group.get('id')}；接口："
                + "、".join(group.get("primary") or ())
                + "；已批准策略：" + "、".join(related))
        return base + (("；补充设计约束：" + note) if note else "")

    @staticmethod
    def _case_summary(case: dict, *, diagnostic: bool = True) -> dict:
        failed = [dict(operation_id=step.get("operation_id"), kind=check.get("kind"),
                       expected=check.get("expected"), actual=check.get("actual"))
                  for step in case.get("evidence") or () if step.get("executed")
                  for check in step.get("checks") or () if check.get("passed") is False]
        return dict(case_id=case.get("case_id"), status=case.get("status"),
                    outcome=case.get("outcome"), run_id=case.get("run_id"),
                    operations=case.get("executed_operations") or [],
                    requests=case.get("http_requests") or 0,
                    failed=failed[:6], reason=(case.get("reason") or "")[:200] or None,
                    preflight_diagnostic=(public_diagnostic(case.get("preflight_diagnostic"))
                                          or None) if diagnostic else None,
                    duplicate_of=case.get("duplicate_of"),
                    absence_expectations=[dict(policy_id=row.get("policy_id"),
                                               satisfied=row.get("satisfied"))
                                          for row in case.get("absence_expectations") or ()][:4],
                    cleanup=case.get("cleanup"))


# ---------------------------------------------------------------------- tools + harness


def _absence_approvals(project) -> list[dict]:
    """Project the operator's ``404/410`` policies; no parallel approval format is added."""
    from agenttest.product_preconditions import absence_expectation

    operations = {operation.operation_id: operation for operation in project.contract.operations}
    policies = list(project.registry.definitions())
    rows = []
    for policy in policies:
        if not absence_expectation(policy):
            continue
        operation = operations.get(policy.operation_id)
        producers = {rule.source_policy_id for rule in policy.binding_rules
                     if rule.source_policy_id}
        establishing = [other.id for other in policies
                        if other.negative is None and other.id not in producers
                        and operations.get(other.operation_id) is not None
                        and operations[other.operation_id].method == "DELETE"
                        and {rule.source_policy_id for rule in other.binding_rules} & producers]
        rows.append(dict(
            policy_id=policy.id, operation_id=policy.operation_id,
            method=operation.method if operation else None,
            approved_statuses=sorted(policy.assertions.status.codes),
            bound_source_policies=sorted(producers),
            establishing_delete_policy_ids=establishing,
            admissible=bool(establishing),
            rule=("缺失断言只有在同一资源已按已批准删除策略删除后才成立；"
                  "预检会拒绝缺少该前置条件的计划。" if establishing else
                  "该缺失断言没有可绑定的产生者/删除者，预检将拒绝整条计划。"),
            source_note=(f"operator-approved absence of {policy.operation_id} "
                         f"after {', '.join(sorted(producers)) or 'no producer'}")))
    return rows


def build_tools(session: AgentSession) -> list:
    """The eight product tools; every argument is validated by the session again."""
    from langchain_core.tools import StructuredTool
    from pydantic import BaseModel, Field

    class RunGroupArgs(BaseModel):
        group_id: str = Field(description=(
            "分组 ID，来自范围页或动作回执中 run_test_group 的参数。"))
        design_note: str = Field(default="", max_length=300, description=(
            "可选：仅在需要重新设计时提供一句新的设计约束（例如已经失败或缺失的前置条件），"
            "不得改变批准范围或断言。"))

    class RunObligationArgs(BaseModel):
        candidate_id: str = Field(description=(
            "候选 ID，来自范围页或动作回执中 run_open_obligation 的参数。"))
        design_note: str = Field(default="", max_length=300, description=(
            "可选：仅 DESIGN_MORE 可补充设计约束。READ_PROBE 沿用原批准断言。"))

    class ScopeArgs(BaseModel):
        refresh: bool = Field(default=False, description="旧结果已清理时强制重读。")
        offset: int = Field(default=0, ge=0, description="使用上一页 next_step 的 offset。")

    class RunIdArgs(BaseModel):
        run_id: str = Field(description="使用本轮动作回执、覆盖引用或报告的 run_id。")
        operation_id: str | None = Field(default=None, description="只查看此接口的步骤。")
        step_offset: int = Field(default=0, ge=0)
        step_limit: int = Field(default=3, ge=1, le=5)

    class InvestigateArgs(BaseModel):
        run_id: str = Field(description="运行 id，必须来自 read_test_report 或用例结果。")
        operation_id: str | None = Field(default=None, description=(
            "可选：只看该接口的失败步骤；必须来自报告 steps[].operation_id。"))

    def result(payload) -> str:
        return _json(payload)

    def view(name, build, refresh, *, query=None):
        payload = session.read_view(name, build, refresh=refresh, query=query)
        session.record(name, repeated=bool(payload.get("repeated")), refresh=refresh)
        return result(payload)

    async def contract(refresh: bool = False, operation_id: str | None = None) -> str:
        def build():
            data = session.facts.contract_view()
            del data["target_origin"]
            if operation_id is not None:
                data["operations"] = [row for row in data["operations"]
                                      if row["operation_id"] == operation_id]
            data["operations_total"] = len(data["operations"])
            return data

        return view("get_contract", build, refresh,
                    query={"operation_id": operation_id} if operation_id is not None else None)

    async def policies(refresh: bool = False, operation_id: str | None = None) -> str:
        def build():
            data = session.facts.policy_view()
            data["absence_approvals"] = _absence_approvals(session.project)
            if operation_id is not None:
                for key in ("policies", "absence_approvals"):
                    data[key] = [row for row in data[key] if row["operation_id"] == operation_id]
                data["lifecycles"] = [row for row in data["lifecycles"]
                                      if operation_id in (row["create"], row["delete"])]
                data["count"] = len(data["policies"])
                data["approved_negatives"] = sum(
                    p.negative is not None and p.operation_id == operation_id
                    for p in session.project.registry.definitions())
            return data

        return view("get_approved_policies", build, refresh,
                    query={"operation_id": operation_id} if operation_id is not None else None)

    async def scope(refresh: bool = False, offset: int = 0) -> str:
        return view("get_test_scope", lambda: session.scope_view(offset=offset),
                    refresh, query={"offset": offset} if offset else None)

    async def coverage(refresh: bool = False) -> str:
        return view("get_test_coverage", session.coverage_view, refresh)

    async def group(group_id: str, design_note: str = "") -> str:
        async with session.business_action_lock:
            return result(session.action_view(await session.run_group(group_id, design_note)))

    async def obligation(candidate_id: str, design_note: str = "") -> str:
        async with session.business_action_lock:
            payload = await session.run_obligation(candidate_id, design_note)
            return result(session.action_view(payload))

    async def report(run_id: str, operation_id: str | None = None, step_offset: int = 0,
                     step_limit: int = 3) -> str:
        session.record("read_test_report", run_id=run_id)
        return result(session.report_view(run_id, step_offset=step_offset, step_limit=step_limit,
                                          operation_id=operation_id))

    async def investigate(run_id: str, operation_id: str | None = None) -> str:
        session.record("investigate_failure", run_id=run_id, operation_id=operation_id)
        return result(session.investigate(run_id, operation_id))

    return [
        StructuredTool.from_function(coroutine=contract, name="get_contract",
            description="读取契约操作和批准标志。可按 operation_id 查看方法、路径和身份要求。"),
        StructuredTool.from_function(coroutine=policies, name="get_approved_policies",
            description=("读取操作员批准的断言及生命周期规则，可按 operation_id 缩小。"
                         "缺失断言（404/410）需满足批准的资源前置条件。")),
        StructuredTool.from_function(coroutine=scope, name="get_test_scope",
            args_schema=ScopeArgs,
            description=("首次读取已批准分组、候选动作和预算。使用各行 next_step；"
                         "用本页 next_step 翻页，refresh=true 恢复已清理的页。")),
        StructuredTool.from_function(coroutine=coverage, name="get_test_coverage",
            description=("按需核对覆盖分母、未满足义务、异常、待清理资源和报告引用。"
                         "动作回执已经给出当前推进选项。")),
        StructuredTool.from_function(coroutine=group, name="run_test_group",
            args_schema=RunGroupArgs,
            description=("处理一个获批分组。仍须通过预检与适用的审批。"
                         "回执包含派发状态、报告引用和当前 next_actions。")),
        StructuredTool.from_function(coroutine=obligation, name="run_open_obligation",
            args_schema=RunObligationArgs,
            description=("处理一个获批候选。READ_PROBE 为只读观测，DESIGN_MORE 为受控补测。"
                         "回执区分拒绝、派发和断言失败，并提供 next_actions。")),
        StructuredTool.from_function(coroutine=report, name="read_test_report",
            args_schema=RunIdArgs,
            description="读取一个真实运行的报告：步骤、断言、清理与失败解释。"),
        StructuredTool.from_function(coroutine=investigate, name="investigate_failure",
            args_schema=InvestigateArgs,
            description=("解释已保存报告中的失败步骤，不发生新派发。"
                         "需要新的获批只读观测时，选择 READ_PROBE。")),
    ]


def verify_catalogue(agent, expected=(*TOOL_NAMES, "read_file")) -> dict:
    """Check actual dispatcher registration as well as the separate model-view probe."""
    names = catalogue_of(agent)
    missing = sorted(set(expected) - set(names))
    unexpected = sorted(set(names) - set(expected))
    if not names or missing or unexpected:
        raise AgentRuntimeUnavailable("TOOL_CATALOGUE_NOT_NARROWED:" + json.dumps(
            dict(missing=missing, unexpected=unexpected), ensure_ascii=False))
    return dict(bound_tools=names, expected=list(expected), missing=missing,
                unexpected=unexpected, executor_only=[])


@dataclass
class RuntimeResult:
    session: AgentSession
    stop_reason: str
    model_totals: dict
    call_trace: list
    catalogue: dict
    enforcement: dict
    transcript: list
    answer: str
    error: dict | None
    elapsed_ms: float
    checkpoint_id: str | None = None
    termination: dict | None = None


async def run_agent(scope, tasks, settings, *, max_turns: int = 16,
                    max_tool_calls: int = 24, max_model_calls: int = 8,
                    model_calls_ceiling: int | None = None,
                    tool_calls_ceiling: int | None = None,
                    total_tokens_ceiling: int | None = None,
                    transport=None, model=None, enable_skills: bool = True,
                    retry_gateway_errors: bool = True,
                    execution=None, obligations: dict | None = None) -> RuntimeResult:
    """Run one product goal through Deep Agents; deterministic code still owns every verdict.

    ``execution`` is the resolved :class:`agenttest.execution_budget.ExecutionState`. When it
    is supplied, the middleware limits use the *ceiling* while the session/ledger enforce the
    current allowance, so a round that keeps producing evidence can continue past the initial
    estimate without ever passing the absolute cap. ``model`` exists for offline tests and for
    a deployment that wants to hand in its own configured adapter.

    ``obligations`` enables the obligation-driven termination gate. The product path always
    passes it; a bare harness call keeps the framework's own stop rule. Its counters
    (``max_continuations``/``max_stalled``) bound how often a closing answer may be refused.
    Frozen evaluations can disable gateway retries while product calls keep the existing policy.
    """
    from deepagents import create_deep_agent
    from deepagents.backends import StateBackend
    from langchain.agents.middleware import (
        AgentMiddleware,
        ClearToolUsesEdit,
        ContextEditingMiddleware,
        ModelCallLimitMiddleware,
        ModelRetryMiddleware,
        ToolCallLimitMiddleware,
        hook_config,
        wrap_tool_call,
    )
    from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
    from langgraph.errors import GraphRecursionError
    from langgraph.types import Command, interrupt

    from agenttest.deep_harness.chat_model import (
        MODEL_CALL_BUDGET,
        MODEL_TOKEN_BUDGET,
        MODEL_USAGE_UNKNOWN,
        EcnuxChatModel,
        ModelBudgetLimits,
        ModelHarnessError,
        ModelTotals,
    )
    from agenttest.human_review import PAUSED_FOR_REVIEW, WAITING
    from agenttest.product_durability import GATEWAY_STOP, PAUSED

    started = time.monotonic()
    session = AgentSession(scope=scope, tasks=tasks, max_turns=max_turns,
                           max_tool_calls=max_tool_calls, max_model_calls=max_model_calls,
                           execution=execution)
    if obligations is not None:
        gate_limits = {key: int(value) for key, value in obligations.items()
                       if key in {"max_continuations", "max_stalled"} and value}
        session.obligations = ObligationGate(scope.project, session.summary, **gate_limits)
    durable = getattr(scope, "durability", None)
    recovery = getattr(scope, "recovery", None)
    saved = recovery["state"] if recovery else {}
    if recovery:
        session.restore(saved["session"])
    hard_model_calls = max(max_model_calls, int(model_calls_ceiling or 0))
    hard_tool_calls = max(max_tool_calls, int(tool_calls_ceiling or 0))
    hard_turns = max_turns
    if execution is not None:
        grant = execution.plan.grants.get("agent_turns")
        hard_turns = max(hard_turns, int(grant.ceiling if grant is not None else hard_turns))
    limits = ModelBudgetLimits(max_calls=hard_model_calls,
                               max_total_tokens=max(
                                   int(getattr(settings, "max_total_tokens", 0) or 0),
                                   int(total_tokens_ceiling or 0)) or None)
    if model is None:
        model = EcnuxChatModel(settings=settings, limits=limits, transport=transport)
    if recovery:
        model.totals = ModelTotals.model_validate(saved["agent_model_totals"])
        model.call_trace = list(saved["agent_call_trace"])

    from uuid import uuid4

    ledger = scope.ledger
    journal = getattr(scope.svc, "db", None)
    reservations = {}

    def charge(stats) -> None:
        reservation = reservations.pop(id(stats), None)
        if reservation is not None:
            ticket, call_id = reservation
            ledger.settle_model(ticket, stats)
            if journal is not None and hasattr(journal, "finish_model_call"):
                journal.finish_model_call(call_id, stats)

    def check_model_budget(stats) -> None:
        if session.stop != "RUNNING":
            raise ModelHarnessError(session.stop)
        if model.totals.calls >= session.max_turns:
            session._stop(STOP_TURN_LIMIT)
            raise ModelHarnessError(STOP_TURN_LIMIT)
        tokens = stats.input_token_upper_bound + model.settings.max_output_tokens
        ticket = ledger.reserve_model(tokens)
        if ticket is None:
            code = {"model_calls": MODEL_CALL_BUDGET, "total_tokens": MODEL_TOKEN_BUDGET,
                    "usage_known": MODEL_USAGE_UNKNOWN}[ledger.last_model_stop["dimension"]]
            raise ModelHarnessError(code)
        call_id = uuid4().hex
        stats.local_call_id = call_id
        stats.task_id = stats.run_id = scope.task_id
        stats.phase = "agent"
        stats.attempt = len(model.call_trace) + 1
        reservations[id(stats)] = ticket, call_id
        if journal is not None and hasattr(journal, "begin_model_call"):
            journal.begin_model_call(call_id, scope.task_id, stats.model_copy(
                update={"usage_state": "PENDING"}))

    model.on_call = charge
    model.before_call = check_model_budget
    files = skill_files() if enable_skills else {}
    model.on_payload = lambda payload: session.record_context(payload, set(files))

    def build_agent(agent_model, tools, middleware=(), *, saver=None):
        backend = StateBackend()
        return create_deep_agent(
            model=agent_model, tools=tools, backend=backend,
            skills=[SKILL_ROOT] if files else None, system_prompt=SYSTEM_PROMPT,
            middleware=[skill_filesystem(backend, files), *middleware],
            checkpointer=saver)

    install_narrow_profile(model)
    enforcement = await verify_enforcement(model, build_agent=build_agent, files=files)
    tools = build_tools(session)
    class GatewayRetryMiddleware(ModelRetryMiddleware):
        async def awrap_model_call(self, request, handler):
            attempt = 0
            while True:
                try:
                    return await handler(request)
                except ModelHarnessError as exc:
                    eligible = not ledger.usage_unknown and (
                        exc.status in TRANSIENT_STATUSES or
                        exc.status is None and _transient_model_error(exc))
                    delay = retry_delay(attempt, exc.retry_after) if eligible else None
                    if delay is None:
                        raise
                    await asyncio.sleep(delay)
                    attempt += 1

    per_tool = {"run_test_group": 4, "run_open_obligation": 8, "get_test_scope": 4}
    if execution is not None:
        per_tool = {"get_test_scope": 4}

    class ObligationGateMiddleware(AgentMiddleware):
        """Refuse a closing answer while an approved obligation still lacks evidence.

        It sits inside the graph's own model loop, so the framework's stop rule is *checked*,
        not replaced: a turn that calls tools is annotated only, and a closing turn either gets
        one deterministic continuation instruction or ends. Because a ``jump_to`` stays in the
        graph state, every non-refusal clears it -- otherwise one refusal would become a
        permanent redirect.
        """

        @hook_config(can_jump_to=["model", "end"])
        def after_model(self, state, runtime):
            return session.obligation_step(state)

        @hook_config(can_jump_to=["model", "end"])
        async def aafter_model(self, state, runtime):
            return session.obligation_step(state)

    class RequiredReadMiddleware(AgentMiddleware):
        """Supply one trusted tool choice and keep the native tool and checkpoint routing."""

        def candidate(self):
            # Preserve the shared usage stop, a native turn for the read, and room for a reply.
            if (recovery or hard_model_calls < 2 or session.max_turns < 2
                    or (durable is not None and (execution is None or durable.hitl is not None))):
                return None
            candidate_id = session.required_initial_read()
            usage_blocked = getattr(journal, "model_usage_blocked", None)
            if (not candidate_id
                    or session.svc.environ.get("AGENTTEST_HITL") == "1"
                    or usage_blocked is None or usage_blocked()
                    or ledger.max_total_tokens - ledger.known_tokens < min(
                        model.settings.max_total_tokens,
                        model.settings.max_input_tokens + model.settings.max_output_tokens)):
                return None
            return candidate_id

        async def awrap_model_call(self, request, handler):
            messages = request.state["messages"]
            if len(messages) == 1 and isinstance(messages[0], HumanMessage):
                if candidate_id := self.candidate():
                    call_id = "call_" + fingerprint((scope.task_id, REQUIRED_READ_SOURCE,
                                                     candidate_id))[:24]
                    return AIMessage(content="", tool_calls=[dict(
                        id=call_id, name="run_open_obligation",
                        args={"candidate_id": candidate_id})],
                        response_metadata={"agenttest_tool_source": REQUIRED_READ_SOURCE})
            return await handler(request)

        async def awrap_tool_call(self, request, handler):
            last = request.state["messages"][-1]
            if (not recovery and isinstance(last, AIMessage)
                    and last.response_metadata.get("agenttest_tool_source")
                    == REQUIRED_READ_SOURCE):
                expected = self.candidate()
                call = request.tool_call
                if (expected is None or call["name"] != "run_open_obligation"
                        or call["args"] != {"candidate_id": expected}):
                    payload = _refusal("REQUIRED_READ_NO_LONGER_ADMISSIBLE",
                                       "原只读候选的准入已变化。", retryable=False)
                    session.record("run_open_obligation", requests=0,
                                   status="REQUIRED_READ_NO_LONGER_ADMISSIBLE")
                    return ToolMessage(content=_json(session.action_view(payload)),
                                       name=call["name"], tool_call_id=call["id"])
            return await handler(request)

    middleware = [
        # A busy gateway (concurrency limit, timeout, 5xx) is a transport fact, not a decision:
        # one bounded retry keeps an otherwise healthy run alive. Budget and input rejections are
        # deterministic, so they are never retried and keep their stop reason.
        *([GatewayRetryMiddleware(max_retries=2, on_failure="error")]
          if retry_gateway_errors else []),
        ModelCallLimitMiddleware(run_limit=hard_model_calls, exit_behavior="end"),
        ToolCallLimitMiddleware(run_limit=hard_tool_calls, exit_behavior="end"),
        *(ToolCallLimitMiddleware(tool_name=name, run_limit=limit, exit_behavior="continue")
          for name, limit in per_tool.items()),
        ContextEditingMiddleware(edits=[
            ClearToolUsesEdit(trigger=CONTEXT_CLEAR_TRIGGER_TOKENS, keep=4,
                              clear_tool_inputs=True, exclude_tools=["read_file"],
                              placeholder=CLEARED_TOOL_RESULT)]),
        *([RequiredReadMiddleware()] if session.obligations is not None else []),
        # Last in the list, so its after-model node writes ``jump_to`` *before* the limit
        # middleware: a spent budget keeps the last word and is never overridden by the gate.
        *([ObligationGateMiddleware()] if session.obligations is not None else []),
    ]
    stop_reason, error, messages, checkpoint_id = STOP_ANSWER, None, [], None

    def journal_tools(saver):
        names = {"run_test_group", "run_open_obligation"}

        @wrap_tool_call
        async def bind_approved_tool(request, handler):
            call = request.tool_call
            if call["name"] not in names:
                return await handler(request)
            # A graph task may run tools in parallel. Only one business action can own
            # the application's recovery marker at this checkpoint.
            siblings = [item for item in request.state["messages"][-1].tool_calls
                        if item["name"] in names]
            if not siblings or call["id"] != siblings[0]["id"]:
                return ToolMessage(content=_json(_refusal("ONE_BUSINESS_TOOL_PER_CHECKPOINT",
                    "请在下一轮单独执行此业务工具。")), tool_call_id=call["id"],
                    name=call["name"])
            current = await saver.aget_tuple(durable.config)
            checkpoint = current.checkpoint["id"]
            key = fingerprint((scope.task_id, checkpoint, call))
            recover_tool = (recovery and recovery["phase"] in {"TOOL", "TOOL_DONE"}
                            and checkpoint == recovery["checkpoint_id"])
            if recover_tool:
                if key != saved["tool_key"]:
                    raise StepRecoveryBlocked("STEP_TOOL_IDENTITY_CHANGED")
                if recovery["phase"] == "TOOL_DONE":
                    return ToolMessage.model_validate(saved["tool_result"])
                frame = dict(key=key, design=saved["design"], armed=True)

                def approve_cached(_design, _operations):
                    if review_id := saved.get("review_id"):
                        frame["reviewing"] = True
                        review = recovery.get("review") or {}
                        if recovery.get("rebuild_interrupt"):
                            interrupt({"review_id": review_id})
                            raise StepRecoveryBlocked("REVIEW_RESUME_REQUIRED")
                        if (review.get("status") != "APPROVED"
                                or interrupt({"review_id": review_id}) != review_id):
                            raise StepRecoveryBlocked("REVIEW_DECISION_MISMATCH")
                        frame["reviewing"] = False

                frame["arm"] = approve_cached
            else:
                state = deepcopy(dict(tool_key=key, before_summary=scope.summary,
                    session=session.durable_state(), execution=execution.durable_state(),
                    scope_state=scope.state, runtime_limits=scope.state["runtime_limits"],
                    agent_model_totals=model.totals.public(), agent_call_trace=model.call_trace,
                    planning_ir=scope.planning_ir.model_dump(mode="json")
                    if scope.planning_ir else None, executable_checks=scope.executable_checks))

                def arm(design, operations):
                    review = None
                    if operations:
                        review_id = fingerprint((key, design["plans"], operations))
                        state["review_id"] = review_id
                        review = dict(review_id=review_id, task_id=scope.task_id,
                            run_id=scope.task_id, thread_id=scope.task_id,
                            checkpoint_id=checkpoint, tool_call_id=call["id"],
                            tool_name=call["name"], kind="VALIDATED_TOOL_PLAN",
                            status=WAITING, version=1, created_at=time.time(),
                            allowed_decisions=["approve", "reject"], operations=operations,
                            group_id=design["group_id"], authority=durable.identity,
                            policy_sha256=scope.project.registry.digest(),
                            planning_ir_sha256=fingerprint(state["planning_ir"]),
                            plan_sha256=fingerprint(design["plans"]),
                            target_sha256=fingerprint(scope.project.target.model_dump()),
                            evidence=session.evidence_refs(), reason="SENSITIVE_OPERATIONS",
                            risk="该批次可能改变隔离目标的状态。审批只适用于列出的预检方案。")
                    state.update(design=design, usage=ledger.summary(),
                                 active_seconds=scope.active_seconds())
                    # The trusted pre-tool state is needed to reconstruct session counters and
                    # design witnesses when LangGraph re-enters the interrupted tool.
                    durable.publish("TOOL", summary=scope.summary, checkpoint_id=checkpoint,
                                    state=state, review=review)
                    frame["armed"] = True
                    if review:
                        frame["reviewing"] = True
                        interrupt({"review_id": review_id})
                        raise StepRecoveryBlocked("REVIEW_RESUME_REQUIRED")

                frame = dict(key=key, arm=arm)
            scope.tool = frame
            try:
                reply = await handler(request)
                if frame.get("armed"):
                    if not isinstance(reply, ToolMessage) or reply.tool_call_id != call["id"]:
                        raise StepRecoveryBlocked("STEP_TOOL_RESULT_INVALID")
                    # Publish the complete application state before LangGraph can commit the
                    # ToolMessage as a pending write and skip re-entering this handler.
                    done = deepcopy(dict(tool_key=key, session=session.durable_state(),
                        execution=execution.durable_state(), scope_state=scope.state,
                        runtime_limits=scope.state["runtime_limits"],
                        agent_model_totals=model.totals.public(), agent_call_trace=model.call_trace,
                        planning_ir=scope.planning_ir.model_dump(mode="json")
                        if scope.planning_ir else None, executable_checks=scope.executable_checks,
                        active_seconds=scope.active_seconds(), usage=ledger.summary(),
                        tool_result=reply.model_dump(mode="json")))
                    durable.publish("TOOL_DONE", summary=scope.summary, checkpoint_id=checkpoint,
                                    state=done)
                return reply
            finally:
                scope.tool = None

        return bind_approved_tool

    async def stream(saver=None):
        nonlocal messages, checkpoint_id, stop_reason
        active_middleware = ([*middleware, journal_tools(saver)]
                             if saver is not None and execution is not None else middleware)
        agent = build_agent(model, tools, active_middleware, saver=saver)
        catalogue.update(verify_catalogue(agent))
        # ``recursion_limit`` counts graph node steps, not agent turns: every harness
        # middleware is a node, so a small multiple of the turn budget ends a healthy run
        # early. The product budgets are enforced by the model/tool-call middleware and the
        # session gate; this is only the framework's hard stop.
        config = {"recursion_limit": max(64, 40 * hard_turns)}
        options = {}
        if saver is not None:
            config.update(durable.config)
            options["durability"] = "sync"
            if session.svc.environ.get("AGENTTEST_DURABLE_PAUSE_AFTER_TOOLS") == "1":
                options["interrupt_after"] = ["tools"]
            if recovery:
                latest = await saver.aget_tuple(config)
                if latest is None or latest.checkpoint["id"] != recovery["checkpoint_id"]:
                    raise ValueError("DURABLE_CHECKPOINT_MISMATCH")
        initial = None if recovery else dict(
            messages=[HumanMessage(content=scope.text)], files=files)
        if recovery and recovery.get("interrupt_id"):
            initial = Command(resume={recovery["interrupt_id"]: recovery["review"]["review_id"]})
        try:
            async for outcome in agent.astream(initial, config=config, stream_mode="values",
                                               **options):
                messages = outcome.get("messages") or []
        except ModelHarnessError as exc:
            if (saver is None or exc.status not in TRANSIENT_STATUSES or ledger.usage_unknown):
                raise
            stop_reason = GATEWAY_STOP
            raise
        finally:
            if saver is not None and (durable.hitl is not None or stop_reason == GATEWAY_STOP or
                                      options.get("interrupt_after")):
                graph_state = await agent.aget_state(config)
                if graph_state.next:
                    checkpoint_id = graph_state.config["configurable"]["checkpoint_id"]
                    messages = graph_state.values.get("messages") or []
                    if stop_reason == STOP_ANSWER:
                        stop_reason = PAUSED_FOR_REVIEW if graph_state.interrupts else PAUSED

    catalogue = {}
    try:
        if durable is None:
            await stream()
        else:
            from agenttest.credentials import CredentialVault

            vault = CredentialVault(scope.project.target, session.svc.environ)
            key = settings.api_key.get_secret_value()

            def contains_secret(value):
                return vault.contains_secret(value) or bool(key and key in str(value))

            try:
                async with durable.saver(secret_check=contains_secret,
                                         create=not recovery) as saver:
                    await stream(saver)
            finally:
                vault.close()
    except StepRecoveryBlocked:
        raise
    except (ModelHarnessError, GraphRecursionError) as exc:
        if session.stop != "RUNNING":
            stop_reason = session.stop
        elif isinstance(exc, GraphRecursionError):
            stop_reason = STOP_TURN_LIMIT
        elif exc.code in {"MODEL_TOKEN_BUDGET", "MODEL_CALL_BUDGET"}:
            # The envelope refused the next request before it was sent. That is a spent budget,
            # not a broken model, and the deterministic report is still produced.
            stop_reason = (STOP_MODEL_CALL_LIMIT if exc.code == MODEL_CALL_BUDGET
                           else "MODEL_TOKEN_LIMIT")
            error = dict(code=exc.code, message=str(exc))
        elif stop_reason == GATEWAY_STOP and checkpoint_id:
            error = dict(code=exc.detail or exc.code, http_status=exc.status,
                         retry_after=exc.retry_after)
        else:
            stop_reason, error = STOP_MODEL_ERROR, dict(code=str(exc))
            if exc.status is not None:
                error["http_status"] = exc.status
    except Exception as exc:  # a framework failure is reported, never turned into success
        stop_reason, error = STOP_RUNTIME_ERROR, dict(code=type(exc).__name__,
                                                      message=str(exc)[:300])
    if stop_reason not in {PAUSED, PAUSED_FOR_REVIEW, GATEWAY_STOP} or ledger.usage_unknown:
        checkpoint_id = None
    if stop_reason == STOP_ANSWER:
        if model.totals.calls >= hard_model_calls:
            stop_reason = STOP_MODEL_CALL_LIMIT
        elif any(msg.type == "tool" and msg.status == "error"
                 and msg.content == "Tool call limit exceeded. Do not make additional tool calls."
                 for msg in messages):
            stop_reason = STOP_TOOL_CALL_LIMIT
    if session.stop != "RUNNING" and stop_reason == STOP_ANSWER:
        stop_reason = session.stop
    session.stop = stop_reason
    session.error = error
    session.answer = _final_answer(messages)[:2000]
    transcript = _turns(messages)
    # The gate's terminal account is computed after the loop for the same reason the completion
    # report is: the model's own answer is not a verdict. A run that ends with obligations still
    # open says so, with the concrete blocker or bounded rule that ended it.
    termination = (session.obligations.terminate(stop_reason=stop_reason)
                   if session.obligations is not None else None)
    if termination is not None:
        session.summary["termination"] = termination
    session.flush()
    return RuntimeResult(session=session, stop_reason=stop_reason,
                         model_totals=model.totals.public(), call_trace=list(model.call_trace),
                         catalogue=catalogue, enforcement=enforcement,
                         transcript=transcript, answer=session.answer, error=error,
                         elapsed_ms=round((time.monotonic() - started) * 1000, 3),
                         checkpoint_id=checkpoint_id, termination=termination)


def report_payload(result: RuntimeResult, *, completion: dict, budget: dict) -> dict:
    """The deterministic, structured runtime report stored on the task summary."""
    session = result.session
    return dict(
        schema="agenttest.agent-runtime.v1", engine=ENGINE,
        stop_reason=result.stop_reason, error=result.error,
        elapsed_ms=result.elapsed_ms,
        model=result.model_totals, call_trace=result.call_trace,
        context_trace=list(session.context_trace),
        budget=budget, tool_calls=list(session.tool_calls),
        catalogue=result.catalogue, enforcement=result.enforcement,
        transcript=result.transcript, answer=result.answer,
        tool_names=list(TOOL_NAMES),
        termination=result.termination,
        obligations=(session.obligations.public() if session.obligations else None),
        task_completion=public_view(completion))


__all__ = [
    "AgentRuntimeUnavailable",
    "AgentSession",
    "AUTO",
    "DETERMINISTIC",
    "ENGINE",
    "LEGACY",
    "RuntimeResult",
    "TOOL_NAMES",
    "build_tools",
    "report_payload",
    "resolve_engine",
    "run_agent",
    "verify_catalogue",
]
