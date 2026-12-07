# tests/business/test_campaign_business_rules.py
import pytest
from app.models.campaign import CampaignModel


def valid_campaign(**overrides):
    payload = {
        "title": "Black Friday",
        "description": "Sitewide promotion",
        "discount_percentage": 25.5,
        "target_tier": "VIP",
        "is_active": True,
    }
    payload.update(overrides)
    return payload


def test_valid_campaign_is_created():
    campaign = CampaignModel(**valid_campaign())

    assert campaign.discount_percentage == 25.5
    assert campaign.is_active is True


@pytest.mark.parametrize("discount", [0, 101, -1])
def test_campaign_rejects_invalid_discount(discount):
    with pytest.raises(ValueError):
        CampaignModel(**valid_campaign(discount_percentage=discount))


def test_campaign_is_active_by_default():
    payload = valid_campaign()
    payload.pop("is_active")

    campaign = CampaignModel(**payload)

    assert campaign.is_active is True