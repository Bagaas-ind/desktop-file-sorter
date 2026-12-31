import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from uuid import uuid4


class HistoryManager:
    def __init__(self):
        self.appdata_dir = Path(os.getenv("APPDATA")) / "DesktopFileSorter" if os.getenv("APPDATA") else Path.home() / ".desktopfilesorter"
        self.history_file = self.appdata_dir / "history.json"
        self._ensure_storage()

    def _ensure_storage(self):
        self.appdata_dir.mkdir(parents=True, exist_ok=True)
        if not self.history_file.exists():
            self._save_data([])

    def _load_data(self) -> list:
        try:
            with self.history_file.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            backup_name = "history.corrupt-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".json"
            try:
                self.history_file.replace(self.appdata_dir / backup_name)
            except OSError:
                pass
            return []
        except OSError:
            raise

        if not isinstance(data, list):
            return []
        return [item for item in data if isinstance(item, dict)]

    def _save_data(self, data: list):
        self.appdata_dir.mkdir(parents=True, exist_ok=True)
        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.appdata_dir,
                prefix="history-", suffix=".tmp", delete=False
            ) as temp_file:
                temp_path = Path(temp_file.name)
                json.dump(data, temp_file, indent=4, ensure_ascii=False)
                temp_file.flush()
                os.fsync(temp_file.fileno())
            os.replace(temp_path, self.history_file)
        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink()

    def add_batch_record(self, target_dir: str, operations: list):
        if not operations:
            return None
        history = self._load_data()
        batch_record = {
            "id": uuid4().hex,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "target_dir": str(target_dir),
            "total_files": len(operations),
            "operations": operations,
            "undone_operations": [],
            "undone": False,
        }
        history.insert(0, batch_record)
        self._save_data(history)
        return batch_record["id"]

    def get_all_history(self) -> list:
        return self._load_data()

    def mark_operations_as_undone(self, batch_id: str, operations: list):
        history = self._load_data()
        for item in history:
            if item.get("id") != batch_id:
                continue
            completed = item.get("undone_operations", [])
            if not isinstance(completed, list):
                completed = []
            recorded = item.get("operations", [])
            recorded_paths = {
                entry.get("original_path")
                for entry in recorded
                if isinstance(entry, dict)
                and isinstance(entry.get("original_path"), str)
                and entry.get("original_path")
            } if isinstance(recorded, list) else set()
            completed_paths = {
                entry.get("original_path")
                for entry in completed
                if isinstance(entry, dict)
                and entry.get("original_path") in recorded_paths
            }
            for operation in operations:
                if not isinstance(operation, dict):
                    continue
                original_path = operation.get("original_path")
                if original_path in recorded_paths and original_path not in completed_paths:
                    completed.append(operation)
                    completed_paths.add(original_path)
            item["undone_operations"] = completed
            total = len(recorded_paths)
            item["undone"] = total > 0 and len(completed_paths) >= total
            break
        self._save_data(history)

    def mark_as_undone(self, batch_id: str):
        """Backward-compatible helper for older callers."""
        history = self._load_data()
        for item in history:
            if item.get("id") == batch_id:
                operations = item.get("operations", [])
                item["undone_operations"] = operations if isinstance(operations, list) else []
                item["undone"] = True
                break
        self._save_data(history)
