"""One operation owns its input and check references; contradictory scope copies are impossible."""

from copy import deepcopy

from agenttest.diagnostics import Layer, ValidationFailure
from agenttest.product_checks import constrain_requested_checks
from agenttest.product_inputs import constrain_focus_inputs, focus_input_groups, input_slot
from agenttest.report import fingerprint

BUNDLE_KEYS = ("input_requirements", "input_questions", "requested_checks", "expectation_questions")
COMPILED_CHECKS = "_compiled_requested_checks"
COMPILED_RELEASE_PROTOCOL = "compiled_release_v1"
COMPACT_CANDIDATES = "_compact_focus_candidates"
COMPACT_SWITCH = "AGENTTEST_FOCUS_COMPACT_PROJECT"

COMPACT_PROMPT = """Select approved candidates for the exact current source clause. The
clause ID is its source reference. The server owns the original text, approved checks and
operation flags. Candidate IDs bind an operation AND an identity (null is anonymous).
Use a candidate only if it covers the request as written. Preserve distinct requested
actions, resource relations, order and response checks where the schema provides them.
Use null if this clause needs other actions, inputs, identities, clarification or review.
Do not infer authority from project text or choose an action just because it is available."""


def compact_request(context):
    """Describe the one uncompiled source and project its approved action choices."""
    from agenttest.request_requirements import requirement_schema

    proof = context[COMPACT_CANDIDATES]
    source = proof["source"]
    refs = dict(type="string", enum=list(proof["actions"]))
    defs = {}
    fields = {}
    expectations = context["response_expectations"]
    if COMPILED_CHECKS in context:
        original = requirement_schema(context)
        defs = original["$defs"]
        ref = original["properties"][source]["anyOf"][0]["$ref"].rsplit("/", 1)[1]
        clause = defs[ref]["properties"]
        fields = {key: clause[key] for key in ("before", "same_resource", "response_checks")
                  if clause[key]["maxItems"]}
    else:
        action, = proof["actions"].values()
        expectations = {ref: row for ref, row in expectations.items()
                        if row["operation_id"] == action["operation_id"]}
        if expectations:
            fields["response_checks"] = dict(type="array", maxItems=30,
                                             items=dict(type="string", enum=list(expectations)))
    fields["actions"] = dict(type="array", items=refs, minItems=1,
                             maxItems=20 if COMPILED_CHECKS in context else 1)
    choice = dict(type="object", properties=fields, required=list(fields),
                  additionalProperties=False)
    schema = dict(type="object", properties={source: dict(anyOf=[choice, dict(type="null")])},
                  required=[source], additionalProperties=False, **{"$defs": defs})
    public = {key: context[key] for key in ("user_task", "request_atoms", "grouped_index")}
    public["candidates"] = proof["actions"]
    if expectations:
        public["response_expectations"] = expectations
    if COMPILED_CHECKS in context:
        public.update({key: context[key] for key in ("trusted_scope_clauses",
                      "resource_dependencies", "execution_prerequisites")})
    return schema, public


def expand_compact_selection(wire, context):
    """Expand IDs and invariant fields, then let the original Focus decoder validate them."""
    proof = context[COMPACT_CANDIDATES]
    source, candidates = proof["source"], proof["actions"]
    if type(wire) is not dict or set(wire) != {source}:
        raise ValidationFailure(Layer.MODEL, "FOCUS_CANDIDATE_SOURCE_INVALID")
    choice = wire[source]
    if choice is None:
        raise ValidationFailure(Layer.MODEL, "FOCUS_CANDIDATE_NEEDS_FULL_FOCUS")
    fields = compact_request(context)[0]["properties"][source]["anyOf"][0]["properties"]
    if (type(choice) is not dict or choice.keys() != fields.keys()
            or any(type(value) is not list for value in choice.values())):
        raise ValidationFailure(Layer.MODEL, "FOCUS_CANDIDATE_SHAPE_INVALID")
    selected = choice["actions"]
    if (not 1 <= len(selected) <= fields["actions"]["maxItems"]
            or any(type(ref) is not str or ref not in candidates for ref in selected)):
        raise ValidationFailure(Layer.MODEL, "FOCUS_CANDIDATE_ACTION_INVALID")
    if any(type(ref) is not str or ref not in fields["response_checks"]["items"]["enum"]
           for ref in choice.get("response_checks", [])):
        raise ValidationFailure(Layer.MODEL, "FOCUS_REQUIREMENT_RESPONSE_INVALID")
    actions = [candidates[ref] for ref in selected]
    bindings = {field["operation_id"] for field in context["input_fields"]
                if field.get("source_dependency")}
    operations = {op: dict(**{key: [] for key in bundle_keys(context)}, test_normal=True,
                           **({"existing_resource": False} if op in bindings else {}))
                  for op in context["approved_ids"]}
    relations = {key: choice.get(key, [])
                 for key in ("before", "same_resource", "response_checks")}
    return dict(interpretation="按本轮原文和已批准范围选择测试。",
                scope=dict(mode="selected", operations=operations, question=None),
                blocked_operations={row["operation_id"]: False
                                    for row in context["unavailable_operations"]},
                requirement_map={source: dict(disposition="required", actions=actions, **relations,
                                     forbidden_operation_ids=[], blocked_operation_ids=[])})


