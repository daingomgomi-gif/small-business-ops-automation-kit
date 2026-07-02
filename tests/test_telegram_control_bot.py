from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

from conftest import load_module


bot = load_module("telegram_control_bot", "telegram-control-bot/bot.py")


def test_dry_run_command_accepts_allowlisted_command() -> None:
    event = bot.build_event("approve", "demo-001", "sample-operator")

    assert event["command"] == "approve"
    assert event["dry_run"] is True
    assert event["actor"] == "sample-operator"


def test_invalid_command_is_rejected() -> None:
    with pytest.raises(ValueError, match="Unsupported command"):
        bot.validate_command("send-now")


def test_old_command_is_rejected() -> None:
    now = datetime(2026, 7, 2, 12, 0, tzinfo=timezone.utc)
    old = now - timedelta(seconds=bot.MAX_COMMAND_AGE_SECONDS + 1)

    with pytest.raises(ValueError, match="too old"):
        bot.validate_command("approve", issued_at=old, now=now)
