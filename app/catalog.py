from __future__ import annotations
import sqlite3
from pathlib import Path
from .models import SourceMatch

ROOT = Path(__file__).parents[1]
DB = ROOT / "data" / "brawl.db"
SCHEMA = ROOT / "data" / "schema.sql"


def connect(database: str | Path = DB) -> sqlite3.Connection:
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    schema = SCHEMA.read_text().replace("CREATE TABLE ", "CREATE TABLE IF NOT EXISTS ").replace("CREATE TABLE IF NOT EXISTS IF NOT EXISTS ", "CREATE TABLE IF NOT EXISTS ")
    connection.executescript(schema)
    return connection


def save_source_match(match: SourceMatch, database: str | Path = DB) -> SourceMatch:
    with connect(database) as db:
        try:
            db.execute("INSERT INTO source_matches (source_match_id,tournament_id,series_id,phase,team_a,team_b,vod_url,vod_timestamp,status) VALUES (?,?,?,?,?,?,?,?,?)", (match.source_match_id,match.tournament_id,match.series_id,match.phase,match.team_a,match.team_b,match.vod_url,match.vod_timestamp,match.status))
        except sqlite3.IntegrityError as error:
            raise ValueError("source match already exists") from error
    return match


def list_source_matches(status: str | None = None, database: str | Path = DB) -> list[SourceMatch]:
    with connect(database) as db:
        rows = db.execute("SELECT * FROM source_matches" + (" WHERE status = ?" if status else "") + " ORDER BY source_match_id", ((status,) if status else ())).fetchall()
    return [SourceMatch(**dict(row)) for row in rows]
