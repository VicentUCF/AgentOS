"""Deterministic context measurement and retrieval-efficiency checks."""

from __future__ import annotations

import hashlib
import json
import math
import re
import subprocess
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Iterable


TOKEN_PATTERN = re.compile(r"[a-z0-9][a-z0-9_-]*")
HEADING_PATTERN = re.compile(r"^#{1,6}\s+.+$")
REFERENCE_LINK = re.compile(r"\[[^\]]*\]\(([^)]+/references/[^)]+|references/[^)]+)\)")
STOP_WORDS = {
    "a",
    "an",
    "and",
    "for",
    "from",
    "in",
    "is",
    "of",
    "on",
    "the",
    "to",
    "use",
    "when",
    "with",
}


class ContextEfficiencyError(RuntimeError):
    """An actionable measurement or fixture error."""


@dataclass(frozen=True)
class ContextMetric:
    path: str
    capability_type: str
    bytes: int
    characters: int
    lines: int
    estimated_tokens: int
    content_hash: str


@dataclass(frozen=True)
class DuplicateFinding:
    block_type: str
    normalized_characters: int
    content_hash: str
    locations: tuple[str, ...]


@dataclass(frozen=True)
class RetrievalResult:
    scenario: str
    successful: bool
    context_bytes: int
    estimated_context_tokens: int
    files_selected: int
    capabilities_selected: tuple[str, ...]
    references_selected: tuple[str, ...]
    tool_output_bytes: int
    agents_invoked: int
    candidates_inspected: int
    selected_paths: tuple[str, ...]
    expected_paths: tuple[str, ...]

    def as_dict(self) -> dict[str, object]:
        payload = asdict(self)
        payload["context_tokens_per_successful_task"] = (
            self.estimated_context_tokens if self.successful else None
        )
        return payload


def classify_canonical_path(relative: str) -> str | None:
    """Return the canonical context type for a repository-relative path."""

    path = Path(relative)
    if relative == "AGENTS.md":
        return "Root"
    if not path.parts:
        return None
    top = path.parts[0]
    if top == "core" and path.suffix == ".md":
        return "Core"
    if top == "agents" and relative.endswith(".agent.md"):
        return "Agent"
    if top == "skills" and path.name == "SKILL.md":
        return "Skill"
    if top == "workflows" and (
        relative.endswith(".workflow.md") or path.name == "WORKFLOW.md"
    ):
        return "Workflow"
    if top == "instructions" and (
        relative.endswith(".instructions.md") or path.name == "INSTRUCTIONS.md"
    ):
        return "Instruction"
    if top == "references" and path.suffix == ".md":
        return "Reference"
    return None


def worktree_sources(root: Path) -> dict[str, bytes]:
    sources: dict[str, bytes] = {}
    candidates = [root / "AGENTS.md"]
    for directory in (
        "core",
        "agents",
        "skills",
        "workflows",
        "instructions",
        "references",
    ):
        base = root / directory
        if base.is_dir():
            candidates.extend(path for path in base.glob("**/*") if path.is_file())
    for path in sorted(set(candidates)):
        if not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        if classify_canonical_path(relative) is not None:
            sources[relative] = path.read_bytes()
    return sources


def git_sources(root: Path, ref: str) -> dict[str, bytes]:
    listed = subprocess.run(
        [
            "git",
            "ls-tree",
            "-r",
            "--name-only",
            ref,
            "--",
            "AGENTS.md",
            "core",
            "agents",
            "skills",
            "workflows",
            "instructions",
            "references",
        ],
        cwd=root,
        capture_output=True,
        check=False,
        timeout=30,
    )
    if listed.returncode != 0:
        detail = listed.stderr.decode("utf-8", errors="replace").strip()
        raise ContextEfficiencyError(f"cannot inspect Git ref {ref!r}: {detail}")
    sources: dict[str, bytes] = {}
    for relative in listed.stdout.decode("utf-8").splitlines():
        if classify_canonical_path(relative) is None:
            continue
        shown = subprocess.run(
            ["git", "show", f"{ref}:{relative}"],
            cwd=root,
            capture_output=True,
            check=False,
            timeout=30,
        )
        if shown.returncode != 0:
            detail = shown.stderr.decode("utf-8", errors="replace").strip()
            raise ContextEfficiencyError(
                f"cannot read {relative!r} from Git ref {ref!r}: {detail}"
            )
        sources[relative] = shown.stdout
    return sources


