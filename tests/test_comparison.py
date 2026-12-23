"""Gap with the index, indicators and periods."""

import pandas as pd
import pytest

from src.analytics.comparison import (
    build_indicators,
    max_drawdown,
    performance_gap,
    sector_reading,
)
from src.analytics.period import select_period


def test_gap_with_the_index(prices):
    gap = performance_gap(prices)
    assert list(gap.columns) == ["BNP", "GLE"]
    assert gap.iloc[0].tolist() == [0, 0]
    assert gap.iloc[-1].tolist() == pytest.approx([0.10, -0.07])


def test_max_drawdown(prices):
    # BNP falls from 55 to 44: 44 / 55 - 1 = -20%
    assert max_drawdown(prices)["BNP"] == pytest.approx(-0.20)


def test_indicators(prices):
    table = build_indicators(prices)
    assert table.loc["gap", "CAC40"] == 0
    assert table.loc["performance", "BNP"] == pytest.approx(0.12)
    assert table.loc["best_day", "BNP"] == pytest.approx(56 / 44 - 1)
    assert table.loc["worst_day", "GLE"] == pytest.approx(-0.05)


def test_volatility_is_zero_when_the_price_never_moves(prices):
    flat = prices.copy()
    flat["CAC40"] = 1000.0
    assert build_indicators(flat).loc["volatility", "CAC40"] == 0


@pytest.mark.parametrize(
    ("bnp", "gle", "expected"),
    [(0.1, 0.2, "both_above"), (-0.1, -0.2, "both_below"), (0.1, -0.2, "mixed")],
)
def test_sector_reading(bnp, gle, expected):
    table = pd.DataFrame({"CAC40": [0.0], "BNP": [bnp], "GLE": [gle]}, index=["gap"])
    assert sector_reading(table) == expected


def test_period_counts_back_from_the_last_date():
    dates = pd.bdate_range("2026-01-01", "2026-12-18")
    table = pd.DataFrame({"CAC40": range(1, len(dates) + 1)}, index=dates)
    assert select_period(table, "1M").index[0] == pd.Timestamp("2026-11-18")
    assert len(select_period(table, "1Y")) == len(table)


def test_unknown_period_is_refused(prices):
    with pytest.raises(ValueError, match="10Y"):
        select_period(prices, "10Y")
