"""G2 frozen scope and same-resource evidence positions for two independent contracts."""

import json

import httpx
import pytest

from agenttest.contracts import load_openapi
from agenttest.diagnostics import ValidationFailure
from agenttest.dsl import ArgumentBinding, Scenario
from agenttest.executor import Executor
from agenttest.generic_intake import GenericSetup, build_generic_project
from agenttest.lifecycle import lifecycle_plan
from agenttest.planning_ir import build_planning_ir
from agenttest.product_design import design_groups
from agenttest.product_focus import FocusSelection
from agenttest.product_preconditions import precondition_report
from agenttest.report import Outcome, ReportStore
from agenttest.request_requirements import (
    RequestRequirement,
    request_atoms,
    validate_requirement_links,
)
from agenttest.task_completion import FUNCTIONAL, PRE_RELEASE, evaluate, subject_scope
from agenttest.write_effects import (
    CLEANUP_UNPROVEN,
    CREATED_AND_CLEANED,
    CREATED_CLEANUP_FAILED,
    WRITE_OUTCOME_UNKNOWN,
)


@pytest.fixture(params=["devices", "reservations"])
def lab(request):
    if request.param == "devices":
        return dict(
            version="3.0.3",
            title="Device inventory",
            parent="site",
            child="sensor",
            root="/sites/{site}/sensors",
            read="/inventory/{sensor}",
            delete="/sensors/{sensor}",
            names=("bootInfo", "edgeStatus", "installSensor", "viewSensor", "removeSensor"),
            terms=("设备版本", "device version", "设备状态"),
            roles=("owner", "observer"),
            selector="$.id",
            code=404,
            parent_id="site-a",
        )
    return dict(
        version="3.1.0",
        title="预约系统",
        parent="team",
        child="booking",
        root="/teams/{team}/bookings",
        read="/views/{booking}",
        delete="/bookings/{booking}",
        names=("releases", "availability", "bookSlot", "viewBooking", "cancelBooking"),
        terms=("预约版本", "booking version", "预约状态"),
        roles=("operator", "reviewer"),
        selector="$.record.key",
        code=410,
        parent_id="team-b",
    )


def fixture_project(lab, *, semantics="soft_delete", shared=False):
    info, state, create, read, delete = lab["names"]
    first, english, second = lab["terms"]
    owner, outsider = lab["roles"]

    def contract_operation(name, *statuses, parameter=None, public=False):
        data = dict(
            operationId=name,
            summary=f"{lab['title']} {name}",
            responses={str(code): dict(description="Documented") for code in statuses},
        )
        if parameter:
            data["parameters"] = [
                {"name": parameter, "in": "path", "required": True, "schema": {"type": "string"}}
            ]
        if not public:
            data["security"] = [{"bearer": []}]
        return data

    def item(index, op, code, **extra):
        return dict(operation_id=op, alias=f"approved operation {index}", statuses=[code], **extra)

    document = dict(
        openapi=lab["version"],
        info=dict(title=lab["title"], version="1"),
        paths={
            "/release": {"get": contract_operation(info, 200, public=True)},
            "/health": {"get": contract_operation(state, 200, 403)},
            lab["root"]: {"post": contract_operation(create, 201, parameter=lab["parent"])},
            lab["read"]: {
                "get": contract_operation(read, 200, lab["code"], parameter=lab["child"])
            },
            lab["delete"]: {"delete": contract_operation(delete, 204, parameter=lab["child"])},
            "/unsanctioned": {"get": contract_operation("unapproved", 200, public=True)},
        },
        components=dict(securitySchemes=dict(bearer=dict(type="http", scheme="bearer"))),
    )
    by_creation = dict(
        location="path_parameters",
        name=lab["child"],
        source_operation=create,
        selector=lab["selector"],
    )
    setup = GenericSetup.model_validate(
        dict(
            base_url="http://127.0.0.1:18154",
            isolated_confirmed=True,
            allow_mutations=True,
            assisted=True,
            approve_negative_tests=True,
            roles=[
                dict(alias=x, bearer_env=f"AGENTTEST_TARGET_G2_{x.upper()}") for x in lab["roles"]
            ],
            operations=[
                item(1, info, 200, scope_aliases=[first, english]),
                item(
                    2,
                    state,
                    200,
                    scope_aliases=[second, first] if shared else [second],
                    role=owner,
                    access_checks=[
                        dict(
                            role=outsider, statuses=[403], rule="The second role cannot read status"
                        )
                    ],
                ),
                item(
                    3,
                    create,
                    201,
                    role=owner,
                    arguments=[
                        dict(location="path_parameters", name=lab["parent"], value=lab["parent_id"])
                    ],
                ),
                item(
                    4,
                    read,
                    200,
                    role=owner,
                    arguments=[by_creation],
                    expectations=[
                        dict(statuses=[lab["code"]], rule="Approved absence after deletion")
                    ],
                ),
                item(5, delete, 204, role=owner, arguments=[by_creation],
                     scope_aliases=["删除这条条目"]),
            ],
            resource_lifecycles=[
                dict(
                    create_operation=create,
                    delete_operation=delete,
                    id_selector=lab["selector"],
                    path_parameter=lab["child"],
                    read_operation=read,
                    deletion_semantics=semantics,
                    fresh_resource_basis="Isolated creation returns a fresh ID.",
                )
            ],
        )
    )
    raw = json.dumps(document, ensure_ascii=False)
    env = {f"AGENTTEST_TARGET_G2_{x.upper()}": f"g2-fixture-{x}" for x in lab["roles"]}
    project = build_generic_project("g2", raw, load_openapi(raw), setup, (), env)
    return project, env


