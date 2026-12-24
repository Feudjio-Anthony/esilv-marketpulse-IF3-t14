"""Colours of the charts for the light and the dark theme.

The colours of the page itself are in assets/style.css.
"""

from src.config import Asset

THEMES = {
    "light": {
        "surface": "#ffffff",
        "ink": "#1b2230",
        "muted": "#5b6474",
        "grid": "#eceff4",
        "zero": "#aab1bd",
        # From weak (light) to strong (dark) correlation: one colour only.
        "scale": [[0, "#edf4fd"], [1, "#1b5fb0"]],
        "white_text_from": 0.75,  # white numbers only on the strong blue
    },
    "dark": {
        "surface": "#171f2e",
        "ink": "#eef1f6",
        "muted": "#a9b3c4",
        "grid": "#2a3448",
        "zero": "#5d6880",
        "scale": [[0, "#1f2b40"], [1, "#2f6fb8"]],
        "white_text_from": 0,
    },
}
DEFAULT_THEME = "light"


def asset_color(asset: Asset, theme: str) -> str:
    """The same asset keeps the same hue in both themes."""
    return asset.dark_color if theme == "dark" else asset.color
