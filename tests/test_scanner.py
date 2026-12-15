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
