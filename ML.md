# Walk-forward ML

Generated 2026-12-24 19:12 UTC by `ml.py`. Frozen 2026-12-13.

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
| total | FORWARD | 29 | 17-12 | 58.6 | 52.6 | +3.20 | +11.0 |
| spread | BACKTEST | 39 | 21-18 | 53.8 | 52.8 | +0.96 | +2.5 |
| spread | FORWARD | 29 | 17-12 | 58.6 | 52.0 | +3.95 | +13.6 |
| moneyline | BACKTEST | 40 | 25-15 | 62.5 | 65.6 | -2.07 | -5.2 |
| moneyline | FORWARD | 26 | 12-14 | 46.2 | 55.0 | -4.33 | -16.7 |

## CBB -- 2014 graded games, 12 signal features

| market | half | bets | W-L | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|---|
| total | BACKTEST | 988 | 514-474 | 52.0 | 52.3 | -4.68 | -0.5 |
| total | FORWARD | 260 | 136-124 | 52.3 | 52.4 | -0.65 | -0.3 |
| spread | BACKTEST | 810 | 400-410 | 49.4 | 52.2 | -42.89 | -5.3 |
| spread | FORWARD | 222 | 120-102 | 54.1 | 52.2 | +7.51 | +3.4 |
| moneyline | BACKTEST | 700 | 294-406 | 42.0 | 47.7 | -114.92 | -16.4 |
| moneyline | FORWARD | 149 | 71-78 | 47.7 | 56.6 | -34.33 | -23.0 |