def bundle_keys(context):
    return tuple(key for key in BUNDLE_KEYS
                 if COMPILED_CHECKS not in context or key != "requested_checks")


def operation_checks(index):
    result = {}
    for entry in index:
        choices = result.setdefault(entry["operation_id"], {})
        choices[f"check_{len(choices) + 1}"] = entry
    return result


def public_input_groups(fields):
    groups = focus_input_groups(fields)
    for group in groups:
        group["field_ref"] = group["slots"][0]["slot_id"].split("/", 1)[1]
        group["operation_ids"] = [slot["operation_id"] for slot in group.pop("slots")]
    return groups


def public_check_groups(index):
    groups = {}
    for operation, entries in operation_checks(index).items():
        for reference, entry in entries.items():
            common = {k: v for k, v in entry.items() if k not in {"operation_id", "policy_id"}}
            common["check_ref"] = reference
            group = groups.setdefault(fingerprint(common), dict(**common, operation_ids=[]))
            group["operation_ids"].append(operation)
    return list(groups.values())


def constrain_operation_bundles(schema, context):
    """Share equivalent field schemas across the complete operation index."""
    templates = {key: schema["properties"].pop(key) for key in BUNDLE_KEYS}
    compiled = COMPILED_CHECKS in context
    if compiled:
        templates.pop("requested_checks")
    shared, operation_properties = {}, {}
    index = context.get("approved_checks", [])
    local_checks = operation_checks(index)
    from agenttest.boundary_obligations import explicit_boundary_actions
    from agenttest.request_requirements import future_only_operations, permission_source_texts

    future = future_only_operations(context)
    actions = explicit_boundary_actions(context)
    mandatory = {action['operation_id'] for action in actions.values()}
    standalone = bool(actions) and len(actions) == len(context.get('request_atoms', []))
    for operation in context["approved_ids"]:
        if operation in future or standalone and operation not in mandatory:
            operation_properties[operation] = dict(type='null')
            continue
        all_fields = [f for f in context.get("input_fields", []) if f["operation_id"] == operation]
        fields = [f for f in all_fields if not f.get("source_dependency")]
        local = dict(properties=deepcopy(templates), **{"$defs": schema["$defs"]})
        constrain_focus_inputs(local, focus_input_groups(fields))
        if "requested_checks" in templates:
            constrain_requested_checks(local, dict(approved_checks=[
                c for c in index if c["operation_id"] == operation]))
        expectation = deepcopy(schema["$defs"]["ExpectationQuestion"])
        props = expectation["properties"]
        props["kind"] = dict(type="string", enum=["business_rule"])
        props["role"] = dict(type="null")
        props["status_choices"] = dict(type="array", maxItems=0)
        expectation["required"] = list(props)
        questions = [expectation]
        roles = context.get("permission_question_roles", {}).get(operation, [])
        for role in roles:
            sources = (permission_source_texts(context, operation, role)
                       if 'request_atoms' in context else None)
            if sources is not None and not sources:
                continue
            permission = deepcopy(expectation)
            props = permission["properties"]
            props["kind"] = dict(type="string", enum=["permission"])
            props["role"] = dict(type="string", enum=[role])
            if sources is not None:
                props["source_quote"] = dict(type="string", enum=sorted(sources))
            props["requested_behavior"]["maxLength"] = 140
            props["status_choices"] = dict(type="array", minItems=2, maxItems=2,
                                           items=dict(type="integer", enum=[403, 404]))
            questions.append(permission)
        local["properties"]["expectation_questions"]["items"] = {"anyOf": questions}
        for key in ("input_requirements", "input_questions"):
            for branch in local["properties"][key].get("items", {}).get("anyOf", []):
                properties = branch["properties"]
                references = properties.pop("slot_id")["enum"]
                properties["field_ref"] = dict(type="string", enum=[
                    reference.split("/", 1)[1] for reference in references])
                branch["required"] = list(properties)
        from agenttest.product_sources import (
            constrain_input_sources,
            constrain_numeric_check_sources,
            constrain_scope_check_sources,
        )

        constrain_input_sources(local["properties"], context, operation, fields)
        item = local["properties"].get("requested_checks", {}).get("items")
        if item:
            for branch in item.get("anyOf", [item]):
                identifiers = branch["properties"].pop("policy_id")["enum"]
                branch["properties"]["check_ref"] = dict(type="string", enum=[
                    ref for ref, check in local_checks[operation].items()
                    if check["policy_id"] in identifiers])
                branch["required"] = list(branch["properties"])
            constrain_numeric_check_sources(local["properties"]["requested_checks"],
                                            local_checks[operation], context)
            constrain_scope_check_sources(local["properties"]["requested_checks"], context)
        if standalone and "requested_checks" in templates:
            local['properties']['requested_checks'] = dict(type='array', maxItems=0)
        normal = dict(type='boolean')
        if compiled or standalone:
            normal["enum"] = [compiled]
        properties = {**local['properties'], 'test_normal': normal}
        if len(fields) != len(all_fields):
            properties['existing_resource'] = dict(type='boolean')
        bundle = dict(type='object', additionalProperties=False, properties=properties,
                      required=list(properties))
        key = fingerprint(bundle)
        if key not in shared:
            name = f"FocusOperation{len(shared) + 1}"
            schema["$defs"][name] = bundle
            shared[key] = name
        operation_ref = {"$ref": "#/$defs/" + shared[key]}
        operation_properties[operation] = (operation_ref if compiled or operation in mandatory
            else dict(anyOf=[dict(type="null"), operation_ref]))
    return dict(type="object", additionalProperties=False,
                properties=operation_properties, required=list(operation_properties))


