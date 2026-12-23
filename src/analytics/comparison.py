"""Compares each instrument with the benchmark."""

import pandas as pd

from src.analytics.returns import cumulative_performance, daily_returns
from src.config import BENCHMARK, INSTRUMENTS, TRADING_DAYS_PER_YEAR


def performance_gap(prices: pd.DataFrame) -> pd.DataFrame:
    """Performance of each instrument minus performance of the benchmark.

    0.05 means 5 percentage points better than the CAC 40.
    """
    performance = cumulative_performance(prices)
    instruments = [asset.key for asset in INSTRUMENTS]
    return performance[instruments].sub(performance[BENCHMARK.key], axis=0)


def max_drawdown(prices: pd.DataFrame) -> pd.Series:
    """Worst fall from a previous highest point (a negative number or 0)."""
    return (prices / prices.cummax() - 1).min()


def build_indicators(prices: pd.DataFrame) -> pd.DataFrame:
    """One row per indicator, one column per series."""
    returns = daily_returns(prices)
    performance = cumulative_performance(prices).iloc[-1]
    return pd.DataFrame(
        {
            "performance": performance,
            "gap": performance - performance[BENCHMARK.key],
            "volatility": returns.std() * TRADING_DAYS_PER_YEAR**0.5,
            "max_drawdown": max_drawdown(prices),
            "best_day": returns.max(),
            "worst_day": returns.min(),
        }
    ).T


def sector_reading(indicators: pd.DataFrame) -> str:
    """Answer our financial question with one of three codes.

    Both banks on the same side of the index suggests a sector effect.
    This is a description of the past, not a proof and not a forecast.
    """
    gaps = [indicators.loc["gap", asset.key] for asset in INSTRUMENTS]
    if all(gap > 0 for gap in gaps):
        return "both_above"
    if all(gap < 0 for gap in gaps):
        return "both_below"
    return "mixed"
