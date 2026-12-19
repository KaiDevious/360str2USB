import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "EXPDRIVE" / "360str2USB" / "config" / "file-manager-ui.json"


class TestFileManagerUISpec(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spec = json.loads(SPEC.read_text(encoding="utf-8"))

    def test_target_is_internal_expdrive_hdd(self):
        target = self.spec["target"]
        self.assertEqual(target["storage"], "EXPDRIVE")
        self.assertEqual(target["deviceType"], "internal_hdd")
        self.assertEqual(target["mountPoint"], "Hdd1:\\\\")

    def test_controller_navigation_is_defined(self):
        controls = self.spec["input"]
        self.assertEqual(controls["primary"], "dpad")
        self.assertEqual(controls["activate"], "A")
        self.assertEqual(controls["back"], "B")

    def test_destructive_actions_are_not_enabled(self):
        actions = self.spec["screens"][2]["items"]
        for action in actions:
            if action["id"] in {"copy", "move", "rename", "delete"}:
                self.assertNotEqual(action["availability"], "enabled")

    def test_storage_safety_invariants(self):
        behavior = self.spec["behavior"]
        for key in ("preventPathTraversal", "neverFollowSymlinks",
                    "neverFormatStorage", "neverTouchNand",
                    "preserveUnknownFiles", "confirmBeforeWrite",
                    "confirmBeforeDelete"):
            self.assertIs(behavior[key], True)

    def test_runtime_is_honestly_unimplemented(self):
        implementation = self.spec["implementation"]
        self.assertEqual(implementation["runtime"], "not-implemented")
        self.assertIs(implementation["requiresVerifiedExecutionEnvironment"], True)


if __name__ == "__main__":
    unittest.main()
