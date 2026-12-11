from pathlib import Path

from src.etl.domain import Observation
from src.etl.load import SqliteLoader


def _obs(value: float | None, text: str = "x") -> Observation:
    return Observation("HIV_0000000026", "URY", 2020, "", value, text, None, None)


def test_creates_parent_directory_and_table(tmp_path: Path):
    db = tmp_path / "nested" / "gho.sqlite3"
    loader = SqliteLoader(db)
    assert loader.load([_obs(1.0)]) == 1
    loader.close()
    assert db.exists()


def test_rerun_updates_instead_of_duplicating(tmp_path: Path):
    db = tmp_path / "gho.sqlite3"
    loader = SqliteLoader(db)
    loader.load([_obs(1.0, "old")])
    loader.load([_obs(2.0, "new")])
    loader.close()

    import sqlite3

    with sqlite3.connect(db) as conn:
        rows = conn.execute(
            "SELECT numeric_value, value_text FROM observations"
        ).fetchall()
    assert rows == [(2.0, "new")]


def test_dimension_is_part_of_the_key(tmp_path: Path):
    db = tmp_path / "gho.sqlite3"
    loader = SqliteLoader(db)
    male = Observation("HIV_0000000026", "URY", 2020, "Male", 1.0, None, None, None)
    female = Observation("HIV_0000000026", "URY", 2020, "Female", 2.0, None, None, None)
    loader.load([male, female])
    loader.close()

    import sqlite3

    with sqlite3.connect(db) as conn:
        assert conn.execute("SELECT COUNT(*) FROM observations").fetchone() == (2,)