def scenario_for(lab, project):
    _, _, create, read, delete = lab["names"]
    role = lab["roles"][0]

    def step(key, op, code, binding):
        policy = next(
            p.id
            for p in project.registry.definitions()
            if p.operation_id == op and p.assertions.status.codes == [code]
        )
        return dict(id=key, operation_id=op, role=role, policy_id=policy, path_parameters=binding)

    owned = {lab["child"]: dict(from_step="created", select=lab["selector"])}
    return Scenario.model_validate(
        dict(
            name="approved lifecycle",
            steps=[
                step("created", create, 201, {lab["parent"]: dict(value=lab["parent_id"])}),
                step("present", read, 200, owned),
                step("removed", delete, 204, owned),
                step("gone", read, lab["code"], owned),
            ],
        )
    )


def focused(project, operations, measured=()):
    return dict(
        focus=dict(mode="selected", operation_ids=list(operations)),
        groups=design_groups(project, operation_ids=operations),
        inventory=dict(
            operations=[
                dict(operation_id=o, state="READY") for o in project.target.allowed_operations
            ]
        ),
        cases=[
            dict(
                status="FINISHED",
                outcome="PASS",
                http_requests=len(measured),
                executed_operations=list(operations),
                evidence=[
                    dict(
                        policy_id=p,
                        operation_id=o,
                        executed=True,
                        outcome="PASS",
                        checks=[dict(passed=True)],
                    )
                    for o, p in measured
                ],
            )
        ]
        if measured
        else [],
    )


def test_bilingual_subject_and_independent_missing_obligations(lab):
    project, _ = fixture_project(lab)
    version, state, *_ = lab["names"]
    info = next(p.id for p in project.registry.definitions() if p.operation_id == version)
    outsider = next(
        p.id
        for p in project.registry.definitions()
        if p.operation_id == state and p.roles == [lab["roles"][1]]
    )
    one = focused(project, [version], [(version, info)])
    for name in lab["terms"][:2]:
        result = evaluate(project, one, f"检查{name}")
        assert result["subject"]["operations"] == [version]
        assert result["complete"]
    two = evaluate(project, one, f"检查{lab['terms'][0]}，检查{lab['terms'][2]}")
    assert not two["complete"] and outsider in one["scope_ledger"]["requested"]["missing_selection"]
    permission = focused(project, [state], [(state, outsider)])
    result = evaluate(project, permission, f"检查{lab['terms'][2]}")
    assert not result["complete"]
    assert result["scope_ledger"]["coverage"]["requested"]["total"] == 2
    partial = evaluate(project, one, f"检查{lab['terms'][0]}，然后检查另一个接口")
    assert "APPROVED_SUBJECT_RESOLVED" in partial["unmet"]
    subject = subject_scope(project, f"完整上线前检查，验证{lab['terms'][0]}", PRE_RELEASE)
    assert subject["whole_project"] and state in subject["operations"]


def test_ambiguous_and_unapproved_operations_do_not_narrow(lab):
    project, _ = fixture_project(lab, shared=True)
    assert not subject_scope(project, f"检查{lab['terms'][0]}", FUNCTIONAL)["resolved"]
    witness = subject_scope(project, f"检查{lab['terms'][1]}，再检查unapproved", FUNCTIONAL)
    assert not witness["resolved"] and witness["unresolved_sources"]


