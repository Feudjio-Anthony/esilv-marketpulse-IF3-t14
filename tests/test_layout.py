"""The page must contain every block that callbacks.py needs."""

from src.app.layout import build_layout, options


def test_page_contains_every_expected_block():
    page = str(build_layout())
    for name in ["store", "lang", "period", "metric", "source", "refresh"]:
        assert f"id='{name}'" in page
    for name in ["banner", "cards", "reading", "chart", "quality", "table"]:
        assert f"id='{name}'" in page


def test_options_are_translated():
    assert options("period", ["1Y"], "fr") == [{"label": "1 an", "value": "1Y"}]
    assert options("period", ["1Y"], "en") == [{"label": "1 year", "value": "1Y"}]
