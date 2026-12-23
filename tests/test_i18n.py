"""No text may be forgotten in one language."""

from datetime import date

import pytest

from src.app.formatting import day, percent, points
from src.app.i18n import LANGUAGES, TEXTS, t


@pytest.mark.parametrize("key", TEXTS)
def test_every_text_exists_in_both_languages(key):
    assert set(TEXTS[key]) == set(LANGUAGES)
    assert all(text.strip() for text in TEXTS[key].values())


def test_t_returns_the_chosen_language():
    assert t("refresh", "fr") == "Actualiser"
    assert t("refresh", "en") == "Refresh"


def test_numbers_follow_the_language():
    assert percent(0.1234, "en") == "+12.3%"
    assert percent(-0.1234, "fr") == "-12,3\u00a0%"
    assert percent(0.2, "en", signed=False) == "20.0%"
    assert points(0.05, "en") == "+5.0\u00a0pp"


def test_dates_follow_the_language():
    assert day(date(2026, 12, 22), "fr") == "22/12/2026"
    assert day(date(2026, 12, 22), "en") == "2026-12-22"
