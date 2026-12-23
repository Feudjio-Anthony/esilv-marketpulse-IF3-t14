"""Yahoo is replaced by a fake function: these tests never use the internet."""

from datetime import date

import pandas as pd
import pytest

from src.data import provider
from src.data.cleaning import DataUnavailableError

TODAY = date(2026, 12, 22)


def fake_answer() -> pd.DataFrame:
    """Same shape as yfinance: two header levels, tickers in another order."""
    dates = pd.to_datetime(["2026-12-18", "2026-12-21"])
    columns = pd.MultiIndex.from_product(
        [["Adj Close", "Close"], ["BNP.PA", "GLE.PA", "^FCHI"]], names=["Price", "Ticker"]
    )
    rows = [[1, 2, 3, 100, 50, 1000], [1, 2, 3, 101, 51, 1010]]
    return pd.DataFrame(rows, index=dates, columns=columns)


def test_window_is_one_year_and_excludes_today():
    assert provider.history_window(TODAY) == (date(2025, 12, 22), TODAY)


def test_download_uses_close_and_our_names(monkeypatch):
    received = {}

    def fake_download(tickers, **options):
        received.update(options, tickers=tickers)
        return fake_answer()

    monkeypatch.setattr(provider.yf, "download", fake_download)
    prices = provider.download_prices(TODAY)

    assert prices.iloc[-1].to_dict() == {"BNP": 101, "GLE": 51, "CAC40": 1010}
    assert received["tickers"] == ["^FCHI", "BNP.PA", "GLE.PA"]
    assert received["auto_adjust"] is False


def test_empty_answer_gives_a_clear_error(monkeypatch):
    monkeypatch.setattr(provider.yf, "download", lambda *a, **k: pd.DataFrame())
    with pytest.raises(DataUnavailableError, match="no price"):
        provider.download_prices(TODAY)


def test_network_error_gives_a_clear_error(monkeypatch):
    def broken(*args, **options):
        raise ConnectionError("no internet")

    monkeypatch.setattr(provider.yf, "download", broken)
    with pytest.raises(DataUnavailableError, match="no internet"):
        provider.download_prices(TODAY)
