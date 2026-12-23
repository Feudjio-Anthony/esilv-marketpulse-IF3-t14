# MarketPulse - French banks versus the CAC 40

[![CI](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/actions/workflows/ci.yml/badge.svg)](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/actions/workflows/ci.yml)

Dashboard that compares **BNP Paribas** and **Société Générale** with the **CAC 40** over one year.
Final project of team IF3-t14, ESILV A4 Financial Engineering.

**Our question:** did the two banks do better than the index, and does the difference look like a
sector effect or an effect specific to one bank?

![Dashboard, light theme](docs/images/dashboard_light.png)

*Real prices of Yahoo Finance, downloaded on 24 December 2026.*

## Our answer, with real prices up to 21 December 2026

| Period | CAC 40 | BNP Paribas | Société Générale | Reading |
|---|---|---|---|---|
| 1 month | +2.2% | +2.0% | +6.7% | Effect specific to each bank |
| 3 months | +1.0% | -7.7% | -7.5% | Possible sector effect, below the index |
| 6 months | -2.1% | -8.4% | -13.4% | Possible sector effect, below the index |
| 1 year | +1.5% | +15.8% | +0.5% | Effect specific to each bank |

- Over one year, only BNP Paribas clearly beat the index: +14.4 percentage points. Société Générale is
  close to it.
- The two banks move together: their correlation is 0.85, more than with the index (0.79 and 0.77).
  They share a sector movement, even when their final results are different.
- The gain of BNP Paribas came with more risk: a volatility of 28.1%, against 14.6% for the index.
- The conclusion depends on the period, so the dashboard shows the four periods side by side.

![Dashboard, dark theme](docs/images/dashboard_dark.png)

## Start on Linux or GitHub Codespaces

You need Git and an internet connection. No password and no key.

```bash
git clone https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14.git
cd esilv-marketpulse-IF3-t14
bash scripts/setup.sh
bash scripts/run.sh
```

Then open http://127.0.0.1:8050. In Codespaces, click **Open in Browser** when the message appears.
Press Ctrl+C in the terminal to stop. If the port is busy: `PORT=8051 bash scripts/run.sh`.

## Start on Windows

The `.sh` scripts are for Linux. On Windows, install Python 3.12, open PowerShell and use:

```powershell
git clone https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14.git
cd esilv-marketpulse-IF3-t14
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m src.app.main
```

Then open http://127.0.0.1:8050. Press Ctrl+C to stop.

## What the dashboard shows

| Block | Question that it answers |
|---|---|
| Answer and cards | Did each bank beat the index, and by how much? |
| Main chart | Base 100, performance or gap with the index |
| Conclusion by period | Does the answer change with 1, 3, 6 or 12 months? |
| Performance and risk | Was the gain paid with more risk? |
| Fall from the last peak | How deep were the losses? |
| Correlation | Do the three series move together? |
| Performance of each month | Which months made the difference? |
| Detailed indicators | Volatility, drawdown, Sharpe ratio, beta, correlation, best and worst day |

The page exists in French and English, with a light and a dark theme. The prices of the chosen period
can be downloaded in a CSV file.

## Where the prices come from

The banner of the dashboard always shows one of these labels.

| Label | Meaning |
|---|---|
| LIVE | Real prices just downloaded from Yahoo Finance |
| CACHE | Real prices downloaded earlier and saved on this computer |
| SAMPLE | Invented prices for tests and offline demonstrations, not market data |
| UNAVAILABLE | Yahoo Finance did not answer and no saved copy exists |

Real prices are never replaced silently by invented prices.

## Check the code

```bash
bash scripts/check.sh                       # Ruff, format and tests, without internet
.venv/bin/python -m scripts.download_data   # download the real prices and print a summary
```

On Windows: `.venv\Scripts\python -m pytest -q`.

GitHub Actions runs the same checks on every Pull Request. The manual tests are in the
[test plan](docs/TEST_PLAN.md).

## How we worked

Anthony saw teams work this way in a company and decided to apply the same method to this project:

