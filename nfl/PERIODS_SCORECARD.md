# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-07 00:38 UTC. 766 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 438 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 48.4% (n=157)
- **total**: default side won 45.2% (n=186)
- **ml**: default side won 64.6% (n=181)
- **tt**: default side won 46.2% (n=225)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 26-27 | 49.1 | 48.7 | 0.4 | -4.54 | -8.6 | 0.04 | no edge shown yet |
| pin_price | 6-14 | 30.0 | 43.6 | -13.6 | -5.23 | -26.1 | -0.15 | keep collecting (20/40) |
| pin_lead | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 6-2 | 75.0 | 57.8 | 17.2 | +2.27 | 28.4 | 0.7 | keep collecting (8/40) |
| fd_juice | 2-1 | 66.7 | 55.4 | 11.3 | +0.9 | 30.1 | 3.0 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 38-56 | 40.4 | 48.7 | -8.3 | -25.91 | -27.6 |  | DROP: below break-even |
| pin_price | 9-19 | 32.1 | 41.8 | -9.6 | -8.86 | -31.6 |  | keep collecting (28/40) |
| pin_lead | 2-1 | 66.7 | 49.6 | 17.0 | +0.91 | 30.3 |  | keep collecting (3/40) |
| follow_move | 176-131-7 | 57.3 | 51.4 | 5.9 | +29.61 | 9.4 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 57-49 | 53.8 | 48.7 | 5.1 | -0.84 | -0.8 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 51.9 | -1.9 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-0 | 100.0 | 44.6 | 55.4 | +2.69 | 89.6 |  | keep collecting (3/40) |
| follow_move+pin_price | 6-1 | 85.7 | 43.1 | 42.6 | +6.58 | 93.9 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 42.9 | 7.1 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.5 | 54.5 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 50-49 | 50.5 | 49.6 | 0.9 | -6.06 | -6.1 | 0.03 | no edge shown yet |
| pin_price | 10-22 | 31.2 | 45.1 | -13.8 | -8.1 | -25.3 | -0.01 | keep collecting (32/40) |
| pin_lead | 0-1 | 0.0 | 54.8 | -54.8 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 25-21-1 | 54.3 | 49.4 | 4.9 | +0.76 | 1.6 | -0.09 | no edge shown yet |
| fd_juice | 11-6 | 64.7 | 50.2 | 14.5 | +3.6 | 21.2 | 0.76 | keep collecting (17/40) |
| follow_move+pin_price | 0-2 | 0.0 | 35.4 | -35.4 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 53.8 | 46.2 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.8 | 46.2 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 46.2 | -46.2 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.8 | -54.8 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 91-103 | 46.9 | 49.8 | -2.9 | -28.37 | -14.6 |  | DROP: below break-even |
| pin_price | 14-31 | 31.1 | 42.6 | -11.5 | -15.73 | -35.0 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 50.0 | 25.0 | +1.71 | 42.7 |  | keep collecting (4/40) |
| follow_move | 267-218-17 | 55.1 | 50.7 | 4.4 | +23.63 | 4.7 |  | no edge shown yet |
| fd_juice | 94-89 | 51.4 | 49.4 | 2.0 | -9.45 | -5.2 |  | no edge shown yet |
| follow_move+pin_price | 6-5 | 54.5 | 40.2 | 14.4 | +2.58 | 23.4 |  | keep collecting (11/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 51.6 | 48.4 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 51.7 | -1.7 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 45.9 | -12.5 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-0 | 100.0 | 45.5 | 54.5 | +2.69 | 89.6 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.2 | 54.8 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 91-103 | 46.9 | -2.9 | -14.6 |
| pin_value | close | 1h\|spread | 25-35 | 41.7 | -8.6 | -25.8 |
| pin_value | close | 1h\|total | 27-28 | 49.1 | -0.6 | -7.8 |
| pin_value | close | 1h\|tt | 39-40 | 49.4 | -0.2 | -10.9 |
| pin_value | close | pin $20k+ | 19-32 | 37.3 | -13.2 | -34.4 |
| pin_value | close | pin $5-20k | 28-27 | 50.9 | 1.2 | -5.1 |
| pin_value | close | pin <$5k | 44-44 | 50.0 | 0.4 | -9.1 |
| pin_price | close | 1h | 14-31 | 31.1 | -11.5 | -35.0 |
| pin_price | close | 1h\|ml | 4-21 | 16.0 | -21.7 | -60.9 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -15.1 | -36.4 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.4 | 42.4 |
| pin_price | close | 1h\|tt | 6-7 | 46.2 | -3.0 | -8.6 |
| pin_price | close | pin $20k+ | 4-3 | 57.1 | 12.0 | 31.9 |
| pin_price | close | pin $5-20k | 4-21 | 16.0 | -22.5 | -67.4 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.0 | -8.6 |
| pin_lead | close | 1h | 3-1 | 75.0 | 25.0 | 42.7 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 95.5 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 46.8 | 90.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 3.2 | -4.5 |
| follow_move | close | 1h | 108-81-4 | 57.1 | 6.1 | 9.4 |
| follow_move | close | 1h\|ml | 37-23-4 | 61.7 | 10.7 | 11.3 |
| follow_move | close | 1h\|spread | 21-13 | 61.8 | 12.1 | 23.5 |
| follow_move | close | 1h\|total | 16-14 | 53.3 | 0.8 | -1.0 |
| follow_move | close | 1h\|tt | 34-31 | 52.3 | 1.2 | 5.0 |
| follow_move | close | 2h | 117-86-2 | 57.6 | 7.3 | 9.6 |
| follow_move | close | 2h\|ml | 28-37-2 | 43.1 | -6.7 | -22.7 |
| follow_move | close | 2h\|spread | 20-13 | 60.6 | 10.7 | 17.3 |
| follow_move | close | 2h\|total | 31-12 | 72.1 | 21.5 | 39.0 |
| follow_move | close | 2h\|tt | 38-24 | 61.3 | 10.4 | 20.0 |
| follow_move | close | pin $20k+ | 29-14-1 | 67.4 | 15.7 | 30.0 |
| follow_move | close | pin $5-20k | 43-35-3 | 55.1 | 4.8 | 1.0 |
| follow_move | close | pin <$5k | 36-32 | 52.9 | 1.5 | 6.2 |
| follow_move | close | q4 | 42-51-11 | 45.2 | -5.6 | -13.7 |
| follow_move | close | q4\|ml | 19-31-11 | 38.0 | -12.6 | -26.7 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.5 | -34.8 |
| follow_move | close | q4\|total | 20-14 | 58.8 | 7.7 | 15.2 |
| fd_juice | close | 1h | 37-24 | 60.7 | 11.4 | 12.3 |
| fd_juice | close | 1h\|spread | 8-5 | 61.5 | 10.9 | 14.4 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.5 | 3.3 |
| fd_juice | close | 1h\|tt | 18-10 | 64.3 | 15.1 | 17.8 |
| fd_juice | close | 2h | 35-39 | 47.3 | -2.2 | -12.5 |
| fd_juice | close | 2h\|spread | 6-12 | 33.3 | -16.3 | -37.4 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.4 | -12.1 |
| fd_juice | close | 2h\|tt | 22-19 | 53.7 | 4.1 | -1.8 |
| fd_juice | close | pin $20k+ | 8-4 | 66.7 | 16.4 | 23.9 |
| fd_juice | close | pin $5-20k | 10-10 | 50.0 | 1.9 | -6.2 |
| fd_juice | close | pin <$5k | 19-10 | 65.5 | 15.8 | 20.3 |
| fd_juice | close | q4 | 22-26 | 45.8 | -3.6 | -16.0 |
| fd_juice | close | q4\|spread | 7-20 | 25.9 | -24.0 | -53.2 |
| fd_juice | close | q4\|total | 15-6 | 71.4 | 22.6 | 31.7 |
| follow_move+pin_price | close | 1h | 6-5 | 54.5 | 14.4 | 23.4 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -1.7 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -12.5 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-0 | 100.0 | 54.5 | 89.6 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 54.8 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-5 | 44.4 | 5.8 | 8.7 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.7 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.6 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -45.2 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 54.8 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 54.8 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -54.8 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.8 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 53.8 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 3.8 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-0 | 100.0 | 53.8 | 98.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-0 | 100.0 | 54.1 | 130.8 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -18.7 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -45.2 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-0 | 100.0 | 54.8 | 85.5 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -53.2 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 54.8 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.8 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.8 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 3.8 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.8 | 98.0 |
| pin_value | early | 1h | 50-49 | 50.5 | 0.9 | -6.1 |
| pin_value | early | 1h\|spread | 16-17 | 48.5 | -1.6 | -10.7 |
| pin_value | early | 1h\|total | 18-20 | 47.4 | -2.1 | -9.7 |
| pin_value | early | 1h\|tt | 16-12 | 57.1 | 8.0 | 4.0 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.5 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 47-43 | 52.2 | 2.7 | -3.3 |
| pin_price | early | 1h | 10-22 | 31.2 | -13.8 | -25.3 |
| pin_price | early | 1h\|ml | 4-10 | 28.6 | -11.0 | -15.6 |
| pin_price | early | 1h\|spread | 1-2 | 33.3 | -17.2 | -33.3 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 54.8 | 110.0 |
| pin_price | early | 1h\|tt | 4-10 | 28.6 | -20.9 | -43.0 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.6 | 130.6 |
| pin_price | early | pin <$5k | 7-22 | 24.1 | -20.6 | -41.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -54.8 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -54.8 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -54.8 | -100.0 |
| follow_move | early | 1h | 9-11 | 45.0 | -3.6 | -18.7 |
| follow_move | early | 1h\|ml | 5-5 | 50.0 | 2.9 | -17.9 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -2.4 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -15.4 | -32.0 |
| follow_move | early | 2h | 12-5 | 70.6 | 20.0 | 35.2 |
| follow_move | early | 2h\|ml | 7-2 | 77.8 | 22.9 | 49.0 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 29.8 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 3.8 | -5.7 |
| follow_move | early | pin <$5k | 9-10 | 47.4 | -2.0 | -14.5 |
| follow_move | early | q4 | 4-5-1 | 44.4 | -4.7 | -14.8 |
| follow_move | early | q4\|ml | 3-3-1 | 50.0 | 0.0 | -7.5 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.6 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 4.8 | 2.0 |
| fd_juice | early | 1h | 5-3 | 62.5 | 10.5 | 16.9 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -18.3 | -34.9 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 12.9 | 20.6 |
| fd_juice | early | 2h | 5-3 | 62.5 | 13.6 | 15.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 3-0 | 100.0 | 51.6 | 86.2 |
| fd_juice | early | 2h\|tt | 1-2 | 33.3 | -15.4 | -41.0 |
| fd_juice | early | pin <$5k | 4-3 | 57.1 | 5.1 | 7.4 |
| fd_juice | early | q4 | 1-0 | 100.0 | 54.8 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 54.8 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -35.4 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 46.2 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.2 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -46.2 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -54.8 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -35.4 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -54.8 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 46.2 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.2 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.2 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -35.4 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 46.2 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.2 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -46.2 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -54.8 | -100.0 |
