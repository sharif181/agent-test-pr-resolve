"""Tests for the index router."""

from fastapi.testclient import TestClient


def test_read_index_returns_hello_world(client: TestClient) -> None:
    """GET / responds 200 with the expected payload."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello AI World!"}
