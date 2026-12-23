# MarketPulse - French banks versus the CAC 40

Dashboard that compares **BNP Paribas** and **Société Générale** with the **CAC 40** over one year.
Final project of team IF3-t14, ESILV A4 Financial Engineering.

**Our question:** did the two banks do better than the index, and does the difference look like a
sector effect or an effect specific to one bank?

## Start in four commands

You need Linux (or GitHub Codespaces), Git and an internet connection. No password and no key.

```bash
git clone https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14.git
cd esilv-marketpulse-IF3-t14
bash scripts/setup.sh
bash scripts/run.sh
```

Then open http://127.0.0.1:8050. In Codespaces, click **Open in Browser** when the message appears.
Press Ctrl+C in the terminal to stop. If the port is busy: `PORT=8051 bash scripts/run.sh`.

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
bash scripts/check.sh                 # Ruff, format and tests, without internet
.venv/bin/python -m scripts.download_data   # download the real prices and print a summary
```

GitHub Actions runs the same checks on every Pull Request.

## Organisation of the project

```text
src/config.py       assets, colours, periods and other settings
src/data/           download, clean, align and load the prices
src/analytics/      returns, base 100, gap with the index, indicators
src/app/            page, chart, texts in French and English
tests/              automatic tests, without internet
scripts/            setup, check, run, sample, download
data/sample/        invented prices
docs/               scope, financial notes, evidence
```

- [Project scope](docs/PROJECT_SCOPE.md)
- [Financial notes](docs/FINANCIAL_NOTES.md)
- Evidence: [Anthony](docs/evidence/anthony.md), [Sujiba](docs/evidence/sujiba.md),
  [Noufra](docs/evidence/noufra.md)

## Known limits

- Yahoo Finance is accessed through yfinance, which is not an official API. It can refuse requests.
- Dividends are excluded for the three series.
- Daily prices only, up to the last finished session.
- Past performance does not predict the future. This is not investment advice.

## Team

Anthony (data, CI, integration), Sujiba (analytics, test data), Noufra (dashboard, texts, README).
An AI assistant helped us to prepare the plan and the code. Each member tested, reviewed and can
explain the work.
