from __future__ import annotations
import csv
from pathlib import Path
from .catalog import connect

def import_source_queue(path: str | Path, database: str | Path) -> int:
    with Path(path).open(newline="") as file, connect(database) as db:
        rows = list(csv.DictReader(file)); count = 0
        for row in rows:
            db.execute("INSERT OR IGNORE INTO tournaments (tournament_id,name,year,source,source_url) VALUES (?,?,?,?,?)", (row["tournament_id"], row["tournament_id"], 2026, "seed", row["vod_url"]))
            db.execute("INSERT OR IGNORE INTO source_matches (source_match_id,tournament_id,series_id,phase,team_a,team_b,vod_url,vod_timestamp,status) VALUES (?,?,?,?,?,?,?,?,?)", tuple(row.get(k) or None for k in ["source_match_id","tournament_id","series_id","phase","team_a","team_b","vod_url","vod_timestamp","status"]))
            count += 1
    return count
