"""The visual blocks must show the right numbers with the right unit."""

import pandas as pd
import pytest

from src.app.components import ROWS, indicator_cards, indicator_table, status_banner
from src.app.figures import comparison_figure, empty_figure


@pytest.fixture
def indicators() -> pd.DataFrame:
    values = {"CAC40": 0.02, "BNP": 0.12, "GLE": -0.05}
    return pd.DataFrame({key: [value] * len(ROWS) for key, value in values.items()}, index=ROWS)


@pytest.fixture
def curves() -> pd.DataFrame:
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    return pd.DataFrame({"CAC40": [100, 102], "BNP": [100, 112], "GLE": [100, 95]}, index=dates)


def test_three_cards_with_formatted_numbers(indicators):
    cards = indicator_cards(indicators, "en")
    assert len(cards) == 3
    assert "+12.0%" in str(cards[1])
    assert "Gap with the CAC 40" in str(cards[1])


def test_table_has_every_indicator(indicators):
    table = str(indicator_table(indicators, "fr"))
    assert "Volatilité annualisée" in table
    assert "Baisse maximale" in table


def test_sample_banner_says_that_prices_are_invented():
    assert "INVENTED" in str(status_banner("SAMPLE", "", False, "en"))


def test_old_copy_banner_explains_the_problem():
    banner = str(status_banner("CACHE", "2026-12-22", True, "en"))
    assert "2026-12-22" in banner
    assert "did not answer" in banner


def test_chart_has_three_curves(curves):
    figure = comparison_figure(curves, "base_100", "en")
    assert [line.name for line in figure.data] == ["CAC 40", "BNP Paribas", "Société Générale"]


def test_gap_chart_has_two_curves_in_points(curves):
    figure = comparison_figure(curves[["BNP", "GLE"]] / 1000, "gap", "fr")
    assert len(figure.data) == 2
    assert figure.data[0].y[0] == pytest.approx(10)
    assert "points" in figure.layout.yaxis.title.text


def test_empty_chart_has_no_curve():
    assert len(empty_figure().data) == 0
