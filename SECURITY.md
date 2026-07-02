# Security Policy

This repository is designed for public, synthetic examples only.

## Do Not Commit

- Real API keys, bot tokens, passwords, secrets, cookies, authorization headers, service-account files, or session folders
- Real customer names, phone numbers, booking records, sales records, vendor contracts, or order forms
- Real channel names, store names, internal paths, browser profiles, logs, or private operating strategy

Use `.env.example` for placeholder names only. Keep live `.env` files and production exports outside the repository.

## Dry-Run First

Every module should be safe to run against fake data. Live integrations must be added behind explicit configuration, dry-run defaults, clear audit logging, and human approval.

## Public Sample Data

Only synthetic sample data belongs in `sample_data/`. If a test requires data, create a fake fixture instead of copying operational records.

## Reporting Issues

For a security concern, open a private report through the hosting platform if available. If private reporting is not enabled, open a minimal public issue that describes the class of problem without posting credentials, customer data, logs, or exploitable details.
