"""Risk indicators: volatility, drawdown, Sharpe ratio, beta."""

import pandas as pd

from src.config import (
    BENCHMARK,
    MIN_RETURNS_FOR_SHARPE,
    RISK_FREE_RATE,
    TRADING_DAYS_PER_YEAR,
)


def annual_volatility(returns: pd.DataFrame) -> pd.Series:
    """Size of the daily movements, converted to one year."""
    return returns.std() * TRADING_DAYS_PER_YEAR**0.5


def drawdown(prices: pd.DataFrame) -> pd.DataFrame:
    """Each day, distance to the highest price seen before (0 or negative)."""
    return prices / prices.cummax() - 1


def max_drawdown(prices: pd.DataFrame) -> pd.Series:
    """Worst fall from a previous highest point (a negative number or 0)."""
    return drawdown(prices).min()


def sharpe_ratio(returns: pd.DataFrame) -> pd.Series:
    """Extra return for each unit of risk: (return - risk-free rate) / volatility.

    The result is missing (NaN) on short periods or when the price never moves.
    """
    volatility = annual_volatility(returns)
    if len(returns) < MIN_RETURNS_FOR_SHARPE:
        return volatility * float("nan")
    excess = returns.mean() * TRADING_DAYS_PER_YEAR - RISK_FREE_RATE
    return excess / volatility.where(volatility > 0)


def beta(returns: pd.DataFrame) -> pd.Series:
    """Sensitivity to the index. 1.2: the share moves by 1.2% when the index moves by 1%."""
    covariance = returns.cov()[BENCHMARK.key]
    variance = covariance[BENCHMARK.key]
    return covariance / (variance if variance > 0 else float("nan"))
