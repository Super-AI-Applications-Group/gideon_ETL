"""Write observations to storage. Each target implements ``Loader``."""

import sqlite3
from collections.abc import Iterable
from pathlib import Path
from typing import Protocol

from src.etl.domain import Observation


class Loader(Protocol):
    def load(self, observations: Iterable[Observation]) -> int:
        """Store the observations and return how many were written."""
        ...

    def close(self) -> None: ...


class SqliteLoader:
    """Upserts observations into a SQLite table keyed by indicator, country, year and dimension.

    Re-running the pipeline updates existing rows instead of duplicating them.
    """

    _SCHEMA = """
        CREATE TABLE IF NOT EXISTS observations (
            indicator_code TEXT NOT NULL,
            country_code   TEXT NOT NULL,
            year           INTEGER NOT NULL,
            dimension      TEXT NOT NULL DEFAULT '',
            numeric_value  REAL,
            value_text     TEXT,
            low            REAL,
            high           REAL,
            PRIMARY KEY (indicator_code, country_code, year, dimension)
        )
    """

    _UPSERT = """
        INSERT INTO observations
            (indicator_code, country_code, year, dimension,
             numeric_value, value_text, low, high)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT (indicator_code, country_code, year, dimension) DO UPDATE SET
            numeric_value = excluded.numeric_value,
            value_text    = excluded.value_text,
            low           = excluded.low,
            high          = excluded.high
    """

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(path)
        self._conn.execute(self._SCHEMA)
        self._conn.commit()

    def load(self, observations: Iterable[Observation]) -> int:
        rows = [
            (
                o.indicator_code,
                o.country_code,
                o.year,
                o.dimension,
                o.numeric_value,
                o.value_text,
                o.low,
                o.high,
            )
            for o in observations
        ]
        with self._conn:
            self._conn.executemany(self._UPSERT, rows)
        return len(rows)

    def close(self) -> None:
        self._conn.close()
