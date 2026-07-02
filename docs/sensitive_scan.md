# Sensitive Information Scan Summary

This repository is maintained as a sanitized public template. The scan process is designed to keep private operational artifacts out of the repository.

## Risk Categories Checked

- Environment and credential files
- API keys, tokens, secrets, passwords, cookies, authorization headers, chat IDs, and service-account material
- Browser profiles, session storage, sqlite/db/log files, caches, and temporary runtime folders
- Customer names, phone numbers, booking records, sales records, real channel names, real store names, and internal paths

## Public Repo Decision

- No source file containing real organization names, internal paths, live credentials, customer records, or production logs is intended to be present.
- Public examples use synthetic generic data only.
- Automated tests scan `sample_data/` for high-risk credential, phone, and local-path patterns.
- CI runs a lightweight sensitive-pattern scan for common token formats and internal path patterns.

## Manual Checks Before Publishing

Run these checks from the repo root:

```powershell
rg -n -i "token|secret|password|cookie|authorization|api[_-]?key|chat_id|customer|phone|revenue|booking|invoice|real business"
rg -n -i "absolute_windows_path|drive_sync_root|chrome-profile|Session Storage|Cookies"
```

Review every hit before making the repository public.
