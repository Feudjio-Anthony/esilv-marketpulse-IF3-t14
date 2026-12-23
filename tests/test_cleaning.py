"""Cleaning rules, checked on small tables that we can verify by hand."""

import numpy as np
import pandas as pd
import pytest

from src.data.cleaning import DataUnavailableError, clean_and_align, normalise


def table(days: int = 25) -> pd.DataFrame:
    """A simple valid table: 25 business days, three series."""
    dates = pd.bdate_range("2026-01-05", periods=days)
    steps = np.arange(days, dtype=float)
    return pd.DataFrame({"CAC40": 1000 + steps, "BNP": 100 + steps, "GLE": 50 + steps}, index=dates)


def test_missing_price_removes_the_date_for_the_three_series():
    raw = table()
    raw.iloc[3, 1] = np.nan  # BNP has no price on the 4th day
    prices, report = clean_and_align(raw)
    assert raw.index[3] not in prices.index
    assert report.dates_removed == 1
    assert report.common_dates == 24
    assert report.missing == {"2026-01-08": ["BNP"]}  # the user will know which price is missing


def test_unaligned_series_keep_only_the_common_dates():
    raw = table(30)
    raw.iloc[:2, 0] = np.nan  # the index starts two days later
    raw.iloc[-3:, 2] = np.nan  # Société Générale stops three days earlier
    prices, _ = clean_and_align(raw)
    assert prices.index[0] == raw.index[2]
    assert prices.index[-1] == raw.index[-4]
    assert not prices.isna().any().any()


def test_dates_are_sorted_and_duplicates_removed():
    raw = table()
    mixed = pd.concat([raw.iloc[::-1], raw.iloc[[0]] * 2])  # reversed + one duplicate
    prices, report = clean_and_align(mixed)
    assert prices.index.is_monotonic_increasing
    assert report.duplicates_removed == 1
    assert prices.iloc[0]["BNP"] == 200  # the last value received wins


def test_zero_negative_and_text_are_invalid():
    raw = table().astype(object)
    raw.iloc[0, 0], raw.iloc[1, 1], raw.iloc[2, 2] = 0, -5, "error"
    prices, _, invalid = normalise(raw)
    assert invalid == 3
    assert int(prices.isna().sum().sum()) == 3


def test_time_zone_is_removed():
    raw = table()
    raw.index = raw.index.tz_localize("Europe/Paris")
    prices, _ = clean_and_align(raw)
    assert prices.index.tz is None
    assert prices.index[0] == pd.Timestamp("2026-01-05")


def test_missing_series_gives_a_clear_error():
    with pytest.raises(DataUnavailableError, match="GLE"):
        clean_and_align(table().drop(columns="GLE"))


def test_empty_series_gives_a_clear_error():
    raw = table()
    raw["BNP"] = np.nan
    with pytest.raises(DataUnavailableError, match="BNP"):
        clean_and_align(raw)


def test_too_few_dates_is_refused():
    with pytest.raises(DataUnavailableError, match="Only 5 common dates"):
        clean_and_align(table(5))
