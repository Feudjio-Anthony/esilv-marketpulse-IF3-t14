"""Views that summarise the history: by month and by period."""

import pandas as pd

from src.analytics.comparison import build_indicators, sector_reading
from src.analytics.period import select_period
from src.analytics.returns import daily_returns
from src.config import KEYS, PERIODS


def monthly_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Return of each calendar month. The first and last months can be incomplete."""
    returns = daily_returns(prices)
    months = returns.index.to_period("M")
    # Daily returns are multiplied together, never added.
    return (1 + returns).groupby(months).prod() - 1


def conclusion_by_period(prices: pd.DataFrame) -> pd.DataFrame:
    """Performance and conclusion for 1, 3, 6 and 12 months.

    A conclusion that changes with the period is fragile: we show it to the user.
    """
    rows = {}
    for period in PERIODS:
        indicators = build_indicators(select_period(prices, period))
        row = indicators.loc["performance", KEYS].to_dict()
        row["reading"] = sector_reading(indicators)
        rows[period] = row
    return pd.DataFrame.from_dict(rows, orient="index")
