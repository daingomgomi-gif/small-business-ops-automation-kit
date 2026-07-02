# Proposed Public Repository Structure

Recommended repository name:

```text
small-business-ops-automation-kit
```

Recommended structure:

```text
small-business-ops-automation-kit/
  telegram-control-bot/
    README.md
    bot.py
  sheet-order-router/
    README.md
    order_router.py
  campaign-approval-workflow/
    README.md
    generate_campaign.py
  docs/
    candidates.md
    excluded_files.md
    examples.md
    sensitive_scan.md
    openai_codex_application.md
    repo_structure.md
    threat_model.md
  sample_data/
    orders_sample.csv
    orders_sample.xlsx
    empty_slots_sample.json
  tests/
    test_campaign_workflow.py
    test_sample_data_safety.py
    test_sheet_order_router.py
    test_telegram_control_bot.py
  .github/workflows/
    ci.yml
  .env.example
  .gitignore
  AGENTS.md
  CHANGELOG.md
  CONTRIBUTING.md
  LICENSE
  pyproject.toml
  README.md
  requirements.txt
  SECURITY.md
```

This structure is appropriate because each reusable workflow is independently understandable, while shared safety guidance lives at the repository root.

Possible future additions:

- `shared/` for common audit logging and config helpers if modules begin to duplicate logic.
- `docs/screenshots/` only with synthetic screenshots, never real dashboards or channels.
