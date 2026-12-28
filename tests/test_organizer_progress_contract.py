from pathlib import Path

from app.organizer import FileOrganizer


def test_progress_callback_reports_each_item_in_order(tmp_path: Path):
    first = tmp_path / "first.txt"
    second = tmp_path / "second.pdf"
    first.write_text("one", encoding="utf-8")
    second.write_text("two", encoding="utf-8")
    progress = []

    success, errors = FileOrganizer(tmp_path).organize(
        [
            {"path": str(first), "category": "TXT"},
            {"path": str(second), "category": "PDF"},
        ],
        progress_callback=lambda current, total, name: progress.append((current, total, name)),
    )

    assert errors == []
    assert len(success) == 2
    assert progress == [(1, 2, "first.txt"), (2, 2, "second.pdf")]


def test_progress_callback_is_not_called_when_no_items_are_supplied(tmp_path: Path):
    progress = []

    FileOrganizer(tmp_path).organize(
        [],
        progress_callback=lambda *args: progress.append(args),
    )

    assert progress == []
