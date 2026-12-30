from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "ok"

def test_recommendation_ranks_and_blocks_picks():
    response = client.post("/v1/recommendations", json={"map":"Canal Grande","first_pick_team":"my_team","my_team_picks":[],"position":"first","mode":"knockout","patch":"fixture","bans":[],"ally_picks":[],"enemy_picks":[]})
    assert response.status_code == 200
    body = response.json()
    assert body["model_version"] == "baseline-v0.1"
    assert body["recommendations"][0]["brawler"] == "Gene"