def test_approved_source_rejects_focus_omission_and_unrelated_addition(lab):
    from agenttest.task_completion import approved_scope_sources

    project, _ = fixture_project(lab)
    version, state, *_ = lab["names"]
    text = f"检查{lab['terms'][0]}"
    atoms = request_atoms(text)
    context = dict(
        user_task=text,
        request_atoms=atoms,
        approved_ids=[version, state],
        approved_scope_sources=approved_scope_sources(project, atoms),
        closed_approved_scope=True,
    )
    for ids, code in [
        ([state], "FOCUS_APPROVED_SUBJECT_OMITTED"),
        ([version, state], "FOCUS_APPROVED_SUBJECT_CHANGED"),
    ]:
        selection = FocusSelection(mode="selected", operation_ids=ids, interpretation="fixture",
                                   question=None, pending_questions=[], not_covered=[])
        requirement = RequestRequirement.model_validate(
            dict(
                source_id=atoms[0]["source_id"],
                source_quote=text,
                disposition="required",
                before=[],
                same_resource=[],
                actions=[dict(operation_id=operation, role=None) for operation in ids],
            )
        )
        with pytest.raises(ValidationFailure, match=code):
            validate_requirement_links([requirement], context, selection)


@pytest.mark.parametrize("variant", ["normal", "false_delete", "unknown", "physical"])
@pytest.mark.asyncio
async def test_cross_path_cleanup_requires_actual_readback(tmp_path, lab, variant):
    project, environ = fixture_project(
        lab, semantics="physical_delete" if variant == "physical" else "soft_delete"
    )
    scenario = scenario_for(lab, project)
    paths = []

    def target(request):
        paths.append((request.method, request.url.path))
        assert request.headers["authorization"] == f"Bearer g2-fixture-{lab['roles'][0]}"
        if request.method == "POST":
            return httpx.Response(
                201,
                json=({"id": "new"} if lab["selector"] == "$.id" else {"record": {"key": "new"}}),
            )
        if request.method == "DELETE":
            if variant == "unknown":
                raise httpx.ReadTimeout("lost acknowledgement")
            return httpx.Response(204)
        return httpx.Response(
            200 if len(paths) == 2 or variant == "false_delete" else lab["code"], json={}
        )

    executor = Executor(
        project.target,
        project.contract,
        ReportStore(tmp_path),
        httpx.MockTransport(target),
        environ,
        project.registry,
    )
    report = await executor.run(scenario)
    (receipt,) = report.resource_lifecycle
    assert receipt["owner_run_id"] == report.run_id
    assert receipt["resource_id"] == "new"
    assert paths == [
        ("POST", lab["root"].replace("{" + lab["parent"] + "}", lab["parent_id"])),
        ("GET", lab["read"].replace("{" + lab["child"] + "}", "new")),
        ("DELETE", lab["delete"].replace("{" + lab["child"] + "}", "new")),
        *(
            []
            if variant == "unknown"
            else [("GET", lab["read"].replace("{" + lab["child"] + "}", "new"))]
        ),
    ]
    assertions = {
        "normal": (Outcome.PASS, "CLEANED", "NOT_VISIBLE", CREATED_AND_CLEANED),
        "false_delete": (
            Outcome.ASSERTION_FAILED,
            "CLEANUP_PENDING",
            "STILL_VISIBLE",
            CREATED_CLEANUP_FAILED,
        ),
        "physical": (Outcome.PASS, "DELETE_ACKNOWLEDGED", "NOT_VISIBLE", CLEANUP_UNPROVEN),
        "unknown": (Outcome.TEST_INFRA_ERROR, "CLEANUP_OUTCOME_UNKNOWN", None, CLEANUP_UNPROVEN),
    }
    outcome, state, observation, write_effect = assertions[variant]
    assert (report.outcome, receipt["status"], receipt.get("cleanup_observation")) == (
        outcome,
        state,
        observation,
    )
    assert receipt["absence_step"] == "gone"
    from agenttest.write_effects import for_case

    by_step = {step.id: step for step in scenario.steps}
    evidence = [
        dict(
            step_id=s.step_id,
            method=s.method,
            operation_id=s.operation_id,
            policy_id=by_step[s.step_id].policy_id,
            executed=bool(s.attempts),
            request=s.request_evidence,
            attempt=s.attempts[-1].model_dump(mode="json") if s.attempts else None,
            outcome=s.outcome.value,
            checks=[c.model_dump() for c in s.checks],
        )
        for s in report.steps
    ]
    effects = for_case(
        dict(
            evidence=evidence,
            resource_lifecycle=report.resource_lifecycle,
            absence_expectations=precondition_report(project, scenario)["rows"],
        ),
        {p.id: p for p in project.registry.definitions()},
    )
    assert effects[0]["status"] == write_effect
    if variant == "unknown":
        assert effects[1]["status"] == WRITE_OUTCOME_UNKNOWN
        assert effects[1]["replay_allowed"] is False

    _, _, create, read, delete = lab["names"]
    task = f"创建条目，读取这条条目，删除这条条目，再读取这条条目应返回 HTTP {lab['code']}"
    summary = focused(project, [create, read, delete])
    summary["cases"] = [dict(
        status="FINISHED", outcome=report.outcome.value, http_requests=len(paths),
        executed_operations=[step["operation_id"] for step in evidence if step["executed"]],
        evidence=evidence, resource_lifecycle=report.resource_lifecycle,
        absence_expectations=precondition_report(project, scenario)["rows"],
    )]
    completion = evaluate(project, summary, task)
    assert "APPROVED_SUBJECT_RESOLVED" not in completion["unmet"]
    assert completion["complete"] is (variant == "normal"), completion["unmet"]


