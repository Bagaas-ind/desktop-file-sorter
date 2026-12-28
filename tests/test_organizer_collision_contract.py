from pathlib import Path

from app.organizer import FileOrganizer


def test_organizer_uses_incremental_names_without_overwriting_existing_files(tmp_path: Path):
    first = tmp_path / "report.txt"
    second = tmp_path / "report-copy.txt"
    category = tmp_path / "TXT"
    category.mkdir()
    (category / "report.txt").write_text("existing", encoding="utf-8")
    first.write_text("first", encoding="utf-8")
    second.write_text("second", encoding="utf-8")

    success, errors = FileOrganizer(tmp_path).organize([
        {"path": str(first), "category": "TXT"},
        {"path": str(second), "category": "TXT"},
    ])

    assert errors == []
    assert len(success) == 2
    assert (category / "report.txt").read_text(encoding="utf-8") == "existing"
    assert (category / "report (1).txt").read_text(encoding="utf-8") == "first"
    assert (category / "report-copy.txt").read_text(encoding="utf-8") == "second"


def test_organizer_does_not_overwrite_a_collision_created_by_an_earlier_item(tmp_path: Path):
    source_a = tmp_path / "same.txt"
    source_b = tmp_path / "same (1).txt"
    source_a.write_text("A", encoding="utf-8")
    source_b.write_text("B", encoding="utf-8")

    success, errors = FileOrganizer(tmp_path).organize([
        {"path": str(source_a), "category": "TXT"},
        {"path": str(source_b), "category": "TXT"},
    ])

    assert errors == []
    assert len(success) == 2
    assert (tmp_path / "TXT" / "same.txt").read_text(encoding="utf-8") == "A"
    assert (tmp_path / "TXT" / "same (1).txt").read_text(encoding="utf-8") == "B"
