"""Compares each instrument with the benchmark."""

import pandas as pd

from src.analytics.returns import cumulative_performance, daily_returns
from src.analytics.risk import annual_volatility, beta, max_drawdown, sharpe_ratio
from src.config import BENCHMARK, INSTRUMENTS, NEUTRAL_ZONE


def performance_gap(prices: pd.DataFrame) -> pd.DataFrame:
    """Performance of each instrument minus performance of the benchmark.

    0.05 means 5 percentage points better than the CAC 40.
    """
    performance = cumulative_performance(prices)
    instruments = [asset.key for asset in INSTRUMENTS]
    return performance[instruments].sub(performance[BENCHMARK.key], axis=0)


def build_indicators(prices: pd.DataFrame) -> pd.DataFrame:
    """One row per indicator, one column per series."""
    returns = daily_returns(prices)
    performance = cumulative_performance(prices).iloc[-1]
    return pd.DataFrame(
        {
            "performance": performance,
            "gap": performance - performance[BENCHMARK.key],
            "volatility": annual_volatility(returns),
            "max_drawdown": max_drawdown(prices),
            "sharpe": sharpe_ratio(returns),
            "beta": beta(returns),
            "correlation": returns.corr()[BENCHMARK.key],
            "best_day": returns.max(),
            "worst_day": returns.min(),
        }
    ).T


def side(gap: float) -> int:
    """1: clearly above the index, -1: clearly below, 0: close to the index."""
    if abs(gap) < NEUTRAL_ZONE:
        return 0
    return 1 if gap > 0 else -1


def sector_reading(indicators: pd.DataFrame) -> str:
    """Answer our financial question with one of four codes.

    Both banks clearly on the same side of the index suggests a sector effect.
    This is a description of the past, not a proof and not a forecast.
    """
    first, second = (side(indicators.loc["gap", asset.key]) for asset in INSTRUMENTS)
    if first != second:
        return "mixed"
    return {1: "both_above", -1: "both_below", 0: "both_close"}[first]


def banks_move_together(correlation: pd.DataFrame) -> bool:
    """True when the two banks are more linked to each other than to the index."""
    first, second = (asset.key for asset in INSTRUMENTS)
    with_index = correlation.loc[[first, second], BENCHMARK.key].max()
    return bool(correlation.loc[first, second] > with_index)
