from src.diff import ActionsDiff


def format_diff(diff: ActionsDiff) -> str:
    if not diff.added and not diff.removed and not diff.modified:
        return "No action changes detected."

    lines: list[str] = []

    if diff.added:
        lines.append(f"Added ({len(diff.added)}):")
        for row in diff.added:
            lines.append(f"  + [{row.get('id')}] {row.get('comment')}")

    if diff.removed:
        lines.append(f"Removed ({len(diff.removed)}):")
        for row in diff.removed:
            lines.append(f"  - [{row.get('id')}] {row.get('comment')}")

    if diff.modified:
        lines.append(f"Modified ({len(diff.modified)}):")
        for action_id, info in diff.modified.items():
            name = info.get("name")
            lines.append(f"  ~ [{action_id}] {name}")
            for col, (old_val, new_val) in info.get("changes", {}).items():
                lines.append(f"      {col}: {old_val} -> {new_val}")

    return "\n".join(lines)