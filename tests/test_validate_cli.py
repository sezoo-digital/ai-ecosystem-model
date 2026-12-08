"""CLI smoke tests: the validator resolves its default paths from any directory."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_ecosystem.py"


class ValidatorDefaultsTests(unittest.TestCase):
    def run_validator(self, *args):
        with tempfile.TemporaryDirectory() as cwd:
            return subprocess.run(
                [sys.executable, str(SCRIPT), *args], cwd=cwd,
                capture_output=True, text=True, encoding="utf-8", errors="replace",
            )

    def test_defaults_resolve_from_any_directory(self):
        r = self.run_validator()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)

    def test_refs_requires_a_document(self):
        self.assertNotEqual(0, self.run_validator("--refs").returncode)