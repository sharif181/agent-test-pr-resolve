"""Tests for the status router."""

from fastapi.testclient import TestClient


def test_status_returns_ok(client: TestClient) -> None:
    """GET /status responds 200 with the expected payload."""
    response = client.get("/status")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}