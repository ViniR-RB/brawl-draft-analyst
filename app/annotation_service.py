from __future__ import annotations
import sqlite3
from pathlib import Path
from .annotation import DraftAnnotation
from .catalog import connect
from .reference_data import validate_annotation_references

def save_annotation(source_match_id: str, annotation: DraftAnnotation, database: str | Path) -> None:
    annotation.validate_draft()
    validate_annotation_references(annotation, database)
    with connect(database) as db:
        source = db.execute("SELECT 1 FROM source_matches WHERE source_match_id = ?", (source_match_id,)).fetchone()
        if source is None: raise ValueError("source match not found")
        db.execute("INSERT OR REPLACE INTO matches (match_id,tournament,series_id,vod_url,vod_timestamp,played_at,patch,mode,map,winning_team,annotation_confidence,source) SELECT ?,tournament_id,series_id,vod_url,vod_timestamp,date('now'),?,?,?,?,?,? FROM source_matches WHERE source_match_id = ?", (annotation.match_id, annotation.patch, annotation.mode, annotation.map, annotation.winning_team, "medium", "catalog", source_match_id))
        db.execute("DELETE FROM draft_actions WHERE match_id = ?", (annotation.match_id,))
        for action in annotation.actions:
            db.execute("INSERT INTO draft_actions (match_id,action_number,team,action_type,position,brawler) VALUES (?,?,?,?,?,?)", (annotation.match_id, action["action_number"], action["team"], action["action_type"], action["position"], action["brawler"]))
        db.execute("UPDATE source_matches SET status = 'reviewed' WHERE source_match_id = ?", (source_match_id,))
