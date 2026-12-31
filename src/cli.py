import argparse
from pathlib import Path

from src.diff import diff_actions
from src.loader import load_actions_csv
from src.report import format_diff


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ffix-diff",
        description="Compare two FFIX Memoria Actions.csv files.",
    )
    parser.add_argument("old_csv", type=Path, help="Path to the baseline Actions.csv")
    parser.add_argument("new_csv", type=Path, help="Path to the modified Actions.csv")
    parser.add_argument(
        "--include-comments",
        action="store_true",
        help="Include trailing_comment edits in the diff.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    old_df = load_actions_csv(args.old_csv)
    new_df = load_actions_csv(args.new_csv)

    ignore_columns = set() if args.include_comments else None
    diff = diff_actions(old_df, new_df, ignore_columns=ignore_columns)

    print(format_diff(diff))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())