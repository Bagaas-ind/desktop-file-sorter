import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.history import HistoryManager


class TestRecordedUndoPaths(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.appdata = Path(self.temp_dir.name)
        with patch.dict(os.environ, {"APPDATA": str(self.appdata)}):
            self.manager = HistoryManager()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_unrecorded_path_does_not_complete_batch(self):
        operation = {"filename": "a.txt", "original_path": "C:/a.txt"}
        batch_id = self.manager.add_batch_record("C:/Downloads", [operation])

        self.manager.mark_operations_as_undone(
            batch_id, [{"filename": "other.txt", "original_path": "C:/other.txt"}]
        )

        record = self.manager.get_all_history()[0]
        self.assertFalse(record["undone"])
        self.assertEqual(record["undone_operations"], [])

    def test_recorded_path_is_marked_once(self):
        operation = {"filename": "a.txt", "original_path": "C:/a.txt"}
        batch_id = self.manager.add_batch_record("C:/Downloads", [operation])

        self.manager.mark_operations_as_undone(batch_id, [operation, operation])

        record = self.manager.get_all_history()[0]
        self.assertTrue(record["undone"])
        self.assertEqual(len(record["undone_operations"]), 1)
