# Evidence - Sujiba

Each link below must open a real page. I can explain every item without my notes.

## My contributions

| Issue | Pull Request | What I did, in my own words |
|---|---|---|
| #10 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/25 | I added the daily returns, the cumulative performance and base 100, with tests that can be checked with a calculator. I also blocked the internet during the tests. |
| #11 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/26 | I compared each bank with the CAC 40: gap, volatility, maximum drawdown, best and worst day. The user can choose 1, 3, 6 or 12 months. |
| #12 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/27 | I explained each formula with an example, the reasons for our choices and the limits of our comparison. |

## My reviews

| Pull Request | What I tested and what I noticed |
|---|---|
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/23 | I ran the 14 tests and read the report of the sample: 262 dates received, 3 removed, 259 common dates. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/24 | I ran the 24 tests and followed what happens if Yahoo fails: the saved copy is used, or an error is shown, but never invented prices. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/31 | I ran the 114 tests, started the dashboard and changed the periods, metrics and languages. Base 100 restarts at 100 for each period. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/33 | I tested the version format: v1.0.0 is accepted, 1.0.0 and v1.0 are refused. |

## One choice that I can defend

We use Close prices and not Adj Close. Adj Close includes the dividends of the banks, but the CAC 40 index that we use does not include dividends. With Adj Close, the banks would look better than they are compared with the index. The limit is that the real gain of a shareholder is higher than our number.

## One difficulty and how I solved it

On Issue #10, the check refused my three files, although the code was correct. The red and green lines looked identical. The empty line at the end of each file was missing after the copy. I ran ruff format, then the check again, and all the tests passed.

## Clean clone

- Date and time of my test: 23/12/2026 and 11:58
- Result of `bash scripts/check.sh`: 37 files already formatted, 114 passed, all checks passed