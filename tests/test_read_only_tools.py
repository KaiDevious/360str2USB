"""CLI regression tests for the read-only 360str2USB tools."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_tool(script, *args):
    return subprocess.run(
        [PYTHON, str(REPO / "tools" / script), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
    )


class InspectDashboardTests(unittest.TestCase):
    def test_detects_xex2_and_hashes_without_modifying_file(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "sample.xex"
            original = b"XEX2" + b"sample payload"
            source.write_bytes(original)

            result = run_tool("inspect_dashboard.py", source)

            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            item = report["files"][0]
            self.assertEqual(item["detected_format"], "Xbox 360 XEX2 executable")
            self.assertEqual(item["sha256"], hashlib.sha256(original).hexdigest())
            self.assertEqual(source.read_bytes(), original)
            self.assertEqual(report["mode"], "read-only")

    def test_identifies_stfs_as_package_not_executable(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "content"
            source.write_bytes(b"CON " + b"package")
            result = run_tool("inspect_dashboard.py", source)
            self.assertEqual(result.returncode, 0, result.stderr)
            item = json.loads(result.stdout)["files"][0]
            self.assertIn("CON package", item["detected_format"])
            self.assertTrue(any("not a dashboard executable" in note for note in item["notes"]))


class InventoryDashboardTests(unittest.TestCase):
    def test_inventory_reports_groups_and_exact_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sample = root / "blades" / "dash.xex"
            sample.parent.mkdir()
            sample.write_bytes(b"reference bytes")

            result = run_tool("inventory_dashboards.py", root)

            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["groups"]["blades"]["fileCount"], 1)
            self.assertEqual(
                report["groups"]["blades"]["files"][0]["sha256"],
                hashlib.sha256(b"reference bytes").hexdigest(),
            )
            self.assertEqual(report["groups"]["nxe"]["fileCount"], 0)
            self.assertEqual(sample.read_bytes(), b"reference bytes")


class ValidateUsbTests(unittest.TestCase):
    def make_layout(self, root):
        for relative in (
            "360str2USB",
            "360str2USB/config",
            "360str2USB/downloads",
            "360str2USB/backups",
            "360str2USB/themes",
            "360str2USB/mods",
            "360str2USB/apps",
            "360str2USB/logs",
            "360str2USB/docs",
        ):
            (root / relative).mkdir(parents=True, exist_ok=True)
        (root / "360str2USB/config/expdrive.json").write_text("{}", encoding="utf-8")
        (root / "360str2USB/config/menus.json").write_text("{}", encoding="utf-8")

    def test_valid_layout_passes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_layout(root)
            result = run_tool("validate_usb.py", root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("PASSED", result.stdout)

    def test_missing_directory_fails_without_creating_it(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_layout(root)
            missing = root / "360str2USB/downloads"
            missing.rmdir()
            result = run_tool("validate_usb.py", root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Missing directory", result.stdout)
            self.assertFalse(missing.exists())

    def test_invalid_json_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_layout(root)
            (root / "360str2USB/config/menus.json").write_text("{broken", encoding="utf-8")
            result = run_tool("validate_usb.py", root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Invalid JSON", result.stdout)


if __name__ == "__main__":
    unittest.main()
