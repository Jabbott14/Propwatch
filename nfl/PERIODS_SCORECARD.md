# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-03 22:12 UTC. 632 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 304 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 48.8% (n=125)
- **total**: default side won 44.9% (n=158)
- **ml**: default side won 66.9% (n=151)
- **tt**: default side won 48.4% (n=184)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 20-18 | 52.6 | 50.0 | 2.7 | -0.94 | -2.5 | 0.05 | keep collecting (38/40) |
| pin_price | 2-7 | 22.2 | 45.7 | -23.5 | -5.17 | -57.5 | 0.39 | keep collecting (9/40) |
| pin_lead | 0-1 | 0.0 | 54.9 | -54.9 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 2-0 | 100.0 | 56.1 | 43.9 | +1.8 | 89.8 | -1.55 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.9 | -54.9 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 26-41 | 38.8 | 49.1 | -10.3 | -19.54 | -29.2 |  | DROP: below break-even |
| pin_price | 7-12 | 36.8 | 41.2 | -4.4 | -5.4 | -28.4 |  | keep collecting (19/40) |
| pin_lead | 1-1 | 50.0 | 47.5 | 2.5 | -0.09 | -4.5 |  | keep collecting (2/40) |
| follow_move | 124-91-4 | 57.7 | 51.8 | 5.8 | +18.97 | 8.7 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 35-34 | 50.7 | 48.8 | 1.9 | -4.19 | -6.1 |  | no edge shown yet |
| follow_move+pin_value | 2-3 | 40.0 | 51.8 | -11.8 | -1.29 | -25.8 |  | keep collecting (5/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 45.1 | 54.9 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_price | 5-1 | 83.3 | 43.6 | 39.7 | +3.88 | 64.6 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 45.9 | 54.1 | +0.77 | 76.9 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.1 | 54.9 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 44-40 | 52.4 | 50.1 | 2.3 | -2.47 | -2.9 | 0.04 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 45.8 | -17.3 | -8.04 | -38.3 | 0.3 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-19-1 | 52.5 | 48.0 | 4.5 | +0.28 | 0.7 | -0.31 | no edge shown yet |
| fd_juice | 9-5 | 64.3 | 49.0 | 15.3 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 33.1 | -33.1 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 51.6 | 48.4 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 51.6 | 48.4 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 48.4 | -48.4 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 79-88 | 47.3 | 50.0 | -2.7 | -22.0 | -13.2 |  | no edge shown yet |
| pin_price | 12-24 | 33.3 | 42.1 | -8.8 | -12.28 | -34.1 |  | keep collecting (36/40) |
| pin_lead | 2-1 | 66.7 | 48.3 | 18.4 | +0.71 | 23.6 |  | keep collecting (3/40) |
| follow_move | 215-178-14 | 54.7 | 50.7 | 4.0 | +13.0 | 3.2 |  | no edge shown yet |
| fd_juice | 72-74 | 49.3 | 49.5 | -0.2 | -12.8 | -8.8 |  | no edge shown yet |
| follow_move+pin_price | 5-5 | 50.0 | 39.6 | 10.4 | -0.13 | -1.3 |  | keep collecting (10/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 51.2 | 48.8 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 3-4 | 42.9 | 51.5 | -8.7 | -1.36 | -19.5 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 46.7 | 3.3 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 44.9 | 55.1 | +0.8 | 80.0 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.9 | 55.1 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 79-88 | 47.3 | -2.7 | -13.2 |
| pin_value | close | 1h\|spread | 21-30 | 41.2 | -9.1 | -25.5 |
| pin_value | close | 1h\|total | 23-25 | 47.9 | -1.9 | -10.0 |
| pin_value | close | 1h\|tt | 35-33 | 51.5 | 1.6 | -6.1 |
| pin_value | close | pin $20k+ | 15-27 | 35.7 | -14.8 | -35.9 |
| pin_value | close | pin $5-20k | 24-24 | 50.0 | 0.3 | -7.0 |
| pin_value | close | pin <$5k | 40-37 | 51.9 | 2.1 | -4.7 |
| pin_price | close | 1h | 12-24 | 33.3 | -8.8 | -34.1 |
| pin_price | close | 1h\|ml | 3-17 | 15.0 | -21.5 | -69.6 |
| pin_price | close | 1h\|spread | 1-1 | 50.0 | 1.2 | -4.5 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.5 | 42.4 |
| pin_price | close | 1h\|tt | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_price | close | pin $20k+ | 3-2 | 60.0 | 13.9 | 10.6 |
| pin_price | close | pin $5-20k | 4-17 | 19.0 | -18.4 | -61.2 |
| pin_price | close | pin <$5k | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_lead | close | 1h | 2-1 | 66.7 | 18.4 | 23.6 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.1 | 90.9 |
| pin_lead | close | pin $20k+ | 1-0 | 100.0 | 48.8 | 80.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 3.1 | -4.5 |
| follow_move | close | 1h | 87-68-3 | 56.1 | 5.3 | 6.5 |
| follow_move | close | 1h\|ml | 31-19-3 | 62.0 | 11.3 | 11.4 |
| follow_move | close | 1h\|spread | 16-10 | 61.5 | 11.8 | 21.3 |
| follow_move | close | 1h\|total | 12-11 | 52.2 | -1.1 | -4.6 |
| follow_move | close | 1h\|tt | 28-28 | 50.0 | -0.6 | -0.5 |
| follow_move | close | 2h | 94-67-2 | 58.4 | 8.2 | 10.4 |
| follow_move | close | 2h\|ml | 23-32-2 | 41.8 | -7.9 | -25.0 |
| follow_move | close | 2h\|spread | 14-9 | 60.9 | 11.0 | 17.2 |
| follow_move | close | 2h\|total | 26-9 | 74.3 | 23.6 | 43.6 |
| follow_move | close | 2h\|tt | 31-17 | 64.6 | 14.2 | 25.0 |
| follow_move | close | pin $20k+ | 23-10-1 | 69.7 | 16.9 | 26.6 |
| follow_move | close | pin $5-20k | 34-29-2 | 54.0 | 4.2 | 0.8 |
| follow_move | close | pin <$5k | 30-29 | 50.8 | -0.1 | 1.1 |
| follow_move | close | q4 | 34-43-9 | 44.2 | -7.2 | -16.5 |
| follow_move | close | q4\|ml | 15-25-9 | 37.5 | -14.2 | -29.7 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.5 | -34.8 |
| follow_move | close | q4\|total | 16-12 | 57.1 | 5.7 | 12.4 |
| fd_juice | close | 1h | 26-18 | 59.1 | 9.6 | 9.7 |
| fd_juice | close | 1h\|spread | 5-4 | 55.6 | 5.4 | 3.6 |
| fd_juice | close | 1h\|total | 9-8 | 52.9 | 3.8 | -0.7 |
| fd_juice | close | 1h\|tt | 12-6 | 66.7 | 17.2 | 22.6 |
| fd_juice | close | 2h | 32-35 | 47.8 | -1.8 | -11.8 |
| fd_juice | close | 2h\|spread | 6-11 | 35.3 | -14.4 | -33.7 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.3 | -12.1 |
| fd_juice | close | 2h\|tt | 19-16 | 54.3 | 4.4 | -0.9 |
| fd_juice | close | pin $20k+ | 5-2 | 71.4 | 21.3 | 33.2 |
| fd_juice | close | pin $5-20k | 8-10 | 44.4 | -4.1 | -16.8 |
| fd_juice | close | pin <$5k | 13-6 | 68.4 | 18.3 | 26.2 |
| fd_juice | close | q4 | 14-21 | 40.0 | -9.5 | -26.3 |
| fd_juice | close | q4\|spread | 3-15 | 16.7 | -33.2 | -69.6 |
| fd_juice | close | q4\|total | 11-6 | 64.7 | 15.6 | 19.5 |
| follow_move+pin_price | close | 1h | 5-5 | 50.0 | 10.4 | -1.3 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 48.8 | 80.0 |
| follow_move+pin_value | close | 1h | 3-4 | 42.9 | -8.7 | -19.5 |
| fd_juice+pin_price | close | 1h | 1-1 | 50.0 | 3.3 | -11.5 |
| fd_juice+pin_value | close | 1h | 1-0 | 100.0 | 55.1 | 80.0 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 55.1 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 3-5 | 37.5 | 0.2 | -24.0 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 48.8 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 2-2 | 50.0 | -0.6 | -7.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.2 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -44.9 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 1-0 | 100.0 | 55.1 | 80.0 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.1 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -55.1 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -1.6 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.6 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.6 | 76.9 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 48.8 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 2-1 | 66.7 | 16.3 | 23.6 |
| follow_move+pin_price | close | pin $20k+ | 3-0 | 100.0 | 50.4 | 84.3 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -16.4 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -44.9 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 1-0 | 100.0 | 55.1 | 80.0 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -53.1 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 55.1 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -1.6 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.6 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.6 | 76.9 |
| pin_value | early | 1h | 44-40 | 52.4 | 2.3 | -2.9 |
| pin_value | early | 1h\|spread | 16-14 | 53.3 | 3.3 | -1.7 |
| pin_value | early | 1h\|total | 14-16 | 46.7 | -3.7 | -11.5 |
| pin_value | early | 1h\|tt | 14-10 | 58.3 | 8.5 | 6.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.6 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 41-34 | 54.7 | 4.5 | 0.9 |
| pin_price | early | 1h | 6-15 | 28.6 | -17.3 | -38.3 |
| pin_price | early | 1h\|ml | 2-7 | 22.2 | -18.4 | -46.5 |
| pin_price | early | 1h\|spread | 0-1 | 0.0 | -48.8 | -100.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 55.1 | 110.0 |
| pin_price | early | 1h\|tt | 3-7 | 30.0 | -20.3 | -39.6 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.7 | 130.6 |
| pin_price | early | pin <$5k | 3-15 | 16.7 | -28.8 | -66.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -55.1 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -55.1 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -55.1 | -100.0 |
| follow_move | early | 1h | 8-10 | 44.4 | -4.1 | -17.7 |
| follow_move | early | 1h\|ml | 4-4 | 50.0 | 4.2 | -15.4 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -2.5 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -16.1 | -32.0 |
| follow_move | early | 2h | 10-5 | 66.7 | 17.3 | 31.2 |
| follow_move | early | 2h\|ml | 5-2 | 71.4 | 19.0 | 44.1 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 30.1 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 1.6 | -5.7 |
| follow_move | early | pin <$5k | 8-9 | 47.1 | -2.4 | -12.9 |
| follow_move | early | q4 | 3-4-1 | 42.9 | -1.0 | -15.0 |
| follow_move | early | q4\|ml | 2-2-1 | 50.0 | 8.4 | -4.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.2 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 5.1 | 2.0 |
| fd_juice | early | 1h | 4-3 | 57.1 | 6.4 | 5.7 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 0-2 | 0.0 | -50.0 | -100.0 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 15.0 | 20.6 |
| fd_juice | early | 2h | 4-2 | 66.7 | 18.9 | 21.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 2-0 | 100.0 | 55.1 | 81.7 |
| fd_juice | early | 2h\|tt | 1-1 | 50.0 | 1.6 | -11.5 |
| fd_juice | early | pin <$5k | 3-3 | 50.0 | -0.6 | -7.2 |
| fd_juice | early | q4 | 1-0 | 100.0 | 55.1 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 55.1 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -33.1 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 48.4 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 48.4 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -48.4 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -55.1 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -33.1 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -55.1 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 48.4 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 48.4 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -48.4 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -33.1 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 48.4 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 48.4 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -48.4 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -55.1 | -100.0 |
