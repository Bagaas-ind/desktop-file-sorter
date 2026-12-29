import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.history import HistoryManager


class TestEmptyHistoryBatchContract(unittest.TestCase):
    def test_empty_batch_does_not_create_a_history_record(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.dict(os.environ, {"APPDATA": directory}):
                manager = HistoryManager()
            before = manager.history_file.read_text(encoding="utf-8")

            result = manager.add_batch_record("C:/Downloads", [])

            self.assertIsNone(result)
            self.assertEqual(manager.get_all_history(), [])
            self.assertEqual(manager.history_file.read_text(encoding="utf-8"), before)
