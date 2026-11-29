# NFL period scorecard — halves, quarters, team totals

Generated 2026-11-29 22:08 UTC. 571 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 243 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.1% (n=110)
- **total**: default side won 46.2% (n=145)
- **ml**: default side won 68.6% (n=137)
- **tt**: default side won 48.8% (n=166)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 19-14 | 57.6 | 49.9 | 7.6 | +2.23 | 6.7 | 0.3 | keep collecting (33/40) |
| pin_price | 2-7 | 22.2 | 45.0 | -22.8 | -5.17 | -57.5 | 0.39 | keep collecting (9/40) |
| pin_lead | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 2-0 | 100.0 | 59.4 | 40.6 | +1.8 | 89.8 | -1.55 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 22-31 | 41.5 | 49.3 | -7.8 | -12.9 | -24.3 |  | DROP: below break-even |
| pin_price | 7-12 | 36.8 | 39.8 | -3.0 | -5.4 | -28.4 |  | keep collecting (19/40) |
| pin_lead | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 |  | keep collecting (2/40) |
| follow_move | 96-72-3 | 57.1 | 50.8 | 6.4 | +13.26 | 7.8 |  | no edge shown yet |
| fd_juice | 31-26 | 54.4 | 49.2 | 5.2 | +0.56 | 1.0 |  | no edge shown yet |
| follow_move+pin_value | 1-3 | 25.0 | 50.8 | -25.8 | -2.2 | -55.0 |  | keep collecting (4/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.3 | 51.7 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_price | 5-1 | 83.3 | 42.7 | 40.6 | +3.88 | 64.6 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 46.3 | 53.7 | +0.77 | 76.9 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 |  | keep collecting (1/40) |

# FIT (in-sample — this is the hypothesis)

## EARLY  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 24-22 | 52.2 | 49.9 | 2.3 | -1.53 | -3.3 | 0.02 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 4-8 | 33.3 | 45.1 | -11.7 | -2.87 | -23.9 | 0.24 | keep collecting (12/40) |
| follow_move | 19-19-1 | 50.0 | 48.0 | 2.0 | -1.51 | -3.9 | -0.25 | keep collecting (38/40) |
| fd_juice | 9-5 | 64.3 | 48.9 | 15.4 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 49.5 | 50.5 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 49.5 | 50.5 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |

## CLOSE  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 53-47 | 53.0 | 50.2 | 2.8 | -2.46 | -2.5 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 5-12 | 29.4 | 42.6 | -13.2 | -6.88 | -40.4 |  | keep collecting (17/40) |
| pin_lead | 1-0 | 100.0 | 52.4 | 47.6 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move | 91-87-10 | 51.1 | 49.5 | 1.6 | -5.97 | -3.2 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| fd_juice | 37-40 | 48.1 | 50.0 | -2.0 | -8.61 | -11.2 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_price | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  | keep collecting (4/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 52.4 | 47.6 | +0.8 | 80.0 |  | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_value | 1-1 | 50.0 | 50.9 | -0.9 | -0.07 | -3.7 |  | keep collecting (2/40) |
| fd_juice+pin_price | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 |  | keep collecting (1/40) |

# Pooled (contaminated — mixes fit and forward)

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 43-36 | 54.4 | 50.1 | 4.3 | +0.7 | 0.9 | 0.14 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 45.5 | -16.9 | -8.04 | -38.3 | 0.3 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-19-1 | 52.5 | 48.1 | 4.4 | +0.28 | 0.7 | -0.31 | no edge shown yet |
| fd_juice | 9-5 | 64.3 | 49.3 | 15.0 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 31.4 | -31.4 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 51.2 | 48.8 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 51.2 | 48.8 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 48.8 | -48.8 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 75-78 | 49.0 | 50.0 | -1.0 | -15.37 | -10.0 |  | no edge shown yet |
| pin_price | 12-24 | 33.3 | 41.5 | -8.1 | -12.28 | -34.1 |  | keep collecting (36/40) |
| pin_lead | 2-1 | 66.7 | 48.7 | 17.9 | +0.71 | 23.6 |  | keep collecting (3/40) |
| follow_move | 187-159-13 | 54.0 | 50.1 | 3.9 | +7.28 | 2.0 |  | no edge shown yet |
| fd_juice | 68-66 | 50.7 | 49.7 | 1.0 | -8.05 | -6.0 |  | no edge shown yet |
| follow_move+pin_price | 5-5 | 50.0 | 38.6 | 11.4 | -0.13 | -1.3 |  | keep collecting (10/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 50.9 | 49.1 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 2-4 | 33.3 | 51.5 | -18.2 | -2.27 | -37.9 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 47.5 | 2.5 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 46.2 | 53.8 | +0.8 | 80.0 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 46.2 | 53.8 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 75-78 | 49.0 | -1.0 | -10.0 |
| pin_value | close | 1h\|spread | 19-27 | 41.3 | -8.9 | -25.7 |
| pin_value | close | 1h\|total | 23-23 | 50.0 | 0.2 | -6.1 |
| pin_value | close | 1h\|tt | 33-28 | 54.1 | 4.1 | -1.2 |
| pin_value | close | pin $20k+ | 13-23 | 36.1 | -14.2 | -35.8 |
| pin_value | close | pin $5-20k | 24-23 | 51.1 | 1.2 | -5.0 |
| pin_value | close | pin <$5k | 38-32 | 54.3 | 4.3 | -0.2 |
| pin_price | close | 1h | 12-24 | 33.3 | -8.1 | -34.1 |
| pin_price | close | 1h\|ml | 3-17 | 15.0 | -20.1 | -69.6 |
| pin_price | close | 1h\|spread | 1-1 | 50.0 | 0.9 | -4.5 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 26.9 | 42.4 |
| pin_price | close | 1h\|tt | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_price | close | pin $20k+ | 3-2 | 60.0 | 14.1 | 10.6 |
| pin_price | close | pin $5-20k | 4-17 | 19.0 | -17.3 | -61.2 |
| pin_price | close | pin <$5k | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_lead | close | 1h | 2-1 | 66.7 | 17.9 | 23.6 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 1-0 | 100.0 | 53.8 | 90.9 |
| pin_lead | close | pin $20k+ | 1-0 | 100.0 | 49.1 | 80.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 2.4 | -4.5 |
| follow_move | close | 1h | 74-64-2 | 53.6 | 3.4 | 2.0 |
| follow_move | close | 1h\|ml | 28-18-2 | 60.9 | 11.7 | 10.6 |
| follow_move | close | 1h\|spread | 13-9 | 59.1 | 9.3 | 15.8 |
| follow_move | close | 1h\|total | 9-11 | 45.0 | -7.7 | -18.4 |
| follow_move | close | 1h\|tt | 24-26 | 48.0 | -2.4 | -4.1 |
| follow_move | close | 2h | 84-57-2 | 59.6 | 9.9 | 12.9 |
| follow_move | close | 2h\|ml | 22-28-2 | 44.0 | -4.5 | -20.8 |
| follow_move | close | 2h\|spread | 13-7 | 65.0 | 15.1 | 25.4 |
| follow_move | close | 2h\|total | 23-8 | 74.2 | 23.6 | 43.2 |
| follow_move | close | 2h\|tt | 26-14 | 65.0 | 14.7 | 26.8 |
| follow_move | close | pin $20k+ | 17-8-1 | 68.0 | 15.2 | 22.0 |
| follow_move | close | pin $5-20k | 31-29-1 | 51.7 | 2.9 | -2.9 |
| follow_move | close | pin <$5k | 26-27 | 49.1 | -1.7 | -2.1 |
| follow_move | close | q4 | 29-38-9 | 43.3 | -7.4 | -18.3 |
| follow_move | close | q4\|ml | 14-21-9 | 40.0 | -10.5 | -25.6 |
| follow_move | close | q4\|spread | 2-5 | 28.6 | -21.6 | -46.7 |
| follow_move | close | q4\|total | 13-12 | 52.0 | 0.9 | 2.4 |
| fd_juice | close | 1h | 23-16 | 59.0 | 9.2 | 9.6 |
| fd_juice | close | 1h\|spread | 4-4 | 50.0 | -0.2 | -7.8 |
| fd_juice | close | 1h\|total | 8-7 | 53.3 | 3.6 | -0.1 |
| fd_juice | close | 1h\|tt | 11-5 | 68.8 | 19.2 | 27.4 |
| fd_juice | close | 2h | 31-33 | 48.4 | -1.3 | -10.3 |
| fd_juice | close | 2h\|spread | 6-9 | 40.0 | -9.8 | -24.9 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.6 | -12.1 |
| fd_juice | close | 2h\|tt | 18-16 | 52.9 | 3.1 | -3.0 |
| fd_juice | close | pin $20k+ | 4-2 | 66.7 | 16.4 | 22.9 |
| fd_juice | close | pin $5-20k | 7-9 | 43.8 | -5.5 | -18.3 |
| fd_juice | close | pin <$5k | 12-5 | 70.6 | 20.5 | 31.2 |
| fd_juice | close | q4 | 14-17 | 45.2 | -4.6 | -16.8 |
| fd_juice | close | q4\|spread | 3-12 | 20.0 | -29.9 | -63.5 |
| fd_juice | close | q4\|total | 11-5 | 68.8 | 19.2 | 27.0 |
| follow_move+pin_price | close | 1h | 5-5 | 50.0 | 11.4 | -1.3 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 49.1 | 80.0 |
| follow_move+pin_value | close | 1h | 2-4 | 33.3 | -18.2 | -37.9 |
| fd_juice+pin_price | close | 1h | 1-1 | 50.0 | 2.5 | -11.5 |
| fd_juice+pin_value | close | 1h | 1-0 | 100.0 | 53.8 | 80.0 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 53.8 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 3-5 | 37.5 | 1.5 | -24.0 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.1 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 1-2 | 33.3 | -17.6 | -40.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.9 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.2 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 1-0 | 100.0 | 53.8 | 80.0 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 53.8 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.8 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -1.2 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.2 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.2 | 76.9 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 49.1 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 1-1 | 50.0 | -0.9 | -10.0 |
| follow_move+pin_price | close | pin $20k+ | 3-0 | 100.0 | 50.3 | 84.3 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -14.7 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.2 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 1-0 | 100.0 | 53.8 | 80.0 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.4 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 53.8 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -1.2 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.2 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.2 | 76.9 |
| pin_value | early | 1h | 43-36 | 54.4 | 4.3 | 0.9 |
| pin_value | early | 1h\|spread | 15-12 | 55.6 | 5.5 | 2.4 |
| pin_value | early | 1h\|total | 14-16 | 46.7 | -3.6 | -11.5 |
| pin_value | early | 1h\|tt | 14-8 | 63.6 | 13.6 | 15.9 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.7 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 40-30 | 57.1 | 7.0 | 5.5 |
| pin_price | early | 1h | 6-15 | 28.6 | -16.9 | -38.3 |
| pin_price | early | 1h\|ml | 2-7 | 22.2 | -17.4 | -46.5 |
| pin_price | early | 1h\|spread | 0-1 | 0.0 | -49.1 | -100.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.8 | 110.0 |
| pin_price | early | 1h\|tt | 3-7 | 30.0 | -20.2 | -39.6 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.3 | 130.6 |
| pin_price | early | pin <$5k | 3-15 | 16.7 | -28.2 | -66.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.8 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.8 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.8 | -100.0 |
| follow_move | early | 1h | 8-10 | 44.4 | -3.8 | -17.7 |
| follow_move | early | 1h\|ml | 4-4 | 50.0 | 4.7 | -15.4 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -1.9 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -16.3 | -32.0 |
| follow_move | early | 2h | 10-5 | 66.7 | 16.8 | 31.2 |
| follow_move | early | 2h\|ml | 5-2 | 71.4 | 18.8 | 44.1 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 28.8 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 1.2 | -5.7 |
| follow_move | early | pin <$5k | 8-9 | 47.1 | -2.2 | -12.9 |
| follow_move | early | q4 | 3-4-1 | 42.9 | -0.9 | -15.0 |
| follow_move | early | q4\|ml | 2-2-1 | 50.0 | 9.3 | -4.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.9 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 3.8 | 2.0 |
| fd_juice | early | 1h | 4-3 | 57.1 | 6.6 | 5.7 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 0-2 | 0.0 | -50.0 | -100.0 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 15.5 | 20.6 |
| fd_juice | early | 2h | 4-2 | 66.7 | 18.3 | 21.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 2-0 | 100.0 | 53.8 | 81.7 |
| fd_juice | early | 2h\|tt | 1-1 | 50.0 | 1.2 | -11.5 |
| fd_juice | early | pin <$5k | 3-3 | 50.0 | -0.5 | -7.2 |
| fd_juice | early | q4 | 1-0 | 100.0 | 53.8 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 53.8 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -31.4 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 48.8 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 48.8 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -48.8 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.8 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -31.4 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.8 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 48.8 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 48.8 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -48.8 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -31.4 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 48.8 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 48.8 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -48.8 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.8 | -100.0 |
