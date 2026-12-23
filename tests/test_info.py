"""Tests for the info router."""

from fastapi.testclient import TestClient


def test_get_info_returns_app_name_and_version(client: TestClient) -> None:
    """GET /info responds 200 with name and version from settings."""
    response = client.get("/info")

    assert response.status_code == 200
    assert response.json() == {
        "name": "FastAPI Boilerplate",
        "version": "0.1.0",
    }
