import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.history import HistoryManager


class TestInvalidUndoEntries(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        with patch.dict(os.environ, {"APPDATA": self.temp_dir.name}):
            self.manager = HistoryManager()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_malformed_undo_entry_does_not_complete_batch(self):
        operation = {"filename": "a.txt", "original_path": "C:/a.txt"}
        batch_id = self.manager.add_batch_record("C:/Downloads", [operation])

        self.manager.mark_operations_as_undone(
            batch_id, [None, {}, {"original_path": ""}]
        )

        record = self.manager.get_all_history()[0]
        self.assertFalse(record["undone"])
        self.assertEqual(record["undone_operations"], [])
