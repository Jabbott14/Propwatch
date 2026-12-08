# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-08 23:35 UTC. 788 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 460 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 48.1% (n=162)
- **total**: default side won 44.5% (n=191)
- **ml**: default side won 64.7% (n=187)
- **tt**: default side won 45.5% (n=231)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 27-28 | 49.1 | 48.3 | 0.8 | -4.7 | -8.6 | 0.0 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 43.2 | -14.7 | -6.23 | -29.7 | -0.2 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 55.8 | -55.8 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 10-2 | 83.3 | 58.4 | 24.9 | +5.35 | 44.6 | 0.33 | keep collecting (12/40) |
| fd_juice | 2-1 | 66.7 | 56.6 | 10.0 | +0.9 | 30.1 | 3.0 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.8 | -55.8 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 41-58 | 41.4 | 48.2 | -6.8 | -25.34 | -25.6 |  | DROP: below break-even |
| pin_price | 9-19 | 32.1 | 41.4 | -9.3 | -8.86 | -31.6 |  | keep collecting (28/40) |
| pin_lead | 2-1 | 66.7 | 49.5 | 17.2 | +0.91 | 30.3 |  | keep collecting (3/40) |
| follow_move | 187-137-7 | 57.7 | 51.5 | 6.2 | +34.11 | 10.3 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 60-51 | 54.1 | 48.6 | 5.5 | -0.75 | -0.7 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 52.4 | -2.4 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-0 | 100.0 | 43.4 | 56.6 | +2.69 | 89.6 |  | keep collecting (3/40) |
| follow_move+pin_price | 6-1 | 85.7 | 42.8 | 42.9 | +6.58 | 93.9 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 41.7 | 8.3 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.2 | 55.8 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 51-50 | 50.5 | 49.5 | 1.0 | -6.23 | -6.2 | 0.01 | no edge shown yet |
| pin_price | 10-23 | 30.3 | 45.0 | -14.7 | -9.1 | -27.6 | -0.04 | keep collecting (33/40) |
| pin_lead | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 29-21-1 | 58.0 | 50.2 | 7.8 | +3.83 | 7.5 | -0.11 | no edge shown yet |
| fd_juice | 11-6 | 64.7 | 50.2 | 14.5 | +3.6 | 21.2 | 0.76 | keep collecting (17/40) |
| follow_move+pin_price | 0-2 | 0.0 | 35.3 | -35.3 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 54.5 | 45.5 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 54.5 | 45.5 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 45.5 | -45.5 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 94-105 | 47.2 | 49.7 | -2.5 | -27.8 | -14.0 |  | no edge shown yet |
| pin_price | 14-31 | 31.1 | 42.5 | -11.4 | -15.73 | -35.0 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 50.0 | 25.0 | +1.71 | 42.7 |  | keep collecting (4/40) |
| follow_move | 278-224-17 | 55.4 | 50.7 | 4.7 | +28.14 | 5.4 |  | no edge shown yet |
| fd_juice | 97-91 | 51.6 | 49.4 | 2.2 | -9.36 | -5.0 |  | no edge shown yet |
| follow_move+pin_price | 6-5 | 54.5 | 40.1 | 14.5 | +2.58 | 23.4 |  | keep collecting (11/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 51.9 | 48.1 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 52.1 | -2.1 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 45.1 | -11.8 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-0 | 100.0 | 44.8 | 55.2 | +2.69 | 89.6 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.5 | 55.5 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 94-105 | 47.2 | -2.5 | -14.0 |
| pin_value | close | 1h\|spread | 26-35 | 42.6 | -7.7 | -23.8 |
| pin_value | close | 1h\|total | 28-28 | 50.0 | 0.4 | -6.0 |
| pin_value | close | 1h\|tt | 40-42 | 48.8 | -0.6 | -12.1 |
| pin_value | close | pin $20k+ | 20-32 | 38.5 | -12.0 | -31.9 |
| pin_value | close | pin $5-20k | 29-27 | 51.8 | 2.2 | -3.4 |
| pin_value | close | pin <$5k | 45-46 | 49.5 | 0.1 | -10.2 |
| pin_price | close | 1h | 14-31 | 31.1 | -11.4 | -35.0 |
| pin_price | close | 1h\|ml | 4-21 | 16.0 | -21.6 | -60.9 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -14.8 | -36.4 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.7 | 42.4 |
| pin_price | close | 1h\|tt | 6-7 | 46.2 | -2.8 | -8.6 |
| pin_price | close | pin $20k+ | 4-3 | 57.1 | 12.1 | 31.9 |
| pin_price | close | pin $5-20k | 4-21 | 16.0 | -22.4 | -67.4 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -2.8 | -8.6 |
| pin_lead | close | 1h | 3-1 | 75.0 | 25.0 | 42.7 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 95.5 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 46.3 | 90.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 3.7 | -4.5 |
| follow_move | close | 1h | 112-84-4 | 57.1 | 6.1 | 9.4 |
| follow_move | close | 1h\|ml | 38-24-4 | 61.3 | 10.8 | 11.0 |
| follow_move | close | 1h\|spread | 21-13 | 61.8 | 12.2 | 23.5 |
| follow_move | close | 1h\|total | 17-15 | 53.1 | 0.0 | -1.4 |
| follow_move | close | 1h\|tt | 36-32 | 52.9 | 1.5 | 5.9 |
| follow_move | close | 2h | 122-88-2 | 58.1 | 7.8 | 10.6 |
| follow_move | close | 2h\|ml | 28-39-2 | 41.8 | -7.6 | -24.9 |
| follow_move | close | 2h\|spread | 20-13 | 60.6 | 10.7 | 17.3 |
| follow_move | close | 2h\|total | 33-12 | 73.3 | 22.5 | 41.3 |
| follow_move | close | 2h\|tt | 41-24 | 63.1 | 11.9 | 23.7 |
| follow_move | close | pin $20k+ | 31-14-1 | 68.9 | 17.5 | 32.7 |
| follow_move | close | pin $5-20k | 43-37-3 | 53.8 | 3.4 | -1.5 |
| follow_move | close | pin <$5k | 38-33 | 53.5 | 1.7 | 7.0 |
| follow_move | close | q4 | 44-52-11 | 45.8 | -4.7 | -12.3 |
| follow_move | close | q4\|ml | 20-32-11 | 38.5 | -11.5 | -25.9 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.5 | -34.8 |
| follow_move | close | q4\|total | 21-14 | 60.0 | 8.6 | 18.1 |
| fd_juice | close | 1h | 38-25 | 60.3 | 11.1 | 11.5 |
| fd_juice | close | 1h\|spread | 9-6 | 60.0 | 9.1 | 10.7 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.6 | 3.3 |
| fd_juice | close | 1h\|tt | 18-10 | 64.3 | 15.3 | 17.8 |
| fd_juice | close | 2h | 36-40 | 47.4 | -2.1 | -12.5 |
| fd_juice | close | 2h\|spread | 7-13 | 35.0 | -14.8 | -35.0 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.2 | -12.1 |
| fd_juice | close | 2h\|tt | 22-19 | 53.7 | 4.2 | -1.8 |
| fd_juice | close | pin $20k+ | 9-5 | 64.3 | 13.8 | 18.6 |
| fd_juice | close | pin $5-20k | 10-10 | 50.0 | 2.2 | -6.2 |
| fd_juice | close | pin <$5k | 19-10 | 65.5 | 15.9 | 20.3 |
| fd_juice | close | q4 | 23-26 | 46.9 | -2.5 | -14.5 |
| fd_juice | close | q4\|spread | 8-20 | 28.6 | -21.4 | -49.1 |
| fd_juice | close | q4\|total | 15-6 | 71.4 | 22.7 | 31.7 |
| follow_move+pin_price | close | 1h | 6-5 | 54.5 | 14.5 | 23.4 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 48.1 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -2.1 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -11.8 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-0 | 100.0 | 55.2 | 89.6 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 55.5 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-5 | 44.4 | 5.9 | 8.7 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 48.1 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.6 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.9 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -44.5 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 55.5 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.5 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -55.5 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -4.5 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 54.5 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 4.5 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-0 | 100.0 | 54.5 | 98.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 48.1 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-0 | 100.0 | 54.1 | 130.8 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -18.6 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -44.5 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-0 | 100.0 | 55.5 | 85.5 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -53.7 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 55.5 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -4.5 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 54.5 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 4.5 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 54.5 | 98.0 |
| pin_value | early | 1h | 51-50 | 50.5 | 1.0 | -6.2 |
| pin_value | early | 1h\|spread | 17-17 | 50.0 | -0.0 | -7.9 |
| pin_value | early | 1h\|total | 18-21 | 46.2 | -3.1 | -12.0 |
| pin_value | early | 1h\|tt | 16-12 | 57.1 | 8.1 | 4.0 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.4 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 48-44 | 52.2 | 2.7 | -3.4 |
| pin_price | early | 1h | 10-23 | 30.3 | -14.7 | -27.6 |
| pin_price | early | 1h\|ml | 4-10 | 28.6 | -10.9 | -15.6 |
| pin_price | early | 1h\|spread | 1-2 | 33.3 | -17.3 | -33.3 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 55.5 | 110.0 |
| pin_price | early | 1h\|tt | 4-11 | 26.7 | -22.4 | -46.8 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.8 | 130.6 |
| pin_price | early | pin <$5k | 7-23 | 23.3 | -21.4 | -43.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -55.5 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -55.5 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -55.5 | -100.0 |
| follow_move | early | 1h | 10-11 | 47.6 | -1.3 | -12.6 |
| follow_move | early | 1h\|ml | 5-5 | 50.0 | 2.9 | -17.9 |
| follow_move | early | 1h\|total | 3-2 | 60.0 | 6.7 | 21.2 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -15.2 | -32.0 |
| follow_move | early | 2h | 13-5 | 72.2 | 21.2 | 35.8 |
| follow_move | early | 2h\|ml | 8-2 | 80.0 | 24.1 | 48.6 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 30.5 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 4.5 | -5.7 |
| follow_move | early | pin <$5k | 10-10 | 50.0 | 0.4 | -8.2 |
| follow_move | early | q4 | 6-5-1 | 54.5 | 3.5 | 0.3 |
| follow_move | early | q4\|ml | 4-3-1 | 57.1 | 5.0 | 0.9 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.9 | -100.0 |
| follow_move | early | q4\|total | 2-1 | 66.7 | 18.5 | 32.2 |
| fd_juice | early | 1h | 5-3 | 62.5 | 10.1 | 16.9 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -18.5 | -34.9 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 12.1 | 20.6 |
| fd_juice | early | 2h | 5-3 | 62.5 | 13.8 | 15.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 3-0 | 100.0 | 51.8 | 86.2 |
| fd_juice | early | 2h\|tt | 1-2 | 33.3 | -15.2 | -41.0 |
| fd_juice | early | pin <$5k | 4-3 | 57.1 | 4.7 | 7.4 |
| fd_juice | early | q4 | 1-0 | 100.0 | 55.5 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 55.5 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -35.3 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 45.5 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 45.5 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -45.5 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -55.5 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -35.3 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -55.5 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 45.5 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 45.5 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -45.5 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -35.3 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 45.5 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 45.5 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -45.5 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -55.5 | -100.0 |
