#!/usr/bin/env python3
"""Run AgentOS contract checks and optional live capability evaluations."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from evals.lib.contracts import (  # noqa: E402
    ContractError,
    EvalFile,
    Report,
    canonical_types,
    validate_static,
)
from evals.lib.live import (  # noqa: E402
    LiveExecutionError,
    LiveOptions,
    run_behavioral_case,
    run_classification_case,
    run_trigger_case,
    runtime_version,
    target_for,
)


MODE_TO_KIND = {
    "trigger": "trigger",
    "routing": "classification",
    "behavioral": "behavioral",
}


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python evals/runners/run_evals.py --static
  python evals/runners/run_evals.py --routing
  python evals/runners/run_evals.py --routing --live --case architect-agent
  python evals/runners/run_evals.py --behavioral --live --capability agentos-design
""",
    )
    modes = ap.add_mutually_exclusive_group()
    modes.add_argument("--static", action="store_true", help="Tier 0 contract checks only")
    modes.add_argument("--trigger", action="store_true", help="Tier 1 trigger cases")
    modes.add_argument("--routing", action="store_true", help="Tier 2 classification cases")
    modes.add_argument("--behavioral", action="store_true", help="Tier 3 behavioral cases")
    modes.add_argument("--all", action="store_true", help="all tiers (default)")
    execution = ap.add_mutually_exclusive_group()
    execution.add_argument(
        "--live",
        action="store_true",
        help="execute selected Tier 1-3 cases with Codex; may spend tokens",
    )
    execution.add_argument(
        "--baseline",
        action="store_true",
        help="compare without the capability (represented but not yet safely executable)",
    )
    ap.add_argument("--dry-run", action="store_true", help="plan live calls without executing them")
    ap.add_argument("--capability", help="run one capability name")
    ap.add_argument("--case", dest="case_id", help="run one case id")
    ap.add_argument("--model", help="Codex model override; default uses configured runtime model")
    ap.add_argument("--codex", default="codex", help="Codex executable (default: codex)")
    ap.add_argument(
        "--timeout",
        type=int,
        default=300,
        metavar="SECONDS",
        help="timeout per live model call (default: 300)",
    )
    return ap


def selected_mode(args: argparse.Namespace) -> str:
    if args.static:
        return "static"
    if args.trigger:
        return "trigger"
    if args.routing:
        return "routing"
    if args.behavioral:
        return "behavioral"
    return "all"


def print_report(report: Report) -> None:
    status = "PASS" if not report.errors else "FAIL"
    print(f"Tier 0 / contract: {status} ({report.checks} checks)")
    for warning in report.warnings:
        print(f"  WARN  {warning}")
    for error in report.errors:
        print(f"  FAIL  {error}")


def selected_eval_files(
    eval_files: list[EvalFile], mode: str, capability: str | None
) -> list[EvalFile]:
    kinds = set(MODE_TO_KIND.values()) if mode == "all" else {MODE_TO_KIND[mode]}
    selected = [item for item in eval_files if item.data.get("kind") in kinds]
    if capability:
        selected = [
            item for item in selected if item.data.get("capability", {}).get("name") == capability
        ]
    return selected


def case_inventory(
    files: list[EvalFile], case_id: str | None
) -> list[tuple[EvalFile, dict[str, Any]]]:
    inventory: list[tuple[EvalFile, dict[str, Any]]] = []
    for eval_file in files:
        for case in eval_file.data["cases"]:
            if case_id is None or case["id"] == case_id:
                inventory.append((eval_file, case))
    return inventory


def print_offline_contracts(inventory: list[tuple[EvalFile, dict[str, Any]]]) -> None:
    counts: dict[str, int] = {}
    for eval_file, _ in inventory:
        kind = eval_file.data["kind"]
        counts[kind] = counts.get(kind, 0) + 1
    print("\nTier 1-3 case contracts: PASS")
    for kind in sorted(counts):
        print(f"  {kind}: {counts[kind]} case(s) defined")
    print("  Outcome: deferred — use --live for observed model behavior")


def git_commit(root: Path) -> str | None:
    completed = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    return completed.stdout.strip() if completed.returncode == 0 else None


