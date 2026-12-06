"""Strict, auditable completion: termination is not evidence and evidence is not completion."""

import pytest
from test_product_supervisor import lifecycle_project

from agenttest.policies import PolicyRegistry
from agenttest.task_completion import (
    FUNCTIONAL,
    INVESTIGATION,
    PRE_RELEASE,
    REGRESSION,
    classify_task,
    evaluate,
    public_view,
    subject_scope,
)

GOALS = {
    "帮我测一下包裹管理功能。": FUNCTIONAL,
    "删除功能刚改过，帮我回归一下。": REGRESSION,
    "这个服务准备上线了，帮我测一轮。": PRE_RELEASE,
    "包裹接口偶尔报错，帮我看看。": INVESTIGATION,
}

OPS = ("createParcel", "readParcel", "deleteParcel")


def project_with_absence():
    from dataclasses import replace

    project, _ = lifecycle_project()
    definitions = list(project.registry.definitions())
    read = next(policy for policy in definitions if policy.operation_id == "readParcel")
    absence = read.model_copy(update=dict(
        id="web_rule_7",
        assertions=read.assertions.model_copy(update=dict(
            status=read.assertions.status.model_copy(update=dict(codes=[404])),
            source="operator: after deleteParcel the same parcel must answer 404"))))
    return replace(project, registry=PolicyRegistry(definitions + [absence]))


def policy_of(project, operation_id):
    return next(policy.id for policy in project.registry.definitions()
                if policy.operation_id == operation_id and policy.negative is None)


def summary_for(project, *, outcome="PASS", measured=OPS, lifecycle=True, questions=(),
                group_status="DESIGNED", absence_satisfied=False, executed=OPS):
    steps = []
    for operation_id in measured:
        policy_id = policy_of(project, operation_id)
        failed = outcome == "ASSERTION_FAILED" and operation_id == "readParcel"
        checks = [dict(kind="status", selector="status",
                       expected=404 if failed else 201 if operation_id == "createParcel" else 200,
                       actual=200 if failed else 201 if operation_id == "createParcel" else 200,
                       passed=not failed)]
        steps.append(dict(operation_id=operation_id, policy_id=policy_id, executed=True,
                          outcome="ASSERTION_FAILED" if failed else "PASS", checks=checks))
    absence_rows = []
    if absence_satisfied:
        # The absence policy is an ordinary approved obligation: it needs its own measured
        # execution, not just a flag on the case.
        absence_rows = [dict(policy_id="web_rule_7", satisfied=True)]
        steps.append(dict(operation_id="readParcel", policy_id="web_rule_7", executed=True,
                          outcome="PASS",
                          checks=[dict(kind="status", selector="status", expected=404,
                                       actual=404, passed=True)]))
    case = dict(case_id="case_1", run_id="run_1", status="FINISHED", outcome=outcome,
                executed_operations=list(executed), executed_steps=len(steps),
                planned_steps=len(steps), http_requests=3, evidence=steps,
                absence_expectations=absence_rows,
                resource_lifecycle=([dict(create_step="step_1", status="CLEANED",
                                          cleanup_result="PASS")] if lifecycle else []))
    return dict(groups=[dict(id="group_1", primary=list(OPS), operations=list(OPS),
                             supported=True, status=group_status)],
                inventory=dict(total=len(OPS), operations=[
                    dict(operation_id=name, state="READY", reason="", next_step="")
                    for name in OPS]),
                cases=[case] if measured else [], design_records=[],
                questions=list(questions), not_covered=[])


def criterion(report, identifier):
    return next(row for row in report["criteria"] if row["id"] == identifier)


@pytest.mark.parametrize("text", [
    "检查 readParcel，随后核对发货通知是否送达",
    "检查 readParcel，确认访问审计记录保存七天",
    "检查 readParcel，再运行 sendDeliveryNotice",
    "发版前请完整验收整个项目，另外执行 sendDeliveryNotice",
])
def test_an_additional_original_clause_cannot_disappear_when_all_selected_checks_pass(text):
    project, _ = lifecycle_project()
    report = evaluate(project, summary_for(project), text, stop=dict(reason="ANSWER"))
    assert report["checks_passed"] is True
    assert report["complete"] is False
    assert report["subject"]["unresolved_sources"] == ["request_2"]
    assert "APPROVED_SUBJECT_RESOLVED" in report["unmet"]


