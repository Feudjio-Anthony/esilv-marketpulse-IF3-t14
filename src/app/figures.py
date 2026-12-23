"""Draws the comparison chart. It receives numbers and calculates nothing."""

import pandas as pd
import plotly.graph_objects as go

from src.app.i18n import t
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


def comparison_figure(data: pd.DataFrame, metric: str, lang: str) -> go.Figure:
    """Draw one line per series. metric is base_100, performance or gap."""
    scale = 1 if metric == "base_100" else 100  # 0.05 is shown as 5
    shown = data * scale
    suffix = "" if metric == "base_100" else " %" if metric == "performance" else " pts"

    figure = go.Figure()
    for asset in ASSETS:
        if asset.key not in shown.columns:
            continue  # the gap chart has no line for the benchmark
        figure.add_trace(
            go.Scatter(
                x=shown.index,
                y=shown[asset.key],
                name=asset.name,
                mode="lines",
                # The benchmark is dashed: it can be recognised without colours.
                line={
                    "color": asset.color,
                    "width": 2,
                    "dash": "dash" if asset == BENCHMARK else "solid",
                },
                hovertemplate="%{y:.1f}" + suffix,
            )
        )

    # Reference line: 100 for base 100, 0 for the two other charts.
    figure.add_hline(y=100 if metric == "base_100" else 0, line={"color": "#aab1bd", "width": 1})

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
                font={"size": 12, "color": "#1b2230"},
            )

    figure.update_layout(
        template="plotly_white",
        height=430,
        margin={"l": 60, "r": 130, "t": 40, "b": 40},
        font={"family": FONT, "size": 13, "color": "#5b6474"},
        hovermode="x unified",
        separators=", " if lang == "fr" else ".,",
        legend={"orientation": "h", "y": 1.12, "x": 0},
        yaxis={"title": {"text": t(f"axis_{metric}", lang)}, "gridcolor": "#eceff4"},
        xaxis={
            "showgrid": False,
            "tickformat": "%d/%m/%y" if lang == "fr" else "%Y-%m-%d",
            "hoverformat": "%d/%m/%Y" if lang == "fr" else "%Y-%m-%d",
            "nticks": 8,
        },
    )
    return figure


def empty_figure() -> go.Figure:
    """An empty chart, used when no data is available."""
    figure = go.Figure()
    figure.update_layout(template="plotly_white", height=430)
    figure.update_xaxes(visible=False)
    figure.update_yaxes(visible=False)
    return figure
