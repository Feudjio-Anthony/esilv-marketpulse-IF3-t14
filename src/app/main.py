"""Starts the dashboard. Usage: python -m src.app.main"""

import os
from pathlib import Path

from dash import Dash

from src.app.callbacks import register_callbacks
from src.app.layout import build_layout


def create_app() -> Dash:
    """Build the application: page first, then the reactions."""
    app = Dash(
        __name__,
        title="MarketPulse",
        assets_folder=str(Path(__file__).parent / "assets"),
    )
    app.layout = build_layout()
    register_callbacks(app)
    return app


if __name__ == "__main__":
    # Another port can be chosen with: PORT=8051 bash scripts/run.sh
    create_app().run(host="127.0.0.1", port=int(os.environ.get("PORT", "8050")), debug=False)
