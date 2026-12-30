import pytest
from app.annotation import DraftAnnotation
from app.annotation_service import save_annotation
from app.catalog import connect

def annotation(brawler="Gene", map_name="Canal Grande", mode="knockout"):
    actions = [{"match_id":"m1","action_number":i+1,"team":team,"action_type":"pick","position":pos,"brawler":brawler if i == 0 else f"B{i}"} for i,(team,pos) in enumerate([("A","first"),("B","first"),("A","mid"),("B","mid"),("A","last"),("B","last")])]
    return DraftAnnotation(match_id="m1", patch="p1", mode=mode, map=map_name, winning_team="A", actions=actions)

def setup(db):
    with connect(db) as c:
        c.execute("INSERT INTO brawlers VALUES ('gene','Gene',1)")
        for i in range(1, 6): c.execute("INSERT INTO brawlers VALUES (?, ?, 1)", (f'b{i}', f'B{i}'))
        c.execute("INSERT INTO game_maps VALUES ('canal','Canal Grande','knockout',1)")
        c.execute("INSERT INTO tournaments VALUES ('t1','T',2026,'test','https://example.com/t')")
        c.execute("INSERT INTO source_matches (source_match_id,tournament_id,vod_url) VALUES ('s1','t1','https://example.com/v')")

def test_unknown_reference_rejected(tmp_path):
    db=tmp_path/'db'; setup(db)
    with pytest.raises(ValueError, match='unknown map'):
        save_annotation('s1', annotation(map_name='Unknown'), db)
