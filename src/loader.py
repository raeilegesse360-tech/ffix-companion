from io import StringIO
from pathlib import Path
import warnings
import pandas as pd

COLUMNS = [
    "comment",
    "id",
    "menuWindow",
    "targets",
    "defaultAlly",
    "forDead",
    "defaultOnDead",
    "defaultCamera",
    "animationId1",
    "animationId2",
    "scriptId",
    "power",
    "elements",
    "rate",
    "category",
    "statusIndex",
    "mp",
    "type",
    "commandTitle",
    "trailing_comment",
]

SKIP_FIRST_CELLS = {
    "comment",
    "id",
    "int32",
    "int64",
    "uint32",
    "string",
    "boolean",
    "bool",
}


def _read_data_lines(path: Path, encoding: str = "utf-8-sig") -> str:
    raw = path.read_bytes()
    try:
        text = raw.decode(encoding)
    except UnicodeDecodeError:
        text = raw.decode("cp1252")

    kept: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("//", "#")):
            continue
        first_cell = stripped.split(";", 1)[0].strip().lower()
        if first_cell in SKIP_FIRST_CELLS:
            continue
        kept.append(line)
    return "\n".join(kept)


def load_actions_csv(path: str | Path) -> pd.DataFrame:
    csv_path = Path(path)
    if not csv_path.is_file():
        raise FileNotFoundError(f"Actions CSV not found: {csv_path}")

    csv_text = _read_data_lines(csv_path)
    if not csv_text.strip():
        raise ValueError(f"No action rows found in CSV: {csv_path}")

    df = pd.read_csv(
        StringIO(csv_text),
        sep=";",
        index_col=False,
        header=None,
        names=COLUMNS,
    )

    required_columns = {"id", "comment"}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Required columns missing: {sorted(missing)}")

    dupes = df.loc[df["id"].duplicated(keep=False), "id"].unique().tolist()
    if dupes:
        warnings.warn(f"Duplicate action IDs found: {dupes}", UserWarning, stacklevel=2)

    return df


if __name__ == "__main__":
    df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    print(df.columns.tolist())
    print(df.head())