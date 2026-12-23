"""The page must contain every block that callbacks.py needs."""

import pytest

from src.app.callbacks import BLOCKS
from src.app.layout import build_layout, options


@pytest.mark.parametrize("name", BLOCKS)
def test_page_contains_every_updated_block(name):
    assert f"id='{name}'" in str(build_layout())


@pytest.mark.parametrize(
    "name",
    [
        "app",
        "store",
        "download",
        "lang",
        "theme",
        "period",
        "metric",
        "source",
        "refresh",
        "export",
    ],
)
def test_page_contains_every_control(name):
    assert f"id='{name}'" in str(build_layout())


def test_options_are_translated():
    assert options("period", ["1Y"], "fr") == [{"label": "1 an", "value": "1Y"}]
    assert options("period", ["1Y"], "en") == [{"label": "1 year", "value": "1Y"}]
