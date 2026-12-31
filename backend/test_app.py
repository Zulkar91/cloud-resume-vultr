import importlib
from fastapi.testclient import TestClient


def get_test_client(tmp_path, monkeypatch):
    db_file = tmp_path / "test_visits.db"
    monkeypatch.setenv("DB_PATH", str(db_file))
    import app as app_module
    importlib.reload(app_module)
    return TestClient(app_module.app)


def test_health_endpoint(tmp_path, monkeypatch):
    client = get_test_client(tmp_path, monkeypatch)
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_visits_returns_valid_json(tmp_path, monkeypatch):
    client = get_test_client(tmp_path, monkeypatch)
    res = client.get("/api/visits")
    assert res.status_code == 200
    data = res.json()
    assert "visits" in data
    assert isinstance(data["visits"], int)
    assert data["visits"] == 1


def test_visits_increments_on_each_call(tmp_path, monkeypatch):
    client = get_test_client(tmp_path, monkeypatch)
    first = client.get("/api/visits").json()["visits"]
    second = client.get("/api/visits").json()["visits"]
    assert second == first + 1
