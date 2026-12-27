from pathlib import Path

from app.organizer import FileOrganizer


def test_organizer_rejects_source_outside_selected_root(tmp_path: Path):
    root = tmp_path / "selected"
    outside = tmp_path / "outside.txt"
    root.mkdir()
    outside.write_text("keep", encoding="utf-8")

    success, errors = FileOrganizer(root).organize([
        {"path": str(outside), "category": "TXT"}
    ])

    assert success == []
    assert len(errors) == 1
    assert outside.read_text(encoding="utf-8") == "keep"


def test_organizer_rejects_traversal_category(tmp_path: Path):
    source = tmp_path / "note.txt"
    source.write_text("keep", encoding="utf-8")

    success, errors = FileOrganizer(tmp_path).organize([
        {"path": str(source), "category": "../outside"}
    ])

    assert success == []
    assert len(errors) == 1
    assert source.exists()


def test_organizer_reports_progress_for_rejected_items(tmp_path: Path):
    source = tmp_path / "note.txt"
    source.write_text("keep", encoding="utf-8")
    progress = []

    FileOrganizer(tmp_path).organize(
        [{"path": str(source), "category": "../outside"}],
        progress_callback=lambda current, total, name: progress.append((current, total, name)),
    )

    assert progress == [(1, 1, "note.txt")]
