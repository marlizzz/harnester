import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECK = Path(__file__).resolve().parents[1] / "skills/hst-discover/check-profile.py"


class ProjectProfileTests(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name)
        self.runtime = self.root / ".harnester"
        self.runtime.mkdir()
        self.profile = self.runtime / "project.json"

    def check(self, status, message=""):
        result = subprocess.run(
            [sys.executable, str(CHECK), str(self.root)],
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=5,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertIn(message, result.stderr)

    def test_reuses_profile_with_optional_fields_and_extensions(self):
        self.profile.write_text(json.dumps({
            "version": 1,
            "dependencies": {"manifests": ["apps/*/manifest.toml"]},
            "commands": {"test": "touch command-ran"},
            "components": {"app": {"other": True}},
        }), encoding="utf-8")
        original = self.profile.read_bytes()
        self.check(0)
        (self.root / "app.py").write_text("print('changed')", encoding="utf-8")
        self.check(0)
        self.assertEqual(self.profile.read_bytes(), original)
        self.assertFalse((self.root / "command-ran").exists())

    def test_accepts_minimal_version_one_profile(self):
        self.profile.write_text('{"version": 1}', encoding="utf-8")
        self.check(0)

    def test_reports_missing_profile_without_creating_one(self):
        self.check(1, "Missing profile")
        self.assertFalse(self.profile.exists())

    def test_rejects_bad_json_and_invalid_known_fields_without_writing(self):
        for contents, error in (
            ("{", "Invalid profile"),
            ("[]", "profile must be an object"),
            ('{"version": true}', "profile.version"),
            ('{"version": 2}', "profile.version"),
            ('{"version": 1, "stack": []}', "profile.stack"),
            ('{"version": 1, "services": ["db", 1]}', "profile.services"),
            ('{"version": 1, "commands": {"test": []}}', "profile.commands.test"),
        ):
            with self.subTest(contents=contents):
                self.profile.write_text(contents, encoding="utf-8")
                self.check(1, error)
                self.assertEqual(self.profile.read_text(encoding="utf-8"), contents)

    def test_reports_symlinked_profile_and_runtime_as_unsafe(self):
        self.profile.symlink_to(self.root / "missing.json")
        self.check(2, "Unsafe profile path")
        self.profile.unlink()
        self.runtime.rmdir()
        self.runtime.symlink_to(self.root / "missing", target_is_directory=True)
        self.check(2, "Unsafe profile path")
