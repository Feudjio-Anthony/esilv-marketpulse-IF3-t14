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
    blocks = callbacks.render(store, "1Y", "base_100", "en")
    assert set(blocks) == set(callbacks.BLOCKS)
    assert "SAMPLE" in str(blocks["banner"])
    assert len(blocks["cards"]) == 3
    assert [line.y[0] for line in blocks["chart"].data] == [100, 100, 100]
    assert "2026-03-10 (BNP Paribas)" in blocks["quality"]  # the missing price is named


@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("lang", ["fr", "en"])
@pytest.mark.parametrize("metric", ["base_100", "performance", "gap"])
@pytest.mark.parametrize("period", ["1M", "3M", "6M", "1Y"])
def test_every_combination_works(store, period, metric, lang, theme):
    blocks = callbacks.render(store, period, metric, lang, theme)
    assert len(blocks["chart"].data) == (2 if metric == "gap" else 3)
    assert all(blocks.values())  # no block is empty


def test_base_100_restarts_at_100_on_each_period(store):
    figure = callbacks.render(store, "1M", "base_100", "en")["chart"]
    assert [line.y[0] for line in figure.data] == [100, 100, 100]


def test_unavailable_data_gives_a_message_and_no_number(monkeypatch):
    def broken(force):
        raise DataUnavailableError("no internet")

    monkeypatch.setattr(callbacks, "load_market", broken)
    blocks = callbacks.render(callbacks.load_store("market"), "1Y", "base_100", "en")
    assert "Data unavailable" in str(blocks["banner"])
    assert blocks["cards"] is None
    assert len(blocks["chart"].data) == 0


def test_export_keeps_the_origin_of_the_data_in_the_file_name(store):
    table, name = callbacks.export_table(store, "1Y")
    assert name == "marketpulse_SAMPLE_2025-12-18_2026-12-18.csv"
    assert table["CAC40_base_100"].iloc[0] == 100
    assert not table.isna().any().any()
