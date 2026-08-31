#!/usr/bin/env python3
"""Report AgentOS canonical context size, growth, duplication, and retrieval fixtures."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from evals.lib.context_efficiency import (  # noqa: E402
    ContextEfficiencyError,
    build_snapshot,
    compare_snapshots,
    git_sources,
    run_retrieval_fixtures,
    worktree_sources,
)


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--compare-ref",
        metavar="GIT_REF",
        help="compare the worktree with canonical context stored at this Git ref",
    )
    ap.add_argument(
        "--tokenizer",
        choices=("estimate", "tiktoken"),
        default="estimate",
        help="token counter; tiktoken falls back to the labelled estimate when unavailable",
    )
    ap.add_argument("--json", action="store_true", help="emit structured JSON")
    ap.add_argument(
        "--output",
        type=Path,
        help="also write the structured report to this path",
    )
    ap.add_argument(
        "--top",
        type=int,
        default=5,
        help="largest files shown per category (default: 5)",
    )
    return ap


def _format_delta(value: int) -> str:
    return f"{value:+,}"


def _print_snapshot(snapshot: dict[str, object], top: int) -> None:
    total = snapshot["total"]
    print("AgentOS context report")
    print(f"Token method: {snapshot['token_method']}")
    print(
        "Total canonical context: "
        f"{total['files']} files, {total['bytes']:,} bytes, "
        f"~{total['estimated_tokens']:,} tokens"
    )
    defaults = snapshot["default_context_candidates"]
    default_bytes = sum(row["bytes"] for row in defaults)
    default_tokens = sum(row["estimated_tokens"] for row in defaults)
    print(
        f"Default context candidates: {len(defaults)} file(s), "
        f"{default_bytes:,} bytes, ~{default_tokens:,} tokens"
    )

    files = snapshot["files"]
    by_type: dict[str, list[dict[str, object]]] = {}
    for row in files:
        by_type.setdefault(row["capability_type"], []).append(row)
    print("\nLargest canonical entrypoints")
    for kind in ("Root", "Core", "Agent", "Skill", "Instruction", "Workflow", "Reference"):
        rows = sorted(by_type.get(kind, []), key=lambda item: (-item["bytes"], item["path"]))
        print(f"  {kind}:")
        if not rows:
            print("    (none)")
            continue
        for row in rows[:top]:
            print(
                f"    {row['bytes']:>7,} B  ~{row['estimated_tokens']:>6,} tok  {row['path']}"
            )

    duplicates = snapshot["duplicates"]
    print(f"\nPotential substantial exact duplicates: {len(duplicates)}")
    for finding in duplicates[:top]:
        print(
            f"  {finding['block_type']} {finding['normalized_characters']:,} chars: "
            + ", ".join(finding["locations"])
        )


def _print_comparison(comparison: dict[str, object], ref: str) -> None:
    print(f"\nBaseline comparison: {ref} → worktree")
    total = comparison["total"]
    print(
        "  canonical total: "
        f"{total['before'].get('bytes', 0):,} → {total['after'].get('bytes', 0):,} bytes "
        f"({_format_delta(total['delta']['bytes'])}); "
        f"~{total['before'].get('estimated_tokens', 0):,} → "
        f"~{total['after'].get('estimated_tokens', 0):,} tokens "
        f"({_format_delta(total['delta']['estimated_tokens'])})"
    )
    for row in comparison["types"]:
        print(
            f"  {row['name']}: {row['before'].get('bytes', 0):,} → "
            f"{row['after'].get('bytes', 0):,} bytes "
            f"({_format_delta(row['delta']['bytes'])})"
        )
    changed_files = [
        row
        for row in comparison["files"]
        if row["delta"]["bytes"] or row["delta"]["estimated_tokens"]
    ]
    if changed_files:
        print("  changed entrypoints:")
        for row in changed_files:
            print(
                f"    {row['name']}: {row['before'].get('bytes', 0):,} → "
                f"{row['after'].get('bytes', 0):,} bytes "
                f"({_format_delta(row['delta']['bytes'])})"
            )
    duplicate = comparison["duplicate_blocks"]
    print(
        "  duplicate blocks: "
        f"{duplicate['before']} → {duplicate['after']} "
        f"({_format_delta(duplicate['delta'])})"
    )


def _print_retrieval(results: list[dict[str, object]]) -> None:
    print("\nRepresentative retrieval fixtures")
    for result in results:
        status = "PASS" if result["successful"] else "FAIL"
        print(
            f"  {status} {result['scenario']}: selected {result['files_selected']}/"
            f"{result['candidates_inspected']} item(s), "
            f"~{result['estimated_context_tokens']} context tokens, "
            f"{result['tool_output_bytes']} tool-output bytes"
        )
        print(f"       paths: {', '.join(result['selected_paths'])}")


def main() -> int:
    args = parser().parse_args()
    if args.top < 1:
        print("ERROR: --top must be positive", file=sys.stderr)
        return 2
    try:
        current = build_snapshot(
            worktree_sources(REPOSITORY_ROOT), tokenizer=args.tokenizer
        )
        baseline = None
        comparison = None
        if args.compare_ref:
            baseline = build_snapshot(
                git_sources(REPOSITORY_ROOT, args.compare_ref), tokenizer=args.tokenizer
            )
            comparison = compare_snapshots(baseline, current)
        retrieval = [
            result.as_dict()
            for result in run_retrieval_fixtures(
                REPOSITORY_ROOT / "evals" / "fixtures" / "context-efficiency"
            )
        ]
    except ContextEfficiencyError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    payload = {
        "current": current,
        "baseline_ref": args.compare_ref,
        "baseline": baseline,
        "comparison": comparison,
        "retrieval_fixtures": retrieval,
    }
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    if args.json:
        print(encoded, end="")
    else:
        _print_snapshot(current, args.top)
        if comparison is not None:
            _print_comparison(comparison, args.compare_ref)
        _print_retrieval(retrieval)
        if args.output:
            print(f"\nStructured report: {args.output}")
    return 1 if any(not result["successful"] for result in retrieval) else 0


if __name__ == "__main__":
    raise SystemExit(main())
