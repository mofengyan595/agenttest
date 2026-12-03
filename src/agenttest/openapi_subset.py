"""Catalogue and slice a local OpenAPI document before expanding selected references."""

import json
from hashlib import sha256
from urllib.parse import quote

from agenttest.contracts import (
    METHODS,
    SERVICE_PATHS_EXTENSION,
    _bounded_tree,
    load_openapi,
    local_pointer_parts,
    local_reference,
    operation_service_path,
    parse_openapi_document,
)
from agenttest.diagnostics import Layer, ValidationFailure

MAX_SELECTED = 100


def _pointer(*parts):
    return "#/" + "/".join(quote(part.replace("~", "~0").replace("/", "~1"), safe="~")
                          for part in parts)


def _objects(root):
    if isinstance(root, dict):
        yield root
        for value in root.values():
            yield from _objects(value)
    elif isinstance(root, list):
        for value in root:
            yield from _objects(value)


def _document(raw):
    document = parse_openapi_document(raw)
    # The catalogue reads the compact input only. Execution keeps its existing limits.
    _bounded_tree(document, max_nodes=100_000)
    if (not isinstance(document, dict) or not isinstance(document.get("openapi"), str)
            or not isinstance(document.get("paths"), dict)
            or not isinstance(document.get("components", {}), dict)):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_DOCUMENT_INVALID")
    if not document["openapi"].startswith(("3.0.", "3.1.")):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_VERSION_UNSUPPORTED")
    for node in _objects(document):
        for key in ("$ref", "operationRef", "$dynamicRef", "$recursiveRef"):
            if isinstance(node.get(key), str) and not node[key].startswith("#/"):
                raise ValidationFailure(Layer.OPENAPI, "OPENAPI_LOCAL_REFERENCE_REQUIRED")
    if SERVICE_PATHS_EXTENSION in document:
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_REQUIRES_ORIGINAL_DOCUMENT")
    return document


def _path_item(document, item, source):
    """Resolve local Path Item indirection before choosing its methods."""
    traversed = []
    merged = {}
    owners = {}
    while isinstance(item, dict) and "$ref" in item:
        ref = item["$ref"]
        if not isinstance(ref, str) or ref in traversed or len(traversed) >= 32:
            raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_PATH_REFERENCE_CYCLE")
        traversed.append(ref)
        for key, value in item.items():
            if key != "$ref":
                if key in merged:
                    raise ValidationFailure(
                        Layer.OPENAPI, "OPENAPI_SUBSET_AMBIGUOUS_PATH_REFERENCE")
                merged[key] = value
                owners[key] = source
        item = local_reference(document, ref)
        source = ref
    if not isinstance(item, dict) or merged.keys() & item.keys():
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_AMBIGUOUS_PATH_REFERENCE")
    return {**item, **merged}, traversed, {**dict.fromkeys(item, source), **owners}


def _catalogue(document):
    catalogue, paths, issues = {}, {}, []
    for path, value in sorted(document["paths"].items()):
        if path.startswith("x-"):
            continue
        pointer = _pointer("paths", path)
        try:
            if (not path.startswith("/") or "//" in path or any(c in path for c in "?#%\\")
                    or any(segment in {".", ".."} for segment in path.split("/"))):
                raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_PATH_INVALID")
            item, refs, owners = _path_item(document, value, pointer)
        except ValidationFailure as exc:
            issues.append(dict(source=pointer, code=exc.diagnostic.code))
            continue
        paths[path] = item
        for method in sorted(METHODS & item.keys()):
            key = f"{method.upper()} {path}"
            operation = item[method]
            source = owners[method] + "/" + method
            if not isinstance(operation, dict):
                issues.append(dict(source=source, code="OPENAPI_OPERATION_MUST_BE_AN_OBJECT"))
                continue
            issue = None
            try:
                effective = operation_service_path(document, path, item, operation)
            except ValidationFailure as exc:
                effective, issue = None, exc.diagnostic.code
            catalogue[key] = dict(key=key, method=method.upper(), path=path,
                                  effective_path=effective,
                                  operation_id=_label(operation.get("operationId"), 160),
                                  summary=_label(operation.get("summary"), 240),
                                  source=source, issue=issue,
                                  path_dependencies=refs)
    return catalogue, paths, issues


def openapi_catalogue(raw):
    document = _document(raw)
    entries, _, issues = _catalogue(document)
    return dict(version=document["openapi"], source_sha256=_digest(raw),
                operations=list(entries.values()), issues=issues)


def _digest(document):
    return sha256(document.encode("utf-8") if isinstance(document, str) else document).hexdigest()


def _label(value, limit):
    return value[:limit] if isinstance(value, str) else None


