"""Turn raw source records into domain objects. Each source implements ``Transformer``."""

from typing import Protocol

from src.etl.domain import Observation
from src.etl.extract import GhoRecord


class Transformer(Protocol):
    def transform(self, record: GhoRecord) -> Observation | None:
        """Return the observation, or ``None`` if the record cannot be used."""
        ...


class GhoTransformer:
    """Maps GHO rows to ``Observation``.

    Rows without an indicator, country or year are skipped. A missing numeric
    value is kept as ``None``; the original ``Value`` text is preserved because
    it can carry ranges such as ``"580 [<500 - 660]"``.
    """

    def transform(self, record: GhoRecord) -> Observation | None:
        indicator = record.get("IndicatorCode")
        country = record.get("SpatialDim")
        year = record.get("TimeDim")
        if not indicator or not country or year is None:
            return None
        return Observation(
            indicator_code=indicator,
            country_code=country,
            year=int(year),
            dimension=record.get("Dim1") or "",
            numeric_value=_optional_float(record.get("NumericValue")),
            value_text=record.get("Value"),
            low=_optional_float(record.get("Low")),
            high=_optional_float(record.get("High")),
        )


def _optional_float(value: float | None) -> float | None:
    return None if value is None else float(value)
