"""Data shared by the tests. pytest reads this file automatically."""

import socket

import pandas as pd
import pytest


@pytest.fixture(autouse=True)
def no_internet(monkeypatch):
    """Make every test fail if it tries to use the internet."""

    def refuse(*args, **options):
        raise RuntimeError("Tests must not use the internet")

    monkeypatch.setattr(socket.socket, "connect", refuse)


@pytest.fixture
def prices() -> pd.DataFrame:
    """Four dates with round numbers, so every result can be checked by hand."""
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"])
    return pd.DataFrame(
        {
            "CAC40": [1000.0, 1010.0, 990.0, 1020.0],  # ends at +2%
            "BNP": [50.0, 55.0, 44.0, 56.0],  # ends at +12%
            "GLE": [20.0, 19.0, 19.0, 19.0],  # ends at -5%
        },
        index=dates,
    )
