from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_summary_lists_items(monkeypatch):
    monkeypatch.setenv("INTERNAL_API_KEY", "test-key")
    storage.clear()
    client.post("/items", json={"title": "Перший запис"})

    response = client.get("/summary", headers={"X-Internal-Key": "test-key"})

    assert response.status_code == 200
    assert "Перший запис" in response.text


def test_summary_rejects_wrong_key(monkeypatch):
    monkeypatch.setenv("INTERNAL_API_KEY", "test-key")

    response = client.get("/summary", headers={"X-Internal-Key": "wrong-key"})

    assert response.status_code == 401


def test_summary_rejects_missing_header(monkeypatch):
    monkeypatch.setenv("INTERNAL_API_KEY", "test-key")

    response = client.get("/summary")

    assert response.status_code == 401


def test_summary_is_disabled_without_environment_key(monkeypatch):
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)

    response = client.get("/summary", headers={"X-Internal-Key": "test-key"})

    assert response.status_code == 503
