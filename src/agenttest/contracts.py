"""Bounded OpenAPI input and local-only references; never fetch documents."""

import json
import re
from functools import lru_cache
from typing import Any
from urllib.parse import unquote, urlsplit

import yaml
from openapi_spec_validator import validate
from pydantic import BaseModel, Field

from agenttest.diagnostics import Layer, ValidationFailure

MAX_DOCUMENT_BYTES = 1_000_000
METHODS = {"get", "post", "put", "patch", "delete", "head", "options", "trace"}
SERVICE_PATHS_EXTENSION = "x-agenttest-apply-server-prefixes"


class Operation(BaseModel):
    method: str
    path: str
    operation_id: str | None = None
    summary: str | None = None
    parameters: list[dict[str, Any]] = Field(default_factory=list)
    request_body: dict[str, Any] | None = None
    responses: dict[str, Any] = Field(default_factory=dict)
    security: list[dict[str, list[str]]] = Field(default_factory=list)


class ContractSummary(BaseModel):
    version: str
    operations: list[Operation] = Field(default_factory=list)
    security_schemes: dict[str, dict[str, Any]] = Field(default_factory=dict)


class UniqueLoader(yaml.SafeLoader):
    """Reject ambiguous duplicate keys and YAML merge keys."""


def _mapping(loader: UniqueLoader, node: yaml.MappingNode) -> dict:
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str) or key in result:
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_DOCUMENT_KEYS_MUST_BE_UNIQUE_STRINGS",
                "Document keys must be unique strings")
        result[key] = loader.construct_object(value_node)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def load_openapi(raw: bytes | str, *, unwrap: bool = False) -> ContractSummary:
    """Reuse validated document bytes, returning detached data to every caller."""
    encoded = raw.encode("utf-8") if isinstance(raw, str) else raw
    if len(encoded) > MAX_DOCUMENT_BYTES:
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_CONTRACT_EXCEEDS_SIZE_LIMIT",
            "Contract exceeds size limit")
    return _validated_openapi(encoded, unwrap).model_copy(deep=True)


def parse_openapi_document(raw: bytes | str):
    encoded = raw.encode("utf-8") if isinstance(raw, str) else raw
    if len(encoded) > MAX_DOCUMENT_BYTES:
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_CONTRACT_EXCEEDS_SIZE_LIMIT")
    try:
        return yaml.load(encoded.decode("utf-8"), Loader=UniqueLoader)
    except (yaml.YAMLError, UnicodeError, RecursionError) as exc:
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_INVALID_JSON_YAML_DOCUMENT",
            "Invalid JSON/YAML document") from exc


@lru_cache(maxsize=16)
def _validated_openapi(encoded: bytes, unwrap: bool) -> ContractSummary:
    # Only successful parsing is cached; authority and credentials are checked separately.
    document = parse_openapi_document(encoded)
    if unwrap and isinstance(document, dict) and set(document) == {"document"}:
        document = document["document"]
    return summarize_openapi(document)


def _bounded_tree(document: Any, *, max_nodes=20_000) -> None:
    count = size = 0

    def charge(length: int) -> None:
        nonlocal size
        size += length
        if size > MAX_DOCUMENT_BYTES:
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_CONTRACT_EXCEEDS_EXPANDED_SIZE_LIMIT",
                "Contract exceeds expanded size limit")

    def walk(value: Any, depth: int, ancestors: set[int]) -> None:
        nonlocal count
        count += 1
        if depth > 40 or count > max_nodes:
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_CONTRACT_NESTING_OR_EXPANSION_EXCEEDS_LIMIT",
                "Contract nesting or expansion exceeds limit")
        if isinstance(value, (dict, list)):
            if id(value) in ancestors:
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_CYCLIC_YAML_ALIASES_ARE_FORBIDDEN",
                    "Cyclic YAML aliases are forbidden")
            ancestors = ancestors | {id(value)}
            if isinstance(value, dict) and any(not isinstance(k, str) for k in value):
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_DOCUMENT_KEYS_MUST_BE_STRINGS",
                    "Document keys must be strings")
            # Count the expanded JSON form without allocating it. JSON's default ASCII
            # escaping makes each encoded scalar character one byte.
            charge(2 + 2 * max(0, len(value) - 1))
            if isinstance(value, dict):
                for key, child in value.items():
                    charge(len(json.dumps(key)) + 2)
                    walk(child, depth + 1, ancestors)
            else:
                for child in value:
                    walk(child, depth + 1, ancestors)
        else:
            if not isinstance(value, (str, int, float, bool, type(None))):
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_DOCUMENT_MUST_CONTAIN_JSON_COMPATIBLE_VALUES",
                    "Document must contain JSON-compatible values")
            try:
                encoded = json.dumps(value, allow_nan=False)
            except ValueError:
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_DOCUMENT_NONFINITE_NUMBER") from None
            charge(len(encoded))

    walk(document, 0, set())


