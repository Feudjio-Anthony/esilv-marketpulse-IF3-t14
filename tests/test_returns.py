"""Every expected number below can be checked with a calculator."""

import pandas as pd
import pytest

from src.analytics.returns import base_100, cumulative_performance, daily_returns


def test_daily_returns(prices):
    returns = daily_returns(prices)
    assert len(returns) == 3  # four prices give three returns
    assert returns["BNP"].tolist() == pytest.approx([0.10, -0.20, 56 / 44 - 1])


def test_base_100_starts_at_100_for_the_three_series(prices):
    result = base_100(prices)
    assert result.iloc[0].tolist() == pytest.approx([100, 100, 100])
    assert result.iloc[-1].tolist() == pytest.approx([102, 112, 95])


def test_cumulative_performance(prices):
    result = cumulative_performance(prices)
    assert result.iloc[-1].to_dict() == pytest.approx({"CAC40": 0.02, "BNP": 0.12, "GLE": -0.05})


def test_daily_returns_multiplied_together_give_the_performance(prices):
    compounded = (1 + daily_returns(prices)).prod() - 1
    pd.testing.assert_series_equal(
        compounded, cumulative_performance(prices).iloc[-1], check_names=False
    )


def test_the_original_prices_are_not_modified(prices):
    before = prices.copy()
    base_100(prices)
    pd.testing.assert_frame_equal(prices, before)
