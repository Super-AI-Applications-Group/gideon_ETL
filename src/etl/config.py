"""Runtime settings, read from environment variables with safe defaults."""

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

DEFAULT_BASE_URL = "https://ghoapi.azureedge.net/api"


@dataclass(frozen=True, slots=True)
class Settings:
    base_url: str
    db_path: Path
    catalog_path: Path
    page_size: int

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "Settings":
        values = os.environ if env is None else env
        return cls(
            base_url=values.get("GHO_BASE_URL", DEFAULT_BASE_URL).rstrip("/"),
            db_path=Path(values.get("ETL_DB_PATH", "data/gho.sqlite3")),
            catalog_path=Path(values.get("ETL_CATALOG_PATH", "config/diseases.toml")),
            page_size=int(values.get("ETL_PAGE_SIZE", "500")),
        )
