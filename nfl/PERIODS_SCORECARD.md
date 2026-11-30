# NFL period scorecard — halves, quarters, team totals

Generated 2026-11-30 03:33 UTC. 610 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 282 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 50.4% (n=119)
- **total**: default side won 45.5% (n=154)
- **ml**: default side won 69.0% (n=145)
- **tt**: default side won 48.9% (n=178)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 19-16 | 54.3 | 50.2 | 4.1 | +0.23 | 0.6 | 0.11 | keep collecting (35/40) |
| pin_price | 2-7 | 22.2 | 45.0 | -22.7 | -5.17 | -57.5 | 0.39 | keep collecting (9/40) |
| pin_lead | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 2-0 | 100.0 | 58.7 | 41.3 | +1.8 | 89.8 | -1.55 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 24-38 | 38.7 | 48.9 | -10.2 | -18.35 | -29.6 |  | DROP: below break-even |
| pin_price | 7-12 | 36.8 | 39.7 | -2.8 | -5.4 | -28.4 |  | keep collecting (19/40) |
| pin_lead | 1-1 | 50.0 | 49.9 | 0.1 | -0.09 | -4.5 |  | keep collecting (2/40) |
| follow_move | 118-82-4 | 59.0 | 51.3 | 7.7 | +22.46 | 11.0 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 32-30 | 51.6 | 48.9 | 2.7 | -2.53 | -4.1 |  | no edge shown yet |
| follow_move+pin_value | 2-3 | 40.0 | 50.7 | -10.7 | -1.29 | -25.8 |  | keep collecting (5/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 46.3 | 53.7 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_price | 5-1 | 83.3 | 43.1 | 40.3 | +3.88 | 64.6 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 46.8 | 53.2 | +0.77 | 76.9 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 46.3 | 53.7 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 43-38 | 53.1 | 50.1 | 3.0 | -1.3 | -1.6 | 0.06 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 45.4 | -16.8 | -8.04 | -38.3 | 0.3 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-19-1 | 52.5 | 47.9 | 4.6 | +0.28 | 0.7 | -0.31 | no edge shown yet |
| fd_juice | 9-5 | 64.3 | 49.1 | 15.2 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 31.0 | -31.0 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 51.1 | 48.9 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 51.1 | 48.9 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 77-85 | 47.5 | 49.9 | -2.3 | -20.81 | -12.8 |  | no edge shown yet |
| pin_price | 12-24 | 33.3 | 41.3 | -8.0 | -12.28 | -34.1 |  | keep collecting (36/40) |
| pin_lead | 2-1 | 66.7 | 48.5 | 18.2 | +0.71 | 23.6 |  | keep collecting (3/40) |
| follow_move | 209-169-14 | 55.3 | 50.4 | 4.9 | +16.49 | 4.2 |  | no edge shown yet |
| fd_juice | 69-70 | 49.6 | 49.6 | 0.0 | -11.14 | -8.0 |  | no edge shown yet |
| follow_move+pin_price | 5-5 | 50.0 | 38.6 | 11.4 | -0.13 | -1.3 |  | keep collecting (10/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 49.6 | 50.4 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 3-4 | 42.9 | 50.9 | -8.0 | -1.36 | -19.5 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 47.2 | 2.8 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 45.5 | 54.5 | +0.8 | 80.0 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 45.5 | 54.5 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 77-85 | 47.5 | -2.3 | -12.8 |
| pin_value | close | 1h\|spread | 20-29 | 40.8 | -9.1 | -26.4 |
| pin_value | close | 1h\|total | 23-24 | 48.9 | -0.8 | -8.1 |
| pin_value | close | 1h\|tt | 34-32 | 51.5 | 1.6 | -6.2 |
| pin_value | close | pin $20k+ | 14-25 | 35.9 | -14.2 | -35.8 |
| pin_value | close | pin $5-20k | 24-24 | 50.0 | 0.4 | -7.0 |
| pin_value | close | pin <$5k | 39-36 | 52.0 | 2.1 | -4.7 |
| pin_price | close | 1h | 12-24 | 33.3 | -8.0 | -34.1 |
| pin_price | close | 1h\|ml | 3-17 | 15.0 | -19.8 | -69.6 |
| pin_price | close | 1h\|spread | 1-1 | 50.0 | -0.4 | -4.5 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.3 | 42.4 |
| pin_price | close | 1h\|tt | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_price | close | pin $20k+ | 3-2 | 60.0 | 13.6 | 10.6 |
| pin_price | close | pin $5-20k | 4-17 | 19.0 | -17.0 | -61.2 |
| pin_price | close | pin <$5k | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_lead | close | 1h | 2-1 | 66.7 | 18.2 | 23.6 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 1-0 | 100.0 | 54.5 | 90.9 |
| pin_lead | close | pin $20k+ | 1-0 | 100.0 | 50.4 | 80.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 2.1 | -4.5 |
| follow_move | close | 1h | 83-65-3 | 56.1 | 5.5 | 6.5 |
| follow_move | close | 1h\|ml | 30-18-3 | 62.5 | 12.5 | 13.0 |
| follow_move | close | 1h\|spread | 16-9 | 64.0 | 13.9 | 26.1 |
| follow_move | close | 1h\|total | 10-11 | 47.6 | -5.6 | -13.7 |
| follow_move | close | 1h\|tt | 27-27 | 50.0 | -0.4 | -0.8 |
| follow_move | close | 2h | 93-63-2 | 59.6 | 9.8 | 12.7 |
| follow_move | close | 2h\|ml | 23-30-2 | 43.4 | -5.5 | -22.3 |
| follow_move | close | 2h\|spread | 14-9 | 60.9 | 10.8 | 17.2 |
| follow_move | close | 2h\|total | 25-9 | 73.5 | 23.0 | 42.1 |
| follow_move | close | 2h\|tt | 31-15 | 67.4 | 17.1 | 30.5 |
| follow_move | close | pin $20k+ | 20-8-1 | 71.4 | 18.6 | 30.3 |
| follow_move | close | pin $5-20k | 34-29-2 | 54.0 | 4.4 | 0.8 |
| follow_move | close | pin <$5k | 29-28 | 50.9 | 0.1 | 1.0 |
| follow_move | close | q4 | 33-41-9 | 44.6 | -6.4 | -16.1 |
| follow_move | close | q4\|ml | 15-23-9 | 39.5 | -11.5 | -26.7 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.7 | -34.8 |
| follow_move | close | q4\|total | 15-12 | 55.6 | 4.4 | 8.6 |
| fd_juice | close | 1h | 24-18 | 57.1 | 7.7 | 6.3 |
| fd_juice | close | 1h\|spread | 4-4 | 50.0 | 0.1 | -7.8 |
| fd_juice | close | 1h\|total | 9-8 | 52.9 | 3.7 | -0.7 |
| fd_juice | close | 1h\|tt | 11-6 | 64.7 | 15.2 | 19.9 |
| fd_juice | close | 2h | 31-33 | 48.4 | -1.3 | -10.3 |
| fd_juice | close | 2h\|spread | 6-9 | 40.0 | -10.1 | -24.9 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.4 | -12.1 |
| fd_juice | close | 2h\|tt | 18-16 | 52.9 | 3.1 | -3.0 |
| fd_juice | close | pin $20k+ | 4-2 | 66.7 | 16.8 | 22.9 |
| fd_juice | close | pin $5-20k | 8-10 | 44.4 | -4.2 | -16.8 |
| fd_juice | close | pin <$5k | 12-6 | 66.7 | 16.5 | 23.9 |
| fd_juice | close | q4 | 14-19 | 42.4 | -7.2 | -21.8 |
| fd_juice | close | q4\|spread | 3-13 | 18.8 | -31.2 | -65.8 |
| fd_juice | close | q4\|total | 11-6 | 64.7 | 15.5 | 19.5 |
| follow_move+pin_price | close | 1h | 5-5 | 50.0 | 11.4 | -1.3 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 50.4 | 80.0 |
| follow_move+pin_value | close | 1h | 3-4 | 42.9 | -8.0 | -19.5 |
| fd_juice+pin_price | close | 1h | 1-1 | 50.0 | 2.8 | -11.5 |
| fd_juice+pin_value | close | 1h | 1-0 | 100.0 | 54.5 | 80.0 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 54.5 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 3-5 | 37.5 | 1.7 | -24.0 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 50.4 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 2-2 | 50.0 | 0.2 | -7.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 49.6 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -45.5 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 1-0 | 100.0 | 54.5 | 80.0 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 54.5 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -54.5 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -1.1 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.1 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.1 | 76.9 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 50.4 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 2-1 | 66.7 | 16.8 | 23.6 |
| follow_move+pin_price | close | pin $20k+ | 3-0 | 100.0 | 49.9 | 84.3 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -14.4 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -45.5 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 1-0 | 100.0 | 54.5 | 80.0 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.1 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 54.5 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -1.1 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.1 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.1 | 76.9 |
| pin_value | early | 1h | 43-38 | 53.1 | 3.0 | -1.6 |
| pin_value | early | 1h\|spread | 15-13 | 53.6 | 3.6 | -1.2 |
| pin_value | early | 1h\|total | 14-16 | 46.7 | -3.6 | -11.5 |
| pin_value | early | 1h\|tt | 14-9 | 60.9 | 10.9 | 10.8 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -50.1 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 40-32 | 55.6 | 5.5 | 2.5 |
| pin_price | early | 1h | 6-15 | 28.6 | -16.8 | -38.3 |
| pin_price | early | 1h\|ml | 2-7 | 22.2 | -17.2 | -46.5 |
| pin_price | early | 1h\|spread | 0-1 | 0.0 | -50.4 | -100.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 54.5 | 110.0 |
| pin_price | early | 1h\|tt | 3-7 | 30.0 | -20.2 | -39.6 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.5 | 130.6 |
| pin_price | early | pin <$5k | 3-15 | 16.7 | -28.2 | -66.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -54.5 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -54.5 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -54.5 | -100.0 |
| follow_move | early | 1h | 8-10 | 44.4 | -3.8 | -17.7 |
| follow_move | early | 1h\|ml | 4-4 | 50.0 | 4.7 | -15.4 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -2.3 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -16.3 | -32.0 |
| follow_move | early | 2h | 10-5 | 66.7 | 16.9 | 31.2 |
| follow_move | early | 2h\|ml | 5-2 | 71.4 | 18.7 | 44.1 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 29.5 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 1.1 | -5.7 |
| follow_move | early | pin <$5k | 8-9 | 47.1 | -2.2 | -12.9 |
| follow_move | early | q4 | 3-4-1 | 42.9 | -0.4 | -15.0 |
| follow_move | early | q4\|ml | 2-2-1 | 50.0 | 9.5 | -4.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -49.6 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 4.5 | 2.0 |
| fd_juice | early | 1h | 4-3 | 57.1 | 6.7 | 5.7 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 0-2 | 0.0 | -50.0 | -100.0 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 15.5 | 20.6 |
| fd_juice | early | 2h | 4-2 | 66.7 | 18.6 | 21.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 2-0 | 100.0 | 54.5 | 81.7 |
| fd_juice | early | 2h\|tt | 1-1 | 50.0 | 1.1 | -11.5 |
| fd_juice | early | pin <$5k | 3-3 | 50.0 | -0.6 | -7.2 |
| fd_juice | early | q4 | 1-0 | 100.0 | 54.5 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 54.5 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -31.0 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 48.9 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 48.9 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -48.9 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -54.5 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -31.0 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -54.5 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 48.9 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 48.9 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -48.9 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -31.0 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 48.9 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 48.9 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -48.9 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -54.5 | -100.0 |
