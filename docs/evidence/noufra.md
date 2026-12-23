# Evidence - Noufra

Each link below must open a real page. I can explain every item without my notes.

## My contributions

| Issue | Pull Request | What I did, in my own words |
|---|---|---|
| #14 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/28 | I added all the texts in French and English, and the format of numbers and dates for each language. A test fails if one translation is missing. |
| #15 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/29 | I added the chart with three curves, the three cards, the table of indicators and the banner that says where the prices come from. |
| #16 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/30 | I built the page with its controls and its style. It also works on a phone and with the keyboard. |
| #17 | https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/32 | I wrote the README and the launch script, so that another person can install and start the project alone. |

## My reviews

| Pull Request | What I tested and what I noticed |
|---|---|
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/25 | I ran the 29 tests and checked base 100 with a calculator: 56 / 50 x 100 = 112, the same as the test. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/26 | I ran the 38 tests and checked the gap of BNP Paribas in the sample: 0.362 - 0.151 = 0.211. |
| https://github.com/Feudjio-Anthony/esilv-marketpulse-IF3-t14/pull/27 | I checked two examples with a calculator: 50 then 55 gives +10%, and 55 then 44 gives -20%. |

## One choice that I can defend

The CAC 40 is a dashed line and the two banks are solid lines. The name of each series is also written at the end of its line. The CAC 40 is our reference, so it must look different from the banks. A person who does not see colours well can still read the chart.

## One difficulty and how I solved it

On Issue #14, the check said that the imports of my test were not sorted, but they were correct. The real problem was the file formatting.py, which was not in the right place. I created it again in src/app, ran the check, and the 77 tests passed. I learned that an error message does not always show the real cause.

## Clean clone

- Date and time of my test: 23/12/2026 12:19
- Result of bash scripts/check.sh: 38 files already formatted , 114 passed , ALL CHECKS PASSED