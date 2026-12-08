# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-08 03:32 UTC. 779 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 451 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 47.5% (n=160)
- **total**: default side won 44.4% (n=189)
- **ml**: default side won 64.1% (n=184)
- **tt**: default side won 45.4% (n=229)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 26-28 | 48.1 | 48.3 | -0.2 | -5.54 | -10.3 | 0.0 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 43.6 | -15.1 | -6.23 | -29.7 | -0.2 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 55.9 | -55.9 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 8-2 | 80.0 | 56.9 | 23.1 | +4.3 | 43.0 | 0.86 | keep collecting (10/40) |
| fd_juice | 2-1 | 66.7 | 56.7 | 9.9 | +0.9 | 30.1 | 3.0 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.9 | -55.9 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 38-58 | 39.6 | 48.4 | -8.8 | -27.91 | -29.1 |  | DROP: below break-even |
| pin_price | 9-19 | 32.1 | 41.8 | -9.6 | -8.86 | -31.6 |  | keep collecting (28/40) |
| pin_lead | 2-1 | 66.7 | 49.1 | 17.5 | +0.91 | 30.3 |  | keep collecting (3/40) |
| follow_move | 185-132-7 | 58.4 | 51.5 | 6.8 | +37.08 | 11.4 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 60-49 | 55.0 | 48.5 | 6.5 | +1.25 | 1.2 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 52.4 | -2.4 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-0 | 100.0 | 43.3 | 56.7 | +2.69 | 89.6 |  | keep collecting (3/40) |
| follow_move+pin_price | 6-1 | 85.7 | 43.0 | 42.7 | +6.58 | 93.9 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 41.5 | 8.5 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.1 | 55.9 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 50-50 | 50.0 | 49.5 | 0.5 | -7.06 | -7.1 | 0.01 | no edge shown yet |
| pin_price | 10-23 | 30.3 | 45.2 | -14.9 | -9.1 | -27.6 | -0.04 | keep collecting (33/40) |
| pin_lead | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 27-21-1 | 56.2 | 49.5 | 6.7 | +2.78 | 5.7 | -0.02 | no edge shown yet |
| fd_juice | 11-6 | 64.7 | 50.2 | 14.5 | +3.6 | 21.2 | 0.76 | keep collecting (17/40) |
| follow_move+pin_price | 0-2 | 0.0 | 35.9 | -35.9 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 54.6 | 45.4 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 54.6 | 45.4 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 45.4 | -45.4 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 91-105 | 46.4 | 49.8 | -3.4 | -30.37 | -15.5 |  | DROP: below break-even |
| pin_price | 14-31 | 31.1 | 42.7 | -11.6 | -15.73 | -35.0 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 50.0 | 25.0 | +1.71 | 42.7 |  | keep collecting (4/40) |
| follow_move | 276-219-17 | 55.8 | 50.7 | 5.0 | +31.11 | 6.1 |  | no edge shown yet |
| fd_juice | 97-89 | 52.2 | 49.4 | 2.8 | -7.36 | -4.0 |  | no edge shown yet |
| follow_move+pin_price | 6-5 | 54.5 | 40.4 | 14.2 | +2.58 | 23.4 |  | keep collecting (11/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 52.5 | 47.5 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 52.2 | -2.2 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 45.1 | -11.8 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-0 | 100.0 | 44.8 | 55.2 | +2.69 | 89.6 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.4 | 55.6 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 91-105 | 46.4 | -3.4 | -15.5 |
| pin_value | close | 1h\|spread | 25-35 | 41.7 | -8.7 | -25.8 |
| pin_value | close | 1h\|total | 27-28 | 49.1 | -0.6 | -7.8 |
| pin_value | close | 1h\|tt | 39-42 | 48.1 | -1.2 | -13.1 |
| pin_value | close | pin $20k+ | 19-32 | 37.3 | -13.3 | -34.4 |
| pin_value | close | pin $5-20k | 28-27 | 50.9 | 1.2 | -5.1 |
| pin_value | close | pin <$5k | 44-46 | 48.9 | -0.5 | -11.1 |
| pin_price | close | 1h | 14-31 | 31.1 | -11.6 | -35.0 |
| pin_price | close | 1h\|ml | 4-21 | 16.0 | -22.1 | -60.9 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -14.2 | -36.4 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.8 | 42.4 |
| pin_price | close | 1h\|tt | 6-7 | 46.2 | -2.8 | -8.6 |
| pin_price | close | pin $20k+ | 4-3 | 57.1 | 12.3 | 31.9 |
| pin_price | close | pin $5-20k | 4-21 | 16.0 | -22.8 | -67.4 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -2.8 | -8.6 |
| pin_lead | close | 1h | 3-1 | 75.0 | 25.0 | 42.7 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 95.5 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 46.0 | 90.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 4.0 | -4.5 |
| follow_move | close | 1h | 112-81-4 | 58.0 | 6.9 | 11.1 |
| follow_move | close | 1h\|ml | 38-23-4 | 62.3 | 11.6 | 12.7 |
| follow_move | close | 1h\|spread | 21-13 | 61.8 | 12.4 | 23.5 |
| follow_move | close | 1h\|total | 17-14 | 54.8 | 1.8 | 1.7 |
| follow_move | close | 1h\|tt | 36-31 | 53.7 | 2.3 | 7.5 |
| follow_move | close | 2h | 120-87-2 | 58.0 | 7.6 | 10.3 |
| follow_move | close | 2h\|ml | 28-38-2 | 42.4 | -7.1 | -23.8 |
| follow_move | close | 2h\|spread | 20-13 | 60.6 | 10.7 | 17.3 |
| follow_move | close | 2h\|total | 32-12 | 72.7 | 22.0 | 40.2 |
| follow_move | close | 2h\|tt | 40-24 | 62.5 | 11.4 | 22.3 |
| follow_move | close | pin $20k+ | 31-14-1 | 68.9 | 17.7 | 32.7 |
| follow_move | close | pin $5-20k | 43-35-3 | 55.1 | 4.7 | 1.0 |
| follow_move | close | pin <$5k | 38-32 | 54.3 | 2.5 | 8.5 |
| follow_move | close | q4 | 44-51-11 | 46.3 | -4.3 | -11.4 |
| follow_move | close | q4\|ml | 20-31-11 | 39.2 | -11.1 | -24.7 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.4 | -34.8 |
| follow_move | close | q4\|total | 21-14 | 60.0 | 8.6 | 18.1 |
| fd_juice | close | 1h | 38-24 | 61.3 | 12.0 | 13.3 |
| fd_juice | close | 1h\|spread | 9-5 | 64.3 | 13.2 | 18.6 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.7 | 3.3 |
| fd_juice | close | 1h\|tt | 18-10 | 64.3 | 15.3 | 17.8 |
| fd_juice | close | 2h | 36-39 | 48.0 | -1.4 | -11.4 |
| fd_juice | close | 2h\|spread | 7-12 | 36.8 | -12.8 | -31.5 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.2 | -12.1 |
| fd_juice | close | 2h\|tt | 22-19 | 53.7 | 4.2 | -1.8 |
| fd_juice | close | pin $20k+ | 9-4 | 69.2 | 18.5 | 27.8 |
| fd_juice | close | pin $5-20k | 10-10 | 50.0 | 2.2 | -6.2 |
| fd_juice | close | pin <$5k | 19-10 | 65.5 | 15.9 | 20.3 |
| fd_juice | close | q4 | 23-26 | 46.9 | -2.5 | -14.5 |
| fd_juice | close | q4\|spread | 8-20 | 28.6 | -21.4 | -49.1 |
| fd_juice | close | q4\|total | 15-6 | 71.4 | 22.8 | 31.7 |
| follow_move+pin_price | close | 1h | 6-5 | 54.5 | 14.2 | 23.4 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 47.5 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -2.2 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -11.8 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-0 | 100.0 | 55.2 | 89.6 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 55.6 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-5 | 44.4 | 5.4 | 8.7 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 47.5 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.5 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 52.5 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -44.4 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 55.6 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.6 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -55.6 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -4.6 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 54.6 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 4.6 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-0 | 100.0 | 54.6 | 98.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 47.5 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-0 | 100.0 | 54.2 | 130.8 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -19.2 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -44.4 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-0 | 100.0 | 55.6 | 85.5 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -54.0 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 55.6 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -4.6 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 54.6 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 4.6 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 54.6 | 98.0 |
| pin_value | early | 1h | 50-50 | 50.0 | 0.5 | -7.1 |
| pin_value | early | 1h\|spread | 16-17 | 48.5 | -1.6 | -10.7 |
| pin_value | early | 1h\|total | 18-21 | 46.2 | -3.1 | -12.0 |
| pin_value | early | 1h\|tt | 16-12 | 57.1 | 8.1 | 4.0 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.2 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 47-44 | 51.6 | 2.2 | -4.3 |
| pin_price | early | 1h | 10-23 | 30.3 | -14.9 | -27.6 |
| pin_price | early | 1h\|ml | 4-10 | 28.6 | -11.3 | -15.6 |
| pin_price | early | 1h\|spread | 1-2 | 33.3 | -17.5 | -33.3 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 55.6 | 110.0 |
| pin_price | early | 1h\|tt | 4-11 | 26.7 | -22.4 | -46.8 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.9 | 130.6 |
| pin_price | early | pin <$5k | 7-23 | 23.3 | -21.6 | -43.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -55.6 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -55.6 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -55.6 | -100.0 |
| follow_move | early | 1h | 10-11 | 47.6 | -1.4 | -12.6 |
| follow_move | early | 1h\|ml | 5-5 | 50.0 | 2.8 | -17.9 |
| follow_move | early | 1h\|total | 3-2 | 60.0 | 6.7 | 21.2 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -15.1 | -32.0 |
| follow_move | early | 2h | 12-5 | 70.6 | 20.5 | 35.2 |
| follow_move | early | 2h\|ml | 7-2 | 77.8 | 23.1 | 49.0 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 30.6 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 4.6 | -5.7 |
| follow_move | early | pin <$5k | 10-10 | 50.0 | 0.3 | -8.2 |
| follow_move | early | q4 | 5-5-1 | 50.0 | 0.3 | -5.1 |
| follow_move | early | q4\|ml | 3-3-1 | 50.0 | 0.0 | -7.5 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -52.5 | -100.0 |
| follow_move | early | q4\|total | 2-1 | 66.7 | 18.5 | 32.2 |
| fd_juice | early | 1h | 5-3 | 62.5 | 10.1 | 16.9 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -18.5 | -34.9 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 12.1 | 20.6 |
| fd_juice | early | 2h | 5-3 | 62.5 | 13.8 | 15.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 3-0 | 100.0 | 51.9 | 86.2 |
| fd_juice | early | 2h\|tt | 1-2 | 33.3 | -15.1 | -41.0 |
| fd_juice | early | pin <$5k | 4-3 | 57.1 | 4.7 | 7.4 |
| fd_juice | early | q4 | 1-0 | 100.0 | 55.6 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 55.6 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -35.9 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 45.4 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 45.4 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -45.4 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -55.6 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -35.9 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -55.6 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 45.4 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 45.4 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -45.4 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -35.9 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 45.4 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 45.4 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -45.4 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -55.6 | -100.0 |
