# Campaign Approval Workflow Template

Generates a campaign draft from available time slots and leaves final approval or publishing to a human operator.

The default example reads synthetic empty-slot data and writes a Markdown draft. It does not publish to social media, messaging channels, booking systems, or customer lists.

```powershell
python campaign-approval-workflow/generate_campaign.py --input sample_data/empty_slots_sample.json --output output/campaign.md
```

Review the output manually before adapting the wording for a real business.