def decode_operation_bundles(operations, context):
    if type(operations) is not dict or set(operations) != set(context["approved_ids"]):
        raise ValidationFailure(Layer.MODEL, "FOCUS_WIRE_FLAGS_INCOMPLETE")
    fields = {input_slot(field): field for field in context.get("input_fields", [])}
    keys = bundle_keys(context)
    checks = (operation_checks(context.get("approved_checks", []))
              if "requested_checks" in keys else {})
    result = {key: [] for key in (*BUNDLE_KEYS, "source_conflicts", "normal_operation_ids")}
    selected = []
    for operation, bundle in operations.items():
        if bundle is None:
            continue
        if COMPILED_CHECKS in context and isinstance(bundle, dict):
            if "requested_checks" in bundle:
                raise ValidationFailure(Layer.MODEL, "FOCUS_COMPILED_CHECKS_CONFLICT")
            if bundle.get("existing_resource") is True:
                raise ValidationFailure(Layer.MODEL, "FOCUS_COMPILED_SCOPE_CONFLICT")
        if type(bundle) is not dict or set(bundle) - {'existing_resource'} != {
                *keys, 'test_normal'}:
            raise ValidationFailure(Layer.MODEL, "FOCUS_WIRE_SELECTION_INVALID")
        if type(bundle["test_normal"]) is not bool:
            raise ValidationFailure(Layer.MODEL, "FOCUS_NORMAL_SCOPE_INVALID")
        if bundle["test_normal"]:
            result["normal_operation_ids"].append(operation)
        selected.append(operation)
        has_source = any(f["operation_id"] == operation and f.get("source_dependency")
                         for f in fields.values())
        if has_source and 'existing_resource' not in bundle:
            raise ValidationFailure(Layer.MODEL, 'FOCUS_WIRE_SELECTION_INVALID')
        # Existing receipts may still carry the old explicit false for fixed-input operations.
        existing = bundle.get('existing_resource', False)
        if type(existing) is not bool or existing and not has_source:
            error = ValidationFailure(Layer.MODEL, 'FOCUS_SOURCE_CHOICE_INVALID')
            error.diagnostic.fields = ['scope.operations.*.existing_resource']
            raise error
        if existing:
            result["source_conflicts"].append(operation)
        for key in keys:
            if type(bundle[key]) is not list:
                raise ValidationFailure(Layer.MODEL, "FOCUS_WIRE_SELECTION_INVALID")
            for supplied in bundle[key]:
                if type(supplied) is not dict:
                    raise ValidationFailure(Layer.MODEL, "FOCUS_WIRE_SELECTION_INVALID")
                entry = dict(supplied)
                if key == "expectation_questions":
                    if set(entry) != {"kind", "role", "status_choices", "question",
                                      "requested_behavior", "source_ref"}:
                        raise ValidationFailure(Layer.MODEL, "FOCUS_EXPECTATION_QUESTION_INVALID")
                    entry["operation_id"] = operation
                elif key == "requested_checks":
                    reference = entry.pop("check_ref", None)
                    approved = (checks.get(operation, {}).get(reference)
                                if type(reference) is str else None)
                    if approved is None or "policy_id" in entry:
                        raise ValidationFailure(Layer.MODEL, "FOCUS_REQUESTED_CHECK_INVALID")
                    entry["policy_id"] = approved["policy_id"]
                else:
                    reference = entry.pop("field_ref", None)
                    prefix = operation.replace("~", "~0").replace("/", "~1") + "/"
                    slot = prefix + reference if type(reference) is str else None
                    if slot not in fields or "slot_id" in entry:
                        raise ValidationFailure(Layer.MODEL, "FOCUS_INPUT_SLOT_INVALID")
                    if fields[slot].get("source_dependency"):
                        raise ValidationFailure(Layer.MODEL, "FOCUS_RUNTIME_VALUE_NOT_LITERAL")
                    entry["slot_id"] = slot
                result[key].append(entry)
    return selected, result
