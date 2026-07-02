from __future__ import annotations

from conftest import REPO_ROOT, load_module


campaign = load_module("generate_campaign", "campaign-approval-workflow/generate_campaign.py")


def test_campaign_generator_creates_approval_draft() -> None:
    data = campaign.load_input(REPO_ROOT / "sample_data" / "empty_slots_sample.json")
    draft = campaign.build_campaign(data)

    assert "# Sample Local Studio Campaign Draft" in draft
    assert "Approval checklist:" in draft
    assert "Publish only after a human operator approves." in draft
