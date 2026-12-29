import tempfile
import unittest
from pathlib import Path

from app.organizer import FileOrganizer


class TestOrganizerCategoryBoundary(unittest.TestCase):
    def test_preview_category_cannot_escape_target_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "report.pdf"
            source.write_text("sample", encoding="utf-8")

            success, errors = FileOrganizer(root).organize(files=[{
                "name": source.name,
                "path": str(source),
                "category": "../outside",
            }])

            self.assertEqual(success, [])
            self.assertEqual(len(errors), 1)
            self.assertTrue(source.exists())
            self.assertFalse((root.parent / "outside").exists())