def test_lifecycle_subject_needs_same_reference_and_unambiguous_approval(lab):
    project, _ = fixture_project(lab)
    _, _, create, read, delete = lab["names"]
    task = f"创建条目，读取这条条目，删除这条条目，再读取这条条目应返回 HTTP {lab['code']}"
    sources = subject_scope(project, task, FUNCTIONAL)["source_operations"]
    assert [row["operations"] for row in sources.values()].count([read]) == 2
    assert [sources[atom["source_id"]]["operations"] for atom in request_atoms(task)] == [
        [create], [read], [delete], [read],
    ]
    other = 410 if lab["code"] == 404 else 404
    for changed in (
        task.replace("读取这条", "读取另一条", 1),
        task.replace(f"HTTP {lab['code']}", f"HTTP {other}"),
        task + "，另查一个接口",
    ):
        assert subject_scope(project, changed, FUNCTIONAL)["unresolved_sources"]
    project.target.allowed_operations.remove(read)
    assert subject_scope(project, task, FUNCTIONAL)["unresolved_sources"]


@pytest.mark.parametrize(
    "variant", ["resource", "selector", "identity", "missing", "path", "order", "auth"]
)
def test_cross_path_approval_controls(lab, variant):
    project, _ = fixture_project(lab)
    plan = scenario_for(lab, project)
    gone = plan.steps[-1]
    if variant == "resource":
        gone.path_parameters[lab["child"]] = ArgumentBinding(value="other")
    elif variant == "selector":
        gone.path_parameters[lab["child"]].select = "$.other"
    elif variant == "identity":
        gone.role = lab["roles"][1]
    elif variant == "missing":
        plan.steps.pop()
    elif variant == "path":
        project.target.resource_lifecycles[0].read_operation = "unapproved"
    elif variant == "auth":
        next(op for op in project.contract.operations
             if op.operation_id == gone.operation_id).security.clear()
    else:
        plan.steps[-2:] = [gone, plan.steps[-2]]
    with pytest.raises(ValueError, match="LIFECYCLE_"):
        lifecycle_plan(project.contract, project.target, plan, project.registry)


def test_explicit_cross_path_absence_is_the_single_readback(lab):
    project, _ = fixture_project(lab)
    _, _, create, read, delete = lab["names"]
    owner, _ = lab["roles"]
    task = f"创建条目，读取这条条目，删除这条条目，再读取这条条目应返回 HTTP {lab['code']}"
    atoms = request_atoms(task)
    requirements = [dict(source_id=atom["source_id"], source_quote=atom["text"],
                         disposition="required", actions=[dict(operation_id=operation, role=owner)],
                         same_resource=([dict(producer=create, consumer=operation)]
                                        if operation != create else []))
                    for atom, operation in zip(atoms, (create, read, delete, read), strict=True)]
    ir = build_planning_ir(requirements, atoms,
        operations=[dict(id=op.operation_id, path=op.path, method=op.method)
                    for op in project.contract.operations],
        policies=[policy.model_dump() for policy in project.registry.definitions()],
        target_lifecycles=[rule.model_dump() for rule in project.target.resource_lifecycles],
        read_operations={read})
    assert not ir.ambiguities
    ordered_operations = [ir.instance(identity).operation_id for identity in ir.order]
    assert ordered_operations == [create, read, delete, read]
    absence, = [item for item in ir.instances if item.phase == "VERIFY_ABSENT"]
    assert absence.source_id == atoms[-1]["source_id"]
    assert [assertion.statuses for assertion in absence.assertions] == [[lab["code"]]]
    binding, = absence.arguments
    assert (binding.from_instance, binding.select) == (ir.order[0], lab["selector"])
