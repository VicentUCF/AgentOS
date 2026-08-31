"""Deterministic contracts for AgentOS capabilities and evaluation cases."""

from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import unquote, urlsplit


class ContractError(RuntimeError):
    """An actionable contract or input validation failure."""


@dataclass
class Report:
    """Stable, sorted validation findings."""

    checks: int = 0
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def check(self, condition: bool, message: str) -> None:
        self.checks += 1
        if not condition:
            self.errors.append(message)

    def warn(self, condition: bool, message: str) -> None:
        self.checks += 1
        if not condition:
            self.warnings.append(message)

    def extend(self, other: "Report") -> None:
        self.checks += other.checks
        self.errors.extend(other.errors)
        self.warnings.extend(other.warnings)

    def normalize(self) -> "Report":
        self.errors = sorted(set(self.errors))
        self.warnings = sorted(set(self.warnings))
        return self


@dataclass(frozen=True)
class Capability:
    kind: str
    name: str
    path: Path
    relative_path: str
    metadata: dict[str, Any]
    body: str


@dataclass(frozen=True)
class EvalFile:
    path: Path
    relative_path: str
    data: dict[str, Any]


CAPABILITY_LAYOUTS = {
    "Agent": {
        "root": "agents",
        "patterns": ("**/*.agent.md",),
        "schema": "schemas/agent.schema.json",
        "template": "templates/agent.template.md",
    },
    "Skill": {
        "root": "skills",
        "patterns": ("**/SKILL.md",),
        "schema": "schemas/skill.schema.json",
        "template": "templates/skill.template.md",
    },
    "Workflow": {
        "root": "workflows",
        "patterns": ("**/*.workflow.md", "**/WORKFLOW.md"),
        "schema": "schemas/workflow.schema.json",
        "template": "templates/workflow.template.md",
    },
    "Instruction": {
        "root": "instructions",
        "patterns": ("**/*.instructions.md", "**/INSTRUCTIONS.md"),
        "schema": "schemas/instruction.schema.json",
        "template": "templates/instructions.template.md",
    },
}

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HEADING = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
TOP_HEADING = re.compile(r"^#\s+\S", re.MULTILINE)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ContractError(f"missing file: {path}") from exc
    except UnicodeError as exc:
        raise ContractError(f"{path}: file is not valid UTF-8: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ContractError(
            f"{path}: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc


def _parse_scalar(raw: str, path: Path, key: str) -> Any:
    value = raw.strip()
    if not value:
        return ""
    if value[0] in "[{":
        try:
            return json.loads(value)
        except json.JSONDecodeError as exc:
            raise ContractError(f"{path}: invalid JSON-style value for {key}: {exc.msg}") from exc
    if value.startswith('"'):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as exc:
            raise ContractError(f"{path}: invalid quoted {key}: {exc.msg}") from exc
        return parsed
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise ContractError(f"{path}: invalid quoted {key}")
        return value[1:-1].replace("''", "'")
    if value in {"true", "false"}:
        return value == "true"
    if value in {"null", "~"}:
        return None
    return value


def parse_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ContractError(f"cannot read {path}: {exc}") from exc
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ContractError(f"{path}: missing opening YAML frontmatter delimiter")
    try:
        closing = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
    except StopIteration as exc:
        raise ContractError(f"{path}: missing closing YAML frontmatter delimiter") from exc

    metadata: dict[str, Any] = {}
    frontmatter = lines[1:closing]
    index = 0
    while index < len(frontmatter):
        line = frontmatter[index]
        if not line.strip() or line.lstrip().startswith("#") or line[:1].isspace():
            index += 1
            continue
        match = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_-]*):(?:\s*(.*))?", line)
        if not match:
            raise ContractError(f"{path}: unsupported frontmatter line: {line!r}")
        key, raw_value = match.group(1), match.group(2) or ""
        if key in metadata:
            raise ContractError(f"{path}: duplicate frontmatter key {key!r}")
        if re.fullmatch(r"[|>][+-]?", raw_value.strip()):
            style = raw_value.strip()[0]
            block: list[str] = []
            index += 1
            while index < len(frontmatter):
                candidate = frontmatter[index]
                if candidate and not candidate[:1].isspace():
                    break
                block.append(candidate)
                index += 1
            indents = [len(item) - len(item.lstrip()) for item in block if item.strip()]
            indent = min(indents) if indents else 0
            content = [item[indent:] if item.strip() else "" for item in block]
            metadata[key] = "\n".join(content) if style == "|" else " ".join(content)
            continue
        metadata[key] = _parse_scalar(raw_value, path, key)
        index += 1
    return metadata, "\n".join(lines[closing + 1 :]).strip()


