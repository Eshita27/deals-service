# tests/api/test_campaign_api.py
from bson import ObjectId
from datetime import datetime, timezone

from pymongo.errors import PyMongoError

from tests.mocks.mongo import DatabaseUnavailableError


def test_create_campaign(client, campaign_collection, valid_campaign):
    campaign_id = ObjectId()

    campaign_collection.insert_one.return_value.inserted_id = campaign_id
    campaign_collection.find_one.return_value = {
        "_id": campaign_id,
        "created_at": datetime.now(timezone.utc),
        **valid_campaign,
    }

    response = client.post("/api/v1/campaigns/", json=valid_campaign)

    assert response.status_code == 201
    assert response.json()["data"]["id"] == str(campaign_id)


def test_invalid_campaign_id_returns_bad_request(client):
    response = client.get("/api/v1/campaigns/not-an-object-id")

    assert response.status_code == 400
    assert "Invalid" in response.json()["detail"]


def test_invalid_discount_returns_validation_error(client, valid_campaign):
    valid_campaign["discount_percentage"] = 101

    response = client.post("/api/v1/campaigns/", json=valid_campaign)

    assert response.status_code == 422

def test_missing_campaign_returns_404(client, campaign_collection):
    campaign_collection.find_one.return_value = None

    response = client.get(
        "/api/v1/campaigns/507f1f77bcf86cd799439011"
    )

    assert response.status_code == 404


def test_database_failure_returns_503(
    client,
    campaign_collection,
):
    campaign_collection.find.side_effect = PyMongoError(
        "Database unavailable"
    )

    response = client.get("/api/v1/campaigns/")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database unavailable"