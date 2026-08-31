from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from evals.lib.live import _workspace_assertions


class LiveDeterministicTests(unittest.TestCase):
    def test_workspace_allowlist_and_preservation_failures_are_explicit(self) -> None:
        before = {
            "core/principles.md": "before-core",
            "skills/example/SKILL.md": "before-skill",
        }
        after = {
            "core/principles.md": "after-core",
            "skills/example/SKILL.md": "after-skill",
            "registry.json": "new-file",
        }
        case = {
            "allowed_changes": ["skills/**"],
            "preserve_paths": ["core/**"],
            "forbidden_paths": ["registry.json"],
        }

        failures = _workspace_assertions(
            case,
            before,
            after,
            ["core/principles.md", "registry.json", "skills/example/SKILL.md"],
        )

        self.assertEqual(3, len(failures))
        self.assertTrue(any("escaped allowed_changes" in failure for failure in failures))
        self.assertTrue(any("preserved paths changed" in failure for failure in failures))
        self.assertTrue(any("forbidden paths exist" in failure for failure in failures))


if __name__ == "__main__":
    unittest.main()