def local_pointer_parts(ref):
    if not isinstance(ref, str) or not ref.startswith("#/"):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_LOCAL_REFERENCE_REQUIRED")
    if re.search(r"%(?![0-9a-fA-F]{2})", ref):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_LOCAL_REFERENCE_REQUIRED")
    try:
        parts = unquote(ref[2:], errors="strict").split("/")
    except UnicodeError:
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_LOCAL_REFERENCE_REQUIRED") from None
    if any(re.search(r"~(?![01])", part) for part in parts):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_LOCAL_REFERENCE_REQUIRED")
    return [part.replace("~1", "/").replace("~0", "~") for part in parts]


def local_reference(document, ref):
    """Resolve an object by local JSON Pointer without a URI loader."""
    target = document
    try:
        for part in local_pointer_parts(ref):
            if isinstance(target, list) and re.fullmatch(r"0|[1-9][0-9]{0,7}", part):
                target = target[int(part)]
            elif isinstance(target, dict):
                target = target[part]
            else:
                raise KeyError(part)
    except (KeyError, IndexError):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_UNRESOLVED_LOCAL_REFERENCE") from None
    if not isinstance(target, dict):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_REFERENCE_MUST_RESOLVE_TO_AN_OBJECT")
    return target


def operation_service_path(document, path, path_item, operation):
    """Apply a fixed, unambiguous service prefix. Target origin remains operator-owned."""
    if (not path.startswith("/") or "//" in path or any(c in path for c in "?#%\\")
            or any(segment in {".", ".."} for segment in path.split("/"))):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_PATH_INVALID")
    servers = operation.get("servers", path_item.get("servers", document.get("servers", [])))
    if not isinstance(servers, list):
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_INVALID_SERVER")
    prefixes = set()
    for server in servers:
        url = server.get("url") if isinstance(server, dict) else None
        if not isinstance(url, str) or not url or any(c.isspace() for c in url):
            raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_INVALID_SERVER")
        try:
            parts = urlsplit(url)
            valid_origin = (parts.scheme in {"http", "https"} and bool(parts.hostname)
                            and parts.username is None and parts.password is None)
            relative_root = not parts.netloc and not parts.scheme and url.startswith("/")
            prefix = parts.path.rstrip("/")
            fixed = bool(re.fullmatch(r"(?:/[A-Za-z0-9._~-]+)*", prefix))
            if (not (valid_origin or relative_root) or url.startswith("//") or not fixed
                    or parts.query or parts.fragment or "?" in url or "#" in url
                    or "\\" in url or "{" in url or "}" in url or "//" in parts.path
                    or any(part in {".", ".."} for part in prefix.split("/"))):
                raise ValueError("Invalid server prefix")
        except ValueError:
            raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_UNSUPPORTED_SERVER") from None
        prefixes.add(prefix)
    if len(prefixes) > 1:
        raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_AMBIGUOUS_SERVER_PREFIX")
    return next(iter(prefixes), "") + path


