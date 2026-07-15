# Contributing

Thanks for helping improve Small Business Ops Automation Kit.

This project is an early-stage public template for safe small-business operations automation. Contributions should stay generic, dry-run-first, and reusable by many local operators.

## Ways To Contribute

- Open an issue describing a workflow template that would help small businesses.
- Suggest documentation improvements or safer wording.
- Add synthetic sample data for a new use case.
- Add tests for routing, campaign drafting, approval handling, or sensitive-data checks.
- Improve validation errors and dry-run behavior.

## Development Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python -m compileall .
```

## Pull Request Guidelines

- Keep changes small and focused.
- Explain the workflow or safety issue the PR addresses.
- Add or update tests when behavior changes.
- Update docs when user-facing behavior changes.
- Keep live integrations opt-in and disabled by default.

## Sensitive Data Rules

Do not include:

- real API keys, tokens, passwords, cookies, session files, or service-account files;
- customer names, phone numbers, booking data, sales data, or order exports;
- real channel names, store names, staff schedules, private strategy notes, or internal paths;
- screenshots or logs from production tools.

Use synthetic examples only.

## PR Checklist

- [ ] `pytest` passes.
- [ ] `python -m compileall .` passes.
- [ ] New examples use synthetic data only.
- [ ] No credentials, customer data, private channel names, or internal paths were added.
- [ ] Any live adapter remains opt-in and dry-run-first.
