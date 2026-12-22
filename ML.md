# Walk-forward ML

Generated 2026-12-22 14:55 UTC by `ml.py`. Frozen 2026-12-13.

One regularised logistic regression per sport x market, retrained before every
game day on finished games only, then used to predict that day. Bets when the
model beats the no-vig price by 3 points. Graded at the closing price.

**BACKTEST rows (before 2026-12-13) are walk-forward but the design saw the data.**
Only FORWARD rows are evidence. NFL has too few games for this to mean much yet.

**Sanity check:** a model with no edge should land near break-even minus the vig
(about -4.5% at -110). A big positive or negative BACKTEST number is first a
question about leakage, not a discovery.

## NFL -- 116 graded games, 14 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 41 | 22-19 | 53.7 | 52.2 | +1.22 | +3.0 |
| total | FORWARD | 26 | 15-11 | 57.7 | 52.5 | +2.54 | +9.8 |
| spread | BACKTEST | 39 | 21-18 | 53.8 | 52.8 | +0.96 | +2.5 |
| spread | FORWARD | 28 | 16-12 | 57.1 | 52.3 | +2.66 | +9.5 |
| moneyline | BACKTEST | 40 | 25-15 | 62.5 | 65.6 | -2.07 | -5.2 |
| moneyline | FORWARD | 26 | 12-14 | 46.2 | 56.6 | -5.41 | -20.8 |

## CBB -- 1930 graded games, 12 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 988 | 514-474 | 52.0 | 52.3 | -4.68 | -0.5 |
| total | FORWARD | 211 | 113-98 | 53.6 | 52.3 | +4.70 | +2.2 |
| spread | BACKTEST | 810 | 400-410 | 49.4 | 52.2 | -42.89 | -5.3 |
| spread | FORWARD | 174 | 95-79 | 54.6 | 52.2 | +7.75 | +4.5 |
| moneyline | BACKTEST | 700 | 294-406 | 42.0 | 47.7 | -114.92 | -16.4 |
| moneyline | FORWARD | 123 | 56-67 | 45.5 | 55.8 | -29.36 | -23.9 |

