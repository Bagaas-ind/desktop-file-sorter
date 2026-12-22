import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.history import HistoryManager


class TestHistoryManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.appdata = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def make_manager(self):
        with patch.dict(os.environ, {"APPDATA": str(self.appdata)}):
            return HistoryManager()

    def test_batch_ids_are_unique_within_same_second(self):
        manager = self.make_manager()
        operation = [{"filename": "report.pdf"}]

        manager.add_batch_record("C:/Downloads", operation)
        manager.add_batch_record("C:/Downloads", operation)

        records = manager.get_all_history()
        self.assertEqual(len(records), 2)
        self.assertNotEqual(records[0]["id"], records[1]["id"])

    def test_invalid_history_root_is_ignored_safely(self):
        manager = self.make_manager()
        manager.history_file.write_text(json.dumps({"unexpected": "object"}), encoding="utf-8")

        self.assertEqual(manager.get_all_history(), [])

    def test_malformed_history_is_moved_to_recovery_file(self):
        manager = self.make_manager()
        manager.history_file.write_text("{broken json", encoding="utf-8")

        self.assertEqual(manager.get_all_history(), [])
        backups = list(manager.appdata_dir.glob("history.corrupt-*.json"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(encoding="utf-8"), "{broken json")
        self.assertFalse(manager.history_file.exists())

    def test_partial_undo_is_persisted_and_can_be_completed(self):
        manager = self.make_manager()
        operations = [
            {"filename": "one.pdf", "original_path": "C:/one.pdf"},
            {"filename": "two.pdf", "original_path": "C:/two.pdf"},
        ]
        manager.add_batch_record("C:/Downloads", operations)
        batch_id = manager.get_all_history()[0]["id"]

        manager.mark_operations_as_undone(batch_id, [operations[0]])
        partial = manager.get_all_history()[0]
        self.assertFalse(partial["undone"])
        self.assertEqual(len(partial["undone_operations"]), 1)

        manager.mark_operations_as_undone(batch_id, [operations[1]])
        complete = manager.get_all_history()[0]
        self.assertTrue(complete["undone"])
        self.assertEqual(len(complete["undone_operations"]), 2)

    def test_save_failure_is_reported_to_caller(self):
        manager = self.make_manager()
        with patch.object(manager, "_save_data", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(OSError, "disk full"):
                manager.add_batch_record("C:/Downloads", [{"filename": "a.pdf"}])

    def test_mark_as_undone_updates_only_the_matching_batch(self):
        manager = self.make_manager()
        manager.add_batch_record("C:/First", [{"filename": "first.pdf"}])
        manager.add_batch_record("C:/Second", [{"filename": "second.pdf"}])
        records = manager.get_all_history()
        target_id = records[1]["id"]

        manager.mark_as_undone(target_id)

        updated = manager.get_all_history()
        self.assertFalse(updated[0]["undone"])
        self.assertTrue(updated[1]["undone"])
        self.assertEqual(updated[1]["id"], target_id)


if __name__ == "__main__":
    unittest.main()
