# Example Adaptations

These examples use synthetic workflows only. Replace them with your own fake fixtures before testing a real business process.

## Salon

- Use `sheet-order-router` to group weekly product restock requests by supplier.
- Use `campaign-approval-workflow` to draft a same-day opening message for available service slots.
- Use `telegram-control-bot` as a pattern for manager approval before a campaign is posted.

## Local Studio

- Route class material requests by vendor or room.
- Draft a reminder for open studio hours from a fake schedule export.
- Keep a dry-run audit log of operator commands such as `pause` and `resume`.

## Small Education Center

- Group workbook or supply orders by publisher.
- Draft approval-required messages for trial-class openings.
- Keep generated messages in Markdown until an administrator approves them.

## Neighborhood Shop

- Split inventory requests by supplier from a CSV export.
- Draft a local promotion message for slow weekday hours.
- Use the command-handler pattern to require approval before any live posting adapter is added.
