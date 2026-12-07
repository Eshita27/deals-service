# tests/api/test_health.py
def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_health_reports_database_status(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert "database_connected" in response.json()


def test_health_reports_service_name(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["service"]

def test_health_returns_200_when_healthy(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_reports_database_connection(client):
    response = client.get("/health")
    assert response.json()["database_connected"] is True