"""The charts must show the right series, units and colours."""

import pandas as pd
import pytest

from src.app import figures
from src.config import ASSETS


@pytest.fixture
def curves() -> pd.DataFrame:
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    return pd.DataFrame({"CAC40": [100, 102], "BNP": [100, 112], "GLE": [100, 95]}, index=dates)


def test_main_chart_has_three_curves(curves):
    figure = figures.comparison_figure(curves, "base_100", "en")
    assert [line.name for line in figure.data] == ["CAC 40", "BNP Paribas", "Société Générale"]
    assert figure.data[0].line.dash == "dash"  # the benchmark is different without colours


def test_gap_chart_has_two_curves_in_points(curves):
    figure = figures.comparison_figure(curves[["BNP", "GLE"]] / 1000, "gap", "fr")
    assert len(figure.data) == 2
    assert figure.data[0].y[0] == pytest.approx(10)
    assert "points" in figure.layout.yaxis.title.text


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_each_theme_uses_its_own_colours(curves, theme):
    figure = figures.comparison_figure(curves, "base_100", "en", theme)
    expected = [a.dark_color if theme == "dark" else a.color for a in ASSETS]
    assert [line.line.color for line in figure.data] == expected


def test_risk_return_chart_has_one_point_per_series():
    values = {"CAC40": [0.15, 0.02], "BNP": [0.25, 0.12], "GLE": [0.30, -0.05]}
    table = pd.DataFrame(values, index=["volatility", "performance"])
    figure = figures.risk_return_figure(table, "en")
    assert [point.x[0] for point in figure.data] == pytest.approx([15, 25, 30])


def test_correlation_chart_writes_the_nine_numbers(curves):
    figure = figures.correlation_figure(curves.corr(), "fr")
    assert len(figure.layout.annotations) == 9
    assert figure.layout.annotations[0].text == "1,00"


def test_monthly_chart_translates_the_months():
    data = pd.DataFrame(
        {"CAC40": [0.01], "BNP": [0.02], "GLE": [-0.01]},
        index=pd.PeriodIndex(["2026-12"], freq="M"),
    )
    assert list(figures.monthly_figure(data, "fr").data[0].x) == ["déc.<br>26"]
    assert list(figures.monthly_figure(data, "en").data[0].x) == ["Dec<br>26"]


def test_empty_chart_has_no_curve():
    assert len(figures.empty_figure().data) == 0
