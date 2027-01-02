# Walk-forward ML

Generated 2027-01-02 02:33 UTC by `ml.py`. Frozen 2026-12-13.

One regularised logistic regression per sport x market, retrained before every
game day on finished games only, then used to predict that day. Bets when the
model beats the no-vig price by 3 points. Graded at the closing price.

**BACKTEST rows (before 2026-12-13) are walk-forward but the design saw the data.**
Only FORWARD rows are evidence. NFL has too few games for this to mean much yet.

**Sanity check:** a model with no edge should land near break-even minus the vig
(about -4.5% at -110). A big positive or negative BACKTEST number is first a
question about leakage, not a discovery.

## NFL -- 133 graded games, 14 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 41 | 22-19 | 53.7 | 52.2 | +1.22 | +3.0 |
| total | FORWARD | 38 | 21-17 | 55.3 | 52.6 | +1.87 | +4.9 |
| spread | BACKTEST | 39 | 21-18 | 53.8 | 52.8 | +0.96 | +2.5 |
| spread | FORWARD | 41 | 22-19 | 53.7 | 52.4 | +1.00 | +2.4 |
| moneyline | BACKTEST | 39 | 24-15 | 61.5 | 65.4 | -2.48 | -6.3 |
| moneyline | FORWARD | 41 | 24-17 | 58.5 | 59.6 | -2.33 | -5.7 |

## CBB -- 2176 graded games, 12 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 988 | 514-474 | 52.0 | 52.3 | -4.68 | -0.5 |
| total | FORWARD | 357 | 195-162 | 54.6 | 52.4 | +14.85 | +4.2 |
| spread | BACKTEST | 810 | 400-410 | 49.4 | 52.2 | -42.89 | -5.3 |
| spread | FORWARD | 302 | 166-136 | 55.0 | 52.3 | +14.60 | +4.8 |
| moneyline | BACKTEST | 700 | 294-406 | 42.0 | 47.7 | -114.92 | -16.4 |
| moneyline | FORWARD | 207 | 108-99 | 52.2 | 58.1 | -33.44 | -16.2 |

