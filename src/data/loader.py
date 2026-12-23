"""Chooses where the prices come from and always says it honestly."""

import logging
from dataclasses import dataclass
from datetime import UTC, datetime
from zoneinfo import ZoneInfo

import pandas as pd

from src.config import CACHE_DIR, SAMPLE_FILE
from src.data.cleaning import DataUnavailableError, QualityReport, clean_and_align
from src.data.provider import download_prices

logger = logging.getLogger(__name__)
PARIS = ZoneInfo("Europe/Paris")

# The three possible labels of a data set.
LIVE = "LIVE"  # just downloaded from Yahoo Finance
CACHE = "CACHE"  # real Yahoo prices saved earlier on this computer
SAMPLE = "SAMPLE"  # invented prices, for tests and offline demonstrations


@dataclass(frozen=True)
class LoadResult:
    """The prices, plus everything needed to explain where they come from."""

    prices: pd.DataFrame
    report: QualityReport
    status: str
    downloaded_at: datetime | None = None
    problem: str = ""


def _read_csv(path) -> pd.DataFrame:
    return pd.read_csv(path, index_col="Date", parse_dates=True)


def _save_cache(raw: pd.DataFrame, now: datetime) -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    raw.rename_axis("Date").to_csv(CACHE_DIR / "prices.csv")
    (CACHE_DIR / "downloaded_at.txt").write_text(now.isoformat(), encoding="utf-8")


def _load_cache(problem: str = "") -> LoadResult | None:
    """Read the saved Yahoo prices, or return None when there are none."""
    try:
        text = (CACHE_DIR / "downloaded_at.txt").read_text(encoding="utf-8")
        saved_at = datetime.fromisoformat(text.strip())
        prices, report = clean_and_align(_read_csv(CACHE_DIR / "prices.csv"))
    except (OSError, ValueError, DataUnavailableError):
        return None  # no file, or a damaged file: we act as if it did not exist
    return LoadResult(prices, report, CACHE, saved_at, problem)


def load_sample() -> LoadResult:
    """Load the invented prices stored in the repository."""
    prices, report = clean_and_align(_read_csv(SAMPLE_FILE))
    return LoadResult(prices, report, SAMPLE)


def load_market(force: bool = False, now: datetime | None = None) -> LoadResult:
    """Load real prices: today's saved copy, else Yahoo, else an older copy.

    force=True (Refresh button) always asks Yahoo first.
    """
    now = now or datetime.now(UTC)

    # Daily prices do not change during the day: one download per day is enough.
    cached = _load_cache()
    if cached and not force:
        if cached.downloaded_at.astimezone(PARIS).date() == now.astimezone(PARIS).date():
            return cached

    try:
        raw = download_prices(now.astimezone(PARIS).date())
        prices, report = clean_and_align(raw)
    except DataUnavailableError as error:
        logger.warning("Download failed: %s", error)
        old = _load_cache(problem=str(error))
        if old is None:
            raise  # nothing to show: the dashboard will display the message
        return old

    _save_cache(raw, now)
    return LoadResult(prices, report, LIVE, now)
