from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from evals.lib.contracts import (
    discover_eval_files,
    load_json,
    validate_schema,
    validate_static,
)


ROOT = Path(__file__).resolve().parents[2]


class ContractTests(unittest.TestCase):
    def test_checked_in_static_suite_is_green(self) -> None:
        report, capabilities, eval_files = validate_static(ROOT)

        self.assertEqual([], report.errors)
        self.assertEqual([], report.warnings)
        self.assertEqual(
            {
                "agentos-architect",
                "agentos-context-engineer",
                "agentos-frontend-engineer",
                "agentos-seo-copywriter",
                "agentos-ui-ux-designer",
                "agentos-design",
                "context-discovery",
                "context-efficiency-audit",
                "frontend-accessibility",
                "frontend-code-review",
                "frontend-delivery",
                "frontend-implementation",
                "frontend-performance",
                "interface-asset-production",
                "interface-design",
                "interface-design-delivery",
                "interface-design-handoff",
                "interface-evaluation",
                "seo-copywriting",
                "web-platform-compatibility",
            },
            {capability.name for capability in capabilities},
        )
        self.assertEqual(35, len(eval_files))

    def test_static_validation_is_deterministic(self) -> None:
        first, _, _ = validate_static(ROOT)
        second, _, _ = validate_static(ROOT)

        self.assertEqual(first.checks, second.checks)
        self.assertEqual(first.errors, second.errors)
        self.assertEqual(first.warnings, second.warnings)

    def test_malformed_json_reports_location(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            cases = Path(raw)
            (cases / "broken.json").write_text('{"kind":', encoding="utf-8")

            files, report = discover_eval_files(ROOT, cases)

        self.assertEqual([], files)
        self.assertEqual(1, len(report.errors))
        self.assertIn("invalid JSON at line 1, column 9", report.errors[0])

    def test_eval_schema_rejects_unknown_fields(self) -> None:
        source = ROOT / "evals/cases/skills/agentos-design/triggers.json"
        data = json.loads(source.read_text(encoding="utf-8"))
        data["unexpected"] = True
        schema = load_json(ROOT / "evals/schemas/eval-file.schema.json")

        errors = validate_schema(data, schema)

        self.assertTrue(any("unknown property 'unexpected'" in error for error in errors))

    def test_eval_schema_rejects_empty_behavioral_expectations(self) -> None:
        source = ROOT / "evals/cases/skills/agentos-design/behavioral.json"
        data = json.loads(source.read_text(encoding="utf-8"))
        data["cases"][0]["expectations"] = []
        schema = load_json(ROOT / "evals/schemas/eval-file.schema.json")

        errors = validate_schema(data, schema)

        self.assertTrue(any("expected at least 1 item" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
