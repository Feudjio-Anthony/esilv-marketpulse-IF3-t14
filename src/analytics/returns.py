"""Basic calculations: daily returns, cumulative performance, base 100."""

import pandas as pd


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Return the change from one date to the next: P(t) / P(t-1) - 1.

    The first date has no previous price, so it is removed.
    """
    return prices.pct_change(fill_method=None).iloc[1:]


def cumulative_performance(prices: pd.DataFrame) -> pd.DataFrame:
    """Return the change since the first date: P(t) / P(0) - 1."""
    return prices / prices.iloc[0] - 1


def base_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Make every series start at 100, to compare very different price levels."""
    return prices / prices.iloc[0] * 100
