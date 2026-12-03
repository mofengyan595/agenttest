"""Deterministic HTTP execution of prevalidated plans; no generated code or shell."""

import asyncio
import hashlib
import json
import os
import re
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from math import ceil
from pathlib import Path
from typing import Any

import httpx

from agenttest.contracts import ContractSummary, Operation
from agenttest.credentials import CredentialVault
from agenttest.diagnostics import Layer, ValidationFailure
from agenttest.dsl import (
    ArgumentBinding,
    AssertionPolicy,
    FieldAssertion,
    Scenario,
    Step,
    validate_plan,
)
from agenttest.investigation import InvestigationConfig, ReadOnlyCapabilityRegistry
from agenttest.policies import NeedsReview, PolicyRegistry, RegisteredPolicy
from agenttest.recovery_observation import ReadObservation
from agenttest.report import (
    AttemptEvidence,
    CheckResult,
    InvestigationResult,
    Outcome,
    ReportStore,
    RunReport,
    StepResult,
    aggregate,
    fingerprint,
)
from agenttest.request_validation import RESERVED_HEADERS, public_headers, validate_request
from agenttest.safety import TargetConfig
from agenttest.selectors import select
from agenttest.step_recovery import StepJournal, StepRecoveryBlocked
from agenttest.verifier import verify


class ExecutionLimit(Exception):
    """A safety limit was reached, never evidence of a business defect."""


def retry_after_seconds(header: str) -> int | None:
    if header.isascii() and header.isdecimal() and len(header) <= 10:
        return int(header)
    if not header or len(header) > 64:
        return None
    try:
        when = parsedate_to_datetime(header)
        return max(0, ceil((when - datetime.now(timezone.utc)).total_seconds()))
    except (TypeError, ValueError, OverflowError):
        return None


def _refuse_bodyless_sources(scenario: Scenario, policies: dict[str, RegisteredPolicy]) -> None:
    """A binding may only read a field from a step whose response can carry one.

    The frozen read-back lifecycle ends with a DELETE (204, no body) and a GET of the same id.
    A plan that binds the GET's path parameter to the DELETE would send a request the contract
    cannot satisfy: the id never existed in that response. Refuse it before any HTTP instead of
    discovering an empty selector after the write already happened.
    """
    bodyless = {204, 304}
    for step in scenario.steps:
        bindings = [*step.path_parameters.items(), *step.query.items(), *step.body.items(),
                    *step.headers.items()]
        for name, binding in bindings:
            if binding.from_step is None or binding.select is None:
                continue
            source = policies.get(binding.from_step)
            status = getattr(getattr(source, "assertions", None), "status", None)
            codes = set(getattr(status, "codes", []) or [])
            if codes and codes <= bodyless:
                error = ValidationFailure(Layer.DEPENDENCY, "DEPENDENCY_SOURCE_HAS_NO_BODY")
                error.diagnostic.fields = [f"steps.{step.id}.{name}",
                                          f"steps.{binding.from_step}.policy_id"]
                error.construction = dict(step=step.id, argument=name,
                                          source_step=binding.from_step,
                                          source_statuses=sorted(codes))
                raise error