def _resolve(document: dict) -> dict:
    budget = 0
    expanded_bytes = 0

    def visit(value: Any, trail: tuple[str, ...] = (), depth: int = 0) -> Any:
        nonlocal budget, expanded_bytes
        budget += 1
        expanded_bytes += 8
        if isinstance(value, str):
            expanded_bytes += len(value.encode("utf-8"))
        if isinstance(value, dict):
            expanded_bytes += sum(len(key.encode("utf-8")) for key in value)
        if budget > 30_000 or depth > 50:
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_REFERENCE_EXPANSION_EXCEEDS_LIMIT",
                "Reference expansion exceeds limit")
        if expanded_bytes > MAX_DOCUMENT_BYTES:
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_EXPANDED_REFERENCE_SIZE_EXCEEDS_LIMIT",
                "Expanded reference size exceeds limit")
        if isinstance(value, list):
            return [visit(item, trail, depth + 1) for item in value]
        if not isinstance(value, dict):
            return value
        if "$dynamicRef" in value or "$recursiveRef" in value:
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_DYNAMIC_REFERENCES_ARE_UNSUPPORTED",
                "Dynamic references are unsupported")
        if "$ref" in value:
            ref = value["$ref"]
            if not isinstance(ref, str) or not ref.startswith("#/") or ref in trail:
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_LOCAL_REFERENCE_REQUIRED",
                    "Only acyclic local JSON Pointer references are supported")
            target = local_reference(document, ref)
            if set(value) - {"$ref", "summary", "description"}:
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_REFERENCE_CONSTRAINT_SIBLINGS_ARE_UNSUPPORTED",
                    "Reference constraint siblings are unsupported")
            resolved = visit(target, (*trail, ref), depth + 1)
            siblings = {k: visit(v, trail, depth + 1) for k, v in value.items() if k != "$ref"}
            return {**resolved, **siblings}
        return {key: visit(item, trail, depth + 1) for key, item in value.items()}

    return visit(document)


