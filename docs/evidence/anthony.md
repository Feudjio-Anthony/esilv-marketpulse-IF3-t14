# Evidence - Anthony

Each link below must open a real page. I can explain every item without my notes.

## My contributions

| Issue | Pull Request | What I did, in my own words |
|---|---|---|
| #1 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/19 | I wrote the scope: our financial question, the three assets, the data rules and what we exclude. |
| #2 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/20 | I created the structure, the exact library versions, the central settings and the setup and check scripts. |
| #3 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/21 | I added two automatic jobs, quality and tests, that run on every Pull Request with read-only access. |
| #4 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/22 | I added one year of invented prices with three missing values, so that we can test without internet. |
| #5 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/23 | I cleaned the prices and kept only the dates where the three series have a price. A report counts what was removed. |
| #6 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/24 | I added the Yahoo Finance download, one saved copy per day, and a label that always says where the prices come from. |
| #7 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/31 | I connected the data, the calculations and the page. If the data is unavailable, the user sees a message and no number. |
| #8 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/33 | I added a release started by hand, only from main, with a check of the version format and of duplicates. |

## My reviews

| Pull Request | What I tested and what I noticed |
|---|---|
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/28 | I ran the 77 tests and compared the French and English texts. The numbers follow the language: +12,3 % and +12.3%. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/29 | I ran the 84 tests and checked the three curves and the units: points for the gap and % for the performance. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/30 | I ran the 86 tests and checked that the page contains all the blocks that I needed for Issue #7. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/32 | I followed the README commands and started the dashboard. I noticed that the evidence links would work only after Issues #9, #13 and #18. |

## One choice that I can defend

We never fill a missing price. If one series has no price on a date, we remove this date for the three series. Copying the price of the day before would create a false return of 0% and lower the volatility. The limit is that one return can then cover two sessions.

## One difficulty and how I solved it

The first installation failed in my Codespace, because Python 3.12 was there without ensurepip, the part that is needed to create a virtual environment. I changed setup.sh: it now tests this part first and installs a complete Python 3.12 if it is missing. The same script then works for my teammates.

## Clean clone

- Date and time of my test: 23/12/2026 a 11h45
- Result of `bash scripts/check.sh`: 1/3 ruff check
All checks passed!
2/3 ruff format
37 files already formatted
3/3 pytest
..................................................................................................................                                                      [100%]
114 passed in 1.83s
ALL CHECKS PASSED