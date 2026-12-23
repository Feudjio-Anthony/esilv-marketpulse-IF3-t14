"""The sample must stay identical for everybody, holes included."""

import pandas as pd

from scripts.make_sample import make_sample
from src.config import KEYS, SAMPLE_FILE


def test_sample_has_three_series_and_one_year():
    sample = make_sample()
    assert list(sample.columns) == KEYS
    assert (sample.index[-1] - sample.index[0]).days == 365


def test_sample_contains_three_missing_prices():
    assert int(make_sample().isna().sum().sum()) == 3


def test_saved_file_matches_the_script():
    saved = pd.read_csv(SAMPLE_FILE, index_col="Date", parse_dates=True)
    pd.testing.assert_frame_equal(saved, make_sample(), check_freq=False, check_index_type=False)
