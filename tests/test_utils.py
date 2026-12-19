import unittest
from pathlib import Path

from app.utils import get_category_for_file, get_default_downloads_dir


class TestFileUtilities(unittest.TestCase):
    def test_known_extensions_are_mapped_case_insensitively(self):
        self.assertEqual(get_category_for_file(Path("report.PDF")), "PDF")
        self.assertEqual(get_category_for_file(Path("archive.Zip")), "ZIP")
        self.assertEqual(get_category_for_file(Path("installer.MSI")), "INSTALLER")

    def test_unknown_extension_uses_uppercase_extension(self):
        self.assertEqual(get_category_for_file(Path("notes.xyz")), "XYZ")

    def test_file_without_extension_uses_fallback_category(self):
        self.assertEqual(get_category_for_file(Path("README")), "TANPA_EKSTENSI")

    def test_default_downloads_directory_is_under_home(self):
        self.assertEqual(get_default_downloads_dir(), Path.home() / "Downloads")


if __name__ == "__main__":
    unittest.main()
