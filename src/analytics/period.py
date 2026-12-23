"""Keeps only the period chosen by the user."""

import pandas as pd

from src.config import PERIODS


def select_period(prices: pd.DataFrame, period: str) -> pd.DataFrame:
    """Keep the last months, counted back from the last available date.

    The calculations are done after this step, so base 100 always restarts
    at 100 on the first date shown on the screen.
    """
    if period not in PERIODS:
        raise ValueError(f"Unknown period: {period}")
    start = prices.index[-1] - pd.DateOffset(months=PERIODS[period])
    return prices.loc[prices.index >= start]
