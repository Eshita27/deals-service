from unittest.mock import AsyncMock, MagicMock


def create_campaign_collection():
    collection = MagicMock()

    collection.insert_one = AsyncMock()
    collection.find_one = AsyncMock()
    collection.update_one = AsyncMock()
    collection.delete_one = AsyncMock()
    collection.find = MagicMock()

    return collection

class DatabaseUnavailableError(Exception):
    pass