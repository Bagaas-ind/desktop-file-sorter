import shutil
from pathlib import Path

from app.scanner import FileScanner


class FileOrganizer:
    def __init__(self, target_dir: Path):
        self.target_dir = Path(target_dir)

    def organize(self, files=None, progress_callback=None) -> tuple:
        """Move the supplied scan results, or scan the target folder when omitted.

        Passing scan results keeps the operation aligned with the preview shown
        in the GUI. Every source is revalidated before it is moved.
        """
        if files is None:
            files = FileScanner(self.target_dir).scan()

        success_ops = []
        error_ops = []
        total = len(files)
        target_root = self.target_dir.resolve()

        for index, file_info in enumerate(files):
            src_path = Path(file_info.get("path", ""))
            category = file_info.get("category", "")

            try:
                # Only organize regular files directly inside the selected folder.
                if src_path.parent.resolve() != target_root:
                    raise ValueError("File berada di luar folder target.")
                if src_path.is_symlink() or not src_path.is_file():
                    raise FileNotFoundError("File tidak ditemukan atau bukan file biasa.")
                if not category or Path(category).name != category or category in {".", ".."}:
                    raise ValueError("Kategori tujuan tidak valid.")

                dest_dir = self.target_dir / category
                dest_dir.mkdir(parents=True, exist_ok=True)

                final_dest_path = dest_dir / src_path.name
                counter = 1
                while final_dest_path.exists():
                    final_dest_path = dest_dir / f"{src_path.stem} ({counter}){src_path.suffix}"
                    counter += 1

                shutil.move(str(src_path), str(final_dest_path))
                success_ops.append({
                    "filename": src_path.name,
                    "original_path": str(src_path),
                    "new_path": str(final_dest_path),
                    "category": category,
                })
            except (OSError, ValueError) as exc:
                error_ops.append({
                    "filename": src_path.name or "unknown",
                    "path": str(src_path),
                    "error": str(exc),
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
    def undo_operation(operation_record: list, progress_callback=None) -> tuple:
        success_undo = []
        error_undo = []

        total = len(operation_record)
        for index, record in enumerate(operation_record):
            current_path = Path(record["new_path"])
            original_path = Path(record["original_path"])

            try:
                if current_path.exists():
                    if original_path.exists():
                        error_undo.append({
                            "filename": record["filename"],
                            "reason": "Lokasi awal sudah terisi file lain.",
                        })
                    else:
                        original_path.parent.mkdir(parents=True, exist_ok=True)
                        shutil.move(str(current_path), str(original_path))
                        success_undo.append(record)
                else:
                    error_undo.append({
                        "filename": record["filename"],
                        "reason": "File di lokasi tujuan sudah tidak ditemukan.",
                    })
            except Exception as exc:
                error_undo.append({
                    "filename": record["filename"],
                    "reason": str(exc),
                })

            if progress_callback:
                progress_callback(index + 1, total, record["filename"])

        return success_undo, error_undo
