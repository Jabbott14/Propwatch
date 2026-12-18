# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-18 16:10 UTC. 954 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 626 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.0% (n=192)
- **total**: default side won 46.8% (n=231)
- **ml**: default side won 63.2% (n=228)
- **tt**: default side won 47.2% (n=282)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 37-43 | 46.2 | 49.2 | -3.0 | -11.65 | -14.6 | 0.1 | no edge shown yet |
| pin_price | 11-20 | 35.5 | 44.5 | -9.0 | -5.38 | -17.3 | 0.08 | keep collecting (31/40) |
| pin_lead | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-13-2 | 61.8 | 53.5 | 8.3 | +3.61 | 10.0 | -0.66 | keep collecting (34/40) |
| fd_juice | 5-8 | 38.5 | 50.5 | -12.0 | -3.64 | -28.0 | 0.85 | keep collecting (13/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 46.5 | -46.5 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 49.9 | -49.9 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -1.0 | keep collecting (1/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 58-77 | 43.0 | 49.1 | -6.1 | -28.17 | -20.9 |  | DROP: below break-even |
| pin_price | 15-26 | 36.6 | 43.9 | -7.3 | -9.05 | -22.1 |  | DROP: below break-even |
| pin_lead | 3-1 | 75.0 | 49.4 | 25.6 | +1.82 | 45.5 |  | keep collecting (4/40) |
| follow_move | 240-189-11 | 55.9 | 50.3 | 5.6 | +32.49 | 7.4 |  | no edge shown yet |
| fd_juice | 79-72 | 52.3 | 49.5 | 2.8 | -6.24 | -4.1 |  | no edge shown yet |
| follow_move+pin_value | 3-3 | 50.0 | 51.1 | -1.1 | -0.42 | -7.0 |  | keep collecting (6/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.6 | 28.4 | +1.69 | 42.2 |  | keep collecting (4/40) |
| follow_move+pin_price | 7-7 | 50.0 | 43.5 | 6.5 | +1.66 | 11.8 |  | keep collecting (14/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.4 | 4.6 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 47.9 | 52.1 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 61-65 | 48.4 | 49.6 | -1.2 | -13.17 | -10.5 | 0.07 | no edge shown yet |
| pin_price | 15-28 | 34.9 | 45.1 | -10.2 | -8.25 | -19.2 | 0.13 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 40-32-3 | 55.6 | 50.8 | 4.8 | +2.09 | 2.8 | -0.44 | no edge shown yet |
| fd_juice | 14-13 | 51.9 | 50.3 | 1.6 | -0.94 | -3.5 | 0.56 | keep collecting (27/40) |
| follow_move+pin_price | 0-4 | 0.0 | 40.8 | -40.8 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.4 | -25.4 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 52.8 | 47.2 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-2 | 0.0 | 50.2 | -50.2 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 111-124 | 47.2 | 49.7 | -2.5 | -30.63 | -13.0 |  | DROP: below break-even |
| pin_price | 20-38 | 34.5 | 43.8 | -9.3 | -15.92 | -27.5 |  | DROP: below break-even |
| pin_lead | 4-1 | 80.0 | 49.4 | 30.6 | +2.62 | 52.4 |  | keep collecting (5/40) |
| follow_move | 331-276-21 | 54.5 | 50.1 | 4.4 | +26.52 | 4.2 |  | no edge shown yet |
| fd_juice | 116-112 | 50.9 | 49.7 | 1.2 | -14.85 | -6.5 |  | no edge shown yet |
| follow_move+pin_price | 7-11 | 38.9 | 41.6 | -2.7 | -2.34 | -13.0 |  | keep collecting (18/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 51.0 | 49.0 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 4-4 | 50.0 | 51.2 | -1.2 | -0.49 | -6.2 |  | keep collecting (8/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 47.0 | -13.7 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  | keep collecting (4/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 46.8 | 53.2 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 111-124 | 47.2 | -2.5 | -13.0 |
| pin_value | close | 1h\|spread | 31-42 | 42.5 | -7.7 | -22.1 |
| pin_value | close | 1h\|total | 34-34 | 50.0 | 0.3 | -7.3 |
| pin_value | close | 1h\|tt | 46-48 | 48.9 | -0.5 | -10.2 |
| pin_value | close | pin $20k+ | 26-40 | 39.4 | -10.8 | -27.6 |
| pin_value | close | pin $5-20k | 38-37 | 50.7 | 1.1 | -5.7 |
| pin_value | close | pin <$5k | 47-47 | 50.0 | 0.4 | -8.6 |
| pin_price | close | 1h | 20-38 | 34.5 | -9.3 | -27.5 |
| pin_price | close | 1h\|ml | 6-26 | 18.8 | -20.6 | -54.4 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.6 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.6 | 52.1 |
| pin_price | close | 1h\|tt | 7-9 | 43.8 | -5.5 | -12.7 |
| pin_price | close | pin $20k+ | 6-5 | 54.5 | 9.6 | 20.3 |
| pin_price | close | pin $5-20k | 8-26 | 23.5 | -17.8 | -50.1 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.2 | -8.6 |
| pin_lead | close | 1h | 4-1 | 80.0 | 30.6 | 52.4 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 3-0 | 100.0 | 51.1 | 93.9 |
| pin_lead | close | pin $20k+ | 2-0 | 100.0 | 47.9 | 90.0 |
| pin_lead | close | pin $5-20k | 2-1 | 66.7 | 19.2 | 27.3 |
| follow_move | close | 1h | 127-109-4 | 53.8 | 3.5 | 2.7 |
| follow_move | close | 1h\|ml | 42-33-4 | 56.0 | 6.5 | 1.2 |
| follow_move | close | 1h\|spread | 24-16 | 60.0 | 10.2 | 17.5 |
| follow_move | close | 1h\|total | 20-20 | 50.0 | -1.5 | -4.3 |
| follow_move | close | 1h\|tt | 41-40 | 50.6 | -0.2 | 0.3 |
| follow_move | close | 2h | 145-106-4 | 57.8 | 7.9 | 10.8 |
| follow_move | close | 2h\|ml | 36-44-4 | 45.0 | -3.7 | -16.1 |
| follow_move | close | 2h\|spread | 22-16 | 57.9 | 7.8 | 12.1 |
| follow_move | close | 2h\|total | 36-17 | 67.9 | 17.4 | 30.9 |
| follow_move | close | 2h\|tt | 51-29 | 63.7 | 13.1 | 25.3 |
| follow_move | close | pin $20k+ | 35-22-1 | 61.4 | 10.8 | 17.1 |
| follow_move | close | pin $5-20k | 53-52-3 | 50.5 | 0.8 | -7.0 |
| follow_move | close | pin <$5k | 39-35 | 52.7 | 1.6 | 5.5 |
| follow_move | close | q4 | 59-61-13 | 49.2 | -0.9 | -5.7 |
| follow_move | close | q4\|ml | 28-38-13 | 42.4 | -7.2 | -18.5 |
| follow_move | close | q4\|spread | 4-7 | 36.4 | -13.4 | -29.6 |
| follow_move | close | q4\|total | 27-16 | 62.8 | 12.0 | 23.8 |
| fd_juice | close | 1h | 42-33 | 56.0 | 6.4 | 3.2 |
| fd_juice | close | 1h\|spread | 9-8 | 52.9 | 2.4 | -2.3 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 6.0 | 3.3 |
| fd_juice | close | 1h\|tt | 22-16 | 57.9 | 8.5 | 5.6 |
| fd_juice | close | 2h | 46-50 | 47.9 | -1.9 | -11.9 |
| fd_juice | close | 2h\|spread | 9-14 | 39.1 | -10.9 | -27.5 |
| fd_juice | close | 2h\|total | 10-11 | 47.6 | -1.9 | -11.1 |
| fd_juice | close | 2h\|tt | 27-25 | 51.9 | 2.0 | -5.3 |
| fd_juice | close | pin $20k+ | 9-7 | 56.2 | 5.9 | 3.8 |
| fd_juice | close | pin $5-20k | 13-15 | 46.4 | -2.3 | -13.5 |
| fd_juice | close | pin <$5k | 20-11 | 64.5 | 14.6 | 18.0 |
| fd_juice | close | q4 | 28-29 | 49.1 | -0.6 | -10.3 |
| fd_juice | close | q4\|spread | 12-21 | 36.4 | -13.7 | -34.2 |
| fd_juice | close | q4\|total | 16-8 | 66.7 | 17.5 | 22.6 |
| follow_move+pin_price | close | 1h | 7-11 | 38.9 | -2.7 | -13.0 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 49.0 | 80.0 |
| follow_move+pin_value | close | 1h | 4-4 | 50.0 | -1.2 | -6.2 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.7 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-1 | 75.0 | 28.0 | 42.2 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 53.2 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 4-9 | 30.8 | -8.1 | -24.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.0 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-2 | 60.0 | 9.8 | 11.6 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 51.0 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 53.2 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 53.2 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -2.8 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-2 | 50.0 | 1.4 | -0.9 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 2.8 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 2.8 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 49.0 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 3-1 | 75.0 | 25.0 | 39.5 |
| follow_move+pin_price | close | pin $20k+ | 4-2 | 66.7 | 23.4 | 53.8 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -22.0 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-1 | 66.7 | 19.8 | 23.6 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.1 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 53.2 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -2.8 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 52.8 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 2.8 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 52.8 | 98.0 |
| pin_value | early | 1h | 61-65 | 48.4 | -1.2 | -10.5 |
| pin_value | early | 1h\|spread | 20-22 | 47.6 | -2.4 | -12.6 |
| pin_value | early | 1h\|total | 22-25 | 46.8 | -2.7 | -11.2 |
| pin_value | early | 1h\|tt | 19-18 | 51.4 | 2.0 | -7.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.7 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 58-59 | 49.6 | -0.0 | -8.6 |
| pin_price | early | 1h | 15-28 | 34.9 | -10.2 | -19.2 |
| pin_price | early | 1h\|ml | 5-14 | 26.3 | -13.3 | -23.3 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.8 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.2 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -16.0 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.1 | 130.6 |
| pin_price | early | pin <$5k | 12-28 | 30.0 | -14.8 | -30.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move | early | 1h | 14-16 | 46.7 | -3.2 | -17.0 |
| follow_move | early | 1h\|ml | 7-8 | 46.7 | -2.5 | -27.8 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.8 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 18-8-1 | 69.2 | 17.2 | 28.6 |
| follow_move | early | 2h\|ml | 9-4-1 | 69.2 | 12.1 | 24.5 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 36.6 | 62.0 |
| follow_move | early | 2h\|tt | 4-3 | 57.1 | 10.0 | 8.2 |
| follow_move | early | pin <$5k | 14-15 | 48.3 | -2.1 | -14.1 |
| follow_move | early | q4 | 8-8-2 | 50.0 | -0.5 | -3.0 |
| follow_move | early | q4\|ml | 5-6-2 | 45.5 | -5.7 | -11.2 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -51.0 | -100.0 |
| follow_move | early | q4\|total | 3-1 | 75.0 | 26.6 | 47.7 |
| fd_juice | early | 1h | 5-9 | 35.7 | -15.0 | -33.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.2 | -24.3 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -17.7 | -34.9 |
| fd_juice | early | 1h\|tt | 2-4 | 33.3 | -17.6 | -39.7 |
| fd_juice | early | 2h | 7-4 | 63.6 | 13.9 | 17.5 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 5-0 | 100.0 | 49.4 | 85.0 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.6 | -55.8 |
| fd_juice | early | pin <$5k | 4-9 | 30.8 | -19.9 | -42.1 |
| fd_juice | early | q4 | 2-0 | 100.0 | 50.0 | 88.7 |
| fd_juice | early | q4\|total | 2-0 | 100.0 | 50.0 | 88.7 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -40.8 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.4 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.2 | 100.0 |
| follow_move+pin_value | early | 1h | 0-2 | 0.0 | -50.2 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -36.8 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -49.0 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.6 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.2 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.2 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -52.8 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -40.8 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.4 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.2 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-2 | 0.0 | -50.2 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
