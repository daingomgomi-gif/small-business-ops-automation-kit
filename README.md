# Small Business Ops Automation Kit

A dry-run-first operations automation reference kit for small businesses, salons, studios, clinics, education centers, and local shops.

This repository is not a personal operations backup. It is a sanitized, reusable template repo for non-developer operators who want to standardize repetitive spreadsheet, messaging-approval, and campaign-drafting work without exposing private data. Every default example is local-only, uses synthetic sample data, and stops at human approval before any real-world action.

## Problem

Many non-developer operators repeat the same manual workflow every week:

- download or export order rows from a sheet;
- group requests by vendor, location, or staff owner;
- draft a customer-facing message for empty slots or local campaigns;
- ask someone to approve the action before it is sent;
- keep an audit trail without leaking private data.

This kit turns those patterns into small, inspectable Python templates that can be adapted without connecting to production systems first. It intentionally avoids automatic publishing, automatic sending, platform-bypass automation, and live credential use.

## Target Users

- Small business owners and managers
- Salon, clinic, studio, education-center, and neighborhood-shop operators
- Non-developer operators who use spreadsheets and messaging tools
- Developers helping local businesses standardize repeatable back-office work

## Why Open Source

Local operators often need automation, but most examples assume a full engineering team or direct access to live customer systems. This project provides a public, low-risk starting point: fake data, simple scripts, dry-run behavior, approval checkpoints, CI tests, and documentation that explains what must stay out of a public repository.

Codex can help maintain this kit by generating tests, reviewing pull requests against `AGENTS.md`, improving docs, producing additional synthetic fixtures, and checking that new templates remain dry-run-first and privacy-safe.

## Modules

- `telegram-control-bot`: a Telegram-style approval command handler. It is adapter-ready, but has no live Telegram integration by default.
- `sheet-order-router`: a CSV-first order router that also accepts synthetic `.xlsx` input and writes per-vendor CSV files plus a summary.
- `campaign-approval-workflow`: turns available time-slot data into a campaign draft with a human approval checklist.
- `sample_data`: synthetic inputs only. No real customer, booking, sales, vendor, or channel data.
- `docs`: public packaging notes, safety guidance, example use cases, threat model, and OpenAI Codex for Open Source draft text.
- `AGENTS.md`: contributor rules for Codex-assisted work.

## Safety Principles

- Dry-run first. Scripts should be safe to execute without contacting live services.
- Human approval workflow. Generated messages and operational commands stop before publishing or sending.
- Synthetic data only. Samples are fake and intentionally generic.
- No live platform connection by default. The examples do not directly connect to Telegram, Google Sheets, booking systems, customer lists, or messaging channels.
- Audit visible actions. Operator commands are logged to local JSONL output when run.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run examples:

```powershell
python sheet-order-router/order_router.py --input sample_data/orders_sample.csv --output output/orders
python campaign-approval-workflow/generate_campaign.py --input sample_data/empty_slots_sample.json --output output/campaign.md
python telegram-control-bot/bot.py --dry-run --command approve --request-id demo-001
```

Optional `.xlsx` input is supported:

```powershell
python sheet-order-router/order_router.py --input sample_data/orders_sample.xlsx --output output/orders
```

## Tests

```powershell
pip install -r requirements.txt
pytest
python -m compileall .
```

## Configuration

Use `.env.example` as a placeholder template only. Never commit `.env`, live tokens, service-account JSON, browser cookies, session folders, exported customer data, or real business spreadsheets.

## Repository Structure

```text
telegram-control-bot/
sheet-order-router/
campaign-approval-workflow/
docs/
sample_data/
tests/
.github/workflows/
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

## Security Notes

Before adapting this kit to a live store, keep production credentials and private data outside the repository. Any live integration should require:

1. explicit environment variables;
2. a human approval step;
3. audit logging;
4. fake-data tests before production data is connected.

See `SECURITY.md` and `docs/threat_model.md` for the public-data policy and risk model.

## Roadmap

- Add optional adapters for live messaging platforms behind explicit dry-run gates.
- Add more synthetic sample datasets for service businesses, education centers, and local retail.
- Add richer validation for spreadsheet columns and approval states.
- Add example GitHub Issues templates for operator workflow requests.
- Add screenshots generated from synthetic data only.
