from fastapi.testclient import TestClient
from app.main import create_app

def test_source_import_and_update(tmp_path):
    db = tmp_path / "api.sqlite"; csv = tmp_path / "queue.csv"
    csv.write_text("source_match_id,tournament_id,series_id,phase,team_a,team_b,vod_url,vod_timestamp,status\nm1,t1,,,A,B,https://example.com,,pending\n")
    client = TestClient(create_app([], database=db))
    assert client.post("/v1/source-matches/import", params={"path": str(csv)}).json() == {"imported": 1}
    response = client.patch("/v1/source-matches/m1", params={"status": "annotating", "vod_timestamp": "01:20"})
    assert response.status_code == 200
    assert response.json()["status"] == "annotating"
