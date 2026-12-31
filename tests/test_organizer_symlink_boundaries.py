from pathlib import Path

import pytest

from app.organizer import FileOrganizer


def test_organizer_rejects_symlinked_source_file(tmp_path: Path):
    real_file = tmp_path / "real.txt"
    link_file = tmp_path / "linked.txt"
    real_file.write_text("keep", encoding="utf-8")
    try:
        link_file.symlink_to(real_file)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable on this platform.")

    success, errors = FileOrganizer(tmp_path).organize([
        {"path": str(link_file), "category": "TXT"}
    ])

    assert success == []
    assert len(errors) == 1
    assert real_file.read_text(encoding="utf-8") == "keep"


def test_organizer_rejects_symlinked_category_directory(tmp_path: Path):
    outside = tmp_path.parent / (tmp_path.name + "-outside")
    outside.mkdir()
    source = tmp_path / "note.txt"
    source.write_text("keep", encoding="utf-8")
    category_link = tmp_path / "TXT"
    try:
        category_link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        source.unlink()
        outside.rmdir()
        pytest.skip("Symlink creation is unavailable on this platform.")

    try:
        success, errors = FileOrganizer(tmp_path).organize([
            {"path": str(source), "category": "TXT"}
        ])
        assert success == []
        assert len(errors) == 1
        assert source.exists()
        assert list(outside.iterdir()) == []
    finally:
        category_link.unlink(missing_ok=True)
        outside.rmdir()
