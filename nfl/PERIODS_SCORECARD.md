# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-22 10:45 UTC. 1103 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 775 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.1% (n=220)
- **total**: default side won 46.8% (n=269)
- **ml**: default side won 61.9% (n=265)
- **tt**: default side won 47.2% (n=324)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 50-55 | 47.6 | 49.4 | -1.8 | -12.74 | -12.1 | 0.15 | no edge shown yet |
| pin_price | 14-21 | 40.0 | 44.5 | -4.5 | -1.66 | -4.7 | -0.05 | keep collecting (35/40) |
| pin_lead | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 25-14-4 | 64.1 | 51.7 | 12.4 | +7.05 | 16.4 | -0.8 | keep collecting (39/40) |
| fd_juice | 8-10 | 44.4 | 50.8 | -6.3 | -2.91 | -16.2 | 0.67 | keep collecting (18/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 47.0 | -47.0 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 49.9 | -49.9 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | -1.0 | keep collecting (1/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 74-90 | 45.1 | 49.5 | -4.3 | -25.92 | -15.8 |  | DROP: below break-even |
| pin_price | 18-29 | 38.3 | 44.1 | -5.8 | -5.53 | -11.8 |  | DROP: below break-even |
| pin_lead | 7-6 | 53.8 | 50.0 | 3.9 | +0.56 | 4.3 |  | keep collecting (13/40) |
| follow_move | 291-240-15 | 54.8 | 50.3 | 4.5 | +25.55 | 4.7 |  | no edge shown yet |
| fd_juice | 94-92 | 50.5 | 49.7 | 0.9 | -13.16 | -7.1 |  | no edge shown yet |
| follow_move+pin_value | 3-5 | 37.5 | 50.7 | -13.2 | -2.42 | -30.3 |  | keep collecting (8/40) |
| fd_juice+pin_value | 4-1 | 80.0 | 47.9 | 32.1 | +2.6 | 52.0 |  | keep collecting (5/40) |
| follow_move+pin_price | 8-7 | 53.3 | 44.4 | 9.0 | +2.72 | 18.1 |  | keep collecting (15/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.8 | 4.2 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 2-2 | 50.0 | 50.5 | -0.5 | -0.18 | -4.5 |  | keep collecting (4/40) |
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
| pin_value | 74-77 | 49.0 | 49.7 | -0.7 | -14.26 | -9.4 | 0.11 | no edge shown yet |
| pin_price | 18-29 | 38.3 | 44.9 | -6.6 | -4.53 | -9.6 | 0.03 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 44-33-5 | 57.1 | 50.1 | 7.0 | +5.53 | 6.7 | -0.54 | no edge shown yet |
| fd_juice | 17-15 | 53.1 | 50.4 | 2.7 | -0.22 | -0.7 | 0.5 | keep collecting (32/40) |
| follow_move+pin_price | 0-4 | 0.0 | 41.8 | -41.8 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.5 | -25.5 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 52.8 | 47.2 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-2 | 0.0 | 50.2 | -50.2 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 127-137 | 48.1 | 49.9 | -1.8 | -28.38 | -10.8 |  | no edge shown yet |
| pin_price | 23-41 | 35.9 | 43.9 | -8.0 | -12.4 | -19.4 |  | DROP: below break-even |
| pin_lead | 8-6 | 57.1 | 50.0 | 7.1 | +1.36 | 9.7 |  | keep collecting (14/40) |
| follow_move | 382-327-25 | 53.9 | 50.2 | 3.7 | +19.58 | 2.7 |  | no edge shown yet |
| fd_juice | 131-132 | 49.8 | 49.8 | 0.0 | -21.77 | -8.3 |  | no edge shown yet |
| follow_move+pin_price | 8-11 | 42.1 | 42.6 | -0.5 | -1.28 | -6.8 |  | keep collecting (19/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 51.0 | 24.0 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 4-6 | 40.0 | 50.8 | -10.8 | -2.5 | -24.9 |  | keep collecting (10/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 47.1 | -13.8 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 4-1 | 80.0 | 48.3 | 31.7 | +2.6 | 52.0 |  | keep collecting (5/40) |
| fd_juice+pin_lead | 2-2 | 50.0 | 50.6 | -0.6 | -0.18 | -4.5 |  | keep collecting (4/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 127-137 | 48.1 | -1.8 | -10.8 |
| pin_value | close | 1h\|spread | 34-47 | 42.0 | -8.2 | -22.8 |
| pin_value | close | 1h\|total | 38-37 | 50.7 | 0.8 | -5.9 |
| pin_value | close | 1h\|tt | 55-53 | 50.9 | 1.3 | -5.1 |
| pin_value | close | pin $20k+ | 27-41 | 39.7 | -10.5 | -27.1 |
| pin_value | close | pin $5-20k | 44-44 | 50.0 | 0.3 | -6.7 |
| pin_value | close | pin <$5k | 56-52 | 51.9 | 2.1 | -3.7 |
| pin_price | close | 1h | 23-41 | 35.9 | -8.0 | -19.4 |
| pin_price | close | 1h\|ml | 8-29 | 21.6 | -18.4 | -40.4 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.5 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.6 | 52.1 |
| pin_price | close | 1h\|tt | 8-9 | 47.1 | -2.1 | -5.7 |
| pin_price | close | pin $20k+ | 7-5 | 58.3 | 13.5 | 47.8 |
| pin_price | close | pin $5-20k | 9-29 | 23.7 | -18.0 | -47.6 |
| pin_price | close | pin <$5k | 7-7 | 50.0 | 0.8 | -0.4 |
| pin_lead | close | 1h | 8-6 | 57.1 | 7.1 | 9.7 |
| pin_lead | close | 1h\|spread | 2-2 | 50.0 | 0.0 | -30.0 |
| pin_lead | close | 1h\|total | 6-4 | 60.0 | 10.0 | 25.6 |
| pin_lead | close | pin $20k+ | 3-2 | 60.0 | 9.4 | 12.7 |
| pin_lead | close | pin $5-20k | 5-4 | 55.6 | 5.9 | 8.1 |
| follow_move | close | 1h | 142-135-5 | 51.3 | 0.7 | -3.1 |
| follow_move | close | 1h\|ml | 47-40-5 | 54.0 | 3.3 | -4.1 |
| follow_move | close | 1h\|spread | 26-20 | 56.5 | 6.8 | 10.8 |
| follow_move | close | 1h\|total | 23-24 | 48.9 | -2.2 | -6.7 |
| follow_move | close | 1h\|tt | 46-51 | 47.4 | -3.1 | -7.0 |
| follow_move | close | 2h | 169-122-4 | 58.1 | 8.1 | 11.3 |
| follow_move | close | 2h\|ml | 42-50-4 | 45.7 | -3.6 | -15.3 |
| follow_move | close | 2h\|spread | 26-18 | 59.1 | 9.1 | 14.4 |
| follow_move | close | 2h\|total | 43-19 | 69.4 | 19.0 | 32.4 |
| follow_move | close | 2h\|tt | 58-35 | 62.4 | 12.0 | 23.3 |
| follow_move | close | pin $20k+ | 35-27-2 | 56.5 | 5.7 | 7.7 |
| follow_move | close | pin $5-20k | 63-62-3 | 50.4 | 0.1 | -8.3 |
| follow_move | close | pin <$5k | 44-46 | 48.9 | -1.8 | -3.3 |
| follow_move | close | q4 | 71-70-16 | 50.4 | 0.3 | -3.2 |
| follow_move | close | q4\|ml | 34-44-16 | 43.6 | -6.1 | -15.5 |
| follow_move | close | q4\|spread | 4-8 | 33.3 | -16.4 | -35.4 |
| follow_move | close | q4\|total | 33-18 | 64.7 | 14.1 | 26.9 |
| fd_juice | close | 1h | 46-44 | 51.1 | 1.4 | -5.7 |
| fd_juice | close | 1h\|spread | 10-12 | 45.5 | -4.8 | -15.6 |
| fd_juice | close | 1h\|total | 12-12 | 50.0 | 0.5 | -5.9 |
| fd_juice | close | 1h\|tt | 24-20 | 54.5 | 4.9 | -0.6 |
| fd_juice | close | 2h | 53-56 | 48.6 | -1.2 | -10.6 |
| fd_juice | close | 2h\|spread | 10-16 | 38.5 | -11.5 | -27.8 |
| fd_juice | close | 2h\|total | 12-13 | 48.0 | -1.6 | -10.9 |
| fd_juice | close | 2h\|tt | 31-27 | 53.4 | 3.5 | -2.8 |
| fd_juice | close | pin $20k+ | 9-10 | 47.4 | -2.6 | -12.6 |
| fd_juice | close | pin $5-20k | 15-19 | 44.1 | -5.1 | -17.4 |
| fd_juice | close | pin <$5k | 22-15 | 59.5 | 9.4 | 8.6 |
| fd_juice | close | q4 | 32-32 | 50.0 | 0.3 | -7.9 |
| fd_juice | close | q4\|spread | 15-23 | 39.5 | -10.6 | -27.6 |
| fd_juice | close | q4\|total | 17-9 | 65.4 | 16.4 | 20.8 |
| follow_move+pin_price | close | 1h | 8-11 | 42.1 | -0.5 | -6.8 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.0 | 38.6 |
| follow_move+pin_value | close | 1h | 4-6 | 40.0 | -10.8 | -24.9 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.8 | -41.0 |
| fd_juice+pin_value | close | 1h | 4-1 | 80.0 | 31.7 | 52.0 |
| fd_juice+pin_lead | close | 1h | 2-2 | 50.0 | -0.6 | -4.5 |
| follow_move+pin_price | close | 1h\|ml | 4-9 | 30.8 | -9.2 | -24.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.1 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.0 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.9 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 0-1 | 0.0 | -49.1 | -100.0 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.1 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-1 | 66.7 | 15.6 | 27.3 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.6 | 24.7 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -2.8 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 3-2 | 60.0 | 11.7 | 20.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 2.8 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 2.8 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.0 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 10.2 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-2 | 66.7 | 22.8 | 53.8 |
| fd_juice+pin_lead | close | pin $20k+ | 0-1 | 0.0 | -49.1 | -100.0 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.9 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.5 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 0-3 | 0.0 | -51.1 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 2-1 | 66.7 | 15.6 | 27.3 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -2.8 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 2-0 | 100.0 | 52.8 | 97.2 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 2.8 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 52.8 | 98.0 |
| pin_value | early | 1h | 74-77 | 49.0 | -0.7 | -9.4 |
| pin_value | early | 1h\|spread | 25-24 | 51.0 | 0.9 | -6.5 |
| pin_value | early | 1h\|total | 26-30 | 46.4 | -3.2 | -12.1 |
| pin_value | early | 1h\|tt | 23-23 | 50.0 | 0.6 | -9.3 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.7 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 71-71 | 50.0 | 0.3 | -7.8 |
| pin_price | early | 1h | 18-29 | 38.3 | -6.6 | -9.6 |
| pin_price | early | 1h\|ml | 8-15 | 34.8 | -5.4 | -3.0 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.8 | 21.0 |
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
| follow_move | early | 2h\|tt | 5-3 | 62.5 | 15.3 | 20.4 |
| follow_move | early | pin <$5k | 14-15-1 | 48.3 | -2.1 | -13.7 |
| follow_move | early | q4 | 10-9-3 | 52.6 | 3.7 | 2.7 |
| follow_move | early | q4\|ml | 6-7-3 | 46.2 | -2.9 | -8.3 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.9 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 31.9 | 58.6 |
| fd_juice | early | 1h | 7-9 | 43.8 | -7.2 | -17.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.2 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -1.6 | -3.5 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.3 | -20.0 |
| fd_juice | early | 2h | 8-5 | 61.5 | 11.9 | 13.6 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -17.0 | -36.4 |
| fd_juice | early | 2h\|total | 6-0 | 100.0 | 50.0 | 84.7 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.6 | -55.8 |
| fd_juice | early | pin <$5k | 6-9 | 40.0 | -11.0 | -23.9 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.6 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.6 | 25.8 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -41.8 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.5 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.2 | 100.0 |
| follow_move+pin_value | early | 1h | 0-2 | 0.0 | -50.2 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -38.1 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -49.1 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.6 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.2 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.2 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -52.8 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -41.8 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.5 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.2 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-2 | 0.0 | -50.2 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
