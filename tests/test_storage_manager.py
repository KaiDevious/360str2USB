"""Regression tests for the read-only EXPDRIVE storage browser."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_manager(root):
    return subprocess.run(
        [PYTHON, str(REPO / "tools" / "storage_manager.py"), str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


class StorageManagerTests(unittest.TestCase):
    def test_lists_files_and_directories_without_modifying_them(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "360str2USB" / "downloads"
            folder.mkdir(parents=True)
            file = folder / "sample.txt"
            file.write_text("keep me", encoding="utf-8")
            result = run_manager(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["mode"], "read-only")
            self.assertTrue(report["exists"])
            self.assertTrue(any(e["path"].endswith("sample.txt") and e["sizeBytes"] == 7
                                for e in report["entries"]))
            self.assertEqual(file.read_text(encoding="utf-8"), "keep me")

    def test_missing_project_folder_returns_error_without_creating_it(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = run_manager(root)
            self.assertEqual(result.returncode, 2)
            self.assertFalse((root / "360str2USB").exists())
            self.assertFalse(json.loads(result.stdout)["exists"])

    def test_symlink_is_reported_without_following_target(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            project = root / "360str2USB"
            project.mkdir()
            outside = root / "outside.txt"
            outside.write_text("private", encoding="utf-8")
            link = project / "external-link"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable on this platform")
            result = run_manager(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            entries = json.loads(result.stdout)["entries"]
            entry = next(e for e in entries if e["path"].endswith("external-link"))
            self.assertEqual(entry["type"], "symlink")
            self.assertNotIn("private", result.stdout)


if __name__ == "__main__":
    unittest.main()
