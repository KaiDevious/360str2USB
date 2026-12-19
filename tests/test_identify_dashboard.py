"""Unit tests for the read-only dashboard hash identifier."""
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "identify_dashboard.py"
SPEC = importlib.util.spec_from_file_location("identify_dashboard", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class DashboardIdentifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.sample = self.root / "dash.xex"
        self.sample.write_bytes(b"XEX2-test-fixture")
        self.digest = hashlib.sha256(self.sample.read_bytes()).hexdigest()
        self.catalog = self.root / "catalog.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_catalog(self, references):
        self.catalog.write_text(json.dumps({
            "schemaVersion": 1,
            "references": references,
        }), encoding="utf-8")

    def valid_entry(self, digest=None, **overrides):
        entry = {
            "sha256": digest or self.digest,
            "generation": "17559",
            "dashboardVersion": "2.0.17559.0",
            "fileName": "dash.xex",
            "source": "test fixture",
            "verified": True,
        }
        entry.update(overrides)
        return entry

    def test_empty_catalog_is_valid(self):
        self.write_catalog([])
        self.assertEqual(MODULE.load_catalog(self.catalog), [])

    def test_exact_digest_matches_fixture(self):
        self.write_catalog([self.valid_entry()])
        self.assertEqual(MODULE.sha256_file(self.sample), self.digest)
        self.assertEqual(MODULE.load_catalog(self.catalog)[0]["generation"], "17559")

    def test_unverified_entry_is_rejected(self):
        self.write_catalog([self.valid_entry(verified=False)])
        with self.assertRaises(SystemExit):
            MODULE.load_catalog(self.catalog)

    def test_malformed_digest_is_rejected(self):
        self.write_catalog([self.valid_entry(digest="not-a-hash")])
        with self.assertRaises(SystemExit):
            MODULE.load_catalog(self.catalog)

    def test_duplicate_digest_is_rejected(self):
        self.write_catalog([self.valid_entry(), self.valid_entry()])
        with self.assertRaises(SystemExit):
            MODULE.load_catalog(self.catalog)

    def test_unknown_generation_is_rejected(self):
        self.write_catalog([self.valid_entry(generation="unknown")])
        with self.assertRaises(SystemExit):
            MODULE.load_catalog(self.catalog)


if __name__ == "__main__":
    unittest.main()
