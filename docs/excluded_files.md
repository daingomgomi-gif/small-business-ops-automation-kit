# Excluded Files and Patterns

Do not copy these into the public repository:

- `.env`, `*.env`, `config.env`
- service account JSON, OAuth token JSON, credential files
- Telegram bot tokens, chat IDs, admin user IDs
- browser cookies, browser profiles, CDP profile folders, session storage
- `login_cookies.json` or equivalent login-cookie files
- real spreadsheet exports, order forms, invoices, tax documents, bankbook copies
- customer names, phone numbers, booking data, sales data, settlement data
- production logs that may contain identifiers or URLs
- real channel names, business names, store names, addresses, or private strategy notes
- cache folders, pytest temp folders, Chrome/Edge profile folders
- Google Drive local sync folders or absolute internal paths

Use only fake records under `sample_data`.
