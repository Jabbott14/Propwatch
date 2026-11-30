# NFL period scorecard — halves, quarters, team totals

Generated 2026-11-30 14:23 UTC. 623 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 295 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 50.0% (n=122)
- **total**: default side won 44.6% (n=157)
- **ml**: default side won 68.2% (n=148)
- **tt**: default side won 48.4% (n=182)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 19-18 | 51.4 | 50.0 | 1.3 | -1.77 | -4.8 | 0.08 | keep collecting (37/40) |
| pin_price | 2-7 | 22.2 | 45.2 | -22.9 | -5.17 | -57.5 | 0.39 | keep collecting (9/40) |
| pin_lead | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 2-0 | 100.0 | 57.0 | 43.0 | +1.8 | 89.8 | -1.55 | keep collecting (2/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 24-40 | 37.5 | 48.6 | -11.1 | -20.35 | -31.8 |  | DROP: below break-even |
| pin_price | 7-12 | 36.8 | 40.1 | -3.3 | -5.4 | -28.4 |  | keep collecting (19/40) |
| pin_lead | 1-1 | 50.0 | 48.4 | 1.6 | -0.09 | -4.5 |  | keep collecting (2/40) |
| follow_move | 123-85-4 | 59.1 | 51.9 | 7.2 | +24.06 | 11.3 |  | PROMOTE: beats break-even and its own base rate |
| fd_juice | 35-32 | 52.2 | 48.8 | 3.5 | -2.19 | -3.3 |  | no edge shown yet |
| follow_move+pin_value | 2-3 | 40.0 | 51.5 | -11.5 | -1.29 | -25.8 |  | keep collecting (5/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 44.3 | 55.7 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_price | 5-1 | 83.3 | 43.2 | 40.2 | +3.88 | 64.6 |  | keep collecting (6/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 45.8 | 54.2 | +0.77 | 76.9 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.3 | 55.7 | +0.91 | 90.9 |  | keep collecting (1/40) |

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
| pin_value | 43-40 | 51.8 | 50.1 | 1.7 | -3.3 | -4.0 | 0.05 | no edge shown yet |
| pin_price | 6-15 | 28.6 | 45.6 | -17.0 | -8.04 | -38.3 | 0.3 | keep collecting (21/40) |
| pin_lead | 0-1 | 0.0 | 55.4 | -55.4 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 21-19-1 | 52.5 | 47.8 | 4.7 | +0.28 | 0.7 | -0.31 | no edge shown yet |
| fd_juice | 9-5 | 64.3 | 49.0 | 15.3 | +2.69 | 19.2 | 0.29 | keep collecting (14/40) |
| follow_move+pin_price | 0-2 | 0.0 | 31.8 | -31.8 | -2.0 | -100.0 | -0.35 | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 51.6 | 48.4 | +0.62 | 61.7 | 1.0 | keep collecting (1/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 51.6 | 48.4 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 0-1 | 0.0 | 48.4 | -48.4 | -1.0 | -100.0 | 1.0 | keep collecting (1/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 55.4 | -55.4 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 77-87 | 47.0 | 49.9 | -2.9 | -22.81 | -13.9 |  | no edge shown yet |
| pin_price | 12-24 | 33.3 | 41.6 | -8.3 | -12.28 | -34.1 |  | keep collecting (36/40) |
| pin_lead | 2-1 | 66.7 | 48.2 | 18.5 | +0.71 | 23.6 |  | keep collecting (3/40) |
| follow_move | 214-172-14 | 55.4 | 50.6 | 4.8 | +18.09 | 4.5 |  | no edge shown yet |
| fd_juice | 72-72 | 50.0 | 49.6 | 0.4 | -10.8 | -7.5 |  | no edge shown yet |
| follow_move+pin_price | 5-5 | 50.0 | 38.9 | 11.1 | -0.13 | -1.3 |  | keep collecting (10/40) |
| pin_lead+pin_value | 1-0 | 100.0 | 50.0 | 50.0 | +0.8 | 80.0 |  | keep collecting (1/40) |
| follow_move+pin_value | 3-4 | 42.9 | 51.2 | -8.4 | -1.36 | -19.5 |  | keep collecting (7/40) |
| fd_juice+pin_price | 1-1 | 50.0 | 46.5 | 3.5 | -0.23 | -11.5 |  | keep collecting (2/40) |
| fd_juice+pin_value | 1-0 | 100.0 | 44.6 | 55.4 | +0.8 | 80.0 |  | keep collecting (1/40) |
| fd_juice+pin_lead | 1-0 | 100.0 | 44.6 | 55.4 | +0.91 | 90.9 |  | keep collecting (1/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 77-87 | 47.0 | -2.9 | -13.9 |
| pin_value | close | 1h\|spread | 20-30 | 40.0 | -10.0 | -27.8 |
| pin_value | close | 1h\|total | 23-24 | 48.9 | -0.7 | -8.1 |
| pin_value | close | 1h\|tt | 34-33 | 50.7 | 0.9 | -7.6 |
| pin_value | close | pin $20k+ | 14-26 | 35.0 | -15.1 | -37.4 |
| pin_value | close | pin $5-20k | 24-24 | 50.0 | 0.4 | -7.0 |
| pin_value | close | pin <$5k | 39-37 | 51.3 | 1.4 | -5.9 |
| pin_price | close | 1h | 12-24 | 33.3 | -8.3 | -34.1 |
| pin_price | close | 1h\|ml | 3-17 | 15.0 | -20.4 | -69.6 |
| pin_price | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| pin_price | close | 1h\|total | 3-1 | 75.0 | 27.7 | 42.4 |
| pin_price | close | 1h\|tt | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_price | close | pin $20k+ | 3-2 | 60.0 | 13.6 | 10.6 |
| pin_price | close | pin $5-20k | 4-17 | 19.0 | -17.4 | -61.2 |
| pin_price | close | pin <$5k | 5-5 | 50.0 | 0.0 | 0.4 |
| pin_lead | close | 1h | 2-1 | 66.7 | 18.5 | 23.6 |
| pin_lead | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -10.0 |
| pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.4 | 90.9 |
| pin_lead | close | pin $20k+ | 1-0 | 100.0 | 50.0 | 80.0 |
| pin_lead | close | pin $5-20k | 1-1 | 50.0 | 2.7 | -4.5 |
| follow_move | close | 1h | 86-65-3 | 57.0 | 6.0 | 8.0 |
| follow_move | close | 1h\|ml | 31-18-3 | 63.3 | 12.9 | 13.6 |
| follow_move | close | 1h\|spread | 16-9 | 64.0 | 14.0 | 26.1 |
| follow_move | close | 1h\|total | 11-11 | 50.0 | -3.9 | -9.0 |
| follow_move | close | 1h\|tt | 28-27 | 50.9 | 0.3 | 1.3 |
| follow_move | close | 2h | 94-65-2 | 59.1 | 9.1 | 11.8 |
| follow_move | close | 2h\|ml | 23-31-2 | 42.6 | -6.7 | -23.6 |
| follow_move | close | 2h\|spread | 14-9 | 60.9 | 10.9 | 17.2 |
| follow_move | close | 2h\|total | 26-9 | 74.3 | 23.5 | 43.6 |
| follow_move | close | 2h\|tt | 31-16 | 66.0 | 15.6 | 27.7 |
| follow_move | close | pin $20k+ | 22-8-1 | 73.3 | 20.1 | 32.7 |
| follow_move | close | pin $5-20k | 34-29-2 | 54.0 | 4.2 | 0.8 |
| follow_move | close | pin <$5k | 30-28 | 51.7 | 0.7 | 2.9 |
| follow_move | close | q4 | 34-42-9 | 44.7 | -6.6 | -15.6 |
| follow_move | close | q4\|ml | 15-24-9 | 38.5 | -12.9 | -28.3 |
| follow_move | close | q4\|spread | 3-6 | 33.3 | -16.7 | -34.8 |
| follow_move | close | q4\|total | 16-12 | 57.1 | 5.6 | 12.4 |
| fd_juice | close | 1h | 26-18 | 59.1 | 9.7 | 9.7 |
| fd_juice | close | 1h\|spread | 5-4 | 55.6 | 5.6 | 3.6 |
| fd_juice | close | 1h\|total | 9-8 | 52.9 | 3.9 | -0.7 |
| fd_juice | close | 1h\|tt | 12-6 | 66.7 | 17.2 | 22.6 |
| fd_juice | close | 2h | 32-34 | 48.5 | -1.2 | -10.4 |
| fd_juice | close | 2h\|spread | 6-10 | 37.5 | -12.5 | -29.6 |
| fd_juice | close | 2h\|total | 7-8 | 46.7 | -2.3 | -12.1 |
| fd_juice | close | 2h\|tt | 19-16 | 54.3 | 4.4 | -0.9 |
| fd_juice | close | pin $20k+ | 5-2 | 71.4 | 21.4 | 33.2 |
| fd_juice | close | pin $5-20k | 8-10 | 44.4 | -4.0 | -16.8 |
| fd_juice | close | pin <$5k | 13-6 | 68.4 | 18.3 | 26.2 |
| fd_juice | close | q4 | 14-20 | 41.2 | -8.3 | -24.1 |
| fd_juice | close | q4\|spread | 3-14 | 17.6 | -32.4 | -67.8 |
| fd_juice | close | q4\|total | 11-6 | 64.7 | 15.7 | 19.5 |
| follow_move+pin_price | close | 1h | 5-5 | 50.0 | 11.1 | -1.3 |
| pin_lead+pin_value | close | 1h | 1-0 | 100.0 | 50.0 | 80.0 |
| follow_move+pin_value | close | 1h | 3-4 | 42.9 | -8.4 | -19.5 |
| fd_juice+pin_price | close | 1h | 1-1 | 50.0 | 3.5 | -11.5 |
| fd_juice+pin_value | close | 1h | 1-0 | 100.0 | 55.4 | 80.0 |
| fd_juice+pin_lead | close | 1h | 1-0 | 100.0 | 55.4 | 90.9 |
| follow_move+pin_price | close | 1h\|ml | 3-5 | 37.5 | 1.2 | -24.0 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 50.0 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 2-2 | 50.0 | 0.0 | -7.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 50.0 | 90.9 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -44.6 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 1-0 | 100.0 | 55.4 | 80.0 |
| fd_juice+pin_lead | close | 1h\|total | 1-0 | 100.0 | 55.4 | 90.9 |
| follow_move+pin_value | close | 1h\|total | 0-1 | 0.0 | -55.4 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -1.6 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.6 | 88.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-0 | 100.0 | 51.6 | 76.9 |
| pin_lead+pin_value | close | pin $20k+ | 1-0 | 100.0 | 50.0 | 80.0 |
| follow_move+pin_value | close | pin $20k+ | 2-1 | 66.7 | 16.7 | 23.6 |
| follow_move+pin_price | close | pin $20k+ | 3-0 | 100.0 | 50.0 | 84.3 |
| follow_move+pin_price | close | pin $5-20k | 1-5 | 16.7 | -15.1 | -59.0 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -44.6 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 1-0 | 100.0 | 55.4 | 80.0 |
| follow_move+pin_value | close | pin $5-20k | 0-2 | 0.0 | -52.7 | -100.0 |
| fd_juice+pin_lead | close | pin $5-20k | 1-0 | 100.0 | 55.4 | 90.9 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -1.6 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.6 | 88.5 |
| fd_juice+pin_price | close | pin <$5k | 1-0 | 100.0 | 51.6 | 76.9 |
| pin_value | early | 1h | 43-40 | 51.8 | 1.7 | -4.0 |
| pin_value | early | 1h\|spread | 15-14 | 51.7 | 1.7 | -4.6 |
| pin_value | early | 1h\|total | 14-16 | 46.7 | -3.7 | -11.5 |
| pin_value | early | 1h\|tt | 14-10 | 58.3 | 8.5 | 6.2 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -50.0 | -100.0 |
| pin_value | early | pin $5-20k | 3-3 | 50.0 | 0.0 | -1.9 |
| pin_value | early | pin <$5k | 40-34 | 54.1 | 4.0 | -0.2 |
| pin_price | early | 1h | 6-15 | 28.6 | -17.0 | -38.3 |
| pin_price | early | 1h\|ml | 2-7 | 22.2 | -17.6 | -46.5 |
| pin_price | early | 1h\|spread | 0-1 | 0.0 | -50.0 | -100.0 |
| pin_price | early | 1h\|total | 1-0 | 100.0 | 55.4 | 110.0 |
| pin_price | early | 1h\|tt | 3-7 | 30.0 | -20.3 | -39.6 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.8 | 130.6 |
| pin_price | early | pin <$5k | 3-15 | 16.7 | -28.4 | -66.4 |
| pin_lead | early | 1h | 0-1 | 0.0 | -55.4 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -55.4 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -55.4 | -100.0 |
| follow_move | early | 1h | 8-10 | 44.4 | -3.9 | -17.7 |
| follow_move | early | 1h\|ml | 4-4 | 50.0 | 4.6 | -15.4 |
| follow_move | early | 1h\|total | 2-2 | 50.0 | -2.7 | -1.0 |
| follow_move | early | 1h\|tt | 2-4 | 33.3 | -16.1 | -32.0 |
| follow_move | early | 2h | 10-5 | 66.7 | 17.3 | 31.2 |
| follow_move | early | 2h\|ml | 5-2 | 71.4 | 18.8 | 44.1 |
| follow_move | early | 2h\|total | 3-1 | 75.0 | 30.4 | 45.3 |
| follow_move | early | 2h\|tt | 2-2 | 50.0 | 1.6 | -5.7 |
| follow_move | early | pin <$5k | 8-9 | 47.1 | -2.3 | -12.9 |
| follow_move | early | q4 | 3-4-1 | 42.9 | -0.4 | -15.0 |
| follow_move | early | q4\|ml | 2-2-1 | 50.0 | 9.1 | -4.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -50.0 | -100.0 |
| follow_move | early | q4\|total | 1-1 | 50.0 | 5.4 | 2.0 |
| fd_juice | early | 1h | 4-3 | 57.1 | 6.4 | 5.7 |
| fd_juice | early | 1h\|spread | 2-0 | 100.0 | 50.0 | 89.2 |
| fd_juice | early | 1h\|total | 0-2 | 0.0 | -50.0 | -100.0 |
| fd_juice | early | 1h\|tt | 2-1 | 66.7 | 15.0 | 20.6 |
| fd_juice | early | 2h | 4-2 | 66.7 | 19.0 | 21.8 |
| fd_juice | early | 2h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| fd_juice | early | 2h\|total | 2-0 | 100.0 | 55.4 | 81.7 |
| fd_juice | early | 2h\|tt | 1-1 | 50.0 | 1.6 | -11.5 |
| fd_juice | early | pin <$5k | 3-3 | 50.0 | -0.8 | -7.2 |
| fd_juice | early | q4 | 1-0 | 100.0 | 55.4 | 98.0 |
| fd_juice | early | q4\|total | 1-0 | 100.0 | 55.4 | 98.0 |
| follow_move+pin_price | early | 1h | 0-2 | 0.0 | -31.8 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 48.4 | 61.7 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 48.4 | 100.0 |
| follow_move+pin_value | early | 1h | 0-1 | 0.0 | -48.4 | -100.0 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -55.4 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-2 | 0.0 | -31.8 | -100.0 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -55.4 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-0 | 100.0 | 48.4 | 61.7 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 48.4 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -48.4 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-2 | 0.0 | -31.8 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-0 | 100.0 | 48.4 | 61.7 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 48.4 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 0-1 | 0.0 | -48.4 | -100.0 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -55.4 | -100.0 |
