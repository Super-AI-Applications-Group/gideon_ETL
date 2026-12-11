"""Orchestrates extract, transform and load for a list of indicators."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from itertools import batched

from src.etl.domain import Observation
from src.etl.extract import ExtractError, Extractor
from src.etl.load import Loader
from src.etl.transform import Transformer


@dataclass
class RunStats:
    records_read: int = 0
    observations_loaded: int = 0
    indicators_ok: list[str] = field(default_factory=list)
    indicators_failed: dict[str, str] = field(default_factory=dict)


class Pipeline:
    """Runs the ETL for each indicator.

    The pipeline only knows the three interfaces, so a new source, transform
    or target can be swapped in without changing this class.
    """

    def __init__(
        self,
        extractor: Extractor,
        transformer: Transformer,
        loader: Loader,
        batch_size: int = 1000,
    ) -> None:
        if batch_size < 1:
            raise ValueError("batch_size must be at least 1")
        self._extractor = extractor
        self._transformer = transformer
        self._loader = loader
        self._batch_size = batch_size

    def run(self, indicators: Iterable[str]) -> RunStats:
        stats = RunStats()
        for indicator in indicators:
            try:
                for batch in batched(
                    self._observations(indicator, stats), self._batch_size
                ):
                    stats.observations_loaded += self._loader.load(batch)
            except ExtractError as exc:
                stats.indicators_failed[indicator] = str(exc)
            else:
                stats.indicators_ok.append(indicator)
        return stats

    def _observations(self, indicator: str, stats: RunStats) -> Iterator[Observation]:
        for record in self._extractor.extract(indicator):
            stats.records_read += 1
            observation = self._transformer.transform(record)
            if observation is not None:
                yield observation
