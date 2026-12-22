import unittest
import tempfile
from pathlib import Path
from app.organizer import FileOrganizer


class TestOrganizer(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.test_path = Path(self.test_dir.name)
        self.pdf_file = self.test_path / "dokumen.pdf"
        self.exe_file = self.test_path / "aplikasi.exe"
        self.pdf_file.write_text("dummy pdf content")
        self.exe_file.write_text("dummy exe content")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_progress_callback_reports_each_processed_file(self):
        progress = []
        organizer = FileOrganizer(self.test_path)

        success, errors = organizer.organize(
            progress_callback=lambda current, total, name: progress.append((current, total, name))
        )

        self.assertEqual(len(success), 2)
        self.assertEqual(errors, [])
        self.assertEqual([item[0] for item in progress], [1, 2])
        self.assertTrue(all(item[1] == 2 for item in progress))
        self.assertEqual({item[2] for item in progress}, {"dokumen.pdf", "aplikasi.exe"})

    def test_organize_and_collision_avoidance(self):
        organizer = FileOrganizer(self.test_path)
        success, errors = organizer.organize()
        self.assertEqual(len(success), 2)
        self.assertEqual(len(errors), 0)

        pdf_dest = self.test_path / "PDF" / "dokumen.pdf"
        exe_dest = self.test_path / "INSTALLER" / "aplikasi.exe"
        self.assertTrue(pdf_dest.exists())
        self.assertTrue(exe_dest.exists())

        self.pdf_file.write_text("new pdf content")
        success2, _ = organizer.organize()
        self.assertEqual(len(success2), 1)
        pdf_dest_collision = self.test_path / "PDF" / "dokumen (1).pdf"
        self.assertTrue(pdf_dest_collision.exists())

    def test_undo_restores_all_organized_files(self):
        success, errors = FileOrganizer(self.test_path).organize()
        self.assertEqual(errors, [])

        restored, undo_errors = FileOrganizer.undo_operation(success, self.test_path)

        self.assertEqual(len(restored), 2)
        self.assertEqual(undo_errors, [])
        self.assertTrue(self.pdf_file.is_file())
        self.assertTrue(self.exe_file.is_file())

    def test_undo_refuses_to_replace_an_existing_original_file(self):
        success, errors = FileOrganizer(self.test_path).organize()
        self.assertEqual(errors, [])
        self.pdf_file.write_text("keep this content", encoding="utf-8")

        restored, undo_errors = FileOrganizer.undo_operation(success, self.test_path)

        self.assertEqual(len(restored), 1)
        self.assertEqual(len(undo_errors), 1)
        self.assertEqual(self.pdf_file.read_text(encoding="utf-8"), "keep this content")

    def test_undo_reports_a_missing_organized_file(self):
        success, errors = FileOrganizer(self.test_path).organize()
        self.assertEqual(errors, [])
        Path(success[0]["new_path"]).unlink()

        restored, undo_errors = FileOrganizer.undo_operation(success, self.test_path)

        self.assertEqual(len(restored), 1)
        self.assertEqual(len(undo_errors), 1)
        self.assertIn("tidak ditemukan", undo_errors[0]["reason"])

    def test_organize_reports_empty_folder_without_errors(self):
        self.pdf_file.unlink()
        self.exe_file.unlink()
        progress = []

        success, errors = FileOrganizer(self.test_path).organize(
            progress_callback=lambda *args: progress.append(args)
        )

        self.assertEqual(success, [])
        self.assertEqual(errors, [])
        self.assertEqual(progress, [])

    def test_organize_preserves_file_contents_after_move(self):
        expected_pdf = self.pdf_file.read_text(encoding="utf-8")
        expected_exe = self.exe_file.read_text(encoding="utf-8")

        success, errors = FileOrganizer(self.test_path).organize()

        self.assertEqual(errors, [])
        moved = {item["filename"]: Path(item["new_path"]) for item in success}
        self.assertEqual(moved["dokumen.pdf"].read_text(encoding="utf-8"), expected_pdf)
        self.assertEqual(moved["aplikasi.exe"].read_text(encoding="utf-8"), expected_exe)


    def test_organize_uses_the_supplied_preview_instead_of_rescanning(self):
        extra_file = self.test_path / "added-after-preview.txt"
        preview_file = self.test_path / "preview.pdf"
        preview_file.write_text("preview content", encoding="utf-8")
        extra_file.write_text("not in preview", encoding="utf-8")

        preview = [{
            "name": preview_file.name,
            "path": str(preview_file),
            "category": "PDF",
        }]
        success, errors = FileOrganizer(self.test_path).organize(files=preview)

        self.assertEqual(len(success), 1)
        self.assertEqual(errors, [])
        self.assertTrue((self.test_path / "PDF" / "preview.pdf").exists())
        self.assertTrue(extra_file.exists())

    def test_organize_rejects_preview_paths_outside_target_folder(self):
        outside_dir = Path(self.test_dir.name).parent / (Path(self.test_dir.name).name + "-outside")
        outside_dir.mkdir()
        outside_file = outside_dir / "outside.pdf"
        outside_file.write_text("keep outside", encoding="utf-8")
        try:
            preview = [{
                "name": outside_file.name,
                "path": str(outside_file),
                "category": "PDF",
            }]
            success, errors = FileOrganizer(self.test_path).organize(files=preview)

            self.assertEqual(success, [])
            self.assertEqual(len(errors), 1)
            self.assertTrue(outside_file.exists())
        finally:
            outside_file.unlink(missing_ok=True)
            outside_dir.rmdir()

    def test_organize_rejects_invalid_destination_categories(self):
        preview = [{
            "name": self.pdf_file.name,
            "path": str(self.pdf_file),
            "category": "../outside",
        }]
        success, errors = FileOrganizer(self.test_path).organize(files=preview)

        self.assertEqual(success, [])
        self.assertEqual(len(errors), 1)
        self.assertTrue(self.pdf_file.exists())


    def test_undo_rejects_history_paths_outside_the_selected_folder(self):
        success, errors = FileOrganizer(self.test_path).organize()
        self.assertEqual(errors, [])
        outside_dir = Path(self.test_dir.name).parent / (Path(self.test_dir.name).name + "-restore-outside")
        outside_dir.mkdir()
        outside_path = outside_dir / "keep.pdf"
        try:
            malicious_record = [dict(success[0], original_path=str(outside_path))]
            restored, undo_errors = FileOrganizer.undo_operation(malicious_record, self.test_path)
            self.assertEqual(restored, [])
            self.assertEqual(len(undo_errors), 1)
            self.assertTrue(Path(success[0]["new_path"]).exists())
            self.assertFalse(outside_path.exists())
        finally:
            outside_dir.rmdir()

    def test_undo_rejects_category_symlink(self):
        success, errors = FileOrganizer(self.test_path).organize()
        self.assertEqual(errors, [])
        record = success[0]
        category_dir = self.test_path / record["category"]
        current_file = Path(record["new_path"])
        outside_dir = Path(self.test_dir.name).parent / (Path(self.test_dir.name).name + "-external")
        outside_dir.mkdir()
        try:
            current_file.unlink()
            (outside_dir / current_file.name).write_text("outside", encoding="utf-8")
            category_dir.rmdir()
            try:
                category_dir.symlink_to(outside_dir, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Directory symbolic links are unavailable on this platform")
            malicious = [dict(record, new_path=str(category_dir / current_file.name))]
            restored, undo_errors = FileOrganizer.undo_operation(malicious, self.test_path)
            self.assertEqual(restored, [])
            self.assertEqual(len(undo_errors), 1)
            self.assertTrue((outside_dir / current_file.name).exists())
        finally:
            if category_dir.is_symlink():
                category_dir.unlink()
            for child in outside_dir.iterdir():
                child.unlink()
            outside_dir.rmdir()

if __name__ == '__main__':
    unittest.main()
