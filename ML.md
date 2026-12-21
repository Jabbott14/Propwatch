# Walk-forward ML

Generated 2026-12-21 00:47 UTC by `ml.py`. Frozen 2026-12-13.

One regularised logistic regression per sport x market, retrained before every
game day on finished games only, then used to predict that day. Bets when the
model beats the no-vig price by 3 points. Graded at the closing price.

**BACKTEST rows (before 2026-12-13) are walk-forward but the design saw the data.**
Only FORWARD rows are evidence. NFL has too few games for this to mean much yet.

**Sanity check:** a model with no edge should land near break-even minus the vig
(about -4.5% at -110). A big positive or negative BACKTEST number is first a
question about leakage, not a discovery.

## NFL -- 114 graded games, 14 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 41 | 22-19 | 53.7 | 52.2 | +1.22 | +3.0 |
| total | FORWARD | 24 | 14-10 | 58.3 | 52.6 | +2.66 | +11.1 |
| spread | BACKTEST | 39 | 21-18 | 53.8 | 52.8 | +0.96 | +2.5 |
| spread | FORWARD | 26 | 15-11 | 57.7 | 52.4 | +2.69 | +10.4 |
| moneyline | BACKTEST | 40 | 25-15 | 62.5 | 65.6 | -2.07 | -5.2 |
| moneyline | FORWARD | 24 | 11-13 | 45.8 | 56.1 | -6.13 | -25.6 |

## CBB -- 1872 graded games, 12 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 988 | 514-474 | 52.0 | 52.3 | -4.68 | -0.5 |
| total | FORWARD | 172 | 92-80 | 53.5 | 52.3 | +3.56 | +2.1 |
| spread | BACKTEST | 810 | 400-410 | 49.4 | 52.2 | -42.89 | -5.3 |
| spread | FORWARD | 140 | 78-62 | 55.7 | 52.2 | +9.32 | +6.7 |
| moneyline | BACKTEST | 700 | 294-406 | 42.0 | 47.7 | -114.92 | -16.4 |
| moneyline | FORWARD | 94 | 44-50 | 46.8 | 55.8 | -19.88 | -21.1 |

