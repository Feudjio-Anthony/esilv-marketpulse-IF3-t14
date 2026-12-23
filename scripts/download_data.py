"""Downloads the real prices and prints a short summary.

Usage: python -m scripts.download_data
"""

import sys

from src.data.cleaning import DataUnavailableError
from src.data.loader import load_market

if __name__ == "__main__":
    try:
        result = load_market(force=True)
    except DataUnavailableError as error:
        sys.exit(f"UNAVAILABLE: {error}")

    print(f"Status        : {result.status}")
    print(f"Downloaded at : {result.downloaded_at:%Y-%m-%d %H:%M} UTC")
    print(f"Common dates  : {result.report.common_dates}")
    print(f"Dates removed : {result.report.dates_removed}")
    if result.problem:
        print(f"Problem       : {result.problem}")
    print(result.prices.iloc[[0, -1]].round(2))
