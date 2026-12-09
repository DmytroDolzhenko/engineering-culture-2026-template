from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_created_item_is_readable_back():
    storage.clear()

    created = client.post("/items", json={"title": "Перший запис"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    assert client.get("/items").json() != []
    assert client.get(f"/items/{item_id}").json()["title"] == "Перший запис"

def test_items_search_matches_title_without_case_sensitivity():
    storage.clear()

    client.post("/items", json={"title": "Червоний рюкзак"})
    client.post("/items", json={"title": "Синя парасоля"})

    response = client.get("/items", params={"q": "РЮКЗАК"})

    assert response.status_code == 200
    assert [item["title"] for item in response.json()] == ["Червоний рюкзак"]


def test_items_search_with_empty_query_returns_all_items():
    storage.clear()

    client.post("/items", json={"title": "Червоний рюкзак"})
    client.post("/items", json={"title": "Синя парасоля"})

    response = client.get("/items", params={"q": ""})

    assert response.status_code == 200
    assert len(response.json()) == 2

def test_delete_item_removes_it_from_the_list():
    storage.clear()

    created = client.post("/items", json={"title": "Червоний рюкзак"})
    item_id = created.json()["id"]

    response = client.delete(f"/items/{item_id}")

    assert response.status_code == 204
    assert client.get("/items").json() == []


def test_delete_missing_item_returns_404():
    storage.clear()

    response = client.delete("/items/999")

    assert response.status_code == 404