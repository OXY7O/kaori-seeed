"""Tests for build-only candidate packaging."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location(
    "package_candidate", Path(__file__).resolve().parents[2] / "scripts/package_candidate.py"
)
candidate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(candidate)


class CandidateTests(unittest.TestCase):
    def test_package_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build = root / "build"
            build.mkdir()
            (build / "kaori_seeed.bin").write_bytes(b"synthetic firmware")
            output = root / "candidate"
            candidate.package(build, output, "a" * 40, "espressif/idf@sha256:" + "b" * 64)
            self.assertEqual(
                json.loads((output / "build-evidence.json").read_text())["source_sha"], "a" * 40
            )
            for line in (output / "SHA256SUMS").read_text().splitlines():
                digest, name = line.split("  ", 1)
                self.assertEqual(hashlib.sha256((output / name).read_bytes()).hexdigest(), digest)

    def test_missing_binary_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                candidate.package(root, root / "candidate", "a" * 40, "espressif/idf@sha256:" + "b" * 64)

    def test_invalid_sha_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                candidate.package(root, root / "candidate", "main", "espressif/idf@sha256:" + "b" * 64)