def _dependencies(original, subset, identifiers):
    """Keep referenced component entries unchanged, including their transitive dependencies."""
    used, unresolved = set(), {}
    queue = list(subset["paths"].items())
    queue.append(("#", {"security": subset.get("security", [])}))
    components = subset.setdefault("components", {})

    def follow(ref, source):
        if not isinstance(ref, str):
            unresolved[source] = "OPENAPI_LOCAL_REFERENCE_REQUIRED"
            return
        if ref in used:
            return
        used.add(ref)
        try:
            target = local_reference(original, ref)
            parts = local_pointer_parts(ref)
            if parts[0] == "components" and len(parts) >= 3:
                kind, name = parts[1:3]
                group = components.setdefault(kind, {})
                if name not in group:
                    component = original["components"][kind][name]
                    group[name] = component
                    queue.append((_pointer("components", kind, name), component))
            else:
                try:
                    present = local_reference(subset, ref)
                except ValidationFailure:
                    present = None
                if present != target:
                    raise ValidationFailure(
                        Layer.OPENAPI, "OPENAPI_SUBSET_DEPENDENCY_OUTSIDE_SELECTION")
        except ValidationFailure as exc:
            unresolved[ref] = exc.diagnostic.code

    while queue:
        source, value = queue.pop()
        if source.startswith("#/components/links/") and isinstance(value, dict):
            if isinstance(operation_id := value.get("operationId"), str):
                if operation_id not in identifiers:
                    unresolved[source] = "OPENAPI_SUBSET_LINK_OPERATION_OUTSIDE_SELECTION"
        for node in _objects(value):
            if "security" in node:
                requirements = node["security"]
                if isinstance(requirements, list):
                    for requirement in requirements:
                        if isinstance(requirement, dict):
                            for name in requirement:
                                follow(_pointer("components", "securitySchemes", name), source)
                elif isinstance(requirements, str):
                    unresolved[source] = "OPENAPI_INVALID_OR_UNKNOWN_SECURITY_REQUIREMENTS"
            if isinstance(node.get("$id"), str) or isinstance(node.get("$schema"), str):
                unresolved[source] = "OPENAPI_SUBSET_SCHEMA_BASE_OR_DIALECT_UNSUPPORTED"
            for key in ("$ref", "operationRef"):
                if key in node:
                    follow(node[key], source)
            for link in (node["links"].values() if isinstance(node.get("links"), dict) else ()):
                if (isinstance(link, dict) and isinstance(link.get("operationId"), str)
                        and link["operationId"] not in identifiers):
                    unresolved[source] = "OPENAPI_SUBSET_LINK_OPERATION_OUTSIDE_SELECTION"
            discriminator = node.get("discriminator")
            if isinstance(discriminator, dict):
                mapping = discriminator.get("mapping")
                if isinstance(mapping, dict):
                    for ref in mapping.values():
                        schemas = original.get("components", {}).get("schemas")
                        if isinstance(ref, str) and isinstance(schemas, dict) and ref in schemas:
                            ref = _pointer("components", "schemas", ref)
                        follow(ref, source)
                elif not (node.get("oneOf") or node.get("anyOf")):
                    unresolved[source] = "OPENAPI_SUBSET_IMPLICIT_DISCRIMINATOR_UNSUPPORTED"
    return used, unresolved


def preview_openapi_subset(raw, selection):
    if not selection or len(selection) > MAX_SELECTED or len(selection) != len(set(selection)):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_SELECT_UNIQUE_OPERATIONS")
    original = _document(raw)
    catalogue, paths, _ = _catalogue(original)
    if not set(selection) <= catalogue.keys():
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_UNKNOWN_OPERATION")
    selected = [catalogue[key] for key in sorted(selection)]
    subset = {key: value for key, value in original.items()
              if key not in {"paths", "components", "webhooks"}}
    subset[SERVICE_PATHS_EXTENSION] = True
    subset["paths"] = {}
    issues = {row["source"]: row["issue"] for row in selected if row["issue"]}
    if original.get("jsonSchemaDialect", "https://spec.openapis.org/oas/3.1/dialect/base") != (
            "https://spec.openapis.org/oas/3.1/dialect/base"):
        issues["#/jsonSchemaDialect"] = "OPENAPI_SUBSET_SCHEMA_BASE_OR_DIALECT_UNSUPPORTED"
    identifiers = set()
    for row in selected:
        path, method = row["path"], row["method"].lower()
        item = paths[path]
        target = subset["paths"].setdefault(
            path, {k: v for k, v in item.items() if k not in METHODS})
        target[method] = item[method]
        if isinstance(identifier := item[method].get("operationId"), str):
            identifiers.add(identifier)
    dependencies, unresolved = _dependencies(original, subset, identifiers)
    dependencies |= {ref for row in selected for ref in row["path_dependencies"]}
    issues.update(unresolved)
    projected = json.dumps(subset, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if not issues:
        try:
            load_openapi(projected)
        except ValidationFailure as exc:
            issues["#"] = exc.diagnostic.code
    return dict(source_sha256=_digest(raw), subset_sha256=_digest(projected),
                selection=sorted(selection), operations=selected, source_operations=len(catalogue),
                dependencies=sorted(dependencies),
                unresolved=[dict(source=source, code=code)
                            for source, code in sorted(issues.items())],
                importable=not issues, document=projected if not issues else None)
