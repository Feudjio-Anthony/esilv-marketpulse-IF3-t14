"""Cleans the raw prices and keeps only the dates shared by the three series."""

from dataclasses import dataclass, field

import pandas as pd

from src.config import KEYS, MIN_COMMON_DATES


class DataUnavailableError(Exception):
    """Raised when we cannot give three usable series."""


@dataclass(frozen=True)
class QualityReport:
    """What the cleaning step found, so that nothing is hidden from the user."""

    rows_received: int
    duplicates_removed: int
    invalid_prices: int
    dates_removed: int
    common_dates: int
    # For each removed date, the series without a price: {"2026-12-22": ["CAC40"]}
    missing: dict[str, list[str]] = field(default_factory=dict)


def normalise(raw: pd.DataFrame) -> tuple[pd.DataFrame, int, int]:
    """Return a clean table, the number of duplicates and of invalid prices."""
    missing = [key for key in KEYS if key not in raw.columns]
    if missing:
        raise DataUnavailableError(f"Missing series: {', '.join(missing)}")

    prices = raw[KEYS].copy()

    # Same kind of index everywhere: a simple date, without hour or time zone.
    index = pd.DatetimeIndex(pd.to_datetime(prices.index))
    if index.tz is not None:
        index = index.tz_localize(None)
    prices.index = index.normalize().rename("Date")

    # Oldest date first, and only one row per date (we keep the last one).
    prices = prices.sort_index(kind="stable")
    duplicates = int(prices.index.duplicated(keep="last").sum())
    prices = prices[~prices.index.duplicated(keep="last")]

    # Text becomes "missing", and a price of zero or less is impossible.
    numbers = prices.apply(pd.to_numeric, errors="coerce")
    invalid = int((prices.notna() & ~(numbers > 0)).sum().sum())
    return numbers.where(numbers > 0), duplicates, invalid


def clean_and_align(raw: pd.DataFrame) -> tuple[pd.DataFrame, QualityReport]:
    """Clean the table, then keep the dates where the three prices exist.

    We never fill a missing price: copying the price of the day before would
    invent a return of 0% on a day that we did not observe.
    """
    prices, duplicates, invalid = normalise(raw)

    empty = [key for key in KEYS if prices[key].isna().all()]
    if empty:
        raise DataUnavailableError(f"No price received for: {', '.join(empty)}")

    aligned = prices.dropna(how="any")
    if len(aligned) < MIN_COMMON_DATES:
        raise DataUnavailableError(
            f"Only {len(aligned)} common dates, at least {MIN_COMMON_DATES} are needed"
        )

    incomplete = prices[prices.isna().any(axis=1)]
    missing = {
        f"{date:%Y-%m-%d}": [key for key in KEYS if pd.isna(row[key])]
        for date, row in incomplete.iterrows()
    }
    report = QualityReport(
        rows_received=len(raw),
        duplicates_removed=duplicates,
        invalid_prices=invalid,
        dates_removed=len(prices) - len(aligned),
        common_dates=len(aligned),
        missing=missing,
    )
    return aligned, report
