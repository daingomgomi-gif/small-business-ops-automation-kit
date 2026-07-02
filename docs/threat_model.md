# Threat Model

This kit is intentionally small, public, and dry-run first. The main risk is not complex infrastructure compromise; it is accidentally copying private operational data into a public template.

## Key Risks

- Token exposure: a live bot token, API key, service-account file, cookie, session folder, or authorization header is committed.
- Customer information exposure: names, phone numbers, booking details, purchase history, sales records, or messages are copied into samples or tests.
- Automatic sending mistake: a script posts to a live messaging channel or customer list before a human checks the output.
- Incorrect approval handling: a stale, unsupported, or forged operator command is treated as valid.
- Internal context leakage: real store names, channel names, local paths, vendor names, or private operating strategy appears in docs.

## Mitigations

- `.env.example` contains placeholder names only and no real values.
- `.gitignore` excludes local environment files, caches, logs, output folders, and credential-like files.
- Modules default to dry-run examples that do not connect to live platforms.
- Human approval remains part of the workflow before publishing or sending.
- `sample_data/` contains synthetic data only.
- Tests reject stale or unsupported operator commands.
- CI runs tests, Python compilation, and a simple sensitive-pattern scan.

## Out Of Scope

This repository does not provide production-grade identity management, queueing, rate limiting, platform-specific webhook verification, or secure secret storage. Add those controls before adapting any module to a live business environment.