def _json_pointer(root: dict[str, Any], pointer: str) -> dict[str, Any]:
    if not pointer.startswith("#/"):
        raise ContractError(f"unsupported non-local schema reference: {pointer}")
    value: Any = root
    for raw in pointer[2:].split("/"):
        key = raw.replace("~1", "/").replace("~0", "~")
        if not isinstance(value, dict) or key not in value:
            raise ContractError(f"unresolved schema reference: {pointer}")
        value = value[key]
    if not isinstance(value, dict):
        raise ContractError(f"schema reference is not an object: {pointer}")
    return value


def _type_matches(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    raise ContractError(f"unsupported JSON Schema type: {expected}")


def validate_schema(
    value: Any,
    schema: dict[str, Any],
    *,
    root_schema: dict[str, Any] | None = None,
    location: str = "$",
) -> list[str]:
    """Validate the JSON Schema subset used by AgentOS without dependencies."""

    root = root_schema or schema
    if "$ref" in schema:
        return validate_schema(
            value,
            _json_pointer(root, schema["$ref"]),
            root_schema=root,
            location=location,
        )

    errors: list[str] = []
    for branch in schema.get("allOf", []):
        errors.extend(validate_schema(value, branch, root_schema=root, location=location))

    if "oneOf" in schema:
        branch_errors = [
            validate_schema(value, branch, root_schema=root, location=location)
            for branch in schema["oneOf"]
        ]
        matches = [branch for branch in branch_errors if not branch]
        if len(matches) != 1:
            if not matches:
                detail = min(branch_errors, key=len) if branch_errors else []
                errors.append(f"{location}: does not match any allowed schema")
                errors.extend(detail[:3])
            else:
                errors.append(f"{location}: matches more than one allowed schema")
            return errors

    expected = schema.get("type")
    if expected is not None:
        expected_types = [expected] if isinstance(expected, str) else expected
        if not any(_type_matches(value, item) for item in expected_types):
            return [f"{location}: expected {' or '.join(expected_types)}, got {type(value).__name__}"]

    if "const" in schema and value != schema["const"]:
        errors.append(f"{location}: expected constant {schema['const']!r}, got {value!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{location}: value {value!r} is not one of {schema['enum']!r}")

    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{location}: string is shorter than {schema['minLength']}")
        pattern = schema.get("pattern")
        if pattern and re.search(pattern, value) is None:
            errors.append(f"{location}: value {value!r} does not match /{pattern}/")

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{location}: value {value!r} is below minimum {schema['minimum']}")

    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{location}: expected at least {schema['minItems']} item(s)")
        if schema.get("uniqueItems"):
            encoded = [json.dumps(item, sort_keys=True) for item in value]
            if len(encoded) != len(set(encoded)):
                errors.append(f"{location}: array items must be unique")
        item_schema = schema.get("items")
        if item_schema:
            for index, item in enumerate(value):
                errors.extend(
                    validate_schema(
                        item,
                        item_schema,
                        root_schema=root,
                        location=f"{location}[{index}]",
                    )
                )

    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{location}: missing required property {key!r}")
        for key, item in value.items():
            if key in properties:
                errors.extend(
                    validate_schema(
                        item,
                        properties[key],
                        root_schema=root,
                        location=f"{location}.{key}",
                    )
                )
            elif schema.get("additionalProperties") is False:
                errors.append(f"{location}: unknown property {key!r}")
    return errors


def canonical_types(root: Path) -> tuple[str, ...]:
    definitions = root / "core" / "definitions.md"
    try:
        text = definitions.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ContractError(f"cannot read canonical definitions: {exc}") from exc
    prefix = text.split("## Classification Decision Tree", 1)[0]
    names = [name.strip() for name in HEADING.findall(prefix)]
    types = tuple(name for name in names if name not in {"Concept Model"})
    if not types:
        raise ContractError("core/definitions.md contains no canonical capability type headings")
    return types


def _agent_prefix(root: Path) -> str:
    text = (root / "core" / "definitions.md").read_text(encoding="utf-8")
    match = re.search(r"`([a-z0-9]+)-<role>`", text)
    if not match:
        raise ContractError("core/definitions.md does not declare the AgentOS agent name prefix")
    return f"{match.group(1)}-"


def _expected_identity(kind: str, path: Path) -> str:
    if kind == "Agent":
        suffix = ".agent.md"
        return path.name[: -len(suffix)] if path.name.endswith(suffix) else path.stem
    if kind == "Skill":
        return path.parent.name
    if kind == "Instruction":
        if path.name == "INSTRUCTIONS.md":
            return path.parent.name
        suffix = ".instructions.md"
        return path.name[: -len(suffix)] if path.name.endswith(suffix) else path.stem
    if path.name == "WORKFLOW.md":
        return path.parent.name
    suffix = ".workflow.md"
    return path.name[: -len(suffix)] if path.name.endswith(suffix) else path.stem


def discover_capabilities(root: Path) -> tuple[list[Capability], Report]:
    report = Report()
    capabilities: list[Capability] = []
    seen_paths: set[Path] = set()
    agent_prefix = _agent_prefix(root)

    for kind, layout in CAPABILITY_LAYOUTS.items():
        schema_path = root / layout["schema"]
        template_path = root / layout["template"]
        report.check(schema_path.is_file(), f"{layout['schema']}: metadata schema is missing")
        report.check(template_path.is_file(), f"{layout['template']}: canonical template is missing")
        if not schema_path.is_file() or not template_path.is_file():
            continue
        schema = load_json(schema_path)
        base = root / layout["root"]
        paths: list[Path] = []
        for pattern in layout["patterns"]:
            paths.extend(path for path in base.glob(pattern) if path.is_file())
        for path in sorted(set(paths)):
            if path in seen_paths:
                continue
            seen_paths.add(path)
            relative = path.relative_to(root).as_posix()
            try:
                metadata, body = parse_frontmatter(path)
            except ContractError as exc:
                report.check(False, str(exc))
                continue
            schema_errors = validate_schema(metadata, schema)
            for error in schema_errors:
                report.check(False, f"{relative}: metadata {error}")
            name = metadata.get("name")
            if not isinstance(name, str) or not name:
                continue
            report.check(
                name == _expected_identity(kind, path),
                f"{relative}: metadata name {name!r} does not match canonical path identity {_expected_identity(kind, path)!r}",
            )
            if kind == "Agent":
                report.check(
                    name.startswith(agent_prefix),
                    f"{relative}: AgentOS agent name must start with {agent_prefix!r}",
                )
            report.check(bool(body), f"{relative}: capability body is empty")
            report.check(bool(TOP_HEADING.search(body)), f"{relative}: capability body has no top-level title")
            capabilities.append(
                Capability(
                    kind=kind,
                    name=name,
                    path=path,
                    relative_path=relative,
                    metadata=metadata,
                    body=body,
                )
            )

    by_identity: dict[tuple[str, str], list[str]] = {}
    for capability in capabilities:
        by_identity.setdefault((capability.kind, capability.name), []).append(capability.relative_path)
    for (kind, name), paths in sorted(by_identity.items()):
        report.check(
            len(paths) == 1,
            f"duplicate canonical {kind} identity {name!r}: {', '.join(paths)}",
        )
    return capabilities, report.normalize()


def _heading_signatures(text: str) -> set[str]:
    signatures = set()
    for heading in HEADING.findall(text):
        words = re.findall(r"[a-z]+", heading.lower())
        if not words:
            continue
        word = words[0]
        for suffix in ("ation", "ing", "ion", "s"):
            if len(word) > len(suffix) + 3 and word.endswith(suffix):
                word = word[: -len(suffix)]
                break
        signatures.add(word)
    return signatures


def validate_shapes(root: Path, capabilities: Iterable[Capability]) -> Report:
    report = Report()
    template_profiles: dict[str, set[str]] = {}
    for kind, layout in CAPABILITY_LAYOUTS.items():
        _, body = parse_frontmatter(root / layout["template"])
        template_profiles[kind] = _heading_signatures(body)

    for capability in capabilities:
        profile = template_profiles[capability.kind]
        headings = _heading_signatures(capability.body)
        own_matches = len(profile & headings)
        # Templates do not mark headings as normative. Requiring one third of
        # their capability-specific section signals catches obvious hybrids or
        # empty shells without inventing exact-heading conformance.
        required = max(2, math.ceil(len(profile) / 3))
        report.check(
            own_matches >= required,
            f"{capability.relative_path}: {capability.kind} body has only {own_matches}/{len(profile)} canonical shape signals; expected at least {required}",
        )
        other_matches = {
            kind: len(other & headings)
            for kind, other in template_profiles.items()
            if kind != capability.kind
        }
        strongest_other = max(other_matches.values(), default=0)
        report.check(
            own_matches >= strongest_other,
            f"{capability.relative_path}: body is more strongly shaped like another capability type than {capability.kind}",
        )
    return report.normalize()


def validate_markdown_links(root: Path, capabilities: Iterable[Capability]) -> Report:
    report = Report()
    for capability in capabilities:
        text = capability.path.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("#"):
                continue
            decoded = unquote(parsed.path)
            if not decoded:
                continue
            resolved = (capability.path.parent / decoded).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                report.check(
                    False,
                    f"{capability.relative_path}: local link escapes repository: {raw_target}",
                )
                continue
            report.check(
                resolved.exists(),
                f"{capability.relative_path}: unresolved local link {raw_target!r}",
            )
    return report.normalize()


def _safe_relative(value: str, *, label: str) -> str:
    path = Path(value)
    if path.is_absolute() or value in {"", ".", ".."} or ".." in path.parts:
        raise ContractError(f"{label} must be a contained relative path: {value!r}")
    return path.as_posix()


def discover_eval_files(root: Path, cases_root: Path | None = None) -> tuple[list[EvalFile], Report]:
    report = Report()
    directory = cases_root or root / "evals" / "cases"
    schema = load_json(root / "evals" / "schemas" / "eval-file.schema.json")
    eval_files: list[EvalFile] = []
    if not directory.is_dir():
        report.check(False, f"{directory}: eval cases directory is missing")
        return eval_files, report.normalize()

    for path in sorted(directory.glob("**/*.json")):
        relative = path.relative_to(root).as_posix() if path.is_relative_to(root) else path.as_posix()
        try:
            data = load_json(path)
        except ContractError as exc:
            report.check(False, str(exc))
            continue
        errors = validate_schema(data, schema)
        for error in errors:
            report.check(False, f"{relative}: {error}")
        if isinstance(data, dict):
            eval_files.append(EvalFile(path=path, relative_path=relative, data=data))
    return eval_files, report.normalize()


def _capability_index(capabilities: Iterable[Capability]) -> dict[tuple[str, str], Capability]:
    return {(item.kind, item.name): item for item in capabilities}


def validate_eval_files(
    root: Path,
    eval_files: Iterable[EvalFile],
    capabilities: Iterable[Capability],
) -> Report:
    report = Report()
    files = list(eval_files)
    capability_by_id = _capability_index(capabilities)
    capabilities_by_name: dict[str, list[Capability]] = {}
    for capability_item in capabilities:
        capabilities_by_name.setdefault(capability_item.name, []).append(capability_item)
    canonical = set(canonical_types(root))
    seen_case_ids: dict[tuple[str, str], str] = {}

    for eval_file in files:
        data = eval_file.data
        if not all(key in data for key in ("kind", "capability", "cases")):
            continue
        capability_data = data.get("capability")
        if not isinstance(capability_data, dict):
            continue
        kind = capability_data.get("kind")
        name = capability_data.get("name")
        relative_capability = capability_data.get("path")
        if not all(isinstance(value, str) for value in (kind, name, relative_capability)):
            continue
        capability = capability_by_id.get((kind, name))
        report.check(
            capability is not None,
            f"{eval_file.relative_path}: targets unknown {kind} capability {name!r}",
        )
        if capability is not None:
            report.check(
                relative_capability == capability.relative_path,
                f"{eval_file.relative_path}: capability path {relative_capability!r} does not match {capability.relative_path!r}",
            )
        try:
            safe_capability_path = _safe_relative(relative_capability, label="capability.path")
        except ContractError as exc:
            report.check(False, f"{eval_file.relative_path}: {exc}")
        else:
            report.check(
                (root / safe_capability_path).is_file(),
                f"{eval_file.relative_path}: capability path does not exist: {safe_capability_path}",
            )

        expected_parent = f"evals/cases/{kind.lower()}s/{name}"
        if eval_file.path.is_relative_to(root):
            actual_parent = eval_file.path.parent.relative_to(root).as_posix()
            report.check(
                actual_parent == expected_parent,
                f"{eval_file.relative_path}: expected case directory {expected_parent}",
            )
        expected_filename = {
            "trigger": "triggers.json",
            "classification": "classification.json",
            "behavioral": "behavioral.json",
        }.get(data.get("kind"))
        if expected_filename:
            report.check(
                eval_file.path.name == expected_filename,
                f"{eval_file.relative_path}: {data['kind']} file must be named {expected_filename}",
            )

        cases = data.get("cases", [])
        if not isinstance(cases, list):
            continue
        for case in cases:
            if not isinstance(case, dict) or not isinstance(case.get("id"), str):
                continue
            identity = (name, case["id"])
            previous = seen_case_ids.get(identity)
            report.check(
                previous is None,
                f"{eval_file.relative_path}: duplicate case id {case['id']!r} for {name}; first seen in {previous}",
            )
            seen_case_ids[identity] = eval_file.relative_path

        if data.get("kind") == "trigger":
            active = [case for case in cases if case.get("expected") == "activate"]
            inactive = [case for case in cases if case.get("expected") == "inactive"]
            boundary = [case for case in cases if "ambiguous-boundary" in case.get("tags", [])]
            report.check(
                len(active) >= 3,
                f"{eval_file.relative_path}: trigger suite needs at least 3 activate cases",
            )
            report.check(
                len(inactive) >= 3,
                f"{eval_file.relative_path}: trigger suite needs at least 3 inactive cases",
            )
            report.check(
                len(boundary) >= 2,
                f"{eval_file.relative_path}: trigger suite needs at least 2 ambiguous-boundary cases",
            )
            for case in active:
                report.check(
                    isinstance(case.get("top_k"), int),
                    f"{eval_file.relative_path}: activate case {case.get('id')!r} must declare top_k",
                )
            for case in cases:
                owner = case.get("owner")
                if owner is None:
                    continue
                matches = capabilities_by_name.get(owner, [])
                report.check(
                    case.get("expected") == "inactive",
                    f"{eval_file.relative_path}: owner is only valid for inactive trigger case {case.get('id')!r}",
                )
                report.check(
                    len(matches) == 1,
                    f"{eval_file.relative_path}: case {case.get('id')!r} owner {owner!r} must identify exactly one real capability",
                )
                report.check(
                    owner != name,
                    f"{eval_file.relative_path}: case {case.get('id')!r} owner cannot be the target capability",
                )

        if data.get("kind") == "classification":
            source = data.get("source_contract")
            if isinstance(source, str):
                try:
                    safe_source = _safe_relative(source, label="source_contract")
                except ContractError as exc:
                    report.check(False, f"{eval_file.relative_path}: {exc}")
                else:
                    report.check(
                        (root / safe_source).is_file(),
                        f"{eval_file.relative_path}: source contract does not exist: {safe_source}",
                    )
            expected_types = {case.get("expected_classification") for case in cases}
            unknown = sorted(value for value in expected_types if value not in canonical)
            report.check(
                not unknown,
                f"{eval_file.relative_path}: unknown canonical classifications: {unknown}",
            )
            report.check(
                canonical <= expected_types,
                f"{eval_file.relative_path}: missing canonical classification coverage: {sorted(canonical - expected_types)}",
            )
            near_misses = [case for case in cases if "near-miss" in case.get("tags", [])]
            report.check(
                len(near_misses) >= 3,
                f"{eval_file.relative_path}: classification suite needs at least 3 near-miss cases",
            )

        if data.get("kind") == "behavioral":
            report.check(
                len(cases) >= 2,
                f"{eval_file.relative_path}: behavioral suite needs at least 2 cases",
            )
            if kind == "Agent":
                pressure = [
                    case
                    for case in cases
                    if {"pressure", "boundary"} & set(case.get("tags", []))
                ]
                report.check(
                    len(pressure) >= 2,
                    f"{eval_file.relative_path}: Agent behavioral suite needs at least 2 pressure/boundary cases",
                )
            for case in cases:
                fixture = case.get("fixture")
                if isinstance(fixture, str):
                    try:
                        safe_fixture = _safe_relative(fixture, label="fixture")
                    except ContractError as exc:
                        report.check(False, f"{eval_file.relative_path}: case {case.get('id')}: {exc}")
                    else:
                        fixture_path = root / "evals" / "fixtures" / safe_fixture
                        report.check(
                            fixture_path.is_dir(),
                            f"{eval_file.relative_path}: case {case.get('id')}: fixture directory is missing: {safe_fixture}",
                        )
                        if fixture_path.is_dir():
                            for fixture_item in sorted(fixture_path.glob("**/*")):
                                fixture_relative = fixture_item.relative_to(fixture_path)
                                report.check(
                                    not fixture_item.is_symlink(),
                                    f"{eval_file.relative_path}: case {case.get('id')}: fixture contains a symlink: {fixture_relative.as_posix()}",
                                )
                                report.check(
                                    not fixture_relative.parts or fixture_relative.parts[0] != ".git",
                                    f"{eval_file.relative_path}: case {case.get('id')}: fixture must not contain Git state: {fixture_relative.as_posix()}",
                                )
                report.check(
                    case.get("sandbox") != "workspace-write" or isinstance(fixture, str),
                    f"{eval_file.relative_path}: workspace-write case {case.get('id')!r} requires a fixture",
                )
                for field_name in ("allowed_changes", "preserve_paths", "forbidden_paths"):
                    for value in case.get(field_name, []):
                        try:
                            _safe_relative(value, label=field_name)
                        except ContractError as exc:
                            report.check(
                                False,
                                f"{eval_file.relative_path}: case {case.get('id')}: {exc}",
                            )

    by_capability_and_kind = {
        (item.data.get("capability", {}).get("kind"), item.data.get("capability", {}).get("name"), item.data.get("kind"))
        for item in files
    }
    for capability in capabilities:
        required_kinds = ("trigger", "behavioral") if capability.kind == "Skill" else ("behavioral",)
        for eval_kind in required_kinds:
            report.check(
                (capability.kind, capability.name, eval_kind) in by_capability_and_kind,
                f"{capability.relative_path}: missing {eval_kind} eval file",
            )
    return report.normalize()


def validate_static(root: Path, cases_root: Path | None = None) -> tuple[Report, list[Capability], list[EvalFile]]:
    capabilities, capability_report = discover_capabilities(root)
    eval_files, eval_discovery_report = discover_eval_files(root, cases_root)
    report = Report()
    report.extend(capability_report)
    report.extend(validate_shapes(root, capabilities))
    report.extend(validate_markdown_links(root, capabilities))
    report.extend(eval_discovery_report)
    report.extend(validate_eval_files(root, eval_files, capabilities))
    if cases_root is None:
        from .context_efficiency import validate_context_efficiency

        report.extend(validate_context_efficiency(root))
    return report.normalize(), capabilities, eval_files


def snapshot_tree(root: Path) -> dict[str, str]:
    """Hash a fixture workspace deterministically, excluding its generated Git state."""

    result: dict[str, str] = {}
    for path in sorted(item for item in root.glob("**/*") if item.is_file()):
        relative = path.relative_to(root)
        if relative.parts and relative.parts[0] == ".git":
            continue
        result[relative.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result
