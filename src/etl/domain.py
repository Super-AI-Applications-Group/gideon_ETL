"""Core data type shared by every ETL stage."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Observation:
    """One indicator value for one country and year.

    ``dimension`` holds the indicator's first breakdown (for example sex or
    age group), or an empty string when the indicator has none.
    """

    indicator_code: str
    country_code: str
    year: int
    dimension: str
    numeric_value: float | None
    value_text: str | None
    low: float | None
    high: float | None
