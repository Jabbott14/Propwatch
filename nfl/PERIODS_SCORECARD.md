# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-14 21:09 UTC. 929 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 601 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 48.4% (n=186)
- **total**: default side won 46.7% (n=225)
- **ml**: default side won 63.1% (n=222)
- **tt**: default side won 46.9% (n=275)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 36-41 | 46.8 | 49.1 | -2.3 | -10.53 | -13.7 | 0.1 | no edge shown yet |
| pin_price | 10-19 | 34.5 | 44.6 | -10.1 | -5.38 | -18.5 | -0.15 | keep collecting (29/40) |
| pin_lead | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 15-7-2 | 68.2 | 55.2 | 13.0 | +4.74 | 19.7 | -0.46 | keep collecting (22/40) |
| fd_juice | 4-4 | 50.0 | 50.3 | -0.3 | -0.43 | -5.4 | 1.12 | keep collecting (8/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 46.8 | -46.8 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-2 | 0.0 | 46.8 | -46.8 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 54-75 | 41.9 | 49.1 | -7.2 | -30.21 | -23.4 |  | DROP: below break-even |
| pin_price | 14-25 | 35.9 | 43.9 | -8.0 | -9.05 | -23.2 |  | keep collecting (39/40) |
| pin_lead | 2-1 | 66.7 | 49.6 | 17.1 | +0.91 | 30.3 |  | keep collecting (3/40) |
| follow_move | 232-177-11 | 56.7 | 50.5 | 6.2 | +34.97 | 8.3 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 78-69 | 53.1 | 49.5 | 3.6 | -4.15 | -2.8 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 51.2 | -1.2 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.4 | 28.6 | +1.69 | 42.2 |  | keep collecting (4/40) |
| follow_move+pin_price | 7-6 | 53.8 | 43.8 | 10.0 | +2.66 | 20.4 |  | keep collecting (13/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 44.9 | 5.1 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 47.8 | 52.2 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 60-63 | 48.8 | 49.6 | -0.8 | -12.06 | -9.8 | 0.07 | no edge shown yet |
| pin_price | 14-27 | 34.1 | 45.2 | -11.1 | -8.25 | -20.1 | -0.04 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 34-26-3 | 56.7 | 50.9 | 5.8 | +3.22 | 5.1 | -0.33 | no edge shown yet |
| fd_juice | 13-9 | 59.1 | 50.1 | 9.0 | +2.26 | 10.3 | 0.59 | keep collecting (22/40) |
| follow_move+pin_price | 0-4 | 0.0 | 41.0 | -41.0 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-2 | 33.3 | 49.5 | -16.1 | -1.38 | -46.1 | 0.33 | keep collecting (3/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.1 | 46.9 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 46.9 | -46.9 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 107-122 | 46.7 | 49.8 | -3.0 | -32.67 | -14.3 |  | DROP: below break-even |
| pin_price | 19-37 | 33.9 | 43.8 | -9.9 | -15.92 | -28.4 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 50.0 | 25.0 | +1.71 | 42.7 |  | keep collecting (4/40) |
| follow_move | 323-264-21 | 55.0 | 50.2 | 4.8 | +29.0 | 4.8 |  | no edge shown yet |
| fd_juice | 115-109 | 51.3 | 49.7 | 1.6 | -12.76 | -5.7 |  | no edge shown yet |
| follow_move+pin_price | 7-10 | 41.2 | 41.9 | -0.7 | -1.34 | -7.9 |  | keep collecting (17/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 51.6 | 48.4 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 51.4 | -1.4 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 46.8 | -13.5 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.8 | 28.2 | +1.69 | 42.2 |  | keep collecting (4/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 46.7 | 53.3 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 107-122 | 46.7 | -3.0 | -14.3 |
| pin_value | close | 1h\|spread | 30-42 | 41.7 | -8.6 | -23.7 |
| pin_value | close | 1h\|total | 33-33 | 50.0 | 0.3 | -7.4 |
| pin_value | close | 1h\|tt | 44-47 | 48.4 | -1.1 | -11.8 |
| pin_value | close | pin $20k+ | 24-40 | 37.5 | -12.9 | -31.4 |
| pin_value | close | pin $5-20k | 38-36 | 51.4 | 1.9 | -4.4 |
| pin_value | close | pin <$5k | 45-46 | 49.5 | -0.1 | -10.2 |
| pin_price | close | 1h | 19-37 | 33.9 | -9.9 | -28.4 |
| pin_price | close | 1h\|ml | 6-25 | 19.4 | -20.1 | -52.9 |
| pin_price | close | 1h\|spread | 2-2 | 50.0 | 0.8 | -2.3 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.7 | 52.1 |
| pin_price | close | 1h\|tt | 7-9 | 43.8 | -5.5 | -12.7 |
| pin_price | close | pin $20k+ | 5-4 | 55.6 | 10.3 | 24.8 |
| pin_price | close | pin $5-20k | 8-26 | 23.5 | -17.8 | -50.1 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.1 | -8.6 |
| pin_lead | close | 1h | 3-1 | 75.0 | 25.0 | 42.7 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 95.5 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 47.5 | 90.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 2.5 | -4.5 |
| follow_move | close | 1h | 126-103-4 | 55.0 | 4.6 | 4.9 |
| follow_move | close | 1h\|ml | 42-31-4 | 57.5 | 7.7 | 3.9 |
| follow_move | close | 1h\|spread | 24-15 | 61.5 | 11.9 | 20.5 |
| follow_move | close | 1h\|total | 20-19 | 51.3 | -0.2 | -1.8 |
| follow_move | close | 1h\|tt | 40-38 | 51.3 | 0.4 | 1.4 |
| follow_move | close | 2h | 141-101-4 | 58.3 | 8.2 | 11.3 |
| follow_move | close | 2h\|ml | 35-43-4 | 44.9 | -4.1 | -18.1 |
| follow_move | close | 2h\|spread | 21-15 | 58.3 | 8.3 | 13.0 |
| follow_move | close | 2h\|total | 35-16 | 68.6 | 18.0 | 32.3 |
| follow_move | close | 2h\|tt | 50-27 | 64.9 | 14.2 | 27.8 |
| follow_move | close | pin $20k+ | 35-18-1 | 66.0 | 15.1 | 25.8 |
| follow_move | close | pin $5-20k | 53-52-3 | 50.5 | 0.8 | -7.0 |
| follow_move | close | pin <$5k | 38-33 | 53.5 | 2.3 | 7.0 |
| follow_move | close | q4 | 56-60-13 | 48.3 | -2.0 | -7.9 |
| follow_move | close | q4\|ml | 27-37-13 | 42.2 | -7.8 | -19.7 |
| follow_move | close | q4\|spread | 4-7 | 36.4 | -13.2 | -29.6 |
| follow_move | close | q4\|total | 25-16 | 61.0 | 10.1 | 20.2 |
| fd_juice | close | 1h | 42-31 | 57.5 | 8.0 | 6.1 |
| fd_juice | close | 1h\|spread | 9-7 | 56.2 | 5.4 | 3.8 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.0 | 3.3 |
| fd_juice | close | 1h\|tt | 22-15 | 59.5 | 10.2 | 8.5 |
| fd_juice | close | 2h | 46-50 | 47.9 | -1.9 | -11.9 |
| fd_juice | close | 2h\|spread | 9-14 | 39.1 | -10.9 | -27.5 |
| fd_juice | close | 2h\|total | 10-11 | 47.6 | -1.9 | -11.1 |
| fd_juice | close | 2h\|tt | 27-25 | 51.9 | 2.0 | -5.3 |
| fd_juice | close | pin $20k+ | 9-6 | 60.0 | 9.4 | 10.7 |
| fd_juice | close | pin $5-20k | 13-15 | 46.4 | -2.2 | -13.5 |
| fd_juice | close | pin <$5k | 20-10 | 66.7 | 16.9 | 21.9 |
| fd_juice | close | q4 | 27-28 | 49.1 | -0.6 | -10.5 |
| fd_juice | close | q4\|spread | 11-20 | 35.5 | -14.6 | -36.2 |
| fd_juice | close | q4\|total | 16-8 | 66.7 | 17.5 | 22.6 |
| follow_move+pin_price | close | 1h | 7-10 | 41.2 | -0.7 | -7.9 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -1.4 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.5 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-1 | 75.0 | 28.2 | 42.2 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 53.3 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-8 | 33.3 | -5.8 | -18.5 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.7 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.6 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.7 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 53.3 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 53.3 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.3 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.1 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-2 | 50.0 | 1.5 | -0.9 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 3.1 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.1 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 48.4 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-1 | 80.0 | 35.5 | 84.6 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.0 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.7 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-1 | 66.7 | 19.9 | 23.6 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.5 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 53.3 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.1 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 53.1 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 3.1 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.1 | 98.0 |
| pin_value | early | 1h | 60-63 | 48.8 | -0.8 | -9.8 |
| pin_value | early | 1h\|spread | 20-22 | 47.6 | -2.4 | -12.6 |
| pin_value | early | 1h\|total | 22-24 | 47.8 | -1.6 | -9.2 |
| pin_value | early | 1h\|tt | 18-17 | 51.4 | 2.2 | -7.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.5 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 57-57 | 50.0 | 0.5 | -7.8 |
| pin_price | early | 1h | 14-27 | 34.1 | -11.1 | -20.1 |
| pin_price | early | 1h\|ml | 5-13 | 27.8 | -12.1 | -19.0 |
| pin_price | early | 1h\|spread | 2-2 | 50.0 | -0.8 | 1.3 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.3 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -16.0 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.1 | 130.6 |
| pin_price | early | pin <$5k | 11-27 | 28.9 | -16.0 | -32.0 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.3 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.3 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.3 | -100.0 |
| follow_move | early | 1h | 11-14 | 44.0 | -5.8 | -20.9 |
| follow_move | early | 1h\|ml | 6-7 | 46.2 | -2.8 | -25.8 |
| follow_move | early | 1h\|total | 3-2 | 60.0 | 8.0 | 21.2 |
| follow_move | early | 1h\|tt | 2-5 | 28.6 | -21.0 | -41.7 |
| follow_move | early | 2h | 16-6-1 | 72.7 | 20.6 | 34.4 |
| follow_move | early | 2h\|ml | 9-3-1 | 75.0 | 18.5 | 34.1 |
| follow_move | early | 2h\|total | 4-1 | 80.0 | 33.3 | 56.3 |
| follow_move | early | 2h\|tt | 3-2 | 60.0 | 13.1 | 13.4 |
| follow_move | early | pin <$5k | 11-13 | 45.8 | -4.5 | -17.6 |
| follow_move | early | q4 | 7-6-2 | 53.8 | 3.0 | 3.4 |
| follow_move | early | q4\|ml | 5-4-2 | 55.6 | 4.1 | 5.0 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.6 | -100.0 |
| follow_move | early | q4\|total | 2-1 | 66.7 | 17.8 | 32.2 |
| fd_juice | early | 1h | 5-5 | 50.0 | -0.8 | -6.5 |
| fd_juice | early | 1h\|spread | 2-1 | 66.7 | 17.2 | 26.2 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -17.8 | -34.9 |
| fd_juice | early | 1h\|tt | 2-2 | 50.0 | -1.5 | -9.6 |
| fd_juice | early | 2h | 7-4 | 63.6 | 13.9 | 17.5 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 5-0 | 100.0 | 49.3 | 85.0 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.5 | -55.8 |
| fd_juice | early | pin <$5k | 4-5 | 44.4 | -6.3 | -16.4 |
| fd_juice | early | q4 | 1-0 | 100.0 | 53.3 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 53.3 | 98.0 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -41.0 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-2 | 33.3 | -16.1 | -46.1 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.9 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -46.9 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.3 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -36.9 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -48.4 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.3 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-1 | 50.0 | 0.0 | -19.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.9 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.9 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.1 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -41.0 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-2 | 33.3 | -16.1 | -46.1 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.9 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -46.9 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.3 | -100.0 |