1. **Issue:** the need, the criteria, the developer and the reviewer are written first.
2. **Branch:** each Issue has its own branch, created from an up-to-date `main`.
3. **Commits:** small steps with a clear message.
4. **Pull Request:** the automatic checks run and a teammate reviews the work.
5. **Merge:** only after the approval and the green checks.
6. **Clean-up:** the branch is deleted, because its work is now in `main`.

Nobody writes directly in `main`. A deleted branch is not lost: its commits stay in the history, and its
Pull Request keeps the code, the discussion and the review.

### Every branch of the project

These branches were created, merged into `main`, then deleted.

| Branch | Issue | Pull Request | Developer | Reviewer |
|---|---|---|---|---|
| `docs/issue-1-project-scope` | [#1](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/1) | [#19](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/19) | Anthony | Sujiba |
| `chore/issue-2-foundations` | [#2](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/2) | [#20](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/20) | Anthony | Sujiba |
| `ci/issue-3-github-actions` | [#3](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/3) | [#21](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/21) | Anthony | Sujiba |
| `feature/issue-4-offline-sample` | [#4](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/4) | [#22](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/22) | Anthony | Sujiba |
| `feature/issue-5-clean-and-align` | [#5](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/5) | [#23](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/23) | Anthony | Sujiba |
| `feature/issue-6-yahoo-and-cache` | [#6](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/6) | [#24](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/24) | Anthony | Sujiba |
| `feature/issue-10-returns-base-100` | [#10](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/10) | [#25](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/25) | Sujiba | Noufra |
| `feature/issue-11-gap-and-indicators` | [#11](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/11) | [#26](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/26) | Sujiba | Noufra |
| `docs/issue-12-financial-notes` | [#12](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/12) | [#27](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/27) | Sujiba | Noufra |
| `feature/issue-14-french-english-texts` | [#14](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/14) | [#28](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/28) | Noufra | Anthony |
| `feature/issue-15-chart-and-cards` | [#15](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/15) | [#29](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/29) | Noufra | Anthony |
| `feature/issue-16-page-and-style` | [#16](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/16) | [#30](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/30) | Noufra | Anthony |
| `feature/issue-7-connect-dashboard` | [#7](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/7) | [#31](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/31) | Anthony | Sujiba |
| `docs/issue-17-readme-and-run` | [#17](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/17) | [#32](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/32) | Noufra | Anthony |
| `ci/issue-8-manual-release` | [#8](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/8) | [#33](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/33) | Anthony | Sujiba |
| `docs/issue-9-evidence-anthony` | [#9](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/9) | [#34](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/34) | Anthony | Sujiba |
| `docs/issue-13-evidence-sujiba` | [#13](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/13) | [#35](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/35) | Sujiba | Noufra |
| `docs/issue-18-evidence-noufra` | [#18](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/18) | [#36](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/36) | Noufra | Anthony |
| `feature/issue-37-dashboard-v1-1` | [#37](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/issues/37) | [#38](https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/38) | Anthony | Sujiba |

## Organisation of the project

```text
src/config.py       assets, colours, periods and other settings
src/data/           download, clean, align and load the prices
src/analytics/      returns, comparison, risk, summary by month and by period
src/app/            page, charts, themes, texts in French and English
tests/              automatic tests, without internet
scripts/            setup, check, run, sample, download
data/sample/        invented prices
docs/               scope, financial notes, test plan, evidence, presentation
```

- [Project scope](docs/PROJECT_SCOPE.md)
- [Financial notes](docs/FINANCIAL_NOTES.md)
- [Presentation](docs/presentation/MarketPulse_IF3-t14.pptx)
- Evidence: [team](docs/evidence/team.md), [Anthony](docs/evidence/anthony.md),
  [Sujiba](docs/evidence/sujiba.md), [Noufra](docs/evidence/noufra.md)

## Known limits

- Yahoo Finance is accessed through yfinance, which is not an official API. It can refuse requests.
- Dividends are excluded for the three series.
- Daily prices only, up to the last finished session with the three prices.
- Past performance does not predict the future. This is not investment advice.

## Team

Anthony (data, CI, integration), Sujiba (analytics, test data), Noufra (dashboard, texts, README).
