import shutil
from pathlib import Path

from app.scanner import FileScanner


class FileOrganizer:
    def __init__(self, target_dir: Path):
        self.target_dir = Path(target_dir)

    def organize(self, files=None, progress_callback=None) -> tuple:
        """Move supplied scan results, revalidating every source before moving."""
        if files is None:
            files = FileScanner(self.target_dir).scan()

        success_ops, error_ops = [], []
        total = len(files)
        target_root = self.target_dir.resolve()

        for index, file_info in enumerate(files):
            src_path = Path("")
            try:
                if not isinstance(file_info, dict):
                    raise ValueError("Data hasil scan tidak valid.")
                raw_path = file_info.get("path")
                category = file_info.get("category", "")
                if not isinstance(raw_path, str) or not raw_path.strip():
                    raise ValueError("Lokasi file tidak valid.")
                src_path = Path(raw_path)
                if src_path.parent.resolve() != target_root:
                    raise ValueError("File berada di luar folder target.")
                if src_path.is_symlink() or not src_path.is_file():
                    raise FileNotFoundError("File tidak ditemukan atau bukan file biasa.")
                if not isinstance(category, str) or not category or Path(category).name != category or category in {".", ".."}:
                    raise ValueError("Kategori tujuan tidak valid.")

                dest_dir = self.target_dir / category
                dest_dir.mkdir(parents=True, exist_ok=True)
                if dest_dir.is_symlink() or dest_dir.resolve().parent != target_root:
                    raise ValueError("Folder kategori tidak boleh berupa symbolic link.")

                destination = dest_dir / src_path.name
                counter = 1
                while destination.exists():
                    destination = dest_dir / f"{src_path.stem} ({counter}){src_path.suffix}"
                    counter += 1

                shutil.move(str(src_path), str(destination))
                success_ops.append({
                    "filename": src_path.name,
                    "original_path": str(src_path),
                    "new_path": str(destination),
                    "category": category,
                })
            except Exception as exc:
                error_ops.append({
                    "filename": src_path.name or "unknown",
                    "path": str(src_path),
                    "error": str(exc),
                })

            if progress_callback:
                progress_callback(index + 1, total, src_path.name)

        return success_ops, error_ops

    @staticmethod
    def undo_operation(operation_record: list, allowed_root: Path, progress_callback=None) -> tuple:
        """Restore only well-formed records whose paths remain inside the selected folder."""
        success_undo, error_undo = [], []
        root = Path(allowed_root).resolve()
        records = operation_record if isinstance(operation_record, list) else []
        total = len(records)

        for index, record in enumerate(records):
            filename = "unknown"
            try:
                if not isinstance(record, dict):
                    raise ValueError("Data riwayat file tidak valid.")
                raw_current = record.get("new_path")
                raw_original = record.get("original_path")
                category = record.get("category")
                if not isinstance(raw_current, str) or not raw_current.strip():
                    raise ValueError("Lokasi file hasil perapian tidak valid.")
                if not isinstance(raw_original, str) or not raw_original.strip():
                    raise ValueError("Lokasi file asal tidak valid.")
                if not isinstance(category, str) or not category or Path(category).name != category or category in {".", ".."}:
                    raise ValueError("Kategori riwayat tidak valid.")

                current_path = Path(raw_current)
                original_path = Path(raw_original)
                filename = str(record.get("filename") or current_path.name)
                expected_category_dir = root / category
                if expected_category_dir.is_symlink():
                    raise ValueError("Folder kategori riwayat tidak boleh berupa symbolic link.")
                if original_path.parent.resolve() != root:
                    raise ValueError("Lokasi asal riwayat berada di luar folder target.")
                if current_path.parent.resolve() != expected_category_dir.resolve():
                    raise ValueError("Lokasi file riwayat berada di luar folder kategori.")
                if current_path.is_symlink() or not current_path.is_file():
                    raise FileNotFoundError("File hasil perapian tidak ditemukan atau bukan file biasa.")
                if original_path.exists() or original_path.is_symlink():
                    raise FileExistsError("Lokasi awal sudah terisi file lain.")

                shutil.move(str(current_path), str(original_path))
                success_undo.append(record)
            except Exception as exc:
                error_undo.append({"filename": filename, "reason": str(exc)})

            if progress_callback:
                progress_callback(index + 1, total, filename)

        return success_undo, error_undo
