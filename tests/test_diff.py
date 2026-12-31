import pandas as pd

from src.diff import diff_actions
from src.loader import COLUMNS, load_actions_csv


def _make_df(rows: list[list[object]]) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=COLUMNS)


def test_identical_frames_have_no_diff():
    df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    result = diff_actions(df, df.copy())

    assert result.added == []
    assert result.removed == []
    assert result.modified == {}


def test_added_and_removed_actions():
    old_df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    new_df = old_df[old_df["id"] != 4].copy()

    extra_row = old_df.iloc[0].copy()
    extra_row["id"] = 99
    extra_row["comment"] = "Holy"
    new_df = pd.concat([new_df, extra_row.to_frame().T], ignore_index=True)

    result = diff_actions(old_df, new_df)

    assert [row["id"] for row in result.removed] == [4]
    assert [row["id"] for row in result.added] == [99]
    assert result.modified == {}


def test_modified_action_includes_name_and_delta():
    old_df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    new_df = old_df.copy()

    old_mp = new_df.loc[new_df["id"] == 1, "mp"].iloc[0]
    new_df.loc[new_df["id"] == 1, "mp"] = old_mp + 4

    result = diff_actions(old_df, new_df)

    assert 1 in result.modified
    assert result.modified[1]["name"] == "Cure"
    assert result.modified[1]["changes"]["mp"] == (old_mp, old_mp + 4)


def test_trailing_comment_ignored_by_default_but_optional():
    old_df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    new_df = old_df.copy()
    new_df.loc[new_df["id"] == 2, "trailing_comment"] = "# Cura (tweaked note)"

    default_diff = diff_actions(old_df, new_df)
    assert default_diff.modified == {}

    strict_diff = diff_actions(old_df, new_df, ignore_columns=set())
    assert 2 in strict_diff.modified
    assert strict_diff.modified[2]["name"] == "Cura"
    assert "trailing_comment" in strict_diff.modified[2]["changes"]