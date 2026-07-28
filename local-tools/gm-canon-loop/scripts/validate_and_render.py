from __future__ import annotations

import argparse
import json
import pathlib
import re
from collections import defaultdict
from typing import Any

from jsonschema import Draft202012Validator


SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
SCHEMA_DIR = SCRIPT_DIR.parent / "schemas"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate candidate state and render review files.")
    parser.add_argument("--official-sources", required=True, type=pathlib.Path)
    parser.add_argument("--events", required=True, type=pathlib.Path)
    parser.add_argument("--diffs", required=True, type=pathlib.Path)
    parser.add_argument("--output-dir", required=True, type=pathlib.Path)
    return parser.parse_args()


def read_jsonl(path: pathlib.Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise ValueError(f"文件不存在：{path}")
    rows: list[dict[str, Any]] = []
    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8-sig").splitlines(),
        start=1,
    ):
        if not raw_line.strip():
            continue
        try:
            value = json.loads(raw_line)
        except json.JSONDecodeError as error:
            raise ValueError(f"{path}:{line_number}: JSON 解析失败：{error}") from error
        if not isinstance(value, dict):
            raise ValueError(f"{path}:{line_number}: 每行必须是 JSON object。")
        value["_line"] = line_number
        rows.append(value)
    return rows


def load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def validate_rows(
    rows: list[dict[str, Any]],
    schema_name: str,
    source_path: pathlib.Path,
) -> list[str]:
    validator = Draft202012Validator(load_schema(schema_name))
    errors: list[str] = []
    for row in rows:
        clean_row = {key: value for key, value in row.items() if key != "_line"}
        for error in sorted(validator.iter_errors(clean_row), key=lambda item: list(item.path)):
            location = ".".join(str(part) for part in error.path) or "<root>"
            errors.append(f"{source_path}:{row['_line']}:{location}: {error.message}")
    return errors


def seconds(value: str) -> float:
    match = re.fullmatch(r"(\d{2,}):(\d{2}):(\d{2})(?:\.(\d{3}))?", value)
    if not match:
        raise ValueError(value)
    hours, minutes, secs, milliseconds = match.groups()
    return (
        int(hours) * 3600
        + int(minutes) * 60
        + int(secs)
        + int(milliseconds or "0") / 1000
    )


def duplicates(rows: list[dict[str, Any]], key: str) -> set[str]:
    seen: set[str] = set()
    repeated: set[str] = set()
    for row in rows:
        value = row.get(key)
        if not isinstance(value, str):
            continue
        if value in seen:
            repeated.add(value)
        seen.add(value)
    return repeated


def cross_validate(
    sources: list[dict[str, Any]],
    events: list[dict[str, Any]],
    diffs: list[dict[str, Any]],
) -> list[str]:
    errors: list[str] = []
    source_ids = {row.get("source_id") for row in sources}
    event_ids = {row.get("event_id") for row in events}

    for rows, key, label in (
        (sources, "source_id", "official_source"),
        (events, "event_id", "session_event"),
        (diffs, "diff_id", "canon_diff"),
    ):
        for value in sorted(duplicates(rows, key)):
            errors.append(f"{label}: 重复 ID：{value}")

    for row in events:
        try:
            if seconds(row["ts_end"]) < seconds(row["ts_start"]):
                errors.append(f"session_event {row.get('event_id')}: ts_end 早于 ts_start")
        except (KeyError, TypeError, ValueError):
            pass

    for row in diffs:
        diff_id = row.get("diff_id", "<unknown>")
        missing_events = set(row.get("evidence_event_ids", [])) - event_ids
        if missing_events:
            errors.append(f"canon_diff {diff_id}: 不存在的 event 引用：{sorted(missing_events)}")

        relation = row.get("official_relation")
        refs = row.get("official_source_ids", [])
        missing_sources = set(refs) - source_ids
        if missing_sources:
            errors.append(f"canon_diff {diff_id}: 不存在的 official_source：{sorted(missing_sources)}")
        if relation in {"matches", "diverges", "extends"} and not refs:
            errors.append(f"canon_diff {diff_id}: {relation} 必须给出 official_source_ids")
        if row.get("review_status") == "approved":
            if not row.get("reviewed_by") or not row.get("reviewed_at"):
                errors.append(f"canon_diff {diff_id}: approved 必须包含 reviewed_by 和 reviewed_at")
    return errors


def is_obsidian_target(path: pathlib.Path) -> bool:
    resolved = path.expanduser().resolve()
    return any((candidate / ".obsidian").is_dir() for candidate in (resolved, *resolved.parents))


def markdown_value(value: Any) -> str:
    if isinstance(value, (dict, list)):
        text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    elif value is None:
        text = "null"
    else:
        text = str(value)
    return text.replace("|", "\\|").replace("\n", " ")