def token_counter(mode: str) -> tuple[Callable[[str], int], str]:
    if mode not in {"estimate", "tiktoken"}:
        raise ContextEfficiencyError(f"unknown token counting mode: {mode}")
    if mode == "tiktoken":
        try:
            import tiktoken  # type: ignore[import-not-found]
        except ImportError:
            return (
                lambda text: math.ceil(len(text) / 4),
                "character estimate (~4 characters/token; tiktoken unavailable)",
            )
        encoding = tiktoken.get_encoding("o200k_base")
        return lambda text: len(encoding.encode(text)), "tiktoken o200k_base"
    return lambda text: math.ceil(len(text) / 4), "character estimate (~4 characters/token)"


def measure_sources(
    sources: dict[str, bytes], *, tokenizer: str = "estimate"
) -> tuple[list[ContextMetric], str]:
    count_tokens, method = token_counter(tokenizer)
    metrics: list[ContextMetric] = []
    for relative, raw in sorted(sources.items()):
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ContextEfficiencyError(
                f"canonical context is not valid UTF-8: {relative}: {exc}"
            ) from exc
        capability_type = classify_canonical_path(relative)
        if capability_type is None:
            continue
        metrics.append(
            ContextMetric(
                path=relative,
                capability_type=capability_type,
                bytes=len(raw),
                characters=len(text),
                lines=len(text.splitlines()),
                estimated_tokens=count_tokens(text),
                content_hash=hashlib.sha256(raw).hexdigest(),
            )
        )
    return metrics, method


def _normalize_block(text: str) -> str:
    return " ".join(text.lower().split())


def _substantial_blocks(relative: str, text: str) -> Iterable[tuple[str, int, str]]:
    normalized_file = _normalize_block(text)
    if len(normalized_file) >= 300:
        yield "file", 1, normalized_file

    lines = text.splitlines()
    starts = [index for index, line in enumerate(lines) if HEADING_PATTERN.match(line)]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        normalized = _normalize_block("\n".join(lines[start:end]))
        if len(normalized) >= 240:
            yield "section", start + 1, normalized

    cursor = 0
    for paragraph in re.split(r"\n\s*\n", text):
        start = text.find(paragraph, cursor)
        cursor = max(cursor, start + len(paragraph))
        normalized = _normalize_block(paragraph)
        if len(normalized) >= 240:
            line = text.count("\n", 0, max(start, 0)) + 1
            yield "paragraph", line, normalized


def detect_duplicates(sources: dict[str, bytes]) -> list[DuplicateFinding]:
    grouped: dict[tuple[str, str], list[tuple[str, int, int]]] = defaultdict(list)
    for relative, raw in sorted(sources.items()):
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        for block_type, line, normalized in _substantial_blocks(relative, text):
            digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
            grouped[(block_type, digest)].append((relative, line, len(normalized)))

    findings: list[DuplicateFinding] = []
    for (block_type, digest), matches in sorted(grouped.items()):
        locations = tuple(f"{path}:{line}" for path, line, _ in matches)
        if len(locations) < 2:
            continue
        findings.append(
            DuplicateFinding(
                block_type=block_type,
                normalized_characters=matches[0][2],
                content_hash=digest,
                locations=locations,
            )
        )
    return sorted(
        findings,
        key=lambda item: (-item.normalized_characters, item.block_type, item.locations),
    )


def build_snapshot(
    sources: dict[str, bytes], *, tokenizer: str = "estimate"
) -> dict[str, object]:
    metrics, method = measure_sources(sources, tokenizer=tokenizer)
    totals: dict[str, dict[str, int]] = defaultdict(
        lambda: {"files": 0, "bytes": 0, "characters": 0, "lines": 0, "estimated_tokens": 0}
    )
    for metric in metrics:
        row = totals[metric.capability_type]
        row["files"] += 1
        row["bytes"] += metric.bytes
        row["characters"] += metric.characters
        row["lines"] += metric.lines
        row["estimated_tokens"] += metric.estimated_tokens
    total = {
        key: sum(getattr(metric, key) for metric in metrics)
        for key in ("bytes", "characters", "lines", "estimated_tokens")
    }
    total["files"] = len(metrics)
    default_candidates = [metric for metric in metrics if metric.capability_type == "Root"]
    return {
        "token_method": method,
        "total": total,
        "totals_by_type": dict(sorted(totals.items())),
        "default_context_candidates": [asdict(metric) for metric in default_candidates],
        "files": [asdict(metric) for metric in metrics],
        "duplicates": [asdict(item) for item in detect_duplicates(sources)],
    }


