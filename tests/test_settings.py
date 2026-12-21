import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.settings import SettingsManager


class TestSettingsManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.appdata = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def make_manager(self):
        with patch.dict(os.environ, {"APPDATA": str(self.appdata)}):
            return SettingsManager()

    def test_invalid_values_fall_back_to_defaults(self):
        settings_file = self.appdata / "DesktopFileSorter" / "settings.json"
        settings_file.parent.mkdir(parents=True)
        settings_file.write_text(
            json.dumps({"target_folder": 123, "show_confirmation": "yes"}),
            encoding="utf-8",
        )

        manager = self.make_manager()

        self.assertEqual(manager.get("target_folder"), str(Path.home() / "Downloads"))
        self.assertIs(manager.get("show_confirmation"), True)

    def test_malformed_json_falls_back_to_defaults(self):
        settings_file = self.appdata / "DesktopFileSorter" / "settings.json"
        settings_file.parent.mkdir(parents=True)
        settings_file.write_text("{broken json", encoding="utf-8")

        manager = self.make_manager()

        self.assertEqual(manager.get("target_folder"), str(Path.home() / "Downloads"))
        self.assertIs(manager.get("show_confirmation"), True)

    def test_set_rejects_unknown_keys_and_invalid_types(self):
        manager = self.make_manager()

        with self.assertRaises(KeyError):
            manager.set("unexpected", True)
        with self.assertRaises(ValueError):
            manager.set("show_confirmation", "yes")
        with self.assertRaises(ValueError):
            manager.set("target_folder", "   ")

    def test_valid_values_are_preserved(self):
        settings_file = self.appdata / "DesktopFileSorter" / "settings.json"
        settings_file.parent.mkdir(parents=True)
        settings_file.write_text(
            json.dumps({"target_folder": "D:/Files", "show_confirmation": False}),
            encoding="utf-8",
        )

        manager = self.make_manager()

        self.assertEqual(manager.get("target_folder"), "D:/Files")
        self.assertIs(manager.get("show_confirmation"), False)

    def test_updated_settings_survive_a_new_manager_instance(self):
        manager = self.make_manager()
        manager.set("target_folder", "D:/Archive")
        manager.set("show_confirmation", False)

        reloaded = self.make_manager()

        self.assertEqual(reloaded.get("target_folder"), "D:/Archive")
        self.assertIs(reloaded.get("show_confirmation"), False)


if __name__ == "__main__":
    unittest.main()
