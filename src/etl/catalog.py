"""Read the disease catalog: which indicators belong to which disease."""

import tomllib
from pathlib import Path


class CatalogError(ValueError):
    """Raised when the catalog file has an unexpected structure."""


def load_catalog(path: Path) -> dict[str, tuple[str, ...]]:
    """Map each disease name to its indicator codes.

    Expected TOML layout::

        [diseases.hiv]
        indicators = ["HIV_0000000001", "HIV_0000000026"]
    """
    with path.open("rb") as handle:
        data = tomllib.load(handle)

    diseases = data.get("diseases")
    if not isinstance(diseases, dict) or not diseases:
        raise CatalogError(f"{path}: missing [diseases] table")

    catalog: dict[str, tuple[str, ...]] = {}
    for name, table in diseases.items():
        indicators = table.get("indicators") if isinstance(table, dict) else None
        if not isinstance(indicators, list) or not all(
            isinstance(i, str) for i in indicators
        ):
            raise CatalogError(
                f"{path}: diseases.{name} needs an 'indicators' list of strings"
            )
        catalog[name] = tuple(indicators)
    return catalog
