from app.annotation_service import save_annotation
from app.annotation import DraftAnnotation
from app.catalog import connect

def test_annotation_persists_match_and_actions(tmp_path):
    db = tmp_path / "db.sqlite"
    with connect(db) as connection:
        connection.execute("INSERT INTO tournaments VALUES ('t1','Tournament',2026,'test','https://example.com/t')")
        connection.execute("INSERT INTO game_maps VALUES ('canal','Canal Grande','knockout',1)")
        for i in range(6): connection.execute("INSERT INTO brawlers VALUES (?, ?, 1)", (f'b{i}', f'B{i}'))
        connection.execute("INSERT INTO source_matches (source_match_id,tournament_id,vod_url,status) VALUES ('s1','t1','https://example.com/v','annotating')")
    actions = [{"match_id":"m1","action_number":i+1,"team":team,"action_type":"pick","position":pos,"brawler":f"B{i}"} for i,(team,pos) in enumerate([("A","first"),("B","first"),("A","mid"),("B","mid"),("A","last"),("B","last")])]
    save_annotation("s1", DraftAnnotation(match_id="m1", patch="p1", mode="knockout", map="Canal Grande", winning_team="A", actions=actions), db)
    with connect(db) as connection:
        assert connection.execute("SELECT count(*) FROM draft_actions").fetchone()[0] == 6
        assert connection.execute("SELECT status FROM source_matches").fetchone()[0] == "reviewed"
