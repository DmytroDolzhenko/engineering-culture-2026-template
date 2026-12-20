from pathlib import Path

from fastapi.testclient import TestClient

from app import reports
from app.main import app
from app.storage import storage

client = TestClient(app)


def test_summary_counts_statuses() -> None:
    storage.clear()
    client.post("/items", json={"title": "Перший"})
    client.post("/items", json={"title": "Другий"})

    assert client.get("/reports/summary").json()["new"] == 2


def test_export_csv_returns_created_item(tmp_path: Path, monkeypatch) -> None:
    storage.clear()
    monkeypatch.setattr(reports, "EXPORT_DIR", str(tmp_path / "exports"))
    client.post("/items", json={"title": "Знайдений ключ"})

    response = client.get("/reports/export.csv")

    assert response.status_code == 200
    assert "Знайдений ключ" in response.text
    assert (tmp_path / "exports" / "items.csv").exists()


def test_export_csv_blocks_path_traversal(tmp_path: Path, monkeypatch) -> None:
    storage.clear()
    export_dir = tmp_path / "exports"
    monkeypatch.setattr(reports, "EXPORT_DIR", str(export_dir))
    client.post("/items", json={"title": "Запис для перевірки"})

    response = client.get("/reports/export.csv", params={"filename": "../escape.csv"})

    assert response.status_code in {400, 422}
    assert not (tmp_path / "escape.csv").exists()
