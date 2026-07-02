# Telegram-Style Approval Command Handler

This module demonstrates a Telegram-style approval command handler. It is a dry-run approval bot template: adapter-ready, but with no live Telegram integration by default.

It accepts a small allowlist of operator commands such as `approve`, `reject`, `status`, `pause`, and `resume`, then writes an audit event. Unsupported commands and stale commands are rejected.

```powershell
python telegram-control-bot/bot.py --dry-run --command approve --request-id demo-001
```

Live Telegram integration is intentionally outside the default path. Keep real bot tokens, chat IDs, and admin user IDs in local environment variables only, using `.env.example` as a placeholder reference.
