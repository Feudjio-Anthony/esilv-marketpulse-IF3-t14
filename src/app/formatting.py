"""Writes numbers and dates the French or the English way."""

from datetime import date


def _decimal(text: str, lang: str) -> str:
    """French uses a comma for decimals."""
    return text.replace(".", ",") if lang == "fr" else text


def percent(value: float, lang: str, signed: bool = True) -> str:
    """0.1234 becomes +12.3% in English and +12,3 % in French."""
    number = f"{value * 100:+.1f}" if signed else f"{value * 100:.1f}"
    # "\u00a0" is a space that never breaks at the end of a line.
    return _decimal(number, lang) + ("\u00a0%" if lang == "fr" else "%")


def points(value: float, lang: str) -> str:
    """0.05 becomes +5.0 pp (percentage points), or +5,0 pts in French."""
    return _decimal(f"{value * 100:+.1f}", lang) + ("\u00a0pts" if lang == "fr" else "\u00a0pp")


def day(value: date, lang: str) -> str:
    """22/12/2026 in French, 2026-12-22 in English (no doubt on the month)."""
    return value.strftime("%d/%m/%Y" if lang == "fr" else "%Y-%m-%d")
