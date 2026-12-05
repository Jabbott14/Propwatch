# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-05 18:24 UTC. 643 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 315 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 47.7% (n=128)
- **total**: default side won 44.7% (n=159)
- **ml**: default side won 65.6% (n=154)
- **tt**: default side won 47.3% (n=188)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 21-19 | 52.5 | 50.1 | 2.4 | -1.03 | -2.6 | 0.15 | no edge shown yet |
| pin_price | 2-7 | 22.2 | 46.0 | -23.8 | -5.17 | -57.5 | 0.39 | keep collecting (9/40) |
| pin_lead | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 2-0 | 100.0 | 54.6 | 45.4 | +1.8 | 89.8 | -1.55 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 27-41 | 39.7 | 49.0 | -9.3 | -18.8 | -27.6 |  | DROP: below break-even |
| pin_price | 7-12 | 36.8 | 42.0 | -5.1 | -5.4 | -28.4 |  | keep collecting (19/40) |
| pin_lead | 1-1 | 50.0 | 46.1 | 3.9 | -0.09 | -4.5 |  | keep collecting (2/40) |
| follow_move | 126-97-4 | 56.5 | 52.1 | 4.4 | +15.02 | 6.6 |  | no edge shown yet |
| fd_juice | 36-36 | 50.0 | 48.3 | 1.7 | -5.56 | -7.7 |  | no edge shown yet |
| follow_move+pin_value | 2-3 | 40.0 | 52.8 | -12.8 | -1.29 | -25.8 |  | keep collecting (5/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 44.4 | 55.6 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_price | 5-1 | 83.3 | 43.7 | 39.6 | +3.88 | 64.6 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 43.8 | 56.2 | +0.77 | 76.9 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.4 | 55.6 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_lead | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-19-1 | 52.5 | 48.0 | 4.5 | +0.28 | 0.7 | -0.31 | no edge shown yet |
| fd_juice | 9-5 | 64.3 | 49.0 | 15.2 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 34.4 | -34.4 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 52.7 | 47.3 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 52.7 | 47.3 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 47.3 | -47.3 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 80-88 | 47.6 | 50.0 | -2.4 | -21.26 | -12.7 |  | no edge shown yet |
| pin_price | 12-24 | 33.3 | 42.6 | -9.3 | -12.28 | -34.1 |  | keep collecting (36/40) |
| pin_lead | 2-1 | 66.7 | 48.2 | 18.4 | +0.71 | 23.6 |  | keep collecting (3/40) |
| follow_move | 217-184-14 | 54.1 | 50.8 | 3.3 | +9.04 | 2.2 |  | no edge shown yet |
| fd_juice | 73-76 | 49.0 | 49.4 | -0.4 | -14.17 | -9.5 |  | no edge shown yet |
| follow_move+pin_price | 5-5 | 50.0 | 40.1 | 9.9 | -0.13 | -1.3 |  | keep collecting (10/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 52.3 | 47.7 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 3-4 | 42.9 | 52.2 | -9.3 | -1.36 | -19.5 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 46.0 | 4.0 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 44.7 | 55.3 | +0.8 | 80.0 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.7 | 55.3 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 80-88 | 47.6 | -2.4 | -12.7 |
| pin_value | close | 1h\|spread | 22-30 | 42.3 | -8.2 | -23.6 |
| pin_value | close | 1h\|total | 23-25 | 47.9 | -1.9 | -10.0 |
| pin_value | close | 1h\|tt | 35-33 | 51.5 | 1.6 | -6.1 |
| pin_value | close | pin $20k+ | 16-27 | 37.2 | -13.5 | -33.3 |
| pin_value | close | pin $5-20k | 24-24 | 50.0 | 0.2 | -7.0 |
| pin_value | close | pin <$5k | 40-37 | 51.9 | 2.1 | -4.7 |
| pin_price | close | 1h | 12-24 | 33.3 | -9.3 | -34.1 |
| pin_price | close | 1h\|ml | 3-17 | 15.0 | -22.5 | -69.6 |
| pin_price | close | 1h\|spread | 1-1 | 50.0 | 2.3 | -4.5 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.7 | 42.4 |
| pin_price | close | 1h\|tt | 5-5 | 50.0 | -0.0 | 0.4 |
| pin_price | close | pin $20k+ | 3-2 | 60.0 | 14.1 | 10.6 |
| pin_price | close | pin $5-20k | 4-17 | 19.0 | -19.3 | -61.2 |
| pin_price | close | pin <$5k | 5-5 | 50.0 | -0.0 | 0.4 |
| pin_lead | close | 1h | 2-1 | 66.7 | 18.4 | 23.6 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.3 | 90.9 |
| pin_lead | close | pin $20k+ | 1-0 | 100.0 | 47.7 | 80.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 3.8 | -4.5 |
| follow_move | close | 1h | 88-70-3 | 55.7 | 4.6 | 5.7 |
| follow_move | close | 1h\|ml | 31-20-3 | 60.8 | 9.9 | 9.4 |
| follow_move | close | 1h\|spread | 16-11 | 59.3 | 9.9 | 16.8 |
| follow_move | close | 1h\|total | 13-11 | 54.2 | 0.6 | -0.7 |
| follow_move | close | 1h\|tt | 28-28 | 50.0 | -0.9 | -0.5 |
| follow_move | close | 2h | 95-70-2 | 57.6 | 7.3 | 9.1 |
| follow_move | close | 2h\|ml | 23-33-2 | 41.1 | -8.9 | -26.3 |
| follow_move | close | 2h\|spread | 14-10 | 58.3 | 8.7 | 12.3 |
| follow_move | close | 2h\|total | 26-9 | 74.3 | 23.5 | 43.6 |
| follow_move | close | 2h\|tt | 32-18 | 64.0 | 13.4 | 24.3 |
| follow_move | close | pin $20k+ | 23-12-1 | 65.7 | 13.1 | 19.6 |
| follow_move | close | pin $5-20k | 35-29-2 | 54.7 | 4.7 | 2.2 |
| follow_move | close | pin <$5k | 30-29 | 50.8 | -0.5 | 1.1 |
| follow_move | close | q4 | 34-44-9 | 43.6 | -7.9 | -17.5 |
| follow_move | close | q4\|ml | 15-26-9 | 36.6 | -15.3 | -31.1 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.4 | -34.8 |
| follow_move | close | q4\|total | 16-12 | 57.1 | 5.6 | 12.4 |
| fd_juice | close | 1h | 27-19 | 58.7 | 9.3 | 8.5 |
| fd_juice | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 3.6 |
| fd_juice | close | 1h\|total | 9-8 | 52.9 | 3.9 | -0.7 |
| fd_juice | close | 1h\|tt | 13-7 | 65.0 | 15.8 | 18.5 |
| fd_juice | close | 2h | 32-35 | 47.8 | -1.7 | -11.8 |
| fd_juice | close | 2h\|spread | 6-11 | 35.3 | -14.0 | -33.7 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.3 | -12.1 |
| fd_juice | close | 2h\|tt | 19-16 | 54.3 | 4.5 | -0.9 |
| fd_juice | close | pin $20k+ | 5-2 | 71.4 | 21.1 | 33.2 |
| fd_juice | close | pin $5-20k | 8-10 | 44.4 | -3.9 | -16.8 |
| fd_juice | close | pin <$5k | 14-7 | 66.7 | 16.8 | 21.9 |
| fd_juice | close | q4 | 14-22 | 38.9 | -10.5 | -28.4 |
| fd_juice | close | q4\|spread | 3-16 | 15.8 | -33.8 | -71.2 |
| fd_juice | close | q4\|total | 11-6 | 64.7 | 15.6 | 19.5 |
| follow_move+pin_price | close | 1h | 5-5 | 50.0 | 9.9 | -1.3 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 47.7 | 80.0 |
| follow_move+pin_value | close | 1h | 3-4 | 42.9 | -9.3 | -19.5 |
| fd_juice+pin_price | close | 1h | 1-1 | 50.0 | 4.0 | -11.5 |
| fd_juice+pin_value | close | 1h | 1-0 | 100.0 | 55.3 | 80.0 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 55.3 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 3-5 | 37.5 | -0.8 | -24.0 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 47.7 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 2-2 | 50.0 | -1.2 | -7.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 52.3 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -44.7 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 1-0 | 100.0 | 55.3 | 80.0 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.3 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -55.3 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -2.7 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 52.7 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-0 | 100.0 | 52.7 | 76.9 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 47.7 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 2-1 | 66.7 | 15.9 | 23.6 |
| follow_move+pin_price | close | pin $20k+ | 3-0 | 100.0 | 50.8 | 84.3 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -17.7 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -44.7 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 1-0 | 100.0 | 55.3 | 80.0 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -53.8 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 55.3 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -2.7 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 52.7 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-0 | 100.0 | 52.7 | 76.9 |
| pin_value | early | 1h | 45-41 | 52.3 | 2.1 | -3.0 |
| pin_value | early | 1h\|spread | 16-15 | 51.6 | 1.4 | -4.9 |
| pin_value | early | 1h\|total | 15-16 | 48.4 | -2.1 | -8.2 |
| pin_value | early | 1h\|tt | 14-10 | 58.3 | 8.6 | 6.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.2 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 42-35 | 54.5 | 4.3 | 0.7 |
| pin_price | early | 1h | 6-15 | 28.6 | -17.6 | -38.3 |
| pin_price | early | 1h\|ml | 2-7 | 22.2 | -19.1 | -46.5 |
| pin_price | early | 1h\|spread | 0-1 | 0.0 | -47.7 | -100.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 55.3 | 110.0 |
| pin_price | early | 1h\|tt | 3-7 | 30.0 | -20.5 | -39.6 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.8 | 130.6 |
| pin_price | early | pin <$5k | 3-15 | 16.7 | -29.2 | -66.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -55.3 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -55.3 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -55.3 | -100.0 |
| follow_move | early | 1h | 8-10 | 44.4 | -4.1 | -17.7 |
| follow_move | early | 1h\|ml | 4-4 | 50.0 | 3.9 | -15.4 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -2.7 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -15.8 | -32.0 |
| follow_move | early | 2h | 10-5 | 66.7 | 17.8 | 31.2 |
| follow_move | early | 2h\|ml | 5-2 | 71.4 | 19.2 | 44.1 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 30.3 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 2.7 | -5.7 |
| follow_move | early | pin <$5k | 8-9 | 47.1 | -2.3 | -12.9 |
| follow_move | early | q4 | 3-4-1 | 42.9 | -1.5 | -15.0 |
| follow_move | early | q4\|ml | 2-2-1 | 50.0 | 7.8 | -4.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -52.3 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 5.3 | 2.0 |
| fd_juice | early | 1h | 4-3 | 57.1 | 6.0 | 5.7 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 0-2 | 0.0 | -50.0 | -100.0 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 14.0 | 20.6 |
| fd_juice | early | 2h | 4-2 | 66.7 | 19.3 | 21.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 2-0 | 100.0 | 55.3 | 81.7 |
| fd_juice | early | 2h\|tt | 1-1 | 50.0 | 2.7 | -11.5 |
| fd_juice | early | pin <$5k | 3-3 | 50.0 | -0.9 | -7.2 |
| fd_juice | early | q4 | 1-0 | 100.0 | 55.3 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 55.3 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -34.4 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 47.3 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.3 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -47.3 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -55.3 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -34.4 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -55.3 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 47.3 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.3 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.3 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -34.4 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 47.3 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.3 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -47.3 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -55.3 | -100.0 |