def test_selected_prerelease_keeps_approved_negative_obligations():
    from types import SimpleNamespace

    from agenttest.task_completion import _scope_rows

    project = project_with_absence()
    policies = list(project.registry.definitions())
    negative = policies[0].model_copy(update=dict(id="negative", negative=object()))
    project = SimpleNamespace(contract=project.contract, target=project.target,
                              registry=SimpleNamespace(definitions=lambda: [*policies, negative]))
    summary = summary_for(project)
    summary["focus"] = {"mode": "selected"}
    release = _scope_rows(project, summary, {}, PRE_RELEASE)
    assert any(row["policy_id"] == "negative" for row in release["missing"])
    functional = _scope_rows(project, summary, {}, FUNCTIONAL)
    assert any(row["policy_id"] == "negative" for row in functional["excluded_negatives"])

    summary["focus"]["requested_checks"] = [
        dict(policy_id="negative", source_quote="验证已批准的非法输入")]
    functional = _scope_rows(project, summary, {}, FUNCTIONAL)
    assert any(row["policy_id"] == "negative" for row in functional["missing"])


@pytest.mark.parametrize("text,kind", GOALS.items())
def test_the_goal_text_decides_the_completion_kind(text, kind):
    classification = classify_task(text)
    assert classification["kind"] == kind
    assert classification["reason"] and classification["cues"]


def test_a_regression_subject_follows_approved_bindings_not_endpoint_counts():
    project, _ = lifecycle_project()
    subject = subject_scope(project, "删除功能刚改过，帮我回归一下。", REGRESSION)
    assert subject["resolved"] is True
    assert subject["operations"] == sorted(OPS)
    assert policy_of(project, "deleteParcel") in subject["policy_ids"]
    assert policy_of(project, "createParcel") in subject["policy_ids"]


