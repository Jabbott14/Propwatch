# NFL period scorecard — halves, quarters, team totals

Generated 2027-01-02 08:04 UTC. 1259 graded period markets.

## Read this first: fit vs forward

**328 markets before 2026-11-17 (fit) · 931 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Action Network serves no periods, so these lines come from the FanDuel event
feed and Pinnacle's `s;1;*` keys. **There are no tickets/money splits on any
period market**, so every signal here is handicap or price. Pinnacle's `s;3;*`
keys are excluded: tested against realised quarter scores they fit Q1 and Q3
about equally, so quarters are graded off FanDuel alone rather than guessed.
Everything settles from the boxscore linescore.

Base rates on this sample:

- **spread**: default side won 50.6% (n=255)
- **total**: default side won 46.1% (n=304)
- **ml**: default side won 63.0% (n=300)
- **tt**: default side won 46.6% (n=369)

Proposals appear at 40 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 68-70 | 49.3 | 49.5 | -0.2 | -12.53 | -9.1 | 0.14 | no edge shown yet |
| pin_price | 16-26-1 | 38.1 | 43.1 | -5.0 | -4.48 | -10.4 | -0.28 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 28-17-7 | 62.2 | 51.5 | 10.8 | +6.34 | 12.2 | -0.31 | no edge shown yet |
| fd_juice | 10-12 | 45.5 | 50.4 | -4.9 | -3.21 | -14.6 | 0.64 | keep collecting (22/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |
| follow_move+pin_price | 0-3 | 0.0 | 43.7 | -43.7 | -3.0 | -100.0 | -2.0 | keep collecting (3/40) |
| fd_juice+pin_value | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | 0.33 | keep collecting (3/40) |
| follow_move+pin_value | 1-1 | 50.0 | 50.9 | -0.9 | -0.09 | -4.5 | -1.0 | keep collecting (2/40) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 90-109 | 45.2 | 49.4 | -4.1 | -32.1 | -16.1 |  | DROP: below break-even |
| pin_price | 19-35-1 | 35.2 | 43.0 | -7.8 | -10.7 | -19.4 |  | no edge shown yet |
| pin_lead | 8-7 | 53.3 | 50.1 | 3.2 | +0.47 | 3.1 |  | keep collecting (15/40) |
| follow_move | 336-286-21 | 54.0 | 50.4 | 3.6 | +18.68 | 2.9 |  | no edge shown yet |
| fd_juice | 120-117 | 50.6 | 49.4 | 1.2 | -15.72 | -6.6 |  | no edge shown yet |
| follow_move+pin_value | 4-5 | 44.4 | 51.7 | -7.2 | -1.51 | -16.8 |  | keep collecting (9/40) |
| fd_juice+pin_value | 5-2 | 71.4 | 48.1 | 23.3 | +2.43 | 34.7 |  | keep collecting (7/40) |
| follow_move+pin_price | 8-10 | 44.4 | 43.1 | 1.3 | -0.28 | -1.6 |  | keep collecting (18/40) |
| fd_juice+pin_price | 1-2 | 33.3 | 45.2 | -11.9 | -1.23 | -41.0 |  | keep collecting (3/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.8 | -0.8 | -0.27 | -4.5 |  | keep collecting (6/40) |
| pin_lead+pin_value | 2-1 | 66.7 | 51.2 | 15.5 | +0.74 | 24.7 |  | keep collecting (3/40) |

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
| pin_value | 92-92 | 50.0 | 49.8 | 0.2 | -14.06 | -7.6 | 0.11 | no edge shown yet |
| pin_price | 20-34-1 | 37.0 | 43.9 | -6.9 | -7.35 | -13.4 | -0.17 | no edge shown yet |
| pin_lead | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 2.0 | keep collecting (1/40) |
| follow_move | 47-36-8 | 56.6 | 49.9 | 6.7 | +4.82 | 5.3 | -0.28 | no edge shown yet |
| fd_juice | 19-17 | 52.8 | 50.1 | 2.7 | -0.51 | -1.4 | 0.5 | keep collecting (36/40) |
| follow_move+pin_price | 0-5 | 0.0 | 40.3 | -40.3 | -5.0 | -100.0 | -1.34 | keep collecting (5/40) |
| fd_juice+pin_value | 1-3 | 25.0 | 51.0 | -26.0 | -2.38 | -59.6 | 0.5 | keep collecting (4/40) |
| fd_juice+pin_price | 1-0 | 100.0 | 53.4 | 46.6 | +1.0 | 100.0 | 2.0 | keep collecting (1/40) |
| follow_move+pin_value | 1-2 | 33.3 | 50.0 | -16.7 | -1.09 | -36.4 | -0.33 | keep collecting (3/40) |
| pin_lead+pin_value | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 2.0 | redundant -- identical record to pin_lead alone, not independent confirmation |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 143-156 | 47.8 | 49.8 | -2.0 | -34.56 | -11.6 |  | DROP: below break-even |
| pin_price | 24-47-1 | 33.8 | 43.2 | -9.4 | -17.57 | -24.4 |  | no edge shown yet |
| pin_lead | 9-7 | 56.2 | 50.0 | 6.2 | +1.27 | 7.9 |  | keep collecting (16/40) |
| follow_move | 427-373-31 | 53.4 | 50.2 | 3.1 | +12.71 | 1.5 |  | no edge shown yet |
| fd_juice | 157-157 | 50.0 | 49.6 | 0.4 | -24.33 | -7.7 |  | no edge shown yet |
| follow_move+pin_price | 8-14 | 36.4 | 41.7 | -5.3 | -4.29 | -19.5 |  | keep collecting (22/40) |
| pin_lead+pin_value | 3-1 | 75.0 | 50.8 | 24.2 | +1.54 | 38.6 |  | keep collecting (4/40) |
| follow_move+pin_value | 5-6 | 45.5 | 51.4 | -5.9 | -1.59 | -14.4 |  | keep collecting (11/40) |
| fd_juice+pin_price | 1-3 | 25.0 | 46.5 | -21.5 | -2.23 | -55.8 |  | keep collecting (4/40) |
| fd_juice+pin_value | 5-2 | 71.4 | 48.5 | 23.0 | +2.43 | 34.7 |  | keep collecting (7/40) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.8 | -0.8 | -0.27 | -4.5 |  | keep collecting (6/40) |

## By period, market and Pinnacle limit (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 143-156 | 47.8 | -2.0 | -11.6 |
| pin_value | close | 1h\|spread | 38-56 | 40.4 | -9.4 | -22.5 |
| pin_value | close | 1h\|total | 45-41 | 52.3 | 2.2 | -4.7 |
| pin_value | close | 1h\|tt | 60-59 | 50.4 | 0.8 | -7.8 |
| pin_value | close | pin $20k+ | 31-50 | 38.3 | -11.8 | -26.0 |
| pin_value | close | pin $5-20k | 51-48 | 51.5 | 1.8 | -5.7 |
| pin_value | close | pin <$5k | 61-58 | 51.3 | 1.6 | -6.6 |
| pin_price | close | 1h | 24-47-1 | 33.8 | -9.4 | -24.4 |
| pin_price | close | 1h\|ml | 8-33-1 | 19.5 | -19.4 | -45.1 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 9.6 | 18.2 |
| pin_price | close | 1h\|total | 4-2 | 66.7 | 18.0 | 26.7 |
| pin_price | close | 1h\|tt | 9-10 | 47.4 | -1.4 | -6.0 |
| pin_price | close | pin $20k+ | 7-8-1 | 46.7 | 3.5 | 17.1 |
| pin_price | close | pin $5-20k | 9-31 | 22.5 | -18.4 | -50.2 |
| pin_price | close | pin <$5k | 8-8 | 50.0 | 1.3 | -1.4 |
| pin_lead | close | 1h | 9-7 | 56.2 | 6.2 | 7.9 |
| pin_lead | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -21.5 |
| pin_lead | close | 1h\|total | 6-4 | 60.0 | 10.0 | 25.6 |
| pin_lead | close | pin $20k+ | 4-3 | 57.1 | 6.6 | 7.7 |
| pin_lead | close | pin $5-20k | 5-4 | 55.6 | 6.0 | 8.1 |
| follow_move | close | 1h | 161-152-7 | 51.4 | 0.8 | -2.7 |
| follow_move | close | 1h\|ml | 54-44-7 | 55.1 | 4.3 | -3.5 |
| follow_move | close | 1h\|spread | 30-22 | 57.7 | 7.5 | 9.2 |
| follow_move | close | 1h\|total | 27-29 | 48.2 | -2.9 | -4.2 |
| follow_move | close | 1h\|tt | 50-57 | 46.7 | -3.9 | -6.7 |
| follow_move | close | 2h | 184-142-6 | 56.4 | 6.5 | 7.7 |
| follow_move | close | 2h\|ml | 46-56-6 | 45.1 | -4.1 | -16.6 |
| follow_move | close | 2h\|spread | 28-21 | 57.1 | 7.1 | 10.9 |
| follow_move | close | 2h\|total | 47-24 | 66.2 | 16.0 | 26.7 |
| follow_move | close | 2h\|tt | 63-41 | 60.6 | 10.1 | 18.5 |
| follow_move | close | pin $20k+ | 44-31-3 | 58.7 | 7.8 | 8.0 |
| follow_move | close | pin $5-20k | 69-69-4 | 50.0 | -0.5 | -8.0 |
| follow_move | close | pin <$5k | 48-52 | 48.0 | -2.8 | -3.3 |
| follow_move | close | q4 | 82-79-18 | 50.9 | 1.0 | -2.5 |
| follow_move | close | q4\|ml | 42-50-18 | 45.7 | -3.8 | -12.4 |
| follow_move | close | q4\|spread | 4-11 | 26.7 | -23.5 | -48.3 |
| follow_move | close | q4\|total | 36-18 | 66.7 | 16.1 | 30.3 |
| fd_juice | close | 1h | 58-55 | 51.3 | 1.8 | -5.1 |
| fd_juice | close | 1h\|spread | 15-14 | 51.7 | 1.8 | -3.9 |
| fd_juice | close | 1h\|total | 13-14 | 48.1 | -1.1 | -9.7 |
| fd_juice | close | 1h\|tt | 30-27 | 52.6 | 3.2 | -3.5 |
| fd_juice | close | 2h | 63-63 | 50.0 | 0.3 | -8.0 |
| fd_juice | close | 2h\|spread | 13-18 | 41.9 | -8.0 | -21.7 |
| fd_juice | close | 2h\|total | 14-13 | 51.9 | 2.6 | -3.3 |
| fd_juice | close | 2h\|tt | 36-32 | 52.9 | 3.2 | -3.6 |
| fd_juice | close | pin $20k+ | 13-12 | 52.0 | 2.5 | -4.0 |
| fd_juice | close | pin $5-20k | 17-21 | 44.7 | -4.3 | -16.3 |
| fd_juice | close | pin <$5k | 28-22 | 56.0 | 6.1 | 2.9 |
| fd_juice | close | q4 | 36-39 | 48.0 | -1.8 | -11.3 |
| fd_juice | close | q4\|spread | 16-27 | 37.2 | -12.7 | -31.6 |
| fd_juice | close | q4\|total | 20-12 | 62.5 | 13.0 | 16.0 |
| follow_move+pin_price | close | 1h | 8-14 | 36.4 | -5.3 | -19.5 |
| pin_lead+pin_value | close | 1h | 3-1 | 75.0 | 24.2 | 38.6 |
| follow_move+pin_value | close | 1h | 5-6 | 45.5 | -5.9 | -14.4 |
| fd_juice+pin_price | close | 1h | 1-3 | 25.0 | -21.5 | -55.8 |
| fd_juice+pin_value | close | 1h | 5-2 | 71.4 | 23.0 | 34.7 |
| fd_juice+pin_lead | close | 1h | 3-3 | 50.0 | -0.8 | -4.5 |
| follow_move+pin_price | close | 1h\|ml | 4-11 | 26.7 | -12.1 | -34.8 |
| pin_lead+pin_value | close | 1h\|spread | 1-0 | 100.0 | 50.6 | 80.0 |
| follow_move+pin_value | close | 1h\|spread | 3-4 | 42.9 | -7.2 | -20.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 49.4 | 90.9 |
| fd_juice+pin_lead | close | 1h\|spread | 1-2 | 33.3 | -16.9 | -36.4 |
| fd_juice+pin_value | close | 1h\|spread | 1-1 | 50.0 | 0.0 | -8.4 |
| fd_juice+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.1 | -100.0 |
| fd_juice+pin_value | close | 1h\|total | 3-0 | 100.0 | 51.3 | 87.3 |
| fd_juice+pin_lead | close | 1h\|total | 2-1 | 66.7 | 15.4 | 27.3 |
| follow_move+pin_value | close | 1h\|total | 1-1 | 50.0 | -3.9 | -4.5 |
| pin_lead+pin_value | close | 1h\|total | 2-1 | 66.7 | 15.4 | 24.7 |
| follow_move+pin_price | close | 1h\|total | 0-1 | 0.0 | -46.1 | -100.0 |
| follow_move+pin_value | close | 1h\|tt | 1-1 | 50.0 | -3.4 | -3.7 |
| follow_move+pin_price | close | 1h\|tt | 3-2 | 60.0 | 12.0 | 20.5 |
| fd_juice+pin_price | close | 1h\|tt | 1-2 | 33.3 | -13.3 | -41.0 |
| fd_juice+pin_value | close | 1h\|tt | 1-1 | 50.0 | 3.4 | -1.0 |
| pin_lead+pin_value | close | pin $20k+ | 2-0 | 100.0 | 48.3 | 81.7 |
| follow_move+pin_value | close | pin $20k+ | 3-2 | 60.0 | 9.9 | 11.6 |
| follow_move+pin_price | close | pin $20k+ | 4-4 | 50.0 | 8.1 | 15.4 |
| fd_juice+pin_lead | close | pin $20k+ | 1-2 | 33.3 | -16.9 | -36.4 |
| fd_juice+pin_value | close | pin $20k+ | 1-1 | 50.0 | 0.0 | -8.4 |
| follow_move+pin_price | close | pin $5-20k | 2-10 | 16.7 | -24.1 | -62.2 |
| fd_juice+pin_price | close | pin $5-20k | 0-1 | 0.0 | -46.1 | -100.0 |
| fd_juice+pin_value | close | pin $5-20k | 3-1 | 75.0 | 26.8 | 40.5 |
| follow_move+pin_value | close | pin $5-20k | 1-3 | 25.0 | -27.0 | -52.3 |
| fd_juice+pin_lead | close | pin $5-20k | 2-1 | 66.7 | 15.4 | 27.3 |
| pin_lead+pin_value | close | pin $5-20k | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move+pin_value | close | pin <$5k | 1-1 | 50.0 | -3.4 | -3.7 |
| follow_move+pin_price | close | pin <$5k | 2-0 | 100.0 | 53.4 | 97.2 |
| fd_juice+pin_price | close | pin <$5k | 1-2 | 33.3 | -13.3 | -41.0 |
| fd_juice+pin_value | close | pin <$5k | 1-0 | 100.0 | 53.4 | 98.0 |
| pin_value | early | 1h | 92-92 | 50.0 | 0.2 | -7.6 |
| pin_value | early | 1h\|spread | 32-32 | 50.0 | 0.1 | -7.8 |
| pin_value | early | 1h\|total | 35-32 | 52.2 | 2.4 | -1.7 |
| pin_value | early | 1h\|tt | 25-28 | 47.2 | -2.4 | -14.9 |
| pin_value | early | pin $20k+ | 0-3 | 0.0 | -50.2 | -100.0 |
| pin_value | early | pin $5-20k | 6-4 | 60.0 | 10.0 | 14.2 |
| pin_value | early | pin <$5k | 86-85 | 50.3 | 0.5 | -7.3 |
| pin_price | early | 1h | 20-34-1 | 37.0 | -6.9 | -13.4 |
| pin_price | early | 1h\|ml | 8-19-1 | 29.6 | -9.3 | -16.8 |
| pin_price | early | 1h\|spread | 3-2 | 60.0 | 10.1 | 21.0 |
| pin_price | early | 1h\|total | 1-1 | 50.0 | 3.9 | 5.0 |
| pin_price | early | 1h\|tt | 8-12 | 40.0 | -9.0 | -19.0 |
| pin_price | early | pin $5-20k | 3-0 | 100.0 | 51.3 | 130.6 |
| pin_price | early | pin <$5k | 17-34-1 | 33.3 | -10.3 | -21.7 |
| pin_lead | early | 1h | 0-1 | 0.0 | -53.9 | -100.0 |
| pin_lead | early | 1h\|total | 0-1 | 0.0 | -53.9 | -100.0 |
| pin_lead | early | pin <$5k | 0-1 | 0.0 | -53.9 | -100.0 |
| follow_move | early | 1h | 16-18-2 | 47.1 | -2.4 | -14.9 |
| follow_move | early | 1h\|ml | 7-9-2 | 43.8 | -4.6 | -28.7 |
| follow_move | early | 1h\|spread | 1-1 | 50.0 | 0.0 | -4.5 |
| follow_move | early | 1h\|total | 4-3 | 57.1 | 5.5 | 16.6 |
| follow_move | early | 1h\|tt | 4-5 | 44.4 | -5.2 | -14.0 |
| follow_move | early | 2h | 20-9-2 | 69.0 | 18.1 | 29.1 |
| follow_move | early | 2h\|ml | 10-4-2 | 71.4 | 15.9 | 29.2 |
| follow_move | early | 2h\|total | 5-1 | 83.3 | 37.3 | 62.0 |
| follow_move | early | 2h\|tt | 5-4 | 55.6 | 8.9 | 7.0 |
| follow_move | early | pin <$5k | 16-17-2 | 48.5 | -1.4 | -12.5 |
| follow_move | early | q4 | 11-9-4 | 55.0 | 5.6 | 4.8 |
| follow_move | early | q4\|ml | 7-7-4 | 50.0 | 0.0 | -4.3 |
| follow_move | early | q4\|spread | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | early | q4\|total | 4-1 | 80.0 | 32.4 | 58.6 |
| fd_juice | early | 1h | 8-9 | 47.1 | -3.7 | -11.5 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.9 | -24.3 |
| fd_juice | early | 1h\|total | 3-2 | 60.0 | 9.2 | 13.2 |
| fd_juice | early | 1h\|tt | 3-4 | 42.9 | -8.6 | -20.0 |
| fd_juice | early | 2h | 9-6 | 60.0 | 10.7 | 11.1 |
| fd_juice | early | 2h\|spread | 1-3 | 25.0 | -25.0 | -52.3 |
| fd_juice | early | 2h\|total | 7-0 | 100.0 | 50.6 | 85.6 |
| fd_juice | early | 2h\|tt | 1-3 | 25.0 | -23.3 | -55.8 |
| fd_juice | early | pin <$5k | 7-9 | 43.8 | -7.1 | -17.4 |
| fd_juice | early | q4 | 2-2 | 50.0 | 0.0 | -5.6 |
| fd_juice | early | q4\|total | 2-2 | 50.0 | 0.0 | -5.6 |
| follow_move+pin_price | early | 1h | 0-5 | 0.0 | -40.3 | -100.0 |
| fd_juice+pin_value | early | 1h | 1-3 | 25.0 | -26.0 | -59.6 |
| fd_juice+pin_price | early | 1h | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | 1h | 1-2 | 33.3 | -16.7 | -36.4 |
| pin_lead+pin_value | early | 1h | 0-1 | 0.0 | -53.9 | -100.0 |
| follow_move+pin_price | early | 1h\|ml | 0-4 | 0.0 | -37.0 | -100.0 |
| fd_juice+pin_value | early | 1h\|spread | 0-1 | 0.0 | -50.6 | -100.0 |
| follow_move+pin_value | early | 1h\|spread | 1-0 | 100.0 | 50.6 | 90.9 |
| pin_lead+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.9 | -100.0 |
| follow_move+pin_value | early | 1h\|total | 0-1 | 0.0 | -53.9 | -100.0 |
| fd_juice+pin_value | early | 1h\|tt | 1-2 | 33.3 | -17.8 | -46.1 |
| fd_juice+pin_price | early | 1h\|tt | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | 1h\|tt | 0-1 | 0.0 | -46.6 | -100.0 |
| follow_move+pin_price | early | 1h\|tt | 0-1 | 0.0 | -53.4 | -100.0 |
| follow_move+pin_price | early | pin <$5k | 0-5 | 0.0 | -40.3 | -100.0 |
| fd_juice+pin_value | early | pin <$5k | 1-3 | 25.0 | -26.0 | -59.6 |
| fd_juice+pin_price | early | pin <$5k | 1-0 | 100.0 | 46.6 | 100.0 |
| follow_move+pin_value | early | pin <$5k | 1-2 | 33.3 | -16.7 | -36.4 |
| pin_lead+pin_value | early | pin <$5k | 0-1 | 0.0 | -53.9 | -100.0 |
