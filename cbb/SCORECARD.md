# CBB scorecard

Generated 2026-11-29 12:40 UTC. 1101 graded games (30 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 417 on or after it (forward).**

Every signal, threshold and PROMOTE/DROP label here was chosen while looking at
the games before 2026-11-21. `pin_value` went 108-68 in first halves --
fitted and scored on the same 176 games, never tested on one it did not help
choose. So every record appears twice:

- **FIT** — in-sample. A label here is a **hypothesis**.
- **FORWARD** — out-of-sample. A label here is **evidence**.

Base rates are measured separately in each period, so the forward test is not
scored against the fit window's own favourite rate.

The board weights a signal by its FIT edge until it has
30 decided forward outcomes, then by its FORWARD edge. Changing any
threshold moves the holdout date and restarts the forward test.

Each signal is graded on **every** game it had an opinion on, at the FanDuel price
available at that moment. EARLY = one hour after the line was first seen. CLOSE =
last number before tip. Break-even at -110 is 52.4%. CLV = points of closing-line
value; positive means the number you would have taken beat the close.

`expected %` is the base rate of the sides that signal actually picked, measured
on this sample. `edge` is hit% minus that. A signal that is structurally long
favourites or overs beats 50% whenever those run, which is not an edge -- this
sample ran **46.2% favourites** (n=1100) and **50.3% overs** (n=1101) and **70.9% moneyline favourites** (n=973).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=417 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 30-38 | 44.1 | 39.3 | 4.8 | +17.32 | 25.5 | 1.05 | 52.9 | no edge shown yet |
| pin_move | both | 9-20 | 31.0 | 50.8 | -19.8 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 38.1 | 6.4 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 362-355 | 50.5 | 49.2 | 1.3 | -16.66 | -2.3 | 0.11 | 40.2 | no edge shown yet |
| rlm_ratio | both | 13-17 | 43.3 | 41.7 | 1.7 | +15.53 | 51.8 | 0.67 | 56.7 | no edge shown yet |
| money_level | both | 84-68 | 55.3 | 57.4 | -2.1 | -18.31 | -12.0 | -0.54 | 32.9 | no edge shown yet |
| sharp_gap | both | 66-70 | 48.5 | 50.0 | -1.5 | +3.08 | 2.3 | 0.18 | 44.9 | no edge shown yet |
| money_moving | both | 57-47 | 54.8 | 49.2 | 5.6 | +17.63 | 16.9 | 0.53 | 50.0 | no edge shown yet |
| pin_value | both | 24-24 | 50.0 | 49.5 | 0.5 | -2.63 | -5.5 | 0.21 | 39.6 | no edge shown yet |
| consensus_gap | both | 205-180 | 53.2 | 52.3 | 1.0 | -14.13 | -3.7 | 0.43 | 48.3 | no edge shown yet |
| follow_move+money_level | both | 31-20 | 60.8 | 57.4 | 3.4 | -5.15 | -10.1 | 0.01 | 35.3 | no edge shown yet |
| follow_move+sharp_gap | both | 29-28 | 50.9 | 48.1 | 2.8 | +13.86 | 24.3 | 0.69 | 47.4 | no edge shown yet |
| money_level+sharp_gap | both | 44-40 | 52.4 | 55.6 | -3.2 | -11.41 | -13.6 | -0.36 | 36.9 | no edge shown yet |
| follow_move+money_moving | both | 25-21 | 54.3 | 47.9 | 6.4 | +17.86 | 38.8 | 0.78 | 47.8 | no edge shown yet |
| money_level+money_moving | both | 28-18 | 60.9 | 55.4 | 5.4 | +0.93 | 2.0 | 0.19 | 43.5 | no edge shown yet |
| consensus_gap+money_level | both | 28-20 | 58.3 | 61.0 | -2.7 | -5.89 | -12.3 | -0.69 | 29.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 30-38 | 44.1 | 39.3 | 4.8 | +17.32 | 25.5 | 1.05 | 52.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-17 | 43.3 | 41.7 | 1.7 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 11-11 | 50.0 | 40.1 | 9.9 | +19.41 | 88.2 | 0.81 | 54.5 | keep collecting (22/30) |
| rlm_quiet+sharp_gap | both | 12-14 | 46.2 | 40.8 | 5.3 | +17.31 | 66.6 | 1.08 | 53.8 | keep collecting (26/30) |
| rlm_ratio+sharp_gap | both | 13-17 | 43.3 | 41.7 | 1.7 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 30-24 | 55.6 | 55.2 | 0.4 | +3.55 | 6.6 | 0.89 | 57.4 | no edge shown yet |
| money_moving+rlm_quiet | both | 12-12 | 50.0 | 40.2 | 9.8 | +19.24 | 80.2 | 1.26 | 54.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | both | 10-7 | 58.8 | 40.9 | 18.0 | +21.57 | 126.9 | 1.78 | 70.6 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 34-31 | 52.3 | 47.5 | 4.8 | +17.71 | 27.2 | 0.7 | 53.8 | no edge shown yet |
| consensus_gap+money_moving | both | 12-7 | 63.2 | 52.4 | 10.7 | +9.08 | 47.8 | 1.34 | 63.2 | keep collecting (19/30) |
| consensus_gap+sharp_gap | both | 18-19 | 48.6 | 54.8 | -6.1 | -0.02 | -0.1 | -0.29 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 46.0 | -21.0 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.6 | -14.2 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 39.1 | 20.9 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 40.7 | -15.7 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 38.1 | 6.4 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 39.1 | 20.9 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 38.1 | 6.4 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 5-5 | 50.0 | 49.2 | 0.8 | -0.41 | -4.1 | -0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 56.0 | -6.0 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 10-3 | 76.9 | 48.7 | 28.2 | +5.9 | 45.4 | -0.15 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.9 | -13.6 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.2 | 3.9 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 49.9 | -23.3 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.5 | 13.1 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.4 | -21.1 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 40.7 | 59.3 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.1 | -45.1 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 32.7 | 33.9 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 2-1 | 66.7 | 32.7 | 33.9 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 48.7 | 1.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 48.7 | -48.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 17-25 | 40.5 | 33.6 | 6.9 | +18.41 | 43.8 | 1.25 | 50.0 | DROP: below break-even |
| rlm_quiet | total | 13-13 | 50.0 | 48.7 | 1.3 | -1.09 | -4.2 | 0.73 | 57.7 | keep collecting (26/30) |
| pin_move | moneyline | 1-4 | 20.0 | 60.4 | -40.4 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 46.7 | -34.2 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.8 | -6.1 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 32.7 | 0.6 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 48.7 | 18.0 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 144-121 | 54.3 | 47.7 | 6.6 | +16.32 | 6.2 | -0.19 | 38.1 | no edge shown yet |
| follow_move | spread | 88-95 | 48.1 | 50.9 | -2.8 | -13.32 | -7.3 | 0.04 | 31.1 | no edge shown yet |
| follow_move | total | 130-139 | 48.3 | 49.6 | -1.2 | -19.66 | -7.3 | 0.46 | 48.3 | no edge shown yet |
| rlm_ratio | moneyline | 7-11 | 38.9 | 36.6 | 2.3 | +16.08 | 89.3 | 0.34 | 44.4 | keep collecting (18/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 48.7 | 5.9 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 47-34 | 58.0 | 63.0 | -5.0 | -17.9 | -22.1 | -0.72 | 32.1 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 36-33 | 52.2 | 51.1 | 1.1 | -0.36 | -0.5 | -0.41 | 33.3 | no edge shown yet |
| sharp_gap | moneyline | 32-39 | 45.1 | 49.8 | -4.7 | +3.25 | 4.6 | -0.08 | 46.5 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 56.6 | -56.6 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 34-29 | 54.0 | 50.1 | 3.9 | +1.83 | 2.9 | 0.38 | 41.3 | no edge shown yet |
| money_moving | moneyline | 27-24 | 52.9 | 48.3 | 4.6 | +13.27 | 26.0 | 0.73 | 56.9 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 56.6 | -56.6 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 30-21 | 58.8 | 49.8 | 9.1 | +6.35 | 12.5 | 0.24 | 41.2 | no edge shown yet |
| pin_value | moneyline | 0-2 | 0.0 | 67.3 | -67.3 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 11-13 | 45.8 | 47.3 | -1.4 | -3.42 | -14.3 | 0.17 | 29.2 | keep collecting (24/30) |
| pin_value | total | 13-9 | 59.1 | 50.2 | 8.9 | +2.79 | 12.7 | 0.09 | 45.5 | keep collecting (22/30) |
| consensus_gap | moneyline | 99-91 | 52.1 | 55.3 | -3.2 | -19.52 | -10.3 | 0.41 | 51.1 | no edge shown yet |
| consensus_gap | spread | 43-27 | 61.4 | 47.9 | 13.5 | +10.53 | 15.0 | 0.37 | 41.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap | total | 63-62 | 50.4 | 50.1 | 0.3 | -5.14 | -4.1 | 0.49 | 48.0 | no edge shown yet |
| consensus_gap+money_level | moneyline | 23-15 | 60.5 | 63.6 | -3.1 | -5.39 | -14.2 | -0.79 | 31.6 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 17-25 | 40.5 | 33.6 | 6.9 | +18.41 | 43.8 | 1.25 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 7-11 | 38.9 | 36.6 | 2.3 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-14 | 50.0 | 46.3 | 3.7 | +14.18 | 50.6 | 0.48 | 39.3 | keep collecting (28/30) |
| rlm_quiet+rlm_ratio | moneyline | 6-8 | 42.9 | 35.2 | 7.7 | +17.86 | 127.6 | 0.92 | 50.0 | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 6-9 | 40.0 | 35.0 | 5.0 | +16.86 | 112.4 | 1.21 | 53.3 | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 7-11 | 38.9 | 36.6 | 2.3 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 20-11 | 64.5 | 59.5 | 5.0 | +7.46 | 24.1 | 0.57 | 48.4 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-5 | 61.5 | 54.0 | 7.6 | +7.4 | 56.9 | 1.65 | 61.5 | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 14-12 | 53.8 | 56.6 | -2.8 | +3.38 | 13.0 | -0.46 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | moneyline | 13-8 | 61.9 | 60.7 | 1.2 | -2.7 | -12.9 | 0.46 | 47.6 | keep collecting (21/30) |
| money_level+sharp_gap | moneyline | 22-21 | 51.2 | 60.0 | -8.9 | -12.33 | -28.7 | -0.77 | 34.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 14-18 | 43.8 | 44.6 | -0.9 | +12.53 | 39.2 | 0.96 | 65.6 | no edge shown yet |
| follow_move+money_level | moneyline | 19-8 | 70.4 | 63.4 | 6.9 | -4.14 | -15.3 | -0.39 | 22.2 | keep collecting (27/30) |
| follow_move+money_moving | moneyline | 15-10 | 60.0 | 46.5 | 13.5 | +19.69 | 78.8 | 0.72 | 44.0 | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-8 | 46.7 | 35.0 | 11.6 | +18.65 | 124.3 | 1.75 | 60.0 | keep collecting (15/30) |
| money_moving+rlm_ratio | moneyline | 6-5 | 54.5 | 35.9 | 18.7 | +19.93 | 181.2 | 1.75 | 63.6 | keep collecting (11/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 67.3 | -67.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 67.3 | -67.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 67.3 | -67.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | moneyline | 1-3 | 25.0 | 41.4 | -16.4 | -1.78 | -44.5 | -1.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 32.7 | 0.6 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 32.7 | 0.6 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 32.7 | -32.7 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 32.7 | 33.9 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 32.7 | 33.9 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 32.7 | 33.9 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 2-1 | 66.7 | 32.7 | 33.9 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 0-1 | 0.0 | 32.7 | -32.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 67.3 | -67.3 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 67.3 | -67.3 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 32.7 | 67.3 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 56.6 | -56.6 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-2 | 33.3 | 47.8 | -14.5 | -1.09 | -36.4 | -0.33 | 0.0 | keep collecting (3/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 46.0 | -46.0 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 46.0 | 34.0 | +2.41 | 48.1 | -0.4 | 0.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 47.8 | -14.5 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 2.5 | 100.0 | keep collecting (2/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 11-11 | 50.0 | 50.6 | -0.6 | -0.96 | -4.4 | 0.32 | 50.0 | keep collecting (22/30) |
| follow_move+sharp_gap | total | 15-13 | 53.6 | 49.6 | 3.9 | +0.68 | 2.4 | 0.75 | 53.6 | keep collecting (28/30) |
| money_level+sharp_gap | total | 22-18 | 55.0 | 50.9 | 4.1 | +1.92 | 4.8 | -0.05 | 37.5 | no edge shown yet |
| follow_move+money_moving | total | 10-10 | 50.0 | 49.2 | 0.8 | -0.82 | -4.1 | 0.65 | 50.0 | keep collecting (20/30) |
| money_level+money_moving | total | 15-9 | 62.5 | 50.8 | 11.7 | +4.63 | 19.3 | -0.25 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | total | 13-13 | 50.0 | 48.7 | 1.3 | -1.09 | -4.2 | 0.73 | 57.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 48.7 | 5.9 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 48.7 | 13.8 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 48.7 | 5.9 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 48.7 | 5.9 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 5-4 | 55.6 | 48.7 | 6.9 | +0.59 | 6.5 | 0.44 | 44.4 | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 48.7 | 31.3 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 20-11 | 64.5 | 49.9 | 14.6 | +7.18 | 23.2 | 0.29 | 38.7 | no edge shown yet |
| follow_move+pin_move | total | 3-5 | 37.5 | 49.3 | -11.8 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 9-12 | 42.9 | 49.3 | -6.5 | -3.82 | -18.2 | 1.19 | 66.7 | keep collecting (21/30) |
| consensus_gap+money_level | total | 5-5 | 50.0 | 51.1 | -1.1 | -0.49 | -4.9 | -0.3 | 20.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-7 | 36.4 | 50.4 | -14.0 | -3.4 | -30.9 | 0.09 | 36.4 | keep collecting (11/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 48.7 | 1.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 48.7 | 1.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 48.7 | 18.0 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 48.7 | 1.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 48.7 | 18.0 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 1-2 | 33.3 | 48.7 | -15.3 | -1.09 | -36.4 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_value | total | 4-3 | 57.1 | 49.8 | 7.3 | +0.68 | 9.7 | -0.29 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 6-2 | 75.0 | 50.3 | 24.7 | +3.5 | 43.7 | 0.0 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 51.3 | -26.3 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.9 | 15.8 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.1 | -5.7 | -1.28 | -14.2 | 0.78 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 4-2 | 66.7 | 49.1 | 17.5 | +1.68 | 28.0 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 4-0 | 100.0 | 49.3 | 50.7 | +3.64 | 91.0 | 0.5 | 75.0 | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 48.7 | 51.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.7 | -0.7 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 51.3 | -51.3 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 48.7 | 1.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 48.7 | -48.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 196-265 | 42.5 | 43.4 | -0.9 | -24.4 | -5.3 |  |  | DROP: below break-even |
| pin_move | both | 324-327 | 49.8 | 49.7 | 0.1 | -11.16 | -1.7 |  |  | no edge shown yet |
| money_delta | both | 159-194 | 45.0 | 44.1 | 0.9 | -22.52 | -6.4 |  |  | DROP: below break-even |
| pin_rlm | both | 79-107 | 42.5 | 42.7 | -0.3 | -10.81 | -5.8 |  |  | DROP: below break-even |
| follow_move | both | 509-526 | 49.2 | 49.3 | -0.1 | -51.83 | -5.0 |  |  | DROP: below break-even |
| rlm_ratio | both | 131-178 | 42.4 | 43.0 | -0.6 | -21.46 | -6.9 |  |  | DROP: below break-even |
| money_level | both | 624-498 | 55.6 | 54.5 | 1.1 | -57.68 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 499-564 | 46.9 | 47.9 | -1.0 | -89.0 | -8.4 |  |  | DROP: below break-even |
| money_moving | both | 512-555 | 48.0 | 48.2 | -0.2 | -72.8 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 226-217 | 51.0 | 49.6 | 1.5 | -2.28 | -0.5 |  |  | no edge shown yet |
| consensus_gap | both | 200-156 | 56.2 | 53.2 | 3.0 | -4.26 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_move | both | 237-257 | 48.0 | 49.4 | -1.4 | -26.78 | -5.4 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 127-156 | 44.9 | 43.0 | 1.9 | -14.62 | -5.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 127-155 | 45.0 | 43.0 | 2.1 | -13.62 | -4.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 489-542 | 47.4 | 48.0 | -0.5 | -73.06 | -7.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 136-78 | 63.6 | 58.6 | 5.0 | +2.34 | 1.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | both | 196-265 | 42.5 | 43.4 | -0.9 | -24.4 | -5.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 96-123 | 43.8 | 44.3 | -0.5 | -3.89 | -1.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 67-49 | 57.8 | 52.4 | 5.3 | +1.71 | 1.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 229-178 | 56.3 | 55.1 | 1.1 | -18.31 | -4.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 321-291 | 52.5 | 52.0 | 0.5 | -33.9 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 309-292 | 51.4 | 51.9 | -0.4 | -41.56 | -6.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 74-81 | 47.7 | 50.6 | -2.8 | -16.7 | -10.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 58-38 | 60.4 | 51.7 | 8.7 | +16.51 | 17.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 66-58 | 53.2 | 49.0 | 4.3 | +3.93 | 3.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 74-85 | 46.5 | 50.2 | -3.7 | -20.56 | -12.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 273-300 | 47.6 | 47.9 | -0.3 | -32.19 | -5.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 82-69 | 54.3 | 50.0 | 4.3 | +13.61 | 9.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 269-303 | 47.0 | 47.8 | -0.7 | -34.9 | -6.1 |  |  | DROP: below break-even |
| money_level+pin_move | both | 144-124 | 53.7 | 53.6 | 0.1 | -12.22 | -4.6 |  |  | no edge shown yet |
| money_level+pin_value | both | 109-104 | 51.2 | 50.1 | 1.1 | -10.07 | -4.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 166-175 | 48.7 | 48.2 | 0.5 | -7.99 | -2.3 |  |  | no edge shown yet |
| money_moving+pin_value | both | 101-103 | 49.5 | 49.0 | 0.5 | -9.93 | -4.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 98-98 | 50.0 | 50.6 | -0.6 | -11.06 | -5.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 161-182 | 46.9 | 47.9 | -1.0 | -18.11 | -5.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 100-108 | 48.1 | 49.2 | -1.1 | -15.84 | -7.6 |  |  | no edge shown yet |
| follow_move+money_delta | both | 94-123 | 43.3 | 44.2 | -0.9 | -23.67 | -10.9 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 58-72 | 44.6 | 45.4 | -0.7 | -15.28 | -11.8 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 61-83 | 42.4 | 42.0 | 0.4 | -14.04 | -9.7 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 131-178 | 42.4 | 43.0 | -0.6 | -21.46 | -6.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 110-149 | 42.5 | 42.6 | -0.2 | -12.3 | -4.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 129-171 | 43.0 | 43.1 | -0.1 | -17.09 | -5.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 85-131 | 39.4 | 41.6 | -2.3 | -17.87 | -8.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 110-151 | 42.1 | 42.7 | -0.5 | -14.2 | -5.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 131-178 | 42.4 | 43.0 | -0.6 | -21.46 | -6.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 39-40 | 49.4 | 47.4 | 2.0 | -0.71 | -0.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 15-23 | 39.5 | 41.4 | -1.9 | -7.33 | -19.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 15-15 | 50.0 | 41.9 | 8.1 | +0.72 | 2.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 65-92 | 41.4 | 42.3 | -0.9 | -19.81 | -12.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 11-10 | 52.4 | 43.7 | 8.6 | +2.4 | 11.4 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | both | 15-23 | 39.5 | 47.3 | -7.9 | -8.61 | -22.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 79-100 | 44.1 | 42.9 | 1.2 | -3.81 | -2.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 79-107 | 42.5 | 42.7 | -0.3 | -10.81 | -5.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 33-36 | 47.8 | 47.0 | 0.8 | -5.26 | -7.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 20-14 | 58.8 | 43.3 | 15.5 | +9.44 | 27.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 69-93 | 42.6 | 42.6 | -0.0 | -6.72 | -4.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 42-57 | 42.4 | 42.8 | -0.4 | -14.38 | -14.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 75-90 | 45.5 | 43.8 | 1.7 | +1.05 | 0.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 70-84 | 45.5 | 43.9 | 1.6 | +1.68 | 1.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 47-70 | 40.2 | 41.3 | -1.1 | -4.81 | -4.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 69-93 | 42.6 | 42.6 | -0.0 | -6.72 | -4.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 32-20 | 61.5 | 49.2 | 12.4 | +12.84 | 24.7 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 27-30 | 47.4 | 49.0 | -1.6 | +4.64 | 8.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 19-17 | 52.8 | 48.9 | 3.9 | +0.54 | 1.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 19-19 | 50.0 | 49.3 | 0.7 | -1.35 | -3.6 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 61-122 | 33.3 | 33.1 | 0.2 | -6.56 | -3.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 39-36 | 52.0 | 53.8 | -1.8 | +0.34 | 0.5 |  |  | no edge shown yet |
| rlm_quiet | total | 96-107 | 47.3 | 48.8 | -1.5 | -18.17 | -9.0 |  |  | no edge shown yet |
| pin_move | moneyline | 94-86 | 52.2 | 47.9 | 4.3 | +20.72 | 11.5 |  |  | no edge shown yet |
| pin_move | spread | 114-114 | 50.0 | 51.1 | -1.1 | -10.83 | -4.8 |  |  | no edge shown yet |
| pin_move | total | 116-127 | 47.7 | 49.7 | -1.9 | -21.05 | -8.7 |  |  | no edge shown yet |
| money_delta | moneyline | 43-86 | 33.3 | 34.6 | -1.3 | -20.9 | -16.2 |  |  | DROP: below break-even |
| money_delta | spread | 35-38 | 47.9 | 51.0 | -3.0 | -6.0 | -8.2 |  |  | no edge shown yet |
| money_delta | total | 81-70 | 53.6 | 48.9 | 4.8 | +4.37 | 2.9 |  |  | no edge shown yet |
| pin_rlm | moneyline | 24-56 | 30.0 | 34.0 | -4.0 | -10.22 | -12.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 10-9 | 52.6 | 51.0 | 1.6 | +0.13 | 0.7 |  |  | keep collecting (19/30) |
| pin_rlm | total | 45-42 | 51.7 | 48.9 | 2.8 | -0.72 | -0.8 |  |  | no edge shown yet |
| follow_move | moneyline | 173-190 | 47.7 | 47.7 | -0.0 | -23.25 | -6.4 |  |  | DROP: below break-even |
| follow_move | spread | 149-143 | 51.0 | 51.0 | -0.0 | -6.99 | -2.4 |  |  | no edge shown yet |
| follow_move | total | 187-193 | 49.2 | 49.5 | -0.3 | -21.59 | -5.7 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 37-87 | 29.8 | 33.6 | -3.7 | -16.45 | -13.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 19-14 | 57.6 | 51.4 | 6.2 | +3.1 | 9.4 |  |  | no edge shown yet |
| rlm_ratio | total | 75-77 | 49.3 | 49.0 | 0.4 | -8.11 | -5.3 |  |  | no edge shown yet |
| money_level | moneyline | 250-137 | 64.6 | 63.8 | 0.8 | -32.67 | -8.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 168-153 | 52.3 | 48.1 | 4.2 | -2.59 | -0.8 |  |  | no edge shown yet |
| money_level | total | 206-208 | 49.8 | 50.8 | -1.1 | -22.42 | -5.4 |  |  | no edge shown yet |
| sharp_gap | moneyline | 141-211 | 40.1 | 44.8 | -4.7 | -60.14 | -17.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 162-158 | 50.6 | 49.1 | 1.6 | -12.33 | -3.9 |  |  | no edge shown yet |
| sharp_gap | total | 196-195 | 50.1 | 49.8 | 0.3 | -16.53 | -4.2 |  |  | no edge shown yet |
| money_moving | moneyline | 149-201 | 42.6 | 45.5 | -2.9 | -47.42 | -13.5 |  |  | DROP: below break-even |
| money_moving | spread | 162-158 | 50.6 | 49.1 | 1.6 | -12.33 | -3.9 |  |  | no edge shown yet |
| money_moving | total | 201-196 | 50.6 | 49.8 | 0.8 | -13.06 | -3.3 |  |  | no edge shown yet |
| pin_value | moneyline | 13-17 | 43.3 | 46.5 | -3.2 | +9.67 | 32.2 |  |  | no edge shown yet |
| pin_value | spread | 105-89 | 54.1 | 49.3 | 4.8 | +1.91 | 1.0 |  |  | no edge shown yet |
| pin_value | total | 108-111 | 49.3 | 50.2 | -0.9 | -13.85 | -6.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 106-84 | 55.8 | 56.4 | -0.6 | -14.97 | -7.9 |  |  | no edge shown yet |
| consensus_gap | spread | 40-31 | 56.3 | 48.4 | 7.9 | +3.41 | 4.8 |  |  | no edge shown yet |
| consensus_gap | total | 54-41 | 56.8 | 50.4 | 6.5 | +7.3 | 7.7 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 87-37 | 70.2 | 65.3 | 4.8 | +0.58 | 0.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 74-76 | 49.3 | 47.5 | 1.9 | +5.41 | 3.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 61-122 | 33.3 | 33.1 | 0.2 | -6.56 | -3.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 31-47 | 39.7 | 33.2 | 6.6 | +11.91 | 15.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 34-29 | 54.0 | 54.7 | -0.7 | -7.47 | -11.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 95-57 | 62.5 | 63.6 | -1.1 | -18.65 | -12.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 135-195 | 40.9 | 44.8 | -3.9 | -46.53 | -14.1 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 80-114 | 41.2 | 44.1 | -2.9 | -22.04 | -11.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 75-116 | 39.3 | 43.6 | -4.3 | -24.65 | -12.9 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 93-71 | 56.7 | 59.5 | -2.8 | -18.82 | -11.5 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 86-74 | 53.8 | 59.1 | -5.3 | -24.05 | -15.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 37-87 | 29.8 | 33.6 | -3.7 | -16.45 | -13.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 33-74 | 30.8 | 32.7 | -1.9 | -8.22 | -7.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 36-83 | 30.3 | 33.6 | -3.4 | -14.17 | -11.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 29-71 | 29.0 | 32.7 | -3.7 | -9.46 | -9.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 33-74 | 30.8 | 32.7 | -1.9 | -8.08 | -7.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 37-87 | 29.8 | 33.6 | -3.7 | -16.45 | -13.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 32-42 | 43.2 | 51.9 | -8.6 | -14.86 | -20.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 3-16 | 15.8 | 32.7 | -16.9 | -11.22 | -59.1 |  |  | keep collecting (19/30) |
| consensus_gap+rlm_ratio | moneyline | 4-10 | 28.6 | 32.7 | -4.2 | -4.12 | -29.4 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | moneyline | 32-45 | 41.6 | 51.1 | -9.6 | -17.72 | -23.0 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-5 | 50.0 | 36.2 | 13.8 | +1.98 | 19.8 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | moneyline | 4-6 | 40.0 | 43.1 | -3.1 | -1.7 | -17.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | moneyline | 24-51 | 32.0 | 34.1 | -2.1 | -5.22 | -7.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 24-56 | 30.0 | 34.0 | -4.0 | -10.22 | -12.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-8 | 42.9 | 45.1 | -2.2 | +1.07 | 7.6 |  |  | keep collecting (14/30) |
| money_level+rlm_ratio | moneyline | 5-12 | 29.4 | 38.8 | -9.4 | -6.56 | -38.6 |  |  | keep collecting (17/30) |
| consensus_gap+pin_move | moneyline | 29-13 | 69.0 | 54.1 | 14.9 | +15.9 | 37.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 46-26 | 63.9 | 63.9 | -0.0 | -2.11 | -2.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 7-9 | 43.8 | 34.9 | 8.9 | +2.77 | 17.3 |  |  | keep collecting (16/30) |
| follow_move+money_delta | moneyline | 26-56 | 31.7 | 35.3 | -3.6 | -18.99 | -23.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 20-47 | 29.9 | 33.8 | -3.9 | -5.74 | -8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 40-79 | 33.6 | 34.2 | -0.6 | -17.23 | -14.5 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 13-25 | 34.2 | 34.6 | -0.3 | -9.46 | -24.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 13-32 | 28.9 | 34.3 | -5.4 | -16.04 | -35.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 19-46 | 29.2 | 32.7 | -3.5 | -15.89 | -24.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 20-52 | 27.8 | 34.2 | -6.4 | -21.17 | -29.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 40-79 | 33.6 | 34.2 | -0.6 | -17.23 | -14.5 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 35-46 | 43.2 | 43.0 | 0.2 | +2.58 | 3.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 20-39 | 33.9 | 33.9 | -0.0 | +1.64 | 2.8 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 17-36 | 32.1 | 34.0 | -2.0 | +1.18 | 2.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 33-51 | 39.3 | 42.2 | -2.9 | -2.81 | -3.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 16-40 | 28.6 | 32.7 | -4.2 | -3.34 | -6.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 20-47 | 29.9 | 33.8 | -3.9 | -5.74 | -8.6 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-3 | 57.1 | 52.5 | 4.7 | +10.32 | 147.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 2-1 | 66.7 | 32.7 | 33.9 | +10.98 | 366.0 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 11-7 | 61.1 | 42.3 | 18.8 | +6.79 | 37.7 |  |  | keep collecting (18/30) |
| money_level+pin_value | moneyline | 5-6 | 45.5 | 64.1 | -18.7 | -3.29 | -29.9 |  |  | keep collecting (11/30) |
| pin_move+pin_value | moneyline | 5-4 | 55.6 | 55.8 | -0.2 | +0.68 | 7.6 |  |  | keep collecting (9/30) |
| money_delta+pin_value | moneyline | 2-1 | 66.7 | 32.7 | 33.9 | +4.88 | 162.7 |  |  | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 4-6 | 40.0 | 43.1 | -3.1 | +1.33 | 13.3 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 4-8 | 33.3 | 47.1 | -13.8 | -0.67 | -5.6 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | moneyline | 1-1 | 50.0 | 32.7 | 17.3 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 32.7 | 67.3 | +1.38 | 138.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | spread | 76-81 | 48.4 | 51.1 | -2.7 | -11.94 | -7.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 162-158 | 50.6 | 49.1 | 1.6 | -12.33 | -3.9 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 39-36 | 52.0 | 53.8 | -1.8 | +0.34 | 0.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 123-115 | 51.7 | 48.1 | 3.6 | -4.86 | -2.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 123-115 | 51.7 | 48.1 | 3.6 | -4.86 | -2.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 21-26 | 44.7 | 53.8 | -9.1 | -6.43 | -13.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 28-25 | 52.8 | 48.6 | 4.2 | -0.76 | -1.4 |  |  | no edge shown yet |
| follow_move+money_level | spread | 61-47 | 56.5 | 49.6 | 6.8 | +8.09 | 7.5 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 69-61 | 53.1 | 50.6 | 2.5 | +1.48 | 1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 69-61 | 53.1 | 50.6 | 2.5 | +1.48 | 1.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 49-42 | 53.8 | 49.2 | 4.6 | +1.6 | 1.8 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 56-54 | 50.9 | 50.0 | 0.9 | -3.9 | -3.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 56-54 | 50.9 | 50.0 | 0.9 | -3.9 | -3.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 14-12 | 53.8 | 48.5 | 5.4 | +0.62 | 2.4 |  |  | keep collecting (26/30) |
| money_delta+money_moving | spread | 26-28 | 48.1 | 50.2 | -2.1 | -4.42 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 26-28 | 48.1 | 50.2 | -2.1 | -4.42 | -8.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 17-18 | 48.6 | 46.4 | 2.2 | -3.5 | -10.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 13-16 | 44.8 | 48.0 | -3.1 | -4.84 | -16.7 |  |  | keep collecting (29/30) |
| consensus_gap+sharp_gap | spread | 13-16 | 44.8 | 48.0 | -3.1 | -4.84 | -16.7 |  |  | keep collecting (29/30) |
| money_level+pin_value | spread | 48-42 | 53.3 | 47.4 | 6.0 | -0.76 | -0.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 45-47 | 48.9 | 48.6 | 0.3 | -8.05 | -8.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 45-47 | 48.9 | 48.6 | 0.3 | -8.05 | -8.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 17-17 | 50.0 | 52.3 | -2.3 | -1.62 | -4.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 19-14 | 57.6 | 51.4 | 6.2 | +3.1 | 9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 7-6 | 53.8 | 51.5 | 2.3 | +0.31 | 2.4 |  |  | keep collecting (13/30) |
| money_moving+rlm_ratio | spread | 19-14 | 57.6 | 51.4 | 6.2 | +3.1 | 9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 19-14 | 57.6 | 51.4 | 6.2 | +3.1 | 9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 34-22 | 60.7 | 50.2 | 10.5 | +7.58 | 13.5 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 50-39 | 56.2 | 51.0 | 5.2 | +4.49 | 5.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 13-14 | 48.1 | 49.8 | -1.6 | -2.73 | -10.1 |  |  | keep collecting (27/30) |
| consensus_gap+follow_move | spread | 13-6 | 68.4 | 49.7 | 18.8 | +5.2 | 27.4 |  |  | keep collecting (19/30) |
| consensus_gap+rlm_quiet | spread | 3-0 | 100.0 | 56.6 | 43.4 | +2.67 | 88.8 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | spread | 6-5 | 54.5 | 54.2 | 0.3 | +0.33 | 3.0 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 9-7 | 56.2 | 53.3 | 3.0 | +1.36 | 8.5 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | spread | 14-12 | 53.8 | 53.6 | 0.3 | +0.86 | 3.3 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 6-4 | 60.0 | 54.0 | 6.0 | +1.47 | 14.7 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | spread | 14-12 | 53.8 | 53.6 | 0.3 | +0.86 | 3.3 |  |  | keep collecting (26/30) |
| consensus_gap+money_delta | spread | 3-3 | 50.0 | 54.4 | -4.4 | -0.37 | -6.1 |  |  | keep collecting (6/30) |
| money_delta+pin_move | spread | 13-16 | 44.8 | 52.0 | -7.2 | -4.24 | -14.6 |  |  | keep collecting (29/30) |
| money_delta+pin_value | spread | 11-7 | 61.1 | 52.2 | 8.9 | +2.8 | 15.5 |  |  | keep collecting (18/30) |
| money_moving+pin_rlm | spread | 10-9 | 52.6 | 51.0 | 1.6 | +0.13 | 0.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 10-9 | 52.6 | 51.0 | 1.6 | +0.13 | 0.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 5-3 | 62.5 | 54.9 | 7.6 | +1.51 | 18.9 |  |  | keep collecting (8/30) |
| pin_rlm+sharp_gap | spread | 10-9 | 52.6 | 51.0 | 1.6 | +0.13 | 0.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 3-1 | 75.0 | 53.3 | 21.7 | +1.59 | 39.7 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | spread | 11-6 | 64.7 | 50.4 | 14.3 | +3.81 | 22.4 |  |  | keep collecting (17/30) |
| pin_move+rlm_ratio | spread | 11-7 | 61.1 | 49.3 | 11.8 | +2.91 | 16.1 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | spread | 4-1 | 80.0 | 51.3 | 28.7 | +2.54 | 50.7 |  |  | keep collecting (5/30) |
| follow_move+pin_rlm | spread | 7-6 | 53.8 | 48.5 | 5.4 | +0.43 | 3.3 |  |  | keep collecting (13/30) |
| money_delta+pin_rlm | spread | 7-6 | 53.8 | 53.6 | 0.3 | +0.4 | 3.1 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 4-1 | 80.0 | 51.3 | 28.7 | +2.71 | 54.1 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | spread | 7-6 | 53.8 | 48.5 | 5.4 | +0.43 | 3.3 |  |  | keep collecting (13/30) |
| money_level+pin_rlm | spread | 2-6 | 25.0 | 48.4 | -23.4 | -4.18 | -52.3 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 2-2 | 50.0 | 53.3 | -3.3 | -0.21 | -5.3 |  |  | keep collecting (4/30) |
| money_delta+money_moving | total | 61-49 | 55.5 | 48.9 | 6.5 | +7.03 | 6.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 61-48 | 56.0 | 48.9 | 7.0 | +8.03 | 7.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 192-189 | 50.4 | 49.8 | 0.6 | -14.2 | -3.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 96-107 | 47.3 | 48.8 | -1.5 | -18.17 | -9.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 20-14 | 58.8 | 49.8 | 9.0 | +3.97 | 11.7 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 32-23 | 58.2 | 51.2 | 7.0 | +5.25 | 9.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 29-23 | 55.8 | 50.2 | 5.6 | +3.0 | 5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 16-11 | 59.3 | 50.0 | 9.3 | +3.35 | 12.4 |  |  | keep collecting (27/30) |
| consensus_gap+pin_value | total | 32-25 | 56.1 | 50.3 | 5.9 | +3.63 | 6.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 29-24 | 54.7 | 50.2 | 4.5 | +2.0 | 3.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 73-74 | 49.7 | 50.4 | -0.7 | -7.75 | -5.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 124-125 | 49.8 | 49.5 | 0.3 | -11.63 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 87-100 | 46.5 | 49.5 | -3.0 | -20.25 | -10.8 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 44-44 | 50.0 | 49.7 | 0.3 | -4.29 | -4.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 125-126 | 49.8 | 49.5 | 0.3 | -11.73 | -4.7 |  |  | no edge shown yet |
| money_level+money_moving | total | 105-105 | 50.0 | 50.6 | -0.6 | -10.22 | -4.9 |  |  | no edge shown yet |
| money_level+pin_move | total | 49-56 | 46.7 | 50.5 | -3.8 | -11.71 | -11.2 |  |  | no edge shown yet |
| money_level+pin_value | total | 56-56 | 50.0 | 50.9 | -0.9 | -6.02 | -5.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 100-103 | 49.3 | 50.6 | -1.4 | -12.66 | -6.2 |  |  | no edge shown yet |
| money_moving+pin_move | total | 75-75 | 50.0 | 49.6 | 0.4 | -6.66 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 52-50 | 51.0 | 50.0 | 1.0 | -3.21 | -3.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 43-55 | 43.9 | 49.8 | -5.9 | -16.23 | -16.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | total | 72-77 | 48.3 | 49.6 | -1.2 | -11.39 | -7.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 51-53 | 49.0 | 50.0 | -1.0 | -7.12 | -6.8 |  |  | no edge shown yet |
| follow_move+money_delta | total | 51-50 | 50.5 | 48.8 | 1.7 | -3.06 | -3.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 32-31 | 50.8 | 48.8 | 2.0 | -1.58 | -2.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 33-30 | 52.4 | 48.7 | 3.7 | +0.5 | 0.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 44-50 | 46.8 | 48.8 | -2.0 | -9.36 | -10.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 75-77 | 49.3 | 49.0 | 0.4 | -8.11 | -5.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 38-34 | 52.8 | 48.8 | 4.0 | +1.05 | 1.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 63-63 | 50.0 | 48.8 | 1.2 | -4.93 | -3.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 74-74 | 50.0 | 49.0 | 1.0 | -6.02 | -4.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 50-56 | 47.2 | 48.8 | -1.6 | -9.88 | -9.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 63-65 | 49.2 | 48.8 | 0.4 | -6.98 | -5.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 75-77 | 49.3 | 49.0 | 0.4 | -8.11 | -5.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 10-2 | 83.3 | 48.9 | 34.4 | +7.03 | 58.6 |  |  | keep collecting (12/30) |
| consensus_gap+rlm_quiet | total | 9-7 | 56.2 | 48.8 | 7.4 | +1.22 | 7.7 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | total | 8-4 | 66.7 | 48.9 | 17.8 | +3.26 | 27.1 |  |  | keep collecting (12/30) |
| money_delta+pin_value | total | 19-12 | 61.3 | 49.0 | 12.3 | +5.16 | 16.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 19-24 | 44.2 | 48.8 | -4.6 | -6.67 | -15.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 14-16 | 46.7 | 49.0 | -2.4 | -3.38 | -11.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 42-40 | 51.2 | 48.9 | 2.3 | -1.4 | -1.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 14-21 | 40.0 | 49.1 | -9.1 | -8.12 | -23.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 22-19 | 53.7 | 48.7 | 4.9 | +1.26 | 3.1 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 9-11 | 45.0 | 49.1 | -4.1 | -2.73 | -13.6 |  |  | keep collecting (20/30) |
| money_level+rlm_ratio | total | 17-18 | 48.6 | 49.4 | -0.8 | -2.51 | -7.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 45-40 | 52.9 | 48.9 | 4.0 | +1.28 | 1.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 45-42 | 51.7 | 48.9 | 2.8 | -0.72 | -0.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 42-41 | 50.6 | 49.0 | 1.6 | -2.4 | -2.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 42-40 | 51.2 | 48.9 | 2.3 | -1.4 | -1.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 45-42 | 51.7 | 48.9 | 2.8 | -0.72 | -0.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 27-29 | 48.2 | 48.9 | -0.7 | -4.17 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 4-3 | 57.1 | 49.1 | 8.1 | +0.64 | 9.1 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | total | 13-15 | 46.4 | 48.9 | -2.4 | -3.25 | -11.6 |  |  | keep collecting (28/30) |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The engine was built by looking at these, so a strong record here is expected and proves nothing. n=684 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 30-36 | 45.5 | 35.9 | 9.6 | +10.59 | 16.0 | 0.18 | 43.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | both | 5-9 | 35.7 | 48.2 | -12.5 | -5.1 | -36.4 | 0.22 | 50.0 | keep collecting (14/30) |
| money_delta | both | 10-7 | 58.8 | 41.8 | 17.0 | +4.43 | 26.1 | -0.22 | 29.4 | keep collecting (17/30) |
| pin_rlm | both | 1-2 | 33.3 | 26.6 | 6.7 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | both | 474-402 | 54.1 | 52.4 | 1.7 | -44.48 | -5.1 | 0.19 | 42.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | both | 29-17 | 63.0 | 38.5 | 24.5 | +20.54 | 44.6 | 0.42 | 52.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | both | 169-109 | 60.8 | 59.0 | 1.8 | -11.33 | -4.1 | -0.12 | 39.2 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 143-120 | 54.4 | 48.4 | 6.0 | +19.09 | 7.3 | 0.29 | 43.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 102-80 | 56.0 | 51.3 | 4.7 | +1.19 | 0.7 | 0.04 | 41.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | both | 50-49 | 50.5 | 48.3 | 2.2 | -4.6 | -4.6 | 0.09 | 37.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.3 | -31.3 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 219-290 | 43.0 | 47.2 | -4.2 | -61.46 | -12.1 | 0.39 | 45.0 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_level | both | 32-28 | 53.3 | 63.6 | -10.3 | -9.71 | -16.2 | 0.33 | 48.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 17-23 | 42.5 | 46.7 | -4.2 | -6.42 | -16.1 | 0.25 | 42.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | both | 20-28 | 41.7 | 46.6 | -4.9 | -10.7 | -22.3 | 0.38 | 47.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | both | 30-36 | 45.5 | 35.9 | 9.6 | +10.59 | 16.0 | 0.18 | 43.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 29-17 | 63.0 | 38.5 | 24.5 | +20.54 | 44.6 | 0.42 | 52.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 75-37 | 67.0 | 50.1 | 16.9 | +25.31 | 22.6 | 0.37 | 48.2 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 64-39 | 62.1 | 58.2 | 4.0 | +0.13 | 0.1 | -0.17 | 46.6 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_value | both | 11-9 | 55.0 | 49.8 | 5.2 | +0.81 | 4.0 | 0.4 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 9-6 | 60.0 | 49.8 | 10.2 | +1.88 | 12.5 | 0.27 | 33.3 | keep collecting (15/30) |
| rlm_quiet+rlm_ratio | both | 16-10 | 61.5 | 35.7 | 25.9 | +14.25 | 54.8 | -0.07 | 50.0 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 18-13 | 58.1 | 35.8 | 22.3 | +13.06 | 42.1 | -0.08 | 48.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | both | 29-17 | 63.0 | 38.5 | 24.5 | +20.54 | 44.6 | 0.42 | 52.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 97-60 | 61.8 | 55.7 | 6.1 | +4.17 | 2.7 | 0.14 | 43.3 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 60-47 | 56.1 | 48.8 | 7.2 | +6.0 | 5.6 | 0.19 | 44.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_level | both | 3-2 | 60.0 | 45.8 | 14.2 | +1.46 | 29.2 | 1.16 | 60.0 | keep collecting (5/30) |
| money_delta+money_moving | both | 9-7 | 56.2 | 41.3 | 14.9 | +3.53 | 22.0 | -0.23 | 31.2 | keep collecting (16/30) |
| money_delta+pin_value | both | 3-1 | 75.0 | 50.0 | 25.0 | +1.61 | 40.3 | 0.0 | 25.0 | keep collecting (4/30) |
| money_delta+sharp_gap | both | 7-5 | 58.3 | 40.5 | 17.8 | +3.78 | 31.5 | -0.31 | 41.7 | keep collecting (12/30) |
| pin_value+sharp_gap | both | 13-8 | 61.9 | 48.8 | 13.1 | +3.66 | 17.4 | -0.18 | 33.3 | keep collecting (21/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 32-41 | 43.8 | 51.2 | -7.3 | -15.02 | -20.6 | 0.72 | 54.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | both | 4-7 | 36.4 | 37.2 | -0.8 | -2.99 | -27.1 | 0.95 | 72.7 | keep collecting (11/30) |
| follow_move+pin_value | both | 20-18 | 52.6 | 48.9 | 3.8 | -0.59 | -1.6 | -0.11 | 28.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 42.2 | -25.5 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 26-45 | 36.6 | 45.5 | -8.9 | -10.29 | -14.5 | 0.88 | 49.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | both | 91-44 | 67.4 | 60.2 | 7.2 | +1.24 | 0.9 | 0.0 | 43.7 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 11-7 | 61.1 | 41.4 | 19.7 | +4.43 | 24.6 | 1.22 | 61.1 | keep collecting (18/30) |
| pin_value+rlm_ratio | both | 2-2 | 50.0 | 44.2 | 5.8 | -0.18 | -4.5 | -1.7 | 25.0 | keep collecting (4/30) |
| follow_move+money_moving | both | 53-28 | 65.4 | 53.2 | 12.2 | +10.8 | 13.3 | 0.3 | 51.9 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 3-0 | 100.0 | 49.1 | 50.9 | +2.61 | 87.1 | 0.0 | 0.0 | keep collecting (3/30) |
| follow_move+money_delta | both | 5-3 | 62.5 | 41.0 | 21.5 | +3.95 | 49.4 | 0.05 | 37.5 | keep collecting (8/30) |
| money_delta+rlm_quiet | both | 2-2 | 50.0 | 37.9 | 12.1 | +1.53 | 38.3 | -2.1 | 0.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | both | 11-10 | 52.4 | 36.5 | 15.9 | +4.87 | 23.2 | 0.3 | 42.9 | keep collecting (21/30) |
| money_moving+rlm_ratio | both | 12-7 | 63.2 | 41.5 | 21.7 | +7.66 | 40.3 | 0.21 | 47.4 | keep collecting (19/30) |
| consensus_gap+rlm_ratio | both | 4-4 | 50.0 | 38.5 | 11.5 | +0.09 | 1.1 | 0.69 | 62.5 | keep collecting (8/30) |
| pin_move+pin_value | both | 1-4 | 20.0 | 49.1 | -29.1 | -3.09 | -61.8 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | both | 5-3 | 62.5 | 52.2 | 10.3 | +0.9 | 11.2 | 0.42 | 62.5 | keep collecting (8/30) |
| consensus_gap+pin_move | both | 0-5 | 0.0 | 44.5 | -44.5 | -5.0 | -100.0 | 0.26 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | both | 2-2 | 50.0 | 55.8 | -5.8 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-1 | 50.0 | 26.6 | 23.4 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-1 | 50.0 | 26.6 | 23.4 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | both | 1-2 | 33.3 | 26.6 | 6.7 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.2 | -51.2 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-1 | 66.7 | 49.9 | 16.8 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | both | 1-0 | 100.0 | 26.6 | 73.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | both | 1-0 | 100.0 | 26.6 | 73.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 1-0 | 100.0 | 26.6 | 73.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | both | 2-1 | 66.7 | 34.5 | 32.1 | +3.34 | 111.3 | 0.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 16-24 | 40.0 | 26.6 | 13.4 | +9.89 | 24.7 | -0.05 | 45.0 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.6 | 10.4 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 11-10 | 52.4 | 50.2 | 2.2 | +0.04 | 0.2 | 0.86 | 52.4 | keep collecting (21/30) |
| pin_move | moneyline | 2-3 | 40.0 | 45.3 | -5.3 | -1.87 | -37.4 | 0.02 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-4 | 20.0 | 49.6 | -29.6 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.14 | -3.5 | 0.25 | 50.0 | keep collecting (4/30) |
| money_delta | moneyline | 2-4 | 33.3 | 26.6 | 6.7 | +0.34 | 5.7 | -1.45 | 33.3 | keep collecting (6/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 7-2 | 77.8 | 50.2 | 27.6 | +4.26 | 47.4 | 0.44 | 22.2 | keep collecting (9/30) |
| pin_rlm | moneyline | 1-2 | 33.3 | 26.6 | 6.7 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | moneyline | 195-126 | 60.7 | 56.9 | 3.8 | -24.09 | -7.5 | 0.19 | 46.1 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 128-140 | 47.8 | 49.7 | -1.9 | -22.21 | -8.3 | 0.02 | 34.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 151-136 | 52.6 | 50.0 | 2.6 | +1.82 | 0.6 | 0.34 | 44.6 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 13-10 | 56.5 | 26.6 | 29.9 | +12.71 | 55.2 | 0.45 | 60.9 | keep collecting (23/30) |
| rlm_ratio | spread | 3-2 | 60.0 | 51.3 | 8.7 | +0.84 | 16.8 | -0.6 | 0.0 | keep collecting (5/30) |
| rlm_ratio | total | 13-5 | 72.2 | 50.2 | 22.0 | +6.99 | 38.8 | 0.67 | 55.6 | keep collecting (18/30) |
| money_level | moneyline | 96-39 | 71.1 | 68.9 | 2.2 | -7.5 | -5.6 | -0.25 | 44.4 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 17-17 | 50.0 | 49.3 | 0.7 | -1.69 | -5.0 | 0.88 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | total | 56-53 | 51.4 | 49.9 | 1.5 | -2.14 | -2.0 | -0.28 | 29.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 61-61 | 50.0 | 46.6 | 3.4 | +3.59 | 2.9 | 0.32 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 20-14 | 58.8 | 49.8 | 9.1 | +4.0 | 11.8 | 0.65 | 38.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 62-45 | 57.9 | 50.1 | 7.9 | +11.5 | 10.7 | 0.13 | 37.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 44-41 | 51.8 | 53.0 | -1.3 | -12.4 | -14.6 | -0.15 | 47.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 18-5 | 78.3 | 49.2 | 29.1 | +11.18 | 48.6 | 0.3 | 43.5 | keep collecting (23/30) |
| money_moving | total | 40-34 | 54.1 | 50.0 | 4.0 | +2.41 | 3.3 | 0.18 | 35.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | moneyline | 2-6 | 25.0 | 32.5 | -7.5 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| pin_value | spread | 25-20 | 55.6 | 49.5 | 6.1 | +1.99 | 4.4 | 0.24 | 37.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 23-23 | 50.0 | 50.0 | 0.0 | -2.28 | -5.0 | -0.02 | 34.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.1 | -18.8 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 89-164 | 35.2 | 44.7 | -9.6 | -50.6 | -20.0 | 0.15 | 42.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 64-61 | 51.2 | 49.2 | 2.0 | -5.08 | -4.1 | 0.34 | 40.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 66-65 | 50.4 | 50.0 | 0.4 | -5.78 | -4.4 | 0.91 | 55.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | moneyline | 46-19 | 70.8 | 64.0 | 6.7 | -1.1 | -1.7 | 0.04 | 53.8 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+follow_move | moneyline | 11-22 | 33.3 | 53.5 | -20.2 | -14.69 | -44.5 | 0.2 | 54.5 | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 32.5 | -7.5 | -4.31 | -53.8 | -0.08 | 50.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-5 | 16.7 | 26.6 | -10.0 | -3.68 | -61.3 | 1.07 | 83.3 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.9 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 16-24 | 40.0 | 26.6 | 13.4 | +9.89 | 24.7 | -0.05 | 45.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 30-13 | 69.8 | 70.1 | -0.3 | -4.91 | -11.4 | -0.67 | 51.2 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 26.6 | -26.6 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 15-36 | 29.4 | 44.0 | -14.6 | -11.03 | -21.6 | 0.91 | 51.0 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 58-16 | 78.4 | 68.9 | 9.4 | -0.74 | -1.0 | -0.27 | 45.9 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 28-12 | 70.0 | 57.0 | 13.0 | +3.92 | 9.8 | 0.08 | 55.0 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 23-19 | 54.8 | 70.0 | -15.3 | -8.55 | -20.4 | 0.09 | 47.6 | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| follow_move+sharp_gap | moneyline | 36-17 | 67.9 | 50.4 | 17.5 | +9.81 | 18.5 | 0.24 | 54.7 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 22-25 | 46.8 | 47.5 | -0.7 | -6.54 | -13.9 | 0.03 | 53.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-21 | 27.6 | 46.0 | -18.4 | -12.26 | -42.3 | 0.24 | 48.3 | keep collecting (29/30) |
| follow_move+rlm_ratio | moneyline | 13-10 | 56.5 | 26.6 | 29.9 | +12.71 | 55.2 | 0.45 | 60.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 9-7 | 56.2 | 26.6 | 29.6 | +10.84 | 67.8 | -0.23 | 50.0 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | moneyline | 9-10 | 47.4 | 26.6 | 20.7 | +7.84 | 41.3 | -0.4 | 47.4 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 13-10 | 56.5 | 26.6 | 29.9 | +12.71 | 55.2 | 0.45 | 60.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 1-3 | 25.0 | 26.6 | -1.6 | -1.68 | -42.0 | 1.12 | 75.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | moneyline | 5-7 | 41.7 | 26.6 | 15.0 | +2.49 | 20.8 | 0.44 | 50.0 | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 4-3 | 57.1 | 26.6 | 30.5 | +4.22 | 60.3 | 0.27 | 57.1 | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 26.6 | 6.7 | +0.34 | 5.7 | -1.45 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-3 | 40.0 | 26.6 | 13.4 | +1.34 | 26.8 | -1.74 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_move | moneyline | 0-3 | 0.0 | 42.2 | -42.2 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 2-1 | 66.7 | 57.8 | 8.9 | +0.13 | 4.3 | 0.13 | 66.7 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 2-1 | 66.7 | 57.8 | 8.9 | +0.13 | 4.3 | 0.13 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-1 | 50.0 | 26.6 | 23.4 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-1 | 50.0 | 26.6 | 23.4 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-2 | 33.3 | 26.6 | 6.7 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.13 | 56.5 | -0.1 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 4-3 | 57.1 | 26.6 | 30.5 | +1.87 | 26.7 | 2.0 | 85.7 | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 1-0 | 100.0 | 26.6 | 73.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 1-0 | 100.0 | 26.6 | 73.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 1-0 | 100.0 | 26.6 | 73.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 26.6 | 40.0 | +3.34 | 111.3 | -1.53 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 26.6 | 23.4 | +1.7 | 85.0 | -4.2 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | moneyline | 2-0 | 100.0 | 26.6 | 73.4 | +4.34 | 217.0 | 0.3 | 50.0 | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 26.6 | -26.6 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-0 | 100.0 | 26.6 | 73.4 | +1.64 | 164.0 | 3.8 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 47.9 | -2.4 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 47.9 | 35.5 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 11-8 | 57.9 | 48.8 | 9.1 | +1.43 | 7.6 | 0.47 | 47.4 | keep collecting (19/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.6 | 10.4 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-2 | 60.0 | 51.3 | 8.7 | +0.84 | 16.8 | -0.6 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-6 | 62.5 | 48.9 | 13.6 | +3.09 | 19.3 | 0.62 | 37.5 | keep collecting (16/30) |
| money_level+money_moving | spread | 10-5 | 66.7 | 48.7 | 17.9 | +4.12 | 27.5 | 0.93 | 66.7 | keep collecting (15/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 49.1 | -6.2 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-2 | 66.7 | 49.3 | 17.4 | +1.41 | 23.5 | 0.5 | 50.0 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-2 | 60.0 | 51.3 | 8.7 | +0.84 | 16.8 | -0.6 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-11 | 56.0 | 49.2 | 6.8 | +1.62 | 6.5 | 1.0 | 44.0 | keep collecting (25/30) |
| money_moving+sharp_gap | spread | 10-3 | 76.9 | 49.2 | 27.7 | +6.04 | 46.4 | 0.54 | 46.2 | keep collecting (13/30) |
| pin_value+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 9-11 | 45.0 | 48.5 | -3.5 | -3.2 | -16.0 | 0.85 | 45.0 | keep collecting (20/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 47.9 | 14.6 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 11-9 | 55.0 | 48.7 | 6.3 | +1.04 | 5.2 | 0.7 | 45.0 | keep collecting (20/30) |
| follow_move+pin_value | spread | 12-7 | 63.2 | 49.0 | 14.2 | +3.45 | 18.2 | 0.26 | 31.6 | keep collecting (19/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-2 | 81.8 | 48.3 | 33.6 | +6.22 | 56.6 | 0.36 | 45.5 | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.9 | 52.1 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-1 | 66.7 | 52.1 | 14.5 | +0.93 | 31.1 | 0.0 | 0.0 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | spread | 1-3 | 25.0 | 48.9 | -23.9 | -2.09 | -52.3 | 0.25 | 25.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 0-2 | 0.0 | 47.9 | -47.9 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 47.9 | -14.5 | -1.09 | -36.4 | 0.33 | 33.3 | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 11-10 | 52.4 | 50.2 | 2.2 | +0.04 | 0.2 | 0.86 | 52.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 24-21 | 53.3 | 49.9 | 3.4 | +0.92 | 2.1 | -0.07 | 35.6 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | total | 37-30 | 55.2 | 50.0 | 5.3 | +3.65 | 5.4 | -0.09 | 32.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 28-19 | 59.6 | 50.1 | 9.5 | +6.5 | 13.8 | 0.26 | 36.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-5 | 61.5 | 50.1 | 11.4 | +2.23 | 17.2 | 0.23 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 5-4 | 55.6 | 50.1 | 5.5 | +0.47 | 5.2 | 0.11 | 22.2 | keep collecting (9/30) |
| pin_value+sharp_gap | total | 11-6 | 64.7 | 50.1 | 14.7 | +3.92 | 23.1 | -0.06 | 29.4 | keep collecting (17/30) |
| follow_move+money_level | total | 22-19 | 53.7 | 49.9 | 3.8 | +0.94 | 2.3 | 0.15 | 39.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.2 | -2.75 | -17.2 | -0.31 | 25.0 | keep collecting (16/30) |
| follow_move+rlm_ratio | total | 13-5 | 72.2 | 50.2 | 22.0 | +6.99 | 38.8 | 0.67 | 55.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 29-14 | 67.4 | 50.0 | 17.4 | +12.42 | 28.9 | 0.44 | 44.2 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 5-3 | 62.5 | 50.2 | 12.3 | +1.63 | 20.4 | 1.0 | 62.5 | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.82 | 27.3 | -0.67 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | total | 13-5 | 72.2 | 50.2 | 22.0 | +6.99 | 38.8 | 0.67 | 55.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 16-14 | 53.3 | 50.0 | 3.3 | +0.65 | 2.2 | 0.57 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | total | 4-3 | 57.1 | 49.9 | 7.3 | +0.53 | 7.5 | -0.43 | 14.3 | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-1 | 80.0 | 49.8 | 30.2 | +2.53 | 50.5 | -0.4 | 0.0 | keep collecting (5/30) |
| consensus_gap+pin_value | total | 7-14 | 33.3 | 49.9 | -16.6 | -7.83 | -37.3 | 0.48 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | total | 6-6 | 50.0 | 50.1 | -0.1 | -0.58 | -4.8 | -0.08 | 25.0 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 6-4 | 60.0 | 50.2 | 9.8 | +1.58 | 15.8 | 0.4 | 50.0 | keep collecting (10/30) |
| consensus_gap+follow_move | total | 12-8 | 60.0 | 50.0 | 10.0 | +2.88 | 14.4 | 1.45 | 65.0 | keep collecting (20/30) |
| consensus_gap+money_delta | total | 2-0 | 100.0 | 49.7 | 50.3 | +1.78 | 88.9 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | total | 2-2 | 50.0 | 50.1 | -0.1 | -0.22 | -5.5 | 1.25 | 50.0 | keep collecting (4/30) |
| money_delta+money_moving | total | 6-2 | 75.0 | 50.1 | 24.9 | +3.35 | 41.9 | 0.5 | 25.0 | keep collecting (8/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 5-1 | 83.3 | 50.1 | 33.2 | +3.44 | 57.4 | 0.67 | 33.3 | keep collecting (6/30) |
| money_moving+rlm_quiet | total | 4-3 | 57.1 | 50.2 | 6.9 | +0.64 | 9.1 | 0.43 | 42.9 | keep collecting (7/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 6-2 | 75.0 | 50.2 | 24.8 | +3.5 | 43.7 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 8-2 | 80.0 | 50.2 | 29.8 | +5.31 | 53.1 | 0.8 | 60.0 | keep collecting (10/30) |
| follow_move+pin_move | total | 2-0 | 100.0 | 50.3 | 49.7 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.82 | 27.3 | 0.33 | 33.3 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.3 | -0.3 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 3-1 | 75.0 | 50.3 | 24.7 | +1.77 | 44.2 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 182-256 | 41.6 | 41.9 | -0.3 | -33.92 | -7.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | both | 496-500 | 49.8 | 49.9 | -0.1 | -33.5 | -3.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | both | 316-422 | 42.8 | 44.0 | -1.2 | -57.17 | -7.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | both | 140-161 | 46.5 | 42.2 | 4.4 | +27.28 | 9.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | both | 856-763 | 52.9 | 51.9 | 1.0 | -89.6 | -5.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | both | 200-225 | 47.1 | 44.6 | 2.5 | +1.15 | 0.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | both | 1082-804 | 57.4 | 55.5 | 1.8 | -66.84 | -3.5 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 845-975 | 46.4 | 47.5 | -1.0 | -118.59 | -6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | both | 846-975 | 46.5 | 47.8 | -1.3 | -126.2 | -6.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | both | 355-360 | 49.7 | 47.9 | 1.8 | +3.77 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 330-448 | 42.4 | 47.1 | -4.7 | -87.6 | -11.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | both | 127-127 | 50.0 | 51.2 | -1.2 | -15.22 | -6.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 147-241 | 37.9 | 44.3 | -6.4 | -31.8 | -8.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | both | 81-85 | 48.8 | 50.9 | -2.1 | +1.11 | 0.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | both | 23-40 | 36.5 | 37.0 | -0.5 | +9.03 | 14.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_value | both | 135-147 | 47.9 | 45.5 | 2.4 | +5.35 | 1.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_ratio | both | 25-43 | 36.8 | 39.7 | -2.9 | -1.66 | -2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+sharp_gap | both | 146-245 | 37.3 | 43.8 | -6.4 | -32.79 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_moving | both | 457-486 | 48.5 | 49.4 | -0.9 | -66.32 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_move | both | 357-356 | 50.1 | 50.3 | -0.2 | -32.74 | -4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | both | 108-114 | 48.6 | 44.3 | 4.3 | +4.57 | 2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | both | 125-121 | 50.8 | 48.9 | 1.9 | -9.65 | -3.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | both | 200-225 | 47.1 | 44.6 | 2.5 | +1.15 | 0.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 462-483 | 48.9 | 49.2 | -0.3 | -56.21 | -5.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_move | both | 299-331 | 47.5 | 48.6 | -1.2 | -27.98 | -4.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | both | 134-157 | 46.0 | 42.1 | 3.9 | +25.32 | 8.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_value | both | 157-186 | 45.8 | 47.2 | -1.4 | -15.12 | -4.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_ratio | both | 192-218 | 46.8 | 44.6 | 2.2 | +0.23 | 0.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+sharp_gap | both | 811-937 | 46.4 | 47.5 | -1.1 | -110.22 | -6.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | both | 129-134 | 49.0 | 44.2 | 4.8 | +21.5 | 8.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | both | 157-157 | 50.0 | 49.0 | 1.0 | -6.0 | -1.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | both | 116-113 | 50.7 | 45.7 | 4.9 | +12.25 | 5.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | both | 306-332 | 48.0 | 48.6 | -0.6 | -22.74 | -3.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+pin_value | both | 40-42 | 48.8 | 45.7 | 3.1 | +11.58 | 14.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | both | 108-114 | 48.6 | 44.3 | 4.3 | +4.57 | 2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | both | 140-161 | 46.5 | 42.2 | 4.4 | +27.28 | 9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 38-33 | 53.5 | 48.7 | 4.8 | +1.73 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | both | 159-187 | 46.0 | 47.1 | -1.1 | -14.32 | -4.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio+sharp_gap | both | 200-225 | 47.1 | 44.6 | 2.5 | +1.15 | 0.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 151-176 | 46.2 | 46.0 | 0.2 | -22.47 | -6.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+money_moving | both | 596-531 | 52.9 | 52.4 | 0.5 | -46.31 | -4.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | both | 587-522 | 52.9 | 52.2 | 0.8 | -38.85 | -3.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | both | 564-401 | 58.4 | 56.6 | 1.9 | -44.59 | -4.6 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 95-81 | 54.0 | 48.4 | 5.5 | +10.68 | 6.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 202-165 | 55.0 | 57.9 | -2.9 | -23.58 | -6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | both | 293-269 | 52.1 | 53.1 | -1.0 | -28.76 | -5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | both | 174-159 | 52.3 | 49.8 | 2.4 | -7.73 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-47 | 28.8 | 36.2 | -7.4 | -9.07 | -13.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_quiet | both | 182-256 | 41.6 | 41.9 | -0.3 | -33.92 | -7.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 98-149 | 39.7 | 41.9 | -2.2 | -20.73 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_moving | both | 226-330 | 40.6 | 42.4 | -1.8 | -48.17 | -8.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_delta | both | 41-109 | 27.3 | 36.7 | -9.3 | -30.68 | -20.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | both | 117-111 | 51.3 | 46.9 | 4.4 | +11.59 | 5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | both | 68-72 | 48.6 | 46.9 | 1.7 | -6.57 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | both | 223-325 | 40.7 | 42.5 | -1.8 | -46.34 | -8.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 79-122 | 39.3 | 40.4 | -1.1 | -11.64 | -5.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_quiet | both | 90-146 | 38.1 | 41.7 | -3.5 | -23.63 | -10.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_quiet | both | 49-87 | 36.0 | 42.8 | -6.7 | -30.79 | -22.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | both | 88-108 | 44.9 | 44.1 | 0.8 | -6.25 | -3.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | both | 42-64 | 39.6 | 40.7 | -1.1 | -10.48 | -9.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 118-139 | 45.9 | 46.5 | -0.5 | -9.93 | -3.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_rlm | both | 63-44 | 58.9 | 46.7 | 12.2 | +18.25 | 17.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_rlm | both | 82-95 | 46.3 | 42.3 | 4.0 | +11.43 | 6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | both | 110-116 | 48.7 | 45.0 | 3.6 | -0.1 | -0.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 24-36 | 40.0 | 47.2 | -7.2 | -13.58 | -22.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.3 | 49.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 52-110 | 32.1 | 27.5 | 4.6 | -7.46 | -4.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet | spread | 45-44 | 50.6 | 50.6 | -0.1 | -2.33 | -2.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | total | 85-102 | 45.5 | 50.1 | -4.7 | -24.13 | -12.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | moneyline | 103-103 | 50.0 | 49.3 | 0.7 | +4.99 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | spread | 194-208 | 48.3 | 50.2 | -1.9 | -31.15 | -7.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | total | 199-189 | 51.3 | 50.1 | 1.2 | -7.34 | -1.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | moneyline | 49-165 | 22.9 | 28.2 | -5.3 | -43.92 | -20.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | spread | 122-125 | 49.4 | 50.8 | -1.4 | -13.91 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | total | 145-132 | 52.3 | 50.2 | 2.2 | +0.66 | 0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | moneyline | 38-74 | 33.9 | 28.3 | 5.6 | +20.97 | 18.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | spread | 25-23 | 52.1 | 50.9 | 1.2 | -0.21 | -0.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | total | 77-64 | 54.6 | 50.2 | 4.4 | +6.52 | 4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | moneyline | 313-205 | 60.4 | 56.4 | 4.0 | -25.85 | -5.0 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 247-261 | 48.6 | 49.6 | -0.9 | -36.75 | -7.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 296-297 | 49.9 | 50.0 | -0.1 | -27.0 | -4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 37-80 | 31.6 | 29.8 | 1.8 | -2.78 | -2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | spread | 41-43 | 48.8 | 50.2 | -1.3 | -5.76 | -6.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | total | 122-102 | 54.5 | 50.2 | 4.3 | +9.69 | 4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | moneyline | 416-157 | 72.6 | 69.0 | 3.6 | -22.78 | -4.0 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 315-326 | 49.1 | 49.3 | -0.2 | -41.85 | -6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | total | 351-321 | 52.2 | 49.9 | 2.3 | -2.21 | -0.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 201-326 | 38.1 | 41.6 | -3.5 | -54.15 | -10.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | spread | 323-310 | 51.0 | 49.6 | 1.4 | -18.56 | -2.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 321-339 | 48.6 | 50.1 | -1.4 | -45.88 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | moneyline | 209-316 | 39.8 | 42.7 | -2.8 | -45.1 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | spread | 320-313 | 50.6 | 49.6 | 1.0 | -24.43 | -3.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | total | 317-346 | 47.8 | 50.1 | -2.2 | -56.67 | -8.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | moneyline | 18-54 | 25.0 | 30.5 | -5.5 | +10.87 | 15.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | spread | 159-148 | 51.8 | 49.6 | 2.2 | -9.27 | -3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 178-158 | 53.0 | 50.0 | 3.0 | +2.17 | 0.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 140-272 | 34.0 | 44.9 | -10.9 | -77.34 | -18.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 85-75 | 53.1 | 49.3 | 3.9 | -2.53 | -1.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 105-101 | 51.0 | 49.8 | 1.1 | -7.73 | -3.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 145-83 | 63.6 | 63.1 | 0.5 | -6.7 | -2.9 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 136-81 | 62.7 | 62.6 | 0.1 | -6.32 | -2.9 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 187-302 | 38.2 | 41.5 | -3.3 | -41.39 | -8.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | moneyline | 52-67 | 43.7 | 53.3 | -9.6 | -20.43 | -17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-36 | 16.3 | 28.8 | -12.5 | -8.64 | -20.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 52-110 | 32.1 | 27.5 | 4.6 | -7.46 | -4.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 95-65 | 59.4 | 69.0 | -9.6 | -16.77 | -10.5 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 55-153 | 26.4 | 39.9 | -13.4 | -23.75 | -11.4 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.4 pts from its base (39.9%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 245-79 | 75.6 | 70.5 | 5.1 | -11.75 | -3.6 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 101-109 | 48.1 | 48.2 | -0.1 | -12.65 | -6.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | moneyline | 46-148 | 23.7 | 27.8 | -4.1 | -29.89 | -15.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+sharp_gap | moneyline | 44-147 | 23.0 | 27.9 | -4.8 | -31.08 | -16.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 53-158 | 25.1 | 38.8 | -13.7 | -26.63 | -12.6 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.7 pts from its base (38.8%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | moneyline | 98-108 | 47.6 | 47.3 | 0.3 | -12.08 | -5.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 23-67 | 25.6 | 27.7 | -2.1 | -5.91 | -6.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 24-68 | 26.1 | 27.6 | -1.6 | -7.45 | -8.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | moneyline | 28-36 | 43.8 | 52.9 | -9.2 | +3.93 | 6.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 10-29 | 25.6 | 29.0 | -3.4 | +8.65 | 22.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 4-30 | 11.8 | 29.4 | -17.6 | -7.04 | -20.7 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | moneyline | 83-68 | 55.0 | 51.4 | 3.6 | +5.35 | 3.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | moneyline | 24-40 | 37.5 | 29.6 | 7.9 | +1.46 | 2.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 37-80 | 31.6 | 29.8 | 1.8 | -2.78 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 46-64 | 41.8 | 42.4 | -0.5 | +8.69 | 7.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | moneyline | 37-72 | 33.9 | 28.3 | 5.6 | +21.57 | 19.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 36-76 | 32.1 | 30.0 | 2.2 | -0.18 | -0.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | moneyline | 27-47 | 36.5 | 28.5 | 8.0 | +15.19 | 20.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 23-33 | 41.1 | 28.3 | 12.8 | +8.87 | 15.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 21-31 | 40.4 | 30.2 | 10.2 | +7.28 | 14.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+sharp_gap | moneyline | 46-65 | 41.4 | 41.8 | -0.3 | +7.51 | 6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 14-33 | 29.8 | 28.6 | 1.2 | -5.18 | -11.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 24-40 | 37.5 | 29.6 | 7.9 | +1.46 | 2.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 38-74 | 33.9 | 28.3 | 5.6 | +20.97 | 18.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 23-65 | 26.1 | 27.7 | -1.6 | -5.91 | -6.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 37-80 | 31.6 | 29.8 | 1.8 | -2.78 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 11-81 | 12.0 | 28.2 | -16.2 | -28.62 | -31.1 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 13-45 | 22.4 | 29.9 | -7.4 | +1.38 | 2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_move | moneyline | 16-35 | 31.4 | 30.3 | 1.1 | +0.84 | 1.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_rlm | moneyline | 22-44 | 33.3 | 28.8 | 4.6 | +7.63 | 11.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_value | moneyline | 2-18 | 10.0 | 26.6 | -16.6 | -11.18 | -55.9 |  |  | keep collecting (20/30) |
| money_moving+pin_value | moneyline | 10-33 | 23.3 | 29.9 | -6.6 | +8.44 | 19.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_value | moneyline | 6-9 | 40.0 | 32.9 | 7.1 | +7.27 | 48.5 |  |  | keep collecting (15/30) |
| pin_rlm+pin_value | moneyline | 5-11 | 31.2 | 26.6 | 4.6 | +11.07 | 69.2 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | moneyline | 10-35 | 22.2 | 29.7 | -7.5 | +6.44 | 14.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_delta | moneyline | 23-47 | 32.9 | 30.6 | 2.2 | -10.09 | -14.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | moneyline | 14-23 | 37.8 | 30.4 | 7.4 | +6.11 | 16.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 21-38 | 35.6 | 30.6 | 5.0 | -3.0 | -5.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | moneyline | 67-42 | 61.5 | 66.9 | -5.5 | -6.77 | -6.2 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 11-9 | 55.0 | 31.3 | 23.7 | +5.77 | 28.8 |  |  | keep collecting (20/30) |
| money_level+rlm_ratio | moneyline | 13-11 | 54.2 | 38.3 | 15.9 | +6.1 | 25.4 |  |  | keep collecting (24/30) |
| money_delta+rlm_quiet | moneyline | 15-35 | 30.0 | 29.4 | 0.6 | -9.95 | -19.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | moneyline | 5-2 | 71.4 | 66.7 | 4.7 | +0.68 | 9.7 |  |  | keep collecting (7/30) |
| follow_move+pin_value | moneyline | 2-7 | 22.2 | 31.8 | -9.6 | -4.79 | -53.3 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 26.6 | -12.3 | -4.48 | -64.0 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | moneyline | 1-3 | 25.0 | 26.6 | -1.6 | -1.48 | -37.0 |  |  | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 34-27 | 55.7 | 48.6 | 7.1 | +1.9 | 3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | spread | 47-42 | 52.8 | 49.1 | 3.7 | -1.97 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | spread | 24-28 | 46.2 | 49.3 | -3.1 | -7.56 | -14.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.49 | -8.1 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 60-45 | 57.1 | 49.2 | 8.0 | +5.95 | 5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.67 | -8.3 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 46-42 | 52.3 | 49.2 | 3.0 | -2.86 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | spread | 157-160 | 49.5 | 49.3 | 0.2 | -18.11 | -5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_move | spread | 123-137 | 47.3 | 49.9 | -2.6 | -24.95 | -9.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_rlm | spread | 19-19 | 50.0 | 50.7 | -0.7 | -1.65 | -4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | spread | 56-51 | 52.3 | 49.1 | 3.3 | -2.23 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | spread | 41-43 | 48.8 | 50.2 | -1.3 | -5.76 | -6.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 158-159 | 49.8 | 49.4 | 0.5 | -15.97 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_move | spread | 116-126 | 47.9 | 49.8 | -1.9 | -20.83 | -8.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_rlm | spread | 23-23 | 50.0 | 50.8 | -0.8 | -2.04 | -4.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | spread | 79-80 | 49.7 | 49.3 | 0.4 | -11.83 | -7.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | spread | 39-42 | 48.1 | 50.1 | -1.9 | -6.69 | -8.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | spread | 315-305 | 50.8 | 49.6 | 1.2 | -20.93 | -3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | spread | 25-23 | 52.1 | 50.9 | 1.2 | -0.21 | -0.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 72-80 | 47.4 | 49.7 | -2.4 | -16.54 | -10.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | spread | 22-26 | 45.8 | 50.5 | -4.7 | -5.94 | -12.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | spread | 119-126 | 48.6 | 49.9 | -1.3 | -18.1 | -7.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+pin_value | spread | 7-10 | 41.2 | 50.6 | -9.4 | -3.88 | -22.8 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | spread | 19-19 | 50.0 | 50.7 | -0.7 | -1.65 | -4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | spread | 25-23 | 52.1 | 50.9 | 1.2 | -0.21 | -0.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 7-8 | 46.7 | 49.6 | -2.9 | -2.01 | -13.4 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 79-80 | 49.7 | 49.4 | 0.3 | -11.89 | -7.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | spread | 41-43 | 48.8 | 50.2 | -1.3 | -5.76 | -6.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 152-164 | 48.1 | 49.1 | -1.0 | -26.69 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+rlm_ratio | spread | 21-28 | 42.9 | 49.9 | -7.0 | -9.13 | -18.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | spread | 248-243 | 50.5 | 49.3 | 1.2 | -19.56 | -4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | spread | 56-46 | 54.9 | 48.9 | 6.0 | +1.89 | 1.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | spread | 247-244 | 50.3 | 49.3 | 1.0 | -21.47 | -4.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | spread | 106-126 | 45.7 | 49.6 | -3.9 | -30.32 | -13.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | spread | 85-87 | 49.4 | 49.1 | 0.3 | -13.64 | -7.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | spread | 14-14 | 50.0 | 50.5 | -0.5 | -2.09 | -7.5 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 38-47 | 44.7 | 50.2 | -5.5 | -12.62 | -14.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_level | spread | 40-40 | 50.0 | 50.1 | -0.1 | -3.96 | -4.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | spread | 68-74 | 47.9 | 50.4 | -2.6 | -12.64 | -8.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | spread | 32-27 | 54.2 | 50.5 | 3.8 | +0.88 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | spread | 67-72 | 48.2 | 50.4 | -2.2 | -11.62 | -8.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | spread | 45-44 | 50.6 | 50.6 | -0.1 | -2.33 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 14-4 | 77.8 | 50.7 | 27.1 | +8.78 | 48.8 |  |  | keep collecting (18/30) |
| rlm_quiet+sharp_gap | spread | 21-10 | 67.7 | 50.9 | 16.9 | +9.22 | 29.7 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 14-11 | 56.0 | 50.4 | 5.6 | +1.57 | 6.3 |  |  | keep collecting (25/30) |
| money_delta+pin_move | spread | 36-45 | 44.4 | 50.9 | -6.4 | -12.09 | -14.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | spread | 16-26 | 38.1 | 50.0 | -11.9 | -11.78 | -28.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 13-16 | 44.8 | 50.7 | -5.8 | -4.31 | -14.8 |  |  | keep collecting (29/30) |
| money_delta+rlm_quiet | spread | 14-17 | 45.2 | 51.0 | -5.9 | -4.07 | -13.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | spread | 20-10 | 66.7 | 50.8 | 15.8 | +8.27 | 27.6 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | spread | 26-21 | 55.3 | 51.0 | 4.3 | +3.15 | 6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | spread | 6-2 | 75.0 | 51.6 | 23.4 | +3.56 | 44.5 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_quiet | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.33 | -26.7 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | spread | 4-4 | 50.0 | 48.9 | 1.1 | -0.52 | -6.5 |  |  | keep collecting (8/30) |
| follow_move+money_delta | total | 90-82 | 52.3 | 50.1 | 2.2 | +0.24 | 0.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | total | 204-204 | 50.0 | 50.0 | 0.0 | -18.14 | -4.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | total | 203-198 | 50.6 | 50.0 | 0.6 | -12.98 | -3.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 309-330 | 48.4 | 50.1 | -1.7 | -47.91 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_level | total | 51-54 | 48.6 | 49.8 | -1.2 | -8.7 | -8.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | total | 29-21 | 58.0 | 49.9 | 8.1 | +4.74 | 9.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | total | 62-57 | 52.1 | 49.8 | 2.3 | -1.98 | -1.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | total | 199-217 | 47.8 | 50.1 | -2.2 | -35.56 | -8.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | total | 206-216 | 48.8 | 50.1 | -1.2 | -28.16 | -6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | total | 120-101 | 54.3 | 50.0 | 4.3 | +8.33 | 3.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | total | 84-70 | 54.5 | 49.9 | 4.7 | +5.23 | 3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | total | 79-68 | 53.7 | 50.0 | 3.7 | +3.27 | 2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | total | 85-102 | 45.5 | 50.1 | -4.7 | -24.13 | -12.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 137-141 | 49.3 | 50.1 | -0.8 | -15.84 | -5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+sharp_gap | total | 53-71 | 42.7 | 50.2 | -7.4 | -22.49 | -18.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_moving | total | 112-108 | 50.9 | 50.2 | 0.7 | -5.64 | -2.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | total | 167-158 | 51.4 | 50.0 | 1.4 | -6.16 | -1.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | total | 67-63 | 51.5 | 50.0 | 1.6 | -2.62 | -2.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | total | 68-73 | 48.2 | 50.0 | -1.8 | -11.73 | -8.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | total | 70-72 | 49.3 | 50.0 | -0.7 | -8.87 | -6.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | total | 45-46 | 49.5 | 49.9 | -0.4 | -6.08 | -6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | total | 47-45 | 51.1 | 49.9 | 1.2 | -3.3 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | total | 41-33 | 55.4 | 49.8 | 5.6 | +3.3 | 4.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | total | 16-14 | 53.3 | 50.0 | 3.4 | +0.03 | 0.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | total | 10-8 | 55.6 | 50.0 | 5.5 | +0.9 | 5.0 |  |  | keep collecting (18/30) |
| money_delta+rlm_quiet | total | 20-35 | 36.4 | 50.2 | -13.9 | -16.76 | -30.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+sharp_gap | total | 112-106 | 51.4 | 50.2 | 1.2 | -3.64 | -1.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | total | 47-69 | 40.5 | 50.2 | -9.7 | -25.99 | -22.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 63-48 | 56.8 | 50.1 | 6.6 | +9.44 | 8.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_move | total | 66-59 | 52.8 | 50.2 | 2.6 | +1.32 | 1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | total | 141-141 | 50.0 | 50.1 | -0.1 | -12.15 | -4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_move | total | 151-151 | 50.0 | 50.1 | -0.1 | -13.15 | -4.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | total | 19-26 | 42.2 | 50.1 | -7.9 | -8.58 | -19.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | total | 10-8 | 55.6 | 50.0 | 5.6 | +0.87 | 4.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | total | 17-9 | 65.4 | 49.9 | 15.5 | +6.04 | 23.2 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | total | 65-55 | 54.2 | 50.2 | 4.0 | +4.75 | 4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | total | 122-102 | 54.5 | 50.2 | 4.3 | +9.69 | 4.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 38-24 | 61.3 | 50.2 | 11.1 | +10.91 | 17.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+rlm_ratio | total | 61-42 | 59.2 | 50.1 | 9.1 | +13.72 | 13.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_rlm | total | 74-62 | 54.4 | 50.2 | 4.2 | +5.79 | 4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | total | 117-100 | 53.9 | 50.2 | 3.8 | +7.11 | 3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | total | 77-64 | 54.6 | 50.2 | 4.4 | +6.52 | 4.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 73-56 | 56.6 | 50.2 | 6.4 | +10.92 | 8.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+pin_value | total | 28-21 | 57.1 | 50.1 | 7.0 | +4.4 | 9.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | total | 65-55 | 54.2 | 50.2 | 4.0 | +4.75 | 4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | total | 77-64 | 54.6 | 50.2 | 4.4 | +6.52 | 4.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 30-22 | 57.7 | 50.1 | 7.6 | +5.22 | 10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | total | 122-102 | 54.5 | 50.2 | 4.3 | +9.69 | 4.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 47-35 | 57.3 | 50.2 | 7.1 | +8.11 | 9.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | total | 73-52 | 58.4 | 50.2 | 8.2 | +14.68 | 11.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | total | 34-27 | 55.7 | 50.1 | 5.6 | +3.73 | 6.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | total | 39-54 | 41.9 | 50.1 | -8.2 | -18.27 | -19.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | total | 22-29 | 43.1 | 50.2 | -7.1 | -8.86 | -17.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+rlm_ratio | total | 42-53 | 44.2 | 50.2 | -6.0 | -14.5 | -15.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.3 | 49.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

# Pooled (fit + forward together)

Kept for continuity. **Contaminated** — it mixes the games the engine was built
on with the games testing it. Use the forward table for any decision.

## EARLY  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 60-74 | 44.8 | 37.4 | 7.4 | +27.9 | 20.8 | 0.62 | 48.5 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.5 | -18.0 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 40.2 | 13.6 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 836-757 | 52.5 | 50.7 | 1.7 | -61.14 | -3.8 | 0.16 | 41.2 | no edge shown yet |
| rlm_ratio | both | 42-34 | 55.3 | 39.9 | 15.3 | +36.07 | 47.5 | 0.52 | 53.9 | no edge shown yet |
| money_level | both | 253-177 | 58.8 | 58.2 | 0.6 | -29.65 | -6.9 | -0.27 | 37.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 209-190 | 52.4 | 49.0 | 3.4 | +22.17 | 5.6 | 0.25 | 43.9 | no edge shown yet |
| money_moving | both | 159-127 | 55.6 | 50.3 | 5.3 | +18.81 | 6.6 | 0.22 | 44.8 | no edge shown yet |
| pin_value | both | 74-73 | 50.3 | 48.9 | 1.4 | -7.23 | -4.9 | 0.13 | 38.1 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.3 | -32.3 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 424-470 | 47.4 | 49.7 | -2.3 | -75.59 | -8.5 | 0.41 | 46.4 | DROP: below break-even |
| consensus_gap+money_level | both | 60-48 | 55.6 | 62.4 | -6.9 | -15.59 | -14.4 | -0.12 | 39.8 | no edge shown yet |
| consensus_gap+money_moving | both | 29-30 | 49.2 | 48.9 | 0.3 | +2.66 | 4.5 | 0.6 | 49.2 | no edge shown yet |
| consensus_gap+pin_value | both | 30-31 | 49.2 | 47.1 | 2.1 | -4.8 | -7.9 | 0.27 | 44.3 | no edge shown yet |
| follow_move+rlm_quiet | both | 60-74 | 44.8 | 37.4 | 7.4 | +27.9 | 20.8 | 0.62 | 48.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 42-34 | 55.3 | 39.9 | 15.3 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 104-65 | 61.5 | 49.2 | 12.3 | +39.17 | 23.2 | 0.48 | 47.9 | !! CHECK: follow_move+sharp_gap early both all sits +12.3 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 92-57 | 61.7 | 56.9 | 4.9 | +1.07 | 0.7 | -0.06 | 45.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_value | both | 15-12 | 55.6 | 50.3 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.7 | 11.2 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 27-21 | 56.2 | 37.7 | 18.5 | +33.65 | 70.1 | 0.34 | 52.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 30-27 | 52.6 | 38.2 | 14.5 | +30.38 | 53.3 | 0.45 | 50.9 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 42-34 | 55.3 | 39.9 | 15.3 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 141-100 | 58.5 | 55.5 | 3.0 | -7.24 | -3.0 | -0.03 | 41.1 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 94-78 | 54.7 | 48.1 | 6.6 | +23.71 | 13.8 | 0.39 | 48.3 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.3 | 1.1 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.9 | 12.1 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.2 | 13.2 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 62-65 | 48.8 | 53.2 | -4.4 | -11.46 | -9.0 | 0.79 | 55.9 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 6-8 | 42.9 | 36.2 | 6.7 | +6.81 | 48.7 | 1.03 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 25-23 | 52.1 | 48.8 | 3.3 | -1.0 | -2.1 | -0.15 | 29.2 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 43.0 | -26.4 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 44-64 | 40.7 | 49.1 | -8.4 | -10.32 | -9.6 | 0.48 | 45.4 | DROP: below break-even |
| follow_move+money_level | both | 122-64 | 65.6 | 58.9 | 6.7 | -3.91 | -2.1 | 0.0 | 41.4 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 43.2 | 6.8 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 78-49 | 61.4 | 50.9 | 10.5 | +28.67 | 22.6 | 0.48 | 50.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.1 | 50.9 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 40.0 | 21.6 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.5 | 22.7 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 23-22 | 51.1 | 38.1 | 13.0 | +24.11 | 53.6 | 0.81 | 48.9 | no edge shown yet |
| money_moving+rlm_ratio | both | 22-14 | 61.1 | 40.7 | 20.4 | +29.23 | 81.2 | 0.95 | 58.3 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.4 | 20.6 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.1 | -25.1 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.1 | -4.1 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.4 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.8 | -9.8 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.5 | -14.5 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.5 | -14.5 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.7 | -13.3 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 29.1 | 20.9 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 29.1 | 20.9 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.8 | 25.7 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 33-49 | 40.2 | 29.6 | 10.6 | +28.3 | 34.5 | 0.61 | 47.6 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.2 | 10.8 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 24-23 | 51.1 | 49.7 | 1.3 | -1.05 | -2.2 | 0.79 | 55.3 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.2 | -24.2 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.5 | -33.1 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 50.0 | -5.0 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.1 | 4.2 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.8 | 25.2 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 339-247 | 57.8 | 52.1 | 5.7 | -7.77 | -1.3 | 0.02 | 42.5 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 216-235 | 47.9 | 49.9 | -2.0 | -35.52 | -7.9 | 0.03 | 33.0 | DROP: below break-even |
| follow_move | total | 281-275 | 50.5 | 50.0 | 0.6 | -17.85 | -3.2 | 0.4 | 46.4 | no edge shown yet |
| rlm_ratio | moneyline | 20-21 | 48.8 | 31.1 | 17.7 | +28.79 | 70.2 | 0.4 | 53.7 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 143-73 | 66.2 | 66.5 | -0.3 | -25.4 | -11.8 | -0.43 | 39.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.7 | 1.3 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 92-86 | 51.7 | 50.2 | 1.5 | -2.49 | -1.4 | -0.33 | 30.9 | no edge shown yet |
| sharp_gap | moneyline | 93-100 | 48.2 | 47.9 | 0.2 | +6.85 | 3.5 | 0.17 | 48.7 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.8 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 96-74 | 56.5 | 50.0 | 6.5 | +13.32 | 7.8 | 0.22 | 38.8 | no edge shown yet |
| money_moving | moneyline | 71-65 | 52.2 | 50.9 | 1.3 | +0.87 | 0.6 | 0.18 | 50.7 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 48.9 | 23.1 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 70-55 | 56.0 | 50.0 | 6.0 | +8.77 | 7.0 | 0.2 | 37.6 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.6 | -21.6 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 36-33 | 52.2 | 48.8 | 3.3 | -1.43 | -2.1 | 0.22 | 34.8 | no edge shown yet |
| pin_value | total | 36-32 | 52.9 | 50.0 | 2.9 | +0.51 | 0.7 | 0.01 | 38.2 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.8 | -20.5 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 188-255 | 42.4 | 50.0 | -7.6 | -70.11 | -15.8 | 0.26 | 46.0 | DROP: below break-even |
| consensus_gap | spread | 107-88 | 54.9 | 48.6 | 6.2 | +5.44 | 2.8 | 0.35 | 40.5 | no edge shown yet |
| consensus_gap | total | 129-127 | 50.4 | 50.0 | 0.4 | -10.92 | -4.3 | 0.7 | 51.6 | no edge shown yet |
| money_level+sharp_gap | moneyline | 68-40 | 63.0 | 62.4 | 0.6 | -13.42 | -12.4 | -0.28 | 46.3 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 31-33 | 48.4 | 57.2 | -8.8 | -7.23 | -11.3 | 0.38 | 51.6 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 34.3 | -9.3 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 3-6 | 33.3 | 29.1 | 4.2 | +6.12 | 68.0 | 1.16 | 88.9 | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 43.0 | -9.7 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 33-49 | 40.2 | 29.6 | 10.6 | +28.3 | 34.5 | 0.61 | 47.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 43-21 | 67.2 | 66.3 | 0.8 | -7.61 | -11.9 | -0.3 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 29.1 | -29.1 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 29-48 | 37.7 | 49.2 | -11.5 | -7.65 | -9.9 | 0.45 | 46.8 | DROP: below break-even |
| follow_move+money_level | moneyline | 77-24 | 76.2 | 66.8 | 9.5 | -4.88 | -4.8 | -0.3 | 39.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 43-22 | 66.2 | 52.3 | 13.9 | +23.61 | 36.3 | 0.33 | 50.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 46-34 | 57.5 | 67.3 | -9.8 | -13.94 | -17.4 | -0.33 | 40.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 50-31 | 61.7 | 48.7 | 13.0 | +23.99 | 29.6 | 0.32 | 49.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 36-43 | 45.6 | 46.0 | -0.5 | +6.0 | 7.6 | 0.41 | 58.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-26 | 38.1 | 49.0 | -10.9 | -4.86 | -11.6 | 0.68 | 52.4 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 20-21 | 48.8 | 31.1 | 17.7 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 15-15 | 50.0 | 30.5 | 19.5 | +28.7 | 95.7 | 0.31 | 50.0 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 15-19 | 44.1 | 30.3 | 13.8 | +24.7 | 72.6 | 0.31 | 50.0 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 20-21 | 48.8 | 31.1 | 17.7 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 29.1 | 10.9 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 12-15 | 44.4 | 30.6 | 13.8 | +21.14 | 78.3 | 1.17 | 55.6 | keep collecting (27/30) |
| money_moving+rlm_ratio | moneyline | 10-8 | 55.6 | 31.4 | 24.1 | +24.15 | 134.2 | 1.17 | 61.1 | keep collecting (18/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 29.1 | 4.2 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 29.1 | 7.3 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-3 | 25.0 | 39.5 | -14.5 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-3 | 25.0 | 39.5 | -14.5 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-1 | 66.7 | 43.0 | 23.6 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 5-6 | 45.5 | 32.9 | 12.6 | +0.09 | 0.8 | 0.65 | 63.6 | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-1 | 50.0 | 29.1 | 20.9 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 1-1 | 50.0 | 29.1 | 20.9 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 29.1 | 37.6 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 29.1 | 30.9 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 29.1 | 50.9 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 29.1 | 4.2 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.9 | -70.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.9 | -70.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.9 | -70.9 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.2 | -0.7 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.2 | 37.2 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 15-9 | 62.5 | 47.8 | 14.7 | +3.84 | 16.0 | 0.29 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.2 | 10.8 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.4 | 10.4 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.1 | 14.4 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.4 | -5.5 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.7 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 48.8 | 5.0 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.2 | 17.4 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 10-12 | 45.5 | 47.6 | -2.1 | -3.3 | -15.0 | 1.0 | 50.0 | keep collecting (22/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.2 | 16.3 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 47.9 | 6.6 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-9 | 59.1 | 48.3 | 10.8 | +2.36 | 10.7 | 0.18 | 27.3 | keep collecting (22/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.2 | 53.8 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.2 | 53.8 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.2 | 53.8 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.5 | 27.5 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.2 | 53.8 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.2 | 53.8 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.8 | -3.8 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.3 | 15.4 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 47.9 | -36.8 | -7.09 | -78.8 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 0-3 | 0.0 | 48.7 | -48.7 | -3.0 | -100.0 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_move | spread | 2-4 | 33.3 | 47.5 | -14.1 | -2.15 | -35.8 | 0.0 | 16.7 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.2 | 53.8 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 24-23 | 51.1 | 49.7 | 1.3 | -1.05 | -2.2 | 0.79 | 55.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 39-30 | 56.5 | 50.1 | 6.4 | +5.56 | 8.1 | -0.13 | 36.2 | no edge shown yet |
| money_level+sharp_gap | total | 59-48 | 55.1 | 50.1 | 5.0 | +5.56 | 5.2 | -0.07 | 34.6 | no edge shown yet |
| money_moving+sharp_gap | total | 48-30 | 61.5 | 49.9 | 11.6 | +13.68 | 17.5 | 0.27 | 37.2 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.9 | 19.4 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 33-30 | 52.4 | 50.1 | 2.2 | -0.01 | -0.0 | 0.21 | 42.9 | no edge shown yet |
| follow_move+pin_value | total | 11-12 | 47.8 | 50.0 | -2.2 | -2.08 | -9.0 | -0.3 | 30.4 | keep collecting (23/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 44-27 | 62.0 | 49.9 | 12.0 | +13.1 | 18.4 | 0.56 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.7 | 4.8 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.8 | 25.2 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 26-24 | 52.0 | 49.9 | 2.1 | -0.17 | -0.3 | 0.6 | 50.0 | no edge shown yet |
| consensus_gap+money_level | total | 9-8 | 52.9 | 50.2 | 2.7 | +0.03 | 0.2 | -0.35 | 17.6 | keep collecting (17/30) |
| consensus_gap+money_moving | total | 8-3 | 72.7 | 50.0 | 22.8 | +4.2 | 38.2 | 0.18 | 36.4 | keep collecting (11/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.1 | -5.2 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 10-13 | 43.5 | 50.0 | -6.5 | -3.98 | -17.3 | 0.0 | 30.4 | keep collecting (23/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.8 | 16.9 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 21-20 | 51.2 | 49.9 | 1.3 | -0.94 | -2.3 | 1.32 | 65.9 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.8 | 22.9 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.8 | 28.0 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 9-7 | 56.2 | 49.7 | 6.5 | +1.22 | 7.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.7 | 19.0 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.7 | 17.0 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 5-5 | 50.0 | 49.8 | 0.2 | -0.37 | -3.7 | 1.0 | 70.0 | keep collecting (10/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.3 | -30.3 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 4-6 | 40.0 | 50.1 | -10.1 | -2.28 | -22.8 | 0.7 | 50.0 | keep collecting (10/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.3 | -50.3 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.7 | -16.3 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 378-521 | 42.0 | 42.4 | -0.4 | -58.31 | -6.5 |  |  | DROP: below break-even |
| pin_move | both | 820-827 | 49.8 | 49.8 | 0.0 | -44.65 | -2.7 |  |  | DROP: below break-even |
| money_delta | both | 475-616 | 43.5 | 44.2 | -0.7 | -79.69 | -7.3 |  |  | DROP: below break-even |
| pin_rlm | both | 219-268 | 45.0 | 42.4 | 2.5 | +16.47 | 3.4 |  |  | DROP: below break-even |
| follow_move | both | 1365-1289 | 51.4 | 50.6 | 0.8 | -141.43 | -5.3 |  |  | no edge shown yet |
| rlm_ratio | both | 331-403 | 45.1 | 43.7 | 1.4 | -20.31 | -2.8 |  |  | DROP: below break-even |
| money_level | both | 1706-1302 | 56.7 | 55.1 | 1.7 | -124.52 | -4.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1344-1539 | 46.6 | 47.6 | -1.0 | -207.59 | -7.2 |  |  | DROP: below break-even |
| money_moving | both | 1358-1530 | 47.0 | 47.9 | -0.9 | -199.0 | -6.9 |  |  | DROP: below break-even |
| pin_value | both | 581-577 | 50.2 | 48.6 | 1.6 | +1.49 | 0.1 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 51.3 | 15.4 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 530-604 | 46.7 | 49.4 | -2.7 | -91.86 | -8.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 194-176 | 52.4 | 51.5 | 0.9 | -13.52 | -3.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 221-322 | 40.7 | 46.5 | -5.8 | -48.5 | -8.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 139-123 | 53.1 | 51.2 | 1.9 | +17.62 | 6.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 34-50 | 40.5 | 39.4 | 1.1 | +11.43 | 13.6 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 201-205 | 49.5 | 46.8 | 2.7 | +9.28 | 2.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 40-58 | 40.8 | 40.7 | 0.1 | -0.94 | -1.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 220-330 | 40.0 | 46.1 | -6.1 | -53.35 | -9.7 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 730-786 | 48.2 | 48.6 | -0.5 | -98.51 | -6.5 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 594-613 | 49.2 | 49.8 | -0.6 | -59.52 | -4.9 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 177-207 | 46.1 | 43.5 | 2.6 | -2.15 | -0.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 207-190 | 52.1 | 49.2 | 2.9 | +3.97 | 1.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 331-403 | 45.1 | 43.7 | 1.4 | -20.31 | -2.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 731-786 | 48.2 | 48.4 | -0.3 | -91.1 | -6.0 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 465-506 | 47.9 | 48.4 | -0.5 | -35.97 | -3.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 213-257 | 45.3 | 42.5 | 2.8 | +21.51 | 4.6 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 258-289 | 47.2 | 47.9 | -0.8 | -25.06 | -4.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 321-389 | 45.2 | 43.8 | 1.4 | -16.85 | -2.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1300-1479 | 46.8 | 47.7 | -0.9 | -183.28 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 204-224 | 47.7 | 44.1 | 3.6 | +22.54 | 5.3 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 255-255 | 50.0 | 49.6 | 0.4 | -17.06 | -3.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 186-197 | 48.6 | 44.9 | 3.7 | +13.93 | 3.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 467-514 | 47.6 | 48.2 | -0.6 | -40.85 | -4.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 59-61 | 49.2 | 47.1 | 2.1 | +10.23 | 8.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 177-207 | 46.1 | 43.5 | 2.6 | -2.15 | -0.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 219-268 | 45.0 | 42.4 | 2.5 | +16.47 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 57-50 | 53.3 | 48.8 | 4.4 | +2.27 | 2.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 259-295 | 46.8 | 48.0 | -1.2 | -30.17 | -5.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 331-403 | 45.1 | 43.7 | 1.4 | -20.31 | -2.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 245-299 | 45.0 | 45.1 | -0.1 | -46.14 | -8.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 917-822 | 52.7 | 52.1 | 0.6 | -80.22 | -4.6 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 896-814 | 52.4 | 52.0 | 0.4 | -80.41 | -4.7 |  |  | no edge shown yet |
| follow_move+money_level | both | 793-579 | 57.8 | 55.8 | 2.0 | -62.9 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 128-117 | 52.2 | 47.9 | 4.3 | +5.42 | 2.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 338-243 | 58.2 | 58.2 | -0.1 | -21.25 | -3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 437-393 | 52.7 | 53.2 | -0.6 | -40.98 | -4.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 283-263 | 51.8 | 49.9 | 2.0 | -17.81 | -3.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 34-70 | 32.7 | 38.4 | -5.7 | -16.4 | -15.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 378-521 | 42.0 | 42.4 | -0.4 | -58.31 | -6.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 208-300 | 40.9 | 42.1 | -1.1 | -34.93 | -6.9 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 353-486 | 42.1 | 42.8 | -0.7 | -62.79 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 61-123 | 33.2 | 38.8 | -5.7 | -21.24 | -11.5 |  |  | DROP: below break-even |
| money_delta+money_level | both | 156-151 | 50.8 | 47.2 | 3.6 | +10.88 | 3.5 |  |  | no edge shown yet |
| money_delta+pin_value | both | 100-92 | 52.1 | 47.8 | 4.3 | +6.27 | 3.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 350-480 | 42.2 | 42.7 | -0.6 | -59.96 | -7.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 164-253 | 39.3 | 40.8 | -1.4 | -29.51 | -7.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 200-295 | 40.4 | 41.9 | -1.5 | -35.93 | -7.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 110-170 | 39.3 | 42.1 | -2.8 | -44.82 | -16.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 184-231 | 44.3 | 43.9 | 0.4 | -10.13 | -2.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 89-134 | 39.9 | 40.7 | -0.8 | -15.29 | -6.9 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.3 | 15.4 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 176-211 | 45.5 | 46.1 | -0.7 | -25.22 | -6.5 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 78-67 | 53.8 | 47.1 | 6.7 | +9.64 | 6.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 124-152 | 44.9 | 42.5 | 2.5 | -2.95 | -1.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 175-208 | 45.7 | 43.6 | 2.1 | -19.91 | -5.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 51-66 | 43.6 | 48.1 | -4.6 | -8.93 | -7.6 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 113-232 | 32.8 | 29.7 | 3.1 | -14.02 | -4.1 |  |  | DROP: below break-even |
| rlm_quiet | spread | 84-80 | 51.2 | 51.6 | -0.4 | -1.98 | -1.2 |  |  | no edge shown yet |
| rlm_quiet | total | 181-209 | 46.4 | 49.8 | -3.4 | -42.3 | -10.8 |  |  | DROP: below break-even |
| pin_move | moneyline | 197-189 | 51.0 | 48.5 | 2.6 | +25.71 | 6.7 |  |  | no edge shown yet |
| pin_move | spread | 308-322 | 48.9 | 50.4 | -1.5 | -41.98 | -6.7 |  |  | DROP: below break-even |
| pin_move | total | 315-316 | 49.9 | 49.9 | -0.0 | -28.39 | -4.5 |  |  | no edge shown yet |
| money_delta | moneyline | 92-251 | 26.8 | 30.8 | -4.0 | -64.82 | -18.9 |  |  | DROP: below break-even |
| money_delta | spread | 157-163 | 49.1 | 51.2 | -2.1 | -19.9 | -6.2 |  |  | no edge shown yet |
| money_delta | total | 226-202 | 52.8 | 49.8 | 3.0 | +5.03 | 1.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 62-130 | 32.3 | 30.6 | 1.7 | +10.75 | 5.6 |  |  | DROP: below break-even |
| pin_rlm | spread | 35-32 | 52.2 | 51.3 | 0.9 | -0.08 | -0.1 |  |  | no edge shown yet |
| pin_rlm | total | 122-106 | 53.5 | 49.8 | 3.7 | +5.81 | 2.5 |  |  | no edge shown yet |
| follow_move | moneyline | 486-395 | 55.2 | 52.2 | 3.0 | -49.1 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 396-404 | 49.5 | 49.7 | -0.2 | -43.74 | -5.5 |  |  | DROP: below break-even |
| follow_move | total | 483-490 | 49.6 | 49.9 | -0.3 | -48.59 | -5.0 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 74-167 | 30.7 | 31.0 | -0.3 | -19.23 | -8.0 |  |  | DROP: below break-even |
| rlm_ratio | spread | 60-57 | 51.3 | 50.4 | 0.9 | -2.66 | -2.3 |  |  | no edge shown yet |
| rlm_ratio | total | 197-179 | 52.4 | 49.8 | 2.6 | +1.58 | 0.4 |  |  | no edge shown yet |
| money_level | moneyline | 666-294 | 69.4 | 66.9 | 2.5 | -55.46 | -5.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 483-479 | 50.2 | 48.8 | 1.4 | -44.44 | -4.6 |  |  | no edge shown yet |
| money_level | total | 557-529 | 51.3 | 50.1 | 1.2 | -24.63 | -2.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 342-537 | 38.9 | 43.0 | -4.1 | -114.29 | -13.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 485-468 | 50.9 | 49.4 | 1.5 | -30.88 | -3.2 |  |  | no edge shown yet |
| sharp_gap | total | 517-534 | 49.2 | 49.9 | -0.7 | -62.41 | -5.9 |  |  | DROP: below break-even |
| money_moving | moneyline | 358-517 | 40.9 | 43.9 | -2.9 | -92.52 | -10.6 |  |  | DROP: below break-even |
| money_moving | spread | 482-471 | 50.6 | 49.3 | 1.3 | -36.76 | -3.9 |  |  | no edge shown yet |
| money_moving | total | 518-542 | 48.9 | 49.9 | -1.1 | -69.72 | -6.6 |  |  | DROP: below break-even |
| pin_value | moneyline | 31-71 | 30.4 | 36.5 | -6.1 | +20.54 | 20.1 |  |  | DROP: below break-even |
| pin_value | spread | 264-237 | 52.7 | 49.4 | 3.3 | -7.37 | -1.5 |  |  | no edge shown yet |
| pin_value | total | 286-269 | 51.5 | 50.0 | 1.5 | -11.68 | -2.1 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.8 | 46.2 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 246-356 | 40.9 | 49.3 | -8.4 | -92.31 | -15.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 125-106 | 54.1 | 48.8 | 5.3 | +0.88 | 0.4 |  |  | no edge shown yet |
| consensus_gap | total | 159-142 | 52.8 | 50.1 | 2.7 | -0.43 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 238-154 | 60.7 | 61.6 | -0.9 | -25.52 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 222-155 | 58.9 | 61.2 | -2.3 | -30.36 | -8.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 322-497 | 39.3 | 42.9 | -3.6 | -87.92 | -10.7 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 86-96 | 47.3 | 53.9 | -6.7 | -27.89 | -15.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 10-52 | 16.1 | 30.4 | -14.3 | -19.86 | -32.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 113-232 | 32.8 | 29.7 | 3.1 | -14.02 | -4.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 182-102 | 64.1 | 67.7 | -3.6 | -16.19 | -5.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 87-195 | 30.9 | 43.9 | -13.1 | -38.61 | -13.7 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.1 pts from its base (43.9%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 340-136 | 71.4 | 67.8 | 3.7 | -30.4 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 181-223 | 44.8 | 45.8 | -1.0 | -34.7 | -8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 86-227 | 27.5 | 30.4 | -2.9 | -47.12 | -15.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 84-226 | 27.1 | 30.4 | -3.3 | -48.31 | -15.6 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 85-203 | 29.5 | 43.0 | -13.5 | -44.34 | -15.4 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.5 pts from its base (43.0%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 173-224 | 43.6 | 45.0 | -1.4 | -36.73 | -9.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 56-141 | 28.4 | 29.5 | -1.1 | -14.14 | -7.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 57-142 | 28.6 | 29.5 | -0.9 | -15.54 | -7.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 57-49 | 53.8 | 53.6 | 0.2 | +19.83 | 18.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-34 | 30.6 | 31.6 | -1.0 | +10.63 | 21.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-40 | 16.7 | 30.8 | -14.2 | -11.16 | -23.2 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 157-144 | 52.2 | 49.1 | 3.1 | +10.77 | 3.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 44-87 | 33.6 | 31.0 | 2.6 | -4.28 | -3.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 74-167 | 30.7 | 31.0 | -0.3 | -19.23 | -8.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 81-110 | 42.4 | 42.4 | -0.0 | +11.27 | 5.9 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 61-123 | 33.2 | 30.7 | 2.5 | +16.35 | 8.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 72-159 | 31.2 | 31.1 | 0.1 | -14.35 | -6.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 47-86 | 35.3 | 30.7 | 4.7 | +16.82 | 12.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 54-80 | 40.3 | 30.0 | 10.3 | +20.78 | 15.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 38-67 | 36.2 | 31.5 | 4.7 | +8.45 | 8.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 79-116 | 40.5 | 41.7 | -1.2 | +4.7 | 2.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 30-73 | 29.1 | 29.9 | -0.8 | -8.53 | -8.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 44-87 | 33.6 | 31.0 | 2.6 | -4.28 | -3.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 62-130 | 32.3 | 30.6 | 1.7 | +10.75 | 5.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 52-136 | 27.7 | 29.5 | -1.9 | -15.38 | -8.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 74-167 | 30.7 | 31.0 | -0.3 | -19.23 | -8.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 18-90 | 16.7 | 30.6 | -14.0 | -25.85 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 19-53 | 26.4 | 34.3 | -7.9 | +2.45 | 3.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 29-60 | 32.6 | 31.9 | 0.7 | -8.63 | -9.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 35-76 | 31.5 | 31.0 | 0.6 | -8.41 | -7.6 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 4-19 | 17.4 | 29.1 | -11.7 | -6.3 | -27.4 |  |  | keep collecting (23/30) |
| money_moving+pin_value | moneyline | 14-39 | 26.4 | 33.8 | -7.4 | +9.77 | 18.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 11-13 | 45.8 | 43.0 | 2.8 | +7.95 | 33.1 |  |  | keep collecting (24/30) |
| pin_rlm+pin_value | moneyline | 6-12 | 33.3 | 29.1 | 4.2 | +11.45 | 63.6 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | moneyline | 14-43 | 24.6 | 35.0 | -10.4 | +5.77 | 10.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 49-103 | 32.2 | 32.4 | -0.2 | -29.08 | -19.1 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 25-30 | 45.5 | 35.2 | 10.3 | +12.9 | 23.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 41-90 | 31.3 | 31.6 | -0.3 | -24.17 | -18.5 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 113-68 | 62.4 | 65.8 | -3.4 | -8.87 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 15-15 | 50.0 | 36.1 | 13.9 | +4.07 | 13.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 18-23 | 43.9 | 38.3 | 5.6 | -0.47 | -1.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 34-81 | 29.6 | 30.2 | -0.6 | -25.85 | -22.5 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 10-8 | 55.6 | 66.3 | -10.7 | -2.61 | -14.5 |  |  | keep collecting (18/30) |
| follow_move+pin_value | moneyline | 6-10 | 37.5 | 42.2 | -4.7 | +5.52 | 34.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 3-7 | 30.0 | 29.1 | 0.9 | +6.5 | 65.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 2-3 | 40.0 | 29.1 | 10.9 | -0.1 | -2.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 47-33 | 58.8 | 48.1 | 10.7 | +7.1 | 8.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 60-58 | 50.8 | 48.4 | 2.4 | -6.81 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 37-42 | 46.8 | 49.1 | -2.2 | -10.29 | -13.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 5-5 | 50.0 | 50.8 | -0.8 | -0.7 | -7.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | spread | 88-70 | 55.7 | 48.7 | 7.0 | +5.18 | 3.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 7-5 | 58.3 | 50.6 | 7.7 | +0.92 | 7.7 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | spread | 59-58 | 50.4 | 48.7 | 1.8 | -7.71 | -6.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 226-221 | 50.6 | 49.2 | 1.3 | -16.62 | -3.7 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 199-218 | 47.7 | 50.1 | -2.4 | -36.89 | -8.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 26-25 | 51.0 | 50.7 | 0.3 | -1.21 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 90-73 | 55.2 | 48.9 | 6.3 | +5.35 | 3.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 60-57 | 51.3 | 50.4 | 0.9 | -2.66 | -2.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 227-220 | 50.8 | 49.3 | 1.5 | -14.49 | -3.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 172-180 | 48.9 | 49.8 | -0.9 | -24.74 | -7.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 33-32 | 50.8 | 51.2 | -0.5 | -1.91 | -2.9 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 124-127 | 49.4 | 48.9 | 0.5 | -19.89 | -7.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 58-56 | 50.9 | 50.3 | 0.5 | -3.59 | -3.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 477-463 | 50.7 | 49.3 | 1.4 | -33.26 | -3.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 35-32 | 52.2 | 51.3 | 0.9 | -0.08 | -0.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 122-119 | 50.6 | 49.9 | 0.7 | -12.05 | -5.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 33-33 | 50.0 | 50.6 | -0.6 | -3.04 | -4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 175-180 | 49.3 | 49.8 | -0.5 | -22.0 | -6.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 12-13 | 48.0 | 51.7 | -3.7 | -2.37 | -9.5 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_ratio | spread | 26-25 | 51.0 | 50.7 | 0.3 | -1.21 | -2.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 35-32 | 52.2 | 51.3 | 0.9 | -0.08 | -0.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 11-9 | 55.0 | 49.6 | 5.4 | +0.52 | 2.6 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 124-127 | 49.4 | 49.0 | 0.4 | -19.95 | -7.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 60-57 | 51.3 | 50.4 | 0.9 | -2.66 | -2.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 213-211 | 50.2 | 48.7 | 1.5 | -18.59 | -4.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 32-34 | 48.5 | 49.9 | -1.4 | -5.32 | -8.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 371-358 | 50.9 | 48.8 | 2.1 | -24.41 | -3.3 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 73-64 | 53.3 | 48.0 | 5.3 | -1.61 | -1.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 370-359 | 50.8 | 48.8 | 2.0 | -26.33 | -3.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 155-168 | 48.0 | 49.4 | -1.4 | -28.72 | -8.9 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 133-129 | 50.8 | 48.4 | 2.3 | -14.41 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 17-17 | 50.0 | 51.1 | -1.1 | -2.46 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 55-64 | 46.2 | 50.7 | -4.5 | -14.24 | -12.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 54-52 | 50.9 | 49.9 | 1.1 | -3.34 | -3.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 94-102 | 48.0 | 50.6 | -2.7 | -17.06 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 43-34 | 55.8 | 50.9 | 4.9 | +3.68 | 4.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 93-100 | 48.2 | 50.6 | -2.4 | -16.04 | -8.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 84-80 | 51.2 | 51.6 | -0.4 | -1.98 | -1.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 20-8 | 71.4 | 51.6 | 19.8 | +10.25 | 36.6 |  |  | keep collecting (28/30) |
| rlm_quiet+sharp_gap | spread | 35-22 | 61.4 | 51.8 | 9.6 | +10.08 | 17.7 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 16-17 | 48.5 | 50.3 | -1.9 | -2.61 | -7.9 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 49-61 | 44.5 | 51.5 | -6.9 | -16.33 | -14.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 23-32 | 41.8 | 50.2 | -8.4 | -11.47 | -20.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.8 | 46.2 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 20-22 | 47.6 | 51.5 | -3.8 | -3.9 | -9.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 23-24 | 48.9 | 51.9 | -2.9 | -2.71 | -5.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 34-22 | 60.7 | 51.8 | 8.9 | +9.13 | 16.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 47-47 | 50.0 | 52.0 | -2.0 | -3.28 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 10-3 | 76.9 | 52.1 | 24.9 | +6.27 | 48.2 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_quiet | spread | 5-3 | 62.5 | 51.9 | 10.6 | +1.33 | 16.6 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | spread | 10-9 | 52.6 | 50.6 | 2.0 | -0.19 | -1.0 |  |  | keep collecting (19/30) |
| follow_move+money_delta | total | 141-132 | 51.6 | 49.8 | 1.9 | -2.82 | -1.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 309-309 | 50.0 | 50.1 | -0.1 | -28.36 | -4.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 303-301 | 50.2 | 50.0 | 0.1 | -25.64 | -4.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 501-519 | 49.1 | 49.9 | -0.8 | -62.11 | -6.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 83-77 | 51.9 | 50.3 | 1.6 | -3.45 | -2.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 45-32 | 58.4 | 50.1 | 8.3 | +8.09 | 10.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 94-82 | 53.4 | 50.1 | 3.3 | +1.65 | 0.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 323-342 | 48.6 | 49.9 | -1.3 | -47.19 | -7.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 331-342 | 49.2 | 49.9 | -0.7 | -39.89 | -5.9 |  |  | DROP: below break-even |
| money_level+pin_move | total | 169-157 | 51.8 | 50.0 | 1.8 | -3.39 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | total | 140-126 | 52.6 | 50.2 | 2.5 | -0.8 | -0.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 122-123 | 49.8 | 50.0 | -0.2 | -12.97 | -5.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 181-209 | 46.4 | 49.8 | -3.4 | -42.3 | -10.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 212-216 | 49.5 | 49.9 | -0.4 | -22.51 | -5.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 116-136 | 46.0 | 49.8 | -3.7 | -29.47 | -11.7 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 173-157 | 52.4 | 49.8 | 2.6 | +1.39 | 0.4 |  |  | no edge shown yet |
| follow_move+money_level | total | 240-232 | 50.8 | 50.1 | 0.8 | -13.91 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_value | total | 111-107 | 50.9 | 50.0 | 0.9 | -6.91 | -3.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 120-123 | 49.4 | 50.0 | -0.6 | -14.94 | -6.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 121-125 | 49.2 | 50.0 | -0.8 | -15.99 | -6.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 74-69 | 51.7 | 50.1 | 1.6 | -3.08 | -2.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 76-69 | 52.4 | 50.1 | 2.3 | -1.3 | -0.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 61-47 | 56.5 | 50.1 | 6.4 | +7.27 | 6.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 26-16 | 61.9 | 50.0 | 12.0 | +7.06 | 16.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 19-15 | 55.9 | 49.9 | 6.0 | +2.13 | 6.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 53-65 | 44.9 | 49.7 | -4.8 | -16.27 | -13.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 173-154 | 52.9 | 49.8 | 3.1 | +4.39 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 110-132 | 45.5 | 49.8 | -4.3 | -30.92 | -12.8 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 77-69 | 52.7 | 49.8 | 2.9 | +1.32 | 0.9 |  |  | no edge shown yet |
| money_delta+pin_move | total | 98-90 | 52.1 | 49.8 | 2.4 | -0.26 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 213-218 | 49.4 | 49.9 | -0.5 | -23.55 | -5.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 238-251 | 48.7 | 49.9 | -1.2 | -33.4 | -6.8 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 38-50 | 43.2 | 49.8 | -6.6 | -15.25 | -17.3 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.51 | 6.0 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | total | 25-13 | 65.8 | 50.0 | 15.8 | +9.3 | 24.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 107-95 | 53.0 | 49.8 | 3.2 | +3.35 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 197-179 | 52.4 | 49.8 | 2.6 | +1.58 | 0.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 47-35 | 57.3 | 49.8 | 7.5 | +8.18 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 78-60 | 56.5 | 49.9 | 6.7 | +11.21 | 8.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 119-102 | 53.8 | 49.8 | 4.1 | +7.07 | 3.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 191-174 | 52.3 | 49.8 | 2.5 | +1.09 | 0.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 122-106 | 53.5 | 49.8 | 3.7 | +5.81 | 2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 115-97 | 54.2 | 49.8 | 4.5 | +8.51 | 4.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 41-36 | 53.2 | 49.8 | 3.4 | +1.15 | 1.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 107-95 | 53.0 | 49.8 | 3.2 | +3.35 | 1.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 122-106 | 53.5 | 49.8 | 3.7 | +5.81 | 2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 44-38 | 53.7 | 49.8 | 3.8 | +1.85 | 2.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 197-179 | 52.4 | 49.8 | 2.6 | +1.58 | 0.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 69-54 | 56.1 | 49.7 | 6.4 | +9.37 | 7.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 111-86 | 56.3 | 49.8 | 6.6 | +15.73 | 8.0 |  |  | no edge shown yet |
| money_delta+pin_value | total | 53-39 | 57.6 | 49.8 | 7.8 | +8.89 | 9.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 83-104 | 44.4 | 49.8 | -5.4 | -27.63 | -14.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 49-58 | 45.8 | 49.7 | -4.0 | -13.03 | -12.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 92-109 | 45.8 | 49.7 | -4.0 | -24.38 | -12.1 |  |  | DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 222-319 | 41.0 | -1.3 | -6.2 |  |
| rlm_quiet | close | 3k+ bets | 103-133 | 43.6 | 1.0 | -7.4 |  |
| rlm_quiet | close | <1k bets | 53-69 | 43.4 | 1.1 | -5.7 |  |
| rlm_quiet | close | pin $1-2k | 109-164 | 39.9 | -4.0 | -10.2 |  |
| rlm_quiet | close | pin $2k+ | 115-137 | 45.6 | 7.0 | 3.4 |  |
| rlm_quiet | close | pin limit <$1k | 65-64 | 50.4 | 0.9 | -3.2 |  |
| pin_move | close | 1-3k bets | 501-487 | 50.7 | 1.2 | -0.2 |  |
| pin_move | close | 3k+ bets | 201-227 | 47.0 | -3.1 | -10.3 |  |
| pin_move | close | <1k bets | 118-110 | 51.8 | 1.5 | 1.8 |  |
| pin_move | close | pin $1-2k | 375-375 | 50.0 | 0.1 | -0.7 |  |
| pin_move | close | pin $2k+ | 310-320 | 49.2 | -0.4 | -5.5 |  |
| pin_move | close | pin limit <$1k | 135-132 | 50.6 | 0.9 | -1.7 |  |
| money_delta | close | 1-3k bets | 287-364 | 44.1 | -0.5 | -7.0 |  |
| money_delta | close | 3k+ bets | 131-158 | 45.3 | 1.3 | -0.7 |  |
| money_delta | close | <1k bets | 57-94 | 37.7 | -5.3 | -21.2 |  |
| money_delta | close | pin $1-2k | 176-174 | 50.3 | 4.1 | 3.8 |  |
| money_delta | close | pin $2k+ | 127-168 | 43.1 | 1.6 | -8.0 |  |
| money_delta | close | pin limit <$1k | 67-78 | 46.2 | -3.2 | -8.4 |  |
| pin_rlm | close | 1-3k bets | 131-158 | 45.3 | 3.1 | 7.4 |  |
| pin_rlm | close | 3k+ bets | 54-75 | 41.9 | -0.9 | -12.0 |  |
| pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 15.3 |  |
| pin_rlm | close | pin $1-2k | 97-109 | 47.1 | 2.9 | 10.1 |  |
| pin_rlm | close | pin $2k+ | 66-111 | 37.3 | 0.8 | -9.3 |  |
| pin_rlm | close | pin limit <$1k | 56-48 | 53.8 | 4.8 | 11.7 |  |
| follow_move | close | 1-3k bets | 831-788 | 51.3 | 0.9 | -4.8 |  |
| follow_move | close | 3k+ bets | 322-310 | 50.9 | 0.4 | -5.8 |  |
| follow_move | close | <1k bets | 212-188 | 53.0 | 1.7 | -6.1 |  |
| follow_move | close | pin $1-2k | 423-463 | 47.7 | -2.5 | -9.0 |  |
| follow_move | close | pin $2k+ | 383-339 | 53.0 | 2.3 | -2.3 |  |
| follow_move | close | pin limit <$1k | 169-161 | 51.2 | 1.3 | -2.4 |  |
| rlm_ratio | close | 1-3k bets | 201-263 | 43.3 | -0.4 | -5.4 |  |
| rlm_ratio | close | 3k+ bets | 80-89 | 47.3 | 3.5 | -0.4 |  |
| rlm_ratio | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| rlm_ratio | close | pin $1-2k | 121-128 | 48.6 | 3.1 | 5.1 |  |
| rlm_ratio | close | pin $2k+ | 65-96 | 40.4 | 2.4 | -11.2 |  |
| rlm_ratio | close | pin limit <$1k | 67-60 | 52.8 | 3.4 | 1.6 |  |
| money_level | close | 1-3k bets | 1054-770 | 57.8 | 2.7 | -2.4 |  |
| money_level | close | 3k+ bets | 398-344 | 53.6 | -1.1 | -6.8 |  |
| money_level | close | <1k bets | 254-184 | 58.0 | 2.5 | -5.9 |  |
| money_level | close | pin $1-2k | 511-453 | 53.0 | -0.6 | -6.1 |  |
| money_level | close | pin $2k+ | 465-375 | 55.4 | -1.4 | -8.2 |  |
| money_level | close | pin limit <$1k | 192-181 | 51.5 | 1.2 | -2.3 |  |
| sharp_gap | close | 1-3k bets | 804-942 | 46.0 | -1.5 | -8.4 |  |
| sharp_gap | close | 3k+ bets | 339-380 | 47.1 | -0.5 | -3.5 |  |
| sharp_gap | close | <1k bets | 201-213 | 48.6 | 0.6 | -7.8 |  |
| sharp_gap | close | pin $1-2k | 444-483 | 47.9 | -0.6 | -4.4 |  |
| sharp_gap | close | pin $2k+ | 372-437 | 46.0 | -0.6 | -6.2 |  |
| sharp_gap | close | pin limit <$1k | 173-184 | 48.5 | -1.1 | -4.7 |  |
| money_moving | close | 1-3k bets | 818-935 | 46.7 | -1.2 | -7.9 |  |
| money_moving | close | 3k+ bets | 342-379 | 47.4 | -0.6 | -4.0 |  |
| money_moving | close | <1k bets | 198-212 | 48.3 | 0.6 | -7.0 |  |
| money_moving | close | pin $1-2k | 444-485 | 47.8 | -0.9 | -4.7 |  |
| money_moving | close | pin $2k+ | 378-431 | 46.7 | 0.1 | -5.3 |  |
| money_moving | close | pin limit <$1k | 173-190 | 47.7 | -1.9 | -6.3 |  |
| pin_value | close | 1-3k bets | 368-349 | 51.3 | 2.7 | 3.3 |  |
| pin_value | close | 3k+ bets | 123-149 | 45.2 | -3.8 | -12.4 |  |
| pin_value | close | <1k bets | 88-78 | 53.0 | 5.2 | 6.2 |  |
| pin_value | close | pin $1-2k | 267-287 | 48.2 | -0.6 | -4.2 |  |
| pin_value | close | pin $2k+ | 172-184 | 48.3 | 1.0 | -0.4 |  |
| pin_value | close | pin limit <$1k | 142-106 | 57.3 | 7.4 | 10.4 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.2 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.2 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 327-358 | 47.7 | -2.0 | -7.4 |  |
| consensus_gap | close | 3k+ bets | 130-144 | 47.4 | -3.2 | -1.9 |  |
| consensus_gap | close | <1k bets | 72-100 | 41.9 | -4.7 | -20.2 |  |
| consensus_gap | close | pin $1-2k | 162-162 | 50.0 | -0.3 | 0.5 |  |
| consensus_gap | close | pin $2k+ | 165-155 | 51.6 | -0.9 | -0.4 |  |
| consensus_gap | close | pin limit <$1k | 64-57 | 52.9 | 3.0 | 2.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 124-107 | 53.7 | 2.3 | 0.2 |  |
| consensus_gap+money_level | close | 1-3k bets | 217-138 | 61.1 | 2.6 | 1.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 139-189 | 42.4 | -4.3 | -8.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 87-68 | 56.1 | 5.3 | 15.4 |  |
| consensus_gap+pin_value | close | 1-3k bets | 127-131 | 49.2 | 2.4 | 0.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 137-194 | 41.4 | -4.7 | -9.9 |  |
| follow_move+money_level | close | 1-3k bets | 502-358 | 58.4 | 2.9 | -3.0 |  |
| follow_move+money_moving | close | 1-3k bets | 456-497 | 47.8 | -0.7 | -6.8 |  |
| follow_move+pin_move | close | 1-3k bets | 355-370 | 49.0 | -0.5 | -5.4 |  |
| follow_move+pin_value | close | 1-3k bets | 123-112 | 52.3 | 3.2 | 3.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 457-498 | 47.9 | -0.6 | -6.3 |  |
| money_level+money_moving | close | 1-3k bets | 574-503 | 53.3 | 1.2 | -3.4 |  |
| money_level+pin_move | close | 1-3k bets | 281-231 | 54.9 | 2.1 | -0.3 |  |
| money_level+pin_value | close | 1-3k bets | 183-152 | 54.6 | 4.9 | 2.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 555-497 | 52.8 | 0.9 | -3.7 |  |
| money_moving+pin_move | close | 1-3k bets | 291-298 | 49.4 | 1.0 | -0.5 |  |
| money_moving+pin_value | close | 1-3k bets | 161-175 | 47.9 | 0.0 | -4.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 776-900 | 46.3 | -1.3 | -7.6 |  |
| pin_move+pin_value | close | 1-3k bets | 156-146 | 51.7 | 1.9 | 0.2 |  |
| pin_move+sharp_gap | close | 1-3k bets | 295-304 | 49.2 | 1.0 | -0.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 162-181 | 47.2 | -0.6 | -5.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 222-319 | 41.0 | -1.3 | -6.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 115-195 | 37.1 | -4.6 | -11.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-71 | 33.0 | -5.9 | -16.8 |  |
| follow_move+money_delta | close | 1-3k bets | 149-183 | 44.9 | -0.7 | -9.3 |  |
| money_delta+money_level | close | 1-3k bets | 100-94 | 51.5 | 3.7 | 5.3 |  |
| money_delta+money_moving | close | 1-3k bets | 212-292 | 42.1 | -1.0 | -8.5 |  |
| money_delta+pin_value | close | 1-3k bets | 60-56 | 51.7 | 3.8 | 2.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 211-289 | 42.2 | -0.9 | -8.2 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 106-119 | 47.1 | 0.7 | -1.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 24-31 | 43.6 | 4.4 | 21.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 51-40 | 56.0 | 8.4 | 8.5 |  |
| pin_move+pin_rlm | close | 1-3k bets | 121-131 | 48.0 | 4.2 | 7.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 36-35 | 50.7 | 3.9 | 17.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 131-158 | 45.3 | 3.1 | 7.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 74-87 | 46.0 | 3.5 | 4.2 |  |
| money_moving+pin_rlm | close | 1-3k bets | 126-150 | 45.7 | 3.3 | 8.9 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 30-39 | 43.5 | 2.5 | 7.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 201-263 | 43.3 | -0.4 | -5.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 106-136 | 43.8 | -0.1 | -9.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 84-77 | 52.2 | 3.8 | 0.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 194-252 | 43.5 | -0.3 | -4.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 107-116 | 48.0 | 3.4 | 2.2 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 35-32 | 52.2 | 4.1 | 0.6 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 201-263 | 43.3 | -0.4 | -5.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 20-43 | 31.7 | -5.8 | -10.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 100-127 | 44.1 | 0.9 | -5.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 109-191 | 36.3 | -5.2 | -12.9 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 103-142 | 42.0 | -1.7 | -7.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 47-86 | 35.3 | -4.6 | -15.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 100-127 | 44.1 | 0.9 | -5.3 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 92-168 | 35.4 | -4.9 | -12.3 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 64-106 | 37.6 | -4.9 | -19.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 26-36 | 41.9 | -5.0 | -2.7 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 50-47 | 51.5 | -0.2 | -4.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 54-84 | 39.1 | -8.4 | -1.7 |  |
| consensus_gap+pin_move | close | 3k+ bets | 41-38 | 51.9 | -0.2 | -1.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 7-12 | 36.8 | -6.3 | -9.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 49-49 | 50.0 | 2.3 | 0.4 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 7-12 | 36.8 | -4.8 | -9.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 54-85 | 38.8 | -8.3 | -0.5 |  |
| follow_move+money_moving | close | 3k+ bets | 170-187 | 47.6 | -0.9 | -7.9 |  |
| follow_move+pin_move | close | 3k+ bets | 158-168 | 48.5 | -1.6 | -7.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 49-56 | 46.7 | 3.0 | -0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 53-57 | 48.2 | -1.5 | -9.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 80-89 | 47.3 | 3.5 | -0.4 |  |
| follow_move+sharp_gap | close | 3k+ bets | 169-186 | 47.6 | -0.4 | -6.5 |  |
| money_moving+pin_move | close | 3k+ bets | 109-140 | 43.8 | -4.7 | -14.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 53-72 | 42.4 | -0.3 | -10.8 |  |
| money_moving+pin_value | close | 3k+ bets | 65-83 | 43.9 | -4.7 | -12.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 77-86 | 47.2 | 3.4 | -0.8 |  |
| money_moving+sharp_gap | close | 3k+ bets | 330-367 | 47.3 | -0.4 | -3.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 51-64 | 44.3 | -0.1 | -7.1 |  |
| pin_move+pin_value | close | 3k+ bets | 58-72 | 44.6 | -5.0 | -15.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 51-56 | 47.7 | 2.4 | -0.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 107-141 | 43.1 | -5.0 | -14.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 14-21 | 40.0 | -8.5 | -24.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 49-56 | 46.7 | 3.0 | -0.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 54-75 | 41.9 | -0.9 | -12.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 15-15 | 50.0 | -0.3 | -5.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 65-84 | 43.6 | -5.2 | -13.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 80-89 | 47.3 | 3.5 | -0.4 |  |
| follow_move+money_delta | close | 3k+ bets | 65-77 | 45.8 | 1.2 | -5.6 |  |
| money_level+money_moving | close | 3k+ bets | 212-205 | 50.8 | -1.3 | -5.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 206-202 | 50.5 | -1.4 | -5.4 |  |
| follow_move+money_level | close | 3k+ bets | 170-137 | 55.4 | -0.5 | -7.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 26-19 | 57.8 | 9.8 | 18.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 79-72 | 52.3 | -5.7 | -11.4 |  |
| money_level+pin_move | close | 3k+ bets | 92-102 | 47.4 | -6.9 | -15.3 |  |
| money_level+pin_value | close | 3k+ bets | 64-78 | 45.1 | -5.4 | -16.1 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 13-20 | 39.4 | -1.2 | -10.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 103-133 | 43.6 | 1.0 | -7.4 |  |
| money_delta+money_moving | close | 3k+ bets | 100-121 | 45.2 | 2.2 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 44-60 | 42.3 | 0.9 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 58-76 | 43.3 | 0.7 | -8.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 55-75 | 42.3 | -0.3 | -10.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-28 | 39.1 | -1.6 | 17.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 30-44 | 40.5 | -1.0 | -13.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 98-118 | 45.4 | 2.5 | 2.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 57-69 | 45.2 | 1.6 | -4.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 25-38 | 39.7 | -1.8 | -14.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 16-23 | 41.0 | -8.4 | -22.0 |  |
| money_delta+money_level | close | 3k+ bets | 41-33 | 55.4 | 8.4 | 12.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 16-14 | 53.3 | 6.7 | 14.2 |  |
| money_delta+pin_value | close | 3k+ bets | 29-26 | 52.7 | 4.5 | -0.3 |  |
| money_delta+pin_move | close | 3k+ bets | 53-64 | 45.3 | -0.9 | -9.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 35-40 | 46.7 | 3.4 | -3.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 45-41 | 52.3 | 9.0 | 10.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.2 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 131-110 | 54.4 | 2.0 | -6.4 |  |
| money_level+sharp_gap | close | <1k bets | 135-111 | 54.9 | 2.1 | -6.4 |  |
| money_moving+sharp_gap | close | <1k bets | 194-208 | 48.3 | 0.6 | -7.3 |  |
| consensus_gap+money_level | close | <1k bets | 42-33 | 56.0 | -1.4 | -14.4 |  |
| consensus_gap+money_moving | close | <1k bets | 28-49 | 36.4 | -7.9 | -23.8 |  |
| consensus_gap+pin_move | close | <1k bets | 11-17 | 39.3 | -11.5 | -18.0 |  |
| consensus_gap+pin_value | close | <1k bets | 24-25 | 49.0 | 4.5 | 11.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 29-51 | 36.2 | -7.9 | -24.9 |  |
| money_level+pin_move | close | <1k bets | 64-57 | 52.9 | -0.4 | -5.5 |  |
| money_level+pin_value | close | <1k bets | 36-32 | 52.9 | 3.4 | -1.0 |  |
| money_moving+pin_move | close | <1k bets | 65-65 | 50.0 | 2.1 | 5.0 |  |
| money_moving+pin_value | close | <1k bets | 32-30 | 51.6 | 5.1 | 13.0 |  |
| pin_move+pin_value | close | <1k bets | 41-36 | 53.2 | 4.3 | 5.3 |  |
| pin_move+sharp_gap | close | <1k bets | 65-66 | 49.6 | 1.4 | 1.8 |  |
| pin_value+sharp_gap | close | <1k bets | 32-29 | 52.5 | 5.7 | 14.8 |  |
| follow_move+money_delta | close | <1k bets | 31-39 | 44.3 | 0.3 | -10.3 |  |
| follow_move+money_moving | close | <1k bets | 104-99 | 51.2 | 2.6 | -1.2 |  |
| follow_move+pin_move | close | <1k bets | 81-72 | 52.9 | 2.4 | 3.7 |  |
| follow_move+sharp_gap | close | <1k bets | 105-99 | 51.5 | 2.3 | -2.7 |  |
| money_delta+money_moving | close | <1k bets | 41-73 | 36.0 | -5.0 | -22.3 |  |
| money_delta+pin_move | close | <1k bets | 17-28 | 37.8 | -7.0 | -23.9 |  |
| money_delta+sharp_gap | close | <1k bets | 41-73 | 36.0 | -5.0 | -22.3 |  |
| follow_move+rlm_quiet | close | <1k bets | 53-69 | 43.4 | 1.1 | -5.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 16-20 | 44.4 | 3.7 | -5.7 |  |
| money_delta+rlm_ratio | close | <1k bets | 24-31 | 43.6 | 1.0 | -10.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-29 | 55.4 | 13.1 | 25.7 |  |
| money_moving+rlm_ratio | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 28-25 | 52.8 | 11.3 | 20.4 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-29 | 54.7 | 11.8 | 20.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| follow_move+money_level | close | <1k bets | 121-81 | 59.9 | 2.9 | -5.8 |  |
| consensus_gap+money_delta | close | <1k bets | 8-24 | 25.0 | -10.9 | -35.2 |  |
| consensus_gap+pin_rlm | close | <1k bets | 3-7 | 30.0 | -3.3 | 12.2 |  |
| money_delta+pin_rlm | close | <1k bets | 15-25 | 37.5 | -3.2 | -17.6 |  |
| money_moving+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 15.3 |  |
| pin_rlm+sharp_gap | close | <1k bets | 34-35 | 49.3 | 6.6 | 15.3 |  |
| money_delta+pin_value | close | <1k bets | 11-10 | 52.4 | 6.3 | 16.3 |  |
| consensus_gap+follow_move | close | <1k bets | 20-22 | 47.6 | -4.5 | -23.3 |  |
| follow_move+pin_rlm | close | <1k bets | 28-24 | 53.8 | 9.4 | 20.6 |  |
| follow_move+pin_value | close | <1k bets | 31-20 | 60.8 | 11.9 | 15.4 |  |
| pin_move+pin_rlm | close | <1k bets | 32-29 | 52.5 | 8.0 | 20.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 24-20 | 54.5 | 9.2 | 29.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 28-25 | 52.8 | 7.2 | 17.5 |  |
| pin_rlm+pin_value | close | <1k bets | 9-5 | 64.3 | 19.3 | 47.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 20.1 | 52.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 28-24 | 53.8 | 9.4 | 20.6 |  |
| pin_value+rlm_quiet | close | <1k bets | 9-7 | 56.2 | 6.7 | 8.1 |  |
| pin_value+rlm_ratio | close | <1k bets | 7-3 | 70.0 | 21.0 | 33.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -7.0 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-24 | 38.5 | -6.1 | -23.1 |  |
| money_level+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 0.1 | -10.3 |  |
| money_level+pin_rlm | close | <1k bets | 11-13 | 45.8 | 0.5 | -9.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-7 | 12.5 | -23.9 | -76.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 61-59 | 50.8 | -1.3 | -4.7 |  |
| consensus_gap+money_moving | close | pin $1-2k | 71-86 | 45.2 | -3.3 | -4.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 63-58 | 52.1 | 0.3 | 8.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 16-19 | 45.7 | 4.2 | 29.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 92-94 | 49.5 | 2.5 | -0.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 18-16 | 52.9 | 8.2 | 14.1 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 69-84 | 45.1 | -2.7 | -3.6 |  |
| follow_move+money_moving | close | pin $1-2k | 251-287 | 46.7 | -2.3 | -6.9 |  |
| follow_move+pin_move | close | pin $1-2k | 261-292 | 47.2 | -2.6 | -6.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 82-89 | 48.0 | 2.5 | 7.3 |  |
| follow_move+pin_value | close | pin $1-2k | 93-106 | 46.7 | -2.7 | -11.7 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 121-128 | 48.6 | 3.1 | 5.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 255-286 | 47.1 | -1.8 | -6.3 |  |
| money_moving+pin_move | close | pin $1-2k | 223-238 | 48.4 | -0.7 | -0.6 |  |
| money_moving+pin_rlm | close | pin $1-2k | 94-102 | 48.0 | 3.4 | 12.5 |  |
| money_moving+pin_value | close | pin $1-2k | 110-139 | 44.2 | -4.0 | -13.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 119-121 | 49.6 | 3.7 | 7.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 428-466 | 47.9 | -0.6 | -4.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 94-99 | 48.7 | 3.5 | 12.3 |  |
| pin_move+pin_value | close | pin $1-2k | 110-136 | 44.7 | -5.2 | -14.3 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 91-91 | 50.0 | 3.7 | 9.9 |  |
| pin_move+sharp_gap | close | pin $1-2k | 225-243 | 48.1 | -0.6 | -1.4 |  |
| pin_rlm+pin_value | close | pin $1-2k | 22-33 | 40.0 | -8.4 | -17.9 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 82-89 | 48.0 | 2.5 | 7.3 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 97-109 | 47.1 | 2.9 | 10.1 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 26-29 | 47.3 | -1.8 | -9.8 |  |
| pin_value+sharp_gap | close | pin $1-2k | 110-136 | 44.7 | -3.4 | -12.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 121-128 | 48.6 | 3.1 | 5.1 |  |
| follow_move+money_level | close | pin $1-2k | 255-236 | 51.9 | -1.9 | -8.7 |  |
| money_level+rlm_ratio | close | pin $1-2k | 54-44 | 55.1 | 7.1 | 7.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 299-292 | 50.6 | -0.8 | -6.5 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 7-16 | 30.4 | -11.7 | -23.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 109-164 | 39.9 | -4.0 | -10.2 |  |
| money_level+money_moving | close | pin $1-2k | 302-295 | 50.6 | -1.0 | -6.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 98-78 | 55.7 | -0.9 | -4.0 |  |
| money_level+pin_value | close | pin $1-2k | 128-122 | 51.2 | 1.3 | -4.7 |  |
| money_level+pin_move | close | pin $1-2k | 205-191 | 51.8 | -0.7 | -5.6 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 63-85 | 42.6 | -1.4 | 1.7 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 75-100 | 42.9 | -2.5 | -0.6 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 37-56 | 39.8 | -4.0 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 50-72 | 41.0 | -2.2 | 1.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 64-86 | 42.7 | -1.4 | 0.7 |  |
| money_level+pin_rlm | close | pin $1-2k | 37-32 | 53.6 | 7.0 | 5.5 |  |
| follow_move+money_delta | close | pin $1-2k | 94-97 | 49.2 | 2.9 | -0.6 |  |
| money_delta+money_moving | close | pin $1-2k | 123-135 | 47.7 | 3.1 | 1.5 |  |
| money_delta+pin_move | close | pin $1-2k | 89-89 | 50.0 | 2.8 | 3.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 58-63 | 47.9 | 4.0 | 5.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 69-68 | 50.4 | 5.0 | 3.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 123-133 | 48.0 | 3.4 | 2.2 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.2 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 58-50 | 53.7 | 5.4 | 4.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 23-28 | 45.1 | 3.2 | 8.5 |  |
| money_delta+pin_value | close | pin $1-2k | 50-51 | 49.5 | 1.2 | -2.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 36-53 | 40.4 | -3.4 | -13.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 19-41 | 31.7 | -17.4 | -38.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 56-43 | 56.6 | 2.7 | -4.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 13-30 | 30.2 | -6.3 | -38.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 111-78 | 58.7 | -3.2 | -8.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 61-91 | 40.1 | -7.2 | -7.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 55-50 | 52.4 | 1.0 | -1.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 61-67 | 47.7 | 3.0 | 6.0 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-18 | 21.7 | -14.2 | -52.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 62-95 | 39.5 | -8.0 | -7.9 |  |
| follow_move+money_delta | close | pin $2k+ | 51-70 | 42.1 | 1.2 | -11.6 |  |
| follow_move+money_level | close | pin $2k+ | 207-141 | 59.5 | 0.8 | -4.7 |  |
| follow_move+money_moving | close | pin $2k+ | 178-191 | 48.2 | 0.9 | -7.6 |  |
| follow_move+pin_move | close | pin $2k+ | 241-228 | 51.4 | 1.5 | -2.8 |  |
| follow_move+pin_value | close | pin $2k+ | 59-47 | 55.7 | 7.2 | 14.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 65-96 | 40.4 | 2.4 | -11.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 175-192 | 47.7 | 0.5 | -8.1 |  |
| money_delta+money_level | close | pin $2k+ | 37-30 | 55.2 | 10.8 | 13.6 |  |
| money_delta+money_moving | close | pin $2k+ | 95-132 | 41.9 | 2.4 | -7.9 |  |
| money_delta+pin_move | close | pin $2k+ | 50-78 | 39.1 | -3.6 | -20.1 |  |
| money_delta+pin_value | close | pin $2k+ | 28-29 | 49.1 | 3.2 | -6.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-49 | 40.2 | 2.3 | -12.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 93-131 | 41.5 | 2.1 | -8.6 |  |
| money_level+money_moving | close | pin $2k+ | 248-235 | 51.3 | -1.1 | -6.7 |  |
| money_level+pin_move | close | pin $2k+ | 155-132 | 54.0 | -1.9 | -6.6 |  |
| money_level+pin_value | close | pin $2k+ | 83-87 | 48.8 | -0.9 | -9.6 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-21 | 47.5 | 1.6 | -2.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 244-238 | 50.6 | -1.8 | -7.4 |  |
| money_moving+pin_move | close | pin $2k+ | 154-177 | 46.5 | -0.4 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 88-102 | 46.3 | -0.3 | -1.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 65-94 | 40.9 | 2.9 | -10.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 367-426 | 46.3 | -0.2 | -5.6 |  |
| pin_move+pin_value | close | pin $2k+ | 82-73 | 52.9 | 3.9 | 1.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 50-66 | 43.1 | 3.7 | -4.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 153-180 | 45.9 | -1.0 | -8.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-9 | 52.6 | 6.3 | 2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 88-106 | 45.4 | -1.5 | -3.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 65-96 | 40.4 | 2.4 | -11.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -8.0 | -17.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 9-19 | 32.1 | -0.8 | -30.3 |  |
| follow_move+pin_rlm | close | pin $2k+ | 50-78 | 39.1 | 2.0 | -12.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 115-137 | 45.6 | 7.0 | 3.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 66-109 | 37.7 | 1.2 | -8.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 54-76 | 41.5 | 5.0 | -7.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 55-77 | 41.7 | 3.2 | -6.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 78-94 | 45.3 | 5.0 | -0.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 32-58 | 35.6 | 1.6 | -17.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 50-78 | 39.1 | 2.0 | -12.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 66-111 | 37.3 | 0.8 | -9.3 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 40-65 | 38.1 | 4.1 | -12.5 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 53-77 | 40.8 | 4.1 | -9.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 36-62 | 36.7 | -0.2 | -14.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 17-16 | 51.5 | 7.0 | 8.5 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-18 | 41.9 | -0.5 | 12.4 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 32-43 | 42.7 | 4.9 | -9.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-11 | 54.2 | 10.7 | 44.9 |  |
| follow_move+money_delta | close | pin limit <$1k | 41-54 | 43.2 | -6.2 | -17.2 |  |
| money_level+money_moving | close | pin limit <$1k | 104-111 | 48.4 | -1.4 | -7.4 |  |
| money_level+sharp_gap | close | pin limit <$1k | 99-105 | 48.5 | -1.3 | -7.1 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 161-172 | 48.3 | -1.2 | -4.7 |  |
| consensus_gap+money_level | close | pin limit <$1k | 34-32 | 51.5 | 1.0 | -4.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 21-15 | 58.3 | 9.6 | 22.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 48-44 | 52.2 | 2.7 | 3.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 106-114 | 48.2 | -1.3 | -7.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 110-113 | 49.3 | -0.2 | -5.4 |  |
| money_level+pin_move | close | pin limit <$1k | 77-70 | 52.4 | 2.5 | -0.1 |  |
| money_level+pin_value | close | pin limit <$1k | 72-54 | 57.1 | 7.1 | 8.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 63-46 | 57.8 | 7.9 | 13.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 25-15 | 62.5 | 13.1 | 16.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 30-27 | 52.6 | 3.9 | 7.4 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 32-29 | 52.5 | 3.5 | 6.5 |  |
| follow_move+money_level | close | pin limit <$1k | 83-79 | 51.2 | 1.1 | -2.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 92-93 | 49.7 | 0.1 | -4.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 55-37 | 59.8 | 10.0 | 13.5 |  |
| money_moving+pin_move | close | pin limit <$1k | 88-91 | 49.2 | -0.3 | -3.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 60-48 | 55.6 | 6.0 | 9.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 89-91 | 49.4 | -0.0 | -3.0 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 61-53 | 53.5 | 3.9 | 5.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 65-64 | 50.4 | 0.9 | -3.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 42-43 | 49.4 | 0.0 | -5.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 57-64 | 47.1 | -2.2 | -6.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 11-8 | 57.9 | 10.3 | 33.0 |  |
| money_delta+money_level | close | pin limit <$1k | 26-30 | 46.4 | -3.3 | -11.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 22-12 | 64.7 | 15.4 | 35.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 56-62 | 47.5 | -1.8 | -5.4 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 37-44 | 45.7 | -3.5 | -7.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-4 | 66.7 | 20.2 | 63.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 30-27 | 52.6 | 3.9 | 8.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 53-46 | 53.5 | 4.6 | 11.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 55-48 | 53.4 | 4.2 | 6.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 24-10 | 70.6 | 21.4 | 47.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 56-48 | 53.8 | 4.8 | 11.7 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 19-14 | 57.6 | 7.8 | 10.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 15-22 | 40.5 | -8.3 | -22.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 31-37 | 45.6 | -3.7 | -12.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 45-40 | 52.9 | 3.6 | 1.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 67-60 | 52.8 | 3.4 | 1.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 33-36 | 47.8 | -1.4 | -8.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 36-42 | 46.2 | -3.2 | -11.3 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 62-57 | 52.1 | 2.8 | 0.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 45-40 | 52.9 | 3.6 | 1.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 20-20 | 50.0 | 1.2 | -3.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 45-40 | 52.9 | 3.6 | 1.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 35-34 | 50.7 | 1.5 | -2.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 67-60 | 52.8 | 3.4 | 1.6 |  |
| money_level+pin_rlm | close | pin limit <$1k | 24-19 | 55.8 | 6.0 | 7.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 27-23 | 54.0 | 4.6 | 4.7 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 21-12 | 63.6 | 13.8 | 21.9 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.3 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.1 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 57-65 | 46.7 | 9.7 | 24.7 | 0.68 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.6 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.5 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.2 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.1 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.2 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.3 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.9 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.5 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -43.0 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.8 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.1 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 708-632 | 52.8 | 2.1 | -3.4 | 0.18 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 61-61 | 50.0 | 0.3 | -5.6 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.4 | 46.1 | 0.63 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -11.0 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.5 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.7 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.4 | 59.7 | 0.33 |
| money_level | early | <1k bets | 223-157 | 58.7 | -0.0 | -7.7 | -0.31 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.7 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.4 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.8 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 6.9 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.5 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 181-168 | 51.9 | 2.8 | 3.4 | 0.29 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.8 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.3 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.6 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.1 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 134-116 | 53.6 | 3.1 | 2.2 | 0.23 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.7 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.4 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.2 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.5 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 59-62 | 48.8 | -0.3 | -7.8 | 0.15 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.2 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 54-42 | 56.2 | 6.4 | 6.5 | 0.1 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.8 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -10.8 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.4 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 350-393 | 47.1 | -2.7 | -10.1 | 0.37 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -1.9 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.4 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 26-38 | 40.6 | -9.4 | -17.9 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.8 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.1 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.9 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.4 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.4 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 18.9 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.8 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.2 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.8 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.5 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.2 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.5 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.4 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.1 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.8 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 27.8 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.5 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.8 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.4 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.8 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.6 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.6 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.6 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.1 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.1 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.7 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.3 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 54-57 | 48.6 | -5.0 | -8.3 | 0.89 |
| consensus_gap+money_level | early | <1k bets | 55-41 | 57.3 | -6.1 | -11.8 | -0.17 |
| consensus_gap+sharp_gap | early | <1k bets | 40-57 | 41.2 | -9.0 | -11.5 | 0.51 |
| follow_move+money_level | early | <1k bets | 107-53 | 66.9 | 7.2 | -1.4 | -0.0 |
| follow_move+sharp_gap | early | <1k bets | 92-55 | 62.6 | 13.2 | 23.9 | 0.57 |
| money_level+sharp_gap | early | <1k bets | 122-87 | 58.4 | 2.3 | -4.7 | -0.05 |
| follow_move+money_moving | early | <1k bets | 66-44 | 60.0 | 8.8 | 22.2 | 0.52 |
| money_level+money_moving | early | <1k bets | 76-52 | 59.4 | 2.0 | -4.6 | -0.11 |
| money_moving+sharp_gap | early | <1k bets | 79-71 | 52.7 | 4.3 | 9.0 | 0.41 |
| consensus_gap+money_moving | early | <1k bets | 22-26 | 45.8 | -4.4 | -7.9 | 0.69 |
| follow_move+pin_value | early | <1k bets | 18-16 | 52.9 | 3.4 | -0.3 | -0.1 |
| follow_move+rlm_quiet | early | <1k bets | 57-65 | 46.7 | 9.7 | 24.7 | 0.68 |
| money_moving+rlm_quiet | early | <1k bets | 21-20 | 51.2 | 13.2 | 59.0 | 0.92 |
| rlm_quiet+sharp_gap | early | <1k bets | 28-24 | 53.8 | 15.7 | 52.9 | 0.53 |
| follow_move+rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.4 | 46.1 | 0.63 |
| rlm_quiet+rlm_ratio | early | <1k bets | 25-18 | 58.1 | 20.5 | 71.6 | 0.43 |
| rlm_ratio+sharp_gap | early | <1k bets | 36-30 | 54.5 | 15.4 | 46.1 | 0.63 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.0 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.7 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 23-26 | 46.9 | -0.5 | -11.8 | 0.25 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -44.2 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.5 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.8 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.4 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.8 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 5-6 | 45.5 | 8.9 | 72.6 | 1.1 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.1 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.5 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.5 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.5 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.9 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.8 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.4 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 1.7 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 19-12 | 61.3 | 20.8 | 91.3 | 1.14 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 8.0 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.3 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.7 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.1 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.5 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.7 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.4 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -39.7 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -0.8 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.6 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -11.0 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 3.0 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.6 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.2 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.9 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -10.3 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -10.3 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -11.0 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.5 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.3 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.8 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.3 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.6 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.4 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.2 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -4.1 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.1 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.6 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.4 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.2 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.5 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -43.0 | -100.0 | -0.67 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -43.0 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.1 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.9 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.4 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.8 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.4 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.5 | -19.3 | 0.28 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.4 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 27-20 | 57.4 | 8.0 | 7.0 | 0.16 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.7 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -9.8 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.1 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 21-20 | 51.2 | 2.1 | -3.4 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.2 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.8 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 19-15 | 55.9 | 6.8 | 5.6 | -0.12 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.7 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.5 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 46.0 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.2 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.5 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.2 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.1 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.5 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.0 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.0 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.5 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.1 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.3 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.3 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.4 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.2 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.5 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.8 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.3 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 116-168 | 40.8 | -0.8 | -7.9 |  |
| rlm_quiet | close | 3k+ bets | 44-60 | 42.3 | -0.3 | -8.1 |  |
| rlm_quiet | close | <1k bets | 22-28 | 44.0 | 2.5 | -6.0 |  |
| rlm_quiet | close | pin $1-2k | 46-81 | 36.2 | -6.8 | -17.4 |  |
| rlm_quiet | close | pin $2k+ | 53-63 | 45.7 | 8.0 | -1.7 |  |
| rlm_quiet | close | pin limit <$1k | 36-36 | 50.0 | 0.1 | -4.2 |  |
| pin_move | close | 1-3k bets | 308-306 | 50.2 | 0.2 | -2.3 |  |
| pin_move | close | 3k+ bets | 121-126 | 49.0 | -0.6 | -5.4 |  |
| pin_move | close | <1k bets | 67-68 | 49.6 | -1.0 | -4.6 |  |
| pin_move | close | pin $1-2k | 232-229 | 50.3 | -0.1 | -1.3 |  |
| pin_move | close | pin $2k+ | 176-187 | 48.5 | -1.0 | -7.7 |  |
| pin_move | close | pin limit <$1k | 88-84 | 51.2 | 1.4 | 0.4 |  |
| money_delta | close | 1-3k bets | 199-251 | 44.2 | -0.5 | -6.2 |  |
| money_delta | close | 3k+ bets | 79-109 | 42.0 | -1.1 | -3.3 |  |
| money_delta | close | <1k bets | 38-62 | 38.0 | -4.1 | -22.9 |  |
| money_delta | close | pin $1-2k | 112-115 | 49.3 | 3.5 | 3.3 |  |
| money_delta | close | pin $2k+ | 82-112 | 42.3 | 1.0 | -9.8 |  |
| money_delta | close | pin limit <$1k | 50-54 | 48.1 | -1.7 | -3.7 |  |
| pin_rlm | close | 1-3k bets | 87-94 | 48.1 | 5.5 | 17.0 |  |
| pin_rlm | close | 3k+ bets | 32-46 | 41.0 | -1.0 | -10.3 |  |
| pin_rlm | close | <1k bets | 21-21 | 50.0 | 9.4 | 11.0 |  |
| pin_rlm | close | pin $1-2k | 61-66 | 48.0 | 4.1 | 10.9 |  |
| pin_rlm | close | pin $2k+ | 38-66 | 36.5 | 1.3 | -3.8 |  |
| pin_rlm | close | pin limit <$1k | 41-29 | 58.6 | 9.4 | 24.9 |  |
| follow_move | close | 1-3k bets | 546-478 | 53.3 | 1.7 | -4.4 |  |
| follow_move | close | 3k+ bets | 190-177 | 51.8 | -0.2 | -5.2 |  |
| follow_move | close | <1k bets | 120-108 | 52.6 | -0.6 | -11.2 |  |
| follow_move | close | pin $1-2k | 257-283 | 47.6 | -3.5 | -11.2 |  |
| follow_move | close | pin $2k+ | 220-183 | 54.6 | 2.5 | -3.7 |  |
| follow_move | close | pin limit <$1k | 106-104 | 50.5 | 0.4 | -3.7 |  |
| rlm_ratio | close | 1-3k bets | 126-155 | 44.8 | 0.0 | -3.6 |  |
| rlm_ratio | close | 3k+ bets | 48-44 | 52.2 | 7.5 | 11.8 |  |
| rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.9 | 0.8 |  |
| rlm_ratio | close | pin $1-2k | 70-73 | 49.0 | 2.4 | 2.5 |  |
| rlm_ratio | close | pin $2k+ | 38-53 | 41.8 | 3.4 | -7.6 |  |
| rlm_ratio | close | pin limit <$1k | 44-34 | 56.4 | 6.8 | 8.9 |  |
| money_level | close | 1-3k bets | 693-492 | 58.5 | 2.9 | -1.9 |  |
| money_level | close | 3k+ bets | 244-193 | 55.8 | 0.7 | -3.1 |  |
| money_level | close | <1k bets | 145-118 | 55.1 | -0.8 | -11.5 |  |
| money_level | close | pin $1-2k | 318-277 | 53.4 | -0.5 | -4.8 |  |
| money_level | close | pin $2k+ | 279-216 | 56.4 | -1.0 | -7.0 |  |
| money_level | close | pin limit <$1k | 125-120 | 51.0 | 0.9 | -3.0 |  |
| sharp_gap | close | 1-3k bets | 521-619 | 45.7 | -1.7 | -8.4 |  |
| sharp_gap | close | 3k+ bets | 210-218 | 49.1 | 1.7 | 3.4 |  |
| sharp_gap | close | <1k bets | 114-137 | 45.4 | -2.4 | -14.6 |  |
| sharp_gap | close | pin $1-2k | 275-304 | 47.5 | -1.3 | -5.2 |  |
| sharp_gap | close | pin $2k+ | 223-255 | 46.7 | 0.4 | -2.7 |  |
| sharp_gap | close | pin limit <$1k | 115-122 | 48.5 | -1.2 | -3.2 |  |
| money_moving | close | 1-3k bets | 525-617 | 46.0 | -1.9 | -8.7 |  |
| money_moving | close | 3k+ bets | 209-220 | 48.7 | 1.0 | 1.8 |  |
| money_moving | close | <1k bets | 112-137 | 45.0 | -2.5 | -13.5 |  |
| money_moving | close | pin $1-2k | 271-309 | 46.7 | -2.3 | -6.5 |  |
| money_moving | close | pin $2k+ | 224-253 | 47.0 | 0.6 | -2.7 |  |
| money_moving | close | pin limit <$1k | 111-127 | 46.6 | -3.0 | -6.8 |  |
| pin_value | close | 1-3k bets | 220-230 | 48.9 | 1.1 | 0.4 |  |
| pin_value | close | 3k+ bets | 81-86 | 48.5 | 0.0 | -5.0 |  |
| pin_value | close | <1k bets | 54-44 | 55.1 | 8.0 | 10.6 |  |
| pin_value | close | pin $1-2k | 163-184 | 47.0 | -1.3 | -4.8 |  |
| pin_value | close | pin $2k+ | 99-113 | 46.7 | 0.8 | -2.0 |  |
| pin_value | close | pin limit <$1k | 93-63 | 59.6 | 9.9 | 15.9 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 209-274 | 43.3 | -4.6 | -12.3 |  |
| consensus_gap | close | 3k+ bets | 81-95 | 46.0 | -1.4 | 5.1 |  |
| consensus_gap | close | <1k bets | 40-78 | 33.9 | -9.7 | -30.7 |  |
| consensus_gap | close | pin $1-2k | 108-119 | 47.6 | -1.5 | -1.2 |  |
| consensus_gap | close | pin $2k+ | 83-105 | 44.1 | -4.8 | -6.5 |  |
| consensus_gap | close | pin limit <$1k | 50-43 | 53.8 | 3.5 | 5.0 |  |
| consensus_gap+follow_move | close | 1-3k bets | 88-80 | 52.4 | 0.5 | -1.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 140-94 | 59.8 | 1.0 | 2.5 |  |
| consensus_gap+money_moving | close | 1-3k bets | 97-149 | 39.4 | -5.7 | -9.9 |  |
| consensus_gap+pin_move | close | 1-3k bets | 53-53 | 50.0 | -1.3 | 2.5 |  |
| consensus_gap+pin_value | close | 1-3k bets | 86-100 | 46.2 | 0.6 | -1.5 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 95-152 | 38.5 | -5.8 | -11.0 |  |
| follow_move+money_level | close | 1-3k bets | 370-252 | 59.5 | 3.2 | -2.8 |  |
| follow_move+money_moving | close | 1-3k bets | 302-317 | 48.8 | -0.6 | -6.7 |  |
| follow_move+pin_move | close | 1-3k bets | 223-224 | 49.9 | -0.3 | -5.2 |  |
| follow_move+pin_value | close | 1-3k bets | 74-76 | 49.3 | 0.8 | -6.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 303-315 | 49.0 | -0.1 | -5.3 |  |
| money_level+money_moving | close | 1-3k bets | 378-332 | 53.2 | 0.8 | -3.3 |  |
| money_level+pin_move | close | 1-3k bets | 193-173 | 52.7 | -0.1 | -3.8 |  |
| money_level+pin_value | close | 1-3k bets | 111-99 | 52.9 | 3.3 | -0.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 367-326 | 53.0 | 0.8 | -2.9 |  |
| money_moving+pin_move | close | 1-3k bets | 192-207 | 48.1 | -0.9 | -3.0 |  |
| money_moving+pin_value | close | 1-3k bets | 100-121 | 45.2 | -2.1 | -5.9 |  |
| money_moving+sharp_gap | close | 1-3k bets | 499-591 | 45.8 | -1.8 | -7.9 |  |
| pin_move+pin_value | close | 1-3k bets | 99-97 | 50.5 | 1.4 | -0.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 199-207 | 49.0 | 0.1 | -0.9 |  |
| pin_value+sharp_gap | close | 1-3k bets | 102-124 | 45.1 | -2.0 | -6.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 116-168 | 40.8 | -0.8 | -7.9 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 62-104 | 37.3 | -4.4 | -11.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 25-64 | 28.1 | -9.4 | -23.3 |  |
| follow_move+money_delta | close | 1-3k bets | 95-109 | 46.6 | -0.4 | -7.4 |  |
| money_delta+money_level | close | 1-3k bets | 74-72 | 50.7 | 2.7 | 5.0 |  |
| money_delta+money_moving | close | 1-3k bets | 139-201 | 40.9 | -2.2 | -9.8 |  |
| money_delta+pin_value | close | 1-3k bets | 44-45 | 49.4 | 2.0 | -0.9 |  |
| money_delta+sharp_gap | close | 1-3k bets | 138-199 | 40.9 | -2.2 | -9.6 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 70-80 | 46.7 | -0.9 | 0.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 17-27 | 38.6 | 0.9 | 16.5 |  |
| money_level+pin_rlm | close | 1-3k bets | 39-29 | 57.4 | 8.9 | 10.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 79-78 | 50.3 | 5.6 | 12.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 29-24 | 54.7 | 8.6 | 30.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 87-94 | 48.1 | 5.5 | 17.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 49-54 | 47.6 | 4.0 | 14.2 |  |
| money_moving+pin_rlm | close | 1-3k bets | 82-91 | 47.4 | 4.8 | 16.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 19-30 | 38.8 | -1.7 | 4.1 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 126-155 | 44.8 | 0.0 | -3.6 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 66-77 | 46.2 | 0.2 | -6.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 59-56 | 51.3 | 1.7 | -1.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 120-150 | 44.4 | -0.5 | -4.1 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 67-68 | 49.6 | 3.6 | 2.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 25-22 | 53.2 | 5.2 | 2.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 126-155 | 44.8 | 0.0 | -3.6 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 12-30 | 28.6 | -7.1 | -7.2 |  |
| follow_move+pin_rlm | close | 1-3k bets | 62-72 | 46.3 | 1.7 | -4.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 55-103 | 34.8 | -6.8 | -15.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 52-68 | 43.3 | -0.6 | -7.1 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 24-42 | 36.4 | -3.6 | -15.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 62-72 | 46.3 | 1.7 | -4.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 50-88 | 36.2 | -3.9 | -9.9 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 31-53 | 36.9 | -6.6 | -21.6 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 14-20 | 41.2 | -4.1 | -19.8 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.7 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 30-27 | 52.6 | 2.9 | 3.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 33-52 | 38.8 | -5.2 | 14.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 22-19 | 53.7 | 3.4 | 8.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -6.5 | 6.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 35-33 | 51.5 | 5.0 | 5.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 4-6 | 40.0 | -0.8 | 14.9 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 34-52 | 39.5 | -4.3 | 17.6 |  |
| follow_move+money_moving | close | 3k+ bets | 101-106 | 48.8 | -0.4 | -4.1 |  |
| follow_move+pin_move | close | 3k+ bets | 92-90 | 50.5 | 0.5 | -1.8 |  |
| follow_move+pin_rlm | close | 3k+ bets | 30-31 | 49.2 | 4.9 | 8.5 |  |
| follow_move+pin_value | close | 3k+ bets | 33-33 | 50.0 | 0.1 | -6.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 48-44 | 52.2 | 7.5 | 11.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 103-105 | 49.5 | 0.8 | -2.0 |  |
| money_moving+pin_move | close | 3k+ bets | 71-83 | 46.1 | -1.9 | -8.2 |  |
| money_moving+pin_rlm | close | 3k+ bets | 31-45 | 40.8 | -1.0 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 40-49 | 44.9 | -2.5 | -7.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 46-42 | 52.3 | 7.6 | 12.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 202-210 | 49.0 | 1.6 | 3.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 31-40 | 43.7 | 0.1 | -4.2 |  |
| pin_move+pin_value | close | 3k+ bets | 33-40 | 45.2 | -4.2 | -14.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 33-32 | 50.8 | 5.4 | 10.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 71-83 | 46.1 | -1.6 | -7.6 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-15 | 28.6 | -17.5 | -45.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 30-31 | 49.2 | 4.9 | 8.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 32-46 | 41.0 | -1.0 | -10.3 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 9-10 | 47.4 | -2.9 | -10.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 40-48 | 45.5 | -2.0 | -6.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 48-44 | 52.2 | 7.5 | 11.8 |  |
| follow_move+money_delta | close | 3k+ bets | 38-47 | 44.7 | -0.5 | -7.2 |  |
| money_level+money_moving | close | 3k+ bets | 142-121 | 54.0 | 1.9 | 0.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 141-118 | 54.4 | 2.5 | 1.5 |  |
| follow_move+money_level | close | 3k+ bets | 119-90 | 56.9 | 0.6 | -3.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 23-12 | 65.7 | 18.8 | 35.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 44-44 | 50.0 | -6.5 | -13.3 |  |
| money_level+pin_move | close | 3k+ bets | 66-61 | 52.0 | -1.4 | -4.5 |  |
| money_level+pin_value | close | 3k+ bets | 45-43 | 51.1 | 0.9 | -5.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 7-12 | 36.8 | -0.8 | -5.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 44-60 | 42.3 | -0.3 | -8.1 |  |
| money_delta+money_moving | close | 3k+ bets | 60-83 | 42.0 | -0.2 | 1.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 19-24 | 44.2 | 2.7 | 2.2 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 23-32 | 41.8 | -0.3 | -6.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 21-31 | 40.4 | -1.7 | -8.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 12-23 | 34.3 | -4.0 | 18.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 10-24 | 29.4 | -13.2 | -34.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 58-80 | 42.0 | 0.0 | 2.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 26-30 | 46.4 | 2.4 | 0.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 11-17 | 39.3 | -2.7 | -6.7 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 7-12 | 36.8 | -13.1 | -29.6 |  |
| money_delta+money_level | close | 3k+ bets | 31-22 | 58.5 | 12.6 | 18.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 15-9 | 62.5 | 17.8 | 34.6 |  |
| money_delta+pin_value | close | 3k+ bets | 18-19 | 48.6 | 2.7 | -8.3 |  |
| money_delta+pin_move | close | 3k+ bets | 35-42 | 45.5 | 0.2 | -7.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 21-27 | 43.8 | 2.1 | -6.6 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 28-24 | 53.8 | 9.4 | 14.8 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 76-77 | 49.7 | -2.8 | -14.4 |  |
| money_level+sharp_gap | close | <1k bets | 79-77 | 50.6 | -2.2 | -13.9 |  |
| money_moving+sharp_gap | close | <1k bets | 110-135 | 44.9 | -2.7 | -14.7 |  |
| consensus_gap+money_level | close | <1k bets | 18-27 | 40.0 | -15.9 | -39.4 |  |
| consensus_gap+money_moving | close | <1k bets | 17-40 | 29.8 | -11.7 | -34.9 |  |
| consensus_gap+pin_move | close | <1k bets | 6-13 | 31.6 | -18.2 | -26.5 |  |
| consensus_gap+pin_value | close | <1k bets | 14-14 | 50.0 | 8.1 | 15.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-41 | 29.3 | -12.0 | -36.0 |  |
| money_level+pin_move | close | <1k bets | 34-35 | 49.3 | -5.1 | -13.5 |  |
| money_level+pin_value | close | <1k bets | 18-17 | 51.4 | 1.2 | -4.2 |  |
| money_moving+pin_move | close | <1k bets | 36-41 | 46.8 | -1.1 | -4.2 |  |
| money_moving+pin_value | close | <1k bets | 17-16 | 51.5 | 6.2 | 14.9 |  |
| pin_move+pin_value | close | <1k bets | 25-20 | 55.6 | 7.3 | 12.9 |  |
| pin_move+sharp_gap | close | <1k bets | 36-42 | 46.2 | -2.3 | -9.5 |  |
| pin_value+sharp_gap | close | <1k bets | 17-15 | 53.1 | 7.2 | 18.5 |  |
| follow_move+money_delta | close | <1k bets | 18-20 | 47.4 | 4.9 | -3.2 |  |
| follow_move+money_moving | close | <1k bets | 54-63 | 46.2 | -3.5 | -13.8 |  |
| follow_move+pin_move | close | <1k bets | 42-42 | 50.0 | -1.3 | -7.2 |  |
| follow_move+sharp_gap | close | <1k bets | 56-63 | 47.1 | -3.4 | -16.1 |  |
| money_delta+money_moving | close | <1k bets | 27-46 | 37.0 | -3.0 | -23.1 |  |
| money_delta+pin_move | close | <1k bets | 13-17 | 43.3 | -0.6 | -15.5 |  |
| money_delta+sharp_gap | close | <1k bets | 27-46 | 37.0 | -3.0 | -23.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 22-28 | 44.0 | 2.5 | -6.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.9 | 0.8 |  |
| money_delta+rlm_quiet | close | <1k bets | 8-10 | 44.4 | 4.9 | -4.3 |  |
| money_delta+rlm_ratio | close | <1k bets | 16-15 | 51.6 | 10.0 | 6.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 14-12 | 53.8 | 12.9 | 20.2 |  |
| money_moving+rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.9 | 0.8 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 10-10 | 50.0 | 10.4 | 5.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 13-13 | 50.0 | 8.1 | 3.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 26-26 | 50.0 | 6.9 | 0.8 |  |
| follow_move+money_level | close | <1k bets | 75-59 | 56.0 | -2.3 | -15.1 |  |
| consensus_gap+money_delta | close | <1k bets | 4-22 | 15.4 | -16.5 | -63.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 3-7 | 30.0 | -1.3 | 12.2 |  |
| money_delta+pin_rlm | close | <1k bets | 12-14 | 46.2 | 7.9 | -0.2 |  |
| money_moving+pin_rlm | close | <1k bets | 21-21 | 50.0 | 9.4 | 11.0 |  |
| pin_rlm+sharp_gap | close | <1k bets | 21-21 | 50.0 | 9.4 | 11.0 |  |
| money_delta+pin_value | close | <1k bets | 6-8 | 42.9 | -3.1 | -19.4 |  |
| consensus_gap+follow_move | close | <1k bets | 9-20 | 31.0 | -19.1 | -51.4 |  |
| follow_move+pin_rlm | close | <1k bets | 16-11 | 59.3 | 16.2 | 17.3 |  |
| follow_move+pin_value | close | <1k bets | 18-12 | 60.0 | 11.2 | 13.8 |  |
| pin_move+pin_rlm | close | <1k bets | 19-16 | 54.3 | 10.9 | 15.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 10-10 | 50.0 | 4.8 | 9.6 |  |
| pin_move+rlm_ratio | close | <1k bets | 16-13 | 55.2 | 10.1 | 7.8 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 21.4 | 60.8 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 7-5 | 58.3 | 16.0 | 15.8 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 16-11 | 59.3 | 16.2 | 17.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 3-4 | 42.9 | -6.6 | -17.6 |  |
| pin_value+rlm_ratio | close | <1k bets | 4-1 | 80.0 | 30.7 | 51.7 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-7 | 22.2 | -12.0 | -57.2 |  |
| money_delta+money_level | close | <1k bets | 12-17 | 41.4 | -2.1 | -18.9 |  |
| money_level+rlm_ratio | close | <1k bets | 13-13 | 50.0 | 4.7 | -1.9 |  |
| money_level+pin_rlm | close | <1k bets | 9-6 | 60.0 | 17.6 | 19.0 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 0-5 | 0.0 | -35.6 | -100.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 41-46 | 47.1 | -5.1 | -9.7 |  |
| consensus_gap+money_moving | close | pin $1-2k | 53-64 | 45.3 | -3.1 | -3.4 |  |
| consensus_gap+pin_move | close | pin $1-2k | 42-43 | 49.4 | -3.2 | 4.6 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 13-18 | 41.9 | 1.0 | 25.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 65-70 | 48.1 | 2.2 | -3.5 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 14-14 | 50.0 | 4.5 | 9.0 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 51-62 | 45.1 | -2.1 | -2.4 |  |
| follow_move+money_moving | close | pin $1-2k | 152-187 | 44.8 | -5.0 | -12.0 |  |
| follow_move+pin_move | close | pin $1-2k | 164-172 | 48.8 | -1.9 | -6.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 49-50 | 49.5 | 3.4 | 4.4 |  |
| follow_move+pin_value | close | pin $1-2k | 56-67 | 45.5 | -3.9 | -14.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 70-73 | 49.0 | 2.4 | 2.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 155-184 | 45.7 | -4.0 | -10.7 |  |
| money_moving+pin_move | close | pin $1-2k | 144-163 | 46.9 | -2.4 | -4.5 |  |
| money_moving+pin_rlm | close | pin $1-2k | 58-64 | 47.5 | 3.3 | 10.3 |  |
| money_moving+pin_value | close | pin $1-2k | 65-97 | 40.1 | -7.7 | -21.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 68-70 | 49.3 | 2.3 | 3.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 263-296 | 47.0 | -1.7 | -5.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 58-60 | 49.2 | 3.9 | 10.9 |  |
| pin_move+pin_value | close | pin $1-2k | 70-87 | 44.6 | -5.0 | -13.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 57-54 | 51.4 | 4.2 | 6.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 147-162 | 47.6 | -1.5 | -3.6 |  |
| pin_rlm+pin_value | close | pin $1-2k | 15-25 | 37.5 | -10.9 | -21.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 49-50 | 49.5 | 3.4 | 4.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 61-66 | 48.0 | 4.1 | 10.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 18-21 | 46.2 | -3.6 | -12.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 65-94 | 40.9 | -6.8 | -19.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 70-73 | 49.0 | 2.4 | 2.5 |  |
| follow_move+money_level | close | pin $1-2k | 178-169 | 51.3 | -3.1 | -10.0 |  |
| money_level+rlm_ratio | close | pin $1-2k | 40-33 | 54.8 | 6.2 | 6.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 197-192 | 50.6 | -1.1 | -5.9 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 3-11 | 21.4 | -20.4 | -31.6 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 46-81 | 36.2 | -6.8 | -17.4 |  |
| money_level+money_moving | close | pin $1-2k | 196-196 | 50.0 | -1.9 | -7.2 |  |
| consensus_gap+money_level | close | pin $1-2k | 63-56 | 52.9 | -3.9 | -6.3 |  |
| money_level+pin_value | close | pin $1-2k | 74-77 | 49.0 | -0.9 | -8.3 |  |
| money_level+pin_move | close | pin $1-2k | 142-133 | 51.6 | -1.3 | -5.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 23-39 | 37.1 | -7.0 | -7.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 33-46 | 41.8 | -3.5 | -4.5 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 15-26 | 36.6 | -7.9 | -10.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 20-32 | 38.5 | -4.9 | -5.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 24-40 | 37.5 | -6.5 | -10.1 |  |
| money_level+pin_rlm | close | pin $1-2k | 29-23 | 55.8 | 9.1 | 9.7 |  |
| follow_move+money_delta | close | pin $1-2k | 54-57 | 48.6 | 2.4 | 0.4 |  |
| money_delta+money_moving | close | pin $1-2k | 77-92 | 45.6 | 1.1 | -1.0 |  |
| money_delta+pin_move | close | pin $1-2k | 58-63 | 47.9 | 0.6 | 1.8 |  |
| money_delta+pin_rlm | close | pin $1-2k | 37-42 | 46.8 | 3.2 | 8.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 42-41 | 50.6 | 4.5 | 6.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 77-90 | 46.1 | 1.6 | 0.2 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 42-37 | 53.2 | 5.2 | 3.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-25 | 39.0 | -2.0 | -7.9 |  |
| money_delta+pin_value | close | pin $1-2k | 37-42 | 46.8 | -1.6 | -11.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 12-25 | 32.4 | -10.2 | -19.9 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 8-22 | 26.7 | -22.5 | -48.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 27-28 | 49.1 | -2.0 | -17.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 7-26 | 21.2 | -11.2 | -58.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 54-46 | 54.0 | -8.6 | -15.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 31-61 | 33.7 | -9.2 | -8.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 24-32 | 42.9 | -6.3 | -18.5 |  |
| consensus_gap+pin_value | close | pin $2k+ | 34-46 | 42.5 | 1.0 | 6.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 0-13 | 0.0 | -30.6 | -100.0 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 33-64 | 34.0 | -9.5 | -8.1 |  |
| follow_move+money_delta | close | pin $2k+ | 31-38 | 44.9 | 2.5 | -6.6 |  |
| follow_move+money_level | close | pin $2k+ | 139-88 | 61.2 | 1.8 | -2.0 |  |
| follow_move+money_moving | close | pin $2k+ | 107-104 | 50.7 | 2.8 | -3.0 |  |
| follow_move+pin_move | close | pin $2k+ | 133-124 | 51.8 | 1.8 | -2.5 |  |
| follow_move+pin_value | close | pin $2k+ | 33-31 | 51.6 | 4.3 | -2.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 38-53 | 41.8 | 3.4 | -7.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 108-105 | 50.7 | 2.9 | -2.7 |  |
| money_delta+money_level | close | pin $2k+ | 24-21 | 53.3 | 9.1 | 8.1 |  |
| money_delta+money_moving | close | pin $2k+ | 56-80 | 41.2 | 2.4 | -8.2 |  |
| money_delta+pin_move | close | pin $2k+ | 31-46 | 40.3 | -2.4 | -17.0 |  |
| money_delta+pin_value | close | pin $2k+ | 18-22 | 45.0 | 2.2 | -14.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 19-24 | 44.2 | 5.0 | -4.0 |  |
| money_delta+sharp_gap | close | pin $2k+ | 54-79 | 40.6 | 1.8 | -9.3 |  |
| money_level+money_moving | close | pin $2k+ | 150-133 | 53.0 | 0.2 | -3.8 |  |
| money_level+pin_move | close | pin $2k+ | 101-89 | 53.2 | -1.9 | -6.0 |  |
| money_level+pin_value | close | pin $2k+ | 54-50 | 51.9 | 2.1 | -4.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 14-13 | 51.9 | 5.3 | 8.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 150-134 | 52.8 | 0.0 | -3.7 |  |
| money_moving+pin_move | close | pin $2k+ | 96-107 | 47.3 | 0.3 | -5.6 |  |
| money_moving+pin_value | close | pin $2k+ | 56-64 | 46.7 | 1.6 | 6.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 38-52 | 42.2 | 3.7 | -6.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 218-249 | 46.7 | 0.5 | -2.5 |  |
| pin_move+pin_value | close | pin $2k+ | 46-45 | 50.5 | 2.9 | -0.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 27-37 | 42.2 | 2.4 | -3.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 96-108 | 47.1 | 0.0 | -5.6 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 4-7 | 36.4 | -5.6 | -26.4 |  |
| pin_value+sharp_gap | close | pin $2k+ | 56-65 | 46.3 | 1.4 | 5.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 38-53 | 41.8 | 3.4 | -7.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 4-20 | 16.7 | -12.0 | -27.9 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 4-13 | 23.5 | -4.4 | -49.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 27-42 | 39.1 | 1.7 | -10.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 53-63 | 45.7 | 8.0 | -1.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 38-66 | 36.5 | 1.3 | -3.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 26-36 | 41.9 | 6.7 | -5.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 31-45 | 40.8 | 3.0 | -4.5 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 35-41 | 46.1 | 6.2 | -0.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 13-28 | 31.7 | -0.3 | -21.9 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 27-42 | 39.1 | 1.7 | -10.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 38-66 | 36.5 | 1.3 | -3.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 20-33 | 37.7 | 5.2 | -11.5 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | 6.2 | -7.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 21-36 | 36.8 | 1.3 | -8.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 15-9 | 62.5 | 20.1 | 32.4 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-13 | 31.6 | -4.3 | 13.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 16-20 | 44.4 | 5.7 | -7.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-7 | 36.4 | -0.5 | -26.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 31-37 | 45.6 | -4.3 | -12.5 |  |
| money_level+money_moving | close | pin limit <$1k | 69-76 | 47.6 | -2.2 | -8.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 68-71 | 48.9 | -0.9 | -6.1 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 104-113 | 47.9 | -1.7 | -4.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 28-25 | 52.8 | 2.3 | -2.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 15-10 | 60.0 | 11.3 | 30.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 36-31 | 53.7 | 4.4 | 7.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 65-73 | 47.1 | -2.6 | -9.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 70-73 | 49.0 | -0.8 | -6.0 |  |
| money_level+pin_move | close | pin limit <$1k | 50-47 | 51.5 | 1.6 | -1.6 |  |
| money_level+pin_value | close | pin limit <$1k | 46-32 | 59.0 | 9.3 | 11.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 41-25 | 62.1 | 12.6 | 24.7 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 18-10 | 64.3 | 14.1 | 18.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 22-17 | 56.4 | 7.3 | 17.8 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 24-18 | 57.1 | 7.9 | 18.4 |  |
| follow_move+money_level | close | pin limit <$1k | 54-54 | 50.0 | -0.2 | -4.8 |  |
| follow_move+pin_move | close | pin limit <$1k | 60-60 | 50.0 | 0.2 | -4.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 36-23 | 61.0 | 11.3 | 15.7 |  |
| money_moving+pin_move | close | pin limit <$1k | 59-61 | 49.2 | -0.5 | -2.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 36-25 | 59.0 | 9.6 | 19.2 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 63-62 | 50.4 | 0.7 | -0.1 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 38-28 | 57.6 | 8.0 | 16.0 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 36-36 | 50.0 | 0.1 | -4.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 25-26 | 49.0 | -0.8 | -6.1 |  |
| money_delta+money_moving | close | pin limit <$1k | 43-45 | 48.9 | -0.8 | -1.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-6 | 53.8 | 5.8 | 35.2 |  |
| money_delta+money_level | close | pin limit <$1k | 25-19 | 56.8 | 6.7 | 8.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 13-8 | 61.9 | 13.0 | 38.5 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 42-43 | 49.4 | -0.2 | -0.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 29-30 | 49.2 | -0.4 | 1.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-2 | 75.0 | 28.0 | 96.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 24-17 | 58.5 | 9.4 | 23.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 38-27 | 58.5 | 9.3 | 25.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 40-29 | 58.0 | 8.4 | 17.5 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 19-4 | 82.6 | 33.5 | 76.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 41-29 | 58.6 | 9.4 | 24.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-1 | 80.0 | 29.9 | 51.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 12-7 | 63.2 | 13.1 | 20.9 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 9-17 | 34.6 | -14.9 | -33.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 20-21 | 48.8 | -0.9 | -6.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 32-22 | 59.3 | 9.5 | 14.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 44-34 | 56.4 | 6.8 | 8.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 25-21 | 54.3 | 4.6 | 4.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 19-25 | 43.2 | -6.6 | -17.1 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 40-32 | 55.6 | 6.0 | 7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 32-22 | 59.3 | 9.5 | 14.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 14-10 | 58.3 | 9.0 | 11.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 32-22 | 59.3 | 9.5 | 14.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 21-18 | 53.8 | 4.2 | 3.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 44-34 | 56.4 | 6.8 | 8.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 19-12 | 61.3 | 11.1 | 17.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 21-14 | 60.0 | 10.5 | 16.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 16-5 | 76.2 | 26.1 | 46.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 5-3 | 62.5 | 12.6 | 18.4 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.7 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -3.4 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -50.9 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 27-28 | 49.1 | 13.9 | 21.6 | 0.24 |
| rlm_quiet | early | pin $1-2k | 1-5 | 16.7 | -14.2 | -3.3 | -0.95 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 5-7 | 41.7 | -2.3 | -15.0 | 0.27 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 5-8 | 38.5 | -9.6 | -31.5 | 0.32 |
| pin_move | early | pin $1-2k | 0-3 | 0.0 | -35.1 | -100.0 | 0.23 |
| pin_move | early | pin limit <$1k | 5-6 | 45.5 | -6.3 | -19.1 | 0.22 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 8-6 | 57.1 | 17.0 | 26.7 | -0.34 |
| money_delta | early | pin $1-2k | 0-2 | 0.0 | -39.4 | -100.0 | 2.5 |
| money_delta | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | -0.25 |
| pin_rlm | early | <1k bets | 1-2 | 33.3 | 6.7 | -35.8 | -1.0 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -26.6 | -100.0 | -1.75 |
| pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.3 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -50.9 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 394-323 | 55.0 | 2.6 | -4.6 | 0.2 |
| follow_move | early | pin $1-2k | 27-17 | 61.4 | 7.2 | 9.4 | -0.34 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -39.4 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 47-39 | 54.7 | 4.4 | 1.9 | -0.11 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.7 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 23-13 | 63.9 | 26.8 | 41.4 | 0.6 |
| rlm_ratio | early | pin $1-2k | 2-3 | 40.0 | 3.2 | 55.6 | -1.52 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -39.4 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 43.3 | 77.5 | 0.29 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 0.9 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 42.8 | 59.7 | 0.33 |
| money_level | early | <1k bets | 140-89 | 61.1 | 1.4 | -4.4 | -0.16 |
| money_level | early | pin $1-2k | 21-8 | 72.4 | 7.3 | 7.1 | 0.01 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.7 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 24-26 | 48.0 | -5.2 | -11.4 | 0.22 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.5 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.1 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 116-98 | 54.2 | 5.6 | 4.5 | 0.35 |
| sharp_gap | early | pin $1-2k | 16-11 | 59.3 | 6.4 | 9.8 | -0.37 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.4 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 29-18 | 61.7 | 13.1 | 27.9 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 50.9 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 78-69 | 53.1 | 1.2 | -7.7 | 0.01 |
| money_moving | early | pin $1-2k | 8-9 | 47.1 | -11.0 | -35.5 | 0.2 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.7 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 23-9 | 71.9 | 22.7 | 52.0 | 0.42 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.0 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 36-39 | 48.0 | -0.3 | -9.2 | 0.13 |
| pin_value | early | pin $1-2k | 13-19 | 40.6 | -5.2 | -23.6 | 0.12 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 36-30 | 54.5 | 5.0 | 3.2 | 0.09 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -26.7 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.3 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.7 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 175-236 | 42.6 | -4.8 | -14.8 | 0.36 |
| consensus_gap | early | pin $1-2k | 12-20 | 37.5 | -7.9 | -28.2 | 0.51 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.7 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 18-34 | 34.6 | -15.5 | -28.2 | 0.28 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -0.9 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.1 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 4.7 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.1 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 13.9 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.4 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.6 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -1.0 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.0 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -0.4 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.5 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -3.4 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.1 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -21.2 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -2.5 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 2.7 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.7 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.6 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 23.7 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.1 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.2 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.6 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.2 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 12.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.9 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 17.6 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 17.6 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -50.9 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 50.9 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 38.2 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 49.7 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 26-33 | 44.1 | -7.7 | -19.4 | 0.84 |
| consensus_gap+money_level | early | <1k bets | 27-21 | 56.2 | -9.1 | -11.4 | 0.36 |
| consensus_gap+sharp_gap | early | <1k bets | 22-38 | 36.7 | -10.1 | -18.6 | 1.0 |
| follow_move+money_level | early | <1k bets | 76-33 | 69.7 | 8.3 | 2.7 | -0.01 |
| follow_move+sharp_gap | early | <1k bets | 63-27 | 70.0 | 19.4 | 23.6 | 0.49 |
| money_level+sharp_gap | early | <1k bets | 79-47 | 62.7 | 6.1 | 2.0 | 0.15 |
| follow_move+money_moving | early | <1k bets | 41-23 | 64.1 | 9.8 | 10.2 | 0.33 |
| money_level+money_moving | early | <1k bets | 49-34 | 59.0 | -0.0 | -7.1 | -0.29 |
| money_moving+sharp_gap | early | <1k bets | 46-40 | 53.5 | 3.9 | -3.9 | 0.18 |
| consensus_gap+money_moving | early | <1k bets | 10-19 | 34.5 | -13.7 | -44.4 | 0.26 |
| follow_move+pin_value | early | <1k bets | 13-11 | 54.2 | 4.5 | 1.3 | -0.01 |
| follow_move+rlm_quiet | early | <1k bets | 27-28 | 49.1 | 13.9 | 21.6 | 0.24 |
| money_moving+rlm_quiet | early | <1k bets | 9-8 | 52.9 | 16.7 | 29.1 | 0.44 |
| rlm_quiet+sharp_gap | early | <1k bets | 16-10 | 61.5 | 25.9 | 39.2 | -0.02 |
| follow_move+rlm_ratio | early | <1k bets | 23-13 | 63.9 | 26.8 | 41.4 | 0.6 |
| rlm_quiet+rlm_ratio | early | <1k bets | 14-7 | 66.7 | 31.1 | 54.1 | 0.02 |
| rlm_ratio+sharp_gap | early | <1k bets | 23-13 | 63.9 | 26.8 | 41.4 | 0.6 |
| pin_move+pin_value | early | <1k bets | 1-4 | 20.0 | -29.1 | -61.8 | 0.2 |
| follow_move+pin_move | early | <1k bets | 5-3 | 62.5 | 10.3 | 11.2 | 0.42 |
| consensus_gap+pin_value | early | <1k bets | 13-23 | 36.1 | -10.4 | -32.5 | 0.4 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -43.0 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 7-6 | 53.8 | 14.5 | 21.7 | -0.36 |
| money_delta+sharp_gap | early | <1k bets | 6-4 | 60.0 | 21.6 | 39.1 | -0.47 |
| consensus_gap+pin_move | early | <1k bets | 0-5 | 0.0 | -44.5 | -100.0 | 0.26 |
| money_level+pin_move | early | <1k bets | 2-2 | 50.0 | -5.8 | -21.8 | 0.1 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-5 | 37.5 | -1.0 | -22.7 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 4-3 | 57.1 | 17.0 | 15.6 | 0.6 |
| follow_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 23.4 | -3.7 | -2.15 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 23.4 | -3.7 | -2.15 |
| pin_rlm+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.7 | -35.8 | -1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 11.5 | -4.5 | -1.9 |
| pin_value+sharp_gap | early | <1k bets | 5-4 | 55.6 | 8.4 | 6.1 | -0.09 |
| money_level+pin_value | early | <1k bets | 4-4 | 50.0 | 0.1 | -4.5 | 0.88 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.2 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 1-2 | 33.3 | -17.4 | -36.4 | 1.33 |
| money_level+rlm_ratio | early | <1k bets | 7-6 | 53.8 | 16.3 | 12.9 | 1.69 |
| money_moving+rlm_ratio | early | <1k bets | 9-5 | 64.3 | 22.7 | 48.0 | 0.36 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| money_delta+money_level | early | <1k bets | 3-1 | 75.0 | 30.8 | 61.5 | 1.2 |
| pin_move+sharp_gap | early | <1k bets | 2-1 | 66.7 | 16.8 | 4.3 | -0.07 |
| money_level+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| follow_move+money_delta | early | <1k bets | 3-3 | 50.0 | 11.5 | 37.5 | 0.07 |
| money_delta+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -1.2 | 23.3 | -2.8 |
| money_delta+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 32.1 | 111.3 | 0.87 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.7 | 90.9 | -1.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| consensus_gap+money_level | early | pin $1-2k | 5-4 | 55.6 | -9.3 | -12.6 | 0.71 |
| consensus_gap+money_moving | early | pin $1-2k | 1-2 | 33.3 | -31.5 | -38.9 | 1.27 |
| consensus_gap+pin_value | early | pin $1-2k | 5-10 | 33.3 | -8.0 | -38.7 | 0.31 |
| follow_move+rlm_quiet | early | pin $1-2k | 1-5 | 16.7 | -14.2 | -3.3 | -0.95 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-3 | 40.0 | 3.2 | 55.6 | -1.52 |
| follow_move+sharp_gap | early | pin $1-2k | 9-4 | 69.2 | 13.8 | 37.5 | -0.83 |
| money_level+money_moving | early | pin $1-2k | 8-5 | 61.5 | -4.3 | -15.6 | 0.07 |
| money_level+pin_value | early | pin $1-2k | 2-3 | 40.0 | -8.7 | -25.2 | 0.6 |
| money_moving+pin_value | early | pin $1-2k | 1-2 | 33.3 | -16.8 | -38.9 | 0.67 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -8.0 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -8.0 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-3 | 40.0 | 3.2 | 55.6 | -1.52 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+money_moving | early | pin $1-2k | 0-2 | 0.0 | -39.4 | -100.0 | 2.5 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.4 | -100.0 | 2.5 |
| money_level+sharp_gap | early | pin $1-2k | 13-4 | 76.5 | 12.7 | 17.1 | -0.25 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -16.8 | -45.4 | 0.08 |
| pin_value+sharp_gap | early | pin $1-2k | 1-2 | 33.3 | -8.9 | -36.4 | -1.27 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -10.0 | -31.3 | 0.34 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -26.6 | -100.0 | -0.97 |
| follow_move+pin_value | early | pin $1-2k | 6-6 | 50.0 | 2.3 | -7.6 | -0.27 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.6 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 11-4 | 73.3 | 8.2 | 6.6 | -0.07 |
| money_level+rlm_ratio | early | pin $1-2k | 1-0 | 100.0 | 47.9 | 98.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 4-2 | 66.7 | 1.4 | -10.9 | -0.15 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -16.7 | -46.8 | -0.12 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -26.6 | -100.0 | -1.75 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-2 | 0.0 | -26.6 | -100.0 | -0.15 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.7 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -52.1 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -39.4 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.4 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -52.1 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -52.1 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.4 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.6 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-7 | 41.7 | -2.3 | -15.0 | 0.27 |
| money_level+money_moving | early | pin limit <$1k | 13-7 | 65.0 | 12.7 | 20.2 | 0.48 |
| money_level+sharp_gap | early | pin limit <$1k | 20-16 | 55.6 | 4.9 | 1.6 | 0.14 |
| money_moving+sharp_gap | early | pin limit <$1k | 18-5 | 78.3 | 30.3 | 70.1 | 0.35 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 9.9 | 13.8 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 7-4 | 63.6 | 13.8 | 20.1 | 0.18 |
| pin_value+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 16.7 | 26.4 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 6-9 | 40.0 | -12.0 | -25.7 | 0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 3-7 | 30.0 | -26.6 | -51.9 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 14-18 | 43.8 | -5.2 | -17.9 | 0.43 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 6-4 | 60.0 | 15.1 | 53.2 | 0.9 |
| follow_move+money_level | early | pin limit <$1k | 11-11 | 50.0 | -3.9 | -7.4 | -0.04 |
| follow_move+pin_value | early | pin limit <$1k | 14-12 | 53.8 | 4.5 | 1.2 | -0.04 |
| follow_move+sharp_gap | early | pin limit <$1k | 13-7 | 65.0 | 16.5 | 24.2 | -0.07 |
| follow_move+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 43.3 | 77.5 | 0.29 |
| money_level+rlm_ratio | early | pin limit <$1k | 6-0 | 100.0 | 53.7 | 92.6 | 0.42 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 16.6 | 27.3 | -0.67 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 43.3 | 77.5 | 0.29 |
| consensus_gap+money_delta | early | pin limit <$1k | 2-0 | 100.0 | 51.2 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 22.8 | 72.3 | 0.54 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.9 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 2-0 | 100.0 | 51.2 | 85.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 9-3 | 75.0 | 25.5 | 43.3 | 0.33 |
| money_delta+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | -0.33 |
| money_delta+pin_value | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | -0.33 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-1 | 75.0 | 25.5 | 41.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 45.3 | -0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | -0.5 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 11.8 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 24.5 | 51.6 | -0.07 |
| pin_move+pin_value | early | pin limit <$1k | 1-4 | 20.0 | -29.1 | -61.8 | 0.2 |
| follow_move+pin_move | early | pin limit <$1k | 5-3 | 62.5 | 10.3 | 11.2 | 0.42 |
| consensus_gap+pin_move | early | pin limit <$1k | 0-3 | 0.0 | -56.4 | -100.0 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -5.8 | -21.8 | 0.1 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 4.3 | -0.07 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| money_level+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 73.4 | 92.6 | 0.5 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | -1.0 |
| rlm_quiet | close | 1-3k bets | 106-151 | 41.2 | -2.1 | -4.4 |  |
| rlm_quiet | close | 3k+ bets | 59-73 | 44.7 | 1.5 | -6.9 |  |
| rlm_quiet | close | <1k bets | 31-41 | 43.1 | -0.6 | -5.5 |  |
| rlm_quiet | close | pin $1-2k | 63-83 | 43.2 | -1.8 | -4.0 |  |
| rlm_quiet | close | pin $2k+ | 62-74 | 45.6 | 4.8 | 7.7 |  |
| rlm_quiet | close | pin limit <$1k | 29-28 | 50.9 | 2.2 | -1.9 |  |
| pin_move | close | 1-3k bets | 193-181 | 51.6 | 2.4 | 3.3 |  |
| pin_move | close | 3k+ bets | 80-101 | 44.2 | -6.5 | -17.0 |  |
| pin_move | close | <1k bets | 51-42 | 54.8 | 5.2 | 11.0 |  |
| pin_move | close | pin $1-2k | 143-146 | 49.5 | 0.1 | 0.3 |  |
| pin_move | close | pin $2k+ | 134-133 | 50.2 | 0.1 | -2.6 |  |
| pin_move | close | pin limit <$1k | 47-48 | 49.5 | -0.1 | -5.4 |  |
| money_delta | close | 1-3k bets | 88-113 | 43.8 | 0.2 | -8.9 |  |
| money_delta | close | 3k+ bets | 52-49 | 51.5 | 6.6 | 4.3 |  |
| money_delta | close | <1k bets | 19-32 | 37.3 | -7.2 | -17.7 |  |
| money_delta | close | pin $1-2k | 64-59 | 52.0 | 5.9 | 4.8 |  |
| money_delta | close | pin $2k+ | 45-56 | 44.6 | 3.2 | -4.5 |  |
| money_delta | close | pin limit <$1k | 17-24 | 41.5 | -7.0 | -20.5 |  |
| pin_rlm | close | 1-3k bets | 44-64 | 40.7 | -1.0 | -8.6 |  |
| pin_rlm | close | 3k+ bets | 22-29 | 43.1 | -0.3 | -14.6 |  |
| pin_rlm | close | <1k bets | 13-14 | 48.1 | 2.8 | 21.9 |  |
| pin_rlm | close | pin $1-2k | 36-43 | 45.6 | 1.3 | 8.7 |  |
| pin_rlm | close | pin $2k+ | 28-45 | 38.4 | -0.1 | -17.1 |  |
| pin_rlm | close | pin limit <$1k | 15-19 | 44.1 | -4.3 | -15.4 |  |
| follow_move | close | 1-3k bets | 285-310 | 47.9 | -1.3 | -5.4 |  |
| follow_move | close | 3k+ bets | 132-133 | 49.8 | 0.6 | -6.7 |  |
| follow_move | close | <1k bets | 92-80 | 53.5 | 3.9 | 0.6 |  |
| follow_move | close | pin $1-2k | 166-180 | 48.0 | -1.3 | -5.7 |  |
| follow_move | close | pin $2k+ | 163-156 | 51.1 | 1.5 | -0.6 |  |
| follow_move | close | pin limit <$1k | 63-57 | 52.5 | 2.9 | -0.1 |  |
| rlm_ratio | close | 1-3k bets | 75-108 | 41.0 | -1.6 | -8.2 |  |
| rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -1.7 | -15.0 |  |
| rlm_ratio | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| rlm_ratio | close | pin $1-2k | 51-55 | 48.1 | 3.5 | 8.7 |  |
| rlm_ratio | close | pin $2k+ | 27-43 | 38.6 | 0.4 | -15.9 |  |
| rlm_ratio | close | pin limit <$1k | 23-26 | 46.9 | -1.6 | -10.0 |  |
| money_level | close | 1-3k bets | 361-278 | 56.5 | 1.9 | -3.5 |  |
| money_level | close | 3k+ bets | 154-151 | 50.5 | -3.7 | -12.0 |  |
| money_level | close | <1k bets | 109-66 | 62.3 | 7.5 | 2.4 |  |
| money_level | close | pin $1-2k | 193-176 | 52.3 | -1.0 | -8.2 |  |
| money_level | close | pin $2k+ | 186-159 | 53.9 | -1.7 | -10.0 |  |
| money_level | close | pin limit <$1k | 67-61 | 52.3 | 1.4 | -1.0 |  |
| sharp_gap | close | 1-3k bets | 283-323 | 46.7 | -1.1 | -8.4 |  |
| sharp_gap | close | 3k+ bets | 129-162 | 44.3 | -3.6 | -13.6 |  |
| sharp_gap | close | <1k bets | 87-76 | 53.4 | 5.2 | 2.7 |  |
| sharp_gap | close | pin $1-2k | 169-179 | 48.6 | 0.5 | -3.1 |  |
| sharp_gap | close | pin $2k+ | 149-182 | 45.0 | -2.0 | -11.4 |  |
| sharp_gap | close | pin limit <$1k | 58-62 | 48.3 | -1.0 | -7.6 |  |
| money_moving | close | 1-3k bets | 293-318 | 48.0 | -0.1 | -6.3 |  |
| money_moving | close | 3k+ bets | 133-159 | 45.5 | -2.9 | -12.5 |  |
| money_moving | close | <1k bets | 86-75 | 53.4 | 5.4 | 3.2 |  |
| money_moving | close | pin $1-2k | 173-176 | 49.6 | 1.2 | -1.7 |  |
| money_moving | close | pin $2k+ | 154-178 | 46.4 | -0.7 | -9.2 |  |
| money_moving | close | pin limit <$1k | 62-63 | 49.6 | 0.2 | -5.2 |  |
| pin_value | close | 1-3k bets | 148-119 | 55.4 | 5.6 | 8.1 |  |
| pin_value | close | 3k+ bets | 42-63 | 40.0 | -10.1 | -24.3 |  |
| pin_value | close | <1k bets | 34-34 | 50.0 | 2.1 | -0.1 |  |
| pin_value | close | pin $1-2k | 104-103 | 50.2 | 0.8 | -3.0 |  |
| pin_value | close | pin $2k+ | 73-71 | 50.7 | 1.4 | 2.0 |  |
| pin_value | close | pin limit <$1k | 49-43 | 53.3 | 3.1 | 1.3 |  |
| consensus_gap | close | 1-3k bets | 118-84 | 58.4 | 5.6 | 4.2 |  |
| consensus_gap | close | 3k+ bets | 49-49 | 50.0 | -5.3 | -14.5 |  |
| consensus_gap | close | <1k bets | 32-22 | 59.3 | 8.1 | 2.8 |  |
| consensus_gap | close | pin $1-2k | 54-43 | 55.7 | 3.2 | 4.3 |  |
| consensus_gap | close | pin $2k+ | 82-50 | 62.1 | 5.9 | 8.2 |  |
| consensus_gap | close | pin limit <$1k | 14-14 | 50.0 | 1.0 | -4.6 |  |
| follow_move+pin_move | close | 1-3k bets | 132-146 | 47.5 | -1.4 | -5.5 |  |
| money_delta+money_moving | close | 1-3k bets | 73-91 | 44.5 | 2.0 | -5.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 73-90 | 44.8 | 2.3 | -5.2 |  |
| money_moving+sharp_gap | close | 1-3k bets | 277-309 | 47.3 | -0.6 | -6.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 77-44 | 63.6 | 5.4 | 0.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 106-151 | 41.2 | -2.1 | -4.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 51-74 | 40.8 | -3.2 | -7.3 |  |
| consensus_gap+follow_move | close | 1-3k bets | 36-27 | 57.1 | 6.4 | 4.3 |  |
| follow_move+money_level | close | 1-3k bets | 132-106 | 55.5 | 0.6 | -3.7 |  |
| money_level+money_moving | close | 1-3k bets | 196-171 | 53.4 | 1.5 | -3.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 188-171 | 52.4 | 0.7 | -5.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 42-40 | 51.2 | 1.4 | -4.4 |  |
| consensus_gap+pin_move | close | 1-3k bets | 34-15 | 69.4 | 19.3 | 43.2 |  |
| consensus_gap+pin_value | close | 1-3k bets | 41-31 | 56.9 | 7.9 | 7.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 42-42 | 50.0 | 0.4 | -6.8 |  |
| follow_move+money_moving | close | 1-3k bets | 154-180 | 46.1 | -1.7 | -6.9 |  |
| follow_move+pin_value | close | 1-3k bets | 49-36 | 57.6 | 7.2 | 20.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 154-183 | 45.7 | -2.1 | -8.0 |  |
| money_level+pin_move | close | 1-3k bets | 88-58 | 60.3 | 7.1 | 8.3 |  |
| money_level+pin_value | close | 1-3k bets | 72-53 | 57.6 | 7.5 | 6.7 |  |
| money_moving+pin_move | close | 1-3k bets | 99-91 | 52.1 | 4.5 | 4.7 |  |
| money_moving+pin_value | close | 1-3k bets | 61-54 | 53.0 | 4.2 | -0.2 |  |
| pin_move+pin_value | close | 1-3k bets | 57-49 | 53.8 | 2.7 | 1.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 96-97 | 49.7 | 2.3 | 0.1 |  |
| pin_value+sharp_gap | close | 1-3k bets | 60-57 | 51.3 | 2.3 | -3.5 |  |
| follow_move+money_delta | close | 1-3k bets | 54-74 | 42.2 | -1.7 | -12.3 |  |
| money_delta+pin_move | close | 1-3k bets | 36-39 | 48.0 | 3.9 | -5.1 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 33-53 | 38.4 | -3.7 | -16.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 75-108 | 41.0 | -1.6 | -8.2 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 54-88 | 38.0 | -3.9 | -9.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 74-102 | 42.0 | -0.7 | -5.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 42-80 | 34.4 | -6.5 | -14.9 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 53-91 | 36.8 | -5.2 | -12.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 75-108 | 41.0 | -1.6 | -8.2 |  |
| money_delta+money_level | close | 1-3k bets | 26-22 | 54.2 | 7.4 | 6.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 8-13 | 38.1 | -2.2 | -17.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 11-9 | 55.0 | 13.8 | 15.5 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 40-59 | 40.4 | -1.6 | -13.6 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 7-4 | 63.6 | 22.4 | 43.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 12-11 | 52.2 | 6.6 | 2.7 |  |
| money_moving+pin_rlm | close | 1-3k bets | 44-59 | 42.7 | 0.7 | -4.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 44-64 | 40.7 | -1.0 | -8.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 25-21 | 54.3 | 8.0 | 5.4 |  |
| consensus_gap+money_delta | close | 1-3k bets | 10-7 | 58.8 | 18.1 | 17.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 38-55 | 40.9 | -0.9 | -7.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 25-33 | 43.1 | 1.9 | -13.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 42-53 | 44.2 | 1.6 | -0.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 40-48 | 45.5 | 2.5 | 1.8 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 23-44 | 34.3 | -6.2 | -14.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 38-55 | 40.9 | -0.9 | -7.1 |  |
| money_delta+pin_value | close | 1-3k bets | 16-11 | 59.3 | 11.6 | 14.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 12-16 | 42.9 | -5.6 | 18.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 10-10 | 50.0 | 1.6 | -3.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 7-11 | 38.9 | -9.0 | -23.4 |  |
| money_level+money_moving | close | 3k+ bets | 70-84 | 45.5 | -6.7 | -15.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 65-84 | 43.6 | -8.1 | -17.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 128-157 | 44.9 | -3.2 | -12.7 |  |
| follow_move+money_delta | close | 3k+ bets | 27-30 | 47.4 | 3.3 | -3.4 |  |
| follow_move+money_level | close | 3k+ bets | 51-47 | 52.0 | -3.6 | -15.3 |  |
| follow_move+money_moving | close | 3k+ bets | 69-81 | 46.0 | -2.1 | -13.2 |  |
| follow_move+pin_move | close | 3k+ bets | 66-78 | 45.8 | -4.4 | -13.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 19-25 | 43.2 | 0.4 | -13.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -1.7 | -15.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 66-81 | 44.9 | -2.5 | -12.8 |  |
| money_delta+money_level | close | 3k+ bets | 10-11 | 47.6 | -1.6 | -1.0 |  |
| money_delta+money_moving | close | 3k+ bets | 40-38 | 51.3 | 7.1 | 4.4 |  |
| money_delta+pin_move | close | 3k+ bets | 18-22 | 45.0 | -2.4 | -13.4 |  |
| money_delta+pin_rlm | close | 3k+ bets | 14-13 | 51.9 | 6.2 | 1.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 17-17 | 50.0 | 7.7 | 3.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-38 | 51.3 | 7.1 | 4.4 |  |
| money_level+pin_move | close | 3k+ bets | 26-41 | 38.8 | -17.2 | -35.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-5 | 16.7 | -35.1 | -67.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -19.7 | -42.3 |  |
| money_moving+pin_move | close | 3k+ bets | 38-57 | 40.0 | -9.3 | -25.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 22-27 | 44.9 | 1.4 | -11.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 31-44 | 41.3 | -2.0 | -16.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 20-24 | 45.5 | 0.3 | -11.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 18-24 | 42.9 | -1.6 | -16.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 36-58 | 38.3 | -10.6 | -26.7 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 19-25 | 43.2 | 0.4 | -13.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 22-29 | 43.1 | -0.3 | -14.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 32-45 | 41.6 | -1.7 | -15.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 35-28 | 55.6 | -3.9 | -8.7 |  |
| consensus_gap+money_moving | close | 3k+ bets | 21-32 | 39.6 | -12.7 | -27.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 20-33 | 37.7 | -13.9 | -29.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 59-73 | 44.7 | 1.5 | -6.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 31-39 | 44.3 | 0.2 | -8.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 20-20 | 50.0 | 8.3 | 4.3 |  |
| money_level+pin_value | close | 3k+ bets | 19-35 | 35.2 | -16.0 | -33.7 |  |
| money_moving+pin_value | close | 3k+ bets | 25-34 | 42.4 | -8.2 | -20.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-36 | 41.0 | -9.9 | -22.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-20 | 50.0 | -3.9 | -15.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 14-16 | 46.7 | -3.8 | -11.4 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 34-44 | 43.6 | -0.0 | -12.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 35-44 | 44.3 | 0.8 | -10.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | -1.7 | -20.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 25-36 | 41.0 | -1.2 | -15.4 |  |
| pin_move+pin_value | close | 3k+ bets | 25-32 | 43.9 | -6.6 | -17.1 |  |
| follow_move+pin_value | close | 3k+ bets | 20-24 | 45.5 | -4.5 | -14.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-5 | 54.5 | 8.8 | 12.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 19-19 | 50.0 | -3.8 | -12.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 6-8 | 42.9 | -0.9 | -17.9 |  |
| money_delta+pin_value | close | 3k+ bets | 11-7 | 61.1 | 8.5 | 16.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 9-11 | 45.0 | -4.5 | -14.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 4-6 | 40.0 | -6.5 | -24.0 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-6 | 33.3 | -9.4 | -36.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 8-6 | 57.1 | 5.8 | 8.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 6-5 | 54.5 | 4.7 | 3.6 |  |
| consensus_gap+money_level | close | <1k bets | 24-6 | 80.0 | 21.6 | 23.0 |  |
| consensus_gap+money_moving | close | <1k bets | 11-9 | 55.0 | 5.8 | 7.6 |  |
| consensus_gap+pin_value | close | <1k bets | 10-11 | 47.6 | 1.2 | 6.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 12-10 | 54.5 | 5.3 | 4.3 |  |
| follow_move+pin_move | close | <1k bets | 39-30 | 56.5 | 6.7 | 16.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 31-41 | 43.1 | -0.6 | -5.5 |  |
| money_level+money_moving | close | <1k bets | 55-33 | 62.5 | 10.2 | 7.5 |  |
| money_level+pin_value | close | <1k bets | 18-15 | 54.5 | 6.4 | 2.4 |  |
| money_level+sharp_gap | close | <1k bets | 56-34 | 62.2 | 9.6 | 6.6 |  |
| money_moving+pin_value | close | <1k bets | 15-14 | 51.7 | 5.1 | 10.8 |  |
| money_moving+sharp_gap | close | <1k bets | 84-73 | 53.5 | 5.7 | 4.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 14-10 | 58.3 | 11.9 | 46.1 |  |
| pin_value+sharp_gap | close | <1k bets | 15-14 | 51.7 | 5.1 | 10.8 |  |
| follow_move+money_moving | close | <1k bets | 50-36 | 58.1 | 10.2 | 15.9 |  |
| follow_move+sharp_gap | close | <1k bets | 49-36 | 57.6 | 9.5 | 16.2 |  |
| money_level+pin_move | close | <1k bets | 30-22 | 57.7 | 5.9 | 5.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 22-17 | 56.4 | 13.0 | 29.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 22-16 | 57.9 | 14.2 | 32.7 |  |
| follow_move+money_delta | close | <1k bets | 13-19 | 40.6 | -5.2 | -18.7 |  |
| follow_move+pin_rlm | close | <1k bets | 12-13 | 48.0 | 2.3 | 24.1 |  |
| follow_move+pin_value | close | <1k bets | 13-8 | 61.9 | 13.2 | 17.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| money_delta+money_moving | close | <1k bets | 14-27 | 34.1 | -8.4 | -21.0 |  |
| money_delta+pin_move | close | <1k bets | 4-11 | 26.7 | -19.4 | -40.8 |  |
| money_delta+pin_rlm | close | <1k bets | 3-11 | 21.4 | -22.5 | -49.9 |  |
| money_delta+pin_value | close | <1k bets | 5-2 | 71.4 | 25.4 | 87.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 8-10 | 44.4 | 2.0 | -7.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 8-16 | 33.3 | -10.4 | -31.0 |  |
| money_delta+sharp_gap | close | <1k bets | 14-27 | 34.1 | -8.4 | -21.0 |  |
| money_moving+pin_move | close | <1k bets | 29-24 | 54.7 | 7.0 | 18.4 |  |
| money_moving+pin_rlm | close | <1k bets | 13-14 | 48.1 | 2.8 | 21.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| pin_move+pin_rlm | close | <1k bets | 13-13 | 50.0 | 4.2 | 26.6 |  |
| pin_move+pin_value | close | <1k bets | 16-16 | 50.0 | 0.8 | -5.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 12-12 | 50.0 | 3.8 | 29.2 |  |
| pin_move+sharp_gap | close | <1k bets | 29-24 | 54.7 | 7.0 | 18.4 |  |
| pin_rlm+pin_value | close | <1k bets | 4-2 | 66.7 | 18.0 | 28.6 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 10-5 | 66.7 | 23.1 | 81.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 12-13 | 48.0 | 2.3 | 24.1 |  |
| pin_rlm+sharp_gap | close | <1k bets | 13-14 | 48.1 | 2.8 | 21.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 6-3 | 66.7 | 17.1 | 28.1 |  |
| pin_value+rlm_ratio | close | <1k bets | 3-2 | 60.0 | 11.3 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 18-15 | 54.5 | 11.6 | 29.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| consensus_gap+follow_move | close | <1k bets | 11-2 | 84.6 | 28.6 | 39.3 |  |
| consensus_gap+pin_move | close | <1k bets | 5-4 | 55.6 | 3.9 | -0.0 |  |
| follow_move+money_level | close | <1k bets | 46-22 | 67.6 | 12.0 | 12.4 |  |
| money_delta+money_level | close | <1k bets | 3-7 | 30.0 | -16.3 | -35.4 |  |
| money_level+pin_rlm | close | <1k bets | 2-7 | 22.2 | -26.8 | -57.6 |  |
| money_level+rlm_ratio | close | <1k bets | 5-8 | 38.5 | -8.8 | -27.2 |  |
| consensus_gap+money_delta | close | <1k bets | 4-2 | 66.7 | 20.6 | 85.2 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 51.3 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-2 | 33.3 | -4.7 | -36.4 |  |
| money_delta+money_moving | close | pin $1-2k | 46-43 | 51.7 | 7.3 | 6.1 |  |
| money_delta+sharp_gap | close | pin $1-2k | 46-43 | 51.7 | 7.3 | 6.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 165-170 | 49.3 | 1.1 | -1.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 20-13 | 60.6 | 7.8 | 8.4 |  |
| consensus_gap+money_level | close | pin $1-2k | 35-22 | 61.4 | 4.9 | 1.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 18-22 | 45.0 | -3.7 | -7.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 21-15 | 58.3 | 7.7 | 18.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 27-24 | 52.9 | 4.3 | 6.6 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 18-22 | 45.0 | -3.7 | -7.0 |  |
| follow_move+money_level | close | pin $1-2k | 77-67 | 53.5 | 0.0 | -5.4 |  |
| follow_move+money_moving | close | pin $1-2k | 99-100 | 49.7 | 1.7 | 1.7 |  |
| follow_move+pin_move | close | pin $1-2k | 97-120 | 44.7 | -4.1 | -7.6 |  |
| follow_move+pin_value | close | pin $1-2k | 37-39 | 48.7 | -0.8 | -7.8 |  |
| follow_move+sharp_gap | close | pin $1-2k | 100-102 | 49.5 | 1.3 | 1.2 |  |
| money_level+money_moving | close | pin $1-2k | 106-99 | 51.7 | 0.5 | -6.0 |  |
| money_level+pin_move | close | pin $1-2k | 63-58 | 52.1 | -0.1 | -5.2 |  |
| money_level+pin_value | close | pin $1-2k | 54-45 | 54.5 | 4.8 | 0.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 102-100 | 50.5 | -0.5 | -7.6 |  |
| money_moving+pin_move | close | pin $1-2k | 79-75 | 51.3 | 2.8 | 7.1 |  |
| money_moving+pin_value | close | pin $1-2k | 45-42 | 51.7 | 3.3 | 1.7 |  |
| pin_move+pin_value | close | pin $1-2k | 40-49 | 44.9 | -5.5 | -15.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 78-81 | 49.1 | 1.0 | 3.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 45-42 | 51.7 | 3.3 | 1.7 |  |
| follow_move+money_delta | close | pin $1-2k | 40-40 | 50.0 | 3.7 | -2.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 63-83 | 43.2 | -1.8 | -4.0 |  |
| money_delta+pin_move | close | pin $1-2k | 31-26 | 54.4 | 8.0 | 7.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 24-28 | 46.2 | 1.4 | -9.1 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 42-54 | 43.8 | -1.8 | 2.6 |  |
| follow_move+pin_rlm | close | pin $1-2k | 33-39 | 45.8 | 1.2 | 11.2 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 51-55 | 48.1 | 3.5 | 8.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 36-39 | 48.0 | 3.1 | 14.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 34-37 | 47.9 | 2.7 | 15.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 22-30 | 42.3 | -1.3 | 12.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 33-39 | 45.8 | 1.2 | 11.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 36-43 | 45.6 | 1.3 | 8.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 30-40 | 42.9 | -0.6 | 6.2 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 40-46 | 46.5 | 2.3 | 8.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 51-55 | 48.1 | 3.5 | 8.7 |  |
| money_delta+money_level | close | pin $1-2k | 16-13 | 55.2 | 7.2 | 7.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 21-21 | 50.0 | 5.8 | -0.4 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 27-27 | 50.0 | 5.5 | -1.0 |  |
| money_level+pin_rlm | close | pin $1-2k | 8-9 | 47.1 | 1.3 | -7.3 |  |
| money_level+rlm_ratio | close | pin $1-2k | 14-11 | 56.0 | 9.6 | 8.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 36-38 | 48.6 | 3.8 | 16.1 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 51-51 | 50.0 | 5.1 | 12.9 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 40-46 | 46.5 | 2.4 | 8.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 4-5 | 44.4 | 1.7 | -9.9 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 11-19 | 36.7 | -12.2 | -28.0 |  |
| money_delta+pin_value | close | pin $1-2k | 13-9 | 59.1 | 12.3 | 30.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 7-3 | 70.0 | 28.0 | 75.5 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 4-2 | 66.7 | 25.5 | 38.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 7-8 | 46.7 | -1.8 | -7.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 8-8 | 50.0 | 2.2 | -2.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 3-1 | 75.0 | 33.6 | 59.7 |  |
| follow_move+pin_move | close | pin $2k+ | 108-104 | 50.9 | 0.9 | -3.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 57-32 | 64.0 | 3.6 | -0.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 62-74 | 45.6 | 4.8 | 7.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 43-53 | 44.8 | 2.8 | -0.7 |  |
| money_level+money_moving | close | pin $2k+ | 98-102 | 49.0 | -2.7 | -10.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 94-104 | 47.5 | -4.2 | -12.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 149-177 | 45.7 | -1.3 | -10.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 27-21 | 56.2 | 7.2 | 5.7 |  |
| follow_move+money_level | close | pin $2k+ | 68-53 | 56.2 | -1.8 | -9.7 |  |
| follow_move+money_moving | close | pin $2k+ | 71-87 | 44.9 | -2.2 | -13.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 67-87 | 43.5 | -3.5 | -15.5 |  |
| money_level+pin_move | close | pin $2k+ | 54-43 | 55.7 | -1.5 | -7.6 |  |
| money_moving+pin_move | close | pin $2k+ | 58-70 | 45.3 | -1.9 | -12.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 57-72 | 44.2 | -3.1 | -13.6 |  |
| money_delta+money_level | close | pin $2k+ | 13-9 | 59.1 | 14.0 | 24.7 |  |
| money_delta+money_moving | close | pin $2k+ | 39-52 | 42.9 | 2.2 | -7.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 39-52 | 42.9 | 2.2 | -7.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 30-30 | 50.0 | -2.3 | -5.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 29-31 | 48.3 | -4.0 | -7.7 |  |
| money_level+pin_value | close | pin $2k+ | 29-37 | 43.9 | -6.0 | -18.4 |  |
| money_moving+pin_value | close | pin $2k+ | 32-38 | 45.7 | -3.6 | -14.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 32-41 | 43.8 | -5.9 | -17.8 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 6-7 | 46.2 | 2.0 | 0.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 2-7 | 22.2 | -25.9 | -55.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 28-43 | 39.4 | 1.1 | -14.7 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 28-45 | 38.4 | -0.1 | -17.1 |  |
| follow_move+money_delta | close | pin $2k+ | 20-32 | 38.5 | -1.9 | -18.2 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 27-43 | 38.6 | 0.4 | -15.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 14-25 | 35.9 | -2.4 | -22.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 27-42 | 39.1 | 1.1 | -14.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 27-43 | 38.6 | 0.4 | -15.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 5-8 | 38.5 | -6.7 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 29-15 | 65.9 | 9.7 | 11.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 31-18 | 63.3 | 9.9 | 19.0 |  |
| follow_move+pin_value | close | pin $2k+ | 26-16 | 61.9 | 10.9 | 39.0 |  |
| pin_move+pin_value | close | pin $2k+ | 36-28 | 56.2 | 5.0 | 5.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 23-36 | 39.0 | 1.8 | -14.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 23-36 | 39.0 | 1.8 | -14.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 9-4 | 69.2 | 19.8 | 105.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 28-40 | 41.2 | 2.4 | -9.5 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 27-40 | 40.3 | 1.1 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 16-23 | 41.0 | 2.6 | -10.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 20-32 | 38.5 | 2.1 | -13.5 |  |
| money_delta+pin_move | close | pin $2k+ | 19-32 | 37.3 | -5.8 | -24.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 15-26 | 36.6 | -2.9 | -23.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 24-32 | 42.9 | 3.3 | -8.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 23-29 | 44.2 | 4.9 | -6.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 19-30 | 38.8 | 2.2 | -14.4 |  |
| consensus_gap+money_delta | close | pin $2k+ | 6-4 | 60.0 | 13.7 | 24.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 5-6 | 45.5 | 5.5 | -0.2 |  |
| money_delta+pin_value | close | pin $2k+ | 10-7 | 58.8 | 6.4 | 11.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-5 | 50.0 | 8.2 | 9.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 6-2 | 75.0 | 24.0 | 41.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-5 | 58.3 | 7.5 | 10.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 7-5 | 58.3 | 10.1 | 11.5 |  |
| consensus_gap+money_level | close | pin limit <$1k | 6-7 | 46.2 | -5.0 | -12.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 8-10 | 44.4 | -3.8 | -15.1 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 12-13 | 48.0 | -1.5 | -8.8 |  |
| follow_move+money_level | close | pin limit <$1k | 29-25 | 53.7 | 3.1 | 1.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 41-41 | 50.0 | 0.7 | -4.2 |  |
| follow_move+pin_value | close | pin limit <$1k | 19-14 | 57.6 | 7.5 | 9.5 |  |
| money_level+money_moving | close | pin limit <$1k | 35-35 | 50.0 | -0.3 | -4.8 |  |
| money_level+pin_value | close | pin limit <$1k | 26-22 | 54.2 | 3.2 | 2.8 |  |
| money_moving+pin_value | close | pin limit <$1k | 24-23 | 51.1 | 1.3 | -3.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 32-33 | 49.2 | -0.1 | -5.6 |  |
| money_level+pin_move | close | pin limit <$1k | 27-23 | 54.0 | 3.7 | 2.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 57-59 | 49.1 | -0.2 | -6.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 22-21 | 51.2 | 1.1 | -2.6 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 29-28 | 50.9 | 2.2 | -1.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 29-30 | 49.2 | -0.1 | -6.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 4-2 | 66.7 | 20.2 | 28.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 6-5 | 54.5 | 6.4 | 4.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-2 | 50.0 | 5.3 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.7 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 4.0 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 8-11 | 42.1 | -6.1 | -19.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 10-17 | 37.0 | -11.2 | -28.9 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 13-18 | 41.9 | -6.5 | -19.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 23-26 | 46.9 | -1.6 | -10.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 40-40 | 50.0 | 0.7 | -4.3 |  |
| money_delta+money_moving | close | pin limit <$1k | 14-19 | 42.4 | -5.9 | -18.6 |  |
| money_delta+pin_move | close | pin limit <$1k | 8-14 | 36.4 | -11.7 | -30.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 6-10 | 37.5 | -10.2 | -27.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 6-5 | 54.5 | 7.3 | 5.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 8-15 | 34.8 | -13.3 | -33.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 14-19 | 42.4 | -5.9 | -18.6 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 15-19 | 44.1 | -4.3 | -15.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 17-17 | 50.0 | 1.6 | -3.7 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 22-25 | 46.8 | -1.8 | -10.2 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 15-19 | 44.1 | -4.3 | -15.4 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 11-16 | 40.7 | -7.6 | -21.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 13-18 | 41.9 | -6.5 | -19.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 26-29 | 47.3 | -1.8 | -9.7 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 6-10 | 37.5 | -10.3 | -27.6 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 13-18 | 41.9 | -6.5 | -19.4 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 15-19 | 44.1 | -4.3 | -15.4 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 14-16 | 46.7 | -1.6 | -10.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 17-17 | 50.0 | 1.6 | -3.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 23-26 | 46.9 | -1.6 | -10.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 9-4 | 69.2 | 20.1 | 31.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 7-7 | 50.0 | 1.1 | -4.6 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 5-7 | 41.7 | -7.2 | -20.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 23-25 | 47.9 | -1.8 | -9.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 31-34 | 47.7 | -2.6 | -9.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 5-6 | 45.5 | -3.2 | -13.3 |  |
| money_delta+money_level | close | pin limit <$1k | 1-11 | 8.3 | -40.3 | -83.7 |  |
| money_level+pin_rlm | close | pin limit <$1k | 5-7 | 41.7 | -7.5 | -20.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 6-9 | 40.0 | -9.0 | -23.4 |  |
| rlm_quiet | early | <1k bets | 30-37 | 44.8 | 5.6 | 27.3 | 1.05 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 17.3 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -15.3 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -15.9 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -30.6 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.9 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 6.4 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -32.7 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 314-309 | 50.4 | 1.0 | -2.1 | 0.16 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 5.3 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 14-22 | 38.9 | -9.6 | -23.5 | -0.08 |
| rlm_ratio | early | <1k bets | 13-17 | 43.3 | 1.7 | 51.8 | 0.67 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 28.6 | 37.6 | -0.43 |
| money_level | early | <1k bets | 83-68 | 55.0 | -2.5 | -12.7 | -0.54 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -22.5 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 11.5 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 65-70 | 48.1 | -1.8 | 1.6 | 0.19 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -36.6 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 13.9 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 56-47 | 54.4 | 5.2 | 16.3 | 0.54 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -56.0 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.1 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 23-23 | 50.0 | 0.5 | -5.4 | 0.19 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -15.1 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 18-12 | 60.0 | 9.9 | 13.7 | 0.14 |
| consensus_gap | early | <1k bets | 175-157 | 52.7 | 0.7 | -4.1 | 0.38 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 11.2 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 8-4 | 66.7 | 16.4 | 26.7 | 0.08 |
| follow_move+money_level | early | <1k bets | 31-20 | 60.8 | 3.4 | -10.1 | 0.01 |
| follow_move+sharp_gap | early | <1k bets | 29-28 | 50.9 | 2.8 | 24.3 | 0.69 |
| money_level+sharp_gap | early | <1k bets | 43-40 | 51.8 | -3.9 | -14.8 | -0.35 |
| follow_move+money_moving | early | <1k bets | 25-21 | 54.3 | 6.4 | 38.8 | 0.78 |
| money_level+money_moving | early | <1k bets | 27-18 | 60.0 | 4.5 | 0.1 | 0.21 |
| consensus_gap+money_level | early | <1k bets | 28-20 | 58.3 | -2.7 | -12.3 | -0.69 |
| follow_move+rlm_quiet | early | <1k bets | 30-37 | 44.8 | 5.6 | 27.3 | 1.05 |
| follow_move+rlm_ratio | early | <1k bets | 13-17 | 43.3 | 1.7 | 51.8 | 0.67 |
| rlm_quiet+rlm_ratio | early | <1k bets | 11-11 | 50.0 | 9.9 | 88.2 | 0.81 |
| rlm_quiet+sharp_gap | early | <1k bets | 12-14 | 46.2 | 5.3 | 66.6 | 1.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 13-17 | 43.3 | 1.7 | 51.8 | 0.67 |
| consensus_gap+follow_move | early | <1k bets | 28-24 | 53.8 | -1.2 | 4.4 | 0.94 |
| money_moving+rlm_quiet | early | <1k bets | 12-12 | 50.0 | 9.8 | 80.2 | 1.26 |
| money_moving+rlm_ratio | early | <1k bets | 10-7 | 58.8 | 18.0 | 126.9 | 1.78 |
| money_moving+sharp_gap | early | <1k bets | 33-31 | 51.6 | 4.1 | 26.3 | 0.73 |
| consensus_gap+money_moving | early | <1k bets | 12-7 | 63.2 | 10.7 | 47.8 | 1.34 |
| consensus_gap+sharp_gap | early | <1k bets | 18-19 | 48.6 | -6.1 | -0.1 | -0.29 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -21.0 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -11.1 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 20.9 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -15.7 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 6.4 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 20.9 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 6.4 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 5-5 | 50.0 | 0.8 | -4.1 | -0.3 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -6.0 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 10-3 | 76.9 | 28.2 | 45.4 | -0.15 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.6 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.5 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -21.8 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.0 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -35.0 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 59.3 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.1 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 33.9 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 33.9 | 326.7 | 1.33 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 1.3 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -46.7 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 17.3 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -55.8 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -33.8 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.9 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -56.0 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.9 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 28.3 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -26.0 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -67.3 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 22.4 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -14.5 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | -0.6 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -0.6 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 67.3 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 56.6 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -32.7 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -32.7 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -32.7 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -67.3 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -14.2 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 5-3 | 62.5 | 13.5 | 19.9 | -0.38 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.6 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 14.5 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 28.2 | 48.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 24.6 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -15.3 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 12.3 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -27.6 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 15.8 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.3 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 39.8 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -14.7 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -48.7 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 11.9 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 28.6 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.7 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 28.6 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 16.2 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.7 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 59.3 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.3 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.7 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 28.6 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.1 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 1.3 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -32.7 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -48.7 | -100.0 | 1.0 |
