"""Central settings: change the project here, not in ten different files."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Asset:
    """One financial series of the project."""

    key: str  # short name used in our tables
    ticker: str  # symbol used by Yahoo Finance
    name: str  # name shown to the user
    color: str  # always the same colour for the same asset


# The benchmark (reference index) and the two instruments we compare with it.
BENCHMARK = Asset("CAC40", "^FCHI", "CAC 40", "#3a4252")
INSTRUMENT_A = Asset("BNP", "BNP.PA", "BNP Paribas", "#257de0")
INSTRUMENT_B = Asset("GLE", "GLE.PA", "Société Générale", "#f47230")

INSTRUMENTS = (INSTRUMENT_A, INSTRUMENT_B)
ASSETS = (BENCHMARK, INSTRUMENT_A, INSTRUMENT_B)
KEYS = [asset.key for asset in ASSETS]

# "Close" is adjusted for share splits but NOT for dividends.
# ^FCHI is a price index (no dividends either), so the three series are comparable.
PRICE_FIELD = "Close"

HISTORY_YEARS = 1  # length of the history asked by the project brief
MIN_COMMON_DATES = 20  # below this, a comparison would not be serious
PERIODS = {"1M": 1, "3M": 3, "6M": 6, "1Y": 12}  # choices of the dashboard, in months
TRADING_DAYS_PER_YEAR = 252  # usual convention to annualise a volatility

# Folders, computed from this file so that they work on every computer.
ROOT = Path(__file__).resolve().parent.parent
SAMPLE_FILE = ROOT / "data" / "sample" / "prices_sample.csv"
CACHE_DIR = ROOT / "data" / "cache"
