"""Writes numbers and dates the French or the English way."""

from datetime import date

import pandas as pd

# Short names written here, so that the result never depends on the computer.
MONTHS = {
    "fr": "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.".split(),
    "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
}


def _decimal(text: str, lang: str) -> str:
    """French uses a comma for decimals."""
    return text.replace(".", ",") if lang == "fr" else text


def percent(value: float, lang: str, signed: bool = True, digits: int = 1) -> str:
    """0.1234 becomes +12.3% in English and +12,3 % in French."""
    number = f"{value * 100:{'+' if signed else ''}.{digits}f}"
    # "\u00a0" is a space that never breaks at the end of a line.
    return _decimal(number, lang) + ("\u00a0%" if lang == "fr" else "%")


def points(value: float, lang: str) -> str:
    """0.05 becomes +5.0 pp (percentage points), or +5,0 pts in French."""
    return _decimal(f"{value * 100:+.1f}", lang) + ("\u00a0pts" if lang == "fr" else "\u00a0pp")


def ratio(value: float, lang: str) -> str:
    """1.234 becomes 1.23, or 1,23 in French. A missing value becomes a dash."""
    return "-" if value != value else _decimal(f"{value:.2f}", lang)  # NaN is not equal to itself


def day(value: date, lang: str) -> str:
    """22/12/2026 in French, 2026-12-22 in English (no doubt on the month)."""
    return value.strftime("%d/%m/%Y" if lang == "fr" else "%Y-%m-%d")


def month(value: pd.Period, lang: str) -> str:
    """December 2026 becomes déc. 26 in French and Dec 26 in English."""
    return f"{MONTHS[lang][value.month - 1]} {value.year % 100:02d}"
