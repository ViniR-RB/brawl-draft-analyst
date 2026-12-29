from app.catalog import list_source_matches, save_source_match
from app.main import SourceMatch

def test_catalog_persists_in_sqlite(tmp_path):
    database = tmp_path / "catalog.db"
    match = SourceMatch(source_match_id="m1", tournament_id="t1", vod_url="https://example.com/vod")
    save_source_match(match, database)
    assert list_source_matches(database=database)[0].source_match_id == "m1"
