"""Tests for the version router."""

from fastapi.testclient import TestClient


def test_get_version_returns_version(client: TestClient) -> None:
    """GET /version responds 200 with the expected payload."""
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {"version": "0.1.0"}
