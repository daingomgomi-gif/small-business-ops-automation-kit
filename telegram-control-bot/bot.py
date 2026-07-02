from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path


VALID_COMMANDS = {"approve", "reject", "status", "pause", "resume"}
MAX_COMMAND_AGE_SECONDS = 300


def parse_issued_at(value: str | None) -> datetime:
    if not value:
        return datetime.now(timezone.utc)
    normalized = value.replace("Z", "+00:00")
    issued_at = datetime.fromisoformat(normalized)
    if issued_at.tzinfo is None:
        issued_at = issued_at.replace(tzinfo=timezone.utc)
    return issued_at.astimezone(timezone.utc)


def validate_command(command: str, issued_at: datetime | None = None, now: datetime | None = None) -> None:
    if command not in VALID_COMMANDS:
        raise ValueError(f"Unsupported command: {command}")
    current_time = now or datetime.now(timezone.utc)
    command_time = issued_at or current_time
    if command_time < current_time - timedelta(seconds=MAX_COMMAND_AGE_SECONDS):
        raise ValueError("Command is too old to process")


def build_event(command: str, request_id: str, actor: str = "local-operator", issued_at: str | None = None) -> dict:
    command_time = parse_issued_at(issued_at)
    validate_command(command, command_time)
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "issued_at": command_time.isoformat(),
        "command": command,
        "request_id": request_id,
        "actor": actor,
        "dry_run": True,
    }


def append_audit_log(event: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fp:
        fp.write(json.dumps(event, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Dry-run Telegram control command handler.")
    parser.add_argument("--command", required=True, choices=sorted(VALID_COMMANDS))
    parser.add_argument("--request-id", required=True)
    parser.add_argument("--actor", default="local-operator")
    parser.add_argument("--issued-at", help="Optional ISO timestamp. Commands older than five minutes are rejected.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--audit-log", default="output/telegram_control_audit.jsonl")
    args = parser.parse_args()

    event = build_event(args.command, args.request_id, args.actor, args.issued_at)
    event["dry_run"] = bool(args.dry_run or os.environ.get("DRY_RUN", "true").lower() == "true")
    append_audit_log(event, Path(args.audit_log))
    print(json.dumps(event, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
