"""Places the blocks on the page. The numbers arrive later, from callbacks.py."""

from dash import dcc, html

from src.app.i18n import LANGUAGES, t
from src.app.theme import DEFAULT_THEME, THEMES
from src.config import PERIODS

METRICS = ["base_100", "performance", "gap"]
SOURCES = ["market", "sample"]
DEFAULT_LANG = "fr"

# The four small charts, in the order of the page.
SMALL_CHARTS = ["risk_return", "drawdown", "correlation", "monthly"]


def options(prefix: str, values, lang: str) -> list[dict]:
    """Build the translated choices of a selector."""
    return [{"label": t(f"{prefix}_{value}", lang), "value": value} for value in values]


def text(key: str, tag=html.Span, **details):
    """A text that changes when the user changes the language."""
    return tag(t(key, DEFAULT_LANG), id={"type": "text", "key": key}, **details)


def _choices(name: str, choices: list[dict], default: str) -> dcc.RadioItems:
    return dcc.RadioItems(id=name, options=choices, value=default, className="choices", inline=True)


def _selector(name: str, values, default: str) -> html.Div:
    return html.Div(
        className="control",
        children=[
            text(name, className="control-label"),
            _choices(name, options(name, values, DEFAULT_LANG), default),
        ],
    )


def _chart(name: str) -> dcc.Graph:
    return dcc.Graph(id=name, config={"displaylogo": False, "displayModeBar": False})


def _small_chart(name: str) -> html.Section:
    """A title, one sentence that explains how to read the chart, and the chart."""
    blocks = [
        text(f"section_{name}", html.H2),
        text(f"help_{name}", html.P, className="help"),
        _chart(name),
    ]
    if name == "correlation":  # one more sentence, written by callbacks.py
        blocks.append(html.P(id="correlation_reading", className="reading"))
    return html.Section(blocks)


def _header() -> html.Header:
    languages = [{"label": label, "value": code} for code, label in LANGUAGES.items()]
    return html.Header(
        [
            html.Div(
                [
                    html.Div("MarketPulse", className="brand"),
                    text("title", html.H1),
                    text("subtitle", html.P),
                ]
            ),
            html.Div(
                [
                    _choices("theme", options("theme", THEMES, DEFAULT_LANG), DEFAULT_THEME),
                    _choices("lang", languages, DEFAULT_LANG),
                ],
                className="header-controls",
            ),
        ]
    )


def build_layout() -> html.Div:
    """The complete page, from top to bottom."""
    return html.Div(
        id="app",
        className=f"app {DEFAULT_THEME}",
        children=html.Div(
            className="page",
            children=[
                dcc.Store(id="store"),  # invisible box that keeps the prices in the browser
                dcc.Download(id="download"),  # invisible, sends the CSV file to the user
                _header(),
                html.Div(
                    className="controls",
                    children=[
                        _selector("period", PERIODS, "1Y"),
                        _selector("source", SOURCES, "market"),
                        html.Button(text("refresh"), id="refresh", n_clicks=0),
                        html.Button(text("export"), id="export", n_clicks=0, className="secondary"),
                    ],
                ),
                html.Div(id="banner"),
                html.Main(
                    dcc.Loading(
                        [
                            html.Section(id="verdict", className="verdict"),
                            html.Div(id="cards", className="cards"),
                            html.Section(
                                [
                                    html.Div(
                                        [
                                            text("section_comparison", html.H2),
                                            _choices(
                                                "metric",
                                                options("metric", METRICS, DEFAULT_LANG),
                                                "base_100",
                                            ),
                                        ],
                                        className="section-head",
                                    ),
                                    _chart("chart"),
                                    html.P(id="quality", className="note"),
                                ]
                            ),
                            html.Section(
                                [text("section_periods", html.H2), html.Div(id="periods")]
                            ),
                            html.Div(
                                [_small_chart(name) for name in SMALL_CHARTS], className="grid"
                            ),
                            html.Section([text("indicators", html.H2), html.Div(id="table")]),
                        ]
                    )
                ),
                html.Footer(text("disclaimer")),
            ],
        ),
    )
