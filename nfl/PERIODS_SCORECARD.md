# NFL period scorecard — halves, quarters, team totals

Generated 2026-12-28 00:58 UTC. 1224 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 896 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 51.2% (n=248)
- **total**: default side won 46.3% (n=296)
- **ml**: default side won 62.8% (n=293)
- **tt**: default side won 46.6% (n=358)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 63-66 | 48.8 | 49.3 | -0.5 | -12.77 | -9.9 | 0.18 | no edge shown yet |
| pin_price | 16-25 | 39.0 | 43.4 | -4.3 | -3.48 | -8.5 | -0.14 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 26-15-5 | 63.4 | 51.5 | 12.0 | +6.96 | 15.1 | -0.77 | no edge shown yet |
| fd_juice | 8-10 | 44.4 | 50.8 | -6.3 | -2.91 | -16.2 | 0.67 | keep collecting (18/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-3 | 0.0 | 43.9 | -43.9 | -3.0 | -100.0 | -2.0 | keep collecting (3/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 50.8 | -50.8 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 1-1 | 50.0 | 50.3 | -0.3 | -0.09 | -4.5 | -1.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 86-104 | 45.3 | 49.2 | -3.9 | -30.53 | -16.1 |  | DROP: below break-even |
| pin_price | 19-34 | 35.8 | 43.3 | -7.5 | -9.7 | -18.3 |  | no edge shown yet |
| pin_lead | 8-7 | 53.3 | 50.2 | 3.2 | +0.47 | 3.1 |  | keep collecting (15/40) |
| follow_move | 330-270-19 | 55.0 | 50.4 | 4.6 | +30.58 | 4.9 |  | no edge shown yet |
| fd_juice | 115-111 | 50.9 | 49.5 | 1.4 | -14.25 | -6.3 |  | no edge shown yet |
| follow_move+pin_value | 4-5 | 44.4 | 51.8 | -7.3 | -1.51 | -16.8 |  | keep collecting (9/40) |
| fd_juice+pin_value | 5-2 | 71.4 | 48.2 | 23.3 | +2.43 | 34.7 |  | keep collecting (7/40) |
| follow_move+pin_price | 8-9 | 47.1 | 43.6 | 3.4 | +0.72 | 4.2 |  | keep collecting (17/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 45.2 | -11.8 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.9 | -0.9 | -0.27 | -4.5 |  | keep collecting (6/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 51.0 | 15.6 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_value | 87-88 | 49.7 | 49.6 | 0.1 | -14.29 | -8.2 | 0.14 | no edge shown yet |
| pin_price | 20-33 | 37.7 | 44.1 | -6.4 | -6.35 | -12.0 | -0.05 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 45-34-6 | 57.0 | 49.8 | 7.1 | +5.44 | 6.4 | -0.53 | no edge shown yet |
| fd_juice | 17-15 | 53.1 | 50.4 | 2.7 | -0.22 | -0.7 | 0.5 | keep collecting (32/40) |
| follow_move+pin_price | 0-5 | 0.0 | 40.4 | -40.4 | -5.0 | -100.0 | -1.34 | keep collecting (5/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 51.1 | -26.1 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.4 | 46.6 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 1-2 | 33.3 | 49.7 | -16.4 | -1.09 | -36.4 | -0.33 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 139-151 | 47.9 | 49.7 | -1.8 | -32.99 | -11.4 |  | DROP: below break-even |
| pin_price | 24-46 | 34.3 | 43.4 | -9.1 | -16.57 | -23.7 |  | no edge shown yet |
| pin_lead | 9-7 | 56.2 | 50.0 | 6.2 | +1.27 | 7.9 |  | keep collecting (16/40) |
| follow_move | 421-357-29 | 54.1 | 50.2 | 3.9 | +24.6 | 3.0 |  | no edge shown yet |
| fd_juice | 152-151 | 50.2 | 49.7 | 0.5 | -22.86 | -7.5 |  | no edge shown yet |
| follow_move+pin_price | 8-13 | 38.1 | 42.1 | -4.0 | -3.28 | -15.6 |  | keep collecting (21/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 50.6 | 24.4 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 5-6 | 45.5 | 51.4 | -5.9 | -1.59 | -14.4 |  | keep collecting (11/40) |
| fd_juice+pin_price | 1-3 | 25.0 | 46.6 | -21.6 | -2.23 | -55.8 |  | keep collecting (4/40) |
| fd_juice+pin_value | 5-2 | 71.4 | 48.5 | 22.9 | +2.43 | 34.7 |  | keep collecting (7/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.8 | -0.8 | -0.27 | -4.5 |  | keep collecting (6/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 139-151 | 47.9 | -1.8 | -11.4 |
| pin_value | close | 1h\|spread | 36-55 | 39.6 | -10.2 | -24.0 |
| pin_value | close | 1h\|total | 44-39 | 53.0 | 3.1 | -3.5 |
| pin_value | close | 1h\|tt | 59-57 | 50.9 | 1.4 | -7.1 |
| pin_value | close | pin $20k+ | 29-49 | 37.2 | -12.9 | -27.9 |
| pin_value | close | pin $5-20k | 50-46 | 52.1 | 2.5 | -4.6 |
| pin_value | close | pin <$5k | 60-56 | 51.7 | 2.1 | -5.8 |
| pin_price | close | 1h | 24-46 | 34.3 | -9.1 | -23.7 |
| pin_price | close | 1h\|ml | 8-32 | 20.0 | -19.1 | -44.8 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 9.3 | 18.2 |
| pin_price | close | 1h\|total | 4-2 | 66.7 | 17.9 | 26.7 |
| pin_price | close | 1h\|tt | 9-10 | 47.4 | -1.4 | -6.0 |
| pin_price | close | pin $20k+ | 7-7 | 50.0 | 6.1 | 26.6 |
| pin_price | close | pin $5-20k | 9-31 | 22.5 | -18.6 | -50.2 |
| pin_price | close | pin <$5k | 8-8 | 50.0 | 1.3 | -1.4 |
| pin_lead | close | 1h | 9-7 | 56.2 | 6.2 | 7.9 |
| pin_lead | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -21.5 |
| pin_lead | close | 1h\|total | 6-4 | 60.0 | 10.0 | 25.6 |
| pin_lead | close | pin $20k+ | 4-3 | 57.1 | 6.6 | 7.7 |
| pin_lead | close | pin $5-20k | 5-4 | 55.6 | 6.0 | 8.1 |
| follow_move | close | 1h | 156-147-6 | 51.5 | 0.7 | -2.3 |
| follow_move | close | 1h\|ml | 53-43-6 | 55.2 | 4.4 | -3.0 |
| follow_move | close | 1h\|spread | 29-20 | 59.2 | 8.9 | 12.0 |
| follow_move | close | 1h\|total | 26-28 | 48.1 | -3.1 | -4.2 |
| follow_move | close | 1h\|tt | 48-56 | 46.2 | -4.5 | -7.5 |
| follow_move | close | 2h | 184-134-5 | 57.9 | 7.9 | 10.4 |
| follow_move | close | 2h\|ml | 46-54-5 | 46.0 | -3.2 | -15.1 |
| follow_move | close | 2h\|spread | 28-19 | 59.6 | 9.5 | 15.6 |
| follow_move | close | 2h\|total | 47-22 | 68.1 | 17.8 | 30.4 |
| follow_move | close | 2h\|tt | 63-39 | 61.8 | 11.2 | 20.9 |
| follow_move | close | pin $20k+ | 42-28-2 | 60.0 | 9.0 | 11.1 |
| follow_move | close | pin $5-20k | 68-68-4 | 50.0 | -0.5 | -8.1 |
| follow_move | close | pin <$5k | 46-51 | 47.4 | -3.5 | -4.0 |
| follow_move | close | q4 | 81-76-18 | 51.6 | 1.8 | -1.1 |
| follow_move | close | q4\|ml | 41-48-18 | 46.1 | -3.2 | -11.2 |
| follow_move | close | q4\|spread | 4-10 | 28.6 | -21.8 | -44.6 |
| follow_move | close | q4\|total | 36-18 | 66.7 | 16.1 | 30.3 |
| fd_juice | close | 1h | 56-53 | 51.4 | 1.8 | -5.1 |
| fd_juice | close | 1h\|spread | 15-14 | 51.7 | 1.9 | -3.9 |
| fd_juice | close | 1h\|total | 12-14 | 46.2 | -3.3 | -13.2 |
| fd_juice | close | 1h\|tt | 29-25 | 53.7 | 4.1 | -1.8 |
| fd_juice | close | 2h | 61-61 | 50.0 | 0.3 | -8.0 |
| fd_juice | close | 2h\|spread | 13-18 | 41.9 | -7.9 | -21.7 |
| fd_juice | close | 2h\|total | 13-13 | 50.0 | 0.6 | -7.1 |
| fd_juice | close | 2h\|tt | 35-30 | 53.8 | 4.1 | -1.9 |
| fd_juice | close | pin $20k+ | 13-12 | 52.0 | 2.6 | -4.0 |
| fd_juice | close | pin $5-20k | 16-21 | 43.2 | -6.0 | -18.9 |
| fd_juice | close | pin <$5k | 27-20 | 57.4 | 7.4 | 5.2 |
| fd_juice | close | q4 | 35-37 | 48.6 | -1.1 | -10.4 |
| fd_juice | close | q4\|spread | 16-26 | 38.1 | -11.8 | -30.0 |
| fd_juice | close | q4\|total | 19-11 | 63.3 | 13.8 | 17.1 |
| follow_move+pin_price | close | 1h | 8-13 | 38.1 | -4.0 | -15.6 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.4 | 38.6 |
| follow_move+pin_value | close | 1h | 5-6 | 45.5 | -5.9 | -14.4 |
| fd_juice+pin_price | close | 1h | 1-3 | 25.0 | -21.6 | -55.8 |
| fd_juice+pin_value | close | 1h | 5-2 | 71.4 | 22.9 | 34.7 |
| fd_juice+pin_lead | close | 1h | 3-3 | 50.0 | -0.8 | -4.5 |
| follow_move+pin_price | close | 1h\|ml | 4-10 | 28.6 | -10.5 | -30.1 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 51.2 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.3 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.8 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 1-2 | 33.3 | -17.1 | -36.4 |
| fd_juice+pin_value | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -8.4 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.3 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.2 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-1 | 66.7 | 15.4 | 27.3 |
| follow_move+pin_value | close | 1h\|total | 1-1 | 50.0 | -3.7 | -4.5 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.4 | 24.7 |
| follow_move+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.3 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.4 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 3-2 | 60.0 | 12.0 | 20.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-2 | 33.3 | -13.3 | -41.0 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.4 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.7 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 9.8 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-3 | 57.1 | 14.3 | 31.9 |
| fd_juice+pin_lead | close | pin $20k+ | 1-2 | 33.3 | -17.1 | -36.4 |
| fd_juice+pin_value | close | pin $20k+ | 1-1 | 50.0 | 0.0 | -8.4 |
| follow_move+pin_price | close | pin $5-20k | 2-10 | 16.7 | -24.2 | -62.2 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.3 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.8 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 1-3 | 25.0 | -26.9 | -52.3 |
| fd_juice+pin_lead | close | pin $5-20k | 2-1 | 66.7 | 15.4 | 27.3 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.4 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 2-0 | 100.0 | 53.4 | 97.2 |
| fd_juice+pin_price | close | pin <$5k | 1-2 | 33.3 | -13.3 | -41.0 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.4 | 98.0 |
| pin_value | early | 1h | 87-88 | 49.7 | 0.1 | -8.2 |
| pin_value | early | 1h\|spread | 30-31 | 49.2 | -0.6 | -9.7 |
| pin_value | early | 1h\|total | 33-31 | 51.6 | 1.8 | -2.8 |
| pin_value | early | 1h\|tt | 24-26 | 48.0 | -1.3 | -13.3 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -50.4 | -100.0 |
| pin_value | early | pin $5-20k | 6-4 | 60.0 | 10.0 | 14.2 |
| pin_value | early | pin <$5k | 81-81 | 50.0 | 0.4 | -7.9 |
| pin_price | early | 1h | 20-33 | 37.7 | -6.4 | -12.0 |
| pin_price | early | 1h\|ml | 8-18 | 30.8 | -8.4 | -14.2 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 10.2 | 21.0 |
| pin_price | early | 1h\|total | 1-1 | 50.0 | 3.7 | 5.0 |
| pin_price | early | 1h\|tt | 8-12 | 40.0 | -9.0 | -19.0 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.2 | 130.6 |
| pin_price | early | pin <$5k | 17-33 | 34.0 | -9.9 | -20.5 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.7 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.7 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.7 | -100.0 |
| follow_move | early | 1h | 15-17-1 | 46.9 | -2.6 | -15.7 |
| follow_move | early | 1h\|ml | 7-9-1 | 43.8 | -4.7 | -30.4 |
| follow_move | early | 1h\|spread | 1-0 | 100.0 | 51.2 | 90.9 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.6 | 16.6 |
| follow_move | early | 1h\|tt | 3-5 | 37.5 | -12.5 | -26.1 |
| follow_move | early | 2h | 20-8-1 | 71.4 | 20.4 | 34.6 |
| follow_move | early | 2h\|ml | 10-4-1 | 71.4 | 15.9 | 31.2 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 37.0 | 62.0 |
| follow_move | early | 2h\|tt | 5-3 | 62.5 | 15.9 | 20.4 |
| follow_move | early | pin <$5k | 15-16-1 | 48.4 | -1.5 | -13.1 |
| follow_move | early | q4 | 10-9-4 | 52.6 | 4.0 | 2.6 |
| follow_move | early | q4\|ml | 6-7-4 | 46.2 | -2.9 | -7.8 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -48.8 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 32.2 | 58.6 |
| fd_juice | early | 1h | 7-9 | 43.8 | -7.3 | -17.2 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.8 | -24.3 |
| fd_juice | early | 1h\|total | 2-2 | 50.0 | -1.9 | -3.5 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.6 | -20.0 |
| fd_juice | early | 2h | 8-5 | 61.5 | 12.1 | 13.6 |
| fd_juice | early | 2h\|spread | 1-2 | 33.3 | -16.3 | -36.4 |
| fd_juice | early | 2h\|total | 6-0 | 100.0 | 50.0 | 84.7 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.3 | -55.8 |
| fd_juice | early | pin <$5k | 6-9 | 40.0 | -11.2 | -23.9 |
| fd_juice | early | q4 | 2-1 | 66.7 | 15.4 | 25.8 |
| fd_juice | early | q4\|total | 2-1 | 66.7 | 15.4 | 25.8 |
| follow_move+pin_price | early | 1h | 0-5 | 0.0 | -40.4 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -26.1 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | 1h | 1-2 | 33.3 | -16.4 | -36.4 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.7 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-4 | 0.0 | -37.2 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -51.2 | -100.0 |
| follow_move+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.2 | 90.9 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.7 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.7 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.8 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.6 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.4 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-5 | 0.0 | -40.4 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -26.1 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 1-2 | 33.3 | -16.4 | -36.4 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.7 | -100.0 |
