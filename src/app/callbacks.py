"""Connects the page, the data and the calculations.

A callback is a function that Dash runs when the user changes something.
"""

import pandas as pd
from dash import ALL, Dash, Input, Output, State, ctx, dcc, no_update

from src.analytics.comparison import (
    banks_move_together,
    build_indicators,
    performance_gap,
    sector_reading,
)
from src.analytics.period import select_period
from src.analytics.returns import base_100, cumulative_performance, daily_returns
from src.analytics.risk import drawdown
from src.analytics.summary import conclusion_by_period, monthly_returns
from src.app import figures
from src.app.components import (
    indicator_cards,
    indicator_table,
    missing_text,
    period_table,
    status_banner,
    verdict,
)
from src.app.formatting import day, ratio
from src.app.i18n import t
from src.app.layout import METRICS, SOURCES, options
from src.app.theme import DEFAULT_THEME, THEMES
from src.config import KEYS, PERIODS
from src.data.cleaning import DataUnavailableError
from src.data.loader import PARIS, load_market, load_sample

# Which calculation goes with which choice of the user.
CALCULATIONS = {
    "base_100": base_100,
    "performance": cumulative_performance,
    "gap": performance_gap,
}

# Every block updated by render(): its name on the page and what is changed in it.
BLOCKS = {
    "banner": "children",
    "verdict": "children",
    "cards": "children",
    "chart": "figure",
    "quality": "children",
    "periods": "children",
    "risk_return": "figure",
    "drawdown": "figure",
    "correlation": "figure",
    "correlation_reading": "children",
    "monthly": "figure",
    "table": "children",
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
        "missing": result.report.missing,
        "dates": [date.strftime("%Y-%m-%d") for date in result.prices.index],
        "prices": result.prices.to_dict("list"),
    }


def read_prices(store: dict) -> pd.DataFrame:
    """Turn the values kept in the browser back into a table."""
    return pd.DataFrame(store["prices"], index=pd.to_datetime(store["dates"]))[KEYS]


def _download_date(store: dict, lang: str) -> str:
    if not store["downloaded_at"]:
        return ""  # the invented sample was never downloaded
    moment = pd.Timestamp(store["downloaded_at"]).tz_convert(PARIS)
    return f"{day(moment, lang)} {moment:%H:%M}"


def render(store: dict, period: str, metric: str, lang: str, theme: str = DEFAULT_THEME) -> dict:
    """Build every visible block. Without data, only the banner has a content."""
    if store["status"] == "UNAVAILABLE":
        empty = {
            name: figures.empty_figure() if kind == "figure" else None
            for name, kind in BLOCKS.items()
        }
        return empty | {"banner": status_banner("UNAVAILABLE", "", False, lang)}

    history = read_prices(store)
    prices = select_period(history, period)
    indicators = build_indicators(prices)
    reading = sector_reading(indicators)
    correlation = daily_returns(prices).corr()

    return {
        "banner": status_banner(
            store["status"], _download_date(store, lang), store["problem"], lang
        ),
        "verdict": verdict(indicators, reading, lang),
        "cards": indicator_cards(indicators, prices, lang, theme),
        "chart": figures.comparison_figure(CALCULATIONS[metric](prices), metric, lang, theme),
        "quality": t("quality", lang).format(
            start=day(prices.index[0], lang),
            end=day(prices.index[-1], lang),
            common=len(prices),
            removed=missing_text(store["missing"], lang),
        ),
        "periods": period_table(conclusion_by_period(history), period, lang),
        "risk_return": figures.risk_return_figure(indicators, lang, theme),
        "drawdown": figures.drawdown_figure(drawdown(prices), lang, theme),
        "correlation": figures.correlation_figure(correlation, lang, theme),
        "correlation_reading": t(
            "banks_together" if banks_move_together(correlation) else "banks_apart", lang
        ).format(value=ratio(correlation.loc["BNP", "GLE"], lang)),
        "monthly": figures.monthly_figure(monthly_returns(prices), lang, theme),
        "table": indicator_table(indicators, lang),
    }


def export_table(store: dict, period: str) -> tuple[pd.DataFrame, str]:
    """Prices and base 100, with a file name that keeps the origin of the data."""
    prices = select_period(read_prices(store), period)
    table = prices.join(base_100(prices).round(4).add_suffix("_base_100")).rename_axis("Date")
    first, last = prices.index[0], prices.index[-1]
    return table, f"marketpulse_{store['status']}_{first:%Y-%m-%d}_{last:%Y-%m-%d}.csv"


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
        [Output(name, kind) for name, kind in BLOCKS.items()],
        Input("store", "data"),
        Input("period", "value"),
        Input("metric", "value"),
        Input("lang", "value"),
        Input("theme", "value"),
        prevent_initial_call=True,
    )
    def on_any_choice(store, period, metric, lang, theme):
        blocks = render(store or {"status": "UNAVAILABLE"}, period, metric, lang, theme)
        return [blocks[name] for name in BLOCKS]

    @app.callback(Output("app", "className"), Input("theme", "value"))
    def on_theme(theme):
        return f"app {theme}"

    @app.callback(
        Output("download", "data"),
        Input("export", "n_clicks"),
        State("store", "data"),
        State("period", "value"),
        prevent_initial_call=True,
    )
    def on_export(_clicks, store, period):
        if not store or store["status"] == "UNAVAILABLE":
            return no_update  # nothing to download
        table, name = export_table(store, period)
        return dcc.send_data_frame(table.to_csv, name)

    @app.callback(
        Output({"type": "text", "key": ALL}, "children"),
        Output("period", "options"),
        Output("metric", "options"),
        Output("source", "options"),
        Output("theme", "options"),
        Input("lang", "value"),
        State({"type": "text", "key": ALL}, "id"),
    )
    def on_language(lang, ids):
        return (
            [t(item["key"], lang) for item in ids],
            options("period", PERIODS, lang),
            options("metric", METRICS, lang),
            options("source", SOURCES, lang),
            options("theme", THEMES, lang),
        )