def compare_snapshots(
    baseline: dict[str, object], current: dict[str, object]
) -> dict[str, object]:
    def delta_rows(
        before_rows: dict[str, dict[str, int]], after_rows: dict[str, dict[str, int]]
    ) -> list[dict[str, object]]:
        result: list[dict[str, object]] = []
        for name in sorted(set(before_rows) | set(after_rows)):
            before = before_rows.get(name, {})
            after = after_rows.get(name, {})
            result.append(
                {
                    "name": name,
                    "before": before,
                    "after": after,
                    "delta": {
                        key: after.get(key, 0) - before.get(key, 0)
                        for key in ("files", "bytes", "characters", "lines", "estimated_tokens")
                    },
                }
            )
        return result

    before_files = {
        row["path"]: row for row in baseline.get("files", []) if isinstance(row, dict)
    }
    after_files = {
        row["path"]: row for row in current.get("files", []) if isinstance(row, dict)
    }
    before_types = baseline.get("totals_by_type", {})
    after_types = current.get("totals_by_type", {})
    return {
        "total": delta_rows(
            {"canonical": baseline.get("total", {})},
            {"canonical": current.get("total", {})},
        )[0],
        "types": delta_rows(before_types, after_types),
        "files": delta_rows(before_files, after_files),
        "duplicate_blocks": {
            "before": len(baseline.get("duplicates", [])),
            "after": len(current.get("duplicates", [])),
            "delta": len(current.get("duplicates", []))
            - len(baseline.get("duplicates", [])),
        },
    }


def _terms(value: str) -> set[str]:
    return {
        token
        for token in TOKEN_PATTERN.findall(value.lower())
        if token not in STOP_WORDS and len(token) > 1
    }


def _score(query: str, candidate: str) -> tuple[int, int]:
    query_terms = _terms(query)
    candidate_terms = _terms(candidate)
    return len(query_terms & candidate_terms), -len(candidate_terms)


def _frontmatter(path: Path) -> tuple[dict[str, str], bytes]:
    raw_lines: list[bytes] = []
    with path.open("rb") as handle:
        first = handle.readline()
        raw_lines.append(first)
        if first.strip() != b"---":
            raise ContextEfficiencyError(f"fixture capability has no frontmatter: {path}")
        for line in handle:
            raw_lines.append(line)
            if line.strip() == b"---":
                break
        else:
            raise ContextEfficiencyError(f"fixture capability frontmatter is unclosed: {path}")
    raw = b"".join(raw_lines)
    metadata: dict[str, str] = {}
    for line in raw.decode("utf-8").splitlines()[1:-1]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"\'')
    return metadata, raw


def _capability_fixture(root: Path, scenario: dict[str, object]) -> RetrievalResult:
    candidates = [str(item) for item in scenario["candidates"]]
    inspected_bytes = 0
    inspected_characters = 0
    ranked: list[tuple[tuple[int, int], str, str]] = []
    for relative in candidates:
        metadata, raw = _frontmatter(root / relative)
        inspected_bytes += len(raw)
        inspected_characters += len(raw.decode("utf-8"))
        name = metadata.get("name", "")
        candidate = f"{name} {metadata.get('description', '')}"
        ranked.append((_score(str(scenario["query"]), candidate), relative, name))
    _, selected, name = max(ranked)
    selected_raw = (root / selected).read_bytes()
    expected = tuple(str(item) for item in scenario["expected_paths"])
    output = json.dumps({"selected": selected, "name": name}, sort_keys=True).encode()
    context_bytes = inspected_bytes + len(selected_raw)
    context_characters = inspected_characters + len(selected_raw.decode("utf-8"))
    return RetrievalResult(
        scenario=str(scenario["id"]),
        successful=(selected,) == expected,
        context_bytes=context_bytes,
        estimated_context_tokens=math.ceil(context_characters / 4),
        files_selected=1,
        capabilities_selected=(name,),
        references_selected=(),
        tool_output_bytes=len(output),
        agents_invoked=0,
        candidates_inspected=len(candidates),
        selected_paths=(selected,),
        expected_paths=expected,
    )


def _reference_fixture(root: Path, scenario: dict[str, object]) -> RetrievalResult:
    skill = str(scenario["skill"])
    skill_raw = (root / skill).read_bytes()
    skill_text = skill_raw.decode("utf-8")
    skill_metadata, _ = _frontmatter(root / skill)
    candidates: list[tuple[tuple[int, int], str]] = []
    for line in skill_text.splitlines():
        match = REFERENCE_LINK.search(line)
        if not match:
            continue
        target = (Path(skill).parent / match.group(1)).as_posix()
        candidates.append((_score(str(scenario["query"]), f"{line} {target}"), target))
    if not candidates:
        raise ContextEfficiencyError(f"fixture Skill exposes no conditional References: {skill}")
    _, selected = max(candidates)
    reference_raw = (root / selected).read_bytes()
    expected = tuple(str(item) for item in scenario["expected_paths"])
    output = json.dumps({"selected": selected}, sort_keys=True).encode()
    context_bytes = len(skill_raw) + len(reference_raw)
    context_characters = len(skill_raw.decode("utf-8")) + len(reference_raw.decode("utf-8"))
    return RetrievalResult(
        scenario=str(scenario["id"]),
        successful=(selected,) == expected,
        context_bytes=context_bytes,
        estimated_context_tokens=math.ceil(context_characters / 4),
        files_selected=2,
        capabilities_selected=(skill_metadata.get("name", Path(skill).parent.name),),
        references_selected=(selected,),
        tool_output_bytes=len(output),
        agents_invoked=0,
        candidates_inspected=len(candidates) + 1,
        selected_paths=(skill, selected),
        expected_paths=(skill, *expected),
    )


