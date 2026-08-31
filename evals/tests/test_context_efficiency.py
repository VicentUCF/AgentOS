from __future__ import annotations

import unittest
from pathlib import Path

from evals.lib.context_efficiency import (
    build_snapshot,
    compare_snapshots,
    detect_duplicates,
    measure_sources,
    run_retrieval_fixtures,
)


ROOT = Path(__file__).resolve().parents[2]


class ContextEfficiencyTests(unittest.TestCase):
    def test_measurement_reports_generated_metrics(self) -> None:
        raw = b"# Rules\n\nKeep context focused.\n"

        metrics, method = measure_sources({"core/example.md": raw})

        self.assertEqual(1, len(metrics))
        metric = metrics[0]
        self.assertEqual("Core", metric.capability_type)
        self.assertEqual(len(raw), metric.bytes)
        self.assertEqual(3, metric.lines)
        self.assertGreater(metric.estimated_tokens, 0)
        self.assertEqual(64, len(metric.content_hash))
        self.assertIn("estimate", method)

    def test_snapshot_comparison_detects_context_growth(self) -> None:
        before = build_snapshot({"AGENTS.md": b"# Project\n"})
        after = build_snapshot(
            {
                "AGENTS.md": b"# Project\n\nMore global context.\n",
                "core/example.md": b"# Example\n",
            }
        )

        comparison = compare_snapshots(before, after)

        self.assertGreater(comparison["total"]["delta"]["bytes"], 0)
        self.assertTrue(
            any(
                row["name"] == "Core" and row["delta"]["files"] == 1
                for row in comparison["types"]
            )
        )

    def test_substantial_exact_duplication_is_detected(self) -> None:
        block = "## Repeated\n\n" + ("same canonical guidance " * 20) + "\n"
        findings = detect_duplicates(
            {
                "core/one.md": block.encode(),
                "skills/example/SKILL.md": block.encode(),
            }
        )

        self.assertTrue(findings)
        self.assertTrue(
            any(
                {"core/one.md:1", "skills/example/SKILL.md:1"}
                <= set(finding.locations)
                for finding in findings
            )
        )

    def test_retrieval_fixtures_select_only_relevant_context(self) -> None:
        results = run_retrieval_fixtures(ROOT / "evals/fixtures/context-efficiency")

        self.assertEqual(3, len(results))
        self.assertTrue(all(result.successful for result in results))
        self.assertTrue(
            all(result.files_selected < result.candidates_inspected for result in results)
        )
        self.assertEqual(
            ("reference-skill/references/oauth.md",),
            next(
                result.references_selected
                for result in results
                if result.scenario == "conditional-reference-loading"
            ),
        )


if __name__ == "__main__":
    unittest.main()
