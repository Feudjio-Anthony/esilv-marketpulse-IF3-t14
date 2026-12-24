"""Risk indicators, checked on numbers that we can verify by hand."""

import numpy as np
import pandas as pd
import pytest

from src.analytics.risk import annual_volatility, beta, drawdown, max_drawdown, sharpe_ratio
from src.config import RISK_FREE_RATE


def returns_table(days: int) -> pd.DataFrame:
    """The index makes +1% then -0.5%, again and again. BNP moves twice as much."""
    index = np.tile([0.01, -0.005], days // 2)
    return pd.DataFrame({"CAC40": index, "BNP": 2 * index, "GLE": -index})


def test_drawdown_starts_at_zero_and_is_never_positive(prices):
    result = drawdown(prices)
    assert result.iloc[0].tolist() == [0, 0, 0]
    assert (result <= 0).all().all()


def test_max_drawdown(prices):
    # BNP falls from 55 to 44: 44 / 55 - 1 = -20%
    assert max_drawdown(prices)["BNP"] == pytest.approx(-0.20)


def test_volatility_of_a_share_that_moves_twice_as_much():
    volatility = annual_volatility(returns_table(100))
    assert volatility["BNP"] == pytest.approx(2 * volatility["CAC40"])


def test_beta():
    result = beta(returns_table(100))
    assert result["CAC40"] == pytest.approx(1)
    assert result["BNP"] == pytest.approx(2)  # twice the movement of the index
    assert result["GLE"] == pytest.approx(-1)  # opposite movement


def test_sharpe_ratio_formula():
    returns = returns_table(100)
    expected = (0.0025 * 252 - RISK_FREE_RATE) / annual_volatility(returns)["CAC40"]
    assert sharpe_ratio(returns)["CAC40"] == pytest.approx(expected)


def test_sharpe_ratio_is_not_given_on_a_short_period():
    assert sharpe_ratio(returns_table(20)).isna().all()


def test_a_price_that_never_moves_gives_no_ratio():
    flat = returns_table(100)
    flat["CAC40"] = 0.0
    assert np.isnan(sharpe_ratio(flat)["CAC40"])
    assert beta(flat).isna().all()
