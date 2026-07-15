# Small Business Ops Automation Kit

Dry-run-first AI workflow templates for small businesses, salons, studios, clinics, education centers, and local shops.

**Project Status: Early-stage open-source project**

This repository is a public, sanitized automation reference kit. It is not a personal operations backup and does not include real customer data, booking data, sales data, credentials, private channels, or internal business strategy. The examples are local-only, use synthetic sample data, and keep a human approval step before any message, campaign, or operational action would be published.

## Problem

Many small business operators repeat the same operational tasks every week:

- checking exported spreadsheet rows;
- grouping order or purchasing requests by vendor;
- preparing campaign drafts for open appointment slots;
- asking a manager or owner to approve a message;
- documenting operational decisions and audit logs;
- keeping private customer and business data out of public tools.

This project provides small, readable Python templates that show how those workflows can be standardized safely before any live integration is added.

## Key Features

- **CSV-first order routing**: split synthetic CSV or `.xlsx` order rows into per-vendor CSV files and a summary.
- **Campaign draft generation**: turn synthetic availability data into a reviewable Markdown campaign draft.
- **Telegram-style approval commands**: demonstrate an approval command handler without requiring a live Telegram bot token.
- **Dry-run defaults**: scripts run locally and do not send messages, publish posts, bypass platforms, or contact customer systems.
- **Human approval workflow**: generated output is designed for review before action.
- **Safety documentation**: security policy, threat model, excluded-file guidance, and sample-data checks.
- **CI-ready validation**: tests, Python compilation, and basic sensitive-pattern scanning.

## Intended Users

- Small business owners who want safer automation starting points
- Salon, studio, clinic, education-center, and neighborhood-shop operators
- Non-developer operators who already use spreadsheets and messaging tools
- Developers and automation builders helping local businesses standardize repeatable work

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

The default examples do not require live platform accounts or API keys.

## Basic Usage

Route synthetic order rows by vendor:

```powershell
python sheet-order-router/order_router.py --input sample_data/orders_sample.csv --output output/orders
```

Generate a human-reviewable campaign draft:

```powershell
python campaign-approval-workflow/generate_campaign.py --input sample_data/empty_slots_sample.json --output output/campaign.md
```

Run a dry-run approval command:

```powershell
python telegram-control-bot/bot.py --dry-run --command approve --request-id demo-001
```

Run validation:

```powershell
pytest
python -m compileall .
```

## Project Structure

```text
telegram-control-bot/          Dry-run approval command handler
sheet-order-router/            CSV/.xlsx order routing example
campaign-approval-workflow/    Campaign draft generation workflow
sample_data/                   Synthetic sample inputs only
tests/                         Pytest regression and safety tests
docs/                          Threat model, examples, scan notes, application drafts
.github/workflows/             CI workflow
AGENTS.md                      Contributor guidance for Codex-assisted work
CONTRIBUTING.md                Contribution guide
SECURITY.md                    Security and sensitive-data policy
LICENSE                        MIT License
```

## Example Workflow

1. A local operator exports order rows from a spreadsheet into CSV.
2. `sheet-order-router` groups rows by vendor and writes reviewable CSV output.
3. The operator identifies open appointment or service slots from synthetic or approved input data.
4. `campaign-approval-workflow` creates a draft campaign message.
5. A manager reviews the draft and approves, rejects, pauses, or checks status through the approval-command pattern.
6. Any future live adapter remains opt-in and must keep dry-run, audit logging, and human approval safeguards.

## Roadmap

- Add more synthetic examples for retail, education centers, clinics, and studios.
- Add optional adapter interfaces while keeping live integrations disabled by default.
- Improve validation messages for missing spreadsheet columns and stale approval commands.
- Add issue and pull request templates for community feedback.
- Add more maintainer automation for docs checks, sample-data generation, and safety reviews.

## Contributing

Contributions are welcome when they keep the repository generic, reusable, and safe for public use. Please read `CONTRIBUTING.md` before opening an issue or pull request.

Good contributions include:

- new synthetic sample workflows;
- additional tests;
- clearer documentation;
- safer validation checks;
- small, well-scoped templates for common small-business operations.

Do not contribute real customer data, live credentials, private channel names, exported business records, or screenshots from production systems.

## License

This project is released under the MIT License. See `LICENSE` for details.

## Maintainer

Maintained by `daingomgomi-gif`.

The maintainer created this repository as an early-stage public reference kit for AI-assisted small-business operations automation. The goal is to keep the project publicly available, improve the examples over time, and make it useful for other small business owners and automation builders who want safe, dry-run-first workflow templates.
