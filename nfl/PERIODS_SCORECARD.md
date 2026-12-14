# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-14 01:08 UTC. 917 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 589 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 48.4% (n=184)
- **total**: default side won 45.9% (n=222)
- **ml**: default side won 63.0% (n=219)
- **tt**: default side won 46.5% (n=271)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 34-41 | 45.3 | 48.9 | -3.6 | -12.09 | -16.1 | 0.07 | no edge shown yet |
| pin_price | 9-19 | 32.1 | 44.4 | -12.3 | -6.42 | -22.9 | -0.16 | keep collecting (28/40) |
| pin_lead | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 15-7-2 | 68.2 | 55.2 | 13.0 | +4.74 | 19.7 | -0.46 | keep collecting (22/40) |
| fd_juice | 4-4 | 50.0 | 50.8 | -0.8 | -0.43 | -5.4 | 1.12 | keep collecting (8/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 47.2 | -47.2 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-2 | 0.0 | 46.5 | -46.5 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 53-74 | 41.7 | 48.8 | -7.1 | -30.12 | -23.7 |  | DROP: below break-even |
| pin_price | 14-24 | 36.8 | 43.8 | -7.0 | -8.05 | -21.2 |  | keep collecting (38/40) |
| pin_lead | 2-1 | 66.7 | 49.6 | 17.1 | +0.91 | 30.3 |  | keep collecting (3/40) |
| follow_move | 225-174-11 | 56.4 | 50.7 | 5.7 | +31.69 | 7.7 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 76-69 | 52.4 | 49.4 | 3.0 | -6.27 | -4.3 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 51.5 | -1.5 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 45.4 | 29.6 | +1.69 | 42.2 |  | keep collecting (4/40) |
| follow_move+pin_price | 7-5 | 58.3 | 43.7 | 14.6 | +3.66 | 30.5 |  | keep collecting (12/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 44.2 | 5.8 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 46.7 | 53.3 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 58-63 | 47.9 | 49.5 | -1.6 | -13.62 | -11.3 | 0.05 | no edge shown yet |
| pin_price | 13-27 | 32.5 | 45.2 | -12.7 | -9.29 | -23.2 | -0.04 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 34-26-3 | 56.7 | 50.8 | 5.9 | +3.22 | 5.1 | -0.33 | no edge shown yet |
| fd_juice | 13-9 | 59.1 | 50.1 | 9.0 | +2.26 | 10.3 | 0.59 | keep collecting (22/40) |
| follow_move+pin_price | 0-4 | 0.0 | 41.1 | -41.1 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-2 | 33.3 | 49.5 | -16.1 | -1.38 | -46.1 | 0.33 | keep collecting (3/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.5 | 46.5 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 46.5 | -46.5 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 106-121 | 46.7 | 49.7 | -3.0 | -32.58 | -14.4 |  | DROP: below break-even |
| pin_price | 19-36 | 34.5 | 43.8 | -9.2 | -14.92 | -27.1 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 50.0 | 25.0 | +1.71 | 42.7 |  | keep collecting (4/40) |
| follow_move | 316-261-21 | 54.8 | 50.3 | 4.5 | +25.72 | 4.3 |  | no edge shown yet |
| fd_juice | 113-109 | 50.9 | 49.6 | 1.3 | -14.88 | -6.7 |  | no edge shown yet |
| follow_move+pin_price | 7-9 | 43.8 | 41.5 | 2.2 | -0.34 | -2.2 |  | keep collecting (16/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 51.6 | 48.4 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 51.6 | -1.6 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 46.3 | -13.0 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.2 | 28.8 | +1.69 | 42.2 |  | keep collecting (4/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.9 | 54.1 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 106-121 | 46.7 | -3.0 | -14.4 |
| pin_value | close | 1h\|spread | 29-42 | 40.8 | -9.4 | -25.3 |
| pin_value | close | 1h\|total | 33-32 | 50.8 | 1.2 | -6.0 |
| pin_value | close | 1h\|tt | 44-47 | 48.4 | -1.0 | -11.8 |
| pin_value | close | pin $20k+ | 23-39 | 37.1 | -13.2 | -32.3 |
| pin_value | close | pin $5-20k | 38-36 | 51.4 | 2.0 | -4.4 |
| pin_value | close | pin <$5k | 45-46 | 49.5 | -0.0 | -10.2 |
| pin_price | close | 1h | 19-36 | 34.5 | -9.2 | -27.1 |
| pin_price | close | 1h\|ml | 6-25 | 19.4 | -20.2 | -52.9 |
| pin_price | close | 1h\|spread | 2-2 | 50.0 | 0.8 | -2.3 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.8 | 52.1 |
| pin_price | close | 1h\|tt | 7-8 | 46.7 | -2.6 | -6.9 |
| pin_price | close | pin $20k+ | 5-4 | 55.6 | 10.3 | 24.8 |
| pin_price | close | pin $5-20k | 8-25 | 24.2 | -17.0 | -48.6 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.0 | -8.6 |
| pin_lead | close | 1h | 3-1 | 75.0 | 25.0 | 42.7 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 95.5 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 47.2 | 90.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 2.8 | -4.5 |
| follow_move | close | 1h | 125-100-4 | 55.6 | 5.0 | 5.9 |
| follow_move | close | 1h\|ml | 42-30-4 | 58.3 | 8.7 | 5.2 |
| follow_move | close | 1h\|spread | 24-14 | 63.2 | 13.5 | 23.7 |
| follow_move | close | 1h\|total | 19-19 | 50.0 | -1.9 | -4.2 |
| follow_move | close | 1h\|tt | 40-37 | 51.9 | 0.9 | 2.8 |
| follow_move | close | 2h | 137-101-4 | 57.6 | 7.5 | 10.0 |
| follow_move | close | 2h\|ml | 34-43-4 | 44.2 | -4.7 | -19.4 |
| follow_move | close | 2h\|spread | 21-15 | 58.3 | 8.3 | 13.0 |
| follow_move | close | 2h\|total | 34-16 | 68.0 | 17.2 | 31.2 |
| follow_move | close | 2h\|tt | 48-27 | 64.0 | 13.0 | 26.1 |
| follow_move | close | pin $20k+ | 34-16-1 | 68.0 | 17.2 | 29.5 |
| follow_move | close | pin $5-20k | 53-51-3 | 51.0 | 1.2 | -6.1 |
| follow_move | close | pin <$5k | 38-33 | 53.5 | 2.2 | 7.0 |
| follow_move | close | q4 | 54-60-13 | 47.4 | -2.9 | -9.4 |
| follow_move | close | q4\|ml | 26-37-13 | 41.3 | -8.5 | -21.0 |
| follow_move | close | q4\|spread | 4-7 | 36.4 | -13.2 | -29.6 |
| follow_move | close | q4\|total | 24-16 | 60.0 | 8.8 | 18.3 |
| fd_juice | close | 1h | 41-31 | 56.9 | 7.5 | 4.9 |
| fd_juice | close | 1h\|spread | 9-7 | 56.2 | 5.4 | 3.8 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.2 | 3.3 |
| fd_juice | close | 1h\|tt | 21-15 | 58.3 | 9.1 | 6.3 |
| fd_juice | close | 2h | 46-50 | 47.9 | -1.9 | -11.9 |
| fd_juice | close | 2h\|spread | 9-14 | 39.1 | -10.9 | -27.5 |
| fd_juice | close | 2h\|total | 10-11 | 47.6 | -1.8 | -11.1 |
| fd_juice | close | 2h\|tt | 27-25 | 51.9 | 2.1 | -5.3 |
| fd_juice | close | pin $20k+ | 9-6 | 60.0 | 9.4 | 10.7 |
| fd_juice | close | pin $5-20k | 12-15 | 44.4 | -4.0 | -17.3 |
| fd_juice | close | pin <$5k | 20-10 | 66.7 | 16.9 | 21.9 |
| fd_juice | close | q4 | 26-28 | 48.1 | -1.5 | -13.0 |
| fd_juice | close | q4\|spread | 10-20 | 33.3 | -16.8 | -41.5 |
| fd_juice | close | q4\|total | 16-8 | 66.7 | 17.7 | 22.6 |
| follow_move+pin_price | close | 1h | 7-9 | 43.8 | 2.2 | -2.2 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -1.6 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.0 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-1 | 75.0 | 28.8 | 42.2 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 54.1 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-8 | 33.3 | -5.8 | -18.5 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.7 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.6 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -45.9 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 54.1 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 54.1 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -54.1 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.5 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-1 | 66.7 | 17.8 | 32.2 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 3.5 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.5 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-1 | 80.0 | 35.5 | 84.6 |
| follow_move+pin_price | close | pin $5-20k | 2-8 | 20.0 | -19.6 | -54.6 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -45.9 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-1 | 66.7 | 20.5 | 23.6 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.8 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 54.1 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.5 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.5 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 3.5 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.5 | 98.0 |
| pin_value | early | 1h | 58-63 | 47.9 | -1.6 | -11.3 |
| pin_value | early | 1h\|spread | 20-22 | 47.6 | -2.4 | -12.6 |
| pin_value | early | 1h\|total | 21-24 | 46.7 | -2.7 | -11.3 |
| pin_value | early | 1h\|tt | 17-17 | 50.0 | 0.8 | -9.6 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.5 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 55-57 | 49.1 | -0.4 | -9.4 |
| pin_price | early | 1h | 13-27 | 32.5 | -12.7 | -23.2 |
| pin_price | early | 1h\|ml | 5-13 | 27.8 | -12.1 | -19.0 |
| pin_price | early | 1h\|spread | 2-2 | 50.0 | -0.8 | 1.3 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 54.1 | 110.0 |
| pin_price | early | 1h\|tt | 5-12 | 29.4 | -20.0 | -41.3 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.4 | 130.6 |
| pin_price | early | pin <$5k | 10-27 | 27.0 | -17.9 | -35.7 |
| pin_lead | early | 1h | 0-1 | 0.0 | -54.1 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -54.1 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -54.1 | -100.0 |
| follow_move | early | 1h | 11-14 | 44.0 | -5.8 | -20.9 |
| follow_move | early | 1h\|ml | 6-7 | 46.2 | -2.8 | -25.8 |
| follow_move | early | 1h\|total | 3-2 | 60.0 | 7.6 | 21.2 |
| follow_move | early | 1h\|tt | 2-5 | 28.6 | -20.9 | -41.7 |
| follow_move | early | 2h | 16-6-1 | 72.7 | 20.9 | 34.4 |
| follow_move | early | 2h\|ml | 9-3-1 | 75.0 | 18.5 | 34.1 |
| follow_move | early | 2h\|total | 4-1 | 80.0 | 34.1 | 56.3 |
| follow_move | early | 2h\|tt | 3-2 | 60.0 | 13.5 | 13.4 |
| follow_move | early | pin <$5k | 11-13 | 45.8 | -4.5 | -17.6 |
| follow_move | early | q4 | 7-6-2 | 53.8 | 3.0 | 3.4 |
| follow_move | early | q4\|ml | 5-4-2 | 55.6 | 4.1 | 5.0 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.6 | -100.0 |
| follow_move | early | q4\|total | 2-1 | 66.7 | 18.0 | 32.2 |
| fd_juice | early | 1h | 5-5 | 50.0 | -0.9 | -6.5 |
| fd_juice | early | 1h\|spread | 2-1 | 66.7 | 17.2 | 26.2 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -18.0 | -34.9 |
| fd_juice | early | 1h\|tt | 2-2 | 50.0 | -1.8 | -9.6 |
| fd_juice | early | 2h | 7-4 | 63.6 | 13.9 | 17.5 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 5-0 | 100.0 | 49.2 | 85.0 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.2 | -55.8 |
| fd_juice | early | pin <$5k | 4-5 | 44.4 | -6.4 | -16.4 |
| fd_juice | early | q4 | 1-0 | 100.0 | 54.1 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 54.1 | 98.0 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -41.1 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-2 | 33.3 | -16.1 | -46.1 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.5 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -46.5 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -54.1 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -37.0 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -48.4 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -54.1 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-1 | 50.0 | 0.0 | -19.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.5 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.5 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.5 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -41.1 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-2 | 33.3 | -16.1 | -46.1 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.5 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -46.5 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -54.1 | -100.0 |
