import json
from app.importer import load_draft_records

def test_import_json_validates_complete_draft(tmp_path):
    rows = []
    for team in ["A", "B"]:
        for number, position in enumerate(["first", "mid", "last"], 1):
            rows.append({"match_id":"m1", "action_number":len(rows)+1, "team":team, "action_type":"pick", "position":position, "brawler":f"B{team}{number}"})
    path = tmp_path / "draft.json"
    path.write_text(json.dumps(rows))
    assert len(load_draft_records(path)) == 6
