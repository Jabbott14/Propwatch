# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-30 07:15 UTC. 1246 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 918 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 51.2% (n=252)
- **total**: default side won 45.8% (n=301)
- **ml**: default side won 62.9% (n=299)
- **tt**: default side won 46.3% (n=365)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 67-67 | 50.0 | 49.3 | 0.7 | -10.53 | -7.9 | 0.15 | no edge shown yet |
| pin_price | 16-26 | 38.1 | 43.1 | -5.0 | -4.48 | -10.7 | -0.17 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 26-15-5 | 63.4 | 51.4 | 12.0 | +6.96 | 15.1 | -0.77 | no edge shown yet |
| fd_juice | 8-10 | 44.4 | 51.0 | -6.5 | -2.91 | -16.2 | 0.67 | keep collecting (18/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-3 | 0.0 | 43.9 | -43.9 | -3.0 | -100.0 | -2.0 | keep collecting (3/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 50.8 | -50.8 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 1-1 | 50.0 | 50.7 | -0.7 | -0.09 | -4.5 | -1.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 89-107 | 45.4 | 49.2 | -3.8 | -30.9 | -15.8 |  | DROP: below break-even |
| pin_price | 19-35 | 35.2 | 43.1 | -7.9 | -10.7 | -19.8 |  | no edge shown yet |
| pin_lead | 8-7 | 53.3 | 50.2 | 3.2 | +0.47 | 3.1 |  | keep collecting (15/40) |
| follow_move | 334-280-19 | 54.4 | 50.4 | 4.0 | +23.6 | 3.7 |  | no edge shown yet |
| fd_juice | 118-116 | 50.4 | 49.4 | 1.1 | -16.47 | -7.0 |  | no edge shown yet |
| follow_move+pin_value | 4-5 | 44.4 | 51.9 | -7.5 | -1.51 | -16.8 |  | keep collecting (9/40) |
| fd_juice+pin_value | 5-2 | 71.4 | 48.0 | 23.5 | +2.43 | 34.7 |  | keep collecting (7/40) |
| follow_move+pin_price | 8-10 | 44.4 | 43.2 | 1.3 | -0.28 | -1.6 |  | keep collecting (18/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 44.7 | -11.4 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 51.0 | -1.0 | -0.27 | -4.5 |  | keep collecting (6/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 51.2 | 15.4 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_value | 91-89 | 50.6 | 49.7 | 0.9 | -12.06 | -6.7 | 0.12 | no edge shown yet |
| pin_price | 20-34 | 37.0 | 43.9 | -6.9 | -7.35 | -13.6 | -0.08 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 54.2 | -54.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 45-34-6 | 57.0 | 49.8 | 7.2 | +5.44 | 6.4 | -0.53 | no edge shown yet |
| fd_juice | 17-15 | 53.1 | 50.4 | 2.7 | -0.22 | -0.7 | 0.5 | keep collecting (32/40) |
| follow_move+pin_price | 0-5 | 0.0 | 40.4 | -40.4 | -5.0 | -100.0 | -1.34 | keep collecting (5/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 51.2 | -26.2 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.7 | 46.3 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 1-2 | 33.3 | 49.8 | -16.4 | -1.09 | -36.4 | -0.33 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.2 | -54.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 142-154 | 48.0 | 49.7 | -1.8 | -33.36 | -11.3 |  | DROP: below break-even |
| pin_price | 24-47 | 33.8 | 43.2 | -9.4 | -17.57 | -24.7 |  | no edge shown yet |
| pin_lead | 9-7 | 56.2 | 50.0 | 6.2 | +1.27 | 7.9 |  | keep collecting (16/40) |
| follow_move | 425-367-29 | 53.7 | 50.3 | 3.4 | +17.62 | 2.1 |  | no edge shown yet |
| fd_juice | 155-156 | 49.8 | 49.6 | 0.2 | -25.08 | -8.1 |  | no edge shown yet |
| follow_move+pin_price | 8-14 | 36.4 | 41.8 | -5.4 | -4.29 | -19.5 |  | keep collecting (22/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 50.7 | 24.3 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 5-6 | 45.5 | 51.5 | -6.1 | -1.59 | -14.4 |  | keep collecting (11/40) |
| fd_juice+pin_price | 1-3 | 25.0 | 46.2 | -21.2 | -2.23 | -55.8 |  | keep collecting (4/40) |
| fd_juice+pin_value | 5-2 | 71.4 | 48.3 | 23.1 | +2.43 | 34.7 |  | keep collecting (7/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.9 | -0.9 | -0.27 | -4.5 |  | keep collecting (6/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 142-154 | 48.0 | -1.8 | -11.3 |
| pin_value | close | 1h\|spread | 37-56 | 39.8 | -10.0 | -23.6 |
| pin_value | close | 1h\|total | 45-40 | 52.9 | 2.9 | -3.6 |
| pin_value | close | 1h\|tt | 60-58 | 50.8 | 1.3 | -7.1 |
| pin_value | close | pin $20k+ | 30-50 | 37.5 | -12.6 | -27.3 |
| pin_value | close | pin $5-20k | 51-47 | 52.0 | 2.4 | -4.7 |
| pin_value | close | pin <$5k | 61-57 | 51.7 | 2.1 | -5.8 |
| pin_price | close | 1h | 24-47 | 33.8 | -9.4 | -24.7 |
| pin_price | close | 1h\|ml | 8-33 | 19.5 | -19.5 | -46.2 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 9.3 | 18.2 |
| pin_price | close | 1h\|total | 4-2 | 66.7 | 18.1 | 26.7 |
| pin_price | close | 1h\|tt | 9-10 | 47.4 | -1.3 | -6.0 |
| pin_price | close | pin $20k+ | 7-8 | 46.7 | 3.3 | 18.2 |
| pin_price | close | pin $5-20k | 9-31 | 22.5 | -18.5 | -50.2 |
| pin_price | close | pin <$5k | 8-8 | 50.0 | 1.4 | -1.4 |
| pin_lead | close | 1h | 9-7 | 56.2 | 6.2 | 7.9 |
| pin_lead | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -21.5 |
| pin_lead | close | 1h\|total | 6-4 | 60.0 | 10.0 | 25.6 |
| pin_lead | close | pin $20k+ | 4-3 | 57.1 | 6.5 | 7.7 |
| pin_lead | close | pin $5-20k | 5-4 | 55.6 | 6.0 | 8.1 |
| follow_move | close | 1h | 160-150-6 | 51.6 | 0.9 | -2.3 |
| follow_move | close | 1h\|ml | 54-44-6 | 55.1 | 4.3 | -3.6 |
| follow_move | close | 1h\|spread | 30-21 | 58.8 | 8.5 | 11.3 |
| follow_move | close | 1h\|total | 27-29 | 48.2 | -3.0 | -4.2 |
| follow_move | close | 1h\|tt | 49-56 | 46.7 | -4.0 | -6.6 |
| follow_move | close | 2h | 184-139-5 | 57.0 | 7.0 | 8.7 |
| follow_move | close | 2h\|ml | 46-56-5 | 45.1 | -4.1 | -16.7 |
| follow_move | close | 2h\|spread | 28-20 | 58.3 | 8.3 | 13.2 |
| follow_move | close | 2h\|total | 47-24 | 66.2 | 16.0 | 26.7 |
| follow_move | close | 2h\|tt | 63-39 | 61.8 | 11.2 | 20.9 |
| follow_move | close | pin $20k+ | 44-30-2 | 59.5 | 8.5 | 9.6 |
| follow_move | close | pin $5-20k | 69-69-4 | 50.0 | -0.5 | -8.0 |
| follow_move | close | pin <$5k | 47-51 | 48.0 | -3.0 | -3.1 |
| follow_move | close | q4 | 81-78-18 | 50.9 | 1.1 | -2.2 |
| follow_move | close | q4\|ml | 41-50-18 | 45.1 | -4.2 | -12.8 |
| follow_move | close | q4\|spread | 4-10 | 28.6 | -21.8 | -44.6 |
| follow_move | close | q4\|total | 36-18 | 66.7 | 16.1 | 30.3 |
| fd_juice | close | 1h | 57-55 | 50.9 | 1.4 | -5.8 |
| fd_juice | close | 1h\|spread | 15-14 | 51.7 | 1.9 | -3.9 |
| fd_juice | close | 1h\|total | 12-14 | 46.2 | -3.2 | -13.2 |
| fd_juice | close | 1h\|tt | 30-27 | 52.6 | 3.2 | -3.5 |
| fd_juice | close | 2h | 62-63 | 49.6 | -0.1 | -8.8 |
| fd_juice | close | 2h\|spread | 13-18 | 41.9 | -7.9 | -21.7 |
| fd_juice | close | 2h\|total | 13-13 | 50.0 | 0.6 | -7.1 |
| fd_juice | close | 2h\|tt | 36-32 | 52.9 | 3.3 | -3.6 |
| fd_juice | close | pin $20k+ | 13-12 | 52.0 | 2.7 | -4.0 |
| fd_juice | close | pin $5-20k | 16-21 | 43.2 | -5.9 | -18.9 |
| fd_juice | close | pin <$5k | 28-22 | 56.0 | 6.1 | 2.9 |
| fd_juice | close | q4 | 36-38 | 48.6 | -1.1 | -10.1 |
| fd_juice | close | q4\|spread | 16-27 | 37.2 | -12.7 | -31.6 |
| fd_juice | close | q4\|total | 20-11 | 64.5 | 14.9 | 19.7 |
| follow_move+pin_price | close | 1h | 8-14 | 36.4 | -5.4 | -19.5 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.3 | 38.6 |
| follow_move+pin_value | close | 1h | 5-6 | 45.5 | -6.1 | -14.4 |
| fd_juice+pin_price | close | 1h | 1-3 | 25.0 | -21.2 | -55.8 |
| fd_juice+pin_value | close | 1h | 5-2 | 71.4 | 23.1 | 34.7 |
| fd_juice+pin_lead | close | 1h | 3-3 | 50.0 | -0.9 | -4.5 |
| follow_move+pin_price | close | 1h\|ml | 4-11 | 26.7 | -12.2 | -34.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 51.2 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.3 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.8 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 1-2 | 33.3 | -17.1 | -36.4 |
| fd_juice+pin_value | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -8.4 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -45.8 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.4 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-1 | 66.7 | 15.3 | 27.3 |
| follow_move+pin_value | close | 1h\|total | 1-1 | 50.0 | -4.2 | -4.5 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.3 | 24.7 |
| follow_move+pin_price | close | 1h\|total | 0-1 | 0.0 | -45.8 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.7 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 3-2 | 60.0 | 12.2 | 20.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-2 | 33.3 | -13.0 | -41.0 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.7 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.5 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 9.8 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-4 | 50.0 | 7.9 | 15.4 |
| fd_juice+pin_lead | close | pin $20k+ | 1-2 | 33.3 | -17.1 | -36.4 |
| fd_juice+pin_value | close | pin $20k+ | 1-1 | 50.0 | 0.0 | -8.4 |
| follow_move+pin_price | close | pin $5-20k | 2-10 | 16.7 | -24.1 | -62.2 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -45.8 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 27.0 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 1-3 | 25.0 | -27.1 | -52.3 |
| fd_juice+pin_lead | close | pin $5-20k | 2-1 | 66.7 | 15.3 | 27.3 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.7 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 2-0 | 100.0 | 53.7 | 97.2 |
| fd_juice+pin_price | close | pin <$5k | 1-2 | 33.3 | -13.0 | -41.0 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.7 | 98.0 |
| pin_value | early | 1h | 91-89 | 50.6 | 0.9 | -6.7 |
| pin_value | early | 1h\|spread | 31-32 | 49.2 | -0.6 | -9.5 |
| pin_value | early | 1h\|total | 35-31 | 53.0 | 3.3 | -0.2 |
| pin_value | early | 1h\|tt | 25-26 | 49.0 | -0.3 | -11.6 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -50.4 | -100.0 |
| pin_value | early | pin $5-20k | 6-4 | 60.0 | 10.0 | 14.2 |
| pin_value | early | pin <$5k | 85-82 | 50.9 | 1.3 | -6.3 |
| pin_price | early | 1h | 20-34 | 37.0 | -6.9 | -13.6 |
| pin_price | early | 1h\|ml | 8-19 | 29.6 | -9.4 | -17.4 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 10.2 | 21.0 |
| pin_price | early | 1h\|total | 1-1 | 50.0 | 4.2 | 5.0 |
| pin_price | early | 1h\|tt | 8-12 | 40.0 | -8.9 | -19.0 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.4 | 130.6 |
| pin_price | early | pin <$5k | 17-34 | 33.3 | -10.3 | -22.1 |
| pin_lead | early | 1h | 0-1 | 0.0 | -54.2 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -54.2 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -54.2 | -100.0 |
| follow_move | early | 1h | 15-17-1 | 46.9 | -2.7 | -15.7 |
| follow_move | early | 1h\|ml | 7-9-1 | 43.8 | -4.6 | -30.4 |
| follow_move | early | 1h\|spread | 1-0 | 100.0 | 51.2 | 90.9 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.4 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 20-8-1 | 71.4 | 20.6 | 34.6 |
| follow_move | early | 2h\|ml | 10-4-1 | 71.4 | 15.9 | 31.2 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 37.5 | 62.0 |
| follow_move | early | 2h\|tt | 5-3 | 62.5 | 16.2 | 20.4 |
| follow_move | early | pin <$5k | 15-16-1 | 48.4 | -1.6 | -13.1 |
| follow_move | early | q4 | 10-9-4 | 52.6 | 4.0 | 2.6 |
| follow_move | early | q4\|ml | 6-7-4 | 46.2 | -2.9 | -7.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -48.8 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 32.5 | 58.6 |
| fd_juice | early | 1h | 7-9 | 43.8 | -7.4 | -17.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.8 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -2.1 | -3.5 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.7 | -20.0 |
| fd_juice | early | 2h | 8-5 | 61.5 | 12.2 | 13.6 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -16.3 | -36.4 |
| fd_juice | early | 2h\|total | 6-0 | 100.0 | 50.0 | 84.7 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.2 | -55.8 |
| fd_juice | early | pin <$5k | 6-9 | 40.0 | -11.3 | -23.9 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.3 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.3 | 25.8 |
| follow_move+pin_price | early | 1h | 0-5 | 0.0 | -40.4 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -26.2 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.3 | 100.0 |
| follow_move+pin_value | early | 1h | 1-2 | 33.3 | -16.4 | -36.4 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -54.2 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-4 | 0.0 | -37.1 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -51.2 | -100.0 |
| follow_move+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.2 | 90.9 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -54.2 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -54.2 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.9 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.3 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.3 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.7 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-5 | 0.0 | -40.4 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -26.2 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.3 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 1-2 | 33.3 | -16.4 | -36.4 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -54.2 | -100.0 |
