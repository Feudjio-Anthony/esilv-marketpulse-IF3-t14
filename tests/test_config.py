"""The settings must respect the rules of the project brief."""

from src.config import ASSETS, BENCHMARK, INSTRUMENTS, KEYS


def test_one_benchmark_and_two_different_instruments():
    assert len(INSTRUMENTS) == 2
    assert INSTRUMENTS[0].ticker != INSTRUMENTS[1].ticker
    assert BENCHMARK not in INSTRUMENTS


def test_apple_is_not_used():
    assert "AAPL" not in [asset.ticker for asset in ASSETS]


def test_keys_are_unique():
    assert len(set(KEYS)) == 3
