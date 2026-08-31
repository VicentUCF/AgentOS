#!/usr/bin/env python3

from __future__ import annotations

import os
import runpy
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path


ADAPTER_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ADAPTER_ROOT / "scripts" / "adapter.py"
REPOSITORY_ROOT = ADAPTER_ROOT.parents[1]
SKILL_SOURCE = REPOSITORY_ROOT / "skills" / "engineering" / "agent-ecosystem-design"
ADAPTER_NAMESPACE = runpy.run_path(str(SCRIPT))
AdapterError = ADAPTER_NAMESPACE["AdapterError"]
validate_agent_name = ADAPTER_NAMESPACE["validate_agent_name"]


class AdapterIntegrationTests(unittest.TestCase):
    def run_adapter(self, home: Path, command: str) -> subprocess.CompletedProcess[str]:
        environment = os.environ.copy()
        environment["HOME"] = str(home)
        return subprocess.run(
            ["python3", str(SCRIPT), command],
            text=True,
            capture_output=True,
            env=environment,
            check=False,
        )

    def test_agent_name_requires_agent_os_prefix(self) -> None:
        path = Path("agents/engineering/example.agent.md")
        validate_agent_name("agent-os-architect", path)

        with self.assertRaisesRegex(AdapterError, "agent-os-<role>"):
            validate_agent_name("custom-architect", path)

        with self.assertRaisesRegex(AdapterError, "agent-os-<role>"):
            validate_agent_name("agent-os-", path)

    def test_sync_is_idempotent_and_doctor_validates_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            first = self.run_adapter(home, "sync")
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)

            skill = home / ".agents" / "skills" / "agent-ecosystem-design"
            agent = home / ".codex" / "agents" / "agent-os-architect.toml"
            self.assertTrue(skill.is_symlink())
            self.assertEqual(skill.resolve(), SKILL_SOURCE.resolve())
            parsed = tomllib.loads(agent.read_text(encoding="utf-8"))
            self.assertEqual(parsed["name"], "agent-os-architect")
            self.assertIn("agent-ecosystem-design", parsed["developer_instructions"])

            before = (agent.stat().st_mtime_ns, agent.read_bytes(), os.readlink(skill))
            second = self.run_adapter(home, "sync")
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            after = (agent.stat().st_mtime_ns, agent.read_bytes(), os.readlink(skill))
            self.assertEqual(before, after)
            self.assertIn("KEEP skill agent-ecosystem-design", second.stdout)
            self.assertIn("KEEP agent agent-os-architect", second.stdout)

            checked = self.run_adapter(home, "doctor")
            self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)

            removed = self.run_adapter(home, "uninstall")
            self.assertEqual(removed.returncode, 0, removed.stdout + removed.stderr)
            self.assertFalse(os.path.lexists(skill))
            self.assertFalse(agent.exists())
            self.assertTrue((home / ".agents" / "skills").is_dir())
            self.assertTrue((home / ".codex" / "agents").is_dir())

    def test_sync_fails_before_writing_on_skill_collision(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            collision = home / ".agents" / "skills" / "agent-ecosystem-design"
            collision.mkdir(parents=True)
            marker = collision / "user-owned.txt"
            marker.write_text("keep", encoding="utf-8")

            result = self.run_adapter(home, "sync")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("skill collision", result.stderr)
            self.assertEqual(marker.read_text(encoding="utf-8"), "keep")
            self.assertFalse((home / ".codex" / "agents").exists())

    def test_sync_fails_before_writing_on_agent_collision(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            collision = home / ".codex" / "agents" / "agent-os-architect.toml"
            collision.parent.mkdir(parents=True)
            collision.write_text('name = "user-owned"\n', encoding="utf-8")

            result = self.run_adapter(home, "sync")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("agent collision", result.stderr)
            self.assertEqual(collision.read_text(encoding="utf-8"), 'name = "user-owned"\n')
            self.assertFalse((home / ".agents" / "skills").exists())

    def test_receipt_allows_stale_managed_link_repair(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            installed = self.run_adapter(home, "sync")
            self.assertEqual(installed.returncode, 0, installed.stdout + installed.stderr)

            skill = home / ".agents" / "skills" / "agent-ecosystem-design"
            receipt = (
                home
                / ".codex"
                / "agent-ecosystem-adapter"
                / "skill-links"
                / "agent-ecosystem-design.toml"
            )
            old_target = "/old/location/skills/engineering/agent-ecosystem-design"
            skill.unlink()
            skill.symlink_to(old_target)
            receipt_text = receipt.read_text(encoding="utf-8")
            receipt.write_text(
                receipt_text.replace(str(SKILL_SOURCE.resolve()), old_target), encoding="utf-8"
            )

            repaired = self.run_adapter(home, "sync")
            self.assertEqual(repaired.returncode, 0, repaired.stdout + repaired.stderr)
            self.assertIn("REPAIR skill agent-ecosystem-design", repaired.stdout)
            self.assertEqual(skill.resolve(), SKILL_SOURCE.resolve())

    def test_uninstall_leaves_link_when_ownership_no_longer_matches(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            installed = self.run_adapter(home, "sync")
            self.assertEqual(installed.returncode, 0, installed.stdout + installed.stderr)

            skill = home / ".agents" / "skills" / "agent-ecosystem-design"
            skill.unlink()
            skill.symlink_to("/unrelated/user-skill")

            checked = self.run_adapter(home, "doctor")
            self.assertNotEqual(checked.returncode, 0)
            self.assertIn("FAIL skill symlink does not resolve to canonical source", checked.stdout)

            removed = self.run_adapter(home, "uninstall")
            self.assertNotEqual(removed.returncode, 0)
            self.assertTrue(skill.is_symlink())
            self.assertEqual(os.readlink(skill), "/unrelated/user-skill")
            self.assertFalse(
                (home / ".codex" / "agents" / "agent-os-architect.toml").exists()
            )


if __name__ == "__main__":
    unittest.main()
