"""Owned immutable assets and bounded batches of fresh fixed regressions."""

import asyncio
from collections import defaultdict
from uuid import uuid4

import httpx

from agenttest.dsl import Scenario
from agenttest.fixed_plan import load_saved_contract, replay_scope
from agenttest.goal_cli import synthetic_runtime
from agenttest.goal_suite import BudgetTransport, SuiteLedger
from agenttest.human_review import group_operations
from agenttest.regression import (
    RegressionRuntime,
    load_regression,
    prepare_regression,
    run_regression,
)
from agenttest.report import Outcome, fingerprint
from agenttest.task_store import TERMINAL, TaskConflict


class SavedTests:
    def __init__(self, service):
        self.service = service
        self.inputs = {}

    def directory(self, task_id, run_id):
        return self.service.reports.root / "exports" / task_id / ("run_" + run_id)

    def executable(self, project, scenario):
        if self.service.synthetic:
            return True
        return (self.service.generic_intake
                and replay_scope(project.contract, project.target, scenario, project.registry)
                != "MUTATION_LIFECYCLE_REQUIRED")

    @staticmethod
    def lifecycle_reason(project, scenario):
        from agenttest.lifecycle import lifecycle_plan

        try:
            lifecycle_plan(project.contract, project.target, scenario, project.registry)
        except ValueError as exc:
            if str(exc) == "LIFECYCLE_READ_PREPARATION_REQUIRED":
                return "此场景仍读取未在本轮准备的资源，请改用本轮创建结果或单独保存只读检查。"
        return "此写场景缺少已确认的新数据准备、同轮资源绑定或清理，请先补齐。"

    @staticmethod
    def missing_negative(row, run_id):
        return any(c.get("run_id") == run_id and "negative" in c.get("kinds", [])
                   and c.get("approved_negative_steps") == 0
                   for c in row["summary"].get("cases", []))

    def source_bundle(self, source_task, run_id):
        directory = self.directory(source_task, run_id)
        manifest, scenario = load_regression(directory)
        source = self.service.reports.read(run_id)
        if (manifest.source_run_id != run_id
                or manifest.source_report_sha256 != fingerprint(source.model_dump(mode="json"))
                or manifest.scenario_sha256 != source.scenario_sha256):
            raise TaskConflict("REGRESSION_SOURCE_CHANGED")
        return directory, manifest, scenario

    @staticmethod
    def differences(saved, manifest, project):
        comparisons = {
            "CONTRACT": (manifest.contract_sha256, fingerprint(project.contract.model_dump())),
            "POLICY": (manifest.policy_sha256, project.registry.digest()),
            "TARGET_AUTHORIZATION": (manifest.target_config_sha256,
                                     fingerprint(project.target.model_dump())),
            "PROJECT_IDENTITY": (saved["identity"], project.identity()),
        }
        return [dict(field=field, saved=old, current=new)
                for field, (old, new) in comparisons.items() if old != new]

    def permitted(self, project, scenario, *, batch=False):
        scope = replay_scope(project.contract, project.target, scenario, project.registry)
        if (not self.executable(project, scenario)
                or (batch and scope == "MUTATION_LIFECYCLE_REQUIRED")):
            return "FIXED_WRITE_LIFECYCLE_REQUIRED"
        # The fixed runner has no HITL checkpoint. Never reuse the original task's approval.
        if group_operations(project, [scenario], self.service.hitl) is not None:
            return "FIXED_HITL_APPROVAL_REQUIRED"
        return None

    def asset(self, row, run_id, *, current_project=None):
        if self.missing_negative(row, run_id):
            raise TaskConflict("NEGATIVE_CHECK_NOT_EXECUTED")
        svc = self.service
        if (row["id"], run_id) in svc._assets:
            asset = svc._assets[(row["id"], run_id)]
            project = current_project or svc.project(row["project_id"])
            if project.identity() != asset[2].identity():
                raise TaskConflict("REGRESSION_PROJECT_VERSION_CHANGED")
            return asset
        if row["summary"].get("mode") == "MODEL_DESIGNED":
            identity, data = svc.db.product_asset(row["id"], run_id)
            project = current_project or svc.project(row["project_id"])
            if project.identity() != identity:
                raise TaskConflict("REGRESSION_PROJECT_VERSION_CHANGED")
            from agenttest.fixed_plan import FixedPlanSnapshot

            return (Scenario.model_validate(data["scenario"]),
                    FixedPlanSnapshot.model_validate(data["snapshot"]), project)
        saved = svc.db.saved_test(row["id"], run_id)
        if saved["project_id"] != row["project_id"]:
            raise TaskConflict("REGRESSION_PROJECT_MISMATCH")
        project = current_project or svc.project(saved["project_id"])
        if project.identity() != saved["identity"]:
            raise TaskConflict("REGRESSION_PROJECT_VERSION_CHANGED")
        _, scenario = load_regression(self.directory(row["id"], run_id))
        return scenario, load_saved_contract(saved["contract"]), project

    def list(self, owner):
        history = defaultdict(list)
        for task_id, state, created, summary in self.service.db.fixed_history(owner):
            entries = summary.get("fixed_results")
            if entries is None:
                entries = [dict(source_run_id=summary.get("source_run_id"),
                                status=summary.get("outcome", state), run_id=summary.get("run_id"),
                                cleanup=summary.get("cleanup"))]
            for entry in entries:
                if state in {"INTERRUPTED", "CANCELLED"} and entry["status"] == "RUNNING":
                    entry = dict(entry, status="BLOCKED", reason="FIXED_RUN_STOPPED_NO_REPLAY")
                recent = history[entry["source_run_id"]]
                if len(recent) < 5:
                    recent.append(dict(entry, task_id=task_id, created_at=created))
        result = []
        for saved in self.service.db.saved_tests(owner):
            row = self.service.db.get(saved["task_id"], owner)
            available, batch_available = False, False
            reason, code, changes, version = "", None, [], {}
            name = "已保存测试"
            if saved["project_id"].startswith("web_"):
                try:
                    name = self.service.intake.record(saved["project_id"])["name"]
                except (ValueError, KeyError):
                    pass
            try:
                _, manifest, _ = self.source_bundle(saved["task_id"], saved["run_id"])
                version = manifest.model_dump(include={"schema_version", "scenario_sha256",
                    "contract_sha256", "policy_sha256", "target_config_sha256",
                    "source_report_sha256"})
                project = self.service.project(saved["project_id"])
                changes = self.differences(saved, manifest, project)
                scenario, _, project = self.asset(row, saved["run_id"], current_project=project)
                if not saved["project_id"].startswith("web_"):
                    name = " / ".join(project.catalog.resource_aliases) or name
                code = self.permitted(project, scenario)
                available = code is None and not changes
                batch_available = (available
                    and self.permitted(project, scenario, batch=True) is None)
                if available:
                    reason = ("每次准备本轮数据并清理，使用固定计划；模型禁用。"
                              if replay_scope(project.contract, project.target, scenario,
                                  project.registry) == "OWNED_WRITE_LIFECYCLE" else
                              "每次创建新资源，使用固定计划；模型禁用。"
                              if self.service.synthetic else
                              "每次重新登录，再执行已确认的只读检查；模型禁用。"
                              if replay_scope(project.contract, project.target, scenario)
                              == "AUTHENTICATED_READONLY" else
                              "独立执行已确认的只读接口与原断言；模型禁用，不恢复原请求。")
                elif code == "FIXED_HITL_APPROVAL_REQUIRED":
                    reason = "现行规则要求本次计划执行审批，请在正常任务中重新验证。"
                elif code == "FIXED_WRITE_LIFECYCLE_REQUIRED":
                    reason = self.lifecycle_reason(project, scenario)
                if changes:
                    raise TaskConflict("REGRESSION_PROJECT_VERSION_CHANGED")
            except (ValueError, OSError, KeyError) as exc:
                code = (str(exc) if isinstance(exc, TaskConflict)
                        else "REGRESSION_EVIDENCE_UNAVAILABLE")
                reason = ("项目身份或配置已变化。请核对下方差异，重新测试后保存新资产。"
                          if changes else "原报告、项目或回归文件无法验证，请重新测试并保存。")
            if self.missing_negative(row, saved["run_id"]):
                available = False
                reason = "原场景未实际执行异常检查，请重新测试后保存。"
            result.append(dict(run_id=saved["run_id"], task_id=saved["task_id"],
                title=next((c.get("title") for c in row["summary"].get("cases", [])
                            if c.get("run_id") == saved["run_id"]), None) or name,
                project_id=saved["project_id"], project_name=name,
                project_identity=saved["identity"], source_created_at=row["created_at"],
                available=available, batch_available=batch_available, reason=reason,
                reason_code=code,
                version=version, differences=changes, history=history[saved["run_id"]]))
        return result

    async def submit(self, owner, source_task, run_id, submission):
        return await self._submit(owner, [(source_task, run_id)], submission, batch=False)

    async def submit_batch(self, owner, references, submission):
        if not 2 <= len(references) <= 10 or len(set(references)) != len(references):
            raise TaskConflict("FIXED_BATCH_SELECT_UNIQUE_ASSETS")
        return await self._submit(owner, references, submission, batch=True)

    async def _submit(self, owner, references, submission, *, batch):
        svc = self.service
        if not svc.synthetic and not svc.generic_intake:
            raise TaskConflict("FIXED_WEB_RUN_REQUIRES_DEDICATED_SYNTHETIC_TARGET")
        if svc._shutting_down or len(svc._workers) >= 8:
            raise TaskConflict("TASK_QUEUE_FULL")
        sources = [svc.db.get(task_id, owner) for task_id, _ in references]
        project_id = sources[0]["project_id"]
        if any(row["project_id"] != project_id for row in sources):
            raise TaskConflict("FIXED_BATCH_SINGLE_PROJECT_REQUIRED")
        project = svc.project(project_id)
        identity = project.identity()
        candidates, plan = [], []
        for source, (_, run_id) in zip(sources, references):
            candidate, scenario = self.resolve(owner, project, source, run_id, batch=batch)
            candidates.append(candidate)
            plan.extend(dict(key=s.id, operation_id=s.operation_id, role=s.role,
                             policy_id=s.policy_id, source_run_id=run_id) for s in scenario.steps)
        if batch and len(plan) > project.target.max_requests:
            raise TaskConflict("FIXED_BATCH_REQUEST_BUDGET_EXCEEDED")
        state = "WAITING_REVIEW" if project.registration.require_plan_review else "QUEUED"
        summary = dict(mode="FIXED_REGRESSION", model_source="DISABLED", required_plan=plan,
            display_title="批量固定回归" if batch else
                sources[0]["summary"].get("display_title", "已保存测试") + " · 固定回归",
            fixed_results=[dict(source_task_id=task, source_run_id=run, status="NOT_RUN")
                           for task, run in references])
        summary["fixed_counts"] = self.counts(summary["fixed_results"])
        if not batch:
            summary["source_run_id"] = references[0][1]
        source_task, run_id = references[0]
        request = dict(assets=references) if batch else dict(source=source_task, run=run_id)
        request_hash = fingerprint(request)
        context = dict(admission="fixed", submission_signature=request_hash)
        row, _ = svc.db.create(uuid4().hex, owner, submission, project_id,
            identity, request_hash, state, summary, initial_context=context)
        task_id = row["id"]
        if row["status"] in {"QUEUED", "WAITING_REVIEW"}:
            if task_id not in self.inputs:
                svc._owners[task_id] = owner
                svc._inputs[task_id] = (project_id, "", False,
                                        SuiteLedger(project.target.max_requests, 0, 0))
                self.inputs[task_id] = (candidates, identity, batch)
            if row["status"] == "QUEUED":
                svc._enqueue(task_id, owner)
        return row

    def resolve(self, owner, project, source, run_id, *, batch):
        saved = self.service.db.saved_test(source["id"], run_id)
        if saved["owner"] != owner:
            raise KeyError("SAVED_TEST_NOT_FOUND")
        directory, manifest, packaged = self.source_bundle(source["id"], run_id)
        if self.differences(saved, manifest, project):
            raise TaskConflict("REGRESSION_PROJECT_VERSION_CHANGED")
        scenario, contract, _ = self.asset(source, run_id, current_project=project)
        if scenario != packaged:
            raise TaskConflict("REGRESSION_SOURCE_CHANGED")
        if code := self.permitted(project, scenario, batch=batch):
            raise TaskConflict(code)
        return (directory, contract, manifest), scenario

    async def run(self, task_id, owner):
        from agenttest.task_service import ProgressStore

        svc = self.service
        ledger = svc._inputs[task_id][3]
        try:
            async with svc._serial:
                row = svc.db.transition(task_id, owner, "QUEUED", "RUNNING")
                candidates, identity, batch = self.inputs[task_id]
                project = svc.project(row["project_id"])
                summary = row["summary"]
                results = summary["fixed_results"]
                summary["execution_target"] = ("SYNTHETIC_MEMORY" if svc.synthetic
                                               else "AUTHORIZED_TEST_ENVIRONMENT")

                def guard(candidate):
                    directory, _, original = candidate
                    current = svc.project(row["project_id"])
                    manifest, scenario = load_regression(directory)
                    if current.identity() != identity or manifest != original:
                        raise TaskConflict("REGRESSION_PROJECT_OR_BUNDLE_CHANGED")
                    if code := self.permitted(current, scenario, batch=batch):
                        raise TaskConflict(code)

                def runtime(candidate, store, on_rejection=None):
                    env, transport = (synthetic_runtime(project) if svc.synthetic else
                        (dict(svc.environ), httpx.AsyncHTTPTransport(retries=0, trust_env=False)))
                    if svc.synthetic and not isinstance(transport, httpx.ASGITransport):
                        raise ValueError("IN_MEMORY_TARGET_REQUIRED")

                    def guard_dispatch():
                        try:
                            guard(candidate)
                        except (ValueError, KeyError, OSError) as exc:
                            if on_rejection is not None:
                                on_rejection(exc)
                            raise

                    bounded = BudgetTransport(transport, ledger, guard=guard_dispatch)
                    return (RegressionRuntime(project.document, project.target, project.registry,
                                              candidate[1], env, bounded, store), transport)

                def persist():
                    summary["context_usage"] = ledger.summary()
                    summary["fixed_counts"] = self.counts(results)
                    svc.db.transition(task_id, owner, "RUNNING", "RUNNING", summary=summary)

                def block(item, exc):
                    item.update(status="BLOCKED", reason=(str(exc) if isinstance(exc, TaskConflict)
                               else "REGRESSION_PREFLIGHT_REJECTED"))

                # Preflight the entire batch before making its first request.
                for item, candidate in zip(results, candidates):
                    try:
                        guard(candidate)
                        runner, transport = runtime(candidate, svc.reports)
                        try:
                            prepare_regression(candidate[0], runner)
                        finally:
                            await transport.aclose()
                    except (ValueError, KeyError, OSError) as exc:
                        block(item, exc)
                        item["requests"] = 0
                for item, candidate in zip(results, candidates):
                    if any(result["status"] == "BLOCKED" for result in results):
                        break
                    before = ledger.requests

                    def progress(phase, run, requests):
                        if item.get("run_id") != run:
                            item.update(run_id=run, status="RUNNING")
                            if not batch:
                                summary["run_id"] = run
                            persist()
                        svc.db.event(task_id, phase, run_id=run, requests=ledger.requests)

                    try:
                        guard(candidate)
                        store = ProgressStore(svc.reports.root, progress)
                        runner, transport = runtime(candidate, store, lambda exc: block(item, exc))
                        try:
                            report = await run_regression(candidate[0], runner)
                        finally:
                            await transport.aclose()
                    except (ValueError, KeyError, OSError) as exc:
                        block(item, exc)
                        item["requests"] = ledger.requests - before
                        break
                    status = ("PASSED" if report.completed and report.outcome == Outcome.PASS else
                              "FAILED" if report.outcome == Outcome.ASSERTION_FAILED else "BLOCKED")
                    lifecycle = report.resource_lifecycle
                    unknown_write = any(s.method not in {"GET", "HEAD", "OPTIONS"} and s.attempts
                                        and (s.attempts[-1].error_code
                                             or s.attempts[-1].status_code is None)
                                        for s in [*report.steps, *report.lifecycle_cleanup])
                    requests = ledger.requests - before
                    uncertain = requests > 0 and (unknown_write or any(
                        r["status"] not in {"CLEANED", "NOT_CREATED"} for r in lifecycle))
                    item.update(status="BLOCKED" if item.get("reason") else status,
                                run_id=report.run_id, outcome=report.outcome.value,
                                requests=requests, cleanup=report.cleanup,
                                cleanup_status=("UNPROVEN" if uncertain else
                                    "PROVEN" if any(r["status"] == "CLEANED" for r in lifecycle)
                                    else "NO_OWNED_RESOURCE"))
                    if not batch:
                        summary.update(run_id=report.run_id, outcome=report.outcome.value,
                            workflow_completed=report.workflow_completed, task_satisfied=None,
                            resource_lifecycle=lifecycle, cleanup=report.cleanup)
                    if uncertain and not item.get("reason"):
                        item.update(status="BLOCKED",
                                    reason="FIXED_WRITE_OUTCOME_OR_CLEANUP_UNPROVEN")
                    persist()
                    if uncertain:
                        break

                passed = all(item["status"] == "PASSED" for item in results)
                blocked = any(item["status"] == "BLOCKED" for item in results)
                state = "NEEDS_REVIEW" if blocked else "FINISHED"
                summary.update(fixed_regression_passed=passed, context_usage=ledger.summary(),
                               fixed_counts=self.counts(results))
                svc.db.transition(task_id, owner, "RUNNING", state, summary=summary)
                svc.db.event(task_id, state)
        except asyncio.CancelledError:
            self.stop(task_id, owner, "INTERRUPTED" if svc._shutting_down else "CANCELLED")
        except Exception:
            self.stop(task_id, owner, "INTERRUPTED")
        finally:
            self.inputs.pop(task_id, None)

    @staticmethod
    def counts(results):
        return {status.lower(): sum(item["status"] == status for item in results)
                for status in ("PASSED", "FAILED", "BLOCKED", "NOT_RUN", "RUNNING")}

    def stop(self, task_id, owner, status):
        svc = self.service
        row = svc.db.get(task_id, owner)
        if row["status"] not in TERMINAL:
            results = row["summary"].get("fixed_results", [])
            ledger = svc._inputs[task_id][3]
            recorded = sum(item.get("requests", 0) for item in results)
            for item in results:
                if item["status"] == "RUNNING":
                    item.update(status="BLOCKED", reason="FIXED_RUN_STOPPED_NO_REPLAY",
                                requests=ledger.requests - recorded)
            svc.db.transition(task_id, owner, row["status"], status,
                summary=dict(row["summary"], mode="FIXED_REGRESSION",
                             reason="FIXED_RUN_STOPPED_NO_REPLAY", model_source="DISABLED",
                             fixed_counts=self.counts(results), context_usage=ledger.summary()))
            svc.db.event(task_id, status)
