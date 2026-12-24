"""Draws the charts. It receives numbers and calculates nothing financial."""

import pandas as pd
import plotly.graph_objects as go

from src.app.formatting import month
from src.app.i18n import t
from src.app.theme import DEFAULT_THEME, THEMES, asset_color
from src.config import ASSETS, BENCHMARK

FONT = "Inter, Segoe UI, Helvetica, Arial, sans-serif"


def _spread(values: dict[str, float], gap: float) -> dict[str, float]:
    """Move the labels at the end of the lines apart when they are too close."""
    placed = {}
    previous = None
    for key, value in sorted(values.items(), key=lambda item: item[1]):
        previous = value if previous is None else max(value, previous + gap)
        placed[key] = previous
    return placed


def _style(figure: go.Figure, lang: str, theme: str, height: int) -> go.Figure:
    """Give the same look to every chart."""
    colors = THEMES[theme]
    figure.update_layout(
        height=height,
        margin={"l": 60, "r": 24, "t": 36, "b": 40},
        paper_bgcolor=colors["surface"],
        plot_bgcolor=colors["surface"],
        font={"family": FONT, "size": 13, "color": colors["muted"]},
        hoverlabel={"bgcolor": colors["surface"], "font": {"color": colors["ink"]}},
        separators=", " if lang == "fr" else ".,",
        legend={"orientation": "h", "y": 1.02, "yanchor": "bottom", "x": 0},
    )
    figure.update_xaxes(gridcolor=colors["grid"], zeroline=False, title_font_size=12)
    figure.update_yaxes(gridcolor=colors["grid"], zeroline=False, title_font_size=12)
    return figure


def _date_axis(figure: go.Figure, lang: str, dates: int) -> None:
    figure.update_xaxes(
        tickangle=0,
        showgrid=False,
        tickformat="%d/%m/%y" if lang == "fr" else "%Y-%m-%d",
        hoverformat="%d/%m/%Y" if lang == "fr" else "%Y-%m-%d",
        nticks=dates,
    )


def _lines(data: pd.DataFrame, suffix: str, theme: str) -> go.Figure:
    """One line per series. The benchmark is dashed: readable without colours."""
    figure = go.Figure()
    for asset in ASSETS:
        if asset.key not in data.columns:
            continue  # the gap chart has no line for the benchmark
        figure.add_trace(
            go.Scatter(
                x=data.index,
                y=data[asset.key],
                name=asset.name,
                mode="lines",
                line={
                    "color": asset_color(asset, theme),
                    "width": 2,
                    "dash": "dash" if asset == BENCHMARK else "solid",
                },
                hovertemplate="%{y:.1f}" + suffix,
            )
        )
    return figure


def comparison_figure(
    data: pd.DataFrame, metric: str, lang: str, theme: str = DEFAULT_THEME
) -> go.Figure:
    """Main chart. metric is base_100, performance or gap."""
    colors = THEMES[theme]
    shown = data * (1 if metric == "base_100" else 100)  # 0.05 is shown as 5
    suffix = {"base_100": "", "performance": " %", "gap": " pts"}[metric]
    figure = _lines(shown, suffix, theme)

    # Reference line: 100 for base 100, 0 for the two other charts.
    figure.add_hline(y=100 if metric == "base_100" else 0, line_color=colors["zero"], line_width=1)

    # Name of each series at the end of its line.
    height = float(shown.max().max() - shown.min().min()) or 1.0
    last = {key: float(shown[key].iloc[-1]) for key in shown.columns}
    positions = _spread(last, gap=height * 0.06)
    for asset in ASSETS:
        if asset.key in positions:
            figure.add_annotation(
                x=1,
                xref="paper",
                y=positions[asset.key],
                text=asset.name,
                showarrow=False,
                xanchor="left",
                xshift=8,
                font={"size": 12, "color": colors["ink"]},
            )

    _style(figure, lang, theme, height=430)
    _date_axis(figure, lang, dates=8)
    figure.update_layout(hovermode="x unified", margin_r=130)
    figure.update_yaxes(title_text=t(f"axis_{metric}", lang))
    return figure


def drawdown_figure(data: pd.DataFrame, lang: str, theme: str = DEFAULT_THEME) -> go.Figure:
    """Distance to the last highest price."""
    figure = _lines(data * 100, " %", theme)
    _style(figure, lang, theme, height=330)
    _date_axis(figure, lang, dates=5)
    figure.update_layout(hovermode="x unified")
    figure.update_yaxes(title_text=t("axis_drawdown", lang))
    return figure


