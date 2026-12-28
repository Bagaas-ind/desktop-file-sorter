import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.history import HistoryManager


class TestHistoryLegacyRecords(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        with patch.dict(os.environ, {"APPDATA": self.temp_dir.name}):
            self.manager = HistoryManager()

    def test_non_dictionary_entries_are_filtered_from_history(self):
        self.manager.history_file.write_text(
            json.dumps([{"id": "valid"}, "invalid", None, 7]),
            encoding="utf-8",
        )

        self.assertEqual(self.manager.get_all_history(), [{"id": "valid"}])

    def test_invalid_undone_operations_field_is_recovered_as_empty_list(self):
        self.manager.add_batch_record("C:/Downloads", [
            {"filename": "a.txt", "original_path": "C:/a.txt"}
        ])
        record = self.manager.get_all_history()[0]
        record["undone_operations"] = "invalid"
        self.manager._save_data([record])

        self.manager.mark_operations_as_undone(record["id"], [
            {"filename": "a.txt", "original_path": "C:/a.txt"}
        ])

        updated = self.manager.get_all_history()[0]
        self.assertEqual(len(updated["undone_operations"]), 1)
        self.assertTrue(updated["undone"])


if __name__ == "__main__":
    unittest.main()
