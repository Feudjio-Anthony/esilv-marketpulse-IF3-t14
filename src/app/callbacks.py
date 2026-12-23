"""Connects the page, the data and the calculations.

A callback is a function that Dash runs when the user changes something.
"""

import pandas as pd
from dash import ALL, Dash, Input, Output, State, ctx

from src.analytics.comparison import build_indicators, performance_gap, sector_reading
from src.analytics.period import select_period
from src.analytics.returns import base_100, cumulative_performance
from src.app.components import indicator_cards, indicator_table, status_banner
from src.app.figures import comparison_figure, empty_figure
from src.app.formatting import day
from src.app.i18n import t
from src.app.layout import METRICS, SOURCES, options
from src.config import PERIODS
from src.data.cleaning import DataUnavailableError
from src.data.loader import PARIS, load_market, load_sample

# Which calculation goes with which choice of the user.
CALCULATIONS = {
    "base_100": base_100,
    "performance": cumulative_performance,
    "gap": performance_gap,
}


def load_store(source: str, force: bool = False) -> dict:
    """Load the prices and turn them into simple values for the browser."""
    try:
        result = load_sample() if source == "sample" else load_market(force=force)
    except DataUnavailableError:
        return {"status": "UNAVAILABLE"}
    return {
        "status": result.status,
        "downloaded_at": result.downloaded_at.isoformat() if result.downloaded_at else None,
        "problem": bool(result.problem),
        "removed": result.report.dates_removed,
        "dates": [date.strftime("%Y-%m-%d") for date in result.prices.index],
        "prices": result.prices.to_dict("list"),
    }


def render(store: dict, period: str, metric: str, lang: str) -> tuple:
    """Build everything that is visible: banner, cards, sentence, chart, note, table."""
    if store["status"] == "UNAVAILABLE":
        banner = status_banner("UNAVAILABLE", "", False, lang)
        return banner, [], "", empty_figure(), "", None

    prices = pd.DataFrame(store["prices"], index=pd.to_datetime(store["dates"]))
    prices = select_period(prices, period)
    indicators = build_indicators(prices)

    date_text = ""
    if store["downloaded_at"]:
        moment = pd.Timestamp(store["downloaded_at"]).tz_convert(PARIS)
        date_text = f"{day(moment, lang)} {moment:%H:%M}"

    quality = t("quality", lang).format(
        start=day(prices.index[0], lang),
        end=day(prices.index[-1], lang),
        common=len(prices),
        removed=store["removed"],
    )
    return (
        status_banner(store["status"], date_text, store["problem"], lang),
        indicator_cards(indicators, lang),
        t(sector_reading(indicators), lang),
        comparison_figure(CALCULATIONS[metric](prices), metric, lang),
        quality,
        indicator_table(indicators, lang),
    )


def register_callbacks(app: Dash) -> None:
    """Tell Dash which function to run for each action of the user."""

    @app.callback(
        Output("store", "data"),
        Input("source", "value"),
        Input("refresh", "n_clicks"),
    )
    def on_source_or_refresh(source, _clicks):
        # force=True only when the Refresh button was really clicked.
        return load_store(source, force=ctx.triggered_id == "refresh")

    @app.callback(
        Output("banner", "children"),
        Output("cards", "children"),
        Output("reading", "children"),
        Output("chart", "figure"),
        Output("quality", "children"),
        Output("table", "children"),
        Input("store", "data"),
        Input("period", "value"),
        Input("metric", "value"),
        Input("lang", "value"),
        prevent_initial_call=True,
    )
    def on_any_choice(store, period, metric, lang):
        return render(store or {"status": "UNAVAILABLE"}, period, metric, lang)

    @app.callback(
        Output({"type": "text", "key": ALL}, "children"),
        Output("period", "options"),
        Output("metric", "options"),
        Output("source", "options"),
        Input("lang", "value"),
        State({"type": "text", "key": ALL}, "id"),
    )
    def on_language(lang, ids):
        texts = [t(item["key"], lang) for item in ids]
        return (
            texts,
            options("period", PERIODS, lang),
            options("metric", METRICS, lang),
            options("source", SOURCES, lang),
        )
