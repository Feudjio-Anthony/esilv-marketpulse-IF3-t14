"""Small visual blocks: cards, table and status banner."""

import pandas as pd
from dash import html

from src.app.formatting import percent, points
from src.app.i18n import t
from src.config import ASSETS, BENCHMARK, Asset

# Order of the rows in the detailed table.
ROWS = ["performance", "gap", "volatility", "max_drawdown", "best_day", "worst_day"]


def format_indicator(row: str, value: float, lang: str) -> str:
    """Choose the right unit for each indicator."""
    if row == "gap":
        return points(value, lang)
    return percent(value, lang, signed=row != "volatility")


def _card(asset: Asset, indicators: pd.DataFrame, lang: str) -> html.Div:
    performance = indicators.loc["performance", asset.key]
    if asset == BENCHMARK:
        detail = t("benchmark", lang)
    else:
        gap = points(indicators.loc["gap", asset.key], lang)
        detail = f"{gap} · {t('gap', lang)}"
    return html.Div(
        className="card",
        style={"borderTopColor": asset.color},
        children=[
            html.Div(f"{asset.name} · {asset.ticker}", className="card-name"),
            html.Div(percent(performance, lang), className="card-value"),
            html.Div(detail, className="card-detail"),
        ],
    )


def indicator_cards(indicators: pd.DataFrame, lang: str) -> list[html.Div]:
    """One card per series, benchmark first."""
    return [_card(asset, indicators, lang) for asset in ASSETS]


def indicator_table(indicators: pd.DataFrame, lang: str) -> html.Table:
    """The same information as the chart, readable without colours."""
    head = html.Tr([html.Th("")] + [html.Th(asset.name) for asset in ASSETS])
    body = []
    for row in ROWS:
        cells = [format_indicator(row, indicators.loc[row, asset.key], lang) for asset in ASSETS]
        body.append(html.Tr([html.Th(t(row, lang))] + [html.Td(cell) for cell in cells]))
    return html.Table([html.Thead(head), html.Tbody(body)], className="indicators")


def status_banner(status: str, date_text: str, problem: bool, lang: str) -> html.Div:
    """Tell the user, in words, where the numbers come from."""
    lines = [html.Strong(status), html.Span(t(f"status_{status}", lang).format(date=date_text))]
    if problem:
        lines.append(html.Span(t("problem", lang)))
    return html.Div(lines, className=f"banner banner-{status.lower()}", role="status")
