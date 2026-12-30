from fastapi.testclient import TestClient

from app.main import MatchRow, create_app


FIXTURE: list[MatchRow] = [
    {"match_id": "e2e-1", "mode": "knockout", "map": "Canal Grande", "patch": "test", "position": "last", "brawler": "Gale", "result": "win"},
    {"match_id": "e2e-2", "mode": "knockout", "map": "Canal Grande", "patch": "test", "position": "last", "brawler": "Gale", "result": "loss"},
    {"match_id": "e2e-3", "mode": "knockout", "map": "Canal Grande", "patch": "test", "position": "last", "brawler": "Shelly", "result": "win"},
]
client = TestClient(create_app(FIXTURE))


def test_e2e_health_uses_in_memory_dataset():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "matches": 3}


def test_e2e_recommendation_returns_typed_contract_and_excludes_blocked():
    response = client.post(
        "/v1/recommendations",
        json={
            "map": "Canal Grande",
            "first_pick_team": "my_team",
            "my_team_picks": [],
            "mode": "knockout",
            "patch": "test",
            "bans": ["Gale"],
            "my_team_picks": ["Gene", "Max"],
            "enemy_picks": ["Fang", "Cordelius"],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["recommendations"][0]["brawler"] == "Shelly"
    assert 0 <= body["recommendations"][0]["win_probability"] <= 1
    assert body["recommendations"][0]["sample_size"] == 1


def test_e2e_invalid_position_is_rejected_before_business_logic():
    response = client.post(
        "/v1/recommendations",
        json={"mode": "knockout", "map": "Canal Grande", "patch": "test", "position": "side"},
    )
    assert response.status_code == 422


def test_e2e_missing_dataset_context_returns_clear_error():
    response = client.post(
        "/v1/recommendations",
        json={"map": "Unknown", "first_pick_team": "my_team", "my_team_picks": [], "mode": "bounty", "patch": "test", "position": "first"},
    )
    assert response.status_code == 422
    assert "No matching" in response.json()["detail"]
