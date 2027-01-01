"""Exercise startup gates through the CLI against a synthetic checkout."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class StartupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tool = Path(__file__).resolve().parents[1] / "tools/read-startup.py"
        cls.options = subprocess.check_output([sys.executable, tool, "--help"], text=True)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.tool = root / "engine/tools/read-startup.py"
        self.tool.parent.mkdir(parents=True)
        shutil.copyfile(Path(__file__).resolve().parents[1] / "tools/read-startup.py", self.tool)
        self.policy = root / "restrictions/restrictions.md"
        self.policy.parent.mkdir()
        self.policy.write_bytes(b"fixture")
        self.known = ["--known-policy", hashlib.sha256(b"fixture").hexdigest()]
        self.config = root / "config.toml"
        self.config.write_text("ai_core_enabled=true")
        workflow = root / "ORCHESTRATOR.md"
        workflow.write_text("sample")
        self.entry = root / "entry"
        self.entry.write_text(f"# Project workflow entry point\n{workflow}", encoding="utf8")
        self.project = root / "project"

    def read(self, *args, status=0):
        project = ["--project", self.project] if "--project" in self.options else []
        proc = subprocess.run([sys.executable, self.tool, *project, *args],
                              capture_output=True)
        self.assertEqual(proc.returncode, status, proc.stderr)
        return json.loads(proc.stdout) if proc.stdout else {}

    def test_explicit_entry(self):
        args = (*self.known, "--entry", self.entry)
        self.assertEqual(self.read(*args)["workflow"]["text"], "sample")
        self.entry.write_text("invalid")
        self.assertEqual(self.read(*args, status=1)["workflow"], "unavailable")

    def test_reuse(self):
        result = self.read(*self.known, "--workflow-in-context")
        self.assertEqual(result["workflow"], "reused")
        self.assertNotIn("text", result["policy"])

    def test_standard_entry(self):
        if "--installed" not in self.options:
            self.skipTest("CLI lacks --installed")
        import os
        from unittest.mock import patch

        home = self.entry.parent
        self.project.mkdir()
        pointer = home / ".project-workflow.md"
        with patch.dict(os.environ, HOME=str(home), USERPROFILE=str(home)):
            self.assertEqual(self.read("--installed")["workflow"], "apply_policy_first")
            self.assertEqual(self.read(*self.known, "--installed", status=1)["workflow"], "unavailable")
            shutil.copyfile(self.entry, pointer)
            self.assertEqual(self.read(*self.known, "--installed"),
                             self.read(*self.known, "--entry", self.entry))
            pointer.write_text("invalid")
            self.assertEqual(self.read(*self.known, "--installed", status=1)["workflow"], "unavailable")

    def test_policy_first(self):
        for args in ([], ["--known-policy", "stale"]):
            result = self.read(*args, "--entry", self.entry)
            self.assertEqual(result["workflow"], "apply_policy_first")
            self.assertNotIn("project", result)
        self.policy.unlink()
        self.assertEqual(self.read(*self.known, "--workflow-in-context", status=1), {})

    def test_disabled_never_reads_project(self):
        for value in ("", "false", '"true"', "invalid"):
            self.config.write_text("ai_core_enabled=" + value)
            result = self.read(*self.known, "--workflow-in-context")
            self.assertEqual(result["workflow"], "disabled")
            self.assertNotIn("project", result)

    def test_index_preserves_rules_and_flags_ambiguity(self):
        if "--project" not in self.options:
            self.skipTest("CLI lacks --project")
        path = self.project / "docs/WORKFLOWS.md"
        path.parent.mkdir(parents=True)
        entry = "## Checks\n**Rule:** When testing.\n**Skills:** fixture\n"
        path.write_text("# Workflows\n" + entry)
        def project():
            return self.read(*self.known, "--workflow-in-context")["project"]
        self.assertEqual(project()["heading_line_and_rule"], {"## Checks": [2, "When testing."]})
        for invalid in (entry + entry, entry + "except on Friday", "## Missing", entry * 3000):
            path.write_text(invalid)
            self.assertTrue(project()["read_full_map"])

    def test_precedence_and_long_override(self):
        if "--project" not in self.options:
            self.skipTest("CLI lacks --project")
        self.project.mkdir()
        (self.project / ".ai-core-override.md").write_text("fallback")
        result = self.read(*self.known, "--entry", self.entry)
        self.assertEqual(result["project"]["instructions"], "fallback")
        self.assertFalse(result["project"]["workflow_map"])
        primary = self.project / ".ai-core/override.md"
        primary.parent.mkdir()
        primary.write_text("preferred")
        (self.project / "docs").mkdir()
        (self.project / "docs/WORKFLOWS.md").touch()
        data = self.read(*self.known, "--workflow-in-context")["project"]
        self.assertTrue(data["workflow_map"])
        self.assertEqual(data["instructions"], "preferred")
        primary.write_text("x" * 4097)
        data = self.read(*self.known, "--workflow-in-context")["project"]
        self.assertNotIn("instructions", data)
        self.assertTrue(data["read_full_override_before_routing"])


if __name__ == "__main__":
    unittest.main()
