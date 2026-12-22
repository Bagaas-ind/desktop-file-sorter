import json
import os
import tempfile
from pathlib import Path

from app.utils import get_default_downloads_dir


class SettingsManager:
    def __init__(self):
        self.appdata_dir = Path(os.getenv("APPDATA")) / "DesktopFileSorter" if os.getenv("APPDATA") else Path.home() / ".desktopfilesorter"
        self.settings_file = self.appdata_dir / "settings.json"
        self.settings = self._load_settings()

    def _load_settings(self) -> dict:
        default_settings = {
            "target_folder": str(get_default_downloads_dir()),
            "show_confirmation": True,
        }
        try:
            with self.settings_file.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if isinstance(data, dict):
                target_folder = data.get("target_folder")
                show_confirmation = data.get("show_confirmation")
                if isinstance(target_folder, str) and target_folder.strip():
                    default_settings["target_folder"] = target_folder
                if isinstance(show_confirmation, bool):
                    default_settings["show_confirmation"] = show_confirmation
        except (OSError, json.JSONDecodeError):
            pass
        return default_settings

    def save_settings(self):
        self.appdata_dir.mkdir(parents=True, exist_ok=True)
        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.appdata_dir,
                prefix="settings-", suffix=".tmp", delete=False
            ) as temp_file:
                temp_path = Path(temp_file.name)
                json.dump(self.settings, temp_file, indent=4, ensure_ascii=False)
                temp_file.flush()
                os.fsync(temp_file.fileno())
            os.replace(temp_path, self.settings_file)
        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink()

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def set(self, key, value):
        if key not in {"target_folder", "show_confirmation"}:
            raise KeyError(f"Pengaturan tidak dikenal: {key}")
        if key == "target_folder":
            if not isinstance(value, str) or not value.strip():
                raise ValueError("target_folder harus berupa path yang tidak kosong.")
        if key == "show_confirmation" and not isinstance(value, bool):
            raise ValueError("show_confirmation harus berupa boolean.")
        previous = self.settings.get(key)
        self.settings[key] = value
        try:
            self.save_settings()
        except OSError:
            if previous is None:
                self.settings.pop(key, None)
            else:
                self.settings[key] = previous
            raise
