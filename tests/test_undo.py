import unittest
import tempfile
from pathlib import Path
from app.organizer import FileOrganizer

class TestUndo(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.test_path = Path(self.test_dir.name)
        self.sample_file = self.test_path / "laporan.xlsx"
        self.sample_file.write_text("excel data")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_undo_does_not_overwrite_existing_original_file(self):
        success, _ = FileOrganizer(self.test_path).organize()
        self.sample_file.write_text("newer file", encoding="utf-8")
        success_undo, errors_undo = FileOrganizer.undo_operation(success, self.test_path)
        self.assertEqual(success_undo, [])
        self.assertEqual(len(errors_undo), 1)
        self.assertEqual(self.sample_file.read_text(encoding="utf-8"), "newer file")
        self.assertTrue((self.test_path / "XLSX" / "laporan.xlsx").exists())

    def test_undo_restoration(self):
        success, _ = FileOrganizer(self.test_path).organize()
        self.assertTrue((self.test_path / "XLSX" / "laporan.xlsx").exists())
        success_undo, errors_undo = FileOrganizer.undo_operation(success, self.test_path)
        self.assertEqual(len(success_undo), 1)
        self.assertEqual(errors_undo, [])
        self.assertTrue(self.sample_file.exists())
        self.assertFalse((self.test_path / "XLSX" / "laporan.xlsx").exists())

    def test_undo_handles_malformed_history_record_without_crashing(self):
        restored, errors = FileOrganizer.undo_operation(
            [None, {"new_path": None, "original_path": 42}], self.test_path
        )
        self.assertEqual(restored, [])
        self.assertEqual(len(errors), 2)

    def test_undo_reports_missing_organized_file(self):
        success, _ = FileOrganizer(self.test_path).organize()
        (self.test_path / "XLSX" / "laporan.xlsx").unlink()
        restored, errors = FileOrganizer.undo_operation(success, self.test_path)
        self.assertEqual(restored, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("tidak ditemukan", errors[0]["reason"])

if __name__ == "__main__":
    unittest.main()