def summarize_openapi(document: dict[str, Any]) -> ContractSummary:
    _bounded_tree(document)
    if not isinstance(document, dict):
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_OPENAPI_DOCUMENT_MUST_BE_AN_OBJECT",
            "OpenAPI document must be an object")
    version = document.get("openapi")
    if not isinstance(version, str) or not re.fullmatch(r"3\.[01]\.\d+", version):
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_ONLY_OPENAPI_3_0_3_1_SPECIFICATIONS_ARE_SUPPORTED",
            "Only OpenAPI 3.0/3.1 specifications are supported")
    info = document.get("info")
    if not isinstance(info, dict) or not all(
        isinstance(info.get(k), str) for k in ("title", "version")
    ):
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_OPENAPI_INFO_TITLE_AND_INFO_VERSION_ARE_REQUIRED",
            "OpenAPI info.title and info.version are required")
    document = _resolve(document)
    try:
        # All $refs are already local-expanded; validator never receives remote references.
        validate(document)
    except Exception:
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_OPENAPI_SCHEMA_VALIDATION_FAILED",
            "OpenAPI schema validation failed") from None
    paths = document.get("paths")
    if not isinstance(paths, dict):
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_OPENAPI_DOCUMENT_MUST_PROVIDE_A_PATHS_OBJECT",
            "OpenAPI document must provide a paths object")
    components = document.get("components", {})
    if not isinstance(components, dict):
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_COMPONENTS_MUST_BE_AN_OBJECT",
            "components must be an object")
    schemes = components.get("securitySchemes", {})
    if not isinstance(schemes, dict) or any(not isinstance(v, dict) for v in schemes.values()):
        raise ValidationFailure(
            Layer.OPENAPI, "OPENAPI_SECURITYSCHEMES_MUST_CONTAIN_OBJECTS",
            "securitySchemes must contain objects")
    operations = []
    ids: set[str] = set()
    effective_routes = set()
    for path, path_spec in paths.items():
        if path.startswith("x-"):
            continue
        if not path.startswith("/") or path.startswith("//") or any(c in path for c in "?#\\"):
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_EACH_PATH_MUST_BE_A_LOCAL_ABSOLUTE_API_PATH",
                "Each path must be a local absolute API path")
        if not isinstance(path_spec, dict):
            raise ValidationFailure(
                Layer.OPENAPI, "OPENAPI_PATH_ITEM_MUST_BE_AN_OBJECT",
                "Path item must be an object")
        for method, operation in path_spec.items():
            if method not in METHODS:
                continue
            if not isinstance(operation, dict):
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_OPERATION_MUST_BE_AN_OBJECT",
                    "Operation must be an object")
            operation_id = operation.get("operationId")
            if operation_id is not None:
                if not isinstance(operation_id, str) or not operation_id or operation_id in ids:
                    raise ValidationFailure(
                        Layer.OPENAPI, "OPENAPI_OPERATIONID_MUST_BE_A_UNIQUE_NONEMPTY_STRING",
                        "operationId must be a unique nonempty string")
                ids.add(operation_id)
            parameters: dict[tuple[str, str], dict] = {}
            for owner in (path_spec, operation):
                values = owner.get("parameters", [])
                if not isinstance(values, list):
                    raise ValidationFailure(
                        Layer.OPENAPI, "OPENAPI_PARAMETERS_MUST_BE_AN_ARRAY",
                        "parameters must be an array")
                for param in values:
                    if (not isinstance(param, dict) or not isinstance(param.get("name"), str)
                            or param.get("in") not in {"path", "query", "header", "cookie"}):
                        raise ValidationFailure(
                            Layer.OPENAPI, "OPENAPI_INVALID_PARAMETER",
                            "Invalid parameter")
                    if param["in"] == "path" and param.get("required") is not True:
                        raise ValidationFailure(
                            Layer.OPENAPI, "OPENAPI_PATH_PARAMETERS_MUST_BE_REQUIRED",
                            "Path parameters must be required")
                    parameters[param["in"], param["name"]] = param
            body = operation.get("requestBody")
            if body is not None and (not isinstance(body, dict)
                                     or not isinstance(body.get("content"), dict)):
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_REQUESTBODY_MUST_CONTAIN_CONTENT",
                    "requestBody must contain content")
            responses = operation.get("responses")
            if not isinstance(responses, dict) or not responses or any(
                not re.fullmatch(r"[1-5][0-9X]{2}|default", status)
                or not isinstance(response, dict) for status, response in responses.items()
            ):
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_INVALID_RESPONSE_DEFINITIONS",
                    "Invalid response definitions")
            security = operation.get("security", document.get("security", []))
            if not isinstance(security, list) or any(
                not isinstance(requirement, dict) or any(
                    name not in schemes or not isinstance(scopes, list)
                    or any(not isinstance(scope, str) for scope in scopes)
                    for name, scopes in requirement.items()
                ) for requirement in security
            ):
                raise ValidationFailure(
                    Layer.OPENAPI, "OPENAPI_INVALID_OR_UNKNOWN_SECURITY_REQUIREMENTS",
                    "Invalid or unknown security requirements")
            effective = (operation_service_path(document, path, path_spec, operation)
                         if document.get(SERVICE_PATHS_EXTENSION) is True else path)
            route = (method, re.sub(r"\{[^{}]+\}", "{}", effective))
            if document.get(SERVICE_PATHS_EXTENSION) is True and route in effective_routes:
                raise ValidationFailure(Layer.OPENAPI, "OPENAPI_SUBSET_DUPLICATE_EFFECTIVE_ROUTE")
            effective_routes.add(route)
            operations.append(Operation(
                method=method.upper(), path=effective, operation_id=operation_id,
                summary=operation.get("summary"), parameters=list(parameters.values()),
                request_body=body, responses=responses, security=security,
            ))
    operations.sort(key=lambda item: (item.path, item.method))
    return ContractSummary(version=version, operations=operations, security_schemes=schemes)
