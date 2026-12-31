from pathlib import Path
import pandas as pd
import pytest

import src.loader as loader
from src.loader import COLUMNS, load_actions_csv


def test_load_fixture_happy_path():
    df = load_actions_csv("tests/fixtures/fixtureTest.csv")

    assert df.shape == (4, 20)
    assert list(df.columns) == COLUMNS
    assert df["id"].tolist() == [1, 2, 3, 4]
    assert df["trailing_comment"].tolist() == ["# Cure", "# Cura", "# Curaga", "# Regen"]


def test_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_actions_csv("tests/fixtures/does_not_exist.csv")


def test_duplicate_id_warns(tmp_path: Path):
    fixture_text = Path("tests/fixtures/fixtureTest.csv").read_text(encoding="utf-8")
    lines = fixture_text.splitlines()
    # Duplicate the Cure row (id=1)
    lines.append(lines[6])
    dupe_file = tmp_path / "dupe.csv"
    dupe_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

    with pytest.warns(UserWarning, match="Duplicate action IDs"):
        df = load_actions_csv(dupe_file)

    assert len(df) == 5


def test_missing_required_column_raises(monkeypatch):
    short_cols = [col for col in COLUMNS if col != "id"]
    monkeypatch.setattr(loader, "COLUMNS", short_cols)

    with pytest.raises(ValueError, match="Required columns missing"):
        load_actions_csv("tests/fixtures/fixtureTest.csv")