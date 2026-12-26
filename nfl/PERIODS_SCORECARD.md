# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-26 01:44 UTC. 1135 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 807 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 48.9% (n=227)
- **total**: default side won 47.1% (n=276)
- **ml**: default side won 62.3% (n=273)
- **tt**: default side won 47.4% (n=333)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 54-56 | 49.1 | 49.5 | -0.5 | -10.25 | -9.3 | 0.16 | no edge shown yet |
| pin_price | 14-21 | 40.0 | 44.3 | -4.3 | -1.66 | -4.7 | -0.05 | keep collecting (35/40) |
| pin_lead | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 25-14-4 | 64.1 | 51.9 | 12.2 | +7.05 | 16.4 | -0.8 | keep collecting (39/40) |
| fd_juice | 8-10 | 44.4 | 50.7 | -6.2 | -2.91 | -16.2 | 0.67 | keep collecting (18/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 46.5 | -46.5 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 49.8 | -49.8 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | -1.0 | keep collecting (1/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 78-91 | 46.2 | 49.5 | -3.4 | -23.75 | -14.1 |  | DROP: below break-even |
| pin_price | 19-31 | 38.0 | 43.9 | -5.9 | -6.7 | -13.4 |  | no edge shown yet |
| pin_lead | 8-6 | 57.1 | 50.0 | 7.1 | +1.47 | 10.5 |  | keep collecting (14/40) |
| follow_move | 302-248-16 | 54.9 | 50.2 | 4.7 | +27.76 | 4.9 |  | no edge shown yet |
| fd_juice | 100-97 | 50.8 | 49.7 | 1.0 | -13.4 | -6.8 |  | no edge shown yet |
| follow_move+pin_value | 3-5 | 37.5 | 50.6 | -13.1 | -2.42 | -30.3 |  | keep collecting (8/40) |
| fd_juice+pin_value | 5-1 | 83.3 | 48.3 | 35.0 | +3.43 | 57.2 |  | keep collecting (6/40) |
| follow_move+pin_price | 8-8 | 50.0 | 43.8 | 6.2 | +1.72 | 10.7 |  | keep collecting (16/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 46.2 | -12.8 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 3-2 | 60.0 | 50.4 | 9.6 | +0.73 | 14.5 |  | keep collecting (5/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 50.6 | 16.0 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_value | 78-78 | 50.0 | 49.8 | 0.2 | -11.78 | -7.6 | 0.12 | no edge shown yet |
| pin_price | 18-29 | 38.3 | 44.8 | -6.5 | -4.53 | -9.6 | 0.03 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 44-33-5 | 57.1 | 50.2 | 7.0 | +5.53 | 6.7 | -0.54 | no edge shown yet |
| fd_juice | 17-15 | 53.1 | 50.4 | 2.7 | -0.22 | -0.7 | 0.5 | keep collecting (32/40) |
| follow_move+pin_price | 0-4 | 0.0 | 41.4 | -41.4 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.4 | -25.4 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 52.6 | 47.4 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-2 | 0.0 | 50.2 | -50.2 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 131-138 | 48.7 | 49.9 | -1.2 | -26.21 | -9.7 |  | DROP: below break-even |
| pin_price | 24-43 | 35.8 | 43.8 | -8.0 | -13.57 | -20.3 |  | no edge shown yet |
| pin_lead | 9-6 | 60.0 | 50.1 | 9.9 | +2.27 | 15.1 |  | keep collecting (15/40) |
| follow_move | 393-335-26 | 54.0 | 50.1 | 3.9 | +21.78 | 2.9 |  | no edge shown yet |
| fd_juice | 137-137 | 50.0 | 49.8 | 0.2 | -22.02 | -8.0 |  | no edge shown yet |
| follow_move+pin_price | 8-12 | 40.0 | 42.2 | -2.2 | -2.28 | -11.4 |  | keep collecting (20/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 51.0 | 24.0 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 4-6 | 40.0 | 50.7 | -10.7 | -2.5 | -24.9 |  | keep collecting (10/40) |
| fd_juice+pin_price | 1-3 | 25.0 | 47.4 | -22.4 | -2.23 | -55.8 |  | keep collecting (4/40) |
| fd_juice+pin_value | 5-1 | 83.3 | 48.5 | 34.9 | +3.43 | 57.2 |  | keep collecting (6/40) |
| fd_juice+pin_lead | 3-2 | 60.0 | 50.6 | 9.4 | +0.73 | 14.5 |  | keep collecting (5/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 131-138 | 48.7 | -1.2 | -9.7 |
| pin_value | close | 1h\|spread | 35-47 | 42.7 | -7.5 | -21.5 |
| pin_value | close | 1h\|total | 40-38 | 51.3 | 1.4 | -4.7 |
| pin_value | close | 1h\|tt | 56-53 | 51.4 | 1.7 | -4.5 |
| pin_value | close | pin $20k+ | 28-41 | 40.6 | -9.6 | -25.5 |
| pin_value | close | pin $5-20k | 46-45 | 50.5 | 0.8 | -5.7 |
| pin_value | close | pin <$5k | 57-52 | 52.3 | 2.6 | -3.1 |
| pin_price | close | 1h | 24-43 | 35.8 | -8.0 | -20.3 |
| pin_price | close | 1h\|ml | 8-30 | 21.1 | -18.6 | -41.9 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.7 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.6 | 52.1 |
| pin_price | close | 1h\|tt | 9-10 | 47.4 | -1.7 | -6.0 |
| pin_price | close | pin $20k+ | 7-6 | 53.8 | 9.8 | 36.4 |
| pin_price | close | pin $5-20k | 9-29 | 23.7 | -17.8 | -47.6 |
| pin_price | close | pin <$5k | 8-8 | 50.0 | 1.0 | -1.4 |
| pin_lead | close | 1h | 9-6 | 60.0 | 9.9 | 15.1 |
| pin_lead | close | 1h\|spread | 3-2 | 60.0 | 9.8 | -5.8 |
| pin_lead | close | 1h\|total | 6-4 | 60.0 | 10.0 | 25.6 |
| pin_lead | close | pin $20k+ | 4-2 | 66.7 | 16.0 | 25.7 |
| pin_lead | close | pin $5-20k | 5-4 | 55.6 | 5.9 | 8.1 |
| follow_move | close | 1h | 146-138-5 | 51.4 | 0.9 | -2.8 |
| follow_move | close | 1h\|ml | 49-41-5 | 54.4 | 3.9 | -3.0 |
| follow_move | close | 1h\|spread | 27-20 | 57.4 | 7.8 | 12.5 |
| follow_move | close | 1h\|total | 24-25 | 49.0 | -2.1 | -6.6 |
| follow_move | close | 1h\|tt | 46-52 | 46.9 | -3.5 | -7.9 |
| follow_move | close | 2h | 173-125-5 | 58.1 | 8.2 | 11.3 |
| follow_move | close | 2h\|ml | 42-52-5 | 44.7 | -4.3 | -16.9 |
| follow_move | close | 2h\|spread | 26-18 | 59.1 | 9.1 | 14.4 |
| follow_move | close | 2h\|total | 45-19 | 70.3 | 20.0 | 34.3 |
| follow_move | close | 2h\|tt | 60-36 | 62.5 | 12.1 | 23.4 |
| follow_move | close | pin $20k+ | 38-28-2 | 57.6 | 7.0 | 9.9 |
| follow_move | close | pin $5-20k | 64-63-3 | 50.4 | 0.1 | -8.3 |
| follow_move | close | pin <$5k | 44-47 | 48.4 | -2.3 | -4.3 |
| follow_move | close | q4 | 74-72-16 | 50.7 | 0.8 | -2.7 |
| follow_move | close | q4\|ml | 36-45-16 | 44.4 | -5.1 | -14.1 |
| follow_move | close | q4\|spread | 4-9 | 30.8 | -19.0 | -40.4 |
| follow_move | close | q4\|total | 34-18 | 65.4 | 14.9 | 28.0 |
| fd_juice | close | 1h | 49-46 | 51.6 | 1.8 | -4.9 |
| fd_juice | close | 1h\|spread | 12-12 | 50.0 | -0.3 | -7.1 |
| fd_juice | close | 1h\|total | 12-12 | 50.0 | 0.5 | -5.9 |
| fd_juice | close | 1h\|tt | 25-22 | 53.2 | 3.5 | -3.2 |
| fd_juice | close | 2h | 56-58 | 49.1 | -0.7 | -9.9 |
| fd_juice | close | 2h\|spread | 12-17 | 41.4 | -8.7 | -22.9 |
| fd_juice | close | 2h\|total | 12-13 | 48.0 | -1.7 | -10.9 |
| fd_juice | close | 2h\|tt | 32-28 | 53.3 | 3.5 | -3.2 |
| fd_juice | close | pin $20k+ | 11-10 | 52.4 | 2.3 | -3.1 |
| fd_juice | close | pin $5-20k | 15-19 | 44.1 | -5.1 | -17.4 |
| fd_juice | close | pin <$5k | 23-17 | 57.5 | 7.4 | 4.8 |
| fd_juice | close | q4 | 32-33 | 49.2 | -0.5 | -9.4 |
| fd_juice | close | q4\|spread | 15-23 | 39.5 | -10.6 | -27.6 |
| fd_juice | close | q4\|total | 17-10 | 63.0 | 13.7 | 16.3 |
| follow_move+pin_price | close | 1h | 8-12 | 40.0 | -2.2 | -11.4 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.0 | 38.6 |
| follow_move+pin_value | close | 1h | 4-6 | 40.0 | -10.7 | -24.9 |
| fd_juice+pin_price | close | 1h | 1-3 | 25.0 | -22.4 | -55.8 |
| fd_juice+pin_value | close | 1h | 5-1 | 83.3 | 34.9 | 57.2 |
| fd_juice+pin_lead | close | 1h | 3-2 | 60.0 | 9.4 | 14.5 |
| follow_move+pin_price | close | 1h\|ml | 4-10 | 28.6 | -10.9 | -30.1 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 48.9 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.0 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.1 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice+pin_value | close | 1h\|spread | 1-0 | 100.0 | 51.1 | 83.3 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -47.1 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.0 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-1 | 66.7 | 15.7 | 27.3 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -52.9 | -100.0 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.7 | 24.7 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -2.6 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 3-2 | 60.0 | 11.5 | 20.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-2 | 33.3 | -14.1 | -41.0 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 2.6 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.0 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 10.2 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-3 | 57.1 | 14.3 | 31.9 |
| fd_juice+pin_lead | close | pin $20k+ | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice+pin_value | close | pin $20k+ | 1-0 | 100.0 | 51.1 | 83.3 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.7 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -47.1 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.4 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 0-3 | 0.0 | -51.0 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 2-1 | 66.7 | 15.7 | 27.3 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -2.6 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 2-0 | 100.0 | 52.6 | 97.2 |
| fd_juice+pin_price | close | pin <$5k | 1-2 | 33.3 | -14.1 | -41.0 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 52.6 | 98.0 |
| pin_value | early | 1h | 78-78 | 50.0 | 0.2 | -7.6 |
| pin_value | early | 1h\|spread | 27-25 | 51.9 | 1.8 | -4.7 |
| pin_value | early | 1h\|total | 28-30 | 48.3 | -1.5 | -8.7 |
| pin_value | early | 1h\|tt | 23-23 | 50.0 | 0.6 | -9.3 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.6 | -100.0 |
| pin_value | early | pin $5-20k | 5-4 | 55.6 | 5.7 | 6.9 |
| pin_value | early | pin <$5k | 73-71 | 50.7 | 0.9 | -6.5 |
| pin_price | early | 1h | 18-29 | 38.3 | -6.5 | -9.6 |
| pin_price | early | 1h\|ml | 8-15 | 34.8 | -5.1 | -3.0 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.8 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 52.9 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -16.1 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.0 | 130.6 |
| pin_price | early | pin <$5k | 15-29 | 34.1 | -10.4 | -19.2 |
| pin_lead | early | 1h | 0-1 | 0.0 | -52.9 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -52.9 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -52.9 | -100.0 |
| follow_move | early | 1h | 14-16-1 | 46.7 | -3.2 | -16.4 |
| follow_move | early | 1h\|ml | 7-8-1 | 46.7 | -2.5 | -26.1 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.9 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 20-8-1 | 71.4 | 20.1 | 34.6 |
| follow_move | early | 2h\|ml | 10-4-1 | 71.4 | 16.2 | 31.2 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 36.2 | 62.0 |
| follow_move | early | 2h\|tt | 5-3 | 62.5 | 15.1 | 20.4 |
| follow_move | early | pin <$5k | 14-15-1 | 48.3 | -2.0 | -13.7 |
| follow_move | early | q4 | 10-9-3 | 52.6 | 3.7 | 2.7 |
| follow_move | early | q4\|ml | 6-7-3 | 46.2 | -2.9 | -8.3 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.1 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 31.7 | 58.6 |
| fd_juice | early | 1h | 7-9 | 43.8 | -7.2 | -17.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.2 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -1.4 | -3.5 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.2 | -20.0 |
| fd_juice | early | 2h | 8-5 | 61.5 | 11.8 | 13.6 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -17.0 | -36.4 |
| fd_juice | early | 2h\|total | 6-0 | 100.0 | 50.0 | 84.7 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.7 | -55.8 |
| fd_juice | early | pin <$5k | 6-9 | 40.0 | -10.9 | -23.9 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.7 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.7 | 25.8 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -41.4 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.4 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.4 | 100.0 |
| follow_move+pin_value | early | 1h | 0-2 | 0.0 | -50.2 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -52.9 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -37.7 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -48.9 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -52.9 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -52.9 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.5 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.4 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.4 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -52.6 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -41.4 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.4 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.4 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-2 | 0.0 | -50.2 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -52.9 | -100.0 |
