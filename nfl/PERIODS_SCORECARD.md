# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-21 00:34 UTC. 1082 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 754 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 50.0% (n=216)
- **total**: default side won 46.6% (n=264)
- **ml**: default side won 62.5% (n=261)
- **tt**: default side won 46.7% (n=317)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 48-55 | 46.6 | 49.3 | -2.7 | -14.3 | -13.9 | 0.15 | no edge shown yet |
| pin_price | 14-21 | 40.0 | 43.9 | -3.9 | -1.66 | -4.7 | -0.05 | keep collecting (35/40) |
| pin_lead | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-14-3 | 60.0 | 52.8 | 7.2 | +2.61 | 6.9 | -0.71 | keep collecting (35/40) |
| fd_juice | 6-10 | 37.5 | 50.7 | -13.2 | -4.73 | -29.5 | 0.75 | keep collecting (16/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 47.1 | -47.1 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 50.3 | -50.3 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | -1.0 | keep collecting (1/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 71-90 | 44.1 | 49.3 | -5.2 | -27.97 | -17.4 |  | DROP: below break-even |
| pin_price | 17-28 | 37.8 | 43.8 | -6.0 | -5.59 | -12.4 |  | DROP: below break-even |
| pin_lead | 7-5 | 58.3 | 49.9 | 8.5 | +1.56 | 13.0 |  | keep collecting (12/40) |
| follow_move | 284-233-14 | 54.9 | 50.4 | 4.5 | +25.46 | 4.8 |  | no edge shown yet |
| fd_juice | 91-89 | 50.6 | 49.5 | 1.1 | -12.44 | -6.9 |  | no edge shown yet |
| follow_move+pin_value | 3-5 | 37.5 | 51.2 | -13.7 | -2.42 | -30.3 |  | keep collecting (8/40) |
| fd_juice+pin_value | 4-1 | 80.0 | 47.5 | 32.5 | +2.6 | 52.0 |  | keep collecting (5/40) |
| follow_move+pin_price | 7-7 | 50.0 | 43.9 | 6.1 | +1.66 | 11.8 |  | keep collecting (14/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.0 | 5.0 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 2-1 | 66.7 | 50.3 | 16.3 | +0.82 | 27.3 |  | keep collecting (3/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 50.8 | 15.8 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_value | 72-77 | 48.3 | 49.7 | -1.4 | -15.82 | -10.6 | 0.11 | no edge shown yet |
| pin_price | 18-29 | 38.3 | 44.6 | -6.3 | -4.53 | -9.6 | 0.03 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.4 | -53.4 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 40-33-4 | 54.8 | 50.5 | 4.3 | +1.09 | 1.4 | -0.48 | no edge shown yet |
| fd_juice | 15-15 | 50.0 | 50.5 | -0.5 | -2.03 | -6.8 | 0.53 | keep collecting (30/40) |
| follow_move+pin_price | 0-4 | 0.0 | 41.5 | -41.5 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.8 | -25.8 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.3 | 46.7 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.4 | -53.4 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 124-137 | 47.5 | 49.8 | -2.3 | -30.43 | -11.7 |  | DROP: below break-even |
| pin_price | 22-40 | 35.5 | 43.7 | -8.2 | -12.46 | -20.1 |  | DROP: below break-even |
| pin_lead | 8-5 | 61.5 | 49.7 | 11.8 | +2.36 | 18.2 |  | keep collecting (13/40) |
| follow_move | 375-320-24 | 54.0 | 50.2 | 3.7 | +19.49 | 2.7 |  | no edge shown yet |
| fd_juice | 128-129 | 49.8 | 49.7 | 0.1 | -21.05 | -8.2 |  | no edge shown yet |
| follow_move+pin_price | 7-11 | 38.9 | 42.0 | -3.1 | -2.34 | -13.0 |  | keep collecting (18/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 50.9 | 24.1 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 4-6 | 40.0 | 51.0 | -11.0 | -2.5 | -24.9 |  | keep collecting (10/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 46.7 | -13.3 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 4-1 | 80.0 | 48.0 | 32.0 | +2.6 | 52.0 |  | keep collecting (5/40) |
| fd_juice+pin_lead | 2-1 | 66.7 | 50.0 | 16.7 | +0.82 | 27.3 |  | keep collecting (3/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 124-137 | 47.5 | -2.3 | -11.7 |
| pin_value | close | 1h\|spread | 34-47 | 42.0 | -8.0 | -22.8 |
| pin_value | close | 1h\|total | 38-37 | 50.7 | 0.8 | -5.9 |
| pin_value | close | 1h\|tt | 52-53 | 49.5 | -0.1 | -7.2 |
| pin_value | close | pin $20k+ | 27-41 | 39.7 | -10.4 | -27.1 |
| pin_value | close | pin $5-20k | 44-44 | 50.0 | 0.4 | -6.7 |
| pin_value | close | pin <$5k | 53-52 | 50.5 | 0.8 | -5.8 |
| pin_price | close | 1h | 22-40 | 35.5 | -8.2 | -20.1 |
| pin_price | close | 1h\|ml | 8-28 | 22.2 | -17.4 | -38.7 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.0 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.7 | 52.1 |
| pin_price | close | 1h\|tt | 7-9 | 43.8 | -5.4 | -12.7 |
| pin_price | close | pin $20k+ | 7-5 | 58.3 | 13.5 | 47.8 |
| pin_price | close | pin $5-20k | 9-28 | 24.3 | -17.1 | -46.2 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.1 | -8.6 |
| pin_lead | close | 1h | 8-5 | 61.5 | 11.8 | 18.2 |
| pin_lead | close | 1h\|spread | 2-2 | 50.0 | 0.0 | -30.0 |
| pin_lead | close | 1h\|total | 6-3 | 66.7 | 17.0 | 39.6 |
| pin_lead | close | pin $20k+ | 3-2 | 60.0 | 9.3 | 12.7 |
| pin_lead | close | pin $5-20k | 5-3 | 62.5 | 13.4 | 21.6 |
| follow_move | close | 1h | 140-131-4 | 51.7 | 1.1 | -2.2 |
| follow_move | close | 1h\|ml | 46-40-4 | 53.5 | 2.9 | -4.4 |
| follow_move | close | 1h\|spread | 26-19 | 57.8 | 7.8 | 13.3 |
| follow_move | close | 1h\|total | 23-24 | 48.9 | -2.3 | -6.7 |
| follow_move | close | 1h\|tt | 45-48 | 48.4 | -2.2 | -5.2 |
| follow_move | close | 2h | 166-120-4 | 58.0 | 8.1 | 11.2 |
| follow_move | close | 2h\|ml | 42-49-4 | 46.2 | -2.9 | -14.4 |
| follow_move | close | 2h\|spread | 25-17 | 59.5 | 9.5 | 15.3 |
| follow_move | close | 2h\|total | 42-19 | 68.9 | 18.5 | 31.3 |
| follow_move | close | 2h\|tt | 57-35 | 62.0 | 11.5 | 22.3 |
| follow_move | close | pin $20k+ | 35-26-1 | 57.4 | 6.4 | 9.6 |
| follow_move | close | pin $5-20k | 62-62-3 | 50.0 | -0.2 | -8.6 |
| follow_move | close | pin <$5k | 43-43 | 50.0 | -0.9 | -1.1 |
| follow_move | close | q4 | 69-69-16 | 50.0 | -0.1 | -4.5 |
| follow_move | close | q4\|ml | 33-43-16 | 43.4 | -6.3 | -16.7 |
| follow_move | close | q4\|spread | 4-8 | 33.3 | -16.7 | -35.4 |
| follow_move | close | q4\|total | 32-18 | 64.0 | 13.3 | 25.4 |
| fd_juice | close | 1h | 46-41 | 52.9 | 3.3 | -2.4 |
| fd_juice | close | 1h\|spread | 10-11 | 47.6 | -2.4 | -11.6 |
| fd_juice | close | 1h\|total | 12-10 | 54.5 | 5.2 | 2.6 |
| fd_juice | close | 1h\|tt | 24-20 | 54.5 | 5.0 | -0.6 |
| fd_juice | close | 2h | 50-56 | 47.2 | -2.6 | -13.1 |
| fd_juice | close | 2h\|spread | 10-16 | 38.5 | -11.5 | -27.8 |
| fd_juice | close | 2h\|total | 11-13 | 45.8 | -3.6 | -14.5 |
| fd_juice | close | 2h\|tt | 29-27 | 51.8 | 1.9 | -5.6 |
| fd_juice | close | pin $20k+ | 9-8 | 52.9 | 3.1 | -2.3 |
| fd_juice | close | pin $5-20k | 15-18 | 45.5 | -3.5 | -14.9 |
| fd_juice | close | pin <$5k | 22-15 | 59.5 | 9.4 | 8.6 |
| fd_juice | close | q4 | 32-32 | 50.0 | 0.4 | -7.9 |
| fd_juice | close | q4\|spread | 15-23 | 39.5 | -10.5 | -27.6 |
| fd_juice | close | q4\|total | 17-9 | 65.4 | 16.4 | 20.8 |
| follow_move+pin_price | close | 1h | 7-11 | 38.9 | -3.1 | -13.0 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.1 | 38.6 |
| follow_move+pin_value | close | 1h | 4-6 | 40.0 | -11.0 | -24.9 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.3 | -41.0 |
| fd_juice+pin_value | close | 1h | 4-1 | 80.0 | 32.0 | 52.0 |
| fd_juice+pin_lead | close | 1h | 2-1 | 66.7 | 16.7 | 27.3 |
| follow_move+pin_price | close | 1h\|ml | 4-9 | 30.8 | -8.7 | -24.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 50.0 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.1 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.0 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 0-1 | 0.0 | -50.0 | -100.0 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.6 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.1 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.4 | -100.0 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.5 | 24.7 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.3 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-2 | 50.0 | 1.7 | -0.9 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 3.3 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.3 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.3 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 10.0 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-2 | 66.7 | 22.9 | 53.8 |
| fd_juice+pin_lead | close | pin $20k+ | 0-1 | 0.0 | -50.0 | -100.0 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.5 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.6 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.7 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 0-3 | 0.0 | -51.1 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 2-0 | 100.0 | 50.0 | 90.9 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.3 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.3 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 3.3 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.3 | 98.0 |
| pin_value | early | 1h | 72-77 | 48.3 | -1.4 | -10.6 |
| pin_value | early | 1h\|spread | 25-24 | 51.0 | 1.0 | -6.5 |
| pin_value | early | 1h\|total | 25-30 | 45.5 | -4.2 | -13.9 |
| pin_value | early | 1h\|tt | 22-23 | 48.9 | -0.4 | -11.1 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -50.0 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 69-71 | 49.3 | -0.4 | -9.1 |
| pin_price | early | 1h | 18-29 | 38.3 | -6.3 | -9.6 |
| pin_price | early | 1h\|ml | 8-15 | 34.8 | -4.9 | -3.0 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 10.0 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.4 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -15.9 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.1 | 130.6 |
| pin_price | early | pin <$5k | 15-29 | 34.1 | -10.2 | -19.2 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.4 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.4 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.4 | -100.0 |
| follow_move | early | 1h | 14-16 | 46.7 | -3.3 | -17.0 |
| follow_move | early | 1h\|ml | 7-8 | 46.7 | -2.5 | -27.8 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.7 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 18-8-1 | 69.2 | 17.6 | 28.6 |
| follow_move | early | 2h\|ml | 9-4-1 | 69.2 | 12.5 | 24.5 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 36.7 | 62.0 |
| follow_move | early | 2h\|tt | 4-3 | 57.1 | 10.5 | 8.2 |
| follow_move | early | pin <$5k | 14-15 | 48.3 | -2.1 | -14.1 |
| follow_move | early | q4 | 8-9-3 | 47.1 | -2.5 | -7.7 |
| follow_move | early | q4\|ml | 5-7-3 | 41.7 | -8.3 | -16.3 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.0 | -100.0 |
| follow_move | early | q4\|total | 3-1 | 75.0 | 26.7 | 47.7 |
| fd_juice | early | 1h | 6-9 | 40.0 | -10.9 | -24.9 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.0 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -1.7 | -3.5 |
| fd_juice | early | 1h\|tt | 2-4 | 33.3 | -17.8 | -39.7 |
| fd_juice | early | 2h | 7-5 | 58.3 | 8.6 | 7.7 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -16.7 | -36.4 |
| fd_juice | early | 2h\|total | 5-0 | 100.0 | 49.3 | 85.0 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.3 | -55.8 |
| fd_juice | early | pin <$5k | 5-9 | 35.7 | -15.2 | -32.6 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.5 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.5 | 25.8 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -41.5 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.8 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.7 | 100.0 |
| follow_move+pin_value | early | 1h | 0-2 | 0.0 | -50.0 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.4 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -37.5 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -50.0 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.4 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.4 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.8 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.7 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.7 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.3 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -41.5 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.8 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.7 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-2 | 0.0 | -50.0 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.4 | -100.0 |
