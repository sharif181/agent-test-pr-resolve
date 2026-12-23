"""Tests for the health router."""

from fastapi.testclient import TestClient
from app.main import create_app
from app.core.config import Settings


def test_health_check_returns_ok(client: TestClient) -> None:
    """GET /health responds 200 with the expected payload."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_prefix_with_trailing_slash():
    """Test that API_PREFIX with trailing slash works correctly."""
    app = create_app(Settings(api_prefix="/api/"))
    client = TestClient(app)
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
