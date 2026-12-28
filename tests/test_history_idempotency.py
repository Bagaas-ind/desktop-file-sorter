import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.history import HistoryManager


class TestHistoryIdempotency(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        with patch.dict(os.environ, {"APPDATA": self.temp_dir.name}):
            self.manager = HistoryManager()

    def test_repeating_same_undo_record_does_not_duplicate_it(self):
        operation = {"filename": "one.txt", "original_path": "C:/one.txt"}
        self.manager.add_batch_record("C:/Downloads", [operation])
        batch_id = self.manager.get_all_history()[0]["id"]

        self.manager.mark_operations_as_undone(batch_id, [operation])
        self.manager.mark_operations_as_undone(batch_id, [operation])

        record = self.manager.get_all_history()[0]
        self.assertEqual(record["undone_operations"], [operation])
        self.assertTrue(record["undone"])

    def test_unknown_batch_id_does_not_change_existing_history(self):
        operation = {"filename": "one.txt", "original_path": "C:/one.txt"}
        self.manager.add_batch_record("C:/Downloads", [operation])
        before = self.manager.get_all_history()

        self.manager.mark_operations_as_undone("missing-batch", [operation])

        self.assertEqual(self.manager.get_all_history(), before)

    def test_empty_batch_is_not_added_to_history(self):
        self.assertIsNone(self.manager.add_batch_record("C:/Downloads", []))
        self.assertEqual(self.manager.get_all_history(), [])


if __name__ == "__main__":
    unittest.main()
