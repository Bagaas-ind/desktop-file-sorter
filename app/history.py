import json
import os
import tempfile
from datetime import datetime
from uuid import uuid4
from pathlib import Path

class HistoryManager:
    def __init__(self):
        self.appdata_dir = Path(os.getenv('APPDATA')) / 'DesktopFileSorter' if os.getenv('APPDATA') else Path.home() / '.desktopfilesorter'
        self.history_file = self.appdata_dir / 'history.json'
        self._ensure_storage()

    def _ensure_storage(self):
        try:
            self.appdata_dir.mkdir(parents=True, exist_ok=True)
            if not self.history_file.exists():
                self._save_data([])
        except Exception:
            pass

    def _load_data(self) -> list:
        try:
            if self.history_file.exists():
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return [item for item in data if isinstance(item, dict)] if isinstance(data, list) else []
        except json.JSONDecodeError:
            backup_name = "history.corrupt-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".json"
            try:
                self.history_file.replace(self.appdata_dir / backup_name)
            except OSError:
                pass
        except OSError:
            pass
        return []

    def _save_data(self, data: list):
        try:
            self.appdata_dir.mkdir(parents=True, exist_ok=True)
            temp_path = None
            try:
                with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=self.appdata_dir, prefix='history-', suffix='.tmp', delete=False) as temp_file:
                    temp_path = Path(temp_file.name)
                    json.dump(data, temp_file, indent=4, ensure_ascii=False)
                    temp_file.flush()
                    os.fsync(temp_file.fileno())
                os.replace(temp_path, self.history_file)
            finally:
                if temp_path and temp_path.exists():
                    temp_path.unlink()
        except Exception as e:
            print(f"Gagal menyimpan riwayat: {e}")

    def add_batch_record(self, target_dir: str, operations: list):
        if not operations:
            return
        
        history = self._load_data()
        batch_record = {
            'id': uuid4().hex,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'target_dir': str(target_dir),
            'total_files': len(operations),
            'operations': operations,
            'undone': False
        }
        history.insert(0, batch_record)
        self._save_data(history)

    def get_all_history(self) -> list:
        return self._load_data()

    def mark_as_undone(self, batch_id: str):
        history = self._load_data()
        for item in history:
            if item.get('id') == batch_id:
                item['undone'] = True
                break
        self._save_data(history)
