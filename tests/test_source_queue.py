from app.source_queue import import_source_queue
from app.catalog import list_source_matches

def test_import_source_queue(tmp_path):
    csv = tmp_path / "queue.csv"; csv.write_text("source_match_id,tournament_id,series_id,phase,team_a,team_b,vod_url,vod_timestamp,status\nm1,t1,,,A,B,https://example.com,,pending\n")
    db = tmp_path / "db.sqlite"
    assert import_source_queue(csv, db) == 1
    assert list_source_matches(database=db)[0].source_match_id == "m1"
