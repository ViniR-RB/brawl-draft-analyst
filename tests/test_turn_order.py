import pytest
from fastapi import HTTPException
from app.main import DraftRequest, next_pick

def req(first, mine=(), enemy=()):
    return DraftRequest(map="Canal Grande", first_pick_team=first, my_team_picks=list(mine), enemy_picks=list(enemy))

@pytest.mark.parametrize(("first", "mine", "enemy", "team", "position"), [
    ("my_team", (), (), "my_team", "first"),
    ("my_team", ("Gene",), (), "my_team", "mid"),
    ("my_team", ("Gene", "Max"), ("Fang", "Cordelius"), "my_team", "last"),
    ("enemy", (), (), "enemy", "first"),
    ("enemy", (), ("Fang",), "enemy", "mid"),
    ("enemy", ("Gene", "Max"), ("Fang", "Cordelius"), "enemy", "last"),
])
def test_turn_order(first, mine, enemy, team, position):
    turn = next_pick(req(first, mine, enemy))
    assert (turn.team, turn.position) == (team, position)

def test_turn_rejects_invalid_counts():
    with pytest.raises(HTTPException):
        next_pick(req("my_team", ("A", "B", "C"), ("D",)))
