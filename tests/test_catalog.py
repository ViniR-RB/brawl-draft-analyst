from fastapi.testclient import TestClient
from app.main import create_app


def test_source_catalog_lifecycle():
    client = TestClient(create_app([]))
    payload = {"source_match_id":"worlds-2026-001","tournament_id":"worlds-2026","vod_url":"https://youtube.com/watch?v=test"}
    response = client.post("/v1/source-matches", json=payload)
    assert response.status_code == 201
    assert client.get("/v1/source-matches", params={"status":"pending"}).json()[0]["source_match_id"] == "worlds-2026-001"
    assert client.post("/v1/source-matches", json=payload).status_code == 409

def test_source_catalog_uses_sqlite_when_database_is_configured(tmp_path):
    database = tmp_path / "catalog.db"
    client = TestClient(create_app([], database=database))
    payload = {"source_match_id":"persisted-1","tournament_id":"worlds-2026","vod_url":"https://youtube.com/watch?v=persisted"}
    assert client.post("/v1/source-matches", json=payload).status_code == 201
    restarted = TestClient(create_app([], database=database))
    assert restarted.get("/v1/source-matches").json()[0]["source_match_id"] == "persisted-1"
