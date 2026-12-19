"""Tests for the EXPDRIVE target configuration."""
import json
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CONFIG = REPO / "EXPDRIVE" / "360str2USB" / "config" / "expdrive.json"


class ExpdriveConfigTests(unittest.TestCase):
    def test_expdrive_is_the_internal_bay_hdd(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        self.assertEqual(config["volumeLabel"], "EXPDRIVE")
        self.assertEqual(config["target"]["driveCapacityGb"], 250)
        self.assertEqual(config["target"]["driveType"], "internal_hdd")
        self.assertEqual(config["target"]["installationLocation"], "Xbox 360 HDD bay")
        self.assertEqual(config["storage"]["device"], "internal_hdd")
        self.assertEqual(config["storage"]["defaultDestination"], "EXPDRIVE")
        self.assertEqual(config["storage"]["consoleMountPoint"], "Hdd1:\\")

    def test_storage_safety_defaults_remain_enabled(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        storage = config["storage"]
        self.assertFalse(storage["allowInternalStorage"])
        self.assertTrue(storage["internalStorageRequiresExplicitOptIn"])
        self.assertTrue(storage["neverFormatAutomatically"])
        self.assertTrue(storage["neverDeleteUnknownFiles"])


if __name__ == "__main__":
    unittest.main()