def _search_fixture(root: Path, scenario: dict[str, object]) -> RetrievalResult:
    repository = root / str(scenario["repository"])
    query = str(scenario["query"])
    matches: list[str] = []
    output_lines: list[str] = []
    candidates = 0
    for path in sorted(item for item in repository.glob("**/*") if item.is_file()):
        candidates += 1
        text = path.read_text(encoding="utf-8")
        selected = False
        for number, line in enumerate(text.splitlines(), start=1):
            if query in line:
                relative = path.relative_to(root).as_posix()
                output_lines.append(f"{relative}:{number}:{line.strip()}")
                selected = True
        if selected:
            matches.append(path.relative_to(root).as_posix())
    expected = tuple(str(item) for item in scenario["expected_paths"])
    output = "\n".join(output_lines).encode("utf-8")
    return RetrievalResult(
        scenario=str(scenario["id"]),
        successful=tuple(matches) == expected,
        context_bytes=len(output),
        estimated_context_tokens=math.ceil(len(output.decode("utf-8")) / 4),
        files_selected=len(matches),
        capabilities_selected=(),
        references_selected=(),
        tool_output_bytes=len(output),
        agents_invoked=0,
        candidates_inspected=candidates,
        selected_paths=tuple(matches),
        expected_paths=expected,
    )


def run_retrieval_fixtures(fixture_root: Path) -> list[RetrievalResult]:
    manifest_path = fixture_root / "scenarios.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ContextEfficiencyError(f"invalid retrieval fixture manifest: {exc}") from exc
    runners = {
        "capability-discovery": _capability_fixture,
        "reference-loading": _reference_fixture,
        "search-scope": _search_fixture,
    }
    results: list[RetrievalResult] = []
    for scenario in manifest.get("scenarios", []):
        kind = scenario.get("kind")
        if kind not in runners:
            raise ContextEfficiencyError(f"unknown retrieval fixture kind: {kind!r}")
        results.append(runners[kind](fixture_root, scenario))
    if not results:
        raise ContextEfficiencyError("retrieval fixture manifest has no scenarios")
    return results


def validate_context_efficiency(root: Path):
    """Return static checks without imposing arbitrary context-size limits."""

    from .contracts import Report

    report = Report()
    sources = worktree_sources(root)
    try:
        metrics, _ = measure_sources(sources)
    except ContextEfficiencyError as exc:
        report.check(False, str(exc))
        return report.normalize()
    report.check(bool(metrics), "canonical context inventory is empty")

    duplicates = detect_duplicates(sources)
    report.warn(
        not duplicates,
        f"canonical context contains {len(duplicates)} substantial exact duplicate block(s)",
    )
    metric_type = {metric.path: metric.capability_type for metric in metrics}
    for finding in duplicates:
        types = {metric_type.get(location.rsplit(":", 1)[0]) for location in finding.locations}
        report.check(
            not ({"Skill", "Reference"} <= types),
            "a Skill repeats substantial exact Reference content: "
            + ", ".join(finding.locations),
        )

    for relative, raw in sources.items():
        if metric_type.get(relative) != "Skill":
            continue
        for line_number, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
            if REFERENCE_LINK.search(line):
                report.check(
                    bool(re.search(r"\b(when|if|only)\b", line, re.IGNORECASE)),
                    f"{relative}:{line_number}: Reference link is not conditionally disclosed",
                )

    fixture_root = root / "evals" / "fixtures" / "context-efficiency"
    try:
        results = run_retrieval_fixtures(fixture_root)
    except ContextEfficiencyError as exc:
        report.check(False, str(exc))
        return report.normalize()
    for result in results:
        report.check(result.successful, f"retrieval fixture failed: {result.scenario}")
        report.check(
            result.files_selected < result.candidates_inspected,
            f"retrieval fixture selected every candidate: {result.scenario}",
        )
    return report.normalize()
