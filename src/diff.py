from dataclasses import dataclass, field
import pandas as pd


@dataclass
class ActionsDiff:
    added: list[dict] = field(default_factory=list)
    removed: list[dict] = field(default_factory=list)
    modified: dict[object, dict] = field(default_factory=dict)


def diff_actions(
    old_df: pd.DataFrame,
    new_df: pd.DataFrame,
    *,
    ignore_columns: set[str] | None = None,
) -> ActionsDiff:
    ignored = {"trailing_comment"} if ignore_columns is None else set(ignore_columns)

    old_by_id = {row["id"]: row.to_dict() for _, row in old_df.iterrows()}
    new_by_id = {row["id"]: row.to_dict() for _, row in new_df.iterrows()}

    result = ActionsDiff()

    for action_id in sorted(new_by_id.keys() - old_by_id.keys(), key=str):
        result.added.append(new_by_id[action_id])

    for action_id in sorted(old_by_id.keys() - new_by_id.keys(), key=str):
        result.removed.append(old_by_id[action_id])

    shared_ids = sorted(old_by_id.keys() & new_by_id.keys(), key=str)
    all_cols = list(dict.fromkeys([*old_df.columns, *new_df.columns]))

    for action_id in shared_ids:
        old_row = old_by_id[action_id]
        new_row = new_by_id[action_id]
        changes: dict[str, tuple[object, object]] = {}

        for col in all_cols:
            if col in ignored:
                continue
            old_val = old_row.get(col)
            new_val = new_row.get(col)
            if pd.isna(old_val) and pd.isna(new_val):
                continue
            if old_val != new_val:
                changes[col] = (old_val, new_val)

        if changes:
            result.modified[action_id] = {
                "name": new_row.get("comment") or old_row.get("comment"),
                "changes": changes,
            }

    return result