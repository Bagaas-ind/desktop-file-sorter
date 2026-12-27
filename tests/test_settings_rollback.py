from pathlib import Path

import pytest

from app.settings import SettingsManager


def test_set_restores_previous_value_when_save_fails(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    manager = SettingsManager()
    previous = manager.get("target_folder")

    def fail_save():
        raise OSError("simulated disk failure")

    monkeypatch.setattr(manager, "save_settings", fail_save)

    with pytest.raises(OSError, match="disk failure"):
        manager.set("target_folder", "D:/NewFolder")

    assert manager.get("target_folder") == previous


def test_set_removes_new_key_from_state_when_first_save_fails(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    manager = SettingsManager()

    def fail_save():
        raise OSError("simulated disk failure")

    monkeypatch.setattr(manager, "save_settings", fail_save)

    with pytest.raises(OSError):
        manager.set("show_confirmation", False)

    assert manager.get("show_confirmation") is True
