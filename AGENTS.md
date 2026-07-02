# AGENTS.md

## Project Purpose

Build reusable, privacy-safe automation templates for small-business operations.

## Safety Rules

- Do not commit `.env`, API keys, tokens, cookies, browser profiles, customer data, revenue data, booking data, or real channel IDs.
- Use fake sample data only.
- Keep live actions behind explicit dry-run checks and human approval.
- Do not implement login bypass, automatic publishing, payment movement, bid changes, or private admin scraping.
- Prefer CSV, `.xlsx`, and JSON fixtures generated from synthetic data over real spreadsheets.

## Development Workflow

1. Inspect the target module and sample data.
2. Keep changes narrow and generic.
3. Run the relevant script with sample data.
4. Confirm no sensitive strings are introduced.
5. Update README or docs only when behavior changes.

## Validation Commands

```powershell
python sheet-order-router/order_router.py --input sample_data/orders_sample.csv --output output/orders
python campaign-approval-workflow/generate_campaign.py --input sample_data/empty_slots_sample.json --output output/campaign.md
python telegram-control-bot/bot.py --dry-run --command approve --request-id demo-001
pytest
python -m compileall .
```
