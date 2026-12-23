"""Talks to Yahoo Finance. It is the only file that uses the internet."""

from datetime import date

import pandas as pd
import yfinance as yf

from src.config import ASSETS, HISTORY_YEARS, PRICE_FIELD
from src.data.cleaning import DataUnavailableError


def history_window(today: date) -> tuple[date, date]:
    """Return the first day (included) and the last day (excluded)."""
    start = (pd.Timestamp(today) - pd.DateOffset(years=HISTORY_YEARS)).date()
    # Yahoo excludes the end date, so we never use today's unfinished session.
    return start, today


def download_prices(today: date) -> pd.DataFrame:
    """Download one year of daily prices for the three series."""
    start, end = history_window(today)
    tickers = [asset.ticker for asset in ASSETS]
    try:
        raw = yf.download(
            tickers,
            start=start.isoformat(),
            end=end.isoformat(),
            interval="1d",
            auto_adjust=False,  # keep "Close" without dividend adjustment
            threads=False,  # one by one: avoids the "database is locked" error
            progress=False,
        )
    except Exception as error:  # network cut, Yahoo limit, changed website...
        raise DataUnavailableError(f"Yahoo Finance error: {error}") from error

    if raw is None or raw.empty or PRICE_FIELD not in raw.columns:
        raise DataUnavailableError("Yahoo Finance returned no price")

    # Yahoo names (^FCHI) become our names (CAC40).
    names = {asset.ticker: asset.key for asset in ASSETS}
    return raw[PRICE_FIELD].rename(columns=names)
