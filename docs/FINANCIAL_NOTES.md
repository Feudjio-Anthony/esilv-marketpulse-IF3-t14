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

## Limits

- The banks are members of the CAC 40, so they are compared with an index that contains them.
- Two banks on the same side of the index suggest a sector effect, but do not prove it.
- Risk differs between a single share and an index of 40 companies.
- One year of past prices says nothing certain about the future.