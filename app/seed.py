from __future__ import annotations

import sqlite3
from pathlib import Path

ROOT = Path(__file__).parents[1]
SCHEMA = ROOT / "data" / "schema.sql"
SEED = ROOT / "data" / "seed.sql"


def seed_database(database: str | Path) -> None:
    with sqlite3.connect(database) as connection:
        connection.executescript(SCHEMA.read_text())
        connection.executescript(SEED.read_text())


if __name__ == "__main__":
    seed_database(ROOT / "data" / "brawl.db")
