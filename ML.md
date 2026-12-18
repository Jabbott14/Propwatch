# Walk-forward ML

Generated 2026-12-18 05:52 UTC by `ml.py`. Frozen 2026-12-13.

One regularised logistic regression per sport x market, retrained before every
game day on finished games only, then used to predict that day. Bets when the
model beats the no-vig price by 3 points. Graded at the closing price.

**BACKTEST rows (before 2026-12-13) are walk-forward but the design saw the data.**
Only FORWARD rows are evidence. NFL has too few games for this to mean much yet.

**Sanity check:** a model with no edge should land near break-even minus the vig
(about -4.5% at -110). A big positive or negative BACKTEST number is first a
question about leakage, not a discovery.

## NFL -- 100 graded games, 14 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 41 | 22-19 | 53.7 | 52.2 | +1.22 | +3.0 |
| total | FORWARD | 12 | 7-5 | 58.3 | 52.3 | +1.43 | +11.9 |
| spread | BACKTEST | 39 | 21-18 | 53.8 | 52.8 | +0.96 | +2.5 |
| spread | FORWARD | 12 | 6-6 | 50.0 | 52.7 | -0.57 | -4.7 |
| moneyline | BACKTEST | 39 | 24-15 | 61.5 | 65.4 | -2.48 | -6.3 |
| moneyline | FORWARD | 12 | 8-4 | 66.7 | 59.0 | +0.70 | +5.8 |

## CBB -- 1720 graded games, 12 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 988 | 514-474 | 52.0 | 52.3 | -4.68 | -0.5 |
| total | FORWARD | 70 | 38-32 | 54.3 | 52.3 | +2.59 | +3.7 |
| spread | BACKTEST | 810 | 400-410 | 49.4 | 52.2 | -42.89 | -5.3 |
| spread | FORWARD | 55 | 32-23 | 58.2 | 52.2 | +6.18 | +11.2 |
| moneyline | BACKTEST | 700 | 294-406 | 42.0 | 47.7 | -114.92 | -16.4 |
| moneyline | FORWARD | 38 | 16-22 | 42.1 | 55.9 | -13.10 | -34.5 |

