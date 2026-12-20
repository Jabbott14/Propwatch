# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-20 08:42 UTC. 978 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 650 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 49.2% (n=197)
- **total**: default side won 46.8% (n=237)
- **ml**: default side won 63.2% (n=234)
- **tt**: default side won 47.4% (n=289)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 41-45 | 47.7 | 49.3 | -1.6 | -10.22 | -11.9 | 0.1 | no edge shown yet |
| pin_price | 12-20 | 37.5 | 44.3 | -6.8 | -4.14 | -12.9 | -0.02 | keep collecting (32/40) |
| pin_lead | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-13-2 | 61.8 | 53.6 | 8.2 | +3.61 | 10.0 | -0.66 | keep collecting (34/40) |
| fd_juice | 5-8 | 38.5 | 50.4 | -12.0 | -3.64 | -28.0 | 0.85 | keep collecting (13/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-2 | 0.0 | 46.2 | -46.2 | -2.0 | -100.0 | -0.8 | keep collecting (2/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | -1.0 | keep collecting (1/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 60-78 | 43.5 | 49.2 | -5.7 | -27.51 | -19.9 |  | DROP: below break-even |
| pin_price | 16-26 | 38.1 | 43.8 | -5.7 | -5.55 | -13.2 |  | DROP: below break-even |
| pin_lead | 4-3 | 57.1 | 49.7 | 7.4 | +0.65 | 9.3 |  | keep collecting (7/40) |
| follow_move | 248-197-11 | 55.7 | 50.3 | 5.4 | +30.76 | 6.7 |  | no edge shown yet |
| fd_juice | 82-76 | 51.9 | 49.6 | 2.3 | -7.26 | -4.6 |  | no edge shown yet |
| follow_move+pin_value | 3-4 | 42.9 | 50.9 | -8.0 | -1.42 | -20.3 |  | keep collecting (7/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 46.9 | 28.1 | +1.69 | 42.2 |  | keep collecting (4/40) |
| follow_move+pin_price | 7-7 | 50.0 | 43.5 | 6.5 | +1.66 | 11.8 |  | keep collecting (14/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 45.8 | 4.2 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_lead | 1-1 | 50.0 | 49.0 | 1.0 | -0.09 | -4.5 |  | keep collecting (2/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 52.0 | 48.0 | +0.83 | 83.3 |  | keep collecting (1/40) |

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
| pin_value | 65-67 | 49.2 | 49.7 | -0.4 | -11.74 | -8.9 | 0.08 | no edge shown yet |
| pin_price | 16-28 | 36.4 | 44.9 | -8.5 | -7.01 | -15.9 | 0.05 | DROP: below break-even |
| pin_lead | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 40-32-3 | 55.6 | 50.8 | 4.7 | +2.09 | 2.8 | -0.44 | no edge shown yet |
| fd_juice | 14-13 | 51.9 | 50.3 | 1.6 | -0.94 | -3.5 | 0.56 | keep collecting (27/40) |
| follow_move+pin_price | 0-4 | 0.0 | 40.7 | -40.7 | -4.0 | -100.0 | -0.57 | keep collecting (4/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 50.5 | -25.5 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 52.6 | 47.4 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-2 | 0.0 | 50.3 | -50.3 | -2.0 | -100.0 | 0.0 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 113-125 | 47.5 | 49.8 | -2.3 | -29.97 | -12.6 |  | DROP: below break-even |
| pin_price | 21-38 | 35.6 | 43.7 | -8.1 | -12.42 | -21.1 |  | DROP: below break-even |
| pin_lead | 5-3 | 62.5 | 49.5 | 13.0 | +1.45 | 18.1 |  | keep collecting (8/40) |
| follow_move | 339-284-21 | 54.4 | 50.1 | 4.3 | +24.79 | 3.8 |  | no edge shown yet |
| fd_juice | 119-116 | 50.6 | 49.7 | 0.9 | -15.88 | -6.8 |  | no edge shown yet |
| follow_move+pin_price | 7-11 | 38.9 | 41.6 | -2.7 | -2.34 | -13.0 |  | keep collecting (18/40) |
| pin_lead+pin_value | 2-0 | 100.0 | 52.0 | 48.0 | +1.63 | 81.7 |  | keep collecting (2/40) |
| follow_move+pin_value | 4-5 | 44.4 | 50.9 | -6.5 | -1.5 | -16.6 |  | keep collecting (9/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 47.2 | -13.9 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_value | 3-1 | 75.0 | 47.1 | 27.9 | +1.69 | 42.2 |  | keep collecting (4/40) |
| fd_juice+pin_lead | 1-1 | 50.0 | 48.0 | 2.0 | -0.09 | -4.5 |  | keep collecting (2/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 113-125 | 47.5 | -2.3 | -12.6 |
| pin_value | close | 1h\|spread | 31-43 | 41.9 | -8.2 | -23.1 |
| pin_value | close | 1h\|total | 35-34 | 50.7 | 1.0 | -6.0 |
| pin_value | close | 1h\|tt | 47-48 | 49.5 | -0.1 | -9.2 |
| pin_value | close | pin $20k+ | 27-41 | 39.7 | -10.5 | -27.1 |
| pin_value | close | pin $5-20k | 38-37 | 50.7 | 1.1 | -5.7 |
| pin_value | close | pin <$5k | 48-47 | 50.5 | 0.9 | -7.7 |
| pin_price | close | 1h | 21-38 | 35.6 | -8.1 | -21.1 |
| pin_price | close | 1h\|ml | 7-26 | 21.2 | -17.9 | -42.1 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.5 | 18.2 |
| pin_price | close | 1h\|total | 4-1 | 80.0 | 30.6 | 52.1 |
| pin_price | close | 1h\|tt | 7-9 | 43.8 | -5.6 | -12.7 |
| pin_price | close | pin $20k+ | 7-5 | 58.3 | 14.0 | 47.8 |
| pin_price | close | pin $5-20k | 8-26 | 23.5 | -17.7 | -50.1 |
| pin_price | close | pin <$5k | 6-7 | 46.2 | -3.2 | -8.6 |
| pin_lead | close | 1h | 5-3 | 62.5 | 13.0 | 18.1 |
| pin_lead | close | 1h\|spread | 1-2 | 33.3 | -16.4 | -40.0 |
| pin_lead | close | 1h\|total | 4-1 | 80.0 | 30.6 | 53.0 |
| pin_lead | close | pin $20k+ | 3-2 | 60.0 | 9.4 | 12.7 |
| pin_lead | close | pin $5-20k | 2-1 | 66.7 | 19.0 | 27.3 |
| follow_move | close | 1h | 127-114-4 | 52.7 | 2.3 | 0.6 |
| follow_move | close | 1h\|ml | 42-35-4 | 54.5 | 4.7 | -1.3 |
| follow_move | close | 1h\|spread | 24-17 | 58.5 | 8.7 | 14.6 |
| follow_move | close | 1h\|total | 20-21 | 48.8 | -2.5 | -6.6 |
| follow_move | close | 1h\|tt | 41-41 | 50.0 | -0.7 | -1.0 |
| follow_move | close | 2h | 151-107-4 | 58.5 | 8.6 | 11.9 |
| follow_move | close | 2h\|ml | 38-44-4 | 46.3 | -2.7 | -14.4 |
| follow_move | close | 2h\|spread | 23-16 | 59.0 | 9.0 | 14.1 |
| follow_move | close | 2h\|total | 38-17 | 69.1 | 18.7 | 33.0 |
| follow_move | close | 2h\|tt | 52-30 | 63.4 | 12.9 | 24.3 |
| follow_move | close | pin $20k+ | 35-26-1 | 57.4 | 6.4 | 9.6 |
| follow_move | close | pin $5-20k | 53-52-3 | 50.5 | 0.9 | -7.0 |
| follow_move | close | pin <$5k | 39-36 | 52.0 | 1.0 | 4.1 |
| follow_move | close | q4 | 61-63-13 | 49.2 | -0.8 | -5.8 |
| follow_move | close | q4\|ml | 29-39-13 | 42.6 | -7.0 | -18.3 |
| follow_move | close | q4\|spread | 4-7 | 36.4 | -13.4 | -29.6 |
| follow_move | close | q4\|total | 28-17 | 62.2 | 11.6 | 22.6 |
| fd_juice | close | 1h | 42-37 | 53.2 | 3.6 | -2.0 |
| fd_juice | close | 1h\|spread | 9-9 | 50.0 | -0.3 | -7.7 |
| fd_juice | close | 1h\|total | 11-9 | 55.0 | 5.9 | 3.3 |
| fd_juice | close | 1h\|tt | 22-19 | 53.7 | 4.1 | -2.1 |
| fd_juice | close | 2h | 48-50 | 49.0 | -0.8 | -9.8 |
| fd_juice | close | 2h\|spread | 10-14 | 41.7 | -8.3 | -21.8 |
| fd_juice | close | 2h\|total | 10-11 | 47.6 | -1.9 | -11.1 |
| fd_juice | close | 2h\|tt | 28-25 | 52.8 | 3.0 | -3.8 |
| fd_juice | close | pin $20k+ | 9-8 | 52.9 | 2.8 | -2.3 |
| fd_juice | close | pin $5-20k | 13-15 | 46.4 | -2.3 | -13.5 |
| fd_juice | close | pin <$5k | 20-14 | 58.8 | 8.8 | 7.6 |
| fd_juice | close | q4 | 29-29 | 50.0 | 0.3 | -8.2 |
| fd_juice | close | q4\|spread | 13-21 | 38.2 | -11.8 | -29.9 |
| fd_juice | close | q4\|total | 16-8 | 66.7 | 17.5 | 22.6 |
| follow_move+pin_price | close | 1h | 7-11 | 38.9 | -2.7 | -13.0 |
| pin_lead+pin_value | close | 1h | 2-0 | 100.0 | 48.0 | 81.7 |
| follow_move+pin_value | close | 1h | 4-5 | 44.4 | -6.5 | -16.6 |
| fd_juice+pin_price | close | 1h | 1-2 | 33.3 | -13.9 | -41.0 |
| fd_juice+pin_value | close | 1h | 3-1 | 75.0 | 27.9 | 42.2 |
| fd_juice+pin_lead | close | 1h | 1-1 | 50.0 | 2.0 | -4.5 |
| follow_move+pin_price | close | 1h\|ml | 4-9 | 30.8 | -8.0 | -24.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 49.2 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -7.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.8 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 0-1 | 0.0 | -49.2 | -100.0 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 2-0 | 100.0 | 53.2 | 85.5 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 53.2 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead+pin_value | close | 1h\|total | 1-0 | 100.0 | 46.8 | 83.3 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -2.6 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 2-2 | 50.0 | 1.3 | -0.9 |
| fd_juice+pin_price | close | 1h\|tt | 1-1 | 50.0 | 2.6 | -11.5 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 2.6 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.0 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 10.2 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-2 | 66.7 | 23.4 | 53.8 |
| fd_juice+pin_lead | close | pin $20k+ | 0-1 | 0.0 | -49.2 | -100.0 |
| follow_move+pin_price | close | pin $5-20k | 2-9 | 18.2 | -21.9 | -58.7 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 2-1 | 66.7 | 19.6 | 23.6 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.0 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 53.2 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -2.6 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 52.6 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-1 | 50.0 | 2.6 | -11.5 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 52.6 | 98.0 |
| pin_value | early | 1h | 65-67 | 49.2 | -0.4 | -8.9 |
| pin_value | early | 1h\|spread | 22-22 | 50.0 | -0.0 | -8.0 |
| pin_value | early | 1h\|total | 23-26 | 46.9 | -2.6 | -10.9 |
| pin_value | early | 1h\|tt | 20-19 | 51.3 | 1.9 | -7.4 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -49.7 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 62-61 | 50.4 | 0.8 | -7.0 |
| pin_price | early | 1h | 16-28 | 36.4 | -8.5 | -15.9 |
| pin_price | early | 1h\|ml | 6-14 | 30.0 | -9.4 | -15.9 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 9.8 | 21.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 53.2 | 110.0 |
| pin_price | early | 1h\|tt | 6-12 | 33.3 | -16.1 | -33.2 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.1 | 130.6 |
| pin_price | early | pin <$5k | 13-28 | 31.7 | -12.9 | -26.7 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move | early | 1h | 14-16 | 46.7 | -3.2 | -17.0 |
| follow_move | early | 1h\|ml | 7-8 | 46.7 | -2.5 | -27.8 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.8 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 18-8-1 | 69.2 | 17.1 | 28.6 |
| follow_move | early | 2h\|ml | 9-4-1 | 69.2 | 12.1 | 24.5 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 36.5 | 62.0 |
| follow_move | early | 2h\|tt | 4-3 | 57.1 | 9.7 | 8.2 |
| follow_move | early | pin <$5k | 14-15 | 48.3 | -2.1 | -14.1 |
| follow_move | early | q4 | 8-8-2 | 50.0 | -0.5 | -3.0 |
| follow_move | early | q4\|ml | 5-6-2 | 45.5 | -5.7 | -11.2 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.8 | -100.0 |
| follow_move | early | q4\|total | 3-1 | 75.0 | 26.6 | 47.7 |
| fd_juice | early | 1h | 5-9 | 35.7 | -14.9 | -33.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -10.2 | -24.3 |
| fd_juice | early | 1h\|total | 1-2 | 33.3 | -17.7 | -34.9 |
| fd_juice | early | 1h\|tt | 2-4 | 33.3 | -17.5 | -39.7 |
| fd_juice | early | 2h | 7-4 | 63.6 | 13.8 | 17.5 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 5-0 | 100.0 | 49.4 | 85.0 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.7 | -55.8 |
| fd_juice | early | pin <$5k | 4-9 | 30.8 | -19.9 | -42.1 |
| fd_juice | early | q4 | 2-0 | 100.0 | 50.0 | 88.7 |
| fd_juice | early | q4\|total | 2-0 | 100.0 | 50.0 | 88.7 |
| follow_move+pin_price | early | 1h | 0-4 | 0.0 | -40.7 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -25.5 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 47.4 | 100.0 |
| follow_move+pin_value | early | 1h | 0-2 | 0.0 | -50.3 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-3 | 0.0 | -36.8 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -49.2 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.2 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.5 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 47.4 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -47.4 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -52.6 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-4 | 0.0 | -40.7 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -25.5 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 47.4 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-2 | 0.0 | -50.3 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.2 | -100.0 |
