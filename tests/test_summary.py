"""Monthly returns and conclusion by period."""

import pandas as pd
import pytest

from src.analytics.returns import cumulative_performance
from src.analytics.summary import conclusion_by_period, monthly_returns
from src.data.loader import load_sample


def test_monthly_returns_by_hand():
    dates = pd.to_datetime(["2026-01-30", "2026-02-02", "2026-02-27", "2026-03-02"])
    prices = pd.DataFrame({"CAC40": [100.0, 110.0, 121.0, 60.5]}, index=dates)
    result = monthly_returns(prices)["CAC40"]
    assert result.tolist() == pytest.approx([0.21, -0.50])  # 100 to 121, then 121 to 60.5


def test_months_multiplied_together_give_the_performance():
    prices = load_sample().prices
    compounded = (1 + monthly_returns(prices)).prod() - 1
    expected = cumulative_performance(prices).iloc[-1]
    pd.testing.assert_series_equal(compounded, expected, check_names=False)


def test_conclusion_by_period_has_four_rows():
    table = conclusion_by_period(load_sample().prices)
    assert list(table.index) == ["1M", "3M", "6M", "1Y"]
    assert set(table["reading"]) <= {"both_above", "both_below", "both_close", "mixed"}
