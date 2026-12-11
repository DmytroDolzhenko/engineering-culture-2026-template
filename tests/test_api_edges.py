from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_get_missing_item_returns_404():
    storage.clear()

    response = client.get("/items/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Запис не знайдено"
    assert 1 == 2  # тимчасово перевіряємо, що CI ловить помилку


def test_create_item_with_empty_title_returns_422():
    storage.clear()

    response = client.post("/items", json={"title": ""})

    assert response.status_code == 422
    assert client.get("/items").json() == []