def test_a_complete_functional_round_requires_every_obligation_and_a_real_lifecycle():
    project, _ = lifecycle_project()
    summary = summary_for(project)
    report = evaluate(project, summary, "帮我测一下包裹管理功能。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is True
    assert report["checks_passed"] is True
    assert report["unmet"] == []
    assert report["coverage"] == dict(obligations=3, measured=3, missing=0, blocked=0,
                                      operations=sorted(OPS),
                                      scopes=report["coverage"]["scopes"])
    # The four scopes are published separately; a full round covers all of them.
    assert report["coverage"]["scopes"]["selected"] == dict(measured=3, total=3, ratio=1.0)
    assert report["coverage"]["scopes"]["approved"]["ratio"] == 1.0
    assert report["scope_ledger"]["unexplained"] == []
    assert criterion(report, "APPROVED_SCOPE_COVERAGE")["status"] == "EXEMPT"
    assert criterion(report, "REQUESTED_SCOPE_SELECTED")["status"] == "MET"


def test_one_unexercised_obligation_keeps_the_task_incomplete():
    project, _ = lifecycle_project()
    summary = summary_for(project, measured=("createParcel", "readParcel"))
    report = evaluate(project, summary, "帮我测一下包裹管理功能。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is False
    assert report["flags"]["evidence_produced"] is True
    assert report["flags"]["obligations_covered"] is False
    assert "SCOPE_OBLIGATIONS_MEASURED" in report["unmet"]
    assert report["pending"] == [dict(item="obligation", detail=policy_of(project, "deleteParcel"),
                                      operation_id="deleteParcel")]


def test_a_measured_assertion_failure_is_complete_testing_and_a_reported_anomaly():
    project, _ = lifecycle_project()
    summary = summary_for(project, outcome="ASSERTION_FAILED")
    report = evaluate(project, summary, "帮我测一下包裹管理功能。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is True
    assert report["checks_passed"] is False
    assert report["flags"]["anomalies_found"] is True
    assert report["anomalies"]["confirmed"][0]["failed"][0]["kind"] == "status"
    assert criterion(report, "ANOMALIES_EVIDENCED")["status"] == "MET"
    assert public_view(report)["checks_passed"] is False


def test_no_executed_request_is_never_reported_as_a_business_defect():
    project, _ = lifecycle_project()
    summary = summary_for(project, measured=OPS, outcome="PASS")
    summary["cases"] = [dict(case_id="case_pre", run_id=None, status="NOT_EXECUTED",
                             outcome="TEST_INFRA_ERROR", executed_operations=[],
                             executed_steps=0, planned_steps=2, http_requests=0,
                             evidence=[], reason="PLAN_PREFLIGHT_REJECTED")]
    report = evaluate(project, summary, "帮我测一下包裹管理功能。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is False
    assert report["flags"]["evidence_produced"] is False
    assert report["anomalies"]["confirmed"] == []
    assert report["anomalies"]["unconfirmed"][0]["outcome"] == "TEST_INFRA_ERROR"
    assert "EVIDENCE_PRODUCED" in report["unmet"]


def test_regression_requires_the_delete_and_an_approved_absence_read():
    plain, _ = lifecycle_project()
    without_policy = evaluate(plain, summary_for(plain), "删除功能刚改过，帮我回归一下。",
                              stop=dict(reason="ANSWER"))
    assert without_policy["complete"] is True
    assert criterion(without_policy, "SUBJECT_DELETE_OBSERVED")["status"] == "MET"
    assert criterion(without_policy, "POST_DELETE_ABSENCE_VERIFIED")["status"] == "EXEMPT"

    project = project_with_absence()
    unverified = evaluate(project, summary_for(project), "删除功能刚改过，帮我回归一下。",
                          stop=dict(reason="ANSWER"))
    assert unverified["complete"] is False
    assert "POST_DELETE_ABSENCE_VERIFIED" in unverified["unmet"]

    verified = evaluate(project, summary_for(project, absence_satisfied=True),
                        "删除功能刚改过，帮我回归一下。", stop=dict(reason="ANSWER"))
    assert verified["complete"] is True
    assert criterion(verified, "POST_DELETE_ABSENCE_VERIFIED")["status"] == "MET"


def test_budget_exhaustion_terminates_the_agent_without_completing_the_task():
    project, _ = lifecycle_project()
    summary = summary_for(project, measured=("createParcel",))
    report = evaluate(project, summary, "帮我测一下包裹管理功能。",
                      stop=dict(reason="MODEL_CALL_LIMIT"))
    assert report["flags"]["agent_terminated"] is True
    assert report["flags"]["task_complete"] is False
    assert report["complete"] is False
    assert report["pending"]


def test_pre_release_needs_every_group_decided_and_no_open_question():
    project, _ = lifecycle_project()
    undecided = summary_for(project, group_status="PENDING")
    report = evaluate(project, undecided, "这个服务准备上线了，帮我测一轮。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is False
    assert "ALL_GROUPS_DECIDED" in report["unmet"]

    questioned = summary_for(project, questions=[dict(
        operation_id="readParcel", question="删除后应返回什么状态码？")])
    report = evaluate(project, questioned, "这个服务准备上线了，帮我测一轮。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is False
    assert "NO_OPEN_QUESTIONS" in report["unmet"]


def test_complete_release_scope_stays_at_project_approval_when_focus_narrows():
    project, _ = lifecycle_project()
    summary = summary_for(project, measured=("readParcel",), executed=("readParcel",))
    summary["groups"][0]["primary"] = ["readParcel"]
    text = "服务即将发布，请运行完整的上线前检查，把已确认正常行为和无效参数用例都测到。"
    report = evaluate(project, summary, text)
    coverage = report["scope_ledger"]["coverage"]
    assert coverage["requested"]["total"] == coverage["approved"]["total"]
    assert coverage["selected"]["total"] < coverage["requested"]["total"]
    assert "REQUESTED_SCOPE_SELECTED" in report["unmet"]
    assert "ALL_OBLIGATIONS_MEASURED" in report["unmet"]
    assert not subject_scope(project, "发布前仅检查 readParcel", PRE_RELEASE).get("whole_project")


def test_project_release_qualifiers_share_one_positive_planning_scope():
    from types import SimpleNamespace

    from agenttest.product_tasks import request_planning_ir, unresolved_ir_clauses
    from agenttest.request_requirements import request_atoms

    project, _ = lifecycle_project()
    text = "服务即将发布，请运行完整的上线前检查，把已确认正常行为和无效参数用例都测到。"
    atoms = request_atoms(text)
    selected = [("readParcel",), OPS, ("readParcel", "createParcel")]
    requirements = [dict(source_id=atom["source_id"], source_quote=atom["text"],
        disposition="required", actions=[dict(operation_id=op, role=None) for op in chosen])
        for atom, chosen in zip(atoms, selected, strict=True)]
    scope = SimpleNamespace(requirements=requirements, input_requirements=[],
        expectation_questions=[], mode="selected", operation_ids=list(OPS))
    ir = request_planning_ir(project, scope, atoms, text, autonomous=True)
    assert not ir.ambiguities
    assert not unresolved_ir_clauses(ir, requirements)
    assert set(ir.coverage["project_scope_clauses"]) == {
        atoms[0]["source_id"], atoms[2]["source_id"]}
    assert [item.operation_id for item in ir.instances] == list(OPS)


@pytest.mark.parametrize("scope_in_wire", [False, True])
def test_release_policy_qualifier_does_not_add_a_second_create(scope_in_wire):
    from types import SimpleNamespace

    from agenttest.product_tasks import request_planning_ir
    from agenttest.request_requirements import (
        decode_requirements,
        request_atoms,
        requirement_schema,
    )
    from agenttest.task_completion import project_variant_scope_sources

    project, _ = lifecycle_project()
    text = "发版前请完整验收整个项目，正常路径和非法入参都按已批准的规则执行。"
    for suffix in ("", "另外新建一个包裹。"):
        atoms = request_atoms(text + suffix)
        sources = project_variant_scope_sources(project, text + suffix, atoms)
        assert sources == ["request_2"]
        context = dict(user_task=text + suffix, request_atoms=atoms, approved_ids=list(OPS),
                       trusted_scope_clauses=[] if scope_in_wire else sources)
        wire = {atom["source_id"]: dict(disposition="required", before=[], same_resource=[],
                   actions=[dict(operation_id=op, role=None) for op in operations])
                for atom, operations in zip(atoms, [OPS] + [("createParcel",)] * (len(atoms) - 1),
                                            strict=True)
                if atom["source_id"] not in context["trusted_scope_clauses"]}
        assert set(wire) == set(requirement_schema(context)["required"])
        requirements = decode_requirements(wire, context)
        assert requirements[1].source_quote == atoms[1]["text"]
        if not scope_in_wire:
            assert requirements[1].disposition == "constraint"
            assert requirements[1].actions == []
        selection = SimpleNamespace(input_requirements=[], expectation_questions=[],
            mode="selected", operation_ids=list(OPS), requirements=requirements)
        ir = request_planning_ir(project, selection, atoms, text + suffix, autonomous=True)
        operations = [item.operation_id for item in ir.instances]
        assert operations.count("createParcel") == 1 + bool(suffix)
        assert ir.coverage["project_scope_clauses"] == ["request_2"]


def test_an_investigation_is_complete_when_the_subject_was_actually_probed():
    project, _ = lifecycle_project()
    summary = summary_for(project, measured=("readParcel",), executed=("readParcel",))
    report = evaluate(project, summary, "包裹接口偶尔报错，帮我看看。",
                      stop=dict(reason="ANSWER"))
    assert report["kind"] == INVESTIGATION
    assert report["complete"] is True
    assert criterion(report, "SUBJECT_REPRODUCED")["status"] == "MET"
    assert criterion(report, "OBSERVATIONS_RECORDED")["status"] == "MET"
    assert criterion(report, "INVESTIGATION_BOUNDARY")["status"] == "MET"
    boundary = criterion(report, "INVESTIGATION_BOUNDARY")["evidence"]
    assert boundary["probed"] == ["readParcel"]
    assert boundary["unprobed"] == ["createParcel", "deleteParcel"]
    assert boundary["out_of_scope"] == []
    assert report["checks_passed"] is True


def test_an_investigation_without_a_request_proves_nothing():
    project, _ = lifecycle_project()
    summary = summary_for(project, measured=(), executed=())
    report = evaluate(project, summary, "包裹接口偶尔报错，帮我看看。",
                      stop=dict(reason="ANSWER"))
    assert report["complete"] is False
    assert "SUBJECT_REPRODUCED" in report["unmet"]
    assert report["flags"]["evidence_produced"] is False


def test_same_resource_scope_does_not_require_every_approved_consumer():
    from dataclasses import replace

    project = project_with_absence()
    read = next(op for op in project.contract.operations if op.operation_id == "readParcel")
    patch = read.model_copy(update=dict(operation_id="patchRecord", method="PATCH"))
    put = read.model_copy(update=dict(operation_id="replaceRecord", method="PUT"))
    availability = read.model_copy(update=dict(operation_id="checkStatus", path="/status",
                                               summary="读取服务可用状态"))
    rule = next(rule for rule in project.registry.definitions()
                if rule.id == policy_of(project, "readParcel"))
    operations = [patch, put, availability]
    project = replace(project,
        contract=project.contract.model_copy(update=dict(
            operations=[*project.contract.operations, *operations])),
        target=project.target.model_copy(update=dict(
            allowed_operations=[*project.target.allowed_operations,
                                *(op.operation_id for op in operations)])),
        registry=PolicyRegistry([*project.registry.definitions(),
            *(rule.model_copy(update=dict(id=f"rule_{op.operation_id}",
                operation_id=op.operation_id,
                binding_rules=rule.binding_rules if op != availability else []))
              for op in operations)]))
    text = "新建、查询、修改并删除包裹，必须核对同一条包裹记录的状态。"
    subject = subject_scope(project, text, FUNCTIONAL)
    assert set(subject["operations"]) == {*OPS, "patchRecord"}
    named = subject_scope(project, text + "执行 replaceRecord。", FUNCTIONAL)
    assert "replaceRecord" in named["operations"]

    summary = summary_for(project, absence_satisfied=True)
    # Dropping a required modification blocks completion even when the selected lifecycle passes.
    report = evaluate(project, summary, text)
    assert "REQUESTED_SCOPE_SELECTED" in report["unmet"]
    assert "REQUESTED_SCOPE_MEASURED" in report["unmet"]


@pytest.mark.parametrize("presence", ["optional", "explicit", "prerequisite"])
def test_delete_readback_counts_the_required_phase_of_the_read(presence):
    from dataclasses import replace

    from agenttest.product_obligations import supervision_facts
    from agenttest.safety import ResourceLifecycle

    project = project_with_absence()
    project = replace(project, target=project.target.model_copy(update={
        "resource_lifecycles": [ResourceLifecycle(
            create_operation="createParcel", delete_operation="deleteParcel",
            id_selector="$.id", path_parameter="parcelId",
            fresh_resource_basis="The isolated fixture assigns a fresh identifier.")]}))
    read = policy_of(project, "readParcel")
    text = "创建测试包裹，删除它，随后回读同一包裹并确认已不存在。"
    if presence == "explicit":
        text = "创建测试包裹，查询它确认存在，删除它，随后回读同一包裹。"
    if presence == "prerequisite":
        project = replace(project, registry=PolicyRegistry([
            policy.model_copy(update={"prerequisite_policy_ids": [read]})
            if policy.operation_id == "deleteParcel" else policy
            for policy in project.registry.definitions()]))
    summary = summary_for(project, measured=("createParcel", "deleteParcel"),
                          absence_satisfied=True)
    summary["focus"] = {"mode": "selected"}
    report = evaluate(project, summary, text, stop={"reason": "ANSWER"})
    requested = report["scope_ledger"]["coverage"]["requested"]
    assert requested["measured"] == 3
    assert report["scope_ledger"]["coverage"]["approved"]["total"] == 4
    assert requested["total"] == (3 if presence == "optional" else 4)
    assert report["complete"] is (presence == "optional")
    facts = supervision_facts(project=project, summary=summary, text=text,
                              remaining={}, allow_negatives=False)
    assert (read in {row["policy_id"] for row in facts["open_obligations"]}) is (
        presence != "optional")
    if presence == "optional":
        unverified = summary_for(project, measured=("createParcel", "deleteParcel"))
        unverified["focus"] = {"mode": "selected"}
        assert "REQUESTED_SCOPE_MEASURED" in evaluate(project, unverified, text)["unmet"]
    else:
        measured = summary_for(project, absence_satisfied=True)
        measured["focus"] = {"mode": "selected"}
        assert evaluate(project, measured, text)["complete"]


def test_investigation_of_a_qualified_subject_excludes_unrelated_reads():
    from types import SimpleNamespace

    project = SimpleNamespace(
        contract=SimpleNamespace(operations=[SimpleNamespace(
            operation_id=name, summary=label, method="GET", path=f"/{name}")
            for name, label in (("alarm", "读取告警状态"), ("section", "读取工作台分区"))]),
        registry=SimpleNamespace(definitions=lambda: []),
        target=SimpleNamespace(allowed_operations=["alarm", "section"]))
    text = "工作台的告警检查异常，请复现一次，保留返回状态。"
    assert subject_scope(project, text, INVESTIGATION)["operations"] == ["alarm"]
    assert subject_scope(project, text + "核对 GET /section。", INVESTIGATION)[
        "operations"] == ["alarm", "section"]


def test_an_executed_create_without_a_cleanup_receipt_is_pending_cleanup():
    """Ten pre-release parcels leaked while completion reported "created 2, pending 0"."""
    project, _ = lifecycle_project()
    summary = summary_for(project, lifecycle=False)
    summary["cases"][0]["evidence"][0].update(
        method="POST", request=dict(method="POST", path="/parcels"))
    report = evaluate(project, summary, "帮我测一下包裹管理功能。", stop=dict(reason="ANSWER"))
    row = criterion(report, "RESOURCES_RESOLVED")
    assert row["status"] == "UNMET"
    assert row["evidence"]["created"] == 1
    assert row["evidence"]["pending"] == 1
    assert row["evidence"]["lifecycle"] == 0
    assert row["evidence"]["unproven"] == 0
    # An executed write without a receipt is booked as a possibly created resource.
    assert row["evidence"]["states"]["CLEANUP_UNPROVEN"] == 1
    assert "待清理/清理未证明 1 个" in row["detail"]
    assert report["complete"] is False
    assert any(item["item"] == "resource" for item in report["pending"])
