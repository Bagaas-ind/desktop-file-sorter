import os
import tempfile
import unittest
from unittest.mock import patch

from app.history import HistoryManager


class TestHistoryUndoDeduplication(unittest.TestCase):
    def test_repeating_partial_undo_does_not_duplicate_completed_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.dict(os.environ, {"APPDATA": directory}):
                manager = HistoryManager()

            operations = [
                {"filename": "one.txt", "original_path": "C:/one.txt"},
                {"filename": "two.txt", "original_path": "C:/two.txt"},
            ]
            batch_id = manager.add_batch_record("C:/Downloads", operations)

            manager.mark_operations_as_undone(batch_id, [operations[0]])
            manager.mark_operations_as_undone(batch_id, [operations[0]])

            record = manager.get_all_history()[0]
            self.assertEqual(len(record["undone_operations"]), 1)
            self.assertFalse(record["undone"])
