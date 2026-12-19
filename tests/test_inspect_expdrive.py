"""Regression tests for the read-only EXPDRIVE inspector."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_inspector(path):
    return subprocess.run(
        [PYTHON, str(REPO / "tools" / "inspect_expdrive.py"), str(path)],
        capture_output=True,
        text=True,
        check=False,
    )


class InspectExpdriveTests(unittest.TestCase):
    def test_reports_storage_and_layout_without_modifying_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "360str2USB" / "config"
            folder.mkdir(parents=True)
            marker = folder / "keep.txt"
            marker.write_text("leave untouched", encoding="utf-8")
            result = run_inspector(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["mode"], "read-only")
            self.assertTrue(report["isDirectory"])
            self.assertGreater(report["storage"]["totalBytes"], 0)
            self.assertFalse(report["layoutComplete"])
            self.assertEqual(marker.read_text(encoding="utf-8"), "leave untouched")

    def test_missing_path_fails_and_is_not_created(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = Path(temp) / "not-a-drive"
            result = run_inspector(missing)
            self.assertEqual(result.returncode, 2)
            report = json.loads(result.stdout)
            self.assertFalse(report["exists"])
            self.assertFalse(missing.exists())

    def test_complete_layout_is_recognized(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative in (
                "360str2USB", "360str2USB/config", "360str2USB/downloads",
                "360str2USB/backups", "360str2USB/themes", "360str2USB/mods",
                "360str2USB/apps", "360str2USB/logs", "360str2USB/docs",
            ):
                (root / relative).mkdir(parents=True, exist_ok=True)
            result = run_inspector(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(json.loads(result.stdout)["layoutComplete"])


if __name__ == "__main__":
    unittest.main()