class Executor:
    def __init__(
        self, config: TargetConfig, contract: ContractSummary,
        store: ReportStore | None = None, transport: httpx.AsyncBaseTransport | None = None,
        environ: dict[str, str] | None = None,
        registry: PolicyRegistry | None = None,
        *, investigation: InvestigationConfig | None = None,
        capabilities: ReadOnlyCapabilityRegistry | None = None, analyzer=None,
        step_journal: StepJournal | None = None,
    ) -> None:
        self.config = config.model_copy(deep=True)
        # Owned cleanup gets its own bounded budget; it is never part of the execution identity
        # (TargetConfig is fingerprinted), so a project re-registration is not required.
        self.cleanup_timeout = max(5.0, min(30.0, self.config.run_timeout / 2))
        self.contract = contract.model_copy(deep=True)
        self.store = store or ReportStore(Path("runs"))
        self.transport = transport
        self.environ = dict(os.environ) if environ is None else dict(environ)
        self.registry = (registry or PolicyRegistry()).snapshot()
        self.investigation = (investigation or InvestigationConfig()).model_copy(deep=True)
        self.capabilities = (capabilities or ReadOnlyCapabilityRegistry()).snapshot()
        self.analyzer = analyzer
        self.step_journal = step_journal

    def validate(
        self, scenario: Scenario, *, report: RunReport | None = None,
    ) -> tuple[dict[str, Operation], dict[str, RegisteredPolicy]]:
        from agenttest.lifecycle import validate_lifecycle_authority

        validate_lifecycle_authority(self.contract, self.config)
        operations = validate_plan(scenario, self.contract, self.config, self.environ)
        if report is not None:
            report.dsl_valid = True
        if any(step.negative_value is not None for step in scenario.steps):
            vault = CredentialVault(self.config, self.environ)
            try:
                if vault.contains_secret([step.negative_value.value for step in scenario.steps
                                          if step.negative_value is not None]):
                    raise ValidationFailure(Layer.DEPENDENCY, "DEPENDENCY_SECRET_VALUE")
            finally:
                vault.close()
        policies, previous = {}, {}
        for step in scenario.steps:
            policies[step.id] = self.registry.resolve(
                step, self.config.business_scenario, previous)
            if policies[step.id].negative or step.negative_value is not None:
                from agenttest.negative import select_negative_approval, validate_approval

                if any(step.operation_id == r.login_operation for r in self.config.roles.values()):
                    raise NeedsReview("NEGATIVE_AUTHENTICATION_FORBIDDEN")
                approval = select_negative_approval(policies[step.id].negative,
                    operations[step.operation_id],
                    step.negative_value.value if step.negative_value is not None else None,
                    override=step.negative_value is not None)
                validate_approval(approval, operations[step.operation_id])
            previous[step.id] = step
        _refuse_bodyless_sources(scenario, policies)
        if report is not None:
            report.policy_authorized = True
        return operations, policies

    async def run(self, scenario: Scenario, *, report: RunReport | None = None,
                  observation: ReadObservation | None = None) -> RunReport:
        scenario = scenario.model_copy(deep=True)
        report = report or RunReport(
            scenario_sha256=fingerprint(scenario.model_dump()),
            contract_sha256=fingerprint(self.contract.model_dump()),
            environment=self.config.environment, target_origin=self.config.base_url,
            task_mode="operator_plan",
        )
        if report.steps or report.completed:
            raise ValueError("RUN_NOT_RESUMABLE")
        try:
            saved = self.store.read(report.run_id)
        except FileNotFoundError:
            saved = None
        if saved is not None and (saved.steps or saved.completed) and not self.step_journal:
            raise ValueError("RUN_NOT_RESUMABLE")
        report.scenario_sha256 = fingerprint(scenario.model_dump())
        if self.step_journal and (self.step_journal.scope.run_id != report.run_id
                or self.step_journal.scope.plan_sha256 != report.scenario_sha256):
            raise StepRecoveryBlocked("STEP_PLAN_IDENTITY_CHANGED")
        report.contract_sha256 = fingerprint(self.contract.model_dump())
        report.target_config_sha256 = fingerprint(self.config.model_dump())
        report.policy_registry_sha256 = self.registry.digest()
        self.store.save(report)
        try:
            operations, policies = self.validate(scenario, report=report)
        except NeedsReview as exc:
            report.diagnostic = exc.diagnostic
            report.outcome, report.reason = Outcome.NEEDS_REVIEW, "REVIEW_REQUIRED"
            report.completed = True
            self.store.save(report)
            return report
        except ValueError as exc:
            if isinstance(exc, ValidationFailure):
                report.diagnostic = exc.diagnostic
            report.outcome, report.reason = Outcome.TOOL_ERROR, "PLAN_REJECTED"
            report.completed = True
            self.store.save(report)
            return report
        steps = scenario.steps
        if observation:
            steps = [step for step in scenario.steps if step.id == observation.step_id]
            if (len(steps) != 1 or not self.step_journal
                    or operations[steps[0].operation_id].method != "GET"
                    or operations[steps[0].operation_id].security
                    or steps[0].role or steps[0].poll or steps[0].read_retries
                    or policies[steps[0].id].negative or steps[0].body or steps[0].upload
                    or steps[0].operation_id in self.config.credential_inputs):
                raise StepRecoveryBlocked("READ_OBSERVATION_NOT_AUTHORIZED")
        # Per-run state and budgets are never shared across executions.
        state: dict[str, Any] = {}
        if observation:
            state[observation.source_id] = observation.source_body
        vault = CredentialVault(self.config, self.environ)
        authenticated: set[str] = set()
        budget = {"requests": 0, "last_request": 0.0}
        lifecycle = None
        from agenttest.lifecycle import CreationJournal

        creations = CreationJournal(self.config, report)
        if self.config.resource_lifecycles and not observation:
            from agenttest.lifecycle import LifecycleJournal, approved_absence_after, lifecycle_plan

            try:
                plan = lifecycle_plan(
                    self.contract, self.config, scenario, self.registry,
                    require_fresh_reads=False)
                definitions = {p.id: p for p in self.registry.definitions()}
                absences = {key: approved_absence_after(scenario, create, rule, delete,
                                                         operations, definitions)
                            for key, (create, rule, delete) in plan.items()
                            if rule.read_operation is not None}
                lifecycle = LifecycleJournal(plan, report, absences=absences)
            except ValueError:
                report.cleanup = "此场景缺少完整且已授权的数据生命周期，不能保存为写回归。"
        timeout = httpx.Timeout(
            self.config.read_timeout, connect=self.config.connect_timeout,
            write=self.config.read_timeout, pool=self.config.connect_timeout,
        )
        try:
            async with httpx.AsyncClient(
                transport=self.transport, timeout=timeout, trust_env=False,
                follow_redirects=False, limits=httpx.Limits(max_connections=1),
            ) as client:
                async with asyncio.timeout(self.config.run_timeout):
                    for step in steps:
                        operation = operations[step.operation_id]
                        result = StepResult(
                            step_id=step.id, operation_id=step.operation_id,
                            method=operation.method, path_template=operation.path,
                            outcome=Outcome.TEST_INFRA_ERROR, reason="IN_PROGRESS",
                            policy_sha256=fingerprint(policies[step.id].model_dump()),
                            policy_template_sha256=fingerprint(policies[step.id].model_dump()),
                        )
                        if self.step_journal:
                            result.step_run_id = fingerprint((report.run_id, step.id))[:32]
                        report.steps.append(result)
                        self.store.save(report)
                        try:
                            receipt = creations.before(step, policies[step.id])
                            if receipt is not None:
                                self.store.save(report)
                            if lifecycle:
                                lifecycle.before(step, operation.method)
                                self.store.save(report)
                            body = await self._step(
                                client, step, operation, state, budget, result, report,
                                policies[step.id], vault, observation=observation,
                            )
                            creations.after(receipt, result, body, vault)
                            if lifecycle:
                                lifecycle.after(step, result, body, vault)
                            if result.outcome == Outcome.PASS:
                                state[step.id] = vault.public_response(body)
                                if step.role:
                                    # A role is reusable only after a successful original request.
                                    role = self.config.roles[step.role]
                                    if (step.operation_id == role.login_operation
                                            or operation.security):
                                        authenticated.add(step.role)
                            body = None
                        except StepRecoveryBlocked:
                            raise
                        except httpx.TransportError as exc:
                            result.outcome = Outcome.TEST_INFRA_ERROR
                            result.reason = type(exc).__name__
                        except NeedsReview as exc:
                            report.diagnostic = exc.diagnostic
                            result.outcome = Outcome.NEEDS_REVIEW
                            result.reason = "REQUEST_SCHEMA_REVIEW_REQUIRED"
                        except ValidationFailure as exc:
                            report.diagnostic = exc.diagnostic
                            result.outcome, result.reason = Outcome.TOOL_ERROR, "EXECUTION_ERROR"
                        except ExecutionLimit as exc:
                            result.outcome = Outcome.TEST_INFRA_ERROR
                            result.reason = str(exc)
                        except Exception:
                            # Do not log exception text: transports may include tokens or bodies.
                            result.outcome, result.reason = Outcome.TOOL_ERROR, "EXECUTION_ERROR"
                        if observation and result.outcome == Outcome.ASSERTION_FAILED:
                            result.outcome, result.reason = Outcome.NEEDS_REVIEW, (
                                "ORIGINAL_DELETE_RESPONSE_UNPROVEN")
                        self.store.save(report)
                        if self.step_journal:
                            self.step_journal.evidence(result)
                        if result.outcome != Outcome.PASS:
                            break
                if not report.reason:
                    report.outcome = aggregate(report.steps)
                # Publish the immutable business result before any optional investigation.
                report.completed = True
                self.store.save(report)
                if self.investigation.enabled and not observation:
                    if (self.investigation.product_read_probe
                            and report.task_mode == "model_designed"):
                        from agenttest.product_investigation import recheck_read

                        await recheck_read(self, client, scenario, report, state, budget,
                                           policies, vault)
                    else:
                        from agenttest.readonly_runtime import investigate

                        await investigate(self, client, scenario, report, state, vault,
                                          authenticated,
                                          last_request=budget["last_request"])
                # The execution budget ends here; approved cleanup receives its own bounded
                # budget so a slow assertion can never strand an approved deletion.
                if lifecycle:
                    await self._bounded_cleanup(client, scenario, report, state, budget,
                                                policies, vault, lifecycle)
        except StepRecoveryBlocked:
            raise
        except asyncio.CancelledError:
            if report.investigations or report.feedback is not None:
                report.investigation_error = "RUN_CANCELLED"
            elif not report.completed:
                if report.steps:
                    result = report.steps[-1]
                    result.outcome = Outcome.TEST_INFRA_ERROR
                    result.reason = ("ATTEMPT_OUTCOME_UNKNOWN" if result.attempts
                                     and result.attempts[-1].error_code == "ATTEMPT_OUTCOME_UNKNOWN"
                                     else "RUN_CANCELLED")
                report.outcome, report.reason = Outcome.TEST_INFRA_ERROR, "RUN_CANCELLED"
            report.completed = True
            try:
                self.store.save(report)
            except OSError:
                # Best-effort journaling must not replace the caller's cancellation.
                pass
            raise
        except TimeoutError:
            if report.feedback is not None:
                report.investigation_error = "RUN_TIMEOUT"
            else:
                if report.steps:
                    report.steps[-1].outcome = Outcome.TEST_INFRA_ERROR
                    report.steps[-1].reason = "RUN_TIMEOUT"
                report.outcome, report.reason = Outcome.TEST_INFRA_ERROR, "RUN_TIMEOUT"
            if lifecycle:
                await self._cleanup_after_failure(scenario, report, state, budget, policies,
                                                  vault, lifecycle)
        except Exception:
            if report.investigations or report.feedback is not None:
                report.investigation_error = "INVESTIGATION_REPORT_ERROR"
            else:
                report.outcome, report.reason = Outcome.TOOL_ERROR, "TRANSPORT_SETUP_ERROR"
            if lifecycle:
                await self._cleanup_after_failure(scenario, report, state, budget, policies,
                                                  vault, lifecycle)
        finally:
            if lifecycle:
                lifecycle.finish()
            creations.finish()
            if lifecycle or report.created_resources:
                self.store.save(report)
            state.clear()
            authenticated.clear()
            vault.close()
        if not report.reason:
            report.outcome = aggregate(report.steps)
        if observation:
            report.outcome, report.reason = Outcome.NEEDS_REVIEW, "RECOVERY_OBSERVATION_ONLY"
        report.completed = True
        try:
            if self.step_journal:
                self.step_journal.finish_projection()
            self.store.save(report)
        except OSError:
            if not report.investigations and report.feedback is None:
                raise
            report.investigation_error = "INVESTIGATION_REPORT_ERROR"
        return report

    async def _bounded_cleanup(self, client, scenario, report, state, budget, policies, vault,
                               lifecycle):
        """Approved cleanup gets a separate budget; the original outcome is never rewritten."""
        try:
            async with asyncio.timeout(self.cleanup_timeout):
                await self._cleanup_owned(client, scenario, report, state, budget, policies,
                                          vault, lifecycle)
        except asyncio.CancelledError:
            raise
        except StepRecoveryBlocked:
            raise
        except TimeoutError:
            report.cleanup_error = "CLEANUP_TIMEOUT"
        except Exception:
            report.cleanup_error = "CLEANUP_ERROR"
        finally:
            self.store.save(report)

    async def _cleanup_after_failure(self, scenario, report, state, budget, policies, vault,
                                     lifecycle):
        """Best effort after a timeout/error: same gates, no replay, no resumed execution."""
        timeout = httpx.Timeout(
            self.config.read_timeout, connect=self.config.connect_timeout,
            write=self.config.read_timeout, pool=self.config.connect_timeout,
        )
        async with httpx.AsyncClient(
            transport=self.transport, timeout=timeout, trust_env=False,
            follow_redirects=False, limits=httpx.Limits(max_connections=1),
        ) as client:
            await self._bounded_cleanup(client, scenario, report, state, budget, policies,
                                        vault, lifecycle)

    async def _cleanup_owned(self, client, scenario, report, state, budget, policies, vault,
                             lifecycle):
        """Only unsent approved deletes, after known outcomes; original failure is immutable."""
        lifecycle.reconcile_unsent()
        methods = {o.operation_id: o for o in self.contract.operations}
        if any(s.method not in {"GET", "HEAD", "OPTIONS"} and s.attempts
               and (s.attempts[-1].error_code or s.attempts[-1].status_code is None)
               for s in report.steps):
            return
        sent = {s.step_id for s in report.steps}
        for key, (_, _, step) in lifecycle.plan.items():
            if lifecycle.rows[key]["status"] != "OWNED" or step.id in sent:
                continue
            operation = methods[step.operation_id]
            result = StepResult(step_id=step.id, operation_id=step.operation_id,
                method=operation.method, path_template=operation.path,
                outcome=Outcome.TEST_INFRA_ERROR, reason="CLEANUP_PENDING",
                policy_sha256=fingerprint(policies[step.id].model_dump()),
                policy_template_sha256=fingerprint(policies[step.id].model_dump()))
            report.lifecycle_cleanup.append(result)
            if self.step_journal:
                result.step_run_id = fingerprint((report.run_id, step.id))[:32]
            lifecycle.before(step, operation.method)
            self.store.save(report)
            try:
                async with asyncio.timeout(self.config.connect_timeout + self.config.read_timeout):
                    body = await self._step(client, step, operation, state, budget, result,
                                            report, policies[step.id], vault)
                lifecycle.after(step, result, body, vault)
            except asyncio.CancelledError:
                raise
            except StepRecoveryBlocked:
                raise
            except Exception as exc:
                # The class name is safe to journal; the message may contain target data.
                result.reason = "CLEANUP_UNCONFIRMED_NO_REPLAY"
                report.cleanup_error = f"CLEANUP_FAILED:{type(exc).__name__}"
            self.store.save(report)
            if self.step_journal:
                self.step_journal.evidence(result)

    def _headers(self, operation: Operation, step: Step) -> dict[str, ArgumentBinding]:
        """Match the plan's header names to the contract's declared spelling."""
        declared = {parameter["name"].lower(): parameter["name"]
                    for parameter in operation.parameters if parameter["in"] == "header"}
        matched = {}
        for name, binding in step.headers.items():
            canonical = declared.get(name.lower())
            if canonical is None:
                raise ValidationFailure(Layer.OPENAPI, "OPENAPI_UNKNOWN_PARAMETER",
                                        "Unknown operation parameter")
            matched[canonical] = binding
        return matched

    def _binding(self, binding: ArgumentBinding, step: Step, state: dict) -> Any:
        if binding.from_step:
            try:
                return select(state[binding.from_step], binding.select)
            except (KeyError, ValueError, TypeError, IndexError):
                raise ValidationFailure(Layer.DEPENDENCY,
                                        "DEPENDENCY_RESOLUTION_FAILED") from None
        return binding.value

    async def _step(
        self, client: httpx.AsyncClient, step: Step, operation: Operation,
        state: dict, budget: dict, result: StepResult, report: RunReport,
        policy: RegisteredPolicy, vault: CredentialVault,
        *, observation: ReadObservation | None = None,
    ) -> Any:
        path = operation.path
        path_values = {}
        for name, binding in step.path_parameters.items():
            value = self._binding(binding, step, state)
            path_values[name] = value
            if type(value) not in {str, int} or not re.fullmatch(r"[A-Za-z0-9_-]+", str(value)):
                raise ValidationFailure(Layer.DEPENDENCY, "DEPENDENCY_UNSAFE_PATH_VALUE")
            path = path.replace("{" + name + "}", str(value))
        if observation and fingerprint(httpx.URL(self.config.base_url + path).path) != (
                observation.resource_sha256):
            raise StepRecoveryBlocked("READ_OBSERVATION_RESOURCE_CHANGED")
        headers = {}
        role = self.config.roles.get(step.role)
        is_login = role and step.operation_id == role.login_operation
        if role and operation.security:
            headers = vault.header(step.role)
        resolved_headers = {canonical: self._binding(binding, step, state)
                            for canonical, binding in self._headers(operation, step).items()}
        for value in resolved_headers.values():
            if not isinstance(value, (str, int, float, bool)):
                raise ValidationFailure(Layer.DEPENDENCY, "DEPENDENCY_HEADER_NOT_SCALAR")
        request_headers = {canonical: str(value)
                           for canonical, value in resolved_headers.items()}
        if {name.lower() for name in request_headers} & RESERVED_HEADERS:
            raise ValidationFailure(Layer.DSL, "DSL_RESERVED_REQUEST_HEADER")
        headers.update(request_headers)
        query = {key: self._binding(value, step, state) for key, value in step.query.items()}
        payload = {key: self._binding(value, step, state) for key, value in step.body.items()}
        ordinary_data = [path, query, payload, request_headers,
                         step.upload.model_dump() if step.upload else ""]
        if vault.contains_secret(ordinary_data):
            raise ValidationFailure(Layer.DEPENDENCY, "DEPENDENCY_SECRET_VALUE")
        if is_login:
            payload = vault.login_payload(step.role)
        controlled = vault.controlled_payload(operation)
        if set(controlled) & set(payload):
            raise ValidationFailure(Layer.DSL, "DSL_CONTROLLED_INPUT_IS_EXECUTOR_OWNED")
        payload.update(controlled)
        media = ("multipart/form-data" if step.upload else "application/json"
                 if step.body or is_login or controlled else None)
        request_payload = {step.upload.field: step.upload.content} if step.upload else payload
        validate_request(operation, path_values, query, request_payload, media,
                         request_headers)
        result.input_validation = "NORMAL_VALIDATED"
        if policy.negative:
            from agenttest.negative import mutate_request, select_negative_approval

            approval = select_negative_approval(policy.negative, operation,
                step.negative_value.value if step.negative_value is not None else None,
                override=step.negative_value is not None)
            query, payload = mutate_request(approval, operation,
                path_values, query, request_payload, media, headers=request_headers)
            if step.negative_value is not None:
                from agenttest.json_values import json_equal

                actual = payload if approval.location == "body" else query
                if not json_equal(actual.get(approval.name), step.negative_value.value):
                    raise ValidationFailure(Layer.DEPENDENCY,
                        "DEPENDENCY_EXACT_NEGATIVE_VALUE_CHANGED")
            if vault.contains_secret([query, payload]):
                raise ValidationFailure(Layer.DEPENDENCY, "DEPENDENCY_SECRET_VALUE")
            result.input_validation = "APPROVED_NEGATIVE"
            result.negative_test = policy.negative.kind
            result.approved_violation_codes = list(policy.negative.violation_codes)
        policy = policy.model_copy(deep=True)
        policy.assertions = self.registry.request_assertions(policy, {
            "path_parameters": path_values, "query": query, "body": request_payload,
        })
        result.policy_sha256 = fingerprint(policy.model_dump())
        if report.task_mode == "model_designed":
            public_request = vault.public_response(dict(path_parameters=path_values, query=query,
                body={} if is_login or step.upload else {
                    k: v for k, v in payload.items() if k not in controlled},
                headers=public_headers(operation, request_headers)))
            if len(json.dumps(public_request, ensure_ascii=False).encode()) <= 4096:
                result.request_evidence = dict(role=step.role, values=public_request,
                    credentials="由执行器管理，未记录", source=policy.assertions.source)
            else:
                result.request_evidence = dict(role=step.role,
                    omitted="脱敏后的请求超过 4 KB，未保存参数正文。",
                    sha256=fingerprint(public_request), source=policy.assertions.source)
        kwargs: dict[str, Any] = {"headers": headers, "params": query}
        if step.upload:
            kwargs["files"] = {step.upload.field: (
                step.upload.filename, step.upload.content.encode("utf-8"), "text/csv",
            )}
        elif step.body or is_login or controlled:
            kwargs["json"] = payload
        poll = policy.poll if step.poll else None
        attempts = poll.max_attempts if poll else 1
        for poll_attempt in range(attempts):
            status, body = await self._request(
                client, operation.method, self.config.base_url + path, kwargs,
                step.read_retries, budget, result, report, vault,
            )
            if 300 <= status < 400:
                raise ExecutionLimit("REDIRECT_BLOCKED")
            if is_login and status == 429:
                result.outcome = Outcome.TEST_INFRA_ERROR
                result.reason = "LOGIN_RATE_LIMITED"
                return body
            if poll:
                progress = AssertionPolicy(
                    reviewed=True, source=policy.assertions.source,
                    status=policy.assertions.status,
                    fields=[FieldAssertion(select=poll.select, operator="in",
                                           expected=poll.progress_values + poll.terminal_values),
                            *poll.progress_fields],
                    public_evidence=policy.assertions.public_evidence,
                )
                result.outcome, result.checks = self._verify(progress, status, body, vault)
                if result.outcome != Outcome.PASS:
                    result.reason = "POLL_CONTRACT_VIOLATION"
                    return body
                terminal = select(body, poll.select) in poll.terminal_values
                if not terminal:
                    if poll_attempt + 1 == attempts:
                        raise ExecutionLimit("POLL_EXHAUSTED")
                    await asyncio.sleep(poll.interval)
                    continue
            result.outcome, result.checks = self._verify(policy.assertions, status, body, vault,
                public_enums=report.task_mode == "model_designed"
                    or self.config.business_scenario == "web_contract_v2")
            result.reason = "POLICY_EVALUATED"
            if policy.negative:
                result.negative_rejected_as_expected = result.outcome == Outcome.PASS
            if is_login and result.outcome == Outcome.PASS:
                vault.capture(step.role, body)
                return {}
            return body
        raise ExecutionLimit("POLL_EXHAUSTED")

    def _verify(
        self, policy: AssertionPolicy, status: int, body: Any, vault: CredentialVault,
        *, public_enums: bool = False,
    ) -> tuple[Outcome, list[CheckResult]]:
        outcome, checks = verify(policy, status, body, self.config.sensitive_fields,
                                 public_enums=public_enums)
        for check in checks:
            for field in ("expected", "actual"):
                if vault.contains_secret(getattr(check, field)):
                    setattr(check, field, "[REDACTED]")
        return outcome, checks

    async def _request(
        self, client: httpx.AsyncClient, method: str, url: str, kwargs: dict,
        retries: int, budget: dict, result: StepResult, report: RunReport, vault,
    ) -> tuple[int, Any]:
        for retry in range(retries + 1):
            if budget["requests"] >= budget.get("max_requests", self.config.max_requests):
                raise ExecutionLimit("REQUEST_LIMIT")
            delay = self.config.min_request_interval - (time.monotonic() - budget["last_request"])
            if delay > 0:
                await asyncio.sleep(delay)
            # Prevent cookies acquired under one role leaking into a later role.
            client.cookies.clear()
            request = client.build_request(method, url, **kwargs)
            request_body = await request.aread()
            if len(request_body) > self.config.max_body_bytes:
                raise ExecutionLimit("REQUEST_BODY_LIMIT")
            budget["requests"] += 1
            if isinstance(result, InvestigationResult):
                result.requests_used = len(result.attempts) + 1
                if report.feedback is not None:
                    report.feedback.requests_used = budget["requests"]
            budget["last_request"] = time.monotonic()
            evidence = AttemptEvidence(attempt=len(result.attempts) + 1, elapsed_ms=0.0)
            evidence.error_code = "ATTEMPT_OUTCOME_UNKNOWN"
            result.attempts.append(evidence)
            if self.step_journal:
                cached = self.step_journal.attempt(result, evidence, request, kwargs, vault)
                if cached is not None:
                    result.attempts[-1], body = cached
                    return cached[0].status_code, body
            self.store.save(report)
            started = time.perf_counter()
            try:
                response = await client.send(request, stream=True)
                try:
                    evidence.status_code = response.status_code
                    if response.status_code == 429:
                        evidence.retry_after_seconds = retry_after_seconds(
                            response.headers.get("retry-after", "").strip())
                    chunks = bytearray()
                    async for chunk in response.aiter_bytes(chunk_size=65536):
                        chunks.extend(chunk)
                        if len(chunks) > self.config.max_body_bytes:
                            raise ExecutionLimit("RESPONSE_BODY_LIMIT")
                    evidence.response_bytes = len(chunks)
                    evidence.response_sha256 = hashlib.sha256(chunks).hexdigest()
                    if response.headers.get("content-type", "").split(";", 1)[0].strip().lower() \
                            == "text/csv":
                        from agenttest.response_content import csv_table

                        body = csv_table(bytes(chunks))
                        evidence.response_projection = ("CSV_TABLE_V1" if body is not None
                                                        else "CSV_INVALID")
                    else:
                        try:
                            body = json.loads(chunks)
                        except (ValueError, UnicodeError):
                            body = None
                    evidence.error_code = None
                    if self.step_journal:
                        evidence.elapsed_ms = round((time.perf_counter() - started) * 1000, 3)
                        self.step_journal.response(result, evidence, body, vault)
                    return response.status_code, body
                finally:
                    await response.aclose()
            except httpx.TransportError as exc:
                evidence.error_code = type(exc).__name__
                if self.step_journal and method not in {"GET", "HEAD", "OPTIONS"}:
                    raise StepRecoveryBlocked("DURABLE_WRITE_OUTCOME_REQUIRES_REVIEW") from None
                if retry == retries:
                    raise
            except ExecutionLimit as exc:
                evidence.error_code = str(exc)
                if self.step_journal and method not in {"GET", "HEAD", "OPTIONS"}:
                    raise StepRecoveryBlocked("DURABLE_WRITE_OUTCOME_REQUIRES_REVIEW") from None
                raise
            except BaseException:
                # Cancellation/process interruption leaves send outcome unknown, never retryable.
                evidence.error_code = "ATTEMPT_OUTCOME_UNKNOWN"
                raise
            finally:
                if not self.step_journal or evidence.error_code is not None:
                    evidence.elapsed_ms = round((time.perf_counter() - started) * 1000, 3)
                self.store.save(report)
        raise ExecutionLimit("RETRIES_EXHAUSTED")
