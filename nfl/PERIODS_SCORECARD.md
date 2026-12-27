# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-27 14:06 UTC. 1162 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 834 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.1% (n=234)
- **total**: default side won 47.0% (n=283)
- **ml**: default side won 62.4% (n=279)
- **tt**: default side won 48.1% (n=339)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 59-58 | 50.4 | 49.7 | 0.7 | -8.07 | -6.9 | 0.17 | no edge shown yet |
| pin_price | 15-23 | 39.5 | 44.2 | -4.7 | -2.5 | -6.6 | -0.21 | keep collecting (38/40) |
| pin_lead | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 26-15-5 | 63.4 | 51.6 | 11.8 | +6.96 | 15.1 | -0.77 | no edge shown yet |
| fd_juice | 8-10 | 44.4 | 50.7 | -6.3 | -2.91 | -16.2 | 0.67 | keep collecting (18/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-3 | 0.0 | 43.7 | -43.7 | -3.0 | -100.0 | -2.0 | keep collecting (3/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 49.9 | -49.9 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 1-1 | 50.0 | 51.2 | -1.2 | -0.09 | -4.5 | -1.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-95 | 46.0 | 49.6 | -3.6 | -25.24 | -14.3 |  | DROP: below break-even |
| pin_price | 19-33 | 36.5 | 43.8 | -7.3 | -8.7 | -16.7 |  | no edge shown yet |
| pin_lead | 8-7 | 53.3 | 50.0 | 3.4 | +0.47 | 3.1 |  | keep collecting (15/40) |
| follow_move | 311-257-17 | 54.8 | 50.3 | 4.5 | +28.08 | 4.8 |  | no edge shown yet |
| fd_juice | 104-100 | 51.0 | 49.7 | 1.2 | -13.07 | -6.4 |  | no edge shown yet |
| follow_move+pin_value | 3-5 | 37.5 | 50.5 | -13.0 | -2.42 | -30.3 |  | keep collecting (8/40) |
| fd_juice+pin_value | 5-1 | 83.3 | 48.6 | 34.7 | +3.43 | 57.2 |  | keep collecting (6/40) |
| follow_move+pin_price | 8-8 | 50.0 | 44.0 | 6.0 | +1.72 | 10.7 |  | keep collecting (16/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 47.1 | -13.8 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.3 | -0.3 | -0.27 | -4.5 |  | keep collecting (6/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 50.7 | 16.0 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_value | 83-80 | 50.9 | 49.9 | 1.0 | -9.59 | -5.9 | 0.13 | no edge shown yet |
| pin_price | 19-31 | 38.0 | 44.6 | -6.6 | -5.37 | -10.7 | -0.1 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 45-34-6 | 57.0 | 50.1 | 6.9 | +5.44 | 6.4 | -0.53 | no edge shown yet |
| fd_juice | 17-15 | 53.1 | 50.4 | 2.7 | -0.22 | -0.7 | 0.5 | keep collecting (32/40) |
| follow_move+pin_price | 0-5 | 0.0 | 40.5 | -40.5 | -5.0 | -100.0 | -1.34 | keep collecting (5/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.3 | -25.3 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 51.9 | 48.1 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | -0.33 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 134-142 | 48.6 | 49.9 | -1.4 | -27.7 | -10.0 |  | DROP: below break-even |
| pin_price | 24-45 | 34.8 | 43.6 | -8.8 | -15.57 | -22.6 |  | no edge shown yet |
| pin_lead | 9-7 | 56.2 | 50.0 | 6.2 | +1.27 | 7.9 |  | keep collecting (16/40) |
| follow_move | 402-344-27 | 53.9 | 50.1 | 3.8 | +22.1 | 2.9 |  | no edge shown yet |
| fd_juice | 141-140 | 50.2 | 49.8 | 0.3 | -21.68 | -7.7 |  | no edge shown yet |
| follow_move+pin_price | 8-12 | 40.0 | 42.3 | -2.3 | -2.28 | -11.4 |  | keep collecting (20/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 51.0 | 24.0 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 4-6 | 40.0 | 50.6 | -10.6 | -2.5 | -24.9 |  | keep collecting (10/40) |
| fd_juice+pin_price | 1-3 | 25.0 | 47.8 | -22.8 | -2.23 | -55.8 |  | keep collecting (4/40) |
| fd_juice+pin_value | 5-1 | 83.3 | 48.7 | 34.6 | +3.43 | 57.2 |  | keep collecting (6/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.4 | -0.4 | -0.27 | -4.5 |  | keep collecting (6/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 134-142 | 48.6 | -1.4 | -10.0 |
| pin_value | close | 1h\|spread | 35-49 | 41.7 | -8.5 | -22.2 |
| pin_value | close | 1h\|total | 41-39 | 51.2 | 1.3 | -4.8 |
| pin_value | close | 1h\|tt | 58-54 | 51.8 | 2.1 | -4.7 |
| pin_value | close | pin $20k+ | 28-43 | 39.4 | -10.8 | -26.2 |
| pin_value | close | pin $5-20k | 47-46 | 50.5 | 0.7 | -5.7 |
| pin_value | close | pin <$5k | 59-53 | 52.7 | 2.9 | -3.4 |
| pin_price | close | 1h | 24-45 | 34.8 | -8.8 | -22.6 |
| pin_price | close | 1h\|ml | 8-32 | 20.0 | -19.5 | -44.8 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.5 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.6 | 52.1 |
| pin_price | close | 1h\|tt | 9-10 | 47.4 | -1.9 | -6.0 |
| pin_price | close | pin $20k+ | 7-7 | 50.0 | 6.4 | 26.6 |
| pin_price | close | pin $5-20k | 9-30 | 23.1 | -18.2 | -48.9 |
| pin_price | close | pin <$5k | 8-8 | 50.0 | 0.7 | -1.4 |
| pin_lead | close | 1h | 9-7 | 56.2 | 6.2 | 7.9 |
| pin_lead | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -21.5 |
| pin_lead | close | 1h\|total | 6-4 | 60.0 | 10.0 | 25.6 |
| pin_lead | close | pin $20k+ | 4-3 | 57.1 | 6.7 | 7.7 |
| pin_lead | close | pin $5-20k | 5-4 | 55.6 | 5.9 | 8.1 |
| follow_move | close | 1h | 150-141-5 | 51.5 | 1.0 | -2.5 |
| follow_move | close | 1h\|ml | 51-41-5 | 55.4 | 4.6 | -2.3 |
| follow_move | close | 1h\|spread | 28-20 | 58.3 | 8.5 | 12.2 |
| follow_move | close | 1h\|total | 25-26 | 49.0 | -2.1 | -4.3 |
| follow_move | close | 1h\|tt | 46-54 | 46.0 | -4.4 | -8.8 |
| follow_move | close | 2h | 177-129-5 | 57.8 | 7.9 | 11.0 |
| follow_move | close | 2h\|ml | 43-53-5 | 44.8 | -4.4 | -17.1 |
| follow_move | close | 2h\|spread | 27-19 | 58.7 | 8.7 | 15.9 |
| follow_move | close | 2h\|total | 46-20 | 69.7 | 19.4 | 31.8 |
| follow_move | close | 2h\|tt | 61-37 | 62.2 | 11.9 | 23.8 |
| follow_move | close | pin $20k+ | 41-28-2 | 59.4 | 8.7 | 11.3 |
| follow_move | close | pin $5-20k | 65-64-3 | 50.4 | -0.0 | -7.9 |
| follow_move | close | pin <$5k | 44-49 | 47.3 | -3.3 | -5.3 |
| follow_move | close | q4 | 75-74-17 | 50.3 | 0.6 | -2.9 |
| follow_move | close | q4\|ml | 37-46-17 | 44.6 | -4.7 | -13.2 |
| follow_move | close | q4\|spread | 4-10 | 28.6 | -21.2 | -44.6 |
| follow_move | close | q4\|total | 34-18 | 65.4 | 14.9 | 28.0 |
| fd_juice | close | 1h | 51-47 | 52.0 | 2.2 | -4.1 |
| fd_juice | close | 1h\|spread | 13-13 | 50.0 | -0.1 | -6.9 |
| fd_juice | close | 1h\|total | 12-12 | 50.0 | 0.5 | -5.9 |
| fd_juice | close | 1h\|tt | 26-22 | 54.2 | 4.4 | -1.7 |
| fd_juice | close | 2h | 57-58 | 49.6 | -0.3 | -9.0 |
| fd_juice | close | 2h\|spread | 12-17 | 41.4 | -8.7 | -22.9 |
| fd_juice | close | 2h\|total | 12-13 | 48.0 | -1.6 | -10.9 |
| fd_juice | close | 2h\|tt | 33-28 | 54.1 | 4.3 | -1.6 |
| fd_juice | close | pin $20k+ | 11-11 | 50.0 | 0.0 | -7.5 |
| fd_juice | close | pin $5-20k | 16-19 | 45.7 | -3.6 | -14.3 |
| fd_juice | close | pin <$5k | 24-17 | 58.5 | 8.4 | 6.4 |
| fd_juice | close | q4 | 33-35 | 48.5 | -1.3 | -10.7 |
| fd_juice | close | q4\|spread | 15-24 | 38.5 | -11.6 | -29.5 |
| fd_juice | close | q4\|total | 18-11 | 62.1 | 12.6 | 14.4 |
| follow_move+pin_price | close | 1h | 8-12 | 40.0 | -2.3 | -11.4 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.0 | 38.6 |
| follow_move+pin_value | close | 1h | 4-6 | 40.0 | -10.6 | -24.9 |
| fd_juice+pin_price | close | 1h | 1-3 | 25.0 | -22.8 | -55.8 |
| fd_juice+pin_value | close | 1h | 5-1 | 83.3 | 34.6 | 57.2 |
| fd_juice+pin_lead | close | 1h | 3-3 | 50.0 | -0.4 | -4.5 |
| follow_move+pin_price | close | 1h\|ml | 4-10 | 28.6 | -10.8 | -30.1 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.1 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.0 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.9 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 1-2 | 33.3 | -16.4 | -36.4 |
| fd_juice+pin_value | close | 1h\|spread | 1-0 | 100.0 | 50.9 | 83.3 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -47.0 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.0 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-1 | 66.7 | 15.7 | 27.3 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.0 | -100.0 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.7 | 24.7 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -1.9 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 3-2 | 60.0 | 11.2 | 20.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-2 | 33.3 | -14.7 | -41.0 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 1.9 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.1 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 10.2 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-3 | 57.1 | 14.3 | 31.9 |
| fd_juice+pin_lead | close | pin $20k+ | 1-2 | 33.3 | -16.4 | -36.4 |
| fd_juice+pin_value | close | pin $20k+ | 1-0 | 100.0 | 50.9 | 83.3 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.7 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -47.0 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.2 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 0-3 | 0.0 | -51.0 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 2-1 | 66.7 | 15.7 | 27.3 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -1.9 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 2-0 | 100.0 | 51.9 | 97.2 |
| fd_juice+pin_price | close | pin <$5k | 1-2 | 33.3 | -14.7 | -41.0 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 51.9 | 98.0 |
| pin_value | early | 1h | 83-80 | 50.9 | 1.0 | -5.9 |
| pin_value | early | 1h\|spread | 29-26 | 52.7 | 2.6 | -3.2 |
| pin_value | early | 1h\|total | 31-30 | 50.8 | 1.0 | -4.2 |
| pin_value | early | 1h\|tt | 23-24 | 48.9 | -0.7 | -11.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.7 | -100.0 |
| pin_value | early | pin $5-20k | 6-4 | 60.0 | 10.0 | 14.2 |
| pin_value | early | pin <$5k | 77-73 | 51.3 | 1.5 | -5.3 |
| pin_price | early | 1h | 19-31 | 38.0 | -6.6 | -10.7 |
| pin_price | early | 1h\|ml | 8-17 | 32.0 | -7.6 | -10.8 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.8 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.0 | 110.0 |
| pin_price | early | 1h\|tt | 7-12 | 36.8 | -12.7 | -25.4 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.0 | 130.6 |
| pin_price | early | pin <$5k | 16-31 | 34.0 | -10.2 | -19.8 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.0 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.0 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.0 | -100.0 |
| follow_move | early | 1h | 15-17-1 | 46.9 | -2.7 | -15.7 |
| follow_move | early | 1h\|ml | 7-9-1 | 43.8 | -4.7 | -30.4 |
| follow_move | early | 1h\|spread | 1-0 | 100.0 | 49.1 | 90.9 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.9 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 20-8-1 | 71.4 | 20.0 | 34.6 |
| follow_move | early | 2h\|ml | 10-4-1 | 71.4 | 16.1 | 31.2 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 36.3 | 62.0 |
| follow_move | early | 2h\|tt | 5-3 | 62.5 | 14.4 | 20.4 |
| follow_move | early | pin <$5k | 15-16-1 | 48.4 | -1.5 | -13.1 |
| follow_move | early | q4 | 10-9-4 | 52.6 | 3.7 | 2.6 |
| follow_move | early | q4\|ml | 6-7-4 | 46.2 | -2.9 | -7.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.9 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 31.8 | 58.6 |
| fd_juice | early | 1h | 7-9 | 43.8 | -7.0 | -17.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.2 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -1.5 | -3.5 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.0 | -20.0 |
| fd_juice | early | 2h | 8-5 | 61.5 | 11.8 | 13.6 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -17.0 | -36.4 |
| fd_juice | early | 2h\|total | 6-0 | 100.0 | 50.0 | 84.7 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -24.0 | -55.8 |
| fd_juice | early | pin <$5k | 6-9 | 40.0 | -10.8 | -23.9 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.7 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.7 | 25.8 |
| follow_move+pin_price | early | 1h | 0-5 | 0.0 | -40.5 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.3 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 48.1 | 100.0 |
| follow_move+pin_value | early | 1h | 1-2 | 33.3 | -17.3 | -36.4 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.0 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-4 | 0.0 | -37.6 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -49.1 | -100.0 |
| follow_move+pin_value | early | 1h\|spread | 1-0 | 100.0 | 49.1 | 90.9 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.0 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.0 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.3 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 48.1 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -48.1 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -51.9 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-5 | 0.0 | -40.5 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.3 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 48.1 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 1-2 | 33.3 | -17.3 | -36.4 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.0 | -100.0 |