def risk_return_figure(
    indicators: pd.DataFrame, lang: str, theme: str = DEFAULT_THEME
) -> go.Figure:
    """One point per series: risk to the right, performance to the top."""
    colors = THEMES[theme]
    figure = go.Figure()
    for asset in ASSETS:
        figure.add_trace(
            go.Scatter(
                x=[indicators.loc["volatility", asset.key] * 100],
                y=[indicators.loc["performance", asset.key] * 100],
                name=asset.name,
                mode="markers+text",
                text=[asset.name],
                textposition="top center",
                textfont={"color": colors["ink"]},
                marker={
                    "size": 16,
                    "color": asset_color(asset, theme),
                    "symbol": "diamond" if asset == BENCHMARK else "circle",
                },
                hovertemplate=f"{t('volatility', lang)}: %{{x:.1f}} %<br>"
                f"{t('performance', lang)}: %{{y:.1f}} %<extra>{asset.name}</extra>",
            )
        )
    # Empty space around the points, so that the names are never cut.
    risk = indicators.loc["volatility"] * 100
    gain = indicators.loc["performance"] * 100
    side = max(float(risk.max() - risk.min()) * 0.35, 1.0)
    top = max(float(gain.max() - gain.min()) * 0.25, 1.0)
    figure.add_hline(y=0, line_color=colors["zero"], line_width=1)
    _style(figure, lang, theme, height=330)
    figure.update_layout(showlegend=False)
    figure.update_xaxes(
        title_text=t("axis_risk", lang),
        range=[float(risk.min()) - side, float(risk.max()) + side],
    )
    figure.update_yaxes(
        title_text=t("axis_performance", lang),
        range=[min(float(gain.min()), 0) - top, max(float(gain.max()), 0) + top],
    )
    return figure


def correlation_figure(matrix: pd.DataFrame, lang: str, theme: str = DEFAULT_THEME) -> go.Figure:
    """Do the series move together? 1: always, 0: no link, -1: opposite."""
    colors = THEMES[theme]
    names = [asset.name for asset in ASSETS]
    figure = go.Figure(
        go.Heatmap(
            z=matrix.to_numpy(),
            x=names,
            y=names,
            zmin=0,
            zmax=1,
            colorscale=colors["scale"],
            showscale=False,
            xgap=3,
            ygap=3,
            hovertemplate="%{x} / %{y}: %{z:.2f}<extra></extra>",
        )
    )
    # The number is written in each square, white on the strong colours.
    for row, y_name in enumerate(names):
        for column, x_name in enumerate(names):
            value = float(matrix.iloc[row, column])
            figure.add_annotation(
                x=x_name,
                y=y_name,
                text=f"{value:.2f}".replace(".", "," if lang == "fr" else "."),
                showarrow=False,
                font={
                    "size": 17,
                    "color": "#ffffff" if value >= colors["white_text_from"] else colors["ink"],
                },
            )
    _style(figure, lang, theme, height=330)
    figure.update_layout(margin={"l": 120, "r": 24, "t": 16, "b": 40})
    figure.update_yaxes(autorange="reversed", showgrid=False)
    figure.update_xaxes(showgrid=False)
    return figure


def monthly_figure(data: pd.DataFrame, lang: str, theme: str = DEFAULT_THEME) -> go.Figure:
    """Return of each month, three bars per month."""
    colors = THEMES[theme]
    figure = go.Figure()
    for asset in ASSETS:
        figure.add_trace(
            go.Bar(
                x=[month(period, lang).replace(" ", "<br>") for period in data.index],
                y=data[asset.key] * 100,
                name=asset.name,
                marker_color=asset_color(asset, theme),
                hovertemplate="%{y:+.1f} %",
            )
        )
    figure.add_hline(y=0, line_color=colors["zero"], line_width=1)
    _style(figure, lang, theme, height=330)
    figure.update_layout(barmode="group", bargap=0.3, bargroupgap=0.08, hovermode="x unified")
    figure.update_xaxes(showgrid=False, type="category", tickangle=0)
    figure.update_yaxes(title_text=t("axis_monthly", lang))
    return figure


def empty_figure() -> go.Figure:
    """An empty chart, used when no data is available."""
    figure = go.Figure()
    figure.update_xaxes(visible=False)
    figure.update_yaxes(visible=False)
    return figure
