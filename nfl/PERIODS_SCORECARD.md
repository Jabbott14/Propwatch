# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-18 05:53 UTC. 941 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 613 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.2% (n=189)
- **total**: default side won 46.5% (n=228)
- **ml**: default side won 63.6% (n=225)
- **tt**: default side won 47.1% (n=278)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 37-41 | 47.4 | 49.0 | -1.6 | -9.65 | -12.4 | 0.1 | no edge shown yet |
| pin_price | 11-19 | 36.7 | 44.4 | -7.8 | -4.38 | -14.6 | -0.15 | keep collecting (30/40) |
| pin_lead | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 16-9-2 | 64.0 | 53.8 | 10.2 | +3.84 | 14.2 | -0.34 | keep collecting (25/40) |
| fd_juice | 5-6 | 45.5 | 50.3 | -4.8 | -1.64 | -14.9 | 0.82 | keep collecting (11/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 46.3 | -46.3 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-2 | 0.0 | 47.6 | -47.6 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 56-76 | 42.4 | 48.9 | -6.5 | -29.14 | -22.1 |  | DROP: below break-even |
| pin_price | 15-25 | 37.5 | 43.8 | -6.3 | -8.05 | -20.1 |  | DROP: below break-even |
| pin_lead | 2-1 | 66.7 | 50.0 | 16.7 | +0.91 | 30.3 |  | keep collecting (3/40) |
| follow_move | 235-183-11 | 56.2 | 50.5 | 5.7 | +32.12 | 7.5 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 78-72 | 52.0 | 49.5 | 2.5 | -7.15 | -4.8 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 51.2 | -1.2 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.4 | 28.6 | +1.69 | 42.2 |  | keep collecting (4/40) |
| follow_move+pin_price | 7-6 | 53.8 | 43.6 | 10.2 | +2.66 | 20.4 |  | keep collecting (13/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.3 | 4.7 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 61-63 | 49.2 | 49.5 | -0.3 | -11.17 | -9.0 | 0.07 | no edge shown yet |
| pin_price | 15-27 | 35.7 | 45.1 | -9.4 | -7.25 | -17.3 | -0.04 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 35-28-3 | 55.6 | 50.4 | 5.2 | +2.32 | 3.5 | -0.28 | no edge shown yet |
| fd_juice | 14-11 | 56.0 | 50.2 | 5.8 | +1.06 | 4.2 | 0.52 | keep collecting (25/40) |
| follow_move+pin_price | 0-4 | 0.0 | 40.6 | -40.6 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-2 | 33.3 | 49.7 | -16.4 | -1.38 | -46.1 | 0.33 | keep collecting (3/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 52.9 | 47.1 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 47.1 | -47.1 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 109-123 | 47.0 | 49.7 | -2.7 | -31.6 | -13.6 |  | DROP: below break-even |
| pin_price | 20-37 | 35.1 | 43.7 | -8.7 | -14.92 | -26.2 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 50.0 | 25.0 | +1.71 | 42.7 |  | keep collecting (4/40) |
| follow_move | 326-270-21 | 54.7 | 50.2 | 4.5 | +26.15 | 4.2 |  | no edge shown yet |
| fd_juice | 115-112 | 50.7 | 49.7 | 1.0 | -15.76 | -6.9 |  | no edge shown yet |
| follow_move+pin_price | 7-10 | 41.2 | 41.6 | -0.5 | -1.34 | -7.9 |  | keep collecting (17/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 50.8 | 49.2 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 51.3 | -1.3 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 46.9 | -13.6 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.8 | 28.2 | +1.69 | 42.2 |  | keep collecting (4/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 46.5 | 53.5 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 109-123 | 47.0 | -2.7 | -13.6 |
| pin_value | close | 1h\|spread | 30-42 | 41.7 | -8.5 | -23.7 |
| pin_value | close | 1h\|total | 34-33 | 50.7 | 1.1 | -5.9 |
| pin_value | close | 1h\|tt | 45-48 | 48.4 | -1.0 | -11.4 |
| pin_value | close | pin $20k+ | 25-40 | 38.5 | -11.8 | -29.5 |
| pin_value | close | pin $5-20k | 38-36 | 51.4 | 1.9 | -4.4 |
| pin_value | close | pin <$5k | 46-47 | 49.5 | -0.1 | -9.8 |
| pin_price | close | 1h | 20-37 | 35.1 | -8.7 | -26.2 |
| pin_price | close | 1h\|ml | 6-25 | 19.4 | -19.7 | -52.9 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.5 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.7 | 52.1 |
| pin_price | close | 1h\|tt | 7-9 | 43.8 | -5.5 | -12.7 |
| pin_price | close | pin $20k+ | 6-4 | 60.0 | 14.3 | 32.3 |
| pin_price | close | pin $5-20k | 8-26 | 23.5 | -17.5 | -50.1 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.2 | -8.6 |
| pin_lead | close | 1h | 3-1 | 75.0 | 25.0 | 42.7 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 2-0 | 100.0 | 50.0 | 95.5 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 47.8 | 90.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 2.2 | -4.5 |
| follow_move | close | 1h | 127-105-4 | 54.7 | 4.3 | 4.4 |
| follow_move | close | 1h\|ml | 42-32-4 | 56.8 | 7.1 | 2.5 |
| follow_move | close | 1h\|spread | 24-15 | 61.5 | 11.7 | 20.5 |
| follow_move | close | 1h\|total | 20-20 | 50.0 | -1.6 | -4.3 |
| follow_move | close | 1h\|tt | 41-38 | 51.9 | 1.1 | 2.8 |
| follow_move | close | 2h | 142-104-4 | 57.7 | 7.7 | 10.3 |
| follow_move | close | 2h\|ml | 35-44-4 | 44.3 | -4.5 | -19.1 |
| follow_move | close | 2h\|spread | 21-16 | 56.8 | 6.7 | 10.0 |
| follow_move | close | 2h\|total | 36-16 | 69.2 | 18.6 | 33.4 |
| follow_move | close | 2h\|tt | 50-28 | 64.1 | 13.4 | 26.2 |
| follow_move | close | pin $20k+ | 35-20-1 | 63.6 | 12.7 | 21.3 |
| follow_move | close | pin $5-20k | 53-52-3 | 50.5 | 0.8 | -7.0 |
| follow_move | close | pin <$5k | 39-33 | 54.2 | 3.0 | 8.4 |
| follow_move | close | q4 | 57-61-13 | 48.3 | -1.9 | -7.6 |
| follow_move | close | q4\|ml | 27-38-13 | 41.5 | -8.3 | -20.7 |
| follow_move | close | q4\|spread | 4-7 | 36.4 | -13.4 | -29.6 |
| follow_move | close | q4\|total | 26-16 | 61.9 | 10.9 | 22.4 |
| fd_juice | close | 1h | 42-33 | 56.0 | 6.5 | 3.2 |
| fd_juice | close | 1h\|spread | 9-8 | 52.9 | 2.5 | -2.3 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.1 | 3.3 |
| fd_juice | close | 1h\|tt | 22-16 | 57.9 | 8.5 | 5.6 |
| fd_juice | close | 2h | 46-50 | 47.9 | -1.9 | -11.9 |
| fd_juice | close | 2h\|spread | 9-14 | 39.1 | -10.9 | -27.5 |
| fd_juice | close | 2h\|total | 10-11 | 47.6 | -1.9 | -11.1 |
| fd_juice | close | 2h\|tt | 27-25 | 51.9 | 2.0 | -5.3 |
| fd_juice | close | pin $20k+ | 9-7 | 56.2 | 6.0 | 3.8 |
| fd_juice | close | pin $5-20k | 13-15 | 46.4 | -2.2 | -13.5 |
| fd_juice | close | pin <$5k | 20-11 | 64.5 | 14.6 | 18.0 |
| fd_juice | close | q4 | 27-29 | 48.2 | -1.4 | -12.1 |
| fd_juice | close | q4\|spread | 11-21 | 34.4 | -15.7 | -38.2 |
| fd_juice | close | q4\|total | 16-8 | 66.7 | 17.5 | 22.6 |
| follow_move+pin_price | close | 1h | 7-10 | 41.2 | -0.5 | -7.9 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 49.2 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -1.3 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.6 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-1 | 75.0 | 28.2 | 42.2 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 53.5 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-8 | 33.3 | -5.4 | -18.5 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.2 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.8 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.8 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.5 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 53.5 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 53.5 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.5 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -2.9 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-2 | 50.0 | 1.4 | -0.9 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 2.9 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 2.9 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 49.2 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-1 | 80.0 | 35.6 | 84.6 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -21.7 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.5 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-1 | 66.7 | 20.0 | 23.6 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.2 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 53.5 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -2.9 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 52.9 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 2.9 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 52.9 | 98.0 |
| pin_value | early | 1h | 61-63 | 49.2 | -0.3 | -9.0 |
| pin_value | early | 1h\|spread | 20-22 | 47.6 | -2.4 | -12.6 |
| pin_value | early | 1h\|total | 22-24 | 47.8 | -1.6 | -9.2 |
| pin_value | early | 1h\|tt | 19-17 | 52.8 | 3.6 | -4.6 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.7 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 58-57 | 50.4 | 0.9 | -7.0 |
| pin_price | early | 1h | 15-27 | 35.7 | -9.4 | -17.3 |
| pin_price | early | 1h\|ml | 5-13 | 27.8 | -11.7 | -19.0 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.8 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.5 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -16.0 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.2 | 130.6 |
| pin_price | early | pin <$5k | 12-27 | 30.8 | -14.1 | -28.6 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.5 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.5 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.5 | -100.0 |
| follow_move | early | 1h | 12-15 | 44.4 | -4.7 | -18.9 |
| follow_move | early | 1h\|ml | 6-8 | 42.9 | -5.2 | -31.1 |
| follow_move | early | 1h\|total | 4-2 | 66.7 | 15.5 | 36.0 |
| follow_move | early | 1h\|tt | 2-5 | 28.6 | -21.0 | -41.7 |
| follow_move | early | 2h | 16-6-1 | 72.7 | 20.5 | 34.4 |
| follow_move | early | 2h\|ml | 9-3-1 | 75.0 | 18.2 | 34.1 |
| follow_move | early | 2h\|total | 4-1 | 80.0 | 33.5 | 56.3 |
| follow_move | early | 2h\|tt | 3-2 | 60.0 | 12.9 | 13.4 |
| follow_move | early | pin <$5k | 12-14 | 46.2 | -3.5 | -15.8 |
| follow_move | early | q4 | 7-7-2 | 50.0 | 0.2 | -3.0 |
| follow_move | early | q4\|ml | 5-5-2 | 50.0 | 0.0 | -3.7 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.8 | -100.0 |
| follow_move | early | q4\|total | 2-1 | 66.7 | 17.8 | 32.2 |
| fd_juice | early | 1h | 5-7 | 41.7 | -8.9 | -22.0 |
| fd_juice | early | 1h\|spread | 2-2 | 50.0 | 0.0 | -5.4 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -17.8 | -34.9 |
| fd_juice | early | 1h\|tt | 2-3 | 40.0 | -10.6 | -27.7 |
| fd_juice | early | 2h | 7-4 | 63.6 | 13.8 | 17.5 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 5-0 | 100.0 | 49.3 | 85.0 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.6 | -55.8 |
| fd_juice | early | pin <$5k | 4-7 | 36.4 | -14.1 | -31.6 |
| fd_juice | early | q4 | 2-0 | 100.0 | 50.0 | 88.7 |
| fd_juice | early | q4\|total | 2-0 | 100.0 | 50.0 | 88.7 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -40.6 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-2 | 33.3 | -16.4 | -46.1 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.1 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -47.1 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.5 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -36.4 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -49.2 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.5 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-1 | 50.0 | 0.0 | -19.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.1 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.1 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -52.9 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -40.6 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-2 | 33.3 | -16.4 | -46.1 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.1 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -47.1 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.5 | -100.0 |
