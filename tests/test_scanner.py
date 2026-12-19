import unittest
import tempfile
from pathlib import Path
from app.scanner import FileScanner


class TestScanner(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.test_path = Path(self.test_dir.name)
        (self.test_path / "sample.pdf").touch()
        (self.test_path / "sample.zip").touch()
        (self.test_path / ".hidden_file.txt").touch()
        (self.test_path / "README").touch()
        (self.test_path / "desktopfilesorter_history.json").touch()
        (self.test_path / "filetidy_settings.json").touch()
        sub_folder = self.test_path / "subfolder"
        sub_folder.mkdir()
        (sub_folder / "inner.txt").touch()

    def tearDown(self):
        self.test_dir.cleanup()

    def test_scanner_detection(self):
        files = FileScanner(self.test_path).scan()
        file_names = [item["name"] for item in files]
        self.assertIn("sample.pdf", file_names)
        self.assertIn("sample.zip", file_names)
        self.assertIn("README", file_names)
        self.assertNotIn(".hidden_file.txt", file_names)
        self.assertNotIn("inner.txt", file_names)
        self.assertNotIn("desktopfilesorter_history.json", file_names)
        self.assertNotIn("filetidy_settings.json", file_names)

    def test_scanner_returns_consistent_file_metadata(self):
        files = FileScanner(self.test_path).scan()
        pdf = next(item for item in files if item["name"] == "sample.pdf")

        self.assertEqual(pdf["extension"], ".pdf")
        self.assertEqual(pdf["category"], "PDF")
        self.assertEqual(pdf["size"], 0)
        self.assertEqual(pdf["path"], str(self.test_path / "sample.pdf"))
        self.assertEqual(pdf["destination"], str(self.test_path / "PDF" / "sample.pdf"))

    def test_missing_directory_returns_empty_result(self):
        missing = self.test_path / "does-not-exist"
        self.assertEqual(FileScanner(missing).scan(), [])

    def test_scanner_skips_symbolic_links(self):
        link = self.test_path / "linked.pdf"
        try:
            link.symlink_to(self.test_path / "sample.pdf")
        except (OSError, NotImplementedError):
            self.skipTest("Symbolic links are unavailable on this platform")
        names = [item["name"] for item in FileScanner(self.test_path).scan()]
        self.assertNotIn("linked.pdf", names)


if __name__ == "__main__":
    unittest.main()
