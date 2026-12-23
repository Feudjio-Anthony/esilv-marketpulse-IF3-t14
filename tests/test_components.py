"""The visual blocks must show the right numbers with the right unit."""

import pandas as pd
import pytest

from src.app import components
from src.app.components import ROWS


@pytest.fixture
def indicators() -> pd.DataFrame:
    values = {"CAC40": 0.02, "BNP": 0.12, "GLE": -0.05}
    return pd.DataFrame({key: [value] * len(ROWS) for key, value in values.items()}, index=ROWS)


@pytest.fixture
def periods() -> pd.DataFrame:
    rows = {"CAC40": [0.01, 0.02], "BNP": [0.0, 0.1], "GLE": [0.0, 0.0]}
    table = pd.DataFrame(rows, index=["6M", "1Y"])
    table["reading"] = ["both_below", "mixed"]
    return table


def test_three_cards_with_formatted_numbers(indicators, prices):
    cards = components.indicator_cards(indicators, prices, "en")
    assert len(cards) == 3
    assert "+12.0%" in str(cards[1])
    assert "▲" in str(cards[1])
    assert "▼" in str(cards[2])


def test_table_uses_the_right_unit(indicators):
    assert components.format_indicator("gap", 0.05, "en") == "+5.0\u00a0pp"
    assert components.format_indicator("volatility", 0.2, "en") == "20.0%"
    assert components.format_indicator("sharpe", 1.234, "fr") == "1,23"
    assert components.format_indicator("sharpe", float("nan"), "fr") == "-"
    table = str(components.indicator_table(indicators, "fr"))
    assert "Ratio de Sharpe" in table
    assert "2,25\u00a0%".replace("\u00a0", "\\xa0") in table  # the assumption is displayed


def test_verdict_gives_the_answer_and_the_two_gaps(indicators):
    block = str(components.verdict(indicators, "mixed", "en"))
    assert "specific to each bank" in block
    assert "+12.0" in block


def test_period_table_says_that_the_conclusion_changes(periods):
    assert "changes with the period" in str(components.period_table(periods, "1Y", "en"))


def test_period_table_says_that_the_conclusion_is_stable(periods):
    periods["reading"] = "mixed"
    assert "is stable" in str(components.period_table(periods, "1Y", "en"))


def test_missing_text_names_the_date_and_the_series():
    missing = {"2026-12-22": ["CAC40"]}
    assert components.missing_text(missing, "fr") == "1 - 22/12/2026 (CAC 40)"
    assert components.missing_text({}, "fr") == "0"


def test_sparkline_of_a_flat_price_does_not_crash():
    assert "svg" in components.sparkline(pd.Series([5.0, 5.0, 5.0]), "#000000").src


def test_sample_banner_says_that_prices_are_invented():
    assert "INVENTED" in str(components.status_banner("SAMPLE", "", False, "en"))


def test_old_copy_banner_explains_the_problem():
    banner = str(components.status_banner("CACHE", "2026-12-22", True, "en"))
    assert "2026-12-22" in banner
    assert "did not answer" in banner