def safe_command(command: list[str]) -> list[str]:
    if not command:
        return []
    result = list(command)
    result[-1] = f"<prompt: {len(result[-1])} characters>"
    return result


def run_live(
    root: Path,
    files: list[EvalFile],
    inventory: list[tuple[EvalFile, dict[str, Any]]],
    capabilities: list[Any],
    args: argparse.Namespace,
    mode: str,
) -> tuple[list[dict[str, Any]], str]:
    options = LiveOptions(
        executable=args.codex,
        model=args.model,
        timeout_seconds=args.timeout,
        dry_run=args.dry_run,
    )
    version = runtime_version(args.codex)
    type_names = canonical_types(root)
    results: list[dict[str, Any]] = []
    for eval_file, case in inventory:
        target = target_for(eval_file, capabilities)
        print(f"  RUN   {target.name}/{case['id']}")
        try:
            if eval_file.data["kind"] == "trigger":
                outcome = run_trigger_case(root, case, target, capabilities, options)
            elif eval_file.data["kind"] == "classification":
                outcome = run_classification_case(
                    root,
                    case,
                    target,
                    eval_file.data["source_contract"],
                    type_names,
                    options,
                )
            else:
                outcome = run_behavioral_case(root, case, target, options)
        except (LiveExecutionError, OSError, subprocess.SubprocessError) as exc:
            outcome = {
                "status": "execution_error",
                "evidence_strength": "none",
                "error": str(exc),
            }
        if outcome.get("status") == "planned" and "command" in outcome:
            outcome["command"] = safe_command(outcome["command"])
        results.append(
            {
                "case_file": eval_file.relative_path,
                "case_id": case["id"],
                "capability": target.name,
                "tier": eval_file.data["kind"],
                **outcome,
            }
        )
        print(f"        {outcome['status'].upper()}")

    payload = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "git_commit": git_commit(root),
        "runtime": {
            "name": "codex",
            "version": version,
            "model": args.model or "configured-default",
        },
        "mode": mode,
        "dry_run": args.dry_run,
        "cases": results,
        "summary": {
            status: sum(1 for item in results if item["status"] == status)
            for status in ("pass", "fail", "execution_error", "planned")
        },
    }
    if args.dry_run:
        return results, ""
    results_dir = root / "evals" / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = results_dir / f"{stamp}-{mode}-codex.json"
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return results, path.relative_to(root).as_posix()


def main() -> int:
    args = parser().parse_args()
    mode = selected_mode(args)
    if args.timeout < 1:
        print("ERROR: --timeout must be positive", file=sys.stderr)
        return 2
    if args.live and mode == "static":
        print("ERROR: --live cannot be combined with --static", file=sys.stderr)
        return 2
    if args.dry_run and not args.live:
        print("ERROR: --dry-run requires --live", file=sys.stderr)
        return 2
    if args.baseline:
        print(
            "ERROR: baseline execution is intentionally deferred: this Codex runtime "
            "does not document a switch that disables user-scoped skill discovery, so "
            "a without-capability run cannot yet be isolated reliably.",
            file=sys.stderr,
        )
        return 2

    try:
        report, capabilities, eval_files = validate_static(REPOSITORY_ROOT)
    except ContractError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print_report(report)
    if report.errors:
        return 1
    if mode == "static":
        return 0

    files = selected_eval_files(eval_files, mode, args.capability)
    inventory = case_inventory(files, args.case_id)
    if not files:
        print("ERROR: no eval files matched the requested filters", file=sys.stderr)
        return 2
    if not inventory:
        print("ERROR: no eval cases matched the requested filters", file=sys.stderr)
        return 2
    if not args.live:
        print_offline_contracts(inventory)
        return 0

    print(f"\nLive execution via {args.codex} ({len(inventory)} case(s))")
    results, result_path = run_live(
        REPOSITORY_ROOT,
        files,
        inventory,
        capabilities,
        args,
        mode,
    )
    if result_path:
        print(f"\nResults: {result_path}")
    return 1 if any(item["status"] in {"fail", "execution_error"} for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
