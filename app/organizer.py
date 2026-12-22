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
            src_path = Path(file_info.get("path", ""))
            category = file_info.get("category", "")
            try:
                if src_path.parent.resolve() != target_root:
                    raise ValueError("File berada di luar folder target.")
                if src_path.is_symlink() or not src_path.is_file():
                    raise FileNotFoundError("File tidak ditemukan atau bukan file biasa.")
                if not category or Path(category).name != category or category in {".", ".."}:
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
            except (OSError, ValueError) as exc:
                error_ops.append({"filename": src_path.name or "unknown", "path": str(src_path), "error": str(exc)})
            except Exception as exc:
                error_ops.append({"filename": src_path.name or "unknown", "path": str(src_path), "error": str(exc)})

            if progress_callback:
                progress_callback(index + 1, total, src_path.name)

        return success_ops, error_ops

    @staticmethod
    def undo_operation(operation_record: list, allowed_root: Path, progress_callback=None) -> tuple:
        """Restore files only when recorded paths stay inside the selected folder."""
        success_undo, error_undo = [], []
        root = Path(allowed_root).resolve()
        total = len(operation_record)

        for index, record in enumerate(operation_record):
            current_path = Path(record["new_path"])
            original_path = Path(record["original_path"])
            filename = record.get("filename", current_path.name)
            try:
                category = record.get("category", "")
                if not category or Path(category).name != category or category in {".", ".."}:
                    raise ValueError("Kategori riwayat tidak valid.")
                expected_category_dir = root / category
                if expected_category_dir.is_symlink():
                    raise ValueError("Folder kategori riwayat tidak boleh berupa symbolic link.")

                # Local JSON history is untrusted input, not an arbitrary move instruction.
                if original_path.parent.resolve() != root:
                    raise ValueError("Lokasi asal riwayat berada di luar folder target.")
                if current_path.parent.resolve() != expected_category_dir.resolve():
                    raise ValueError("Lokasi file riwayat berada di luar folder kategori.")
                if current_path.is_symlink() or not current_path.is_file():
                    raise FileNotFoundError("File hasil perapian tidak ditemukan atau bukan file biasa.")
                if original_path.exists():
                    raise FileExistsError("Lokasi awal sudah terisi file lain.")

                shutil.move(str(current_path), str(original_path))
                success_undo.append(record)
            except (OSError, ValueError) as exc:
                error_undo.append({"filename": filename, "reason": str(exc)})
            except Exception as exc:
                error_undo.append({"filename": filename, "reason": str(exc)})

            if progress_callback:
                progress_callback(index + 1, total, filename)

        return success_undo, error_undo
