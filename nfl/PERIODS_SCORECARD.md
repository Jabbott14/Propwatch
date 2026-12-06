# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-06 21:03 UTC. 651 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 323 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 47.3% (n=131)
- **total**: default side won 45.0% (n=160)
- **ml**: default side won 65.8% (n=155)
- **tt**: default side won 46.6% (n=191)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 21-19 | 52.5 | 49.9 | 2.6 | -1.03 | -2.6 | 0.15 | no edge shown yet |
| pin_price | 2-7 | 22.2 | 45.8 | -23.6 | -5.17 | -57.5 | 0.39 | keep collecting (9/40) |
| pin_lead | 0-1 | 0.0 | 54.8 | -54.8 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 2-0 | 100.0 | 55.2 | 44.8 | +1.8 | 89.8 | -1.55 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.8 | -54.8 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 29-41 | 41.4 | 49.1 | -7.7 | -18.8 | -26.9 |  | DROP: below break-even |
| pin_price | 7-12 | 36.8 | 41.6 | -4.8 | -5.4 | -28.4 |  | keep collecting (19/40) |
| pin_lead | 1-1 | 50.0 | 46.1 | 3.9 | -0.09 | -4.5 |  | keep collecting (2/40) |
| follow_move | 129-101-4 | 56.1 | 52.0 | 4.1 | +14.94 | 6.4 |  | no edge shown yet |
| fd_juice | 37-36 | 50.7 | 48.3 | 2.4 | -4.78 | -6.5 |  | no edge shown yet |
| follow_move+pin_value | 2-3 | 40.0 | 53.1 | -13.1 | -1.29 | -25.8 |  | keep collecting (5/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 45.2 | 54.8 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_price | 5-1 | 83.3 | 43.2 | 40.1 | +3.88 | 64.6 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 42.4 | 57.6 | +0.77 | 76.9 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.2 | 54.8 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 45-41 | 52.3 | 50.2 | 2.1 | -2.56 | -3.0 | 0.08 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 46.2 | -17.6 | -8.04 | -38.3 | 0.3 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 55.0 | -55.0 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-19-1 | 52.5 | 47.9 | 4.6 | +0.28 | 0.7 | -0.31 | no edge shown yet |
| fd_juice | 9-5 | 64.3 | 49.2 | 15.1 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 34.2 | -34.2 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 53.4 | 46.6 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.4 | 46.6 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 46.6 | -46.6 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.0 | -55.0 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 82-88 | 48.2 | 50.1 | -1.8 | -21.26 | -12.5 |  | no edge shown yet |
| pin_price | 12-24 | 33.3 | 42.5 | -9.2 | -12.28 | -34.1 |  | keep collecting (36/40) |
| pin_lead | 2-1 | 66.7 | 48.3 | 18.3 | +0.71 | 23.6 |  | keep collecting (3/40) |
| follow_move | 220-188-14 | 53.9 | 50.8 | 3.1 | +8.97 | 2.1 |  | no edge shown yet |
| fd_juice | 74-76 | 49.3 | 49.4 | -0.1 | -13.39 | -8.9 |  | no edge shown yet |
| follow_move+pin_price | 5-5 | 50.0 | 39.9 | 10.1 | -0.13 | -1.3 |  | keep collecting (10/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 52.7 | 47.3 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 3-4 | 42.9 | 52.4 | -9.6 | -1.36 | -19.5 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.8 | 4.2 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 45.0 | 55.0 | +0.8 | 80.0 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.0 | 55.0 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 82-88 | 48.2 | -1.8 | -12.5 |
| pin_value | close | 1h\|spread | 23-30 | 43.4 | -7.2 | -23.1 |
| pin_value | close | 1h\|total | 23-25 | 47.9 | -1.9 | -10.0 |
| pin_value | close | 1h\|tt | 36-33 | 52.2 | 2.3 | -6.0 |
| pin_value | close | pin $20k+ | 17-27 | 38.6 | -12.1 | -32.6 |
| pin_value | close | pin $5-20k | 24-24 | 50.0 | 0.2 | -7.0 |
| pin_value | close | pin <$5k | 41-37 | 52.6 | 2.7 | -4.6 |
| pin_price | close | 1h | 12-24 | 33.3 | -9.2 | -34.1 |
| pin_price | close | 1h\|ml | 3-17 | 15.0 | -22.4 | -69.6 |
| pin_price | close | 1h\|spread | 1-1 | 50.0 | 2.7 | -4.5 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.5 | 42.4 |
| pin_price | close | 1h\|tt | 5-5 | 50.0 | -0.0 | 0.4 |
| pin_price | close | pin $20k+ | 3-2 | 60.0 | 14.2 | 10.6 |
| pin_price | close | pin $5-20k | 4-17 | 19.0 | -19.2 | -61.2 |
| pin_price | close | pin <$5k | 5-5 | 50.0 | -0.0 | 0.4 |
| pin_lead | close | 1h | 2-1 | 66.7 | 18.3 | 23.6 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.0 | 90.9 |
| pin_lead | close | pin $20k+ | 1-0 | 100.0 | 47.3 | 80.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 3.8 | -4.5 |
| follow_move | close | 1h | 88-72-3 | 55.0 | 3.9 | 5.6 |
| follow_move | close | 1h\|ml | 31-20-3 | 60.8 | 9.9 | 9.4 |
| follow_move | close | 1h\|spread | 16-12 | 57.1 | 7.7 | 16.2 |
| follow_move | close | 1h\|total | 13-11 | 54.2 | 0.8 | -0.7 |
| follow_move | close | 1h\|tt | 28-29 | 49.1 | -2.0 | -0.5 |
| follow_move | close | 2h | 97-71-2 | 57.7 | 7.4 | 8.9 |
| follow_move | close | 2h\|ml | 23-33-2 | 41.1 | -8.9 | -26.3 |
| follow_move | close | 2h\|spread | 15-10 | 60.0 | 10.3 | 11.8 |
| follow_move | close | 2h\|total | 26-9 | 74.3 | 23.6 | 43.6 |
| follow_move | close | 2h\|tt | 33-19 | 63.5 | 12.7 | 23.4 |
| follow_move | close | pin $20k+ | 23-13-1 | 63.9 | 11.3 | 19.1 |
| follow_move | close | pin $5-20k | 35-29-2 | 54.7 | 4.7 | 2.2 |
| follow_move | close | pin <$5k | 30-30 | 50.0 | -1.5 | 1.1 |
| follow_move | close | q4 | 35-45-9 | 43.8 | -7.4 | -17.2 |
| follow_move | close | q4\|ml | 15-27-9 | 35.7 | -15.8 | -32.5 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.4 | -34.8 |
| follow_move | close | q4\|total | 17-12 | 58.6 | 7.4 | 15.2 |
| fd_juice | close | 1h | 27-19 | 58.7 | 9.4 | 8.5 |
| fd_juice | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 3.6 |
| fd_juice | close | 1h\|total | 9-8 | 52.9 | 3.8 | -0.7 |
| fd_juice | close | 1h\|tt | 13-7 | 65.0 | 16.0 | 18.5 |
| fd_juice | close | 2h | 32-35 | 47.8 | -1.7 | -11.8 |
| fd_juice | close | 2h\|spread | 6-11 | 35.3 | -13.9 | -33.7 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.3 | -12.1 |
| fd_juice | close | 2h\|tt | 19-16 | 54.3 | 4.6 | -0.9 |
| fd_juice | close | pin $20k+ | 5-2 | 71.4 | 21.0 | 33.2 |
| fd_juice | close | pin $5-20k | 8-10 | 44.4 | -4.0 | -16.8 |
| fd_juice | close | pin <$5k | 14-7 | 66.7 | 17.0 | 21.9 |
| fd_juice | close | q4 | 15-22 | 40.5 | -8.9 | -25.5 |
| fd_juice | close | q4\|spread | 4-16 | 20.0 | -29.7 | -63.7 |
| fd_juice | close | q4\|total | 11-6 | 64.7 | 15.6 | 19.5 |
| follow_move+pin_price | close | 1h | 5-5 | 50.0 | 10.1 | -1.3 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 47.3 | 80.0 |
| follow_move+pin_value | close | 1h | 3-4 | 42.9 | -9.6 | -19.5 |
| fd_juice+pin_price | close | 1h | 1-1 | 50.0 | 4.2 | -11.5 |
| fd_juice+pin_value | close | 1h | 1-0 | 100.0 | 55.0 | 80.0 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 55.0 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 3-5 | 37.5 | -0.6 | -24.0 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 47.3 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 2-2 | 50.0 | -1.3 | -7.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 52.7 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -45.0 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 1-0 | 100.0 | 55.0 | 80.0 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.0 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -55.0 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.4 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 53.4 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-0 | 100.0 | 53.4 | 76.9 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 47.3 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 2-1 | 66.7 | 15.8 | 23.6 |
| follow_move+pin_price | close | pin $20k+ | 3-0 | 100.0 | 50.9 | 84.3 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -17.5 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -45.0 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 1-0 | 100.0 | 55.0 | 80.0 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -53.8 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 55.0 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.4 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.4 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.4 | 76.9 |
| pin_value | early | 1h | 45-41 | 52.3 | 2.1 | -3.0 |
| pin_value | early | 1h\|spread | 16-15 | 51.6 | 1.4 | -4.9 |
| pin_value | early | 1h\|total | 15-16 | 48.4 | -2.1 | -8.2 |
| pin_value | early | 1h\|tt | 14-10 | 58.3 | 8.6 | 6.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.1 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 42-35 | 54.5 | 4.3 | 0.7 |
| pin_price | early | 1h | 6-15 | 28.6 | -17.6 | -38.3 |
| pin_price | early | 1h\|ml | 2-7 | 22.2 | -19.0 | -46.5 |
| pin_price | early | 1h\|spread | 0-1 | 0.0 | -47.3 | -100.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 55.0 | 110.0 |
| pin_price | early | 1h\|tt | 3-7 | 30.0 | -20.7 | -39.6 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.7 | 130.6 |
| pin_price | early | pin <$5k | 3-15 | 16.7 | -29.2 | -66.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -55.0 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -55.0 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -55.0 | -100.0 |
| follow_move | early | 1h | 8-10 | 44.4 | -4.0 | -17.7 |
| follow_move | early | 1h\|ml | 4-4 | 50.0 | 4.0 | -15.4 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -2.5 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -15.5 | -32.0 |
| follow_move | early | 2h | 10-5 | 66.7 | 17.9 | 31.2 |
| follow_move | early | 2h\|ml | 5-2 | 71.4 | 19.2 | 44.1 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 30.0 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 3.4 | -5.7 |
| follow_move | early | pin <$5k | 8-9 | 47.1 | -2.2 | -12.9 |
| follow_move | early | q4 | 3-4-1 | 42.9 | -1.6 | -15.0 |
| follow_move | early | q4\|ml | 2-2-1 | 50.0 | 7.9 | -4.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -52.7 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 5.0 | 2.0 |
| fd_juice | early | 1h | 4-3 | 57.1 | 5.7 | 5.7 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 0-2 | 0.0 | -50.0 | -100.0 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 13.3 | 20.6 |
| fd_juice | early | 2h | 4-2 | 66.7 | 19.5 | 21.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 2-0 | 100.0 | 55.0 | 81.7 |
| fd_juice | early | 2h\|tt | 1-1 | 50.0 | 3.4 | -11.5 |
| fd_juice | early | pin <$5k | 3-3 | 50.0 | -1.3 | -7.2 |
| fd_juice | early | q4 | 1-0 | 100.0 | 55.0 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 55.0 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -34.2 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 46.6 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -46.6 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -55.0 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -34.2 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -55.0 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 46.6 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.6 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -34.2 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 46.6 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -46.6 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -55.0 | -100.0 |
