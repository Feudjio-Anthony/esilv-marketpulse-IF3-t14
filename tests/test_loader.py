"""The label LIVE, CACHE or SAMPLE must always tell the truth."""

from datetime import UTC, datetime, timedelta

import pytest

from src.data import loader
from src.data.cleaning import DataUnavailableError

NOW = datetime(2026, 12, 22, 9, 0, tzinfo=UTC)


@pytest.fixture(autouse=True)
def private_cache(tmp_path, monkeypatch):
    """Each test gets its own empty cache folder."""
    monkeypatch.setattr(loader, "CACHE_DIR", tmp_path)


def yahoo_works(monkeypatch):
    raw = loader._read_csv(loader.SAMPLE_FILE)
    monkeypatch.setattr(loader, "download_prices", lambda today: raw)


def yahoo_fails(monkeypatch):
    def broken(today):
        raise DataUnavailableError("Too Many Requests")

    monkeypatch.setattr(loader, "download_prices", broken)


def test_sample_is_labelled_sample():
    result = loader.load_sample()
    assert result.status == loader.SAMPLE
    assert result.downloaded_at is None
    assert result.report.dates_removed == 3


def test_first_download_is_live_then_cache_the_same_day(monkeypatch):
    yahoo_works(monkeypatch)
    assert loader.load_market(now=NOW).status == loader.LIVE

    yahoo_fails(monkeypatch)  # proves that Yahoo is not called again
    second = loader.load_market(now=NOW + timedelta(hours=2))
    assert second.status == loader.CACHE
    assert second.downloaded_at == NOW
    assert second.problem == ""


def test_failure_uses_the_old_copy_and_says_why(monkeypatch):
    yahoo_works(monkeypatch)
    loader.load_market(now=NOW)

    yahoo_fails(monkeypatch)
    result = loader.load_market(now=NOW + timedelta(days=3))
    assert result.status == loader.CACHE
    assert "Too Many Requests" in result.problem


def test_refresh_asks_yahoo_again(monkeypatch):
    yahoo_works(monkeypatch)
    loader.load_market(now=NOW)
    assert loader.load_market(force=True, now=NOW).status == loader.LIVE


def test_failure_without_copy_is_an_error_not_a_fake_result(monkeypatch):
    yahoo_fails(monkeypatch)
    with pytest.raises(DataUnavailableError):
        loader.load_market(now=NOW)


def test_damaged_cache_is_ignored(monkeypatch, tmp_path):
    (tmp_path / "downloaded_at.txt").write_text("not a date")
    yahoo_works(monkeypatch)
    assert loader.load_market(now=NOW).status == loader.LIVE
