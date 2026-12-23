"""Creates the offline sample file. The prices are INVENTED: this is not market data.

Usage: python -m scripts.make_sample
"""

import numpy as np
import pandas as pd

from src.config import SAMPLE_FILE

SEED = 11  # same seed = same random numbers = same file for everybody
FIRST_DAY, LAST_DAY = "2025-12-18", "2026-12-18"


def make_sample() -> pd.DataFrame:
    """Build one year of fake daily prices for the three series."""
    dates = pd.bdate_range(FIRST_DAY, LAST_DAY, name="Date")  # Monday to Friday
    rng = np.random.default_rng(SEED)

    # The two fake banks follow the fake market, plus their own noise.
    market = rng.normal(0.0003, 0.008, len(dates))
    bank_a = 1.1 * market + rng.normal(0.0004, 0.009, len(dates))
    bank_b = 1.3 * market + rng.normal(0.0001, 0.013, len(dates))

    returns = pd.DataFrame({"CAC40": market, "BNP": bank_a, "GLE": bank_b}, index=dates)
    returns.iloc[0] = 0.0  # the first day is the starting point

    # Round starting values, chosen to be clearly different from real prices.
    prices = (1 + returns).cumprod() * [1000.0, 100.0, 50.0]

    # Three holes on purpose, to show how the application handles missing prices.
    prices.loc["2026-03-10", "BNP"] = np.nan
    prices.loc["2026-06-16":"2026-06-17", "GLE"] = np.nan
    return prices.round(2)


if __name__ == "__main__":
    SAMPLE_FILE.parent.mkdir(parents=True, exist_ok=True)
    sample = make_sample()
    sample.to_csv(SAMPLE_FILE)
    print(f"{len(sample)} rows written in {SAMPLE_FILE.name}")
