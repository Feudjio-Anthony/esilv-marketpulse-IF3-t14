"""Small visual blocks: banner, answer, cards and tables."""

from datetime import date
from urllib.parse import quote

import pandas as pd
from dash import html

from src.app.formatting import day, percent, points, ratio
from src.app.i18n import t
from src.app.theme import DEFAULT_THEME, asset_color
from src.config import ASSETS, BENCHMARK, NEUTRAL_ZONE, RISK_FREE_RATE, Asset

# Order of the rows in the detailed table.
ROWS = [
    "performance",
    "gap",
    "volatility",
    "max_drawdown",
    "sharpe",
    "beta",
    "correlation",
    "best_day",
    "worst_day",
]


def format_indicator(row: str, value: float, lang: str) -> str:
    """Choose the right unit for each indicator."""
    if row == "gap":
        return points(value, lang)
    if row in ("sharpe", "beta", "correlation"):
        return ratio(value, lang)
    return percent(value, lang, signed=row != "volatility")


def sparkline(values: pd.Series, color: str) -> html.Img:
    """A very small curve without axis, drawn as an SVG image."""
    low, high = float(values.min()), float(values.max())
    height = (high - low) or 1.0
    step = 200 / max(len(values) - 1, 1)
    path = " ".join(
        f"{index * step:.1f},{46 - (value - low) / height * 42:.1f}"
        for index, value in enumerate(values)
    )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 50" preserveAspectRatio="none">'
        f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2" '
        'vector-effect="non-scaling-stroke"/></svg>'
    )
    return html.Img(src=f"data:image/svg+xml,{quote(svg)}", className="sparkline", alt="")


def _card(asset: Asset, indicators: pd.DataFrame, curve: pd.Series, lang: str, theme: str):
    if asset == BENCHMARK:
        detail = t("benchmark", lang)
    else:
        gap = indicators.loc["gap", asset.key]
        arrow = "▲" if gap > 0 else "▼" if gap < 0 else "="
        detail = f"{arrow} {points(gap, lang)} · {t('gap', lang)}"
    return html.Div(
        className="card",
        children=[
            html.Div(
                [
                    html.Span(className="dot", style={"background": asset_color(asset, theme)}),
                    f"{asset.name} · {asset.ticker}",
                ],
                className="card-name",
            ),
            html.Div(
                percent(indicators.loc["performance", asset.key], lang), className="card-value"
            ),
            html.Div(detail, className="card-detail"),
            sparkline(curve, asset_color(asset, theme)),
        ],
    )


def indicator_cards(
    indicators: pd.DataFrame, prices: pd.DataFrame, lang: str, theme: str = DEFAULT_THEME
) -> list[html.Div]:
    """One card per series, benchmark first."""
    return [_card(asset, indicators, prices[asset.key], lang, theme) for asset in ASSETS]


def verdict(indicators: pd.DataFrame, reading: str, lang: str) -> list:
    """The answer to the question of the project, with its two numbers."""
    detail = t("verdict_detail", lang).format(
        bnp=points(indicators.loc["gap", "BNP"], lang),
        gle=points(indicators.loc["gap", "GLE"], lang),
    )
    return [
        html.Div(t("question", lang), className="verdict-question"),
        html.Div(t(reading, lang), className="verdict-answer"),
        html.Div(detail, className="verdict-detail"),
    ]


def indicator_table(indicators: pd.DataFrame, lang: str) -> html.Div:
    """Every indicator, readable without colours."""
    head = html.Tr([html.Th("")] + [html.Th(asset.name) for asset in ASSETS])
    body = []
    for row in ROWS:
        cells = [format_indicator(row, indicators.loc[row, asset.key], lang) for asset in ASSETS]
        body.append(html.Tr([html.Th(t(row, lang))] + [html.Td(cell) for cell in cells]))
    note = t("note_sharpe", lang).format(rate=percent(RISK_FREE_RATE, lang, signed=False, digits=2))
    return html.Div(
        [
            html.Table([html.Thead(head), html.Tbody(body)], className="numbers"),
            html.P(note, className="note"),
        ]
    )


def period_table(table: pd.DataFrame, chosen: str, lang: str) -> html.Div:
    """Does the conclusion change with the period? The chosen period is highlighted."""
    titles = [t("column_period", lang)] + [asset.name for asset in ASSETS]
    head = html.Tr([html.Th(title) for title in titles] + [html.Th(t("column_reading", lang))])
    body = []
    for period, row in table.iterrows():
        cells = [html.Td(percent(row[asset.key], lang)) for asset in ASSETS]
        reading = html.Td(t(f"short_{row['reading']}", lang), className="words")
        body.append(
            html.Tr(
                [html.Th(t(f"period_{period}", lang)), *cells, reading],
                className="chosen" if period == chosen else "",
            )
        )
    stable = table["reading"].nunique() == 1
    return html.Div(
        [
            html.P(
                t("conclusion_stable" if stable else "conclusion_changes", lang),
                className="section-answer",
            ),
            html.Table([html.Thead(head), html.Tbody(body)], className="numbers"),
            html.P(
                t("note_neutral", lang).format(zone=f"{NEUTRAL_ZONE * 100:g}"), className="note"
            ),
        ]
    )


def missing_text(missing: dict[str, list[str]], lang: str) -> str:
    """Name the removed dates and the series without a price (the last three dates)."""
    if not missing:
        return "0"
    names = {asset.key: asset.name for asset in ASSETS}
    lines = [
        f"{day(date.fromisoformat(text), lang)} ({', '.join(names[key] for key in keys)})"
        for text, keys in list(missing.items())[-3:]
    ]
    more = "... " if len(missing) > 3 else ""
    return f"{len(missing)} - {more}{', '.join(lines)}"


def status_banner(status: str, date_text: str, problem: bool, lang: str) -> html.Div:
    """Tell the user, in words, where the numbers come from."""
    lines = [html.Strong(status), html.Span(t(f"status_{status}", lang).format(date=date_text))]
    if problem:
        lines.append(html.Span(t("problem", lang)))
    return html.Div(lines, className=f"banner banner-{status.lower()}", role="status")
