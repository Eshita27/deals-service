# tests/contract/test_campaign_contract.py
import pytest
from app.main import app
from app.models.campaign import CampaignModel, CampaignUpdateModel


def test_campaign_request_model_has_required_fields():
    fields = CampaignModel.model_fields

    assert "title" in fields
    assert "description" in fields
    assert "discount_percentage" in fields
    assert "target_tier" in fields


@pytest.mark.parametrize(
    "payload",
    [
        {"title": "A", "description": "B", "discount_percentage": 20, "target_tier": "VIP"},
        {"title": "C", "description": "D", "discount_percentage": 10.5, "target_tier": "Retail"},
    ],
)
def test_valid_campaign_payloads_satisfy_contract(payload):
    campaign = CampaignModel(**payload)

    assert campaign.model_dump()["discount_percentage"] > 0


def test_openapi_exposes_campaign_endpoints():
    schema = app.openapi()

    assert "/api/v1/campaigns/" in schema["paths"]
    assert "/api/v1/campaigns/{campaign_id}" in schema["paths"]