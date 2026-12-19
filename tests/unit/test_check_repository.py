"""Regression tests for repository validation, isolated from the working tree."""
import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "check_repository", Path(__file__).resolve().parents[2] / "scripts/check_repository.py"
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class RepositoryValidationTests(unittest.TestCase):
    def test_missing_required_file_fails(self):
        with tempfile.TemporaryDirectory() as root, patch.object(
            validator, "ROOT", Path(root)
        ), patch.object(validator, "REQUIRED", ("README.md",)):
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(validator.main(), 1)

    def test_broken_link_fails(self):
        with tempfile.TemporaryDirectory() as root, patch.object(
            validator, "ROOT", Path(root)
        ), patch.object(validator, "REQUIRED", ("README.md",)):
            (Path(root) / "README.md").write_text("[missing](missing.md)", encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(validator.main(), 1)

    def test_valid_link_passes(self):
        with tempfile.TemporaryDirectory() as root, patch.object(
            validator, "ROOT", Path(root)
        ), patch.object(validator, "REQUIRED", ("README.md", "target.md")):
            (Path(root) / "README.md").write_text("[target](target.md)", encoding="utf-8")
            (Path(root) / "target.md").write_text("# Target", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(validator.main(), 0)


if __name__ == "__main__":
    unittest.main()
