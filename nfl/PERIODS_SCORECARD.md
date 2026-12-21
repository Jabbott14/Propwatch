# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-21 15:36 UTC. 1094 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 766 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.5% (n=218)
- **total**: default side won 46.8% (n=267)
- **ml**: default side won 62.0% (n=263)
- **tt**: default side won 47.0% (n=321)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 48-55 | 46.6 | 49.4 | -2.8 | -14.3 | -13.9 | 0.15 | no edge shown yet |
| pin_price | 14-21 | 40.0 | 44.4 | -4.4 | -1.66 | -4.7 | -0.05 | keep collecting (35/40) |
| pin_lead | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 25-14-4 | 64.1 | 51.7 | 12.4 | +7.05 | 16.4 | -0.8 | keep collecting (39/40) |
| fd_juice | 8-10 | 44.4 | 50.7 | -6.3 | -2.91 | -16.2 | 0.67 | keep collecting (18/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 47.1 | -47.1 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | -1.0 | keep collecting (1/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 73-90 | 44.8 | 49.4 | -4.6 | -26.61 | -16.3 |  | DROP: below break-even |
| pin_price | 17-28 | 37.8 | 44.1 | -6.4 | -5.59 | -12.4 |  | DROP: below break-even |
| pin_lead | 7-5 | 58.3 | 49.8 | 8.5 | +1.56 | 13.0 |  | keep collecting (12/40) |
| follow_move | 287-239-15 | 54.6 | 50.4 | 4.2 | +22.56 | 4.2 |  | no edge shown yet |
| fd_juice | 92-90 | 50.5 | 49.6 | 1.0 | -12.71 | -7.0 |  | no edge shown yet |
| follow_move+pin_value | 3-5 | 37.5 | 50.9 | -13.4 | -2.42 | -30.3 |  | keep collecting (8/40) |
| fd_juice+pin_value | 4-1 | 80.0 | 47.8 | 32.2 | +2.6 | 52.0 |  | keep collecting (5/40) |
| follow_move+pin_price | 7-7 | 50.0 | 44.2 | 5.8 | +1.66 | 11.8 |  | keep collecting (14/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.5 | 4.5 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 2-1 | 66.7 | 50.1 | 16.6 | +0.82 | 27.3 |  | keep collecting (3/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 50.7 | 15.9 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_price | 18-29 | 38.3 | 44.8 | -6.6 | -4.53 | -9.6 | 0.03 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 44-33-5 | 57.1 | 50.1 | 7.1 | +5.53 | 6.7 | -0.54 | no edge shown yet |
| fd_juice | 17-15 | 53.1 | 50.4 | 2.7 | -0.22 | -0.7 | 0.5 | keep collecting (32/40) |
| follow_move+pin_price | 0-4 | 0.0 | 41.8 | -41.8 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.6 | -25.6 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.0 | 47.0 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 126-137 | 47.9 | 49.8 | -1.9 | -29.07 | -11.1 |  | no edge shown yet |
| pin_price | 22-40 | 35.5 | 43.9 | -8.5 | -12.46 | -20.1 |  | DROP: below break-even |
| pin_lead | 8-5 | 61.5 | 49.8 | 11.8 | +2.36 | 18.2 |  | keep collecting (13/40) |
| follow_move | 378-326-25 | 53.7 | 50.2 | 3.5 | +16.59 | 2.3 |  | no edge shown yet |
| fd_juice | 129-130 | 49.8 | 49.7 | 0.1 | -21.32 | -8.2 |  | no edge shown yet |
| follow_move+pin_price | 7-11 | 38.9 | 42.3 | -3.4 | -2.34 | -13.0 |  | keep collecting (18/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 50.9 | 24.1 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 4-6 | 40.0 | 50.9 | -10.9 | -2.5 | -24.9 |  | keep collecting (10/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 47.0 | -13.6 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 4-1 | 80.0 | 48.2 | 31.8 | +2.6 | 52.0 |  | keep collecting (5/40) |
| fd_juice+pin_lead | 2-1 | 66.7 | 49.8 | 16.8 | +0.82 | 27.3 |  | keep collecting (3/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 126-137 | 47.9 | -1.9 | -11.1 |
| pin_value | close | 1h\|spread | 34-47 | 42.0 | -8.1 | -22.8 |
| pin_value | close | 1h\|total | 38-37 | 50.7 | 0.8 | -5.9 |
| pin_value | close | 1h\|tt | 54-53 | 50.5 | 0.8 | -5.8 |
| pin_value | close | pin $20k+ | 27-41 | 39.7 | -10.5 | -27.1 |
| pin_value | close | pin $5-20k | 44-44 | 50.0 | 0.3 | -6.7 |
| pin_value | close | pin <$5k | 55-52 | 51.4 | 1.7 | -4.4 |
| pin_price | close | 1h | 22-40 | 35.5 | -8.5 | -20.1 |
| pin_price | close | 1h\|ml | 8-28 | 22.2 | -17.8 | -38.7 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.3 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.6 | 52.1 |
| pin_price | close | 1h\|tt | 7-9 | 43.8 | -5.5 | -12.7 |
| pin_price | close | pin $20k+ | 7-5 | 58.3 | 13.4 | 47.8 |
| pin_price | close | pin $5-20k | 9-28 | 24.3 | -17.4 | -46.2 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.2 | -8.6 |
| pin_lead | close | 1h | 8-5 | 61.5 | 11.8 | 18.2 |
| pin_lead | close | 1h\|spread | 2-2 | 50.0 | 0.0 | -30.0 |
| pin_lead | close | 1h\|total | 6-3 | 66.7 | 17.0 | 39.6 |
| pin_lead | close | pin $20k+ | 3-2 | 60.0 | 9.4 | 12.7 |
| pin_lead | close | pin $5-20k | 5-3 | 62.5 | 13.3 | 21.6 |
| follow_move | close | 1h | 140-134-5 | 51.1 | 0.6 | -3.2 |
| follow_move | close | 1h\|ml | 46-40-5 | 53.5 | 2.9 | -4.3 |
| follow_move | close | 1h\|spread | 26-20 | 56.5 | 6.7 | 10.8 |
| follow_move | close | 1h\|total | 23-24 | 48.9 | -2.2 | -6.7 |
| follow_move | close | 1h\|tt | 45-50 | 47.4 | -3.2 | -7.2 |
| follow_move | close | 2h | 168-122-4 | 57.9 | 8.0 | 11.0 |
| follow_move | close | 2h\|ml | 42-50-4 | 45.7 | -3.6 | -15.3 |
| follow_move | close | 2h\|spread | 25-18 | 58.1 | 8.2 | 12.6 |
| follow_move | close | 2h\|total | 43-19 | 69.4 | 19.0 | 32.4 |
| follow_move | close | 2h\|tt | 58-35 | 62.4 | 12.0 | 23.3 |
| follow_move | close | pin $20k+ | 35-27-2 | 56.5 | 5.6 | 7.7 |
| follow_move | close | pin $5-20k | 62-62-3 | 50.0 | -0.2 | -8.6 |
| follow_move | close | pin <$5k | 43-45 | 48.9 | -1.9 | -3.4 |
| follow_move | close | q4 | 70-70-16 | 50.0 | -0.1 | -4.4 |
| follow_move | close | q4\|ml | 33-44-16 | 42.9 | -7.0 | -17.6 |
| follow_move | close | q4\|spread | 4-8 | 33.3 | -16.5 | -35.4 |
| follow_move | close | q4\|total | 33-18 | 64.7 | 14.1 | 26.9 |
| fd_juice | close | 1h | 46-42 | 52.3 | 2.6 | -3.6 |
| fd_juice | close | 1h\|spread | 10-11 | 47.6 | -2.5 | -11.6 |
| fd_juice | close | 1h\|total | 12-11 | 52.2 | 2.9 | -1.8 |
| fd_juice | close | 1h\|tt | 24-20 | 54.5 | 4.9 | -0.6 |
| fd_juice | close | 2h | 51-56 | 47.7 | -2.1 | -12.2 |
| fd_juice | close | 2h\|spread | 10-16 | 38.5 | -11.5 | -27.8 |
| fd_juice | close | 2h\|total | 11-13 | 45.8 | -3.6 | -14.5 |
| fd_juice | close | 2h\|tt | 30-27 | 52.6 | 2.8 | -4.2 |
| fd_juice | close | pin $20k+ | 9-9 | 50.0 | 0.1 | -7.7 |
| fd_juice | close | pin $5-20k | 15-18 | 45.5 | -3.6 | -14.9 |
| fd_juice | close | pin <$5k | 22-15 | 59.5 | 9.4 | 8.6 |
| fd_juice | close | q4 | 32-32 | 50.0 | 0.4 | -7.9 |
| fd_juice | close | q4\|spread | 15-23 | 39.5 | -10.6 | -27.6 |
| fd_juice | close | q4\|total | 17-9 | 65.4 | 16.4 | 20.8 |
| follow_move+pin_price | close | 1h | 7-11 | 38.9 | -3.4 | -13.0 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.1 | 38.6 |
| follow_move+pin_value | close | 1h | 4-6 | 40.0 | -10.9 | -24.9 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.6 | -41.0 |
| fd_juice+pin_value | close | 1h | 4-1 | 80.0 | 31.8 | 52.0 |
| fd_juice+pin_lead | close | 1h | 2-1 | 66.7 | 16.8 | 27.3 |
| follow_move+pin_price | close | 1h\|ml | 4-9 | 30.8 | -9.1 | -24.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.5 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.1 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.5 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 0-1 | 0.0 | -49.5 | -100.0 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.1 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.6 | 24.7 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.0 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-2 | 50.0 | 1.5 | -0.9 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 3.0 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.0 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.2 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 10.1 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-2 | 66.7 | 22.7 | 53.8 |
| fd_juice+pin_lead | close | pin $20k+ | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.8 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.5 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 0-3 | 0.0 | -51.1 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 2-0 | 100.0 | 50.0 | 90.9 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.0 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.0 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 3.0 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.0 | 98.0 |
| pin_value | early | 1h | 72-77 | 48.3 | -1.4 | -10.6 |
| pin_value | early | 1h\|spread | 25-24 | 51.0 | 1.0 | -6.5 |
| pin_value | early | 1h\|total | 25-30 | 45.5 | -4.3 | -13.9 |
| pin_value | early | 1h\|tt | 22-23 | 48.9 | -0.5 | -11.1 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.8 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 69-71 | 49.3 | -0.4 | -9.1 |
| pin_price | early | 1h | 18-29 | 38.3 | -6.6 | -9.6 |
| pin_price | early | 1h\|ml | 8-15 | 34.8 | -5.3 | -3.0 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.9 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.2 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -16.0 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.1 | 130.6 |
| pin_price | early | pin <$5k | 15-29 | 34.1 | -10.5 | -19.2 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move | early | 1h | 14-16-1 | 46.7 | -3.3 | -16.4 |
| follow_move | early | 1h\|ml | 7-8-1 | 46.7 | -2.5 | -26.1 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.8 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 20-8-1 | 71.4 | 20.4 | 34.6 |
| follow_move | early | 2h\|ml | 10-4-1 | 71.4 | 16.3 | 31.2 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 36.5 | 62.0 |
| follow_move | early | 2h\|tt | 5-3 | 62.5 | 15.5 | 20.4 |
| follow_move | early | pin <$5k | 14-15-1 | 48.3 | -2.1 | -13.7 |
| follow_move | early | q4 | 10-9-3 | 52.6 | 3.7 | 2.7 |
| follow_move | early | q4\|ml | 6-7-3 | 46.2 | -2.9 | -8.3 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.5 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 31.9 | 58.6 |
| fd_juice | early | 1h | 7-9 | 43.8 | -7.2 | -17.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.1 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -1.6 | -3.5 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.4 | -20.0 |
| fd_juice | early | 2h | 8-5 | 61.5 | 12.0 | 13.6 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -16.8 | -36.4 |
| fd_juice | early | 2h\|total | 6-0 | 100.0 | 50.0 | 84.7 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.5 | -55.8 |
| fd_juice | early | pin <$5k | 6-9 | 40.0 | -11.0 | -23.9 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.6 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.6 | 25.8 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -41.8 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.6 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.0 | 100.0 |
| follow_move+pin_value | early | 1h | 0-2 | 0.0 | -50.1 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -38.0 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -49.5 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.7 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.0 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.0 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.0 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -41.8 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.6 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.0 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-2 | 0.0 | -50.1 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
