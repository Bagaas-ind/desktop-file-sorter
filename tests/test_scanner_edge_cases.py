from pathlib import Path

from app.scanner import FileScanner


def test_scanner_returns_empty_for_file_instead_of_directory(tmp_path: Path):
    target = tmp_path / "not-a-folder"
    target.write_text("content", encoding="utf-8")

    assert FileScanner(target).scan() == []


def test_scanner_skips_hidden_and_application_state_files(tmp_path: Path):
    (tmp_path / ".secret.txt").write_text("hidden", encoding="utf-8")
    (tmp_path / "desktopfilesorter_settings.json").write_text("{}", encoding="utf-8")
    (tmp_path / "visible.txt").write_text("visible", encoding="utf-8")

    names = {item["name"] for item in FileScanner(tmp_path).scan()}

    assert names == {"visible.txt"}


def test_scanner_does_not_descend_into_nested_directories(tmp_path: Path):
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "inside.txt").write_text("content", encoding="utf-8")

    assert FileScanner(tmp_path).scan() == []
