import sqlite3
from app.seed import seed_database


def test_seed_populates_reference_data(tmp_path):
    database = tmp_path / "test.db"
    seed_database(database)
    with sqlite3.connect(database) as connection:
        assert connection.execute("SELECT count(*) FROM brawlers").fetchone()[0] >= 8
        assert connection.execute("SELECT count(*) FROM game_maps").fetchone()[0] >= 5
        assert connection.execute("SELECT mode FROM game_maps WHERE name = 'Canal Grande'").fetchone()[0] == "knockout"
