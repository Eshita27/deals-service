from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app.core.database import db_engine
from app.main import app
from tests.mocks.mongo import create_campaign_collection


@pytest.fixture
def campaign_collection():
    return create_campaign_collection()


@pytest.fixture
def mongo_db(campaign_collection):
    db = {"campaigns": campaign_collection}
    db_engine.db = db
    db_engine.client = MagicMock()
    return db


@pytest.fixture
def mongo_db(campaign_collection):
    old_db = db_engine.db
    old_client = db_engine.client

    db_engine.db = {"campaigns": campaign_collection}
    db_engine.client = MagicMock()

    yield db_engine.db

    db_engine.db = old_db
    db_engine.client = old_client

@pytest.fixture
def valid_campaign():
    return {
            "title": "Black Friday",
            "description": "Sitewide promotion",
            "discount_percentage": 25.5,
            "target_tier": "VIP",
            "is_active": True,
    }

@pytest.fixture
def client(mongo_db, monkeypatch):
    async def fake_connect_to_mongo():
        return None

    async def fake_close_mongo_connection():
        return None

    monkeypatch.setattr(
        db_engine,
        "connect_to_mongo",
        fake_connect_to_mongo,
    )
    monkeypatch.setattr(
        db_engine,
        "close_mongo_connection",
        fake_close_mongo_connection,
    )

    with TestClient(app) as test_client:
        yield test_client