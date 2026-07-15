"""
Tests for GET /api/v1/health.

Run with: pytest
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_200():
    response = client.get("/api/v1/health")
    assert response.status_code == 200


def test_health_payload_shape():
    response = client.get("/api/v1/health")
    body = response.json()
    assert body["status"] == "ok"
    assert "app_name" in body
    assert "version" in body
    assert "embedding_model" in body
    assert "llm_model" in body
    assert "vector_db" in body
