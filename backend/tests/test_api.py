from fastapi.testclient import TestClient

from app.main import app


def test_health_and_templates():
    with TestClient(app) as client:
        health = client.get("/health")
        templates = client.get("/api/templates")

    assert health.status_code == 200
    assert health.json()["status"] == "ok"
    assert templates.status_code == 200
    assert len(templates.json()) >= 5
