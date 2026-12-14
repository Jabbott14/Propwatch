# Walk-forward ML

Generated 2026-12-14 05:53 UTC by `ml.py`. Frozen 2026-12-13.

One regularised logistic regression per sport x market, retrained before every
game day on finished games only, then used to predict that day. Bets when the
model beats the no-vig price by 3 points. Graded at the closing price.

**BACKTEST rows (before 2026-12-13) are walk-forward but the design saw the data.**
Only FORWARD rows are evidence. NFL has too few games for this to mean much yet.

**Sanity check:** a model with no edge should land near break-even minus the vig
(about -4.5% at -110). A big positive or negative BACKTEST number is first a
question about leakage, not a discovery.

## NFL -- 98 graded games, 14 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 41 | 22-19 | 53.7 | 52.2 | +1.22 | +3.0 |
| total | FORWARD | 10 | 5-5 | 50.0 | 52.2 | -0.35 | -3.5 |
| spread | BACKTEST | 39 | 21-18 | 53.8 | 52.8 | +0.96 | +2.5 |
| spread | FORWARD | 11 | 5-6 | 45.5 | 52.7 | -1.44 | -13.1 |
| moneyline | BACKTEST | 39 | 24-15 | 61.5 | 65.4 | -2.48 | -6.3 |
| moneyline | FORWARD | 11 | 8-3 | 72.7 | 60.3 | +1.70 | +15.5 |

## CBB -- 1604 graded games, 12 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 988 | 514-474 | 52.0 | 52.3 | -4.68 | -0.5 |
| total | FORWARD | 5 | 3-2 | 60.0 | 52.4 | +0.73 | +14.6 |
| spread | BACKTEST | 810 | 400-410 | 49.4 | 52.2 | -42.89 | -5.3 |
| spread | FORWARD | 3 | 2-1 | 66.7 | 52.4 | +0.82 | +27.3 |
| moneyline | BACKTEST | 700 | 294-406 | 42.0 | 47.7 | -114.92 | -16.4 |
| moneyline | FORWARD | 2 | 2-0 | 100.0 | 58.7 | +1.42 | +71.1 |

