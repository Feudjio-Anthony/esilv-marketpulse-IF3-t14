# Test plan - version 1.1

## Automatic tests

`bash scripts/check.sh` runs Ruff and every test without internet. GitHub Actions runs them again on a
clean computer for each Pull Request.

| Part | What is verified | File |
|---|---|---|
| Settings | One index, two different instruments, no AAPL | `test_config.py` |
| Cleaning | Missing prices (date and series named), unaligned, duplicated, invalid | `test_cleaning.py` |
| Download | Window of one year, field Close, clear errors | `test_provider.py` |
| Labels | LIVE, CACHE and SAMPLE always tell the truth | `test_loader.py` |
| Returns | Base 100, performance, daily returns | `test_returns.py` |
| Comparison | Gap, indicators, periods, neutral zone, reading of the result | `test_comparison.py` |
| Risk | Volatility, drawdown, Sharpe ratio, beta | `test_risk.py` |
| Summary | Months and conclusion by period | `test_summary.py` |
| Texts | No missing translation, numbers and dates | `test_i18n.py` |
| Charts and blocks | Series, units, colours of the two themes | `test_figures.py`, `test_components.py` |
| Page | Every block and every control exists | `test_layout.py` |
| Whole chain | 48 combinations of period, metric, language and theme | `test_app.py` |

## Manual tests before the merge

Write the date and tick a line only after the test. Use real prices (LIVE or CACHE) unless the line says
otherwise.

- [x] The banner says LIVE or CACHE, and the last date is a finished session
- [x] The note under the chart names the removed dates and the series without a price
- [x] The last closing prices are the same on finance.yahoo.com (column Close)
- [x] Each period changes the answer, the cards and the charts
- [x] Each metric changes the main chart only
- [x] The first point of base 100 is 100 for each period
- [x] The highlighted line of the table of periods is the chosen period
- [x] The Sharpe ratio shows a dash for one month
- [x] French and English: no text stays in the other language
- [x] Light and dark themes: every text is easy to read
- [x] Download CSV: the file opens and its name contains the origin of the data
- [x] Invented sample: the yellow banner appears
- [x] Without internet and without saved copy: a red message and no number
- [x] The page can be used on a phone
- [x] Clean clone on Linux or Codespaces, only with the README
- [x] Clean clone on Windows, only with the README

Tested by: ANTHONY, SUJIBA AND NOUFRA
date : 24/12/2026
