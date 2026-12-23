"""The whole chain: load, calculate, display. Always without internet."""

import pytest

from src.app import callbacks
from src.app.main import create_app
from src.data.cleaning import DataUnavailableError


@pytest.fixture
def store() -> dict:
    return callbacks.load_store("sample")


def test_home_page_answers():
    client = create_app().server.test_client()
    assert client.get("/").status_code == 200
    assert client.get("/_dash-layout").status_code == 200


def test_sample_goes_through_the_whole_chain(store):
    banner, cards, reading, figure, quality, table = callbacks.render(store, "1Y", "base_100", "en")
    assert "SAMPLE" in str(banner)
    assert len(cards) == 3
    assert reading
    assert [line.y[0] for line in figure.data] == [100, 100, 100]
    assert "removed from the full history: 3" in quality
    assert table is not None


@pytest.mark.parametrize("lang", ["fr", "en"])
@pytest.mark.parametrize("metric", ["base_100", "performance", "gap"])
@pytest.mark.parametrize("period", ["1M", "3M", "6M", "1Y"])
def test_every_combination_works(store, period, metric, lang):
    figure = callbacks.render(store, period, metric, lang)[3]
    assert len(figure.data) == (2 if metric == "gap" else 3)


def test_base_100_restarts_at_100_on_each_period(store):
    figure = callbacks.render(store, "1M", "base_100", "en")[3]
    assert [line.y[0] for line in figure.data] == [100, 100, 100]


def test_unavailable_data_gives_a_message_and_no_number(monkeypatch):
    def broken(force):
        raise DataUnavailableError("no internet")

    monkeypatch.setattr(callbacks, "load_market", broken)
    result = callbacks.render(callbacks.load_store("market"), "1Y", "base_100", "en")
    assert "Data unavailable" in str(result[0])
    assert result[1] == []
    assert len(result[3].data) == 0
