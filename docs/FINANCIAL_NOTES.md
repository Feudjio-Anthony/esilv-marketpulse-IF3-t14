# Financial notes

## Formulas

P(t) is the closing price on date t, and P(0) the price on the first date displayed.

| Indicator | Formula | Example |
|---|---|---|
| Daily return | P(t) / P(t-1) - 1 | 50 then 55 gives +10% |
| Cumulative performance | P(t) / P(0) - 1 | 50 then 56 gives +12% |
| Base 100 | 100 x P(t) / P(0) | 50 then 56 gives 112 |
| Gap with the index | performance of the bank - performance of the CAC 40 | +12% and +2% give +10 points |
| Annualised volatility | standard deviation of daily returns x square root of 252 | 1% per day gives 15.9% |
| Maximum drawdown | lowest value of P(t) / highest previous price - 1 | 55 then 44 gives -20% |
| Sharpe ratio | (average daily return x 252 - risk-free rate) / annualised volatility | (12% - 2.25%) / 20% gives 0.49 |
| Beta | covariance with the CAC 40 / variance of the CAC 40 | 1.2: the share moves by 1.2% when the index moves by 1% |
| Correlation | strength of the link between two series, from -1 to 1 | 1: always in the same direction |
| Performance of a month | (1 + r1) x (1 + r2) x ... - 1 | +10% then +10% gives +21% |

## Choices and reasons

1. **Close and not Adj Close.** `Adj Close` includes dividends for the banks, but ^FCHI does not
   include the dividends of its members. Mixing them would favour the banks. With `Close`, the three
   series ignore dividends. Limit: the real gain of a shareholder is higher than our figure.
2. **Common dates only.** The same first and last dates are needed for a fair comparison.
3. **No filled price.** Copying the previous price would create a false return of 0% and lower the
   volatility. Limit: after a removed date, one "daily" return covers two sessions.
4. **Base 100 restarts for each period.** The first date displayed is always worth 100.
5. **Gap in percentage points.** It is a simple difference between two performances.
6. **252 sessions per year.** Usual market convention, close to the real number in Paris.

7. **Risk-free rate of 2.25% for the Sharpe ratio.** It is close to the average deposit rate of the
   European Central Bank in 2026: 2.00% in January, 2.50% from mid-September to 22 December.
   It is a simplification: the real rate changed during the year.
8. **No Sharpe ratio below 60 daily returns.** On one month, a few days are enough to change it
   completely, so the dashboard shows a dash.
9. **Four periods side by side.** One period can give a misleading answer. In December 2026, one year
   suggests an effect specific to each bank, but three and six months suggest a sector effect.
10. **Neutral zone of 1 point.** With a gap of less than 1 percentage point, a bank is considered close
    to the index. Without this rule, a gap of 0.2 point would be read as a real difference.
11. **Correlation completes the reading.** If the two banks are more linked to each other than to the
    index, they share a sector movement, even when their performances are different.

## Limits

- The banks are members of the CAC 40, so they are compared with an index that contains them.
- Two banks on the same side of the index suggest a sector effect, but do not prove it.
- Risk differs between a single share and an index of 40 companies.
- One year of past prices says nothing certain about the future.
- The Sharpe ratio, the beta and the correlation describe the past. They change with the period.
- The neutral zone of 1 point is our choice. Another limit could change a reading.
- Correlation is not a cause: two banks can fall together for different reasons.
