# Security Policy

This repository is designed for public, synthetic examples only. The safest default is local-only execution, dry-run behavior, and human approval before any real-world action.

## Supported Versions

The `main` branch is the only supported branch at this early stage.

## Do Not Commit

- Real API keys, bot tokens, passwords, secrets, cookies, authorization headers, service-account files, or session folders
- Real customer names, phone numbers, booking records, sales records, vendor contracts, or order forms
- Real channel names, store names, internal paths, browser profiles, logs, or private operating strategy

Use `.env.example` for placeholder names only. Keep live `.env` files and production exports outside the repository.

## Reporting A Security Issue

If you find a vulnerability or a sensitive-data exposure, please do not post the secret or private data in a public issue.

Preferred reporting channel:

```text
security contact: TODO@example.com
```

If no private contact is available, open a minimal public issue that describes the type of problem without including credentials, logs, customer data, screenshots, or exploit details.

## Dry-Run First

Every module should be safe to run against fake data. Live integrations must be added behind explicit configuration, dry-run defaults, clear audit logging, and human approval.

## Public Sample Data

Only synthetic sample data belongs in `sample_data/`. If a test requires data, create a fake fixture instead of copying operational records.
