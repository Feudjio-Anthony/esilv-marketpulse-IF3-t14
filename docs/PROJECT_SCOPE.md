# Project scope - MarketPulse, team IF3-t14

## 1. Team

| Member | GitHub | Main role | Reviews the work of |
|---|---|---|---|
| Anthony (team referent) | Feudjio-Anthony | Data, CI, integration, release | Noufra |
| Sujiba | sujiba-cloud | Financial analytics, test data | Anthony |
| Noufra | noufray | Dashboard display, FR/EN texts, README | Sujiba |

- Repository: https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14
- Start date: 22 December 2026
- Status: waiting for the validation of the instructor

## 2. Financial question

> Over one year, did BNP Paribas and Société Générale do better than the CAC 40, and does the
> difference look like a sector effect or an effect specific to one bank?

Target audience: a student or an individual investor who wants a simple and honest comparison.

## 3. Assets

| Role | Name | Yahoo symbol | Market | Unit | Link with the index |
|---|---|---|---|---|---|
| Benchmark | CAC 40 | ^FCHI | Euronext Paris | points | - |
| Instrument A | BNP Paribas | BNP.PA | Euronext Paris | euro | member of the CAC 40 |
| Instrument B | Société Générale | GLE.PA | Euronext Paris | euro | member of the CAC 40 |

Why this choice: same country, same sector, same currency and same trading calendar. The
difference between the two banks is therefore easier to interpret. AAPL is not used.

## 4. Data rules

- Source: Yahoo Finance, with the Python library yfinance. Bloomberg is not used.
- Period: one year, ending on the last finished session. Frequency: daily.
- Price field: `Close`, adjusted for share splits but not for dividends. The CAC 40 (^FCHI) is a
  price index, also without dividends, so the three series are comparable.
- Missing prices: a date is kept only if the three prices exist. We never fill a missing price.
- Offline: a sample with invented prices is stored in `data/sample`. It is always labelled SAMPLE.

## 5. Indicators and page

- Chart with three curves: base 100, performance, and gap with the index.
- For each series: performance, gap with the index, volatility, maximum drawdown, best and worst day.
- Added in version 1.1 (optional in the brief): Sharpe ratio, beta, correlation, monthly performance,
  conclusion by period, dark theme and CSV download.
- Controls: period (1, 3, 6, 12 months), metric, data source, refresh, language FR/EN.
- Clear message when the data is live, saved, invented or unavailable.

```text
+--------------------------------------------------------------+
| MarketPulse - title                                  [FR|EN] |
| [Period]        [Metric]        [Data]             [Refresh] |
| Status: where do the prices come from?                       |
| [ CAC 40 ]      [ BNP Paribas ]      [ Société Générale ]    |
| Answer to the question, then chart with three curves         |
| Detailed table of indicators                                 |
+--------------------------------------------------------------+
```

## 6. Architecture

`src/data` (download, clean, load) -> `src/analytics` (calculate) -> `src/app` (display).
Each layer has its own tests. No database, no container, no deployment.

## 7. Backlog

Every task is a GitHub Issue with an objective, acceptance criteria, a developer and a reviewer:
https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues

## 8. Launch and test

```bash
bash scripts/setup.sh   # install
bash scripts/check.sh   # Ruff and pytest
bash scripts/run.sh     # dashboard on http://127.0.0.1:8050
```

## 9. Risks and exclusions

| Risk | Answer |
|---|---|
| Yahoo Finance refuses or limits the requests | One download per day, saved copy, clear message |
| Different trading days or missing prices | Only common dates, number of removed dates displayed |
| Different versions on each computer | Exact versions in `requirements.txt`, Python 3.12, CI |

External dependency: Yahoo Finance (unofficial access through yfinance).
Excluded: price forecasts, investment advice, trading, dividends, Bloomberg, online deployment.

## 10. Working method

Anthony, referent of the team, saw this method in a company and decided to apply it to the project:
Issue, branch, small commits, Pull Request, review, merge, then deletion of the branch. The deleted
branches are listed with their Pull Requests in the [README](../README.md#every-branch-of-the-project).

## 11. Versions

| Version | Content |
|---|---|
| v1.0.0 | Complete common base: data, analytics, dashboard, tests, CI and documents |
| v1.1.0 | More indicators and charts, conclusion by period, themes, CSV, Windows, presentation |
