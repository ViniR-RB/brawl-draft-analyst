from __future__ import annotations
from pathlib import Path
import sqlite3
from .catalog import connect

def validate_annotation_references(annotation, database: str | Path) -> None:
    with connect(database) as db:
        brawlers = {row[0].lower() for row in db.execute("SELECT name FROM brawlers")}
        maps = {row[0].lower(): row[1].lower() for row in db.execute("SELECT name, mode FROM game_maps")}
    if annotation.map.lower() not in maps:
        raise ValueError(f"unknown map: {annotation.map}")
    if annotation.mode.lower() != maps[annotation.map.lower()]:
        raise ValueError(f"mode does not match map: {annotation.mode}")
    picked = [action["brawler"].lower() for action in annotation.actions if action["action_type"] == "pick"]
    unknown = set(picked) - brawlers
    if unknown:
        raise ValueError(f"unknown brawler: {', '.join(sorted(unknown))}")
    if len(picked) != len(set(picked)):
        raise ValueError("duplicate brawler pick")
