"""Places the blocks on the page. The numbers arrive later, from callbacks.py."""

from dash import dcc, html

from src.app.i18n import LANGUAGES, t
from src.config import PERIODS

METRICS = ["base_100", "performance", "gap"]
SOURCES = ["market", "sample"]
DEFAULT_LANG = "fr"


def options(prefix: str, values, lang: str) -> list[dict]:
    """Build the translated choices of a selector."""
    return [{"label": t(f"{prefix}_{value}", lang), "value": value} for value in values]


def text(key: str, tag=html.Span, **details):
    """A text that changes when the user changes the language."""
    return tag(t(key, DEFAULT_LANG), id={"type": "text", "key": key}, **details)


def _selector(name: str, values, default: str) -> html.Div:
    return html.Div(
        className="control",
        children=[
            text(name, className="control-label"),
            dcc.RadioItems(
                id=name,
                options=options(name, values, DEFAULT_LANG),
                value=default,
                className="choices",
                inline=True,
            ),
        ],
    )


def build_layout() -> html.Div:
    """The complete page, from top to bottom."""
    languages = [{"label": label, "value": code} for code, label in LANGUAGES.items()]
    return html.Div(
        className="page",
        children=[
            dcc.Store(id="store"),  # invisible box that keeps the prices in the browser
            html.Header(
                [
                    html.Div(
                        [
                            html.Div("MarketPulse", className="brand"),
                            text("title", html.H1),
                            text("subtitle", html.P),
                        ]
                    ),
                    dcc.RadioItems(
                        id="lang",
                        options=languages,
                        value=DEFAULT_LANG,
                        className="choices",
                        inline=True,
                    ),
                ]
            ),
            html.Div(
                className="controls",
                children=[
                    _selector("period", PERIODS, "1Y"),
                    _selector("metric", METRICS, "base_100"),
                    _selector("source", SOURCES, "market"),
                    html.Button(text("refresh"), id="refresh", n_clicks=0),
                ],
            ),
            html.Div(id="banner"),
            dcc.Loading(
                html.Div(
                    [
                        html.Div(id="cards", className="cards"),
                        html.Section(
                            [
                                html.P(id="reading", className="reading"),
                                dcc.Graph(id="chart", config={"displaylogo": False}),
                                html.P(id="quality", className="note"),
                            ],
                            className="panel",
                        ),
                        html.Section([text("indicators", html.H2), html.Div(id="table")]),
                    ]
                )
            ),
            html.Footer(text("disclaimer")),
        ],
    )
