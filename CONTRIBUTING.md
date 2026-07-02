# Contributing

Thanks for helping improve this small-business automation reference kit.

## Development Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python -m compileall .
```

## Contribution Rules

- Keep examples generic and reusable for many small operators.
- Default new workflows to dry-run behavior.
- Keep human approval in the loop before sending messages, publishing posts, or changing live systems.
- Use only synthetic data in tests, docs, screenshots, and samples.
- Do not add live tokens, cookies, customer data, booking data, sales data, channel IDs, internal paths, or private strategy notes.

## Pull Request Checklist

- [ ] Tests pass with `pytest`.
- [ ] Python files compile with `python -m compileall .`.
- [ ] New examples use fake data only.
- [ ] Docs explain any new configuration without showing real credentials.
- [ ] Any live adapter is opt-in and keeps dry-run as the safest default.
