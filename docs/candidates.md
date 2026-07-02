# Public Repository Candidate Review

## Recommended Public Candidates

1. Telegram operator control bot
   - Generalizable: approval, status, pause/resume, audit logging.
   - Public form: dry-run command handler and adapter boundary.
   - Do not include real bot tokens, chat IDs, channel names, or production logs.

2. Sheet or Excel order router
   - Generalizable: group orders by vendor, create per-vendor summaries, preserve audit trail.
   - Public form: CSV and `.xlsx` sample workflow with fake orders.
   - Do not include real order sheets, customer names, phone numbers, vendor contracts, or pricing.

3. Empty-slot campaign approval workflow
   - Generalizable: turn available time slots into a draft message and approval checklist.
   - Public form: fake JSON input, markdown draft output, no live publishing.
   - Do not include real booking links, staff schedules, channel cookies, or private marketing strategy.

4. AGENTS.md and Codex operating template
   - Generalizable: dry-run first, no secrets, human approval, no login bypass.
   - Public form: repository-level contributor guidance.

## Not Recommended For Direct Copy

- Expense approval automation tied to real invoices and vendor documents.
- Browser profile folders or CDP session folders.
- Search keyword systems containing real store positioning and local strategy.
- Any automation that includes live credentials, private channel IDs, or business-specific strategy.
