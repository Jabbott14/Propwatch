# CBB scorecard

Generated 2026-12-06 00:36 UTC. 1378 graded games (61 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 694 on or after it (forward).**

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
sample ran **46.8% favourites** (n=1377) and **50.3% overs** (n=1378) and **71.2% moneyline favourites** (n=1234).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=694 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 36-46 | 43.9 | 38.5 | 5.4 | +19.48 | 23.8 | 0.83 | 46.3 | DROP: below break-even |
| pin_move | both | 9-23 | 28.1 | 50.8 | -22.6 | -15.09 | -47.2 | 0.28 | 43.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 4-5 | 44.4 | 36.9 | 7.5 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 625-579 | 51.9 | 49.5 | 2.4 | -9.06 | -0.8 | 0.1 | 38.7 | no edge shown yet |
| rlm_ratio | both | 15-20 | 42.9 | 40.0 | 2.9 | +18.14 | 51.8 | 0.58 | 54.3 | no edge shown yet |
| money_level | both | 102-78 | 56.7 | 58.0 | -1.3 | -17.8 | -9.9 | -0.4 | 34.4 | no edge shown yet |
| sharp_gap | both | 81-76 | 51.6 | 49.8 | 1.8 | +13.61 | 8.7 | 0.09 | 42.7 | no edge shown yet |
| money_moving | both | 68-54 | 55.7 | 48.9 | 6.8 | +25.03 | 20.5 | 0.46 | 47.5 | no edge shown yet |
| pin_value | both | 27-27 | 50.0 | 50.2 | -0.2 | -2.98 | -5.5 | 0.02 | 37.0 | no edge shown yet |
| consensus_gap | both | 322-299 | 51.9 | 52.1 | -0.2 | -36.48 | -5.9 | 0.46 | 46.4 | no edge shown yet |
| follow_move+money_level | both | 39-22 | 63.9 | 58.0 | 5.9 | -2.4 | -3.9 | 0.12 | 37.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 36-31 | 53.7 | 47.7 | 6.0 | +19.95 | 29.8 | 0.5 | 44.8 | no edge shown yet |
| money_level+sharp_gap | both | 56-44 | 56.0 | 55.7 | 0.3 | -7.93 | -7.9 | -0.28 | 37.0 | no edge shown yet |
| follow_move+money_moving | both | 30-25 | 54.5 | 47.1 | 7.4 | +22.16 | 40.3 | 0.68 | 45.5 | no edge shown yet |
| money_level+money_moving | both | 35-21 | 62.5 | 55.5 | 7.0 | +2.37 | 4.2 | 0.25 | 42.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 34-21 | 61.8 | 62.7 | -0.9 | -3.71 | -6.7 | -0.58 | 29.1 | no edge shown yet |
| follow_move+rlm_quiet | both | 36-46 | 43.9 | 38.5 | 5.4 | +19.48 | 23.8 | 0.83 | 46.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 15-20 | 42.9 | 40.0 | 2.9 | +18.14 | 51.8 | 0.58 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-13 | 48.0 | 38.2 | 9.8 | +22.11 | 88.4 | 0.38 | 48.0 | keep collecting (25/30) |
| rlm_quiet+sharp_gap | both | 13-16 | 44.8 | 39.1 | 5.7 | +20.01 | 69.0 | 0.69 | 48.3 | keep collecting (29/30) |
| rlm_ratio+sharp_gap | both | 15-20 | 42.9 | 40.0 | 2.9 | +18.14 | 51.8 | 0.58 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 47-33 | 58.8 | 54.4 | 4.3 | +6.93 | 8.7 | 1.14 | 56.2 | no edge shown yet |
| money_moving+rlm_quiet | both | 14-15 | 48.3 | 39.8 | 8.5 | +21.85 | 75.3 | 0.94 | 48.3 | keep collecting (29/30) |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 38.5 | 16.5 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 44-35 | 55.7 | 47.4 | 8.3 | +27.2 | 34.4 | 0.54 | 49.4 | no edge shown yet |
| consensus_gap+money_moving | both | 14-8 | 63.6 | 54.2 | 9.4 | +9.36 | 42.5 | 1.15 | 59.1 | keep collecting (22/30) |
| consensus_gap+sharp_gap | both | 21-20 | 51.2 | 56.2 | -4.9 | +0.43 | 1.0 | -0.34 | 36.6 | no edge shown yet |
| money_level+rlm_ratio | both | 3-7 | 30.0 | 44.3 | -14.3 | -3.96 | -39.6 | 1.06 | 70.0 | keep collecting (10/30) |
| follow_move+pin_move | both | 4-10 | 28.6 | 47.0 | -18.4 | -6.29 | -44.9 | 0.19 | 35.7 | keep collecting (14/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 38.2 | 21.8 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 40.0 | -15.0 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.9 | 7.5 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 38.2 | 21.8 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.9 | 7.5 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 7-7 | 50.0 | 50.0 | 0.0 | -0.59 | -4.2 | -0.64 | 21.4 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 2-3 | 40.0 | 54.9 | -14.9 | -1.14 | -22.8 | -0.42 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | both | 11-4 | 73.3 | 49.6 | 23.7 | +5.74 | 38.2 | -0.33 | 33.3 | keep collecting (15/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.7 | -13.3 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.2 | 3.9 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-12 | 25.0 | 50.5 | -25.5 | -8.28 | -51.7 | 0.51 | 50.0 | keep collecting (16/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.0 | 18.4 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.2 | -20.9 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 40.0 | 60.0 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 40.8 | -40.8 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 40.4 | 34.6 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.1 | 0.9 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 21-33 | 38.9 | 33.0 | 5.9 | +18.75 | 34.7 | 0.92 | 42.6 | DROP: below break-even |
| rlm_quiet | total | 15-13 | 53.6 | 49.1 | 4.4 | +0.72 | 2.6 | 0.64 | 53.6 | keep collecting (28/30) |
| pin_move | moneyline | 1-5 | 16.7 | 56.4 | -39.7 | -4.48 | -74.7 | 0.18 | 50.0 | keep collecting (6/30) |
| pin_move | spread | 1-8 | 11.1 | 48.6 | -37.4 | -7.06 | -78.4 | 0.11 | 22.2 | keep collecting (9/30) |
| pin_move | total | 7-10 | 41.2 | 49.9 | -8.8 | -3.55 | -20.9 | 0.41 | 52.9 | keep collecting (17/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.8 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 49.1 | 17.5 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 234-200 | 53.9 | 48.2 | 5.7 | +10.09 | 2.3 | -0.03 | 40.1 | no edge shown yet |
| follow_move | spread | 166-160 | 50.9 | 50.7 | 0.2 | -5.58 | -1.7 | 0.04 | 30.7 | no edge shown yet |
| follow_move | total | 225-219 | 50.7 | 49.9 | 0.7 | -13.57 | -3.1 | 0.27 | 43.2 | no edge shown yet |
| rlm_ratio | moneyline | 8-14 | 36.4 | 34.3 | 2.0 | +17.78 | 80.8 | 0.1 | 40.9 | keep collecting (22/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 7-5 | 58.3 | 49.1 | 9.2 | +1.36 | 11.4 | 1.08 | 75.0 | keep collecting (12/30) |
| money_level | moneyline | 59-41 | 59.0 | 63.8 | -4.8 | -19.84 | -19.8 | -0.52 | 34.0 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 42-36 | 53.8 | 50.7 | 3.2 | +2.1 | 2.7 | -0.29 | 34.6 | no edge shown yet |
| sharp_gap | moneyline | 41-45 | 47.7 | 49.6 | -1.9 | +8.32 | 9.7 | -0.23 | 43.0 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 54.3 | -54.3 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 40-29 | 58.0 | 50.1 | 7.9 | +7.29 | 10.6 | 0.39 | 40.6 | no edge shown yet |
| money_moving | moneyline | 32-31 | 50.8 | 47.9 | 2.9 | +15.21 | 24.1 | 0.61 | 54.0 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 54.3 | -54.3 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 36-21 | 63.2 | 49.9 | 13.3 | +11.81 | 20.7 | 0.19 | 38.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-2 | 0.0 | 69.2 | -69.2 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 12-14 | 46.2 | 48.7 | -2.5 | -3.59 | -13.8 | 0.15 | 30.8 | keep collecting (26/30) |
| pin_value | total | 15-11 | 57.7 | 50.2 | 7.5 | +2.61 | 10.0 | -0.27 | 38.5 | keep collecting (26/30) |
| consensus_gap | moneyline | 150-151 | 49.8 | 54.8 | -4.9 | -40.75 | -13.5 | 0.42 | 46.5 | no edge shown yet |
| consensus_gap | spread | 72-53 | 57.6 | 48.9 | 8.7 | +9.2 | 7.4 | 0.34 | 41.6 | no edge shown yet |
| consensus_gap | total | 100-95 | 51.3 | 50.0 | 1.3 | -4.93 | -2.5 | 0.6 | 49.2 | no edge shown yet |
| consensus_gap+money_level | moneyline | 28-16 | 63.6 | 65.7 | -2.0 | -4.09 | -9.3 | -0.66 | 31.8 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 21-33 | 38.9 | 33.0 | 5.9 | +18.75 | 34.7 | 0.92 | 42.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-14 | 36.4 | 34.3 | 2.0 | +17.78 | 80.8 | 0.1 | 40.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 17-17 | 50.0 | 45.5 | 4.5 | +16.68 | 49.0 | 0.11 | 35.3 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-10 | 41.2 | 33.1 | 8.1 | +20.56 | 120.9 | 0.27 | 41.2 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | moneyline | 7-11 | 38.9 | 33.0 | 5.9 | +19.56 | 108.7 | 0.55 | 44.4 | keep collecting (18/30) |
| rlm_ratio+sharp_gap | moneyline | 8-14 | 36.4 | 34.3 | 2.0 | +17.78 | 80.8 | 0.1 | 40.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 28-17 | 62.2 | 58.1 | 4.1 | +5.89 | 13.1 | 0.86 | 46.7 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 9-6 | 60.0 | 56.4 | 3.6 | +6.81 | 45.4 | 1.42 | 60.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 16-13 | 55.2 | 58.6 | -3.4 | +2.96 | 10.2 | -0.52 | 37.9 | keep collecting (29/30) |
| money_level+money_moving | moneyline | 16-11 | 59.3 | 60.7 | -1.4 | -4.86 | -18.0 | 0.55 | 48.1 | keep collecting (27/30) |
| money_level+sharp_gap | moneyline | 29-25 | 53.7 | 59.9 | -6.2 | -13.36 | -24.7 | -0.65 | 35.2 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 19-22 | 46.3 | 44.9 | 1.5 | +17.47 | 42.6 | 0.7 | 58.5 | no edge shown yet |
| follow_move+money_level | moneyline | 23-10 | 69.7 | 64.5 | 5.2 | -4.98 | -15.1 | -0.23 | 27.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 16-14 | 53.3 | 44.9 | 8.4 | +20.39 | 68.0 | 0.65 | 43.3 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 34.9 | 7.2 | +20.35 | 107.1 | 1.23 | 52.6 | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 33.6 | 16.4 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 38.5 | -18.5 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.8 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.8 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 40.4 | 34.6 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 30.8 | 69.2 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 54.3 | -54.3 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 47.4 | -47.4 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-1 | 83.3 | 48.6 | 34.8 | +3.24 | 54.0 | -0.17 | 16.7 | keep collecting (6/30) |
| follow_move+pin_move | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.06 | -51.4 | -0.25 | 0.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 1.75 | 75.0 | keep collecting (4/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 45.7 | 54.3 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 54.3 | -54.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 15-11 | 57.7 | 50.4 | 7.3 | +2.64 | 10.2 | 0.42 | 50.0 | keep collecting (26/30) |
| follow_move+sharp_gap | total | 19-13 | 59.4 | 49.8 | 9.5 | +4.28 | 13.4 | 0.78 | 53.1 | no edge shown yet |
| money_level+sharp_gap | total | 27-18 | 60.0 | 50.6 | 9.4 | +6.42 | 14.3 | 0.04 | 37.8 | no edge shown yet |
| follow_move+money_moving | total | 14-10 | 58.3 | 49.6 | 8.7 | +2.77 | 11.6 | 0.54 | 45.8 | keep collecting (24/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.6 | 17.3 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 15-13 | 53.6 | 49.1 | 4.4 | +0.72 | 2.6 | 0.64 | 53.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-5 | 58.3 | 49.1 | 9.2 | +1.36 | 11.4 | 1.08 | 75.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.1 | 13.4 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 49.1 | 5.4 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 7-5 | 58.3 | 49.1 | 9.2 | +1.36 | 11.4 | 1.08 | 75.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 6-4 | 60.0 | 49.1 | 10.9 | +1.5 | 15.0 | 0.4 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.1 | 30.9 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 3-5 | 37.5 | 49.6 | -12.1 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 17-14 | 54.8 | 49.7 | 5.1 | +1.3 | 4.2 | 1.45 | 67.7 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.7 | 3.8 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-7 | 41.7 | 50.3 | -8.6 | -2.53 | -21.1 | 0.08 | 33.3 | keep collecting (12/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.1 | 0.9 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.1 | 0.9 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.1 | 17.5 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.1 | 0.9 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.1 | 17.5 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 2-2 | 50.0 | 49.1 | 0.9 | -0.18 | -4.5 | 2.0 | 100.0 | keep collecting (4/30) |
| follow_move+pin_value | total | 6-4 | 60.0 | 50.0 | 10.0 | +1.5 | 15.0 | -0.7 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.3 | 16.4 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 6-3 | 66.7 | 50.3 | 16.4 | +2.5 | 27.7 | -0.44 | 44.4 | keep collecting (9/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 50.9 | -25.9 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.6 | 16.1 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-6 | 40.0 | 50.2 | -10.2 | -2.28 | -22.8 | 0.3 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.6 | 21.8 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.5 | 50.5 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.4 | -0.4 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 50.9 | -50.9 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.1 | 0.9 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 292-412 | 41.5 | 42.3 | -0.8 | -54.36 | -7.7 |  |  | DROP: below break-even |
| pin_move | both | 549-542 | 50.3 | 49.4 | 0.9 | -2.19 | -0.2 |  |  | no edge shown yet |
| money_delta | both | 290-348 | 45.5 | 43.4 | 2.0 | -7.28 | -1.1 |  |  | DROP: below break-even |
| pin_rlm | both | 143-184 | 43.7 | 41.3 | 2.4 | -4.84 | -1.5 |  |  | DROP: below break-even |
| follow_move | both | 835-862 | 49.2 | 49.5 | -0.3 | -101.66 | -6.0 |  |  | DROP: below break-even |
| rlm_ratio | both | 202-278 | 42.1 | 41.9 | 0.2 | -33.01 | -6.9 |  |  | DROP: below break-even |
| money_level | both | 1067-848 | 55.7 | 55.0 | 0.7 | -102.94 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 859-965 | 47.1 | 47.7 | -0.6 | -127.48 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 873-955 | 47.8 | 47.8 | -0.1 | -108.49 | -5.9 |  |  | DROP: below break-even |
| pin_value | both | 377-352 | 51.7 | 49.5 | 2.2 | +10.25 | 1.4 |  |  | no edge shown yet |
| consensus_gap | both | 325-266 | 55.0 | 53.7 | 1.3 | -15.84 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 400-415 | 49.1 | 49.2 | -0.1 | -20.91 | -2.6 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 217-282 | 43.5 | 42.0 | 1.5 | -9.3 | -1.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 217-281 | 43.6 | 42.0 | 1.6 | -8.3 | -1.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 848-942 | 47.4 | 47.7 | -0.3 | -110.55 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 220-131 | 62.7 | 59.8 | 2.8 | -4.9 | -1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 292-412 | 41.5 | 42.3 | -0.8 | -54.36 | -7.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 152-186 | 45.0 | 43.3 | 1.7 | +5.31 | 1.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 107-78 | 57.8 | 54.5 | 3.4 | -1.53 | -0.8 |  |  | no edge shown yet |
| follow_move+money_level | both | 409-327 | 55.6 | 55.5 | 0.0 | -41.99 | -5.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 554-499 | 52.6 | 52.2 | 0.4 | -57.82 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 543-501 | 52.0 | 52.1 | -0.1 | -66.47 | -6.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 126-132 | 48.8 | 50.6 | -1.8 | -12.38 | -4.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 86-67 | 56.2 | 52.4 | 3.8 | +11.05 | 7.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 103-94 | 52.3 | 48.9 | 3.4 | +10.49 | 5.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 126-136 | 48.1 | 50.4 | -2.3 | -16.24 | -6.2 |  |  | no edge shown yet |
| follow_move+money_moving | both | 435-491 | 47.0 | 47.6 | -0.6 | -60.79 | -6.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 133-110 | 54.7 | 50.4 | 4.4 | +18.27 | 7.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 430-494 | 46.5 | 47.4 | -0.9 | -65.29 | -7.1 |  |  | DROP: below break-even |
| money_level+pin_move | both | 255-231 | 52.5 | 53.5 | -1.0 | -25.95 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 182-177 | 50.7 | 50.4 | 0.3 | -18.87 | -5.3 |  |  | no edge shown yet |
| money_moving+pin_move | both | 287-304 | 48.6 | 47.7 | 0.9 | -4.82 | -0.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 175-168 | 51.0 | 49.1 | 1.9 | +4.23 | 1.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 167-159 | 51.2 | 50.3 | 0.9 | -10.67 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 282-311 | 47.6 | 47.5 | 0.0 | -14.93 | -2.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 173-173 | 50.0 | 49.2 | 0.8 | -2.59 | -0.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 149-202 | 42.5 | 43.6 | -1.1 | -37.36 | -10.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 99-120 | 45.2 | 44.4 | 0.8 | -10.41 | -4.8 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 86-141 | 37.9 | 40.9 | -3.0 | -35.59 | -15.7 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 202-278 | 42.1 | 41.9 | 0.2 | -33.01 | -6.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 161-234 | 40.8 | 41.3 | -0.5 | -28.66 | -7.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 200-271 | 42.5 | 41.9 | 0.5 | -28.63 | -6.1 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 129-204 | 38.7 | 40.1 | -1.4 | -28.66 | -8.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 160-236 | 40.4 | 41.3 | -0.9 | -31.47 | -7.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 202-278 | 42.1 | 41.9 | 0.2 | -33.01 | -6.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 67-68 | 49.6 | 46.7 | 2.9 | -1.95 | -1.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-34 | 38.2 | 41.4 | -3.3 | -13.13 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 20-21 | 48.8 | 40.7 | 8.1 | -0.69 | -1.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 98-146 | 40.2 | 41.0 | -0.9 | -29.01 | -11.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-20 | 45.9 | 42.1 | 3.8 | -2.18 | -5.9 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 33-34 | 49.3 | 46.2 | 3.1 | -2.71 | -4.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 143-177 | 44.7 | 41.4 | 3.3 | +2.16 | 0.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 143-184 | 43.7 | 41.3 | 2.4 | -4.84 | -1.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 53-60 | 46.9 | 46.1 | 0.8 | -9.79 | -8.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 32-31 | 50.8 | 41.0 | 9.8 | +18.1 | 28.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 119-147 | 44.7 | 41.5 | 3.2 | +3.62 | 1.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 72-104 | 40.9 | 40.5 | 0.4 | -18.01 | -10.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 138-146 | 48.6 | 42.7 | 5.9 | +26.66 | 9.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 120-135 | 47.1 | 42.8 | 4.2 | +14.53 | 5.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 77-113 | 40.5 | 39.8 | 0.7 | -2.68 | -1.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 119-147 | 44.7 | 41.5 | 3.2 | +3.62 | 1.4 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 61-41 | 59.8 | 47.4 | 12.4 | +28.15 | 27.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 42-40 | 51.2 | 49.2 | 2.0 | +8.21 | 10.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 32-24 | 57.1 | 48.9 | 8.3 | +5.22 | 9.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 36-29 | 55.4 | 48.0 | 7.4 | +3.85 | 5.9 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 88-203 | 30.2 | 31.4 | -1.1 | -34.3 | -11.8 |  |  | DROP: below break-even |
| rlm_quiet | spread | 63-57 | 52.5 | 52.0 | 0.5 | +1.59 | 1.3 |  |  | no edge shown yet |
| rlm_quiet | total | 141-152 | 48.1 | 49.2 | -1.1 | -21.65 | -7.4 |  |  | no edge shown yet |
| pin_move | moneyline | 146-147 | 49.8 | 46.9 | 2.9 | +25.36 | 8.7 |  |  | no edge shown yet |
| pin_move | spread | 201-188 | 51.7 | 50.8 | 0.9 | -4.8 | -1.2 |  |  | no edge shown yet |
| pin_move | total | 202-207 | 49.4 | 49.9 | -0.5 | -22.74 | -5.6 |  |  | no edge shown yet |
| money_delta | moneyline | 78-159 | 32.9 | 32.6 | 0.3 | -12.16 | -5.1 |  |  | DROP: below break-even |
| money_delta | spread | 78-80 | 49.4 | 50.5 | -1.2 | -9.1 | -5.8 |  |  | no edge shown yet |
| money_delta | total | 134-109 | 55.1 | 49.3 | 5.8 | +13.97 | 5.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 46-108 | 29.9 | 32.1 | -2.2 | -17.71 | -11.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 24-15 | 61.5 | 50.3 | 11.2 | +6.77 | 17.4 |  |  | no edge shown yet |
| pin_rlm | total | 73-61 | 54.5 | 49.2 | 5.2 | +6.1 | 4.5 |  |  | no edge shown yet |
| follow_move | moneyline | 285-315 | 47.5 | 48.1 | -0.6 | -58.41 | -9.7 |  |  | DROP: below break-even |
| follow_move | spread | 248-242 | 50.6 | 50.8 | -0.2 | -14.17 | -2.9 |  |  | no edge shown yet |
| follow_move | total | 302-305 | 49.8 | 49.8 | -0.1 | -29.09 | -4.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 59-148 | 28.5 | 31.8 | -3.3 | -34.02 | -16.4 |  |  | DROP: below break-even |
| rlm_ratio | spread | 29-28 | 50.9 | 50.5 | 0.3 | -1.67 | -2.9 |  |  | no edge shown yet |
| rlm_ratio | total | 114-102 | 52.8 | 49.3 | 3.5 | +2.68 | 1.2 |  |  | no edge shown yet |
| money_level | moneyline | 431-216 | 66.6 | 65.0 | 1.6 | -43.03 | -6.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 298-280 | 51.6 | 49.1 | 2.4 | -11.74 | -2.0 |  |  | no edge shown yet |
| money_level | total | 338-352 | 49.0 | 50.6 | -1.6 | -48.17 | -7.0 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 240-357 | 40.2 | 43.5 | -3.3 | -79.87 | -13.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 284-289 | 49.6 | 49.4 | 0.1 | -33.29 | -5.8 |  |  | no edge shown yet |
| sharp_gap | total | 335-319 | 51.2 | 49.9 | 1.3 | -14.32 | -2.2 |  |  | no edge shown yet |
| money_moving | moneyline | 248-346 | 41.8 | 44.0 | -2.2 | -65.27 | -11.0 |  |  | DROP: below break-even |
| money_moving | spread | 284-289 | 49.6 | 49.4 | 0.1 | -33.29 | -5.8 |  |  | no edge shown yet |
| money_moving | total | 341-320 | 51.6 | 49.9 | 1.7 | -9.93 | -1.5 |  |  | no edge shown yet |
| pin_value | moneyline | 18-32 | 36.0 | 41.6 | -5.6 | +12.89 | 25.8 |  |  | DROP: below break-even |
| pin_value | spread | 169-151 | 52.8 | 50.1 | 2.8 | -4.39 | -1.4 |  |  | no edge shown yet |
| pin_value | total | 190-169 | 52.9 | 50.2 | 2.8 | +1.75 | 0.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 174-139 | 55.6 | 57.2 | -1.6 | -21.54 | -6.9 |  |  | no edge shown yet |
| consensus_gap | spread | 66-56 | 54.1 | 49.4 | 4.7 | +0.89 | 0.7 |  |  | no edge shown yet |
| consensus_gap | total | 85-71 | 54.5 | 50.2 | 4.3 | +4.81 | 3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 140-64 | 68.6 | 66.9 | 1.7 | -7.73 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 116-126 | 47.9 | 46.5 | 1.4 | +7.99 | 3.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 88-203 | 30.2 | 31.4 | -1.1 | -34.3 | -11.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 49-77 | 38.9 | 31.4 | 7.5 | +18.97 | 15.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 58-46 | 55.8 | 57.7 | -2.0 | -12.81 | -12.3 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 170-96 | 63.9 | 64.7 | -0.8 | -27.89 | -10.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 233-340 | 40.7 | 43.5 | -2.8 | -65.27 | -11.4 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 124-189 | 39.6 | 42.7 | -3.1 | -42.29 | -13.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 119-191 | 38.4 | 42.3 | -3.9 | -45.78 | -14.8 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 155-111 | 58.3 | 59.7 | -1.4 | -28.58 | -10.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 149-115 | 56.4 | 59.3 | -2.9 | -34.8 | -13.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 59-148 | 28.5 | 31.8 | -3.3 | -34.02 | -16.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 49-128 | 27.7 | 31.0 | -3.4 | -25.66 | -14.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 58-144 | 28.7 | 31.8 | -3.1 | -31.74 | -15.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 44-122 | 26.5 | 30.8 | -4.3 | -24.94 | -15.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 49-128 | 27.7 | 31.0 | -3.4 | -25.52 | -14.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 59-148 | 28.5 | 31.8 | -3.3 | -34.02 | -16.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 56-70 | 44.4 | 51.5 | -7.1 | -12.1 | -9.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 5-22 | 18.5 | 32.2 | -13.7 | -15.52 | -57.5 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 5-15 | 25.0 | 30.8 | -5.8 | -8.04 | -40.2 |  |  | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 56-73 | 43.4 | 51.0 | -7.6 | -14.97 | -11.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-11 | 35.3 | 33.1 | 2.2 | -2.94 | -17.3 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | moneyline | 9-13 | 40.9 | 39.5 | 1.4 | -3.66 | -16.6 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | moneyline | 46-103 | 30.9 | 32.1 | -1.2 | -12.71 | -8.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 46-108 | 29.9 | 32.1 | -2.2 | -17.71 | -11.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 9-14 | 39.1 | 40.8 | -1.7 | +7.97 | 34.6 |  |  | keep collecting (23/30) |
| money_level+rlm_ratio | moneyline | 11-21 | 34.4 | 36.8 | -2.4 | -8.9 | -27.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 38-22 | 63.3 | 55.8 | 7.6 | +13.75 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 70-49 | 58.8 | 63.4 | -4.5 | -10.72 | -9.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | moneyline | 12-22 | 35.3 | 33.1 | 2.2 | +9.27 | 27.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 42-96 | 30.4 | 33.6 | -3.2 | -29.65 | -21.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 39-82 | 32.2 | 32.1 | 0.1 | -4.9 | -4.0 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 70-149 | 32.0 | 32.2 | -0.3 | -10.56 | -4.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 26-48 | 35.1 | 33.4 | 1.7 | -5.13 | -6.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 25-69 | 26.6 | 32.5 | -5.9 | -26.23 | -27.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 30-79 | 27.5 | 31.2 | -3.7 | -25.36 | -23.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 32-89 | 26.4 | 32.4 | -6.0 | -32.74 | -27.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 70-149 | 32.0 | 32.2 | -0.3 | -10.56 | -4.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 63-87 | 42.0 | 41.1 | 0.9 | +9.23 | 6.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 41-70 | 36.9 | 32.2 | 4.7 | +13.79 | 12.4 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 35-64 | 35.4 | 32.4 | 3.0 | +7.67 | 7.7 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 61-92 | 39.9 | 40.6 | -0.7 | +3.84 | 2.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 29-69 | 29.6 | 30.8 | -1.2 | -2.78 | -2.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 39-82 | 32.2 | 32.1 | 0.1 | -4.9 | -4.0 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +9.32 | 116.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | moneyline | 2-2 | 50.0 | 30.8 | 19.2 | +9.98 | 249.5 |  |  | keep collecting (4/30) |
| money_delta+money_level | moneyline | 17-18 | 48.6 | 38.5 | 10.1 | +2.7 | 7.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 6-10 | 37.5 | 59.6 | -22.1 | -6.36 | -39.8 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 6-10 | 37.5 | 47.6 | -10.1 | -4.39 | -27.4 |  |  | keep collecting (16/30) |
| money_delta+pin_value | moneyline | 5-8 | 38.5 | 30.8 | 7.6 | +10.98 | 84.5 |  |  | keep collecting (13/30) |
| money_moving+pin_value | moneyline | 8-15 | 34.8 | 39.2 | -4.4 | +9.63 | 41.9 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | moneyline | 8-17 | 32.0 | 41.6 | -9.6 | +7.63 | 30.5 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | moneyline | 1-5 | 16.7 | 30.8 | -14.2 | -3.62 | -60.3 |  |  | keep collecting (6/30) |
| pin_value+rlm_ratio | moneyline | 1-1 | 50.0 | 30.8 | 19.2 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| follow_move+pin_move | spread | 133-130 | 50.6 | 51.0 | -0.4 | -7.88 | -3.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 284-289 | 49.6 | 49.4 | 0.1 | -33.29 | -5.8 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 63-57 | 52.5 | 52.0 | 0.5 | +1.59 | 1.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 220-214 | 50.7 | 49.0 | 1.6 | -16.29 | -3.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 220-214 | 50.7 | 49.0 | 1.6 | -16.29 | -3.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 34-37 | 47.9 | 52.4 | -4.5 | -5.33 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 47-42 | 52.8 | 49.7 | 3.1 | -1.38 | -1.6 |  |  | no edge shown yet |
| follow_move+money_level | spread | 107-93 | 53.5 | 50.2 | 3.3 | +4.7 | 2.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 113-112 | 50.2 | 50.4 | -0.2 | -9.15 | -4.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 113-112 | 50.2 | 50.4 | -0.2 | -9.15 | -4.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 95-79 | 54.6 | 50.0 | 4.6 | +6.71 | 3.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 100-94 | 51.5 | 50.2 | 1.4 | -4.03 | -2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 100-94 | 51.5 | 50.2 | 1.4 | -4.03 | -2.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 25-20 | 55.6 | 49.5 | 6.0 | +2.58 | 5.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 49-52 | 48.5 | 50.2 | -1.7 | -7.62 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 49-52 | 48.5 | 50.2 | -1.7 | -7.62 | -7.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 29-28 | 50.9 | 48.7 | 2.2 | -3.09 | -5.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 26-28 | 48.1 | 49.2 | -1.1 | -5.59 | -10.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 26-28 | 48.1 | 49.2 | -1.1 | -5.59 | -10.4 |  |  | no edge shown yet |
| money_level+pin_value | spread | 76-71 | 51.7 | 49.1 | 2.6 | -5.47 | -3.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 74-79 | 48.4 | 49.5 | -1.2 | -15.0 | -9.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 74-79 | 48.4 | 49.5 | -1.2 | -15.0 | -9.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 35-38 | 47.9 | 51.4 | -3.4 | -5.83 | -8.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 29-28 | 50.9 | 50.5 | 0.3 | -1.67 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 11-11 | 50.0 | 50.8 | -0.8 | -0.86 | -3.9 |  |  | keep collecting (22/30) |
| money_moving+rlm_ratio | spread | 29-28 | 50.9 | 50.5 | 0.3 | -1.67 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 29-28 | 50.9 | 50.5 | 0.3 | -1.67 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 52-36 | 59.1 | 51.0 | 8.1 | +9.61 | 10.9 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 76-66 | 53.5 | 51.0 | 2.5 | +0.19 | 0.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 21-22 | 48.8 | 50.5 | -1.7 | -3.76 | -8.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-9 | 65.4 | 50.7 | 14.7 | +5.76 | 22.1 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 4-2 | 66.7 | 54.3 | 12.3 | +1.51 | 25.2 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | spread | 10-9 | 52.6 | 53.0 | -0.3 | -0.16 | -0.8 |  |  | keep collecting (19/30) |
| money_delta+rlm_quiet | spread | 14-21 | 40.0 | 51.9 | -11.9 | -7.99 | -22.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 19-21 | 47.5 | 51.5 | -4.0 | -3.71 | -9.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.4 | 1.9 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 19-21 | 47.5 | 51.5 | -4.0 | -3.71 | -9.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 7-5 | 58.3 | 51.4 | 6.9 | +1.13 | 9.4 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 27-27 | 50.0 | 51.1 | -1.1 | -2.53 | -4.7 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 26-15 | 63.4 | 50.3 | 13.1 | +7.97 | 19.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 24-15 | 61.5 | 50.3 | 11.2 | +6.77 | 17.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 24-15 | 61.5 | 50.3 | 11.2 | +6.77 | 17.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 12-6 | 66.7 | 51.0 | 15.7 | +4.58 | 25.5 |  |  | keep collecting (18/30) |
| pin_rlm+sharp_gap | spread | 24-15 | 61.5 | 50.3 | 11.2 | +6.77 | 17.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 52.6 | 27.4 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 17-16 | 51.5 | 50.1 | 1.4 | -0.54 | -1.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 20-14 | 58.8 | 50.0 | 8.8 | +4.16 | 12.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 8-3 | 72.7 | 50.4 | 22.3 | +4.03 | 36.7 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | spread | 16-10 | 61.5 | 50.0 | 11.5 | +4.69 | 18.0 |  |  | keep collecting (26/30) |
| money_delta+pin_rlm | spread | 12-7 | 63.2 | 51.6 | 11.6 | +4.03 | 21.2 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 50.5 | 16.2 | +2.48 | 27.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 16-10 | 61.5 | 50.0 | 11.5 | +4.69 | 18.0 |  |  | keep collecting (26/30) |
| money_level+pin_rlm | spread | 12-8 | 60.0 | 49.6 | 10.4 | +2.95 | 14.7 |  |  | keep collecting (20/30) |
| consensus_gap+pin_rlm | spread | 5-4 | 55.6 | 50.5 | 5.1 | +0.34 | 3.7 |  |  | keep collecting (9/30) |
| money_delta+money_moving | total | 98-81 | 54.7 | 49.3 | 5.4 | +8.88 | 5.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 98-80 | 55.1 | 49.3 | 5.7 | +9.88 | 5.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 331-313 | 51.4 | 49.9 | 1.5 | -11.99 | -1.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 141-152 | 48.1 | 49.2 | -1.1 | -21.65 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 32-23 | 58.2 | 50.1 | 8.1 | +5.52 | 10.0 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 51-39 | 56.7 | 50.8 | 5.9 | +5.92 | 6.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 44-34 | 56.4 | 50.1 | 6.3 | +5.32 | 6.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 27-23 | 54.0 | 50.1 | 3.9 | +1.07 | 2.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 47-38 | 55.3 | 50.2 | 5.1 | +3.91 | 4.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 44-35 | 55.7 | 50.1 | 5.6 | +4.32 | 5.5 |  |  | no edge shown yet |
| follow_move+money_level | total | 132-138 | 48.9 | 50.5 | -1.6 | -18.8 | -7.0 |  |  | no edge shown yet |
| follow_move+money_moving | total | 198-190 | 51.0 | 49.8 | 1.2 | -9.35 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | total | 151-159 | 48.7 | 49.8 | -1.1 | -21.03 | -6.8 |  |  | no edge shown yet |
| follow_move+pin_value | total | 77-70 | 52.4 | 50.0 | 2.4 | -0.65 | -0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 198-191 | 50.9 | 49.8 | 1.1 | -10.36 | -2.7 |  |  | no edge shown yet |
| money_level+money_moving | total | 179-174 | 50.7 | 50.5 | 0.2 | -12.95 | -3.7 |  |  | no edge shown yet |
| money_level+pin_move | total | 90-103 | 46.6 | 50.5 | -3.8 | -21.93 | -11.4 |  |  | DROP: below break-even |
| money_level+pin_value | total | 100-96 | 51.0 | 50.7 | 0.3 | -7.04 | -3.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 174-172 | 50.3 | 50.5 | -0.2 | -15.38 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_move | total | 124-123 | 50.2 | 49.8 | 0.4 | -10.02 | -4.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 93-74 | 55.7 | 50.1 | 5.6 | +9.6 | 5.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 85-83 | 50.6 | 50.0 | 0.6 | -6.46 | -3.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 121-125 | 49.2 | 49.8 | -0.6 | -14.75 | -6.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 91-77 | 54.2 | 50.1 | 4.1 | +4.78 | 2.8 |  |  | no edge shown yet |
| follow_move+money_delta | total | 72-68 | 51.4 | 49.3 | 2.1 | -1.88 | -1.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 46-45 | 50.5 | 49.2 | 1.3 | -2.75 | -3.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 42-41 | 50.6 | 49.1 | 1.5 | -2.24 | -2.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 69-72 | 48.9 | 49.2 | -0.3 | -8.33 | -5.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 114-102 | 52.8 | 49.3 | 3.5 | +2.68 | 1.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 55-46 | 54.5 | 49.2 | 5.2 | +4.59 | 4.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 93-85 | 52.2 | 49.2 | 3.0 | +0.72 | 0.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 113-99 | 53.3 | 49.3 | 4.0 | +4.77 | 2.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 77-75 | 50.7 | 49.2 | 1.5 | -3.95 | -2.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 92-87 | 51.4 | 49.2 | 2.2 | -2.23 | -1.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 114-102 | 52.8 | 49.3 | 3.5 | +2.68 | 1.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 13-4 | 76.5 | 49.4 | 27.0 | +7.69 | 45.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.2 | 5.3 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 11-5 | 68.8 | 49.4 | 19.4 | +4.91 | 30.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 30-18 | 62.5 | 49.4 | 13.1 | +9.19 | 19.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 30-29 | 50.8 | 49.2 | 1.7 | -1.61 | -2.7 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 23-20 | 53.5 | 49.3 | 4.2 | +0.81 | 1.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 64-55 | 53.8 | 49.3 | 4.5 | +3.83 | 3.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 25-30 | 45.5 | 49.6 | -4.2 | -7.23 | -13.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 35-28 | 55.6 | 49.2 | 6.4 | +4.19 | 6.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 12-13 | 48.0 | 49.3 | -1.3 | -2.0 | -8.0 |  |  | keep collecting (25/30) |
| money_level+rlm_ratio | total | 25-23 | 52.1 | 49.6 | 2.5 | -0.35 | -0.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 73-59 | 55.3 | 49.2 | 6.1 | +8.1 | 6.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 73-61 | 54.5 | 49.2 | 5.2 | +6.1 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 65-57 | 53.3 | 49.3 | 4.0 | +2.7 | 2.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 64-55 | 53.8 | 49.3 | 4.5 | +3.83 | 3.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 73-61 | 54.5 | 49.2 | 5.2 | +6.1 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 42-41 | 50.6 | 49.2 | 1.4 | -2.37 | -2.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.3 | 5.3 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 23-18 | 56.1 | 49.2 | 6.9 | +2.89 | 7.1 |  |  | no edge shown yet |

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
| rlm_quiet | both | 66-82 | 44.6 | 37.3 | 7.3 | +30.07 | 20.3 | 0.54 | 45.3 | DROP: below break-even |
| pin_move | both | 14-32 | 30.4 | 50.2 | -19.7 | -20.19 | -43.9 | 0.27 | 45.7 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 40.1 | 13.7 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-5 | 16.7 | 35.9 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1099-981 | 52.8 | 50.6 | 2.3 | -53.53 | -2.6 | 0.14 | 40.1 | no edge shown yet |
| rlm_ratio | both | 44-37 | 54.3 | 39.4 | 15.0 | +38.68 | 47.8 | 0.49 | 53.1 | no edge shown yet |
| money_level | both | 271-187 | 59.2 | 58.3 | 0.8 | -29.13 | -6.4 | -0.23 | 37.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 224-196 | 53.3 | 49.0 | 4.4 | +32.7 | 7.8 | 0.21 | 43.1 | no edge shown yet |
| money_moving | both | 170-134 | 55.9 | 50.2 | 5.7 | +26.21 | 8.6 | 0.21 | 44.1 | no edge shown yet |
| pin_value | both | 77-76 | 50.3 | 49.1 | 1.3 | -7.58 | -5.0 | 0.07 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.9 | -31.9 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 541-589 | 47.9 | 50.1 | -2.2 | -97.95 | -8.7 | 0.43 | 45.8 | DROP: below break-even |
| consensus_gap+money_level | both | 66-49 | 57.4 | 63.0 | -5.6 | -13.42 | -11.7 | -0.11 | 39.1 | no edge shown yet |
| consensus_gap+money_moving | both | 31-31 | 50.0 | 49.7 | 0.3 | +2.93 | 4.7 | 0.57 | 48.4 | no edge shown yet |
| consensus_gap+pin_value | both | 31-32 | 49.2 | 47.4 | 1.9 | -4.97 | -7.9 | 0.21 | 44.4 | no edge shown yet |
| follow_move+rlm_quiet | both | 66-82 | 44.6 | 37.3 | 7.3 | +30.07 | 20.3 | 0.54 | 45.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 44-37 | 54.3 | 39.4 | 15.0 | +38.68 | 47.8 | 0.49 | 53.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 111-68 | 62.0 | 49.0 | 13.0 | +45.26 | 25.3 | 0.42 | 46.9 | !! CHECK: follow_move+sharp_gap early both all sits +13.0 pts from its base (49.0%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 99-60 | 62.3 | 56.8 | 5.5 | +2.51 | 1.6 | -0.02 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.4 | 5.1 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.7 | 12.9 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 28-23 | 54.9 | 37.1 | 17.8 | +36.35 | 71.3 | 0.15 | 49.0 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 31-29 | 51.7 | 37.6 | 14.1 | +33.08 | 55.1 | 0.29 | 48.3 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 44-37 | 54.3 | 39.4 | 15.0 | +38.68 | 47.8 | 0.49 | 53.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 153-104 | 59.5 | 55.5 | 4.1 | -3.76 | -1.5 | -0.02 | 40.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 104-82 | 55.9 | 48.1 | 7.8 | +33.21 | 17.9 | 0.34 | 46.8 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.2 | 1.2 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.8 | 12.2 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.0 | 13.4 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 79-74 | 51.6 | 53.0 | -1.4 | -8.08 | -5.3 | 0.94 | 55.6 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.4 | 8.2 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 27-25 | 51.9 | 49.0 | 2.9 | -1.18 | -2.3 | -0.26 | 26.9 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 43.9 | -15.3 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 47-65 | 42.0 | 49.8 | -7.8 | -9.87 | -8.8 | 0.43 | 44.6 | DROP: below break-even |
| follow_move+money_level | both | 130-66 | 66.3 | 59.0 | 7.3 | -1.15 | -0.6 | 0.04 | 41.8 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 14-14 | 50.0 | 42.8 | 7.2 | +0.47 | 1.7 | 1.16 | 64.3 | keep collecting (28/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 83-53 | 61.0 | 50.4 | 10.6 | +32.96 | 24.2 | 0.46 | 49.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.3 | 50.7 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 39.9 | 21.6 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.4 | 22.8 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 25-25 | 50.0 | 38.4 | 11.6 | +26.71 | 53.4 | 0.67 | 46.0 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-16 | 59.0 | 39.7 | 19.3 | +31.93 | 81.9 | 0.88 | 56.4 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.3 | 20.7 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-16 | 23.8 | 50.3 | -26.5 | -11.37 | -54.1 | 0.44 | 42.9 | keep collecting (21/30) |
| follow_move+pin_move | both | 9-13 | 40.9 | 48.5 | -7.6 | -5.39 | -24.5 | 0.28 | 45.5 | keep collecting (22/30) |
| consensus_gap+pin_move | both | 2-8 | 20.0 | 49.7 | -29.7 | -6.14 | -61.4 | -0.08 | 50.0 | keep collecting (10/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.8 | -9.8 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 37.3 | -17.3 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.8 | -28.8 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 37.3 | -17.3 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 35.9 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.5 | -51.5 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 44.1 | -15.5 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.9 | -9.6 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 28.8 | 4.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 28.8 | 4.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.7 | 25.8 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.3 | -39.3 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-57 | 39.4 | 30.2 | 9.2 | +28.65 | 30.5 | 0.51 | 43.6 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 26-23 | 53.1 | 49.8 | 3.3 | +0.77 | 1.6 | 0.73 | 53.1 | no edge shown yet |
| pin_move | moneyline | 3-8 | 27.3 | 51.9 | -24.7 | -6.36 | -57.8 | 0.11 | 54.5 | keep collecting (11/30) |
| pin_move | spread | 2-12 | 14.3 | 49.1 | -34.8 | -10.15 | -72.5 | 0.21 | 28.6 | keep collecting (14/30) |
| pin_move | total | 9-12 | 42.9 | 50.0 | -7.1 | -3.69 | -17.6 | 0.38 | 52.4 | keep collecting (21/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.8 | 4.5 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.8 | 25.2 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 35.9 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 429-326 | 56.8 | 51.5 | 5.3 | -14.0 | -1.9 | 0.06 | 42.6 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 294-300 | 49.5 | 50.1 | -0.6 | -27.79 | -4.7 | 0.03 | 32.3 | no edge shown yet |
| follow_move | total | 376-355 | 51.4 | 50.0 | 1.4 | -11.75 | -1.6 | 0.3 | 43.8 | no edge shown yet |
| rlm_ratio | moneyline | 21-24 | 46.7 | 30.7 | 15.9 | +30.49 | 67.7 | 0.28 | 51.1 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.2 | -2.2 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 20-10 | 66.7 | 49.7 | 16.9 | +8.35 | 27.8 | 0.83 | 63.3 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 155-80 | 66.0 | 66.3 | -0.3 | -27.35 | -11.6 | -0.37 | 40.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.9 | 1.1 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 98-89 | 52.4 | 50.2 | 2.2 | -0.04 | -0.0 | -0.28 | 31.6 | no edge shown yet |
| sharp_gap | moneyline | 102-106 | 49.0 | 48.0 | 1.1 | +11.92 | 5.7 | 0.1 | 47.1 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.7 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 102-74 | 58.0 | 50.0 | 8.0 | +18.78 | 10.7 | 0.23 | 38.6 | no edge shown yet |
| money_moving | moneyline | 76-72 | 51.4 | 50.6 | 0.8 | +2.81 | 1.9 | 0.18 | 50.0 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.1 | 22.9 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 76-55 | 58.0 | 50.0 | 8.0 | +14.22 | 10.9 | 0.18 | 36.6 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.5 | -21.5 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 37-34 | 52.1 | 49.1 | 3.0 | -1.6 | -2.3 | 0.21 | 35.2 | no edge shown yet |
| pin_value | total | 38-34 | 52.8 | 50.0 | 2.7 | +0.33 | 0.5 | -0.11 | 36.1 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.2 | -19.9 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 239-315 | 43.1 | 50.7 | -7.5 | -91.35 | -16.5 | 0.29 | 44.6 | DROP: below break-even |
| consensus_gap | spread | 136-114 | 54.4 | 49.0 | 5.4 | +4.11 | 1.6 | 0.34 | 40.8 | no edge shown yet |
| consensus_gap | total | 166-160 | 50.9 | 50.0 | 0.9 | -10.71 | -3.3 | 0.72 | 51.5 | no edge shown yet |
| money_level+sharp_gap | moneyline | 75-44 | 63.0 | 61.9 | 1.1 | -14.45 | -12.1 | -0.27 | 45.4 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 39-39 | 50.0 | 56.5 | -6.5 | -8.8 | -11.3 | 0.58 | 50.0 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 34.1 | -9.1 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 33.1 | 6.9 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-57 | 39.4 | 30.2 | 9.2 | +28.65 | 30.5 | 0.51 | 43.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 46-24 | 65.7 | 65.7 | 0.0 | -9.77 | -14.0 | -0.2 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.8 | -28.8 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 31-49 | 38.8 | 50.0 | -11.2 | -8.07 | -10.1 | 0.39 | 46.2 | DROP: below break-even |
| follow_move+money_level | moneyline | 81-26 | 75.7 | 66.8 | 8.9 | -5.72 | -5.3 | -0.26 | 40.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 44-26 | 62.9 | 51.2 | 11.6 | +24.31 | 34.7 | 0.33 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 51-35 | 59.3 | 67.7 | -8.4 | -12.64 | -14.7 | -0.29 | 39.5 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 53-34 | 60.9 | 48.3 | 12.6 | +26.48 | 30.4 | 0.19 | 47.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 41-47 | 46.6 | 46.2 | 0.4 | +10.94 | 12.4 | 0.34 | 55.7 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 17-27 | 38.6 | 50.0 | -11.4 | -5.46 | -12.4 | 0.64 | 52.3 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-24 | 46.7 | 30.7 | 15.9 | +30.49 | 67.7 | 0.28 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-17 | 48.5 | 30.1 | 18.4 | +31.4 | 95.2 | 0.03 | 45.5 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-21 | 43.2 | 30.0 | 13.3 | +27.4 | 74.1 | 0.06 | 45.9 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-24 | 46.7 | 30.7 | 15.9 | +30.49 | 67.7 | 0.28 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.8 | 11.2 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-18 | 41.9 | 31.6 | 10.4 | +22.84 | 73.7 | 0.92 | 51.6 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-10 | 52.4 | 30.9 | 21.5 | +26.85 | 127.9 | 1.02 | 57.1 | keep collecting (21/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.8 | 4.5 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.8 | 7.5 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-3 | 40.0 | 45.8 | -5.8 | -1.87 | -37.4 | -0.78 | 40.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 37.3 | -17.3 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.8 | -28.8 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 37.3 | -17.3 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-5 | 16.7 | 35.9 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.4 | 10.6 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 32.4 | 9.3 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 28.8 | 4.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.8 | 4.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.8 | 37.8 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.8 | 31.2 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.8 | 51.2 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.8 | 4.5 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.8 | -1.3 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.8 | 36.6 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 48.3 | 15.7 | +4.67 | 18.7 | 0.32 | 40.0 | keep collecting (25/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.2 | -2.2 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.7 | 10.2 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.4 | 14.1 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.6 | -5.8 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.2 | -2.2 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 49.0 | 4.8 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.4 | 17.3 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 11-13 | 45.8 | 48.1 | -2.3 | -3.46 | -14.4 | 1.0 | 50.0 | keep collecting (24/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.8 | 15.7 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.2 | 6.3 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 48.7 | 7.8 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.8 | 27.2 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.8 | 53.2 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.2 | -3.2 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.1 | 15.6 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 48.2 | -37.1 | -7.09 | -78.8 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 0-3 | 0.0 | 48.9 | -48.9 | -3.0 | -100.0 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 48.6 | -20.0 | -3.15 | -45.0 | 0.0 | 14.3 | keep collecting (7/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 26-23 | 53.1 | 49.8 | 3.3 | +0.77 | 1.6 | 0.73 | 53.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-30 | 58.9 | 50.1 | 8.8 | +9.16 | 12.5 | -0.12 | 35.6 | no edge shown yet |
| money_level+sharp_gap | total | 64-48 | 57.1 | 50.1 | 7.0 | +10.07 | 9.0 | -0.04 | 34.8 | no edge shown yet |
| money_moving+sharp_gap | total | 53-30 | 63.9 | 50.0 | 13.9 | +18.23 | 22.0 | 0.24 | 36.1 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 49.9 | 21.6 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 37-30 | 55.2 | 50.1 | 5.1 | +3.58 | 5.3 | 0.25 | 43.3 | no edge shown yet |
| follow_move+pin_value | total | 13-13 | 50.0 | 50.0 | -0.0 | -1.26 | -4.8 | -0.46 | 26.9 | keep collecting (26/30) |
| follow_move+rlm_ratio | total | 20-10 | 66.7 | 49.7 | 16.9 | +8.35 | 27.8 | 0.83 | 63.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 48-27 | 64.0 | 50.0 | 14.0 | +16.69 | 22.3 | 0.59 | 48.0 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 7-5 | 58.3 | 49.8 | 8.6 | +1.45 | 12.1 | 1.33 | 75.0 | keep collecting (12/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.9 | 25.1 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 20-10 | 66.7 | 49.7 | 16.9 | +8.35 | 27.8 | 0.83 | 63.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 30-24 | 55.6 | 49.9 | 5.6 | +3.42 | 6.3 | 0.56 | 48.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.2 | 5.4 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 13-17 | 43.3 | 50.1 | -6.7 | -5.34 | -17.8 | 0.2 | 46.7 | no edge shown yet |
| consensus_gap+sharp_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.11 | -13.0 | 0.0 | 29.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.8 | 16.9 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 29-22 | 56.9 | 49.9 | 6.9 | +4.17 | 8.2 | 1.45 | 66.7 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.8 | 22.9 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.8 | 27.9 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 10-7 | 58.8 | 49.7 | 9.1 | +2.13 | 12.5 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 49.9 | -16.6 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.7 | 19.0 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.7 | 16.9 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 5-5 | 50.0 | 49.8 | 0.2 | -0.37 | -3.7 | 1.0 | 70.0 | keep collecting (10/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.3 | -30.3 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 4-7 | 36.4 | 50.1 | -13.7 | -3.28 | -29.8 | 0.27 | 45.5 | keep collecting (11/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.3 | -50.3 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.7 | -16.4 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 474-668 | 41.5 | 42.0 | -0.5 | -88.28 | -7.7 |  |  | DROP: below break-even |
| pin_move | both | 1045-1042 | 50.1 | 49.6 | 0.5 | -35.68 | -1.7 |  |  | DROP: below break-even |
| money_delta | both | 606-770 | 44.0 | 43.8 | 0.2 | -64.45 | -4.7 |  |  | DROP: below break-even |
| pin_rlm | both | 283-345 | 45.1 | 41.7 | 3.4 | +22.44 | 3.6 |  |  | DROP: below break-even |
| follow_move | both | 1691-1625 | 51.0 | 50.5 | 0.5 | -191.26 | -5.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 402-503 | 44.4 | 43.0 | 1.4 | -31.86 | -3.5 |  |  | DROP: below break-even |
| money_level | both | 2149-1652 | 56.5 | 55.2 | 1.3 | -169.77 | -4.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1704-1940 | 46.8 | 47.6 | -0.8 | -246.07 | -6.8 |  |  | DROP: below break-even |
| money_moving | both | 1719-1930 | 47.1 | 47.8 | -0.7 | -234.69 | -6.4 |  |  | DROP: below break-even |
| pin_value | both | 732-712 | 50.7 | 48.7 | 2.0 | +14.01 | 1.0 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.1 | 15.6 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 655-714 | 47.8 | 50.3 | -2.4 | -103.45 | -7.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 234-205 | 53.3 | 52.6 | 0.7 | -16.75 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 273-373 | 42.3 | 47.2 | -4.9 | -44.18 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 167-152 | 52.4 | 51.6 | 0.7 | +12.16 | 3.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-60 | 40.0 | 39.4 | 0.6 | +6.85 | 6.9 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 238-241 | 49.7 | 47.0 | 2.7 | +15.84 | 3.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 45-64 | 41.3 | 40.4 | 0.9 | -2.35 | -2.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 272-381 | 41.7 | 46.8 | -5.1 | -49.03 | -7.5 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 892-977 | 47.7 | 48.3 | -0.6 | -127.11 | -6.8 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 757-771 | 49.5 | 49.6 | -0.0 | -53.65 | -3.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 227-261 | 46.5 | 42.6 | 3.9 | +8.19 | 1.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 258-231 | 52.8 | 49.5 | 3.2 | +8.63 | 1.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 402-503 | 44.4 | 43.0 | 1.4 | -31.86 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 892-977 | 47.7 | 48.2 | -0.4 | -121.5 | -6.5 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 586-635 | 48.0 | 48.1 | -0.1 | -32.8 | -2.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 277-334 | 45.3 | 41.7 | 3.6 | +27.48 | 4.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 332-354 | 48.4 | 48.1 | 0.3 | -10.89 | -1.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 392-489 | 44.5 | 43.0 | 1.5 | -28.4 | -3.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1659-1879 | 46.9 | 47.6 | -0.7 | -220.77 | -6.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 267-280 | 48.8 | 43.4 | 5.4 | +48.15 | 8.8 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 324-316 | 50.6 | 49.6 | 1.0 | -16.67 | -2.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 236-248 | 48.8 | 44.1 | 4.7 | +26.78 | 5.5 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 588-643 | 47.8 | 48.0 | -0.2 | -37.67 | -3.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 76-71 | 51.7 | 46.9 | 4.8 | +15.44 | 10.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 227-261 | 46.5 | 42.6 | 3.9 | +8.19 | 1.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 283-345 | 45.1 | 41.7 | 3.4 | +22.44 | 3.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 70-57 | 55.1 | 48.8 | 6.3 | +6.95 | 5.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 332-360 | 48.0 | 48.2 | -0.2 | -16.91 | -2.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 402-503 | 44.4 | 43.0 | 1.4 | -31.86 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 300-378 | 44.2 | 44.6 | -0.3 | -59.83 | -8.8 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1150-1030 | 52.8 | 52.2 | 0.6 | -104.13 | -4.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1130-1023 | 52.5 | 52.1 | 0.4 | -105.32 | -4.9 |  |  | no edge shown yet |
| follow_move+money_level | both | 973-728 | 57.2 | 55.9 | 1.3 | -86.57 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 148-141 | 51.2 | 47.4 | 3.8 | +0.89 | 0.3 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 422-296 | 58.8 | 58.9 | -0.1 | -28.49 | -4.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 548-500 | 52.3 | 53.2 | -0.9 | -54.71 | -5.2 |  |  | no edge shown yet |
| money_level+pin_value | both | 356-336 | 51.4 | 50.0 | 1.4 | -26.61 | -3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-81 | 33.1 | 38.9 | -5.9 | -22.2 | -18.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 474-668 | 41.5 | 42.0 | -0.5 | -88.28 | -7.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 258-385 | 40.1 | 41.4 | -1.3 | -52.2 | -8.1 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 443-612 | 42.0 | 42.3 | -0.3 | -57.47 | -5.4 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 73-140 | 34.3 | 38.6 | -4.4 | -12.58 | -5.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 184-179 | 50.7 | 46.9 | 3.8 | +9.64 | 2.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 129-113 | 53.3 | 47.3 | 6.0 | +21.58 | 8.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 440-606 | 42.1 | 42.3 | -0.2 | -54.64 | -5.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 208-326 | 39.0 | 40.0 | -1.1 | -40.29 | -7.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 251-380 | 39.8 | 41.3 | -1.5 | -52.29 | -8.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 135-228 | 37.2 | 41.4 | -4.2 | -66.38 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 240-294 | 44.9 | 43.4 | 1.6 | -0.93 | -0.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 119-177 | 40.2 | 39.9 | 0.3 | -13.16 | -4.4 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.1 | 15.6 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 217-259 | 45.6 | 45.5 | 0.1 | -20.34 | -4.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 96-78 | 55.2 | 46.6 | 8.6 | +15.53 | 8.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 154-199 | 43.6 | 41.3 | 2.3 | -6.58 | -1.9 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 208-262 | 44.3 | 42.7 | 1.5 | -29.11 | -6.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 66-76 | 46.5 | 48.4 | -1.9 | -5.36 | -3.8 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 140-313 | 30.9 | 29.5 | 1.4 | -41.76 | -9.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 108-101 | 51.7 | 51.3 | 0.4 | -0.74 | -0.4 |  |  | no edge shown yet |
| rlm_quiet | total | 226-254 | 47.1 | 49.8 | -2.7 | -45.79 | -9.5 |  |  | DROP: below break-even |
| pin_move | moneyline | 249-250 | 49.9 | 47.8 | 2.1 | +30.35 | 6.1 |  |  | no edge shown yet |
| pin_move | spread | 395-396 | 49.9 | 50.4 | -0.5 | -35.95 | -4.5 |  |  | no edge shown yet |
| pin_move | total | 401-396 | 50.3 | 49.9 | 0.4 | -30.09 | -3.8 |  |  | no edge shown yet |
| money_delta | moneyline | 127-324 | 28.2 | 30.5 | -2.4 | -56.08 | -12.4 |  |  | DROP: below break-even |
| money_delta | spread | 200-205 | 49.4 | 50.9 | -1.5 | -23.01 | -5.7 |  |  | no edge shown yet |
| money_delta | total | 279-241 | 53.7 | 49.8 | 3.8 | +14.64 | 2.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 84-182 | 31.6 | 30.3 | 1.3 | +3.26 | 1.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 49-38 | 56.3 | 50.9 | 5.5 | +6.56 | 7.5 |  |  | no edge shown yet |
| pin_rlm | total | 150-125 | 54.5 | 49.8 | 4.8 | +12.62 | 4.6 |  |  | no edge shown yet |
| follow_move | moneyline | 598-520 | 53.5 | 51.6 | 1.9 | -84.26 | -7.5 |  |  | no edge shown yet |
| follow_move | spread | 495-503 | 49.6 | 49.9 | -0.3 | -50.92 | -5.1 |  |  | DROP: below break-even |
| follow_move | total | 598-602 | 49.8 | 50.0 | -0.1 | -56.09 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 96-228 | 29.6 | 30.5 | -0.9 | -36.8 | -11.4 |  |  | DROP: below break-even |
| rlm_ratio | spread | 70-71 | 49.6 | 50.3 | -0.7 | -7.43 | -5.3 |  |  | no edge shown yet |
| rlm_ratio | total | 236-204 | 53.6 | 49.8 | 3.8 | +12.37 | 2.8 |  |  | no edge shown yet |
| money_level | moneyline | 847-373 | 69.4 | 66.9 | 2.5 | -65.81 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 613-606 | 50.3 | 49.1 | 1.2 | -53.59 | -4.4 |  |  | no edge shown yet |
| money_level | total | 689-673 | 50.6 | 50.1 | 0.5 | -50.37 | -3.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 441-683 | 39.2 | 42.7 | -3.4 | -134.02 | -11.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 607-599 | 50.3 | 49.5 | 0.8 | -51.85 | -4.3 |  |  | no edge shown yet |
| sharp_gap | total | 656-658 | 49.9 | 50.0 | -0.0 | -60.2 | -4.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 457-662 | 40.8 | 43.4 | -2.5 | -110.37 | -9.9 |  |  | DROP: below break-even |
| money_moving | spread | 604-602 | 50.1 | 49.5 | 0.6 | -57.72 | -4.8 |  |  | DROP: below break-even |
| money_moving | total | 658-666 | 49.7 | 50.0 | -0.3 | -66.6 | -5.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 36-86 | 29.5 | 35.8 | -6.3 | +23.76 | 19.5 |  |  | DROP: below break-even |
| pin_value | spread | 328-299 | 52.3 | 49.7 | 2.6 | -13.67 | -2.2 |  |  | no edge shown yet |
| pin_value | total | 368-327 | 52.9 | 50.0 | 2.9 | +3.92 | 0.6 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.2 | 46.8 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 314-411 | 43.3 | 50.8 | -7.5 | -98.88 | -13.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 151-131 | 53.5 | 49.2 | 4.4 | -1.65 | -0.6 |  |  | no edge shown yet |
| consensus_gap | total | 190-172 | 52.5 | 50.1 | 2.4 | -2.92 | -0.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 300-194 | 60.7 | 61.2 | -0.5 | -35.28 | -7.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 285-196 | 59.3 | 60.8 | -1.5 | -41.12 | -8.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 420-642 | 39.5 | 42.6 | -3.0 | -106.66 | -10.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 110-113 | 49.3 | 55.6 | -6.3 | -33.23 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-58 | 17.1 | 30.7 | -13.5 | -24.16 | -34.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 140-313 | 30.9 | 29.5 | 1.4 | -41.76 | -9.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 235-129 | 64.6 | 68.0 | -3.5 | -24.5 | -6.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 111-223 | 33.2 | 44.9 | -11.7 | -35.85 | -10.7 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 415-175 | 70.3 | 67.5 | 2.8 | -39.63 | -6.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 225-298 | 43.0 | 44.5 | -1.5 | -54.94 | -10.5 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 116-297 | 28.1 | 30.2 | -2.1 | -40.45 | -9.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 114-296 | 27.8 | 30.2 | -2.4 | -41.64 | -10.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 109-231 | 32.1 | 44.2 | -12.1 | -41.59 | -12.2 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -12.1 pts from its base (44.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 217-299 | 42.1 | 43.9 | -1.9 | -57.85 | -11.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 72-195 | 27.0 | 29.3 | -2.4 | -31.58 | -11.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 73-196 | 27.1 | 29.3 | -2.2 | -32.98 | -12.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 66-58 | 53.2 | 54.4 | -1.2 | +17.68 | 14.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-40 | 28.6 | 31.1 | -2.5 | +5.71 | 10.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-45 | 16.7 | 30.4 | -13.7 | -15.08 | -27.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 199-194 | 50.6 | 48.1 | 2.5 | +13.35 | 3.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 63-122 | 34.1 | 30.7 | 3.4 | -3.43 | -1.9 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 96-228 | 29.6 | 30.5 | -0.9 | -36.8 | -11.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 109-151 | 41.9 | 41.4 | 0.5 | +17.92 | 6.9 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 83-175 | 32.2 | 30.3 | 1.8 | +8.86 | 3.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 94-220 | 29.9 | 30.6 | -0.7 | -31.92 | -10.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 68-117 | 36.8 | 30.4 | 6.3 | +28.97 | 15.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 72-110 | 39.6 | 29.8 | 9.8 | +27.84 | 15.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 56-95 | 37.1 | 31.1 | 6.0 | +14.94 | 9.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 107-157 | 40.5 | 40.9 | -0.3 | +11.35 | 4.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 43-102 | 29.7 | 29.4 | 0.2 | -7.97 | -5.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 63-122 | 34.1 | 30.7 | 3.4 | -3.43 | -1.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 84-182 | 31.6 | 30.3 | 1.3 | +3.26 | 1.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 67-187 | 26.4 | 29.2 | -2.8 | -30.86 | -12.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 96-228 | 29.6 | 30.5 | -0.9 | -36.8 | -11.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 23-103 | 18.3 | 30.5 | -12.3 | -19.34 | -15.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 22-59 | 27.2 | 34.1 | -6.9 | +9.35 | 11.5 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 42-83 | 33.6 | 31.9 | 1.7 | -4.29 | -3.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 47-113 | 29.4 | 30.7 | -1.3 | -18.6 | -11.6 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 7-26 | 21.2 | 28.8 | -7.6 | -0.2 | -0.6 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 18-48 | 27.3 | 34.0 | -6.7 | +18.07 | 27.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-19 | 38.7 | 41.1 | -2.4 | +2.88 | 9.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-16 | 27.3 | 28.8 | -1.6 | +7.45 | 33.9 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | moneyline | 18-52 | 25.7 | 34.9 | -9.2 | +14.07 | 20.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 65-143 | 31.2 | 32.1 | -0.9 | -39.74 | -19.1 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 31-41 | 43.1 | 34.7 | 8.3 | +8.81 | 12.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 53-127 | 29.4 | 31.2 | -1.8 | -35.74 | -19.9 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 137-91 | 60.1 | 65.0 | -4.9 | -17.49 | -7.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 20-22 | 47.6 | 35.9 | 11.7 | +2.11 | 5.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 24-32 | 42.9 | 37.2 | 5.7 | -2.81 | -5.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 45-114 | 28.3 | 29.9 | -1.6 | -35.31 | -22.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-12 | 47.8 | 62.0 | -14.1 | -5.68 | -24.7 |  |  | keep collecting (23/30) |
| follow_move+pin_value | moneyline | 6-11 | 35.3 | 41.3 | -6.0 | +4.52 | 26.6 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 28.8 | -1.6 | +5.5 | 50.0 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 2-4 | 33.3 | 28.8 | 4.5 | -1.1 | -18.3 |  |  | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 51-36 | 58.6 | 48.7 | 9.9 | +7.66 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 73-70 | 51.0 | 48.9 | 2.2 | -7.56 | -5.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 45-50 | 47.4 | 49.6 | -2.2 | -11.32 | -11.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-7 | 53.3 | 50.2 | 3.1 | -0.15 | -1.0 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 107-87 | 55.2 | 49.2 | 6.0 | +4.56 | 2.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.7 | 10.8 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 72-70 | 50.7 | 49.0 | 1.7 | -8.46 | -6.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 270-272 | 49.8 | 49.5 | 0.3 | -27.26 | -5.0 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 256-267 | 48.9 | 50.3 | -1.3 | -32.83 | -6.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 35-29 | 54.7 | 50.6 | 4.1 | +3.04 | 4.8 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 108-87 | 55.4 | 49.6 | 5.8 | +7.38 | 3.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 70-71 | 49.6 | 50.3 | -0.7 | -7.43 | -5.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 271-271 | 50.0 | 49.5 | 0.5 | -25.12 | -4.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 216-220 | 49.5 | 49.9 | -0.4 | -24.86 | -5.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 47-38 | 55.3 | 50.8 | 4.5 | +4.74 | 5.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 153-159 | 49.0 | 49.3 | -0.2 | -26.83 | -8.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 68-70 | 49.3 | 50.2 | -1.0 | -8.36 | -6.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 599-594 | 50.2 | 49.5 | 0.7 | -54.22 | -4.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 49-38 | 56.3 | 50.9 | 5.5 | +6.56 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 148-146 | 50.3 | 50.2 | 0.2 | -16.34 | -5.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 42-40 | 51.2 | 50.5 | 0.7 | -1.78 | -2.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 219-220 | 49.9 | 49.9 | -0.0 | -22.13 | -5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 19-16 | 54.3 | 50.8 | 3.5 | +0.7 | 2.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 35-29 | 54.7 | 50.6 | 4.1 | +3.04 | 4.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 49-38 | 56.3 | 50.9 | 5.5 | +6.56 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-11 | 57.7 | 49.8 | 7.9 | +2.02 | 7.8 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | spread | 153-159 | 49.0 | 49.3 | -0.3 | -26.89 | -8.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 70-71 | 49.6 | 50.3 | -0.7 | -7.43 | -5.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 259-257 | 50.2 | 49.2 | 1.0 | -21.99 | -4.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 38-44 | 46.3 | 49.9 | -3.6 | -9.67 | -11.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 468-457 | 50.6 | 49.1 | 1.5 | -35.85 | -3.9 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 85-74 | 53.5 | 48.6 | 4.9 | -1.21 | -0.8 |  |  | no edge shown yet |
| money_level+money_moving | spread | 467-458 | 50.5 | 49.1 | 1.4 | -37.77 | -4.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 201-205 | 49.5 | 49.7 | -0.2 | -23.61 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 161-158 | 50.5 | 49.0 | 1.5 | -19.12 | -6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 21-19 | 52.5 | 50.8 | 1.7 | -0.96 | -2.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 73-85 | 46.2 | 50.7 | -4.5 | -18.45 | -11.7 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 65-60 | 52.0 | 49.9 | 2.1 | -1.38 | -1.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 117-126 | 48.1 | 50.5 | -2.3 | -20.26 | -8.3 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 58-42 | 58.0 | 50.5 | 7.5 | +8.85 | 8.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 116-124 | 48.3 | 50.4 | -2.1 | -19.24 | -8.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 108-101 | 51.7 | 51.3 | 0.4 | -0.74 | -0.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-11 | 66.7 | 51.1 | 15.6 | +9.02 | 27.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 40-31 | 56.3 | 51.2 | 5.1 | +5.5 | 7.8 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 26-19 | 57.8 | 50.2 | 7.6 | +4.52 | 10.1 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 63-72 | 46.7 | 51.1 | -4.5 | -14.62 | -10.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 27-37 | 42.2 | 50.2 | -8.0 | -12.64 | -19.7 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.2 | 46.8 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 25-23 | 52.1 | 51.1 | 1.0 | -0.27 | -0.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 28-38 | 42.4 | 51.5 | -9.0 | -12.06 | -18.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 39-31 | 55.7 | 51.2 | 4.5 | +4.55 | 6.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 60-58 | 50.8 | 51.7 | -0.9 | -2.18 | -1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-5 | 70.6 | 51.3 | 19.3 | +6.04 | 35.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_quiet | spread | 6-5 | 54.5 | 52.1 | 2.5 | +0.18 | 1.6 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 14-13 | 51.9 | 51.1 | 0.8 | -0.67 | -2.5 |  |  | keep collecting (27/30) |
| follow_move+money_delta | total | 162-150 | 51.9 | 49.8 | 2.1 | -1.63 | -0.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 383-378 | 50.3 | 50.1 | 0.3 | -31.08 | -4.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 377-370 | 50.5 | 50.1 | 0.4 | -28.36 | -3.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 640-643 | 49.9 | 50.0 | -0.1 | -59.89 | -4.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 102-93 | 52.3 | 50.2 | 2.1 | -2.78 | -1.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 56-44 | 56.0 | 50.1 | 5.9 | +5.81 | 5.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 109-95 | 53.4 | 50.1 | 3.3 | +1.93 | 0.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 397-407 | 49.4 | 49.9 | -0.6 | -44.91 | -5.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 404-407 | 49.8 | 49.9 | -0.1 | -38.52 | -4.7 |  |  | no edge shown yet |
| money_level+pin_move | total | 210-204 | 50.7 | 50.1 | 0.7 | -13.61 | -3.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 184-166 | 52.6 | 50.2 | 2.4 | -1.81 | -0.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 164-151 | 52.1 | 50.0 | 2.1 | -3.2 | -1.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 226-254 | 47.1 | 49.8 | -2.7 | -45.79 | -9.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 261-264 | 49.7 | 49.9 | -0.2 | -25.86 | -4.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 145-158 | 47.9 | 49.8 | -1.9 | -24.73 | -8.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 210-189 | 52.6 | 49.8 | 2.8 | +3.24 | 0.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 299-296 | 50.3 | 50.1 | 0.2 | -24.96 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_value | total | 144-133 | 52.0 | 50.0 | 2.0 | -3.28 | -1.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 161-147 | 52.3 | 50.0 | 2.3 | -2.13 | -0.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 161-149 | 51.9 | 50.0 | 1.9 | -4.09 | -1.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 89-80 | 52.7 | 50.1 | 2.6 | -0.77 | -0.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 91-80 | 53.2 | 50.1 | 3.1 | +1.02 | 0.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 73-56 | 56.6 | 50.1 | 6.5 | +8.82 | 6.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 29-18 | 61.7 | 50.0 | 11.7 | +7.72 | 16.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 49.8 | 5.2 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 62-76 | 44.9 | 49.7 | -4.8 | -19.01 | -13.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 210-186 | 53.0 | 49.8 | 3.2 | +6.24 | 1.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 140-154 | 47.6 | 49.8 | -2.1 | -25.27 | -8.6 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 88-78 | 53.0 | 49.9 | 3.1 | +2.21 | 1.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 112-104 | 51.9 | 49.8 | 2.1 | -1.43 | -0.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 262-266 | 49.6 | 49.9 | -0.3 | -26.9 | -5.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 302-310 | 49.3 | 49.9 | -0.6 | -34.17 | -5.6 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 49-55 | 47.1 | 49.8 | -2.7 | -10.19 | -9.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 49.9 | 5.2 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 28-14 | 66.7 | 50.0 | 16.7 | +10.96 | 26.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 129-110 | 54.0 | 49.8 | 4.2 | +8.58 | 3.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 236-204 | 53.6 | 49.8 | 3.8 | +12.37 | 2.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 50-37 | 57.5 | 49.8 | 7.7 | +8.9 | 10.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 86-65 | 57.0 | 49.9 | 7.1 | +13.37 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 147-121 | 54.9 | 49.8 | 5.1 | +13.88 | 5.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 230-199 | 53.6 | 49.8 | 3.8 | +11.88 | 2.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 150-125 | 54.5 | 49.8 | 4.8 | +12.62 | 4.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 138-113 | 55.0 | 49.8 | 5.2 | +13.62 | 5.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 51-39 | 56.7 | 49.8 | 6.9 | +7.29 | 8.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 129-110 | 54.0 | 49.8 | 4.2 | +8.58 | 3.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 150-125 | 54.5 | 49.8 | 4.8 | +12.62 | 4.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 53-42 | 55.8 | 49.8 | 6.0 | +6.03 | 6.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 236-204 | 53.6 | 49.8 | 3.8 | +12.37 | 2.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 82-63 | 56.6 | 49.8 | 6.8 | +12.3 | 8.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 128-98 | 56.6 | 49.8 | 6.9 | +19.27 | 8.5 |  |  | no edge shown yet |
| money_delta+pin_value | total | 64-45 | 58.7 | 49.8 | 8.9 | +12.93 | 11.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 108-126 | 46.2 | 49.8 | -3.6 | -26.6 | -11.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 64-70 | 47.8 | 49.8 | -2.0 | -11.23 | -8.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 119-128 | 48.2 | 49.8 | -1.6 | -18.45 | -7.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 276-404 | 40.6 | -1.4 | -8.4 |  |
| rlm_quiet | close | 3k+ bets | 128-168 | 43.2 | 1.0 | -6.4 |  |
| rlm_quiet | close | <1k bets | 70-96 | 42.2 | 0.2 | -7.2 |  |
| rlm_quiet | close | pin $1-2k | 147-205 | 41.8 | -2.2 | -8.9 |  |
| rlm_quiet | close | pin $2k+ | 141-183 | 43.5 | 5.6 | 2.4 |  |
| rlm_quiet | close | pin limit <$1k | 78-76 | 50.6 | 1.1 | -2.6 |  |
| pin_move | close | 1-3k bets | 634-614 | 50.8 | 1.5 | -0.3 |  |
| pin_move | close | 3k+ bets | 262-287 | 47.7 | -2.1 | -6.8 |  |
| pin_move | close | <1k bets | 149-138 | 51.9 | 1.6 | 3.2 |  |
| pin_move | close | pin $1-2k | 479-471 | 50.4 | 0.5 | -0.7 |  |
| pin_move | close | pin $2k+ | 403-411 | 49.5 | 0.3 | -2.7 |  |
| pin_move | close | pin limit <$1k | 163-160 | 50.5 | 0.7 | -2.1 |  |
| money_delta | close | 1-3k bets | 365-454 | 44.6 | 0.4 | -6.0 |  |
| money_delta | close | 3k+ bets | 165-203 | 44.8 | 1.3 | -1.1 |  |
| money_delta | close | <1k bets | 76-113 | 40.2 | -2.4 | -5.9 |  |
| money_delta | close | pin $1-2k | 220-229 | 49.0 | 3.3 | 3.4 |  |
| money_delta | close | pin $2k+ | 171-229 | 42.8 | 1.8 | -5.4 |  |
| money_delta | close | pin limit <$1k | 85-86 | 49.7 | 0.2 | -2.1 |  |
| pin_rlm | close | 1-3k bets | 170-202 | 45.7 | 4.0 | 5.4 |  |
| pin_rlm | close | 3k+ bets | 72-100 | 41.9 | 0.2 | -7.5 |  |
| pin_rlm | close | <1k bets | 41-43 | 48.8 | 7.4 | 18.1 |  |
| pin_rlm | close | pin $1-2k | 127-141 | 47.4 | 3.4 | 6.8 |  |
| pin_rlm | close | pin $2k+ | 93-152 | 38.0 | 2.3 | -4.3 |  |
| pin_rlm | close | pin limit <$1k | 63-52 | 54.8 | 5.7 | 12.8 |  |
| follow_move | close | 1-3k bets | 1029-975 | 51.3 | 1.1 | -4.7 |  |
| follow_move | close | 3k+ bets | 397-402 | 49.7 | -0.8 | -7.2 |  |
| follow_move | close | <1k bets | 265-245 | 52.0 | 0.7 | -7.1 |  |
| follow_move | close | pin $1-2k | 537-563 | 48.8 | -1.4 | -7.4 |  |
| follow_move | close | pin $2k+ | 487-450 | 52.0 | 1.5 | -2.7 |  |
| follow_move | close | pin limit <$1k | 202-198 | 50.5 | 0.6 | -3.7 |  |
| rlm_ratio | close | 1-3k bets | 247-322 | 43.4 | 0.4 | -5.3 |  |
| rlm_ratio | close | 3k+ bets | 97-119 | 44.9 | 1.9 | -4.6 |  |
| rlm_ratio | close | <1k bets | 58-62 | 48.3 | 5.7 | 6.8 |  |
| rlm_ratio | close | pin $1-2k | 153-161 | 48.7 | 3.6 | 3.7 |  |
| rlm_ratio | close | pin $2k+ | 87-133 | 39.5 | 2.4 | -8.0 |  |
| rlm_ratio | close | pin limit <$1k | 77-64 | 54.6 | 5.3 | 5.2 |  |
| money_level | close | 1-3k bets | 1320-967 | 57.7 | 2.5 | -2.5 |  |
| money_level | close | 3k+ bets | 501-441 | 53.2 | -1.6 | -7.5 |  |
| money_level | close | <1k bets | 328-240 | 57.7 | 1.9 | -6.7 |  |
| money_level | close | pin $1-2k | 638-586 | 52.1 | -1.5 | -7.6 |  |
| money_level | close | pin $2k+ | 608-484 | 55.7 | -1.3 | -7.4 |  |
| money_level | close | pin limit <$1k | 231-222 | 51.0 | 0.7 | -3.3 |  |
| sharp_gap | close | 1-3k bets | 1014-1174 | 46.3 | -1.2 | -8.1 |  |
| sharp_gap | close | 3k+ bets | 423-491 | 46.3 | -1.2 | -5.1 |  |
| sharp_gap | close | <1k bets | 267-271 | 49.6 | 1.8 | -3.2 |  |
| sharp_gap | close | pin $1-2k | 558-620 | 47.4 | -0.9 | -4.7 |  |
| sharp_gap | close | pin $2k+ | 482-570 | 45.8 | -0.5 | -5.4 |  |
| sharp_gap | close | pin limit <$1k | 213-221 | 49.1 | -0.6 | -4.0 |  |
| money_moving | close | 1-3k bets | 1028-1167 | 46.8 | -1.0 | -7.7 |  |
| money_moving | close | 3k+ bets | 426-490 | 46.5 | -1.3 | -5.5 |  |
| money_moving | close | <1k bets | 265-269 | 49.6 | 2.0 | -2.0 |  |
| money_moving | close | pin $1-2k | 559-622 | 47.3 | -1.1 | -4.8 |  |
| money_moving | close | pin $2k+ | 489-563 | 46.5 | 0.1 | -4.5 |  |
| money_moving | close | pin limit <$1k | 213-227 | 48.4 | -1.2 | -5.3 |  |
| pin_value | close | 1-3k bets | 459-431 | 51.6 | 2.9 | 3.5 |  |
| pin_value | close | 3k+ bets | 161-183 | 46.8 | -2.2 | -9.6 |  |
| pin_value | close | <1k bets | 110-97 | 53.1 | 4.9 | 7.0 |  |
| pin_value | close | pin $1-2k | 335-354 | 48.6 | -0.2 | -3.0 |  |
| pin_value | close | pin $2k+ | 222-229 | 49.2 | 1.6 | 0.5 |  |
| pin_value | close | pin limit <$1k | 175-129 | 57.6 | 7.7 | 10.7 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.8 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.8 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 390-416 | 48.4 | -1.8 | -7.3 |  |
| consensus_gap | close | 3k+ bets | 166-176 | 48.5 | -3.2 | -3.1 |  |
| consensus_gap | close | <1k bets | 98-120 | 45.0 | -3.6 | -15.2 |  |
| consensus_gap | close | pin $1-2k | 198-193 | 50.6 | -0.2 | 3.4 |  |
| consensus_gap | close | pin $2k+ | 206-193 | 51.6 | -2.2 | -3.0 |  |
| consensus_gap | close | pin limit <$1k | 75-64 | 54.0 | 4.0 | 4.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 145-124 | 53.9 | 2.2 | -0.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 258-159 | 61.9 | 2.9 | 2.3 |  |
| consensus_gap+money_moving | close | 1-3k bets | 164-216 | 43.2 | -3.7 | -7.1 |  |
| consensus_gap+pin_move | close | 1-3k bets | 103-85 | 54.8 | 3.9 | 10.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 149-150 | 49.8 | 2.8 | 3.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 162-221 | 42.3 | -4.1 | -8.3 |  |
| follow_move+money_level | close | 1-3k bets | 615-439 | 58.3 | 2.9 | -2.5 |  |
| follow_move+money_moving | close | 1-3k bets | 557-605 | 47.9 | -0.3 | -6.4 |  |
| follow_move+pin_move | close | 1-3k bets | 456-461 | 49.7 | 0.4 | -3.7 |  |
| follow_move+pin_value | close | 1-3k bets | 158-139 | 53.2 | 3.8 | 3.9 |  |
| follow_move+sharp_gap | close | 1-3k bets | 558-606 | 47.9 | -0.2 | -5.9 |  |
| money_level+money_moving | close | 1-3k bets | 715-622 | 53.5 | 1.3 | -3.2 |  |
| money_level+pin_move | close | 1-3k bets | 352-295 | 54.4 | 1.7 | -0.8 |  |
| money_level+pin_value | close | 1-3k bets | 232-196 | 54.2 | 4.3 | 1.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 696-616 | 53.0 | 1.1 | -3.4 |  |
| money_moving+pin_move | close | 1-3k bets | 367-375 | 49.5 | 1.3 | -0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 207-216 | 48.9 | 0.8 | -1.1 |  |
| money_moving+sharp_gap | close | 1-3k bets | 986-1132 | 46.6 | -1.0 | -7.5 |  |
| pin_move+pin_value | close | 1-3k bets | 199-183 | 52.1 | 2.4 | 0.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 371-381 | 49.3 | 1.4 | -0.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 208-222 | 48.4 | 0.3 | -2.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 276-404 | 40.6 | -1.4 | -8.4 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 144-244 | 37.1 | -3.9 | -12.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 40-81 | 33.1 | -5.9 | -14.8 |  |
| follow_move+money_delta | close | 1-3k bets | 187-228 | 45.1 | 0.1 | -8.4 |  |
| money_delta+money_level | close | 1-3k bets | 118-106 | 52.7 | 5.0 | 7.2 |  |
| money_delta+money_moving | close | 1-3k bets | 261-369 | 41.4 | -1.1 | -9.5 |  |
| money_delta+pin_value | close | 1-3k bets | 77-66 | 53.8 | 6.4 | 9.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 260-366 | 41.5 | -1.1 | -9.3 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 134-147 | 47.7 | 2.0 | -1.6 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-38 | 41.5 | 2.3 | 12.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 65-46 | 58.6 | 11.4 | 13.5 |  |
| pin_move+pin_rlm | close | 1-3k bets | 160-164 | 49.4 | 6.0 | 8.8 |  |
| pin_rlm+pin_value | close | 1-3k bets | 50-41 | 54.9 | 8.2 | 20.4 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 170-202 | 45.7 | 4.0 | 5.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 92-116 | 44.2 | 2.7 | -2.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 165-194 | 46.0 | 4.1 | 6.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 32-44 | 42.1 | 1.8 | 2.7 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 247-322 | 43.4 | 0.4 | -5.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 128-171 | 42.8 | -0.3 | -10.7 |  |
| money_level+rlm_ratio | close | 1-3k bets | 101-90 | 52.9 | 4.9 | 2.6 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 240-311 | 43.6 | 0.4 | -4.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 140-147 | 48.8 | 4.8 | 3.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 45-37 | 54.9 | 6.6 | 5.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 247-322 | 43.4 | 0.4 | -5.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-51 | 30.1 | -7.3 | -17.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 132-157 | 45.7 | 3.0 | -2.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 138-240 | 36.5 | -4.4 | -13.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 134-175 | 43.4 | 0.0 | -5.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 63-110 | 36.4 | -3.2 | -13.6 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 132-157 | 45.7 | 3.0 | -2.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 116-212 | 35.4 | -4.3 | -13.3 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 79-140 | 36.1 | -5.5 | -22.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 36-42 | 46.2 | -1.2 | 1.8 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 62-55 | 53.0 | -0.8 | -3.7 |  |
| consensus_gap+money_moving | close | 3k+ bets | 69-97 | 41.6 | -6.8 | -1.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 50-46 | 52.1 | -0.6 | -1.6 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -4.9 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 59-61 | 49.2 | 1.5 | -1.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 2.9 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 69-98 | 41.3 | -6.7 | -0.2 |  |
| follow_move+money_moving | close | 3k+ bets | 209-249 | 45.6 | -2.6 | -11.0 |  |
| follow_move+pin_move | close | 3k+ bets | 200-213 | 48.4 | -1.3 | -5.8 |  |
| follow_move+pin_rlm | close | 3k+ bets | 63-74 | 46.0 | 3.3 | -0.6 |  |
| follow_move+pin_value | close | 3k+ bets | 64-66 | 49.2 | -0.8 | -7.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 97-119 | 44.9 | 1.9 | -4.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 208-248 | 45.6 | -2.2 | -9.8 |  |
| money_moving+pin_move | close | 3k+ bets | 141-181 | 43.8 | -4.3 | -12.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 71-97 | 42.3 | 0.7 | -6.5 |  |
| money_moving+pin_value | close | 3k+ bets | 78-98 | 44.3 | -4.1 | -12.0 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 94-116 | 44.8 | 1.8 | -5.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 414-478 | 46.4 | -1.1 | -5.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 68-84 | 44.7 | 1.4 | -1.4 |  |
| pin_move+pin_value | close | 3k+ bets | 76-87 | 46.6 | -3.0 | -12.1 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 64-73 | 46.7 | 2.6 | -0.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 139-182 | 43.3 | -4.6 | -12.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-25 | 39.0 | -8.9 | -25.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 63-74 | 46.0 | 3.3 | -0.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 72-100 | 41.9 | 0.2 | -7.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-17 | 50.0 | -0.1 | -4.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 78-99 | 44.1 | -4.5 | -12.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 97-119 | 44.9 | 1.9 | -4.6 |  |
| follow_move+money_delta | close | 3k+ bets | 77-103 | 42.8 | -1.4 | -11.4 |  |
| money_level+money_moving | close | 3k+ bets | 262-264 | 49.8 | -2.2 | -7.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 256-261 | 49.5 | -2.3 | -7.5 |  |
| follow_move+money_level | close | 3k+ bets | 211-186 | 53.1 | -2.7 | -10.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 29-29 | 50.0 | 3.3 | 1.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 103-92 | 52.8 | -5.7 | -11.7 |  |
| money_level+pin_move | close | 3k+ bets | 118-130 | 47.6 | -6.6 | -14.7 |  |
| money_level+pin_value | close | 3k+ bets | 76-93 | 45.0 | -5.4 | -16.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.3 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 128-168 | 43.2 | 1.0 | -6.4 |  |
| money_delta+money_moving | close | 3k+ bets | 127-157 | 44.7 | 2.1 | 2.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 57-79 | 41.9 | 1.1 | -7.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 72-101 | 41.6 | -0.4 | -10.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 69-100 | 40.8 | -1.2 | -12.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-32 | 41.8 | 1.7 | 17.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 37-60 | 38.1 | -3.2 | -17.8 |  |
| money_delta+sharp_gap | close | 3k+ bets | 125-154 | 44.8 | 2.3 | 2.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-90 | 45.1 | 2.1 | -1.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 36-51 | 41.4 | 0.9 | -7.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-26 | 42.2 | -7.5 | -19.7 |  |
| money_delta+money_level | close | 3k+ bets | 49-47 | 51.0 | 4.7 | 2.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 18-19 | 48.6 | 3.3 | 3.1 |  |
| money_delta+pin_value | close | 3k+ bets | 36-36 | 50.0 | 2.6 | -3.8 |  |
| money_delta+pin_move | close | 3k+ bets | 63-80 | 44.1 | -1.5 | -7.1 |  |
| money_delta+pin_rlm | close | 3k+ bets | 44-54 | 44.9 | 3.2 | -0.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 53-56 | 48.6 | 6.2 | 3.2 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.8 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 173-140 | 55.3 | 2.7 | -5.1 |  |
| money_level+sharp_gap | close | <1k bets | 178-142 | 55.6 | 2.7 | -5.4 |  |
| money_moving+sharp_gap | close | <1k bets | 259-265 | 49.4 | 1.8 | -2.5 |  |
| consensus_gap+money_level | close | <1k bets | 61-45 | 57.5 | -1.4 | -14.6 |  |
| consensus_gap+money_moving | close | <1k bets | 40-60 | 40.0 | -6.4 | -15.2 |  |
| consensus_gap+pin_move | close | <1k bets | 14-21 | 40.0 | -12.4 | -18.4 |  |
| consensus_gap+pin_value | close | <1k bets | 29-30 | 49.2 | 3.3 | 8.5 |  |
| consensus_gap+sharp_gap | close | <1k bets | 41-62 | 39.8 | -6.5 | -16.3 |  |
| money_level+pin_move | close | <1k bets | 78-72 | 52.0 | -1.6 | -6.9 |  |
| money_level+pin_value | close | <1k bets | 48-46 | 51.1 | 1.0 | -4.3 |  |
| money_moving+pin_move | close | <1k bets | 78-76 | 50.6 | 2.9 | 8.9 |  |
| money_moving+pin_value | close | <1k bets | 47-39 | 54.7 | 7.1 | 18.5 |  |
| pin_move+pin_value | close | <1k bets | 49-45 | 52.1 | 2.7 | 2.4 |  |
| pin_move+sharp_gap | close | <1k bets | 78-77 | 50.3 | 2.2 | 6.1 |  |
| pin_value+sharp_gap | close | <1k bets | 46-38 | 54.8 | 7.0 | 19.1 |  |
| follow_move+money_delta | close | <1k bets | 36-47 | 43.4 | -0.1 | -5.2 |  |
| follow_move+money_moving | close | <1k bets | 126-120 | 51.2 | 2.8 | 0.2 |  |
| follow_move+pin_move | close | <1k bets | 101-94 | 51.8 | 1.3 | 3.5 |  |
| follow_move+sharp_gap | close | <1k bets | 126-120 | 51.2 | 2.4 | -1.8 |  |
| money_delta+money_moving | close | <1k bets | 55-86 | 39.0 | -1.3 | -2.3 |  |
| money_delta+pin_move | close | <1k bets | 20-32 | 38.5 | -5.8 | -11.0 |  |
| money_delta+sharp_gap | close | <1k bets | 55-86 | 39.0 | -1.3 | -2.3 |  |
| follow_move+rlm_quiet | close | <1k bets | 70-96 | 42.2 | 0.2 | -7.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 58-62 | 48.3 | 5.7 | 6.8 |  |
| money_delta+rlm_quiet | close | <1k bets | 19-28 | 40.4 | 0.2 | -2.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 27-35 | 43.5 | 2.1 | -0.7 |  |
| money_moving+rlm_quiet | close | <1k bets | 44-40 | 52.4 | 11.1 | 23.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 58-62 | 48.3 | 5.7 | 6.8 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 35-35 | 50.0 | 9.8 | 19.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 42-40 | 51.2 | 9.7 | 18.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 58-62 | 48.3 | 5.7 | 6.8 |  |
| follow_move+money_level | close | <1k bets | 147-100 | 59.5 | 2.0 | -6.8 |  |
| consensus_gap+money_delta | close | <1k bets | 10-27 | 27.0 | -8.4 | -12.1 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.0 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 18-29 | 38.3 | -1.0 | -4.2 |  |
| money_moving+pin_rlm | close | <1k bets | 41-43 | 48.8 | 7.4 | 18.1 |  |
| pin_rlm+sharp_gap | close | <1k bets | 41-43 | 48.8 | 7.4 | 18.1 |  |
| money_delta+pin_value | close | <1k bets | 16-11 | 59.3 | 13.3 | 38.7 |  |
| consensus_gap+follow_move | close | <1k bets | 27-26 | 50.9 | -3.6 | -20.3 |  |
| follow_move+pin_rlm | close | <1k bets | 32-30 | 51.6 | 9.0 | 23.7 |  |
| follow_move+pin_value | close | <1k bets | 36-25 | 59.0 | 9.8 | 12.1 |  |
| pin_move+pin_rlm | close | <1k bets | 39-32 | 54.9 | 11.2 | 30.8 |  |
| pin_move+rlm_quiet | close | <1k bets | 32-29 | 52.5 | 7.7 | 29.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 32-28 | 53.3 | 8.9 | 27.1 |  |
| pin_rlm+pin_value | close | <1k bets | 10-5 | 66.7 | 21.5 | 49.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 20-16 | 55.6 | 15.6 | 47.6 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 32-30 | 51.6 | 9.0 | 23.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 11-8 | 57.9 | 8.2 | 11.2 |  |
| pin_value+rlm_ratio | close | <1k bets | 8-3 | 72.7 | 23.6 | 39.1 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-8 | 27.3 | -8.9 | -47.8 |  |
| money_delta+money_level | close | <1k bets | 17-26 | 39.5 | -4.6 | -21.6 |  |
| money_level+rlm_ratio | close | <1k bets | 18-22 | 45.0 | -0.7 | -12.6 |  |
| money_level+pin_rlm | close | <1k bets | 13-13 | 50.0 | 4.6 | -2.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.9 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 77-66 | 53.8 | 0.9 | -1.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 84-101 | 45.4 | -3.2 | 3.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 75-70 | 51.7 | -0.4 | 5.7 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-21 | 47.5 | 4.8 | 27.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 105-113 | 48.2 | 1.0 | -0.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 21-18 | 53.8 | 8.9 | 14.0 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 82-99 | 45.3 | -2.6 | 4.0 |  |
| follow_move+money_moving | close | pin $1-2k | 313-347 | 47.4 | -1.3 | -6.1 |  |
| follow_move+pin_move | close | pin $1-2k | 337-358 | 48.5 | -1.3 | -4.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 108-113 | 48.9 | 3.7 | 6.5 |  |
| follow_move+pin_value | close | pin $1-2k | 120-124 | 49.2 | -0.5 | -7.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 153-161 | 48.7 | 3.6 | 3.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 316-346 | 47.7 | -1.0 | -5.7 |  |
| money_moving+pin_move | close | pin $1-2k | 274-296 | 48.1 | -0.8 | -2.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 124-134 | 48.1 | 3.8 | 8.5 |  |
| money_moving+pin_value | close | pin $1-2k | 140-168 | 45.5 | -2.9 | -8.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 151-154 | 49.5 | 4.1 | 5.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 542-603 | 47.3 | -0.9 | -4.4 |  |
| pin_move+pin_rlm | close | pin $1-2k | 124-124 | 50.0 | 4.8 | 11.4 |  |
| pin_move+pin_value | close | pin $1-2k | 143-166 | 46.3 | -3.6 | -11.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 118-112 | 51.3 | 5.1 | 10.3 |  |
| pin_move+sharp_gap | close | pin $1-2k | 276-301 | 47.8 | -0.7 | -2.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 32-38 | 45.7 | -2.8 | -8.5 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 108-113 | 48.9 | 3.7 | 6.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 127-141 | 47.4 | 3.4 | 6.8 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 35-33 | 51.5 | 2.4 | -2.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 139-165 | 45.7 | -2.6 | -8.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 153-161 | 48.7 | 3.6 | 3.7 |  |
| follow_move+money_level | close | pin $1-2k | 313-282 | 52.6 | -1.3 | -7.3 |  |
| money_level+rlm_ratio | close | pin $1-2k | 61-51 | 54.5 | 6.8 | 6.0 |  |
| money_level+sharp_gap | close | pin $1-2k | 358-367 | 49.4 | -1.9 | -8.5 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-18 | 37.9 | -4.3 | -12.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 147-205 | 41.8 | -2.2 | -8.9 |  |
| money_level+money_moving | close | pin $1-2k | 361-370 | 49.4 | -2.0 | -8.7 |  |
| consensus_gap+money_level | close | pin $1-2k | 120-97 | 55.3 | -1.5 | -5.3 |  |
| money_level+pin_value | close | pin $1-2k | 159-161 | 49.7 | -0.2 | -7.3 |  |
| money_level+pin_move | close | pin $1-2k | 251-245 | 50.6 | -1.9 | -7.3 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 88-112 | 44.0 | 0.2 | 0.4 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 103-126 | 45.0 | -0.3 | 0.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 53-75 | 41.4 | -2.2 | -0.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 71-96 | 42.5 | -0.5 | -0.6 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 88-113 | 43.8 | -0.0 | -0.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 43-37 | 53.8 | 7.2 | 5.8 |  |
| follow_move+money_delta | close | pin $1-2k | 115-128 | 47.3 | 1.5 | -4.4 |  |
| money_delta+money_moving | close | pin $1-2k | 155-179 | 46.4 | 2.3 | 1.7 |  |
| money_delta+pin_move | close | pin $1-2k | 107-109 | 49.5 | 2.8 | 2.3 |  |
| money_delta+pin_rlm | close | pin $1-2k | 72-83 | 46.5 | 3.3 | 1.0 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 83-90 | 48.0 | 3.4 | -1.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 155-177 | 46.7 | 2.6 | 2.4 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.8 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 67-59 | 53.2 | 5.2 | 3.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 26-31 | 45.6 | 4.5 | 30.7 |  |
| money_delta+pin_value | close | pin $1-2k | 62-58 | 51.7 | 3.7 | 5.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 45-76 | 37.2 | -6.0 | -20.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 29-46 | 38.7 | -10.3 | -25.3 |  |
| consensus_gap+follow_move | close | pin $2k+ | 68-54 | 55.7 | -0.3 | -6.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-38 | 32.1 | -5.0 | -33.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 137-100 | 57.8 | -4.8 | -10.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 77-111 | 41.0 | -7.1 | -9.3 |  |
| consensus_gap+pin_move | close | pin $2k+ | 66-62 | 51.6 | -0.4 | -2.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 77-80 | 49.0 | 3.9 | 6.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-18 | 25.0 | -10.4 | -45.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 78-115 | 40.4 | -7.8 | -9.5 |  |
| follow_move+money_delta | close | pin $2k+ | 71-101 | 41.3 | 0.4 | -10.5 |  |
| follow_move+money_level | close | pin $2k+ | 264-191 | 58.0 | -0.6 | -6.1 |  |
| follow_move+money_moving | close | pin $2k+ | 227-256 | 47.0 | 0.3 | -6.9 |  |
| follow_move+pin_move | close | pin $2k+ | 310-300 | 50.8 | 1.5 | -1.2 |  |
| follow_move+pin_value | close | pin $2k+ | 71-58 | 55.0 | 6.0 | 11.3 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 87-133 | 39.5 | 2.4 | -8.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 223-257 | 46.5 | -0.0 | -7.4 |  |
| money_delta+money_level | close | pin $2k+ | 45-42 | 51.7 | 7.1 | 5.8 |  |
| money_delta+money_moving | close | pin $2k+ | 125-181 | 40.8 | 2.0 | -5.5 |  |
| money_delta+pin_move | close | pin $2k+ | 70-103 | 40.5 | -1.6 | -11.1 |  |
| money_delta+pin_value | close | pin $2k+ | 39-42 | 48.1 | 3.0 | -2.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 44-70 | 38.6 | 1.4 | -11.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 123-180 | 40.6 | 1.7 | -6.0 |  |
| money_level+money_moving | close | pin $2k+ | 323-304 | 51.5 | -1.0 | -6.2 |  |
| money_level+pin_move | close | pin $2k+ | 205-169 | 54.8 | -0.8 | -4.3 |  |
| money_level+pin_value | close | pin $2k+ | 104-104 | 50.0 | -0.1 | -7.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 27-32 | 45.8 | 1.0 | -6.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 319-308 | 50.9 | -1.5 | -6.9 |  |
| money_moving+pin_move | close | pin $2k+ | 208-232 | 47.3 | 0.8 | -2.9 |  |
| money_moving+pin_value | close | pin $2k+ | 112-125 | 47.3 | 0.3 | 0.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 87-131 | 39.9 | 2.8 | -7.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 477-558 | 46.1 | -0.2 | -4.8 |  |
| pin_move+pin_value | close | pin $2k+ | 104-93 | 52.8 | 3.7 | 1.1 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 69-93 | 42.6 | 4.5 | 0.5 |  |
| pin_move+sharp_gap | close | pin $2k+ | 207-235 | 46.8 | 0.4 | -3.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-11 | 52.2 | 5.5 | 1.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 112-129 | 46.5 | -0.6 | -1.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 87-133 | 39.5 | 2.4 | -8.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-34 | 27.7 | -7.0 | -23.0 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -3.0 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 70-106 | 39.8 | 3.8 | -5.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 141-183 | 43.5 | 5.6 | 2.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 93-150 | 38.3 | 2.6 | -3.5 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 68-105 | 39.3 | 3.8 | -6.0 |  |
| pin_move+pin_rlm | close | pin $2k+ | 81-104 | 43.8 | 6.4 | 5.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 99-125 | 44.2 | 4.9 | 2.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 44-80 | 35.5 | 2.6 | -9.0 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 70-106 | 39.8 | 3.8 | -5.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 93-152 | 38.0 | 2.3 | -4.3 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 52-90 | 36.6 | 3.6 | -7.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 67-106 | 38.7 | 3.1 | -7.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 49-87 | 36.0 | 0.3 | -10.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 28-22 | 56.0 | 12.2 | 13.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 18-23 | 43.9 | 1.7 | 8.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 40-65 | 38.1 | 0.7 | -13.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-15 | 50.0 | 4.8 | 28.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 47-56 | 45.6 | -3.8 | -12.4 |  |
| money_level+money_moving | close | pin limit <$1k | 127-132 | 49.0 | -0.8 | -6.3 |  |
| money_level+sharp_gap | close | pin limit <$1k | 122-126 | 49.2 | -0.7 | -6.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 201-209 | 49.0 | -0.6 | -4.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 40-36 | 52.6 | 2.1 | -2.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 26-20 | 56.5 | 7.5 | 16.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 56-48 | 53.8 | 4.3 | 5.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 125-134 | 48.3 | -1.3 | -7.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 129-133 | 49.2 | -0.4 | -5.6 |  |
| money_level+pin_move | close | pin limit <$1k | 92-86 | 51.7 | 1.7 | -1.5 |  |
| money_level+pin_value | close | pin limit <$1k | 93-71 | 56.7 | 6.6 | 7.3 |  |
| pin_move+pin_value | close | pin limit <$1k | 77-57 | 57.5 | 7.6 | 12.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 29-17 | 63.0 | 13.5 | 17.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 35-33 | 51.5 | 2.5 | 4.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 37-35 | 51.4 | 2.3 | 3.4 |  |
| follow_move+money_level | close | pin limit <$1k | 102-103 | 49.8 | -0.5 | -5.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 110-113 | 49.3 | -0.4 | -5.5 |  |
| follow_move+pin_value | close | pin limit <$1k | 67-49 | 57.8 | 7.9 | 9.7 |  |
| money_moving+pin_move | close | pin limit <$1k | 104-107 | 49.3 | -0.3 | -3.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 80-61 | 56.7 | 7.1 | 10.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 105-107 | 49.5 | -0.1 | -3.2 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 81-66 | 55.1 | 5.4 | 7.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 78-76 | 50.6 | 1.1 | -2.6 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 49-47 | 51.0 | 1.6 | -2.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 67-71 | 48.6 | -0.8 | -3.7 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-9 | 57.1 | 9.4 | 29.4 |  |
| money_delta+money_level | close | pin limit <$1k | 28-31 | 47.5 | -2.3 | -9.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 28-13 | 68.3 | 18.9 | 40.7 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 66-69 | 48.9 | -0.5 | -3.1 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 40-47 | 46.0 | -3.2 | -6.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.8 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 33-29 | 53.2 | 4.4 | 9.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 60-50 | 54.5 | 5.5 | 12.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 62-52 | 54.4 | 5.1 | 8.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-10 | 72.2 | 23.0 | 50.2 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 63-52 | 54.8 | 5.7 | 12.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 22-15 | 59.5 | 9.6 | 13.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 19-23 | 45.2 | -3.7 | -13.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 38-43 | 46.9 | -2.5 | -9.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 49-42 | 53.8 | 4.5 | 3.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 77-64 | 54.6 | 5.3 | 5.2 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-37 | 50.7 | 1.4 | -2.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 43-46 | 48.3 | -1.0 | -7.1 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 72-61 | 54.1 | 4.8 | 4.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 49-43 | 53.3 | 3.9 | 2.4 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 22-22 | 50.0 | 1.1 | -3.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 49-42 | 53.8 | 4.5 | 3.5 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 42-37 | 53.2 | 3.9 | 2.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 77-64 | 54.6 | 5.3 | 5.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 7.0 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-24 | 54.7 | 5.3 | 6.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 23-13 | 63.9 | 14.1 | 22.3 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.3 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.8 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 63-73 | 46.3 | 9.3 | 23.8 | 0.59 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.1 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-28 | 33.3 | -16.4 | -38.6 | 0.08 |
| pin_move | early | pin $1-2k | 2-12 | 14.3 | -35.3 | -75.3 | -0.03 |
| pin_move | early | pin limit <$1k | 12-20 | 37.5 | -12.9 | -30.2 | 0.39 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.3 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.8 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -19.2 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.4 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.7 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.8 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 932-816 | 53.3 | 2.7 | -1.7 | 0.15 |
| follow_move | early | pin $1-2k | 43-34 | 55.8 | 6.3 | 5.3 | -0.39 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 65-63 | 50.8 | 1.1 | -3.4 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 38-33 | 53.5 | 14.9 | 46.5 | 0.59 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.6 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.1 | 59.7 | 0.33 |
| money_level | early | <1k bets | 240-167 | 59.0 | 0.2 | -7.3 | -0.26 |
| money_level | early | pin $1-2k | 25-14 | 64.1 | 1.4 | -3.0 | 0.06 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.2 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.0 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 196-174 | 53.0 | 3.9 | 6.1 | 0.24 |
| sharp_gap | early | pin $1-2k | 18-19 | 48.6 | -5.1 | -11.9 | -0.4 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.8 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 145-123 | 54.1 | 3.8 | 4.8 | 0.22 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.8 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.3 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 62-65 | 48.8 | -0.4 | -7.7 | 0.07 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.3 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 57-45 | 55.9 | 6.0 | 5.8 | 0.01 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.4 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.0 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.2 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 456-497 | 47.8 | -2.3 | -9.5 | 0.43 |
| consensus_gap | early | pin $1-2k | 24-26 | 48.0 | -0.8 | -9.6 | 0.38 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 27-40 | 40.3 | -10.1 | -18.8 | 0.16 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.2 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.8 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.8 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.3 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.3 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.0 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.8 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.6 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.5 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.5 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.0 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.8 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.1 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.6 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.2 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.4 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.8 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.8 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.8 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.6 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.3 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 70-66 | 51.5 | -1.8 | -4.5 | 1.05 |
| consensus_gap+money_level | early | <1k bets | 61-42 | 59.2 | -4.6 | -8.9 | -0.14 |
| consensus_gap+sharp_gap | early | <1k bets | 43-58 | 42.6 | -8.3 | -10.6 | 0.46 |
| follow_move+money_level | early | <1k bets | 115-55 | 67.6 | 7.9 | 0.3 | 0.04 |
| follow_move+sharp_gap | early | <1k bets | 99-58 | 63.1 | 13.9 | 26.2 | 0.49 |
| money_level+sharp_gap | early | <1k bets | 134-91 | 59.6 | 3.5 | -2.8 | -0.03 |
| follow_move+money_moving | early | <1k bets | 71-48 | 59.7 | 9.1 | 24.1 | 0.49 |
| money_level+money_moving | early | <1k bets | 83-55 | 60.1 | 2.9 | -3.2 | -0.07 |
| money_moving+sharp_gap | early | <1k bets | 89-75 | 54.3 | 5.9 | 14.0 | 0.36 |
| consensus_gap+money_moving | early | <1k bets | 24-27 | 47.1 | -4.1 | -6.9 | 0.64 |
| follow_move+pin_value | early | <1k bets | 20-18 | 52.6 | 2.8 | -0.8 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 63-73 | 46.3 | 9.3 | 23.8 | 0.59 |
| money_moving+rlm_quiet | early | <1k bets | 23-23 | 50.0 | 11.7 | 58.3 | 0.76 |
| rlm_quiet+sharp_gap | early | <1k bets | 29-26 | 52.7 | 15.2 | 54.9 | 0.35 |
| follow_move+rlm_ratio | early | <1k bets | 38-33 | 53.5 | 14.9 | 46.5 | 0.59 |
| rlm_quiet+rlm_ratio | early | <1k bets | 26-20 | 56.5 | 19.6 | 72.8 | 0.22 |
| rlm_ratio+sharp_gap | early | <1k bets | 38-33 | 53.5 | 14.9 | 46.5 | 0.59 |
| pin_move+pin_value | early | <1k bets | 5-15 | 25.0 | -25.5 | -51.8 | 0.36 |
| follow_move+pin_move | early | <1k bets | 9-12 | 42.9 | -5.6 | -20.9 | 0.24 |
| consensus_gap+pin_value | early | <1k bets | 24-27 | 47.1 | -0.6 | -11.7 | 0.18 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.4 | -52.3 | -0.45 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.6 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 15.0 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-8 | 20.0 | -29.7 | -61.4 | -0.08 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.8 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.8 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.7 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.2 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.3 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.3 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -19.2 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.9 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 10-13 | 43.5 | 2.6 | -9.9 | 1.42 |
| money_moving+rlm_ratio | early | <1k bets | 20-14 | 58.8 | 19.5 | 91.1 | 1.05 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 8.0 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.5 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.6 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 4.5 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 4.5 | -35.8 | -1.27 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.2 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.7 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.8 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 8-5 | 61.5 | -4.0 | -2.1 | 0.4 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -40.1 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -1.0 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.1 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 1.0 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.8 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.6 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.7 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -13.7 | 16.0 | -2.38 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.0 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.2 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-10 | 60.0 | -1.9 | -8.6 | -0.22 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.5 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 7-7 | 50.0 | 0.0 | -4.2 | 0.37 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 2.7 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.8 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.3 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.2 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.5 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.6 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.4 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.4 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.2 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-4 | 20.0 | -25.8 | -61.1 | -1.06 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.2 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.2 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.2 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.2 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.4 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 28-20 | 58.3 | 8.8 | 8.7 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.3 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.0 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.2 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 22-21 | 51.2 | 1.9 | -3.6 | 0.25 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.1 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.4 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 21-17 | 55.3 | 5.8 | 4.5 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.9 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.5 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.1 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.1 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.8 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.6 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.9 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.9 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 22.1 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -9.9 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.1 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.4 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-12 | 29.4 | -21.3 | -43.3 | 0.42 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.3 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.0 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.8 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.3 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.2 | -3.7 | 0.25 |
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
| rlm_quiet | close | 1-3k bets | 160-236 | 40.4 | -1.8 | -8.8 |  |
| rlm_quiet | close | 3k+ bets | 84-108 | 43.8 | 1.4 | -5.5 |  |
| rlm_quiet | close | <1k bets | 48-68 | 41.4 | -1.2 | -7.7 |  |
| rlm_quiet | close | pin $1-2k | 101-124 | 44.9 | 0.3 | -4.2 |  |
| rlm_quiet | close | pin $2k+ | 88-120 | 42.3 | 3.7 | 4.7 |  |
| rlm_quiet | close | pin limit <$1k | 42-40 | 51.2 | 2.2 | -1.2 |  |
| pin_move | close | 1-3k bets | 326-308 | 51.4 | 2.5 | 1.5 |  |
| pin_move | close | 3k+ bets | 141-161 | 46.7 | -3.3 | -8.1 |  |
| pin_move | close | <1k bets | 82-70 | 53.9 | 3.9 | 10.2 |  |
| pin_move | close | pin $1-2k | 247-242 | 50.5 | 1.0 | -0.1 |  |
| pin_move | close | pin $2k+ | 227-224 | 50.3 | 1.2 | 1.3 |  |
| pin_move | close | pin limit <$1k | 75-76 | 49.7 | -0.1 | -5.0 |  |
| money_delta | close | 1-3k bets | 166-203 | 45.0 | 1.7 | -5.7 |  |
| money_delta | close | 3k+ bets | 86-94 | 47.8 | 4.0 | 1.2 |  |
| money_delta | close | <1k bets | 38-51 | 42.7 | -0.3 | 13.2 |  |
| money_delta | close | pin $1-2k | 108-114 | 48.6 | 3.3 | 3.6 |  |
| money_delta | close | pin $2k+ | 89-117 | 43.2 | 2.5 | -1.3 |  |
| money_delta | close | pin limit <$1k | 35-32 | 52.2 | 3.3 | 0.3 |  |
| pin_rlm | close | 1-3k bets | 83-108 | 43.5 | 2.4 | -5.5 |  |
| pin_rlm | close | 3k+ bets | 40-54 | 42.6 | 1.2 | -5.3 |  |
| pin_rlm | close | <1k bets | 20-22 | 47.6 | 5.4 | 25.2 |  |
| pin_rlm | close | pin $1-2k | 66-75 | 46.8 | 2.9 | 3.2 |  |
| pin_rlm | close | pin $2k+ | 55-86 | 39.0 | 2.8 | -4.7 |  |
| pin_rlm | close | pin limit <$1k | 22-23 | 48.9 | 0.0 | -6.0 |  |
| follow_move | close | 1-3k bets | 483-497 | 49.3 | 0.0 | -5.1 |  |
| follow_move | close | 3k+ bets | 207-225 | 47.9 | -1.7 | -8.8 |  |
| follow_move | close | <1k bets | 145-137 | 51.4 | 1.3 | -3.9 |  |
| follow_move | close | pin $1-2k | 280-280 | 50.0 | 0.4 | -3.8 |  |
| follow_move | close | pin $2k+ | 267-267 | 50.0 | 0.4 | -2.0 |  |
| follow_move | close | pin limit <$1k | 96-94 | 50.5 | 0.6 | -3.7 |  |
| rlm_ratio | close | 1-3k bets | 121-167 | 42.0 | 0.3 | -6.9 |  |
| rlm_ratio | close | 3k+ bets | 49-75 | 39.5 | -2.4 | -16.7 |  |
| rlm_ratio | close | <1k bets | 32-36 | 47.1 | 4.6 | 11.4 |  |
| rlm_ratio | close | pin $1-2k | 83-88 | 48.5 | 4.4 | 4.6 |  |
| rlm_ratio | close | pin $2k+ | 49-80 | 38.0 | 1.3 | -8.3 |  |
| rlm_ratio | close | pin limit <$1k | 33-30 | 52.4 | 3.4 | 0.6 |  |
| money_level | close | 1-3k bets | 627-475 | 56.9 | 1.9 | -3.2 |  |
| money_level | close | 3k+ bets | 257-248 | 50.9 | -3.8 | -11.2 |  |
| money_level | close | <1k bets | 183-122 | 60.0 | 4.3 | -2.6 |  |
| money_level | close | pin $1-2k | 320-309 | 50.9 | -2.6 | -10.4 |  |
| money_level | close | pin $2k+ | 329-268 | 55.1 | -1.5 | -7.7 |  |
| money_level | close | pin limit <$1k | 106-102 | 51.0 | 0.2 | -3.6 |  |
| sharp_gap | close | 1-3k bets | 493-555 | 47.0 | -0.6 | -7.9 |  |
| sharp_gap | close | 3k+ bets | 213-273 | 43.8 | -3.7 | -12.6 |  |
| sharp_gap | close | <1k bets | 153-134 | 53.3 | 5.4 | 6.8 |  |
| sharp_gap | close | pin $1-2k | 283-316 | 47.2 | -0.5 | -4.2 |  |
| sharp_gap | close | pin $2k+ | 259-315 | 45.1 | -1.3 | -7.6 |  |
| sharp_gap | close | pin limit <$1k | 98-99 | 49.7 | 0.1 | -5.0 |  |
| money_moving | close | 1-3k bets | 503-550 | 47.8 | -0.0 | -6.7 |  |
| money_moving | close | 3k+ bets | 217-270 | 44.6 | -3.3 | -12.0 |  |
| money_moving | close | <1k bets | 153-132 | 53.7 | 5.8 | 8.1 |  |
| money_moving | close | pin $1-2k | 288-313 | 47.9 | -0.0 | -3.3 |  |
| money_moving | close | pin $2k+ | 265-310 | 46.1 | -0.4 | -6.0 |  |
| money_moving | close | pin limit <$1k | 102-100 | 50.5 | 0.8 | -3.5 |  |
| pin_value | close | 1-3k bets | 239-201 | 54.3 | 4.7 | 6.6 |  |
| pin_value | close | 3k+ bets | 80-97 | 45.2 | -4.5 | -13.9 |  |
| pin_value | close | <1k bets | 56-53 | 51.4 | 2.3 | 3.7 |  |
| pin_value | close | pin $1-2k | 172-170 | 50.3 | 0.8 | -1.2 |  |
| pin_value | close | pin $2k+ | 123-116 | 51.5 | 2.3 | 2.7 |  |
| pin_value | close | pin limit <$1k | 82-66 | 55.4 | 5.2 | 5.3 |  |
| consensus_gap | close | 1-3k bets | 181-142 | 56.0 | 3.0 | 0.2 |  |
| consensus_gap | close | 3k+ bets | 85-81 | 51.2 | -4.3 | -11.7 |  |
| consensus_gap | close | <1k bets | 58-42 | 58.0 | 4.7 | 3.0 |  |
| consensus_gap | close | pin $1-2k | 90-74 | 54.9 | 2.0 | 9.8 |  |
| consensus_gap | close | pin $2k+ | 123-88 | 58.3 | 0.9 | 0.0 |  |
| consensus_gap | close | pin limit <$1k | 25-21 | 54.3 | 5.1 | 3.3 |  |
| follow_move+pin_move | close | 1-3k bets | 233-237 | 49.6 | 0.9 | -2.2 |  |
| money_delta+money_moving | close | 1-3k bets | 122-168 | 42.1 | 0.2 | -9.2 |  |
| money_delta+sharp_gap | close | 1-3k bets | 122-167 | 42.2 | 0.4 | -8.8 |  |
| money_moving+sharp_gap | close | 1-3k bets | 487-541 | 47.4 | -0.3 | -7.0 |  |
| consensus_gap+money_level | close | 1-3k bets | 118-65 | 64.5 | 5.0 | 2.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 160-236 | 40.4 | -1.8 | -8.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 82-107 | 43.4 | 0.3 | -3.7 |  |
| consensus_gap+follow_move | close | 1-3k bets | 57-44 | 56.4 | 4.6 | 0.6 |  |
| follow_move+money_level | close | 1-3k bets | 245-187 | 56.7 | 1.7 | -2.1 |  |
| money_level+money_moving | close | 1-3k bets | 337-290 | 53.7 | 1.7 | -3.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 329-290 | 53.2 | 1.2 | -4.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 67-67 | 50.0 | 0.6 | -2.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 50-32 | 61.0 | 10.2 | 21.4 |  |
| consensus_gap+pin_value | close | 1-3k bets | 63-50 | 55.8 | 7.0 | 12.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 67-69 | 49.3 | 0.0 | -3.5 |  |
| follow_move+money_moving | close | 1-3k bets | 255-288 | 47.0 | -0.4 | -6.0 |  |
| follow_move+pin_value | close | 1-3k bets | 84-63 | 57.1 | 6.7 | 14.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 255-291 | 46.7 | -0.6 | -6.7 |  |
| money_level+pin_move | close | 1-3k bets | 159-122 | 56.6 | 3.8 | 3.1 |  |
| money_level+pin_value | close | 1-3k bets | 121-97 | 55.5 | 5.1 | 3.5 |  |
| money_moving+pin_move | close | 1-3k bets | 175-168 | 51.0 | 3.7 | 2.1 |  |
| money_moving+pin_value | close | 1-3k bets | 107-95 | 53.0 | 3.9 | 4.1 |  |
| pin_move+pin_value | close | 1-3k bets | 100-86 | 53.8 | 3.3 | 1.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 172-174 | 49.7 | 2.5 | -0.5 |  |
| pin_value+sharp_gap | close | 1-3k bets | 106-98 | 52.0 | 2.8 | 2.2 |  |
| follow_move+money_delta | close | 1-3k bets | 92-119 | 43.6 | 0.2 | -9.4 |  |
| money_delta+pin_move | close | 1-3k bets | 64-67 | 48.9 | 5.3 | -3.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 48-87 | 35.6 | -5.2 | -22.2 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 121-167 | 42.0 | 0.3 | -6.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 83-137 | 37.7 | -2.9 | -11.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 120-161 | 42.7 | 0.9 | -5.3 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 66-124 | 34.7 | -4.9 | -15.7 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 82-140 | 36.9 | -3.8 | -13.7 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 121-167 | 42.0 | 0.3 | -6.9 |  |
| money_delta+money_level | close | 1-3k bets | 44-34 | 56.4 | 9.5 | 11.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-21 | 32.3 | -6.7 | -32.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 13-14 | 48.1 | 8.7 | 0.1 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 62-94 | 39.7 | -1.3 | -14.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-11 | 47.6 | 7.0 | 2.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 26-17 | 60.5 | 14.8 | 18.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 83-103 | 44.6 | 3.4 | -3.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 83-108 | 43.5 | 2.4 | -5.5 |  |
| money_level+rlm_ratio | close | 1-3k bets | 42-34 | 55.3 | 9.1 | 8.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 15-17 | 46.9 | 6.5 | 9.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 70-85 | 45.2 | 3.8 | -0.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 43-62 | 41.0 | 1.0 | -17.8 |  |
| pin_move+pin_rlm | close | 1-3k bets | 81-86 | 48.5 | 6.2 | 5.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 73-79 | 48.0 | 5.5 | 5.1 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 39-68 | 36.4 | -3.2 | -12.2 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 70-85 | 45.2 | 3.8 | -0.2 |  |
| money_delta+pin_value | close | 1-3k bets | 33-21 | 61.1 | 14.4 | 27.1 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 22-22 | 50.0 | 1.4 | 18.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 20-15 | 57.1 | 8.6 | 9.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 21-17 | 55.3 | 7.9 | 6.1 |  |
| money_level+money_moving | close | 3k+ bets | 120-143 | 45.6 | -6.5 | -15.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 115-143 | 44.6 | -7.3 | -16.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 212-268 | 44.2 | -3.4 | -12.1 |  |
| follow_move+money_delta | close | 3k+ bets | 39-56 | 41.1 | -2.5 | -15.2 |  |
| follow_move+money_level | close | 3k+ bets | 92-96 | 48.9 | -6.8 | -17.7 |  |
| follow_move+money_moving | close | 3k+ bets | 108-143 | 43.0 | -4.7 | -16.6 |  |
| follow_move+pin_move | close | 3k+ bets | 108-123 | 46.8 | -2.9 | -8.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 33-43 | 43.4 | 2.0 | -7.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 49-75 | 39.5 | -2.4 | -16.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 105-143 | 42.3 | -5.0 | -16.5 |  |
| money_delta+money_level | close | 3k+ bets | 18-25 | 41.9 | -4.8 | -16.2 |  |
| money_delta+money_moving | close | 3k+ bets | 67-74 | 47.5 | 4.6 | 2.6 |  |
| money_delta+pin_move | close | 3k+ bets | 28-38 | 42.4 | -3.4 | -7.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 23-27 | 46.0 | 4.3 | 5.3 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 25-32 | 43.9 | 3.0 | -7.5 |  |
| money_delta+sharp_gap | close | 3k+ bets | 67-74 | 47.5 | 4.6 | 2.6 |  |
| money_level+pin_move | close | 3k+ bets | 52-69 | 43.0 | -12.3 | -25.3 |  |
| money_level+pin_rlm | close | 3k+ bets | 3-10 | 23.1 | -22.9 | -54.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 6-17 | 26.1 | -19.9 | -49.8 |  |
| money_moving+pin_move | close | 3k+ bets | 70-98 | 41.7 | -6.7 | -15.4 |  |
| money_moving+pin_rlm | close | 3k+ bets | 40-52 | 43.5 | 2.1 | -3.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 48-74 | 39.3 | -2.6 | -17.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 37-44 | 45.7 | 2.7 | 1.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 31-41 | 43.1 | 0.3 | -10.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 68-99 | 40.7 | -7.4 | -16.3 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 33-43 | 43.4 | 2.0 | -7.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 40-54 | 42.6 | 1.2 | -5.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 49-75 | 39.5 | -2.4 | -16.7 |  |
| consensus_gap+money_level | close | 3k+ bets | 59-48 | 55.1 | -4.8 | -10.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 36-45 | 44.4 | -7.8 | -17.8 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-46 | 43.2 | -8.5 | -19.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 84-108 | 43.8 | 1.4 | -5.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 48-60 | 44.4 | 1.6 | -3.1 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 27-36 | 42.9 | 1.6 | -8.5 |  |
| money_level+pin_value | close | 3k+ bets | 31-50 | 38.3 | -12.6 | -28.2 |  |
| money_moving+pin_value | close | 3k+ bets | 38-49 | 43.7 | -5.9 | -16.3 |  |
| pin_value+sharp_gap | close | 3k+ bets | 38-51 | 42.7 | -7.1 | -18.1 |  |
| consensus_gap+follow_move | close | 3k+ bets | 32-28 | 53.3 | -3.6 | -10.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 24-28 | 46.2 | -2.9 | -9.8 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 48-69 | 41.0 | -1.3 | -14.4 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 49-69 | 41.5 | -0.7 | -12.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 25-34 | 42.4 | 2.2 | -8.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 38-55 | 40.9 | 0.1 | -12.1 |  |
| pin_move+pin_value | close | 3k+ bets | 43-47 | 47.8 | -2.4 | -9.8 |  |
| follow_move+pin_value | close | 3k+ bets | 31-33 | 48.4 | -2.0 | -8.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 11-9 | 55.0 | 12.9 | 16.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-27 | 50.9 | -3.4 | -9.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 1.1 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 18-17 | 51.4 | 2.4 | 0.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-14 | 46.2 | -3.9 | -12.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -4.0 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.2 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-10 | 50.0 | 0.9 | -5.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-7 | 53.3 | 3.9 | 1.7 |  |
| consensus_gap+money_level | close | <1k bets | 43-18 | 70.5 | 9.9 | 3.7 |  |
| consensus_gap+money_moving | close | <1k bets | 23-20 | 53.5 | 1.9 | 10.9 |  |
| consensus_gap+pin_value | close | <1k bets | 15-16 | 48.4 | -0.2 | 2.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 24-21 | 53.3 | 1.9 | 9.2 |  |
| follow_move+pin_move | close | <1k bets | 59-52 | 53.2 | 3.0 | 11.7 |  |
| follow_move+rlm_quiet | close | <1k bets | 48-68 | 41.4 | -1.2 | -7.7 |  |
| money_level+money_moving | close | <1k bets | 97-63 | 60.6 | 7.8 | 3.8 |  |
| money_level+pin_value | close | <1k bets | 30-29 | 50.8 | 0.9 | -4.3 |  |
| money_level+sharp_gap | close | <1k bets | 99-65 | 60.4 | 7.4 | 2.7 |  |
| money_moving+pin_value | close | <1k bets | 30-23 | 56.6 | 7.9 | 20.7 |  |
| money_moving+sharp_gap | close | <1k bets | 149-130 | 53.4 | 5.7 | 8.2 |  |
| pin_move+rlm_quiet | close | <1k bets | 22-19 | 53.7 | 8.6 | 38.4 |  |
| pin_value+sharp_gap | close | <1k bets | 29-23 | 55.8 | 7.1 | 19.4 |  |
| follow_move+money_moving | close | <1k bets | 72-57 | 55.8 | 8.1 | 12.8 |  |
| follow_move+sharp_gap | close | <1k bets | 70-57 | 55.1 | 7.3 | 11.7 |  |
| money_level+pin_move | close | <1k bets | 44-37 | 54.3 | 1.3 | -1.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 30-28 | 51.7 | 10.0 | 24.2 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 29-27 | 51.8 | 10.0 | 25.2 |  |
| follow_move+money_delta | close | <1k bets | 18-27 | 40.0 | -4.5 | -6.9 |  |
| follow_move+pin_rlm | close | <1k bets | 16-19 | 45.7 | 3.1 | 28.5 |  |
| follow_move+pin_value | close | <1k bets | 18-13 | 58.1 | 8.4 | 10.5 |  |
| follow_move+rlm_ratio | close | <1k bets | 32-36 | 47.1 | 4.6 | 11.4 |  |
| money_delta+money_moving | close | <1k bets | 28-40 | 41.2 | 0.6 | 20.0 |  |
| money_delta+pin_move | close | <1k bets | 7-15 | 31.8 | -12.9 | -4.8 |  |
| money_delta+pin_rlm | close | <1k bets | 6-15 | 28.6 | -11.8 | -9.2 |  |
| money_delta+pin_value | close | <1k bets | 10-3 | 76.9 | 31.3 | 101.3 |  |
| money_delta+rlm_quiet | close | <1k bets | 11-18 | 37.9 | -3.1 | -0.8 |  |
| money_delta+rlm_ratio | close | <1k bets | 11-20 | 35.5 | -5.8 | -7.7 |  |
| money_delta+sharp_gap | close | <1k bets | 28-40 | 41.2 | 0.6 | 20.0 |  |
| money_moving+pin_move | close | <1k bets | 42-35 | 54.5 | 6.8 | 21.9 |  |
| money_moving+pin_rlm | close | <1k bets | 20-22 | 47.6 | 5.4 | 25.2 |  |
| money_moving+rlm_ratio | close | <1k bets | 32-36 | 47.1 | 4.6 | 11.4 |  |
| pin_move+pin_rlm | close | <1k bets | 20-16 | 55.6 | 11.5 | 46.1 |  |
| pin_move+pin_value | close | <1k bets | 24-25 | 49.0 | -1.3 | -7.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 16-15 | 51.6 | 7.5 | 45.1 |  |
| pin_move+sharp_gap | close | <1k bets | 42-35 | 54.5 | 6.8 | 21.9 |  |
| pin_rlm+pin_value | close | <1k bets | 5-2 | 71.4 | 22.8 | 36.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 13-11 | 54.2 | 14.7 | 63.4 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 16-19 | 45.7 | 3.1 | 28.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 20-22 | 47.6 | 5.4 | 25.2 |  |
| pin_value+rlm_quiet | close | <1k bets | 8-4 | 66.7 | 17.1 | 27.9 |  |
| pin_value+rlm_ratio | close | <1k bets | 4-2 | 66.7 | 17.5 | 28.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 25-25 | 50.0 | 9.1 | 24.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 32-36 | 47.1 | 4.6 | 11.4 |  |
| consensus_gap+follow_move | close | <1k bets | 18-6 | 75.0 | 15.6 | 17.1 |  |
| consensus_gap+pin_move | close | <1k bets | 8-8 | 50.0 | -4.6 | -8.9 |  |
| follow_move+money_level | close | <1k bets | 72-41 | 63.7 | 6.5 | 3.0 |  |
| money_delta+money_level | close | <1k bets | 5-9 | 35.7 | -9.6 | -27.1 |  |
| money_level+pin_rlm | close | <1k bets | 4-7 | 36.4 | -12.3 | -31.3 |  |
| money_level+rlm_ratio | close | <1k bets | 5-9 | 35.7 | -10.7 | -32.4 |  |
| consensus_gap+money_delta | close | <1k bets | 6-5 | 54.5 | 13.7 | 108.4 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-1 | 50.0 | 10.0 | -5.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 1.8 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 54.3 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 78-87 | 47.3 | 3.6 | 4.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 78-87 | 47.3 | 3.6 | 4.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 279-307 | 47.6 | -0.2 | -3.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 36-20 | 64.3 | 9.9 | 12.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 57-41 | 58.2 | 1.1 | -4.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 31-37 | 45.6 | -3.2 | 14.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 33-27 | 55.0 | 3.1 | 7.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 40-43 | 48.2 | -0.5 | 5.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 31-37 | 45.6 | -3.2 | 14.5 |  |
| follow_move+money_level | close | pin $1-2k | 135-113 | 54.4 | 0.7 | -3.5 |  |
| follow_move+money_moving | close | pin $1-2k | 161-160 | 50.2 | 2.3 | 0.2 |  |
| follow_move+pin_move | close | pin $1-2k | 173-186 | 48.2 | -1.0 | -3.6 |  |
| follow_move+pin_value | close | pin $1-2k | 64-57 | 52.9 | 2.9 | 0.2 |  |
| follow_move+sharp_gap | close | pin $1-2k | 161-162 | 49.8 | 1.9 | -0.3 |  |
| money_level+money_moving | close | pin $1-2k | 165-174 | 48.7 | -2.4 | -10.5 |  |
| money_level+pin_move | close | pin $1-2k | 109-112 | 49.3 | -3.0 | -9.2 |  |
| money_level+pin_value | close | pin $1-2k | 85-84 | 50.3 | 0.2 | -6.5 |  |
| money_level+sharp_gap | close | pin $1-2k | 161-175 | 47.9 | -3.0 | -11.5 |  |
| money_moving+pin_move | close | pin $1-2k | 130-133 | 49.4 | 1.1 | 0.6 |  |
| money_moving+pin_value | close | pin $1-2k | 75-71 | 51.4 | 2.6 | 5.4 |  |
| pin_move+pin_value | close | pin $1-2k | 73-79 | 48.0 | -2.2 | -9.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 129-139 | 48.1 | 0.1 | -1.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 74-71 | 51.0 | 2.2 | 4.8 |  |
| follow_move+money_delta | close | pin $1-2k | 61-71 | 46.2 | 0.7 | -8.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 101-124 | 44.9 | 0.3 | -4.2 |  |
| money_delta+pin_move | close | pin $1-2k | 49-46 | 51.6 | 5.9 | 2.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 33-51 | 39.3 | -4.3 | -21.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 70-80 | 46.7 | 1.3 | 2.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 59-63 | 48.4 | 3.9 | 8.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 83-88 | 48.5 | 4.4 | 4.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 66-64 | 50.8 | 5.8 | 11.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 61-58 | 51.3 | 6.0 | 14.0 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 38-49 | 43.7 | 0.3 | 4.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 59-63 | 48.4 | 3.9 | 8.1 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 66-75 | 46.8 | 2.9 | 3.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 51-64 | 44.3 | 1.2 | 1.5 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 64-73 | 46.7 | 2.9 | 3.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 83-88 | 48.5 | 4.4 | 4.6 |  |
| money_delta+money_level | close | pin $1-2k | 25-22 | 53.2 | 5.7 | 3.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 35-41 | 46.1 | 3.4 | -6.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 41-49 | 45.6 | 2.2 | -8.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 14-14 | 50.0 | 4.0 | -1.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 21-18 | 53.8 | 7.7 | 4.4 |  |
| money_moving+pin_rlm | close | pin $1-2k | 66-70 | 48.5 | 4.3 | 6.9 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 83-84 | 49.7 | 5.3 | 7.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 65-73 | 47.1 | 3.3 | 4.1 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-7 | 53.3 | 10.7 | 4.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 21-24 | 46.7 | -2.1 | -9.7 |  |
| money_delta+pin_value | close | pin $1-2k | 25-16 | 61.0 | 14.3 | 39.1 |  |
| consensus_gap+money_delta | close | pin $1-2k | 10-6 | 62.5 | 22.5 | 129.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 7-4 | 63.6 | 20.5 | 26.6 |  |
| pin_rlm+pin_value | close | pin $1-2k | 17-13 | 56.7 | 8.1 | 9.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 17-12 | 58.6 | 10.4 | 12.7 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-3 | 66.7 | 20.3 | 33.6 |  |
| follow_move+pin_move | close | pin $2k+ | 177-176 | 50.1 | 1.1 | -0.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 83-54 | 60.6 | -1.9 | -6.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 88-120 | 42.3 | 3.7 | 4.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 64-84 | 43.2 | 3.7 | 4.3 |  |
| money_level+money_moving | close | pin $2k+ | 173-171 | 50.3 | -1.9 | -8.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 169-174 | 49.3 | -2.9 | -9.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 259-309 | 45.6 | -0.8 | -6.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 43-34 | 55.8 | 7.2 | 6.5 |  |
| follow_move+money_level | close | pin $2k+ | 125-103 | 54.8 | -3.3 | -10.0 |  |
| follow_move+money_moving | close | pin $2k+ | 120-152 | 44.1 | -2.0 | -9.9 |  |
| follow_move+sharp_gap | close | pin $2k+ | 115-152 | 43.1 | -2.8 | -11.2 |  |
| money_level+pin_move | close | pin $2k+ | 104-80 | 56.5 | 0.4 | -2.5 |  |
| money_moving+pin_move | close | pin $2k+ | 112-125 | 47.3 | 1.0 | -0.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 111-127 | 46.6 | 0.4 | -1.5 |  |
| money_delta+money_level | close | pin $2k+ | 21-21 | 50.0 | 4.9 | 3.3 |  |
| money_delta+money_moving | close | pin $2k+ | 69-101 | 40.6 | 1.5 | -3.4 |  |
| money_delta+sharp_gap | close | pin $2k+ | 69-101 | 40.6 | 1.5 | -3.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 46-50 | 47.9 | -4.2 | -9.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 45-51 | 46.9 | -5.3 | -11.0 |  |
| money_level+pin_value | close | pin $2k+ | 50-54 | 48.1 | -2.7 | -10.5 |  |
| money_moving+pin_value | close | pin $2k+ | 56-61 | 47.9 | -1.0 | -6.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 56-64 | 46.7 | -2.6 | -8.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-14 | 39.1 | -0.6 | -17.9 |  |
| money_level+pin_rlm | close | pin $2k+ | 13-13 | 50.0 | 5.2 | -3.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 55-84 | 39.6 | 3.4 | -3.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 55-86 | 39.0 | 2.8 | -4.7 |  |
| follow_move+money_delta | close | pin $2k+ | 40-63 | 38.8 | -1.6 | -13.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 49-80 | 38.0 | 1.3 | -8.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 25-46 | 35.2 | -1.6 | -15.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 49-79 | 38.3 | 1.7 | -7.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 49-80 | 38.0 | 1.3 | -8.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 13-19 | 40.6 | -3.0 | -18.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 41-26 | 61.2 | 1.9 | 1.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 42-30 | 58.3 | 4.5 | 9.4 |  |
| follow_move+pin_value | close | pin $2k+ | 38-27 | 58.5 | 7.4 | 24.8 |  |
| pin_move+pin_value | close | pin $2k+ | 58-48 | 54.7 | 4.2 | 2.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 43-64 | 40.2 | 4.6 | -1.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 43-64 | 40.2 | 4.6 | -1.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 11-8 | 57.9 | 7.9 | 60.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 42-69 | 37.8 | 1.6 | -6.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 41-69 | 37.3 | 0.8 | -7.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 24-45 | 34.8 | -2.6 | -16.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 32-57 | 36.0 | 2.1 | -5.8 |  |
| money_delta+pin_move | close | pin $2k+ | 39-57 | 40.6 | -1.2 | -6.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 28-51 | 35.4 | -1.0 | -11.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 50-59 | 45.9 | 8.4 | 12.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 42-56 | 42.9 | 5.4 | 3.3 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 31-52 | 37.3 | 3.4 | -2.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 11-12 | 47.8 | 5.4 | 0.9 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | -0.0 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 21-20 | 51.2 | 4.1 | 8.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-5 | 54.5 | 14.8 | 18.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-4 | 66.7 | 16.7 | 26.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 12-10 | 54.5 | 8.0 | 3.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-7 | 61.1 | 12.0 | 16.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 12-11 | 52.2 | 1.4 | -1.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 13-16 | 44.8 | -3.9 | -14.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 20-17 | 54.1 | 4.4 | 2.5 |  |
| follow_move+money_level | close | pin limit <$1k | 48-49 | 49.5 | -1.1 | -6.5 |  |
| follow_move+money_moving | close | pin limit <$1k | 60-61 | 49.6 | -0.1 | -5.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 31-26 | 54.4 | 4.1 | 3.4 |  |
| money_level+money_moving | close | pin limit <$1k | 58-56 | 50.9 | 0.5 | -3.2 |  |
| money_level+pin_value | close | pin limit <$1k | 47-39 | 54.7 | 3.9 | 3.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 44-36 | 55.0 | 5.0 | 4.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 50-53 | 48.5 | -1.1 | -7.0 |  |
| money_level+pin_move | close | pin limit <$1k | 42-39 | 51.9 | 1.5 | -1.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 97-96 | 50.3 | 0.6 | -4.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 36-32 | 52.9 | 2.8 | 0.8 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 42-40 | 51.2 | 2.2 | -1.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 45-46 | 49.5 | -0.2 | -5.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 5-3 | 62.5 | 15.4 | 20.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 11-10 | 52.4 | 3.2 | -0.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.5 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.6 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 3.9 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 13-17 | 43.3 | -5.4 | -17.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 16-19 | 45.7 | -3.0 | -12.1 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 17-20 | 45.9 | -2.8 | -11.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 33-30 | 52.4 | 3.4 | 0.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 59-60 | 49.6 | -0.1 | -5.1 |  |
| money_delta+money_moving | close | pin limit <$1k | 24-26 | 48.0 | -0.9 | -7.8 |  |
| money_delta+pin_move | close | pin limit <$1k | 11-17 | 39.3 | -9.3 | -24.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 9-12 | 42.9 | -5.4 | -17.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 10-6 | 62.5 | 14.5 | 20.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 13-16 | 44.8 | -3.7 | -13.7 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 24-26 | 48.0 | -0.9 | -7.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 22-23 | 48.9 | 0.0 | -6.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 24-21 | 53.3 | 4.5 | 2.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 32-29 | 52.5 | 3.5 | 0.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 22-23 | 48.9 | 0.0 | -6.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 18-22 | 45.0 | -3.9 | -13.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 17-21 | 44.7 | -4.1 | -14.1 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 42-45 | 48.3 | -1.3 | -7.7 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 8-12 | 40.0 | -8.3 | -22.8 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 17-20 | 45.9 | -2.8 | -11.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 22-23 | 48.9 | 0.0 | -6.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 21-19 | 52.5 | 3.8 | 1.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 24-21 | 53.3 | 4.5 | 2.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 33-30 | 52.4 | 3.4 | 0.6 |  |
| money_delta+pin_value | close | pin limit <$1k | 15-5 | 75.0 | 25.6 | 43.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 10-8 | 55.6 | 6.3 | 6.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 7-8 | 46.7 | -2.6 | -10.9 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 43-38 | 53.1 | 3.1 | 0.9 |  |
| money_level+sharp_gap | close | pin limit <$1k | 54-55 | 49.5 | -0.8 | -5.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-6 | 53.8 | 4.7 | 3.1 |  |
| money_delta+money_level | close | pin limit <$1k | 3-12 | 20.0 | -29.3 | -61.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -3.2 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-10 | 44.4 | -4.9 | -14.7 |  |
| rlm_quiet | early | <1k bets | 36-45 | 44.4 | 6.1 | 25.3 | 0.82 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.8 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.9 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 9-20 | 31.0 | -19.3 | -41.7 | -0.02 |
| pin_move | early | pin $1-2k | 2-9 | 18.2 | -34.1 | -68.6 | -0.1 |
| pin_move | early | pin limit <$1k | 7-14 | 33.3 | -16.6 | -36.0 | 0.49 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.5 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 538-493 | 52.2 | 2.5 | 0.4 | 0.12 |
| follow_move | early | pin $1-2k | 16-17 | 48.5 | 3.9 | -0.0 | -0.46 |
| follow_move | early | pin limit <$1k | 18-24 | 42.9 | -5.8 | -14.3 | -0.08 |
| rlm_ratio | early | <1k bets | 15-20 | 42.9 | 2.9 | 51.8 | 0.58 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.0 | 51.0 | 0.68 |
| money_level | early | <1k bets | 100-78 | 56.2 | -1.9 | -11.0 | -0.39 |
| money_level | early | pin $1-2k | 4-6 | 40.0 | -19.2 | -32.0 | 0.2 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 10.6 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 80-76 | 51.3 | 1.5 | 8.2 | 0.09 |
| sharp_gap | early | pin $1-2k | 2-8 | 20.0 | -36.2 | -70.5 | -0.46 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 16.9 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 67-54 | 55.4 | 6.5 | 20.0 | 0.47 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -55.9 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 36.1 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 26-26 | 50.0 | -0.2 | -5.5 | -0.0 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -16.1 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 21-15 | 58.3 | 7.8 | 10.4 | -0.13 |
| consensus_gap | early | <1k bets | 281-261 | 51.8 | -0.1 | -5.4 | 0.48 |
| consensus_gap | early | pin $1-2k | 12-6 | 66.7 | 12.9 | 23.6 | 0.15 |
| consensus_gap | early | pin limit <$1k | 9-6 | 60.0 | 8.3 | 13.6 | -0.25 |
| follow_move+money_level | early | <1k bets | 39-22 | 63.9 | 5.9 | -3.9 | 0.12 |
| follow_move+sharp_gap | early | <1k bets | 36-31 | 53.7 | 6.0 | 29.8 | 0.5 |
| money_level+sharp_gap | early | <1k bets | 55-44 | 55.6 | -0.2 | -8.9 | -0.27 |
| follow_move+money_moving | early | <1k bets | 30-25 | 54.5 | 7.4 | 40.3 | 0.68 |
| money_level+money_moving | early | <1k bets | 34-21 | 61.8 | 6.2 | 2.7 | 0.27 |
| consensus_gap+money_level | early | <1k bets | 34-21 | 61.8 | -0.9 | -6.7 | -0.58 |
| follow_move+rlm_quiet | early | <1k bets | 36-45 | 44.4 | 6.1 | 25.3 | 0.82 |
| follow_move+rlm_ratio | early | <1k bets | 15-20 | 42.9 | 2.9 | 51.8 | 0.58 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-13 | 48.0 | 9.8 | 88.4 | 0.38 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-16 | 44.8 | 5.7 | 69.0 | 0.69 |
| rlm_ratio+sharp_gap | early | <1k bets | 15-20 | 42.9 | 2.9 | 51.8 | 0.58 |
| consensus_gap+follow_move | early | <1k bets | 44-33 | 57.1 | 3.0 | 6.9 | 1.22 |
| money_moving+rlm_quiet | early | <1k bets | 14-15 | 48.3 | 8.5 | 75.3 | 0.94 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 16.5 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 43-35 | 55.1 | 7.7 | 33.8 | 0.56 |
| consensus_gap+money_moving | early | <1k bets | 14-8 | 63.6 | 9.4 | 42.5 | 1.15 |
| consensus_gap+sharp_gap | early | <1k bets | 21-20 | 51.2 | -4.9 | 1.0 | -0.34 |
| money_level+rlm_ratio | early | <1k bets | 3-7 | 30.0 | -14.3 | -39.6 | 1.06 |
| follow_move+pin_move | early | <1k bets | 4-9 | 30.8 | -16.1 | -40.7 | 0.13 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 21.8 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -15.0 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.5 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 21.8 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.5 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 7-7 | 50.0 | 0.0 | -4.2 | -0.64 |
| consensus_gap+pin_move | early | <1k bets | 2-3 | 40.0 | -14.9 | -22.8 | -0.42 |
| consensus_gap+pin_value | early | <1k bets | 11-4 | 73.3 | 23.7 | 38.2 | -0.33 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.3 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.6 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-11 | 26.7 | -24.2 | -48.5 | 0.41 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.3 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.9 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.0 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -40.8 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.8 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 34.6 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.9 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -30.8 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -30.8 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.9 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -47.8 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.8 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -56.4 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -34.6 | -63.1 | -0.16 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.7 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -55.9 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.7 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 27.2 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -28.0 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.4 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-1 | 75.0 | 25.0 | 63.6 | 0.45 |
| follow_move+pin_move | early | pin $1-2k | 1-4 | 20.0 | -26.2 | -61.1 | -1.06 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 3-1 | 75.0 | 5.8 | 21.4 | -0.3 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -2.5 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 54.3 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 0.9 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -14.2 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 7-5 | 58.3 | 8.3 | 11.7 | -0.75 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.7 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -1.3 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 8-3 | 72.7 | 22.5 | 37.8 | -0.27 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.9 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.9 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.5 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.9 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.1 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.5 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.0 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-8 | 33.3 | -18.0 | -35.7 | 0.52 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.9 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.3 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.0 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.1 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.0 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 19.6 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.5 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.0 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.4 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 35.0 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -44.2 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.9 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 0.0 |