def write_review_queue(
    path: pathlib.Path,
    sources: list[dict[str, Any]],
    events: list[dict[str, Any]],
    diffs: list[dict[str, Any]],
) -> None:
    source_by_id = {row["source_id"]: row for row in sources}
    lines = [
        "# Canon 候选审核队列",
        "",
        "> 本文件不构成正式 canon。只有人工批准的条目才能另行写入正式笔记。",
        "",
        "## 候选差异",
        "",
        "| 状态 | 实体 | 字段 | 旧值 | 新值 | 桌上证据 | 官方关系 | 官方来源 | 可见性 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for diff in sorted(diffs, key=lambda row: row["diff_id"]):
        source_labels = []
        for source_id in diff["official_source_ids"]:
            source = source_by_id[source_id]
            source_labels.append(f"{source_id}: {source['title']} {markdown_value(source['locator'])}")
        lines.append(
            "| "
            + " | ".join(
                [
                    diff["review_status"],
                    f"{diff['entity_type']}:{diff['entity_id']}",
                    diff["field"],
                    markdown_value(diff["old_value"]),
                    markdown_value(diff["new_value"]),
                    ", ".join(diff["evidence_event_ids"]),
                    diff["official_relation"],
                    "; ".join(source_labels) or "unknown",
                    diff["visibility"],
                ]
            )
            + " |"
        )

    lines.extend(["", "## 事件证据", ""])
    for event in sorted(events, key=lambda row: seconds(row["ts_start"])):
        lines.append(
            f"- [{event['ts_start']}–{event['ts_end']}] "
            f"**{event['event_type']}** {event['summary']} "
            f"(参与者：{', '.join(event['participants']) or 'unknown'}；"
            f"置信度：{event['confidence']:.2f}；可见性：{event['visibility']})"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_recap(path: pathlib.Path, events: list[dict[str, Any]], player_safe: bool) -> None:
    selected = [
        event for event in events if not player_safe or event["visibility"] == "player_safe"
    ]
    title = "玩家安全版 Recap 草稿" if player_safe else "GM 私密版 Recap 草稿"
    lines = [
        f"# {title}",
        "",
        "> 草稿来自未批准的候选事件；发布前必须由 GM 复核。",
        "",
    ]
    for event in sorted(selected, key=lambda row: seconds(row["ts_start"])):
        lines.append(f"- [{event['ts_start']}] {event['summary']}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_next_session_brief(
    path: pathlib.Path,
    events: list[dict[str, Any]],
    diffs: list[dict[str, Any]],
) -> None:
    by_type: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        by_type[event["event_type"]].append(event)

    lines = [
        "# 下一次备团一页输入",
        "",
        "> 输入包含 pending 候选，未获 GM 批准前不得视为 canon。",
        "",
        "## 上次会的状态变化",
        "",
    ]
    changed_events = [event for event in events if event["state_changes"]]
    lines.extend(
        f"- [{event['ts_start']}] {event['summary']}" for event in changed_events
    )
    if not changed_events:
        lines.append("- 无候选状态变化。")

    lines.extend(["", "## 开放线索与任务", ""])
    open_events = by_type["open_thread"] + by_type["quest"]
    lines.extend(f"- [{event['ts_start']}] {event['summary']}" for event in open_events)
    if not open_events:
        lines.append("- 无。")

    lines.extend(["", "## 官方基线冲突或未知", ""])
    conflict_diffs = [
        diff for diff in diffs if diff["official_relation"] in {"diverges", "unknown"}
    ]
    lines.extend(
        f"- {diff['entity_type']}:{diff['entity_id']}.{diff['field']}："
        f"{markdown_value(diff['old_value'])} → {markdown_value(diff['new_value'])} "
        f"({diff['official_relation']}; {diff['review_status']})"
        for diff in conflict_diffs
    )
    if not conflict_diffs:
        lines.append("- 无。")

    lines.extend(["", "## NPC、阵营、任务和物品候选更新", ""])
    candidate_diffs = [
        diff
        for diff in diffs
        if diff["entity_type"] in {"npc", "faction", "quest", "item", "relationship"}
    ]
    lines.extend(
        f"- [{diff['review_status']}] {diff['entity_type']}:{diff['entity_id']} "
        f"{diff['field']} → {markdown_value(diff['new_value'])}"
        for diff in candidate_diffs
    )
    if not candidate_diffs:
        lines.append("- 无。")

    lines.extend(
        [
            "",
            "## 开场前必须人工决定",
            "",
            "- 批准或拒绝所有影响下一次会的 pending diff。",
            "- 检查 player-safe recap 是否泄露 GM-private 信息。",
            "- 骰子、HP、法术位、库存和规则合法性以 VTT/角色卡/确定性记录为准。",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = parse_args()
    if is_obsidian_target(args.output_dir):
        raise SystemExit("拒绝写入：output-dir 位于 Obsidian vault 内。请使用独立审核目录。")

    try:
        sources = read_jsonl(args.official_sources)
        events = read_jsonl(args.events)
        diffs = read_jsonl(args.diffs)
    except ValueError as error:
        raise SystemExit(str(error)) from error

    errors = []
    errors.extend(validate_rows(sources, "official-source.schema.json", args.official_sources))
    errors.extend(validate_rows(events, "session-event.schema.json", args.events))
    errors.extend(validate_rows(diffs, "canon-diff.schema.json", args.diffs))
    errors.extend(cross_validate(sources, events, diffs))
    if errors:
        raise SystemExit("验证失败：\n- " + "\n- ".join(errors))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_review_queue(args.output_dir / "review-queue.md", sources, events, diffs)
    write_recap(args.output_dir / "gm-private-recap.md", events, player_safe=False)
    write_recap(args.output_dir / "player-safe-recap.md", events, player_safe=True)
    write_next_session_brief(args.output_dir / "next-session-brief.md", events, diffs)
    print(args.output_dir.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
