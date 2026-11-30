# CBB scorecard

Generated 2026-11-30 14:32 UTC. 1145 graded games (31 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 461 on or after it (forward).**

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
sample ran **46.2% favourites** (n=1144) and **50.7% overs** (n=1145) and **71.3% moneyline favourites** (n=1016).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=461 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 30-38 | 44.1 | 38.3 | 5.8 | +17.32 | 25.5 | 1.05 | 52.9 | no edge shown yet |
| pin_move | both | 9-20 | 31.0 | 50.9 | -19.9 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 37.0 | 7.5 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 399-387 | 50.8 | 49.0 | 1.8 | -15.46 | -2.0 | 0.14 | 40.1 | no edge shown yet |
| rlm_ratio | both | 13-17 | 43.3 | 40.8 | 2.6 | +15.53 | 51.8 | 0.67 | 56.7 | no edge shown yet |
| money_level | both | 86-68 | 55.8 | 58.1 | -2.3 | -16.45 | -10.7 | -0.55 | 32.5 | no edge shown yet |
| sharp_gap | both | 67-70 | 48.9 | 50.0 | -1.1 | +3.99 | 2.9 | 0.17 | 44.5 | no edge shown yet |
| money_moving | both | 58-47 | 55.2 | 49.1 | 6.2 | +18.53 | 17.7 | 0.51 | 49.5 | no edge shown yet |
| pin_value | both | 24-24 | 50.0 | 49.7 | 0.3 | -2.63 | -5.5 | 0.21 | 39.6 | no edge shown yet |
| consensus_gap | both | 215-188 | 53.3 | 52.5 | 0.8 | -14.07 | -3.5 | 0.47 | 48.4 | no edge shown yet |
| follow_move+money_level | both | 32-20 | 61.5 | 57.9 | 3.6 | -4.24 | -8.2 | -0.01 | 34.6 | no edge shown yet |
| follow_move+sharp_gap | both | 30-28 | 51.7 | 47.9 | 3.8 | +14.77 | 25.5 | 0.66 | 46.6 | no edge shown yet |
| money_level+sharp_gap | both | 45-40 | 52.9 | 56.2 | -3.3 | -10.5 | -12.4 | -0.37 | 36.5 | no edge shown yet |
| follow_move+money_moving | both | 26-21 | 55.3 | 47.6 | 7.7 | +18.77 | 39.9 | 0.74 | 46.8 | no edge shown yet |
| money_level+money_moving | both | 29-18 | 61.7 | 56.0 | 5.7 | +1.84 | 3.9 | 0.16 | 42.6 | no edge shown yet |
| consensus_gap+money_level | both | 28-20 | 58.3 | 61.9 | -3.6 | -5.89 | -12.3 | -0.69 | 29.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 30-38 | 44.1 | 38.3 | 5.8 | +17.32 | 25.5 | 1.05 | 52.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-17 | 43.3 | 40.8 | 2.6 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 11-11 | 50.0 | 39.1 | 10.9 | +19.41 | 88.2 | 0.81 | 54.5 | keep collecting (22/30) |
| rlm_quiet+sharp_gap | both | 12-14 | 46.2 | 39.8 | 6.3 | +17.31 | 66.6 | 1.08 | 53.8 | keep collecting (26/30) |
| rlm_ratio+sharp_gap | both | 13-17 | 43.3 | 40.8 | 2.6 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 31-24 | 56.4 | 54.9 | 1.5 | +5.01 | 9.1 | 1.16 | 58.2 | no edge shown yet |
| money_moving+rlm_quiet | both | 12-12 | 50.0 | 39.2 | 10.8 | +19.24 | 80.2 | 1.26 | 54.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | both | 10-7 | 58.8 | 39.9 | 18.9 | +21.57 | 126.9 | 1.78 | 70.6 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 35-31 | 53.0 | 47.3 | 5.7 | +18.62 | 28.2 | 0.68 | 53.0 | no edge shown yet |
| consensus_gap+money_moving | both | 12-7 | 63.2 | 52.4 | 10.7 | +9.08 | 47.8 | 1.34 | 63.2 | keep collecting (19/30) |
| consensus_gap+sharp_gap | both | 18-19 | 48.6 | 55.2 | -6.5 | -0.02 | -0.1 | -0.29 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 45.3 | -20.3 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.2 | -13.9 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 38.0 | 22.0 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.6 | -14.6 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 37.0 | 7.5 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 38.0 | 22.0 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 37.0 | 7.5 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 5-5 | 50.0 | 49.2 | 0.8 | -0.41 | -4.1 | -0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 56.2 | -6.2 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 10-3 | 76.9 | 48.9 | 28.0 | +5.9 | 45.4 | -0.15 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 47.4 | -14.1 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.9 | 3.2 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 50.1 | -23.5 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.3 | 13.3 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.9 | -21.5 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.6 | 60.4 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.4 | -45.4 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 31.6 | 35.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 2-1 | 66.7 | 31.6 | 35.1 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 47.7 | 2.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 17-25 | 40.5 | 32.4 | 8.0 | +18.41 | 43.8 | 1.25 | 50.0 | DROP: below break-even |
| rlm_quiet | total | 13-13 | 50.0 | 47.7 | 2.3 | -1.09 | -4.2 | 0.73 | 57.7 | keep collecting (26/30) |
| pin_move | moneyline | 1-4 | 20.0 | 61.1 | -41.1 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 46.9 | -34.4 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.7 | -6.0 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 31.6 | 1.8 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 47.7 | 18.9 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 157-133 | 54.1 | 47.2 | 6.9 | +15.62 | 5.4 | -0.04 | 38.3 | no edge shown yet |
| follow_move | spread | 97-102 | 48.7 | 51.0 | -2.3 | -12.01 | -6.0 | 0.06 | 32.2 | no edge shown yet |
| follow_move | total | 145-152 | 48.8 | 49.4 | -0.6 | -19.07 | -6.4 | 0.38 | 47.1 | no edge shown yet |
| rlm_ratio | moneyline | 7-11 | 38.9 | 35.7 | 3.2 | +16.08 | 89.3 | 0.34 | 44.4 | keep collecting (18/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 47.7 | 6.8 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 47-34 | 58.0 | 63.9 | -5.9 | -17.9 | -22.1 | -0.72 | 32.1 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 38-33 | 53.5 | 51.8 | 1.7 | +1.51 | 2.1 | -0.42 | 32.4 | no edge shown yet |
| sharp_gap | moneyline | 32-39 | 45.1 | 49.7 | -4.7 | +3.25 | 4.6 | -0.08 | 46.5 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 56.2 | -56.2 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 35-29 | 54.7 | 50.1 | 4.5 | +2.74 | 4.3 | 0.36 | 40.6 | no edge shown yet |
| money_moving | moneyline | 27-24 | 52.9 | 48.2 | 4.7 | +13.27 | 26.0 | 0.73 | 56.9 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 56.2 | -56.2 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 31-21 | 59.6 | 49.6 | 10.0 | +7.26 | 14.0 | 0.21 | 40.4 | no edge shown yet |
| pin_value | moneyline | 0-2 | 0.0 | 68.4 | -68.4 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 11-13 | 45.8 | 47.4 | -1.6 | -3.42 | -14.3 | 0.17 | 29.2 | keep collecting (24/30) |
| pin_value | total | 13-9 | 59.1 | 50.4 | 8.7 | +2.79 | 12.7 | 0.09 | 45.5 | keep collecting (22/30) |
| consensus_gap | moneyline | 104-94 | 52.5 | 55.8 | -3.2 | -18.92 | -9.6 | 0.47 | 50.5 | no edge shown yet |
| consensus_gap | spread | 43-30 | 58.9 | 48.1 | 10.9 | +7.53 | 10.3 | 0.32 | 41.1 | no edge shown yet |
| consensus_gap | total | 68-64 | 51.5 | 50.1 | 1.4 | -2.67 | -2.0 | 0.55 | 49.2 | no edge shown yet |
| consensus_gap+money_level | moneyline | 23-15 | 60.5 | 64.6 | -4.0 | -5.39 | -14.2 | -0.79 | 31.6 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 17-25 | 40.5 | 32.4 | 8.0 | +18.41 | 43.8 | 1.25 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 7-11 | 38.9 | 35.7 | 3.2 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-14 | 50.0 | 46.1 | 3.9 | +14.18 | 50.6 | 0.48 | 39.3 | keep collecting (28/30) |
| rlm_quiet+rlm_ratio | moneyline | 6-8 | 42.9 | 34.2 | 8.7 | +17.86 | 127.6 | 0.92 | 50.0 | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 6-9 | 40.0 | 34.0 | 6.0 | +16.86 | 112.4 | 1.21 | 53.3 | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 7-11 | 38.9 | 35.7 | 3.2 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 21-11 | 65.6 | 59.2 | 6.4 | +8.92 | 27.9 | 1.06 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-5 | 61.5 | 54.3 | 7.3 | +7.4 | 56.9 | 1.65 | 61.5 | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 14-12 | 53.8 | 57.1 | -3.2 | +3.38 | 13.0 | -0.46 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | moneyline | 13-8 | 61.9 | 61.4 | 0.5 | -2.7 | -12.9 | 0.46 | 47.6 | keep collecting (21/30) |
| money_level+sharp_gap | moneyline | 22-21 | 51.2 | 60.7 | -9.6 | -12.33 | -28.7 | -0.77 | 34.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 14-18 | 43.8 | 44.2 | -0.5 | +12.53 | 39.2 | 0.96 | 65.6 | no edge shown yet |
| follow_move+money_level | moneyline | 19-8 | 70.4 | 64.3 | 6.0 | -4.14 | -15.3 | -0.39 | 22.2 | keep collecting (27/30) |
| follow_move+money_moving | moneyline | 15-10 | 60.0 | 46.3 | 13.7 | +19.69 | 78.8 | 0.72 | 44.0 | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-8 | 46.7 | 34.0 | 12.6 | +18.65 | 124.3 | 1.75 | 60.0 | keep collecting (15/30) |
| money_moving+rlm_ratio | moneyline | 6-5 | 54.5 | 34.9 | 19.6 | +19.93 | 181.2 | 1.75 | 63.6 | keep collecting (11/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 68.4 | -68.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 68.4 | -68.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 68.4 | -68.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | moneyline | 1-3 | 25.0 | 40.8 | -15.8 | -1.78 | -44.5 | -1.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 31.6 | 1.8 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 31.6 | 1.8 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 31.6 | -31.6 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 31.6 | 35.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 31.6 | 35.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 31.6 | 35.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 2-1 | 66.7 | 31.6 | 35.1 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 68.4 | -68.4 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 68.4 | -68.4 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 31.6 | 68.4 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 56.2 | -56.2 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-2 | 33.3 | 47.9 | -14.6 | -1.09 | -36.4 | -0.33 | 0.0 | keep collecting (3/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 46.3 | -46.3 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 46.3 | 33.7 | +2.41 | 48.1 | -0.4 | 0.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 47.9 | -14.6 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 2.5 | 100.0 | keep collecting (2/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 12-11 | 52.2 | 51.1 | 1.1 | -0.05 | -0.2 | 0.26 | 47.8 | keep collecting (23/30) |
| follow_move+sharp_gap | total | 16-13 | 55.2 | 49.5 | 5.7 | +1.59 | 5.5 | 0.69 | 51.7 | keep collecting (29/30) |
| money_level+sharp_gap | total | 23-18 | 56.1 | 51.5 | 4.6 | +2.83 | 6.9 | -0.07 | 36.6 | no edge shown yet |
| follow_move+money_moving | total | 11-10 | 52.4 | 48.8 | 3.6 | +0.08 | 0.4 | 0.57 | 47.6 | keep collecting (21/30) |
| money_level+money_moving | total | 16-9 | 64.0 | 51.4 | 12.6 | +5.54 | 22.2 | -0.28 | 36.0 | keep collecting (25/30) |
| follow_move+rlm_quiet | total | 13-13 | 50.0 | 47.7 | 2.3 | -1.09 | -4.2 | 0.73 | 57.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 47.7 | 6.8 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 47.7 | 14.8 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 47.7 | 6.8 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 47.7 | 6.8 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 5-4 | 55.6 | 47.7 | 7.8 | +0.59 | 6.5 | 0.44 | 44.4 | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 47.7 | 32.3 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 21-11 | 65.6 | 49.9 | 15.8 | +8.09 | 25.3 | 0.25 | 37.5 | no edge shown yet |
| follow_move+pin_move | total | 3-5 | 37.5 | 48.9 | -11.4 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 9-12 | 42.9 | 48.8 | -5.9 | -3.82 | -18.2 | 1.19 | 66.7 | keep collecting (21/30) |
| consensus_gap+money_level | total | 5-5 | 50.0 | 51.8 | -1.8 | -0.49 | -4.9 | -0.3 | 20.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-7 | 36.4 | 50.6 | -14.3 | -3.4 | -30.9 | 0.09 | 36.4 | keep collecting (11/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 47.7 | 2.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 47.7 | 2.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 47.7 | 18.9 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 47.7 | 2.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 47.7 | 18.9 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 1-2 | 33.3 | 47.7 | -14.4 | -1.09 | -36.4 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_value | total | 4-3 | 57.1 | 49.7 | 7.5 | +0.68 | 9.7 | -0.29 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 6-2 | 75.0 | 50.6 | 24.4 | +3.5 | 43.7 | 0.0 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 52.3 | -27.3 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 51.5 | 15.1 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.3 | -5.8 | -1.28 | -14.2 | 0.78 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 4-2 | 66.7 | 48.5 | 18.2 | +1.68 | 28.0 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 4-0 | 100.0 | 48.9 | 51.1 | +3.64 | 91.0 | 0.5 | 75.0 | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 51.1 | -1.1 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 52.3 | -52.3 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 47.7 | 2.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 218-301 | 42.0 | 42.7 | -0.7 | -37.9 | -7.3 |  |  | DROP: below break-even |
| pin_move | both | 371-358 | 50.9 | 49.4 | 1.5 | +2.25 | 0.3 |  |  | no edge shown yet |
| money_delta | both | 174-224 | 43.7 | 43.4 | 0.4 | -34.2 | -8.6 |  |  | DROP: below break-even |
| pin_rlm | both | 89-121 | 42.4 | 41.6 | 0.8 | -13.27 | -6.3 |  |  | DROP: below break-even |
| follow_move | both | 556-587 | 48.6 | 49.1 | -0.4 | -72.12 | -6.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 142-199 | 41.6 | 42.0 | -0.3 | -29.89 | -8.8 |  |  | DROP: below break-even |
| money_level | both | 703-549 | 56.2 | 55.0 | 1.1 | -56.12 | -4.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 558-629 | 47.0 | 47.8 | -0.8 | -102.35 | -8.6 |  |  | DROP: below break-even |
| money_moving | both | 571-620 | 47.9 | 48.0 | -0.1 | -86.15 | -7.2 |  |  | DROP: below break-even |
| pin_value | both | 251-241 | 51.0 | 49.6 | 1.4 | -4.06 | -0.8 |  |  | no edge shown yet |
| consensus_gap | both | 219-169 | 56.4 | 53.4 | 3.0 | -5.88 | -1.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 270-281 | 49.0 | 49.2 | -0.2 | -19.21 | -3.5 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 138-177 | 43.8 | 42.1 | 1.8 | -21.0 | -6.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 138-176 | 43.9 | 42.0 | 1.9 | -20.0 | -6.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 548-607 | 47.4 | 47.8 | -0.4 | -86.41 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 150-84 | 64.1 | 59.3 | 4.8 | +3.38 | 1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 218-301 | 42.0 | 42.7 | -0.7 | -37.9 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 114-134 | 46.0 | 43.8 | 2.2 | +3.88 | 1.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 74-51 | 59.2 | 52.4 | 6.8 | +5.29 | 4.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | both | 252-196 | 56.2 | 55.5 | 0.8 | -19.96 | -4.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 365-323 | 53.1 | 52.3 | 0.8 | -32.99 | -4.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 353-324 | 52.1 | 52.1 | -0.0 | -40.64 | -6.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 83-88 | 48.5 | 50.8 | -2.3 | -18.49 | -10.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 65-41 | 61.3 | 51.7 | 9.6 | +19.55 | 18.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 74-64 | 53.6 | 49.2 | 4.4 | +4.81 | 3.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 83-92 | 47.4 | 50.5 | -3.1 | -22.35 | -12.8 |  |  | no edge shown yet |
| follow_move+money_moving | both | 298-334 | 47.2 | 47.5 | -0.3 | -42.67 | -6.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 92-75 | 55.1 | 50.0 | 5.1 | +16.55 | 9.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 294-337 | 46.6 | 47.3 | -0.7 | -45.38 | -7.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 168-137 | 55.1 | 53.8 | 1.3 | -4.42 | -1.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 126-118 | 51.6 | 50.5 | 1.2 | -9.05 | -3.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 190-194 | 49.5 | 47.8 | 1.7 | -3.51 | -0.9 |  |  | no edge shown yet |
| money_moving+pin_value | both | 114-115 | 49.8 | 49.1 | 0.7 | -10.44 | -4.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 115-107 | 51.8 | 50.5 | 1.3 | -4.89 | -2.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 185-201 | 47.9 | 47.5 | 0.4 | -13.63 | -3.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 113-120 | 48.5 | 49.2 | -0.7 | -16.35 | -7.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 101-141 | 41.7 | 43.3 | -1.6 | -33.59 | -13.9 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 63-82 | 43.4 | 44.1 | -0.7 | -19.07 | -13.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 66-98 | 40.2 | 41.2 | -1.0 | -23.09 | -14.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 142-199 | 41.6 | 42.0 | -0.3 | -29.89 | -8.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 119-168 | 41.5 | 41.6 | -0.1 | -20.86 | -7.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 140-192 | 42.2 | 42.0 | 0.1 | -25.52 | -7.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 93-147 | 38.8 | 40.4 | -1.6 | -24.34 | -10.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 119-170 | 41.2 | 41.6 | -0.5 | -22.76 | -7.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 142-199 | 41.6 | 42.0 | -0.3 | -29.89 | -8.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 42-42 | 50.0 | 46.6 | 3.4 | +0.52 | 0.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-24 | 44.2 | 41.2 | 3.0 | -4.87 | -11.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 17-15 | 53.1 | 41.7 | 11.4 | +2.48 | 7.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 70-105 | 40.0 | 40.9 | -0.9 | -26.62 | -15.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 14-11 | 56.0 | 44.3 | 11.7 | +3.99 | 16.0 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | both | 19-26 | 42.2 | 46.2 | -4.0 | -7.74 | -17.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 89-114 | 43.8 | 41.8 | 2.0 | -6.27 | -3.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 89-121 | 42.4 | 41.6 | 0.8 | -13.27 | -6.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 36-40 | 47.4 | 46.4 | 1.0 | -6.22 | -8.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 20-15 | 57.1 | 42.2 | 15.0 | +8.44 | 24.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 78-104 | 42.9 | 41.4 | 1.4 | -7.01 | -3.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 46-66 | 41.1 | 41.1 | -0.1 | -18.14 | -16.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 85-101 | 45.7 | 42.7 | 3.0 | +1.59 | 0.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 79-93 | 45.9 | 42.7 | 3.2 | +3.39 | 2.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 53-79 | 40.2 | 40.0 | 0.1 | -6.14 | -4.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 78-104 | 42.9 | 41.4 | 1.4 | -7.01 | -3.8 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 34-22 | 60.7 | 48.3 | 12.4 | +12.66 | 22.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 32-31 | 50.8 | 48.3 | 2.5 | +8.14 | 12.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 22-17 | 56.4 | 48.4 | 8.0 | +3.2 | 8.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 23-20 | 53.5 | 48.8 | 4.7 | +1.14 | 2.7 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 65-141 | 31.6 | 32.3 | -0.7 | -19.78 | -9.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 49-40 | 55.1 | 53.7 | 1.4 | +5.68 | 6.4 |  |  | no edge shown yet |
| rlm_quiet | total | 104-120 | 46.4 | 47.9 | -1.5 | -23.8 | -10.6 |  |  | DROP: below break-even |
| pin_move | moneyline | 104-97 | 51.7 | 47.2 | 4.6 | +20.08 | 10.0 |  |  | no edge shown yet |
| pin_move | spread | 134-124 | 51.9 | 51.2 | 0.7 | -2.23 | -0.9 |  |  | no edge shown yet |
| pin_move | total | 133-137 | 49.3 | 49.5 | -0.2 | -15.59 | -5.8 |  |  | no edge shown yet |
| money_delta | moneyline | 47-101 | 31.8 | 33.6 | -1.8 | -27.73 | -18.7 |  |  | DROP: below break-even |
| money_delta | spread | 38-46 | 45.2 | 51.3 | -6.1 | -11.2 | -13.3 |  |  | no edge shown yet |
| money_delta | total | 89-77 | 53.6 | 48.1 | 5.6 | +4.73 | 2.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 27-67 | 28.7 | 32.7 | -4.0 | -15.92 | -16.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 14-10 | 58.3 | 51.5 | 6.8 | +2.64 | 11.0 |  |  | keep collecting (24/30) |
| pin_rlm | total | 48-44 | 52.2 | 48.1 | 4.1 | +0.01 | 0.0 |  |  | no edge shown yet |
| follow_move | moneyline | 186-216 | 46.3 | 47.2 | -1.0 | -39.75 | -9.9 |  |  | DROP: below break-even |
| follow_move | spread | 165-159 | 50.9 | 51.2 | -0.3 | -8.14 | -2.5 |  |  | no edge shown yet |
| follow_move | total | 205-212 | 49.2 | 49.1 | 0.0 | -24.22 | -5.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 40-103 | 28.0 | 32.3 | -4.4 | -27.15 | -19.0 |  |  | DROP: below break-even |
| rlm_ratio | spread | 22-16 | 57.9 | 52.0 | 5.9 | +3.78 | 10.0 |  |  | no edge shown yet |
| rlm_ratio | total | 80-80 | 50.0 | 48.2 | 1.8 | -6.52 | -4.1 |  |  | no edge shown yet |
| money_level | moneyline | 284-146 | 66.0 | 64.6 | 1.5 | -29.5 | -6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 187-177 | 51.4 | 48.2 | 3.1 | -9.59 | -2.6 |  |  | no edge shown yet |
| money_level | total | 232-226 | 50.7 | 51.5 | -0.8 | -17.04 | -3.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 156-236 | 39.8 | 44.4 | -4.6 | -73.27 | -18.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 183-178 | 50.7 | 49.1 | 1.6 | -13.39 | -3.7 |  |  | no edge shown yet |
| sharp_gap | total | 219-215 | 50.5 | 49.8 | 0.7 | -15.69 | -3.6 |  |  | no edge shown yet |
| money_moving | moneyline | 164-226 | 42.1 | 45.0 | -2.9 | -60.54 | -15.5 |  |  | DROP: below break-even |
| money_moving | spread | 183-178 | 50.7 | 49.1 | 1.6 | -13.39 | -3.7 |  |  | no edge shown yet |
| money_moving | total | 224-216 | 50.9 | 49.8 | 1.1 | -12.22 | -2.8 |  |  | no edge shown yet |
| pin_value | moneyline | 14-20 | 41.2 | 44.6 | -3.4 | +7.59 | 22.3 |  |  | no edge shown yet |
| pin_value | spread | 112-103 | 52.1 | 49.5 | 2.6 | -6.12 | -2.8 |  |  | no edge shown yet |
| pin_value | total | 125-118 | 51.4 | 50.4 | 1.1 | -5.53 | -2.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 115-89 | 56.4 | 56.7 | -0.3 | -17.25 | -8.5 |  |  | no edge shown yet |
| consensus_gap | spread | 47-37 | 56.0 | 49.0 | 7.0 | +3.42 | 4.1 |  |  | no edge shown yet |
| consensus_gap | total | 57-43 | 57.0 | 50.6 | 6.4 | +7.95 | 7.9 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 94-38 | 71.2 | 66.5 | 4.7 | +0.6 | 0.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 82-85 | 49.1 | 46.8 | 2.3 | +5.0 | 3.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 65-141 | 31.6 | 32.3 | -0.7 | -19.78 | -9.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 35-53 | 39.8 | 32.4 | 7.4 | +11.69 | 13.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 37-30 | 55.2 | 54.7 | 0.5 | -6.39 | -9.5 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 104-62 | 62.7 | 64.2 | -1.6 | -19.93 | -12.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 150-220 | 40.5 | 44.3 | -3.8 | -59.66 | -16.1 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 86-132 | 39.4 | 43.2 | -3.8 | -33.77 | -15.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 81-134 | 37.7 | 42.7 | -5.0 | -36.38 | -16.9 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 105-76 | 58.0 | 59.9 | -1.9 | -19.68 | -10.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 98-79 | 55.4 | 59.5 | -4.1 | -24.9 | -14.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 40-103 | 28.0 | 32.3 | -4.4 | -27.15 | -19.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 35-88 | 28.5 | 31.9 | -3.4 | -18.14 | -14.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 39-99 | 28.3 | 32.4 | -4.1 | -24.87 | -18.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 31-84 | 27.0 | 31.6 | -4.6 | -18.38 | -16.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 35-88 | 28.5 | 31.9 | -3.4 | -18.0 | -14.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 40-103 | 28.0 | 32.3 | -4.4 | -27.15 | -19.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 35-43 | 44.9 | 52.4 | -7.5 | -15.82 | -20.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-17 | 22.7 | 33.2 | -10.5 | -10.52 | -47.8 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | moneyline | 4-10 | 28.6 | 31.6 | -3.0 | -4.12 | -29.4 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | moneyline | 35-46 | 43.2 | 51.6 | -8.4 | -18.68 | -23.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-5 | 50.0 | 35.3 | 14.7 | +1.98 | 19.8 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | moneyline | 5-8 | 38.5 | 40.1 | -1.6 | -2.48 | -19.1 |  |  | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 27-62 | 30.3 | 32.8 | -2.5 | -10.92 | -12.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 27-67 | 28.7 | 32.7 | -4.0 | -15.92 | -16.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-8 | 42.9 | 44.7 | -1.9 | +1.07 | 7.6 |  |  | keep collecting (14/30) |
| money_level+rlm_ratio | moneyline | 6-14 | 30.0 | 37.1 | -7.1 | -7.34 | -36.7 |  |  | keep collecting (20/30) |
| consensus_gap+pin_move | moneyline | 31-13 | 70.5 | 54.2 | 16.3 | +17.6 | 40.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 52-29 | 64.2 | 63.4 | 0.8 | -0.53 | -0.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 7-10 | 41.2 | 33.7 | 7.4 | +1.77 | 10.4 |  |  | keep collecting (17/30) |
| follow_move+money_delta | moneyline | 28-68 | 29.2 | 34.3 | -5.1 | -27.57 | -28.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 23-57 | 28.7 | 32.5 | -3.7 | -10.44 | -13.1 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 44-93 | 32.1 | 33.2 | -1.1 | -23.06 | -16.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 15-32 | 31.9 | 33.1 | -1.2 | -13.04 | -27.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 15-40 | 27.3 | 32.9 | -5.6 | -20.62 | -37.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 20-56 | 26.3 | 32.1 | -5.7 | -23.69 | -31.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 22-63 | 25.9 | 32.9 | -7.0 | -28.75 | -33.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 44-93 | 32.1 | 33.2 | -1.1 | -23.06 | -16.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 40-54 | 42.6 | 41.8 | 0.8 | +0.82 | 0.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 23-47 | 32.9 | 32.6 | 0.2 | -1.06 | -1.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 20-44 | 31.2 | 32.7 | -1.5 | -1.52 | -2.4 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 38-59 | 39.2 | 41.1 | -1.9 | -4.57 | -4.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 18-48 | 27.3 | 31.6 | -4.3 | -7.26 | -11.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 23-57 | 28.7 | 32.5 | -3.7 | -10.44 | -13.1 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-3 | 57.1 | 52.6 | 4.5 | +10.32 | 147.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 2-1 | 66.7 | 31.6 | 35.1 | +10.98 | 366.0 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 13-8 | 61.9 | 40.3 | 21.6 | +8.11 | 38.6 |  |  | keep collecting (21/30) |
| money_level+pin_value | moneyline | 6-6 | 50.0 | 62.3 | -12.3 | -2.36 | -19.7 |  |  | keep collecting (12/30) |
| pin_move+pin_value | moneyline | 6-5 | 54.5 | 51.7 | 2.9 | +0.61 | 5.5 |  |  | keep collecting (11/30) |
| money_delta+pin_value | moneyline | 2-2 | 50.0 | 31.6 | 18.4 | +3.88 | 97.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 4-7 | 36.4 | 41.6 | -5.3 | +0.33 | 3.0 |  |  | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 4-9 | 30.8 | 45.7 | -15.0 | -1.67 | -12.8 |  |  | keep collecting (13/30) |
| pin_rlm+pin_value | moneyline | 1-1 | 50.0 | 31.6 | 18.4 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 31.6 | 68.4 | +1.38 | 138.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | spread | 89-89 | 50.0 | 51.4 | -1.4 | -7.87 | -4.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 183-178 | 50.7 | 49.1 | 1.6 | -13.39 | -3.7 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 49-40 | 55.1 | 53.7 | 1.4 | +5.68 | 6.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 139-132 | 51.3 | 48.2 | 3.1 | -7.47 | -2.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 139-132 | 51.3 | 48.2 | 3.1 | -7.47 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 29-28 | 50.9 | 53.8 | -2.9 | -0.95 | -1.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 34-30 | 53.1 | 49.0 | 4.1 | -0.66 | -1.0 |  |  | no edge shown yet |
| follow_move+money_level | spread | 66-54 | 55.0 | 49.8 | 5.2 | +5.64 | 4.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 78-68 | 53.4 | 50.7 | 2.7 | +2.67 | 1.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 78-68 | 53.4 | 50.7 | 2.7 | +2.67 | 1.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 57-47 | 54.8 | 49.5 | 5.3 | +3.84 | 3.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 67-59 | 53.2 | 50.2 | 3.0 | +1.1 | 0.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 67-59 | 53.2 | 50.2 | 3.0 | +1.1 | 0.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 14-13 | 51.9 | 48.9 | 3.0 | -0.38 | -1.4 |  |  | keep collecting (27/30) |
| money_delta+money_moving | spread | 27-31 | 46.6 | 50.4 | -3.9 | -6.52 | -11.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 27-31 | 46.6 | 50.4 | -3.9 | -6.52 | -11.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 22-23 | 48.9 | 47.4 | 1.5 | -4.21 | -9.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 17-20 | 45.9 | 48.5 | -2.6 | -5.45 | -14.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 17-20 | 45.9 | 48.5 | -2.6 | -5.45 | -14.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 53-52 | 50.5 | 47.7 | 2.8 | -6.51 | -6.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 49-55 | 47.1 | 48.7 | -1.6 | -12.66 | -12.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 49-55 | 47.1 | 48.7 | -1.6 | -12.66 | -12.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 19-22 | 46.3 | 52.6 | -6.2 | -4.73 | -11.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 22-16 | 57.9 | 52.0 | 5.9 | +3.78 | 10.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 7-7 | 50.0 | 51.8 | -1.8 | -0.69 | -4.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | spread | 22-16 | 57.9 | 52.0 | 5.9 | +3.78 | 10.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 22-16 | 57.9 | 52.0 | 5.9 | +3.78 | 10.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 36-25 | 59.0 | 50.5 | 8.5 | +6.3 | 10.3 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 54-43 | 55.7 | 51.1 | 4.6 | +3.92 | 4.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 16-16 | 50.0 | 50.0 | 0.0 | -2.18 | -6.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 15-7 | 68.2 | 50.0 | 18.2 | +5.92 | 26.9 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_quiet | spread | 4-0 | 100.0 | 56.2 | 43.8 | +3.51 | 87.8 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 7-5 | 58.3 | 54.1 | 4.2 | +1.18 | 9.8 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 11-11 | 50.0 | 53.4 | -3.4 | -0.75 | -3.4 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | spread | 17-13 | 56.7 | 53.3 | 3.4 | +2.54 | 8.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-4 | 66.7 | 54.1 | 12.5 | +3.24 | 27.0 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | spread | 17-13 | 56.7 | 53.3 | 3.4 | +2.54 | 8.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 3-3 | 50.0 | 54.1 | -4.1 | -0.37 | -6.1 |  |  | keep collecting (6/30) |
| money_delta+pin_move | spread | 14-18 | 43.8 | 52.3 | -8.6 | -5.26 | -16.4 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 11-7 | 61.1 | 52.1 | 9.1 | +2.8 | 15.5 |  |  | keep collecting (18/30) |
| money_moving+pin_rlm | spread | 14-10 | 58.3 | 51.5 | 6.8 | +2.64 | 11.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 14-10 | 58.3 | 51.5 | 6.8 | +2.64 | 11.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 7-4 | 63.6 | 53.9 | 9.7 | +2.19 | 19.9 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 14-10 | 58.3 | 51.5 | 6.8 | +2.64 | 11.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 53.7 | 26.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 12-8 | 60.0 | 51.2 | 8.8 | +2.72 | 13.6 |  |  | keep collecting (20/30) |
| pin_move+rlm_ratio | spread | 14-7 | 66.7 | 50.3 | 16.4 | +5.59 | 26.6 |  |  | keep collecting (21/30) |
| pin_value+rlm_ratio | spread | 5-1 | 83.3 | 52.1 | 31.3 | +3.38 | 56.4 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | spread | 10-6 | 62.5 | 50.0 | 12.5 | +3.12 | 19.5 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | spread | 7-6 | 53.8 | 53.3 | 0.5 | +0.4 | 3.1 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 6-1 | 85.7 | 52.6 | 33.1 | +4.48 | 64.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 10-6 | 62.5 | 50.0 | 12.5 | +3.12 | 19.5 |  |  | keep collecting (16/30) |
| money_level+pin_rlm | spread | 4-7 | 36.4 | 49.4 | -13.1 | -3.44 | -31.3 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | spread | 4-3 | 57.1 | 52.6 | 4.5 | +0.47 | 6.7 |  |  | keep collecting (7/30) |
| money_delta+money_moving | total | 67-53 | 55.8 | 48.1 | 7.7 | +8.57 | 7.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 67-52 | 56.3 | 48.1 | 8.2 | +9.57 | 8.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 215-209 | 50.7 | 49.8 | 1.0 | -13.36 | -3.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 104-120 | 46.4 | 47.9 | -1.5 | -23.8 | -10.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 22-14 | 61.1 | 49.7 | 11.4 | +5.75 | 16.0 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 34-23 | 59.6 | 52.0 | 7.6 | +6.99 | 12.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 31-25 | 55.4 | 50.2 | 5.1 | +2.78 | 5.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 18-12 | 60.0 | 49.8 | 10.2 | +4.13 | 13.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 34-26 | 56.7 | 50.4 | 6.3 | +4.4 | 7.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 31-26 | 54.4 | 50.2 | 4.2 | +1.78 | 3.1 |  |  | no edge shown yet |
| follow_move+money_level | total | 82-80 | 50.6 | 50.8 | -0.1 | -5.67 | -3.5 |  |  | no edge shown yet |
| follow_move+money_moving | total | 134-134 | 50.0 | 49.2 | 0.8 | -11.58 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 99-107 | 48.1 | 49.2 | -1.1 | -16.34 | -7.9 |  |  | no edge shown yet |
| follow_move+pin_value | total | 52-47 | 52.5 | 49.6 | 3.0 | -0.08 | -0.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 135-135 | 50.0 | 49.2 | 0.8 | -11.68 | -4.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 121-115 | 51.3 | 51.1 | 0.1 | -5.84 | -2.5 |  |  | no edge shown yet |
| money_level+pin_move | total | 59-61 | 49.2 | 50.9 | -1.7 | -7.72 | -6.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 67-60 | 52.8 | 51.6 | 1.1 | -0.18 | -0.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 116-113 | 50.7 | 51.1 | -0.5 | -8.27 | -3.6 |  |  | no edge shown yet |
| money_moving+pin_move | total | 83-81 | 50.6 | 49.4 | 1.2 | -5.43 | -3.3 |  |  | no edge shown yet |
| money_moving+pin_value | total | 61-53 | 53.5 | 50.2 | 3.3 | +1.89 | 1.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 55-59 | 48.2 | 49.8 | -1.6 | -9.42 | -8.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 80-83 | 49.1 | 49.3 | -0.2 | -10.16 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 60-56 | 51.7 | 50.1 | 1.6 | -2.02 | -1.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 54-51 | 51.4 | 47.9 | 3.5 | -1.29 | -1.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 34-32 | 51.5 | 47.9 | 3.6 | -0.76 | -1.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 35-31 | 53.0 | 47.7 | 5.3 | +1.36 | 2.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 50-53 | 48.5 | 48.0 | 0.6 | -6.85 | -6.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 80-80 | 50.0 | 48.2 | 1.8 | -6.52 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 41-35 | 53.9 | 48.0 | 6.0 | +2.82 | 3.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 67-67 | 50.0 | 47.9 | 2.1 | -5.25 | -3.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 79-77 | 50.6 | 48.2 | 2.5 | -4.43 | -2.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 54-59 | 47.8 | 47.9 | -0.1 | -9.2 | -8.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 67-69 | 49.3 | 47.9 | 1.3 | -7.3 | -5.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 80-80 | 50.0 | 48.2 | 1.8 | -6.52 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 10-2 | 83.3 | 48.1 | 35.2 | +7.03 | 58.6 |  |  | keep collecting (12/30) |
| consensus_gap+rlm_quiet | total | 10-7 | 58.8 | 48.0 | 10.8 | +2.13 | 12.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | total | 9-4 | 69.2 | 48.1 | 21.2 | +4.17 | 32.0 |  |  | keep collecting (13/30) |
| money_delta+pin_value | total | 21-13 | 61.8 | 48.3 | 13.5 | +5.98 | 17.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 23-25 | 47.9 | 47.9 | 0.0 | -4.01 | -8.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 16-16 | 50.0 | 48.3 | 1.7 | -1.56 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 45-41 | 52.3 | 48.1 | 4.2 | +0.32 | 0.4 |  |  | no edge shown yet |
| money_delta+money_level | total | 15-21 | 41.7 | 48.5 | -6.8 | -7.21 | -20.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 24-20 | 54.5 | 47.8 | 6.7 | +2.08 | 4.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 10-11 | 47.6 | 48.4 | -0.8 | -1.82 | -8.7 |  |  | keep collecting (21/30) |
| money_level+rlm_ratio | total | 18-18 | 50.0 | 48.9 | 1.1 | -1.6 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 48-42 | 53.3 | 48.1 | 5.2 | +2.01 | 2.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 48-44 | 52.2 | 48.1 | 4.1 | +0.01 | 0.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 45-42 | 51.7 | 48.2 | 3.5 | -0.68 | -0.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 45-41 | 52.3 | 48.1 | 4.2 | +0.32 | 0.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 48-44 | 52.2 | 48.1 | 4.1 | +0.01 | 0.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 29-30 | 49.2 | 48.0 | 1.1 | -3.36 | -5.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 5-3 | 62.5 | 48.3 | 14.2 | +1.54 | 19.3 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | total | 15-15 | 50.0 | 48.0 | 2.0 | -1.43 | -4.8 |  |  | no edge shown yet |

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
| rlm_quiet | both | 60-74 | 44.8 | 37.1 | 7.7 | +27.9 | 20.8 | 0.62 | 48.5 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.5 | -18.0 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 40.0 | 13.9 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 873-789 | 52.5 | 50.6 | 1.9 | -59.94 | -3.6 | 0.17 | 41.1 | no edge shown yet |
| rlm_ratio | both | 42-34 | 55.3 | 39.6 | 15.7 | +36.07 | 47.5 | 0.52 | 53.9 | no edge shown yet |
| money_level | both | 255-177 | 59.0 | 58.4 | 0.6 | -27.78 | -6.4 | -0.27 | 36.8 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 210-190 | 52.5 | 48.9 | 3.6 | +23.08 | 5.8 | 0.25 | 43.8 | no edge shown yet |
| money_moving | both | 160-127 | 55.7 | 50.3 | 5.4 | +19.72 | 6.9 | 0.21 | 44.6 | no edge shown yet |
| pin_value | both | 74-73 | 50.3 | 48.9 | 1.4 | -7.23 | -4.9 | 0.13 | 38.1 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.3 | -32.3 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 434-478 | 47.6 | 49.8 | -2.3 | -75.53 | -8.3 | 0.43 | 46.5 | DROP: below break-even |
| consensus_gap+money_level | both | 60-48 | 55.6 | 62.7 | -7.1 | -15.59 | -14.4 | -0.12 | 39.8 | no edge shown yet |
| consensus_gap+money_moving | both | 29-30 | 49.2 | 48.9 | 0.3 | +2.66 | 4.5 | 0.6 | 49.2 | no edge shown yet |
| consensus_gap+pin_value | both | 30-31 | 49.2 | 47.1 | 2.0 | -4.8 | -7.9 | 0.27 | 44.3 | no edge shown yet |
| follow_move+rlm_quiet | both | 60-74 | 44.8 | 37.1 | 7.7 | +27.9 | 20.8 | 0.62 | 48.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 42-34 | 55.3 | 39.6 | 15.7 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 105-65 | 61.8 | 49.2 | 12.6 | +40.08 | 23.6 | 0.47 | 47.6 | !! CHECK: follow_move+sharp_gap early both all sits +12.6 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 93-57 | 62.0 | 57.0 | 5.0 | +1.98 | 1.3 | -0.07 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.3 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.7 | 11.2 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 27-21 | 56.2 | 37.4 | 18.9 | +33.65 | 70.1 | 0.34 | 52.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 30-27 | 52.6 | 37.8 | 14.8 | +30.38 | 53.3 | 0.45 | 50.9 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 42-34 | 55.3 | 39.6 | 15.7 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 142-100 | 58.7 | 55.6 | 3.1 | -6.33 | -2.6 | -0.04 | 40.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 95-78 | 54.9 | 48.0 | 6.9 | +24.62 | 14.2 | 0.38 | 48.0 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.1 | 1.4 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.6 | 12.4 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 38.9 | 13.5 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 63-65 | 49.2 | 53.0 | -3.8 | -10.0 | -7.8 | 0.91 | 56.2 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 6-8 | 42.9 | 35.9 | 7.0 | +6.81 | 48.7 | 1.03 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 25-23 | 52.1 | 48.8 | 3.3 | -1.0 | -2.1 | -0.15 | 29.2 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 42.9 | -26.2 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 44-64 | 40.7 | 49.1 | -8.4 | -10.32 | -9.6 | 0.48 | 45.4 | DROP: below break-even |
| follow_move+money_level | both | 123-64 | 65.8 | 59.1 | 6.7 | -3.0 | -1.6 | -0.0 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 43.0 | 7.0 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.5 | 14.5 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 79-49 | 61.7 | 50.9 | 10.9 | +29.57 | 23.1 | 0.46 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.2 | 50.8 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 39.7 | 21.9 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.2 | 23.0 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 23-22 | 51.1 | 37.8 | 13.3 | +24.11 | 53.6 | 0.81 | 48.9 | no edge shown yet |
| money_moving+rlm_ratio | both | 22-14 | 61.1 | 40.4 | 20.7 | +29.23 | 81.2 | 0.95 | 58.3 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.0 | 21.0 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.2 | -25.2 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.0 | -4.0 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.4 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 50.0 | -10.0 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.4 | -14.4 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.4 | -14.4 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.5 | -51.5 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.8 | -13.5 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.9 | -9.6 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 28.7 | 21.3 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 28.7 | 21.3 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.4 | 26.1 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.3 | 0.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 33-49 | 40.2 | 29.3 | 11.0 | +28.3 | 34.5 | 0.61 | 47.6 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.2 | 10.8 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 24-23 | 51.1 | 49.4 | 1.7 | -1.05 | -2.2 | 0.79 | 55.3 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.3 | -24.3 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.6 | -33.2 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 49.9 | -4.9 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.7 | 4.6 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.5 | 25.5 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 352-259 | 57.6 | 51.8 | 5.8 | -8.47 | -1.4 | 0.08 | 42.4 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 225-242 | 48.2 | 50.0 | -1.8 | -34.22 | -7.3 | 0.04 | 33.4 | DROP: below break-even |
| follow_move | total | 296-288 | 50.7 | 49.9 | 0.8 | -17.25 | -3.0 | 0.36 | 45.9 | no edge shown yet |
| rlm_ratio | moneyline | 20-21 | 48.8 | 30.8 | 18.0 | +28.79 | 70.2 | 0.4 | 53.7 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.4 | 16.2 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 143-73 | 66.2 | 66.7 | -0.5 | -25.4 | -11.8 | -0.43 | 39.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.7 | 1.3 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 94-86 | 52.2 | 50.4 | 1.8 | -0.63 | -0.4 | -0.33 | 30.6 | no edge shown yet |
| sharp_gap | moneyline | 93-100 | 48.2 | 47.9 | 0.3 | +6.85 | 3.5 | 0.17 | 48.7 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.8 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 97-74 | 56.7 | 49.9 | 6.8 | +14.23 | 8.3 | 0.22 | 38.6 | no edge shown yet |
| money_moving | moneyline | 71-65 | 52.2 | 50.9 | 1.3 | +0.87 | 0.6 | 0.18 | 50.7 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 48.9 | 23.1 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 71-55 | 56.3 | 49.9 | 6.4 | +9.68 | 7.7 | 0.19 | 37.3 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.5 | -21.5 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 36-33 | 52.2 | 48.9 | 3.3 | -1.43 | -2.1 | 0.22 | 34.8 | no edge shown yet |
| pin_value | total | 36-32 | 52.9 | 50.1 | 2.9 | +0.51 | 0.7 | 0.01 | 38.2 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.8 | -20.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 193-258 | 42.8 | 50.2 | -7.4 | -69.52 | -15.4 | 0.29 | 45.9 | DROP: below break-even |
| consensus_gap | spread | 107-91 | 54.0 | 48.7 | 5.4 | +2.44 | 1.2 | 0.33 | 40.4 | no edge shown yet |
| consensus_gap | total | 134-129 | 51.0 | 50.1 | 0.9 | -8.45 | -3.2 | 0.73 | 52.1 | no edge shown yet |
| money_level+sharp_gap | moneyline | 68-40 | 63.0 | 62.6 | 0.4 | -13.42 | -12.4 | -0.28 | 46.3 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 32-33 | 49.2 | 56.9 | -7.6 | -5.77 | -8.9 | 0.63 | 52.3 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 34.1 | -9.1 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 3-6 | 33.3 | 28.7 | 4.6 | +6.12 | 68.0 | 1.16 | 88.9 | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 33-49 | 40.2 | 29.3 | 11.0 | +28.3 | 34.5 | 0.61 | 47.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 43-21 | 67.2 | 66.6 | 0.6 | -7.61 | -11.9 | -0.3 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 29-48 | 37.7 | 49.2 | -11.5 | -7.65 | -9.9 | 0.45 | 46.8 | DROP: below break-even |
| follow_move+money_level | moneyline | 77-24 | 76.2 | 67.0 | 9.2 | -4.88 | -4.8 | -0.3 | 39.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 43-22 | 66.2 | 52.3 | 13.9 | +23.61 | 36.3 | 0.33 | 50.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 46-34 | 57.5 | 67.5 | -10.0 | -13.94 | -17.4 | -0.33 | 40.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 50-31 | 61.7 | 48.7 | 13.0 | +23.99 | 29.6 | 0.32 | 49.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 36-43 | 45.6 | 46.0 | -0.4 | +6.0 | 7.6 | 0.41 | 58.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-26 | 38.1 | 49.0 | -10.9 | -4.86 | -11.6 | 0.68 | 52.4 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 20-21 | 48.8 | 30.8 | 18.0 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 15-15 | 50.0 | 30.2 | 19.8 | +28.7 | 95.7 | 0.31 | 50.0 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 15-19 | 44.1 | 30.0 | 14.1 | +24.7 | 72.6 | 0.31 | 50.0 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 20-21 | 48.8 | 30.8 | 18.0 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.7 | 11.3 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 12-15 | 44.4 | 30.3 | 14.1 | +21.14 | 78.3 | 1.17 | 55.6 | keep collecting (27/30) |
| money_moving+rlm_ratio | moneyline | 10-8 | 55.6 | 31.1 | 24.5 | +24.15 | 134.2 | 1.17 | 61.1 | keep collecting (18/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.7 | 4.6 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.7 | 7.6 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-3 | 25.0 | 39.4 | -14.4 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-3 | 25.0 | 39.4 | -14.4 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-1 | 66.7 | 42.9 | 23.8 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 5-6 | 45.5 | 32.6 | 12.8 | +0.09 | 0.8 | 0.65 | 63.6 | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-1 | 50.0 | 28.7 | 21.3 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 1-1 | 50.0 | 28.7 | 21.3 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.7 | 37.9 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.7 | 31.3 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.7 | 51.3 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.7 | 4.6 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.2 | -0.8 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.2 | 37.1 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 15-9 | 62.5 | 47.8 | 14.7 | +3.84 | 16.0 | 0.29 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.2 | 10.8 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.5 | 10.4 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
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
| consensus_gap+follow_move | spread | 10-12 | 45.5 | 47.6 | -2.2 | -3.3 | -15.0 | 1.0 | 50.0 | keep collecting (22/30) |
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
| follow_move+pin_move | spread | 2-4 | 33.3 | 47.5 | -14.2 | -2.15 | -35.8 | 0.0 | 16.7 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.2 | 53.8 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 24-23 | 51.1 | 49.4 | 1.7 | -1.05 | -2.2 | 0.79 | 55.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 40-30 | 57.1 | 50.3 | 6.8 | +6.47 | 9.2 | -0.14 | 35.7 | no edge shown yet |
| money_level+sharp_gap | total | 60-48 | 55.6 | 50.3 | 5.3 | +6.47 | 6.0 | -0.08 | 34.3 | no edge shown yet |
| money_moving+sharp_gap | total | 49-30 | 62.0 | 49.9 | 12.1 | +14.59 | 18.5 | 0.25 | 36.7 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.7 | 19.5 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 34-30 | 53.1 | 50.3 | 2.8 | +0.9 | 1.4 | 0.19 | 42.2 | no edge shown yet |
| follow_move+pin_value | total | 11-12 | 47.8 | 50.0 | -2.2 | -2.08 | -9.0 | -0.3 | 30.4 | keep collecting (23/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.4 | 16.2 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 45-27 | 62.5 | 49.9 | 12.6 | +14.0 | 19.5 | 0.54 | 47.2 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.4 | 5.2 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.6 | 25.4 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.4 | 16.2 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 27-24 | 52.9 | 49.8 | 3.1 | +0.74 | 1.4 | 0.57 | 49.0 | no edge shown yet |
| consensus_gap+money_level | total | 9-8 | 52.9 | 50.5 | 2.5 | +0.03 | 0.2 | -0.35 | 17.6 | keep collecting (17/30) |
| consensus_gap+money_moving | total | 8-3 | 72.7 | 49.9 | 22.8 | +4.2 | 38.2 | 0.18 | 36.4 | keep collecting (11/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.2 | -5.4 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 10-13 | 43.5 | 50.0 | -6.5 | -3.98 | -17.3 | 0.0 | 30.4 | keep collecting (23/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.5 | 17.2 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 21-20 | 51.2 | 49.8 | 1.4 | -0.94 | -2.3 | 1.32 | 65.9 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.2 | 49.8 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.5 | 0.5 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.5 | 23.2 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.8 | 50.2 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.6 | 28.2 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 9-7 | 56.2 | 49.4 | 6.9 | +1.22 | 7.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.4 | 19.4 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.3 | 17.3 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 5-5 | 50.0 | 49.6 | 0.4 | -0.37 | -3.7 | 1.0 | 70.0 | keep collecting (10/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.6 | 10.4 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.3 | 0.7 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.3 | 30.7 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.7 | -30.7 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 4-6 | 40.0 | 50.1 | -10.1 | -2.28 | -22.8 | 0.7 | 50.0 | keep collecting (10/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.3 | -15.9 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.3 | 0.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 400-557 | 41.8 | 42.2 | -0.4 | -71.82 | -7.5 |  |  | DROP: below break-even |
| pin_move | both | 867-858 | 50.3 | 49.7 | 0.6 | -31.24 | -1.8 |  |  | DROP: below break-even |
| money_delta | both | 490-646 | 43.1 | 44.0 | -0.8 | -91.37 | -8.0 |  |  | DROP: below break-even |
| pin_rlm | both | 229-282 | 44.8 | 42.0 | 2.9 | +14.01 | 2.7 |  |  | DROP: below break-even |
| follow_move | both | 1412-1350 | 51.1 | 50.5 | 0.6 | -161.72 | -5.9 |  |  | no edge shown yet |
| rlm_ratio | both | 342-424 | 44.6 | 43.2 | 1.4 | -28.74 | -3.8 |  |  | DROP: below break-even |
| money_level | both | 1785-1353 | 56.9 | 55.2 | 1.7 | -122.96 | -3.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1403-1604 | 46.7 | 47.6 | -0.9 | -220.94 | -7.3 |  |  | DROP: below break-even |
| money_moving | both | 1417-1595 | 47.0 | 47.8 | -0.8 | -212.35 | -7.1 |  |  | DROP: below break-even |
| pin_value | both | 606-601 | 50.2 | 48.6 | 1.6 | -0.29 | -0.0 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 51.3 | 15.4 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 549-617 | 47.1 | 49.6 | -2.5 | -93.48 | -8.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 201-178 | 53.0 | 51.6 | 1.4 | -9.94 | -2.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 230-329 | 41.1 | 46.7 | -5.6 | -50.29 | -9.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 146-126 | 53.7 | 51.2 | 2.5 | +20.66 | 7.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 37-51 | 42.0 | 39.7 | 2.3 | +13.02 | 14.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 209-211 | 49.8 | 46.9 | 2.8 | +10.16 | 2.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 42-58 | 42.0 | 40.7 | 1.3 | +0.82 | 0.8 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 229-337 | 40.5 | 46.3 | -5.8 | -55.14 | -9.7 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 755-820 | 47.9 | 48.4 | -0.5 | -108.99 | -6.9 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 627-637 | 49.6 | 49.7 | -0.1 | -51.95 | -4.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 186-218 | 46.0 | 42.9 | 3.1 | -2.44 | -0.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 217-196 | 52.5 | 49.3 | 3.2 | +6.9 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 342-424 | 44.6 | 43.2 | 1.4 | -28.74 | -3.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 756-820 | 48.0 | 48.3 | -0.3 | -101.59 | -6.4 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 489-525 | 48.2 | 48.2 | 0.0 | -31.5 | -3.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 223-271 | 45.1 | 42.0 | 3.1 | +19.05 | 3.9 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 271-301 | 47.4 | 48.0 | -0.6 | -25.56 | -4.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 332-410 | 44.7 | 43.3 | 1.4 | -25.28 | -3.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1359-1544 | 46.8 | 47.6 | -0.8 | -196.64 | -6.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 214-235 | 47.7 | 43.6 | 4.1 | +23.09 | 5.1 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 272-264 | 50.7 | 49.6 | 1.2 | -10.9 | -2.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 195-206 | 48.6 | 44.3 | 4.3 | +15.64 | 3.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 491-533 | 47.9 | 48.1 | -0.1 | -36.37 | -3.6 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 63-62 | 50.4 | 47.0 | 3.4 | +12.73 | 10.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 186-218 | 46.0 | 42.9 | 3.1 | -2.44 | -0.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 229-282 | 44.8 | 42.0 | 2.9 | +14.01 | 2.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 60-50 | 54.5 | 48.7 | 5.8 | +4.94 | 4.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 272-307 | 47.0 | 48.0 | -1.0 | -30.67 | -5.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 342-424 | 44.6 | 43.2 | 1.4 | -28.74 | -3.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 252-317 | 44.3 | 44.7 | -0.4 | -56.06 | -9.9 |  |  | DROP: below break-even |
| money_level+money_moving | both | 961-854 | 52.9 | 52.2 | 0.8 | -79.3 | -4.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 940-846 | 52.6 | 52.0 | 0.6 | -79.5 | -4.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 816-597 | 57.7 | 55.9 | 1.9 | -64.55 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 131-121 | 52.0 | 47.6 | 4.3 | +4.46 | 1.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 352-249 | 58.6 | 58.5 | 0.1 | -20.2 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 461-406 | 53.2 | 53.2 | -0.0 | -33.18 | -3.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 300-277 | 52.0 | 50.0 | 2.0 | -16.79 | -2.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 38-71 | 34.9 | 38.5 | -3.7 | -13.95 | -12.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 400-557 | 41.8 | 42.2 | -0.4 | -71.82 | -7.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 217-319 | 40.5 | 41.6 | -1.2 | -43.49 | -8.1 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 364-507 | 41.8 | 42.4 | -0.6 | -69.17 | -7.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 61-124 | 33.0 | 38.6 | -5.6 | -22.24 | -12.0 |  |  | DROP: below break-even |
| money_delta+money_level | both | 159-153 | 51.0 | 46.9 | 4.0 | +12.11 | 3.9 |  |  | no edge shown yet |
| money_delta+pin_value | both | 102-94 | 52.0 | 47.6 | 4.5 | +6.08 | 3.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 361-501 | 41.9 | 42.4 | -0.5 | -66.34 | -7.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 172-269 | 39.0 | 40.2 | -1.2 | -35.98 | -8.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 209-314 | 40.0 | 41.5 | -1.5 | -44.49 | -8.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 115-185 | 38.3 | 41.7 | -3.4 | -53.87 | -18.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 202-242 | 45.5 | 43.8 | 1.7 | -2.36 | -0.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 95-143 | 39.9 | 40.1 | -0.2 | -16.62 | -7.0 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.3 | 15.4 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 181-221 | 45.0 | 45.6 | -0.6 | -29.0 | -7.2 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 82-70 | 53.9 | 46.6 | 7.3 | +10.51 | 6.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 128-161 | 44.3 | 41.8 | 2.5 | -6.71 | -2.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 180-221 | 44.9 | 43.0 | 1.9 | -26.72 | -6.7 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 56-67 | 45.5 | 48.0 | -2.5 | -5.43 | -4.4 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 117-251 | 31.8 | 29.5 | 2.2 | -27.24 | -7.4 |  |  | DROP: below break-even |
| rlm_quiet | spread | 94-84 | 52.8 | 51.7 | 1.1 | +3.35 | 1.9 |  |  | no edge shown yet |
| rlm_quiet | total | 189-222 | 46.0 | 49.5 | -3.5 | -47.93 | -11.7 |  |  | DROP: below break-even |
| pin_move | moneyline | 207-200 | 50.9 | 48.1 | 2.8 | +25.07 | 6.2 |  |  | no edge shown yet |
| pin_move | spread | 328-332 | 49.7 | 50.5 | -0.8 | -33.38 | -5.1 |  |  | no edge shown yet |
| pin_move | total | 332-326 | 50.5 | 49.8 | 0.6 | -22.93 | -3.5 |  |  | no edge shown yet |
| money_delta | moneyline | 96-266 | 26.5 | 30.5 | -4.0 | -71.65 | -19.8 |  |  | DROP: below break-even |
| money_delta | spread | 160-171 | 48.3 | 51.2 | -2.9 | -25.1 | -7.6 |  |  | no edge shown yet |
| money_delta | total | 234-209 | 52.8 | 49.5 | 3.3 | +5.39 | 1.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 65-141 | 31.6 | 30.2 | 1.4 | +5.05 | 2.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 39-33 | 54.2 | 51.4 | 2.8 | +2.43 | 3.4 |  |  | no edge shown yet |
| pin_rlm | total | 125-108 | 53.6 | 49.5 | 4.2 | +6.53 | 2.8 |  |  | no edge shown yet |
| follow_move | moneyline | 499-421 | 54.2 | 51.9 | 2.3 | -65.6 | -7.1 |  |  | no edge shown yet |
| follow_move | spread | 412-420 | 49.5 | 49.8 | -0.3 | -44.89 | -5.4 |  |  | DROP: below break-even |
| follow_move | total | 501-509 | 49.6 | 49.9 | -0.3 | -51.22 | -5.1 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 77-183 | 29.6 | 30.5 | -0.9 | -29.93 | -11.5 |  |  | DROP: below break-even |
| rlm_ratio | spread | 63-59 | 51.6 | 50.6 | 1.1 | -1.98 | -1.6 |  |  | no edge shown yet |
| rlm_ratio | total | 202-182 | 52.6 | 49.5 | 3.1 | +3.17 | 0.8 |  |  | no edge shown yet |
| money_level | moneyline | 700-303 | 69.8 | 67.1 | 2.7 | -52.28 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 502-503 | 50.0 | 48.8 | 1.1 | -51.43 | -5.1 |  |  | DROP: below break-even |
| money_level | total | 583-547 | 51.6 | 50.3 | 1.3 | -19.25 | -1.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 357-562 | 38.8 | 42.9 | -4.0 | -127.42 | -13.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 506-488 | 50.9 | 49.4 | 1.5 | -31.95 | -3.2 |  |  | no edge shown yet |
| sharp_gap | total | 540-554 | 49.4 | 49.9 | -0.5 | -61.58 | -5.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 373-542 | 40.8 | 43.7 | -2.9 | -105.65 | -11.5 |  |  | DROP: below break-even |
| money_moving | spread | 503-491 | 50.6 | 49.3 | 1.3 | -37.82 | -3.8 |  |  | no edge shown yet |
| money_moving | total | 541-562 | 49.0 | 49.9 | -0.8 | -68.88 | -6.2 |  |  | DROP: below break-even |
| pin_value | moneyline | 32-74 | 30.2 | 36.0 | -5.8 | +18.46 | 17.4 |  |  | DROP: below break-even |
| pin_value | spread | 271-251 | 51.9 | 49.5 | 2.4 | -15.39 | -2.9 |  |  | no edge shown yet |
| pin_value | total | 303-276 | 52.3 | 50.1 | 2.2 | -3.36 | -0.6 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.8 | 46.2 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 255-361 | 41.4 | 49.4 | -8.1 | -94.59 | -15.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 132-112 | 54.1 | 48.9 | 5.2 | +0.89 | 0.4 |  |  | no edge shown yet |
| consensus_gap | total | 162-144 | 52.9 | 50.3 | 2.6 | +0.22 | 0.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 250-159 | 61.1 | 61.7 | -0.6 | -26.38 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 234-160 | 59.4 | 61.2 | -1.8 | -31.22 | -7.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 337-522 | 39.2 | 42.8 | -3.6 | -101.05 | -11.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 89-97 | 47.8 | 53.9 | -6.0 | -26.81 | -14.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-53 | 18.5 | 30.7 | -12.2 | -19.16 | -29.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 117-251 | 31.8 | 29.5 | 2.2 | -27.24 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 189-103 | 64.7 | 68.1 | -3.3 | -16.17 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 90-196 | 31.5 | 44.1 | -12.6 | -39.57 | -13.8 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -12.6 pts from its base (44.1%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 349-141 | 71.2 | 67.9 | 3.3 | -31.68 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 187-241 | 43.7 | 45.2 | -1.5 | -46.43 | -10.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 90-241 | 27.2 | 30.2 | -3.0 | -52.95 | -16.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 88-240 | 26.8 | 30.2 | -3.3 | -54.14 | -16.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 88-204 | 30.1 | 43.2 | -13.0 | -45.31 | -15.5 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.0 pts from its base (43.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 179-242 | 42.5 | 44.5 | -2.0 | -48.46 | -11.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 58-155 | 27.2 | 29.3 | -2.1 | -24.06 | -11.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 59-156 | 27.4 | 29.3 | -1.9 | -25.46 | -11.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 59-49 | 54.6 | 53.5 | 1.1 | +21.53 | 19.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-34 | 30.6 | 31.3 | -0.7 | +10.63 | 21.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-40 | 16.7 | 30.5 | -13.8 | -11.16 | -23.2 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 165-153 | 51.9 | 48.7 | 3.2 | +10.35 | 3.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 47-97 | 32.6 | 30.5 | 2.1 | -8.98 | -6.2 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 77-183 | 29.6 | 30.5 | -0.9 | -29.93 | -11.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 86-118 | 42.2 | 41.9 | 0.3 | +9.51 | 4.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 64-134 | 32.3 | 30.2 | 2.1 | +10.65 | 5.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 75-175 | 30.0 | 30.6 | -0.6 | -25.05 | -10.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 50-94 | 34.7 | 30.2 | 4.5 | +14.12 | 9.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 58-86 | 40.3 | 29.9 | 10.4 | +20.56 | 14.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 41-75 | 35.3 | 30.9 | 4.4 | +5.75 | 5.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 84-124 | 40.4 | 41.2 | -0.8 | +2.94 | 1.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 32-81 | 28.3 | 29.5 | -1.2 | -12.45 | -11.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 47-97 | 32.6 | 30.5 | 2.1 | -8.98 | -6.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 65-141 | 31.6 | 30.2 | 1.4 | +5.05 | 2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 54-149 | 26.6 | 29.2 | -2.6 | -24.3 | -12.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 77-183 | 29.6 | 30.5 | -0.9 | -29.93 | -11.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 18-91 | 16.5 | 30.3 | -13.8 | -26.85 | -24.6 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 19-53 | 26.4 | 34.1 | -7.7 | +2.45 | 3.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 31-67 | 31.6 | 31.3 | 0.3 | -12.21 | -12.5 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 37-84 | 30.6 | 30.5 | 0.1 | -12.99 | -10.7 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 4-20 | 16.7 | 28.7 | -12.1 | -7.3 | -30.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | moneyline | 14-40 | 25.9 | 33.5 | -7.5 | +8.77 | 16.2 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-14 | 46.2 | 41.8 | 4.3 | +7.88 | 30.3 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | moneyline | 6-12 | 33.3 | 28.7 | 4.6 | +11.45 | 63.6 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | moneyline | 14-44 | 24.1 | 34.6 | -10.5 | +4.77 | 8.2 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 51-115 | 30.7 | 32.1 | -1.3 | -37.66 | -22.7 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 27-31 | 46.6 | 34.6 | 11.9 | +14.22 | 24.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 43-101 | 29.9 | 31.1 | -1.2 | -31.75 | -22.0 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 119-71 | 62.6 | 65.4 | -2.8 | -7.3 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 16-17 | 48.5 | 35.2 | 13.3 | +3.29 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 19-25 | 43.2 | 37.4 | 5.7 | -1.25 | -2.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 35-91 | 27.8 | 30.1 | -2.3 | -33.65 | -26.7 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-8 | 57.9 | 64.5 | -6.7 | -1.68 | -8.8 |  |  | keep collecting (19/30) |
| follow_move+pin_value | moneyline | 6-10 | 37.5 | 42.0 | -4.5 | +5.52 | 34.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 3-7 | 30.0 | 28.7 | 1.3 | +6.5 | 65.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 2-3 | 40.0 | 28.7 | 11.3 | -0.1 | -2.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 49-34 | 59.0 | 48.2 | 10.8 | +7.83 | 9.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 64-62 | 50.8 | 48.6 | 2.2 | -7.42 | -5.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 40-44 | 47.6 | 49.2 | -1.6 | -9.74 | -11.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 7-6 | 53.8 | 50.9 | 3.0 | -0.02 | -0.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | spread | 94-75 | 55.6 | 48.9 | 6.8 | +5.28 | 3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.9 | 10.7 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 63-62 | 50.4 | 48.8 | 1.6 | -8.32 | -6.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 235-228 | 50.8 | 49.3 | 1.5 | -15.43 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 212-226 | 48.4 | 50.2 | -1.8 | -32.81 | -7.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 29-25 | 53.7 | 50.8 | 2.9 | +1.47 | 2.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 92-76 | 54.8 | 49.1 | 5.7 | +4.08 | 2.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 63-59 | 51.6 | 50.6 | 1.1 | -1.98 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 236-227 | 51.0 | 49.3 | 1.6 | -13.3 | -2.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 183-185 | 49.7 | 49.9 | -0.1 | -19.73 | -5.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 37-33 | 52.9 | 51.3 | 1.6 | +0.6 | 0.9 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 128-135 | 48.7 | 48.9 | -0.3 | -24.5 | -9.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 61-58 | 51.3 | 50.5 | 0.8 | -2.91 | -2.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 498-483 | 50.8 | 49.4 | 1.4 | -34.32 | -3.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 39-33 | 54.2 | 51.4 | 2.8 | +2.43 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 126-123 | 50.6 | 50.0 | 0.6 | -12.62 | -5.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 36-33 | 52.2 | 50.7 | 1.5 | -0.35 | -0.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 186-185 | 50.1 | 49.9 | 0.3 | -17.0 | -4.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 14-14 | 50.0 | 51.6 | -1.6 | -1.69 | -6.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_ratio | spread | 29-25 | 53.7 | 50.8 | 2.9 | +1.47 | 2.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 39-33 | 54.2 | 51.4 | 2.8 | +2.43 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 12-9 | 57.1 | 49.8 | 7.3 | +1.37 | 6.5 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 128-135 | 48.7 | 49.0 | -0.3 | -24.56 | -9.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 63-59 | 51.6 | 50.6 | 1.1 | -1.98 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 218-218 | 50.0 | 48.8 | 1.2 | -21.05 | -4.8 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 33-36 | 47.8 | 50.1 | -2.2 | -6.41 | -9.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 387-375 | 50.8 | 48.8 | 1.9 | -27.03 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 78-69 | 53.1 | 48.1 | 4.9 | -2.33 | -1.6 |  |  | no edge shown yet |
| money_level+money_moving | spread | 386-376 | 50.7 | 48.8 | 1.8 | -28.95 | -3.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 163-173 | 48.5 | 49.4 | -0.9 | -26.49 | -7.9 |  |  | no edge shown yet |
| money_level+pin_value | spread | 138-139 | 49.8 | 48.5 | 1.3 | -20.15 | -7.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 17-17 | 50.0 | 51.1 | -1.1 | -2.46 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 57-69 | 45.2 | 50.8 | -5.5 | -17.35 | -13.8 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 54-53 | 50.5 | 49.9 | 0.6 | -4.34 | -4.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 95-105 | 47.5 | 50.6 | -3.1 | -19.15 | -9.6 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 43-34 | 55.8 | 50.9 | 4.9 | +3.68 | 4.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 94-103 | 47.7 | 50.6 | -2.9 | -18.13 | -9.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 94-84 | 52.8 | 51.7 | 1.1 | +3.35 | 1.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-8 | 73.3 | 51.8 | 21.6 | +12.02 | 40.1 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 38-23 | 62.3 | 51.8 | 10.5 | +11.76 | 19.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 18-18 | 50.0 | 50.4 | -0.4 | -1.86 | -5.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 50-63 | 44.2 | 51.5 | -7.2 | -17.35 | -15.4 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 23-33 | 41.1 | 50.3 | -9.2 | -12.47 | -22.3 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.8 | 46.2 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 20-22 | 47.6 | 51.4 | -3.8 | -3.9 | -9.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 25-28 | 47.2 | 51.9 | -4.7 | -4.82 | -9.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 37-23 | 61.7 | 51.8 | 9.9 | +10.81 | 18.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 55-49 | 52.9 | 52.1 | 0.8 | +2.2 | 2.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-3 | 80.0 | 52.3 | 27.7 | +8.04 | 53.6 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_quiet | spread | 6-3 | 66.7 | 52.1 | 14.6 | +2.18 | 24.2 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | spread | 11-9 | 55.0 | 50.8 | 4.2 | +0.66 | 3.3 |  |  | keep collecting (20/30) |
| follow_move+money_delta | total | 144-133 | 52.0 | 49.5 | 2.5 | -1.05 | -0.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 325-319 | 50.5 | 50.1 | 0.3 | -23.97 | -3.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 319-311 | 50.6 | 50.1 | 0.5 | -21.25 | -3.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 524-539 | 49.3 | 49.9 | -0.6 | -61.27 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 85-77 | 52.5 | 50.6 | 1.9 | -1.71 | -1.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 47-33 | 58.8 | 50.2 | 8.5 | +8.87 | 11.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 96-83 | 53.6 | 50.3 | 3.3 | +2.43 | 1.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 333-351 | 48.7 | 49.8 | -1.1 | -47.13 | -6.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 341-351 | 49.3 | 49.8 | -0.5 | -39.83 | -5.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 179-162 | 52.5 | 50.1 | 2.4 | +0.6 | 0.2 |  |  | no edge shown yet |
| money_level+pin_value | total | 151-130 | 53.7 | 50.4 | 3.3 | +5.05 | 1.8 |  |  | no edge shown yet |
| pin_move+pin_value | total | 134-127 | 51.3 | 50.0 | 1.4 | -6.16 | -2.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 189-222 | 46.0 | 49.5 | -3.5 | -47.93 | -11.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 220-222 | 49.8 | 49.8 | -0.0 | -21.27 | -4.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 120-140 | 46.2 | 49.4 | -3.3 | -29.79 | -11.5 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 179-161 | 52.6 | 49.5 | 3.1 | +2.93 | 0.9 |  |  | no edge shown yet |
| follow_move+money_level | total | 249-238 | 51.1 | 50.2 | 1.0 | -11.83 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_value | total | 119-110 | 52.0 | 50.0 | 2.0 | -2.7 | -1.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 129-126 | 50.6 | 50.0 | 0.6 | -9.84 | -3.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 130-128 | 50.4 | 50.0 | 0.4 | -10.89 | -4.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 76-71 | 51.7 | 50.2 | 1.5 | -3.3 | -2.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 78-71 | 52.3 | 50.2 | 2.1 | -1.52 | -1.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 63-47 | 57.3 | 50.3 | 7.0 | +9.05 | 8.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 26-16 | 61.9 | 49.9 | 12.0 | +7.06 | 16.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 20-15 | 57.1 | 49.6 | 7.5 | +3.04 | 8.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 55-66 | 45.5 | 49.3 | -3.9 | -15.41 | -12.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 179-158 | 53.1 | 49.5 | 3.6 | +5.93 | 1.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 114-136 | 45.6 | 49.4 | -3.8 | -31.24 | -12.5 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 78-69 | 53.1 | 49.6 | 3.4 | +2.23 | 1.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 100-91 | 52.4 | 49.5 | 2.9 | +0.56 | 0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 221-224 | 49.7 | 49.8 | -0.1 | -22.31 | -5.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 250-258 | 49.2 | 49.8 | -0.6 | -29.49 | -5.8 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 42-51 | 45.2 | 49.5 | -4.3 | -12.59 | -13.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 15-11 | 57.7 | 49.9 | 7.8 | +2.42 | 9.3 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | total | 26-13 | 66.7 | 49.9 | 16.7 | +10.21 | 26.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 110-96 | 53.4 | 49.5 | 3.9 | +5.08 | 2.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 202-182 | 52.6 | 49.5 | 3.1 | +3.17 | 0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 48-35 | 57.8 | 49.5 | 8.3 | +9.09 | 10.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 79-60 | 56.8 | 49.7 | 7.2 | +12.12 | 8.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 122-104 | 54.0 | 49.5 | 4.5 | +7.79 | 3.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 196-177 | 52.5 | 49.5 | 3.0 | +2.67 | 0.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 125-108 | 53.6 | 49.5 | 4.2 | +6.53 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 118-98 | 54.6 | 49.5 | 5.1 | +10.24 | 4.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 43-36 | 54.4 | 49.5 | 4.9 | +2.97 | 3.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 110-96 | 53.4 | 49.5 | 3.9 | +5.08 | 2.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 125-108 | 53.6 | 49.5 | 4.2 | +6.53 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 46-38 | 54.8 | 49.6 | 5.2 | +3.67 | 4.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 202-182 | 52.6 | 49.5 | 3.1 | +3.17 | 0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 71-55 | 56.3 | 49.4 | 7.0 | +10.18 | 8.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 114-87 | 56.7 | 49.5 | 7.3 | +17.5 | 8.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 55-40 | 57.9 | 49.6 | 8.3 | +9.71 | 10.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 89-107 | 45.4 | 49.5 | -4.1 | -25.12 | -12.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 51-59 | 46.4 | 49.4 | -3.0 | -12.21 | -11.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 96-112 | 46.2 | 49.4 | -3.2 | -23.7 | -11.4 |  |  | DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 233-339 | 40.7 | -1.4 | -7.6 |  |
| rlm_quiet | close | 3k+ bets | 108-133 | 44.8 | 2.3 | -5.0 |  |
| rlm_quiet | close | <1k bets | 59-85 | 41.0 | -1.2 | -11.2 |  |
| rlm_quiet | close | pin $1-2k | 119-175 | 40.5 | -3.2 | -9.7 |  |
| rlm_quiet | close | pin $2k+ | 120-143 | 45.6 | 7.1 | 3.1 |  |
| rlm_quiet | close | pin limit <$1k | 69-71 | 49.3 | 0.0 | -5.3 |  |
| pin_move | close | 1-3k bets | 530-508 | 51.1 | 1.7 | 0.3 |  |
| pin_move | close | 3k+ bets | 207-227 | 47.7 | -2.3 | -8.7 |  |
| pin_move | close | <1k bets | 130-120 | 52.0 | 1.9 | 2.4 |  |
| pin_move | close | pin $1-2k | 399-391 | 50.5 | 0.8 | 0.3 |  |
| pin_move | close | pin $2k+ | 323-330 | 49.5 | -0.1 | -5.1 |  |
| pin_move | close | pin limit <$1k | 145-137 | 51.4 | 1.8 | -0.1 |  |
| money_delta | close | 1-3k bets | 298-384 | 43.7 | -0.6 | -8.1 |  |
| money_delta | close | 3k+ bets | 131-158 | 45.3 | 1.5 | -0.7 |  |
| money_delta | close | <1k bets | 61-104 | 37.0 | -5.7 | -20.8 |  |
| money_delta | close | pin $1-2k | 181-190 | 48.8 | 3.0 | 1.0 |  |
| money_delta | close | pin $2k+ | 128-176 | 42.1 | 1.0 | -10.1 |  |
| money_delta | close | pin limit <$1k | 71-79 | 47.3 | -1.8 | -6.3 |  |
| pin_rlm | close | 1-3k bets | 136-168 | 44.7 | 2.9 | 5.3 |  |
| pin_rlm | close | 3k+ bets | 56-75 | 42.7 | 0.3 | -9.7 |  |
| pin_rlm | close | <1k bets | 37-39 | 48.7 | 7.0 | 13.8 |  |
| pin_rlm | close | pin $1-2k | 104-117 | 47.1 | 3.5 | 9.3 |  |
| pin_rlm | close | pin $2k+ | 68-116 | 37.0 | 0.9 | -10.2 |  |
| pin_rlm | close | pin limit <$1k | 57-49 | 53.8 | 5.1 | 11.4 |  |
| follow_move | close | 1-3k bets | 858-827 | 50.9 | 0.6 | -5.5 |  |
| follow_move | close | 3k+ bets | 327-310 | 51.3 | 0.8 | -4.9 |  |
| follow_move | close | <1k bets | 227-210 | 51.9 | 0.8 | -7.7 |  |
| follow_move | close | pin $1-2k | 442-483 | 47.8 | -2.3 | -8.9 |  |
| follow_move | close | pin $2k+ | 394-352 | 52.8 | 2.2 | -2.7 |  |
| follow_move | close | pin limit <$1k | 178-171 | 51.0 | 1.2 | -2.7 |  |
| rlm_ratio | close | 1-3k bets | 207-278 | 42.7 | -0.5 | -7.1 |  |
| rlm_ratio | close | 3k+ bets | 82-89 | 48.0 | 4.4 | 1.2 |  |
| rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.4 | 3.2 |  |
| rlm_ratio | close | pin $1-2k | 128-137 | 48.3 | 3.4 | 4.4 |  |
| rlm_ratio | close | pin $2k+ | 66-102 | 39.3 | 1.9 | -13.2 |  |
| rlm_ratio | close | pin limit <$1k | 69-62 | 52.7 | 3.7 | 1.5 |  |
| money_level | close | 1-3k bets | 1102-799 | 58.0 | 2.8 | -2.0 |  |
| money_level | close | 3k+ bets | 398-350 | 53.2 | -1.6 | -7.5 |  |
| money_level | close | <1k bets | 285-200 | 58.8 | 3.0 | -5.1 |  |
| money_level | close | pin $1-2k | 537-476 | 53.0 | -0.8 | -6.2 |  |
| money_level | close | pin $2k+ | 482-384 | 55.7 | -1.2 | -7.8 |  |
| money_level | close | pin limit <$1k | 205-188 | 52.2 | 1.8 | -1.0 |  |
| sharp_gap | close | 1-3k bets | 836-982 | 46.0 | -1.5 | -8.8 |  |
| sharp_gap | close | 3k+ bets | 342-382 | 47.2 | -0.3 | -3.2 |  |
| sharp_gap | close | <1k bets | 225-236 | 48.8 | 1.1 | -7.4 |  |
| sharp_gap | close | pin $1-2k | 464-510 | 47.6 | -0.6 | -4.9 |  |
| sharp_gap | close | pin $2k+ | 384-448 | 46.2 | -0.3 | -6.1 |  |
| sharp_gap | close | pin limit <$1k | 180-197 | 47.7 | -1.7 | -6.2 |  |
| money_moving | close | 1-3k bets | 850-975 | 46.6 | -1.3 | -8.3 |  |
| money_moving | close | 3k+ bets | 345-381 | 47.5 | -0.4 | -3.7 |  |
| money_moving | close | <1k bets | 222-235 | 48.6 | 1.1 | -6.7 |  |
| money_moving | close | pin $1-2k | 464-512 | 47.5 | -0.9 | -5.2 |  |
| money_moving | close | pin $2k+ | 390-442 | 46.9 | 0.3 | -5.2 |  |
| money_moving | close | pin limit <$1k | 180-203 | 47.0 | -2.5 | -7.7 |  |
| pin_value | close | 1-3k bets | 384-365 | 51.3 | 2.7 | 2.9 |  |
| pin_value | close | 3k+ bets | 124-150 | 45.3 | -3.8 | -12.4 |  |
| pin_value | close | <1k bets | 96-85 | 53.0 | 5.1 | 5.7 |  |
| pin_value | close | pin $1-2k | 279-301 | 48.1 | -0.7 | -4.6 |  |
| pin_value | close | pin $2k+ | 176-190 | 48.1 | 0.8 | -1.1 |  |
| pin_value | close | pin limit <$1k | 151-110 | 57.9 | 7.9 | 11.5 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.2 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.2 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 334-364 | 47.9 | -1.9 | -7.4 |  |
| consensus_gap | close | 3k+ bets | 132-145 | 47.7 | -3.1 | -1.6 |  |
| consensus_gap | close | <1k bets | 82-106 | 43.6 | -3.7 | -19.4 |  |
| consensus_gap | close | pin $1-2k | 169-167 | 50.3 | -0.2 | 0.5 |  |
| consensus_gap | close | pin $2k+ | 170-157 | 52.0 | -0.6 | -0.0 |  |
| consensus_gap | close | pin limit <$1k | 65-59 | 52.4 | 2.3 | 1.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 128-109 | 54.0 | 2.8 | 0.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 222-140 | 61.3 | 2.7 | 2.3 |  |
| consensus_gap+money_moving | close | 1-3k bets | 142-193 | 42.4 | -4.3 | -8.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 91-71 | 56.2 | 5.4 | 15.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 131-134 | 49.4 | 2.4 | 1.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 140-198 | 41.4 | -4.8 | -10.1 |  |
| follow_move+money_level | close | 1-3k bets | 518-372 | 58.2 | 2.7 | -3.1 |  |
| follow_move+money_moving | close | 1-3k bets | 470-522 | 47.4 | -1.1 | -7.8 |  |
| follow_move+pin_move | close | 1-3k bets | 375-385 | 49.3 | 0.0 | -4.8 |  |
| follow_move+pin_value | close | 1-3k bets | 131-116 | 53.0 | 3.8 | 4.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 471-523 | 47.4 | -0.9 | -7.3 |  |
| money_level+money_moving | close | 1-3k bets | 600-523 | 53.4 | 1.3 | -3.1 |  |
| money_level+pin_move | close | 1-3k bets | 300-240 | 55.6 | 2.8 | 1.1 |  |
| money_level+pin_value | close | 1-3k bets | 194-159 | 55.0 | 5.2 | 2.7 |  |
| money_level+sharp_gap | close | 1-3k bets | 581-517 | 52.9 | 1.0 | -3.4 |  |
| money_moving+pin_move | close | 1-3k bets | 306-312 | 49.5 | 1.2 | -0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 168-182 | 48.0 | 0.1 | -4.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 808-940 | 46.2 | -1.4 | -8.0 |  |
| pin_move+pin_value | close | 1-3k bets | 168-153 | 52.3 | 2.6 | 1.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 310-318 | 49.4 | 1.2 | -0.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 169-188 | 47.3 | -0.5 | -5.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 233-339 | 40.7 | -1.4 | -7.6 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 118-207 | 36.3 | -5.0 | -14.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-71 | 33.0 | -5.7 | -16.8 |  |
| follow_move+money_delta | close | 1-3k bets | 155-196 | 44.2 | -0.9 | -10.8 |  |
| money_delta+money_level | close | 1-3k bets | 103-96 | 51.8 | 4.3 | 5.8 |  |
| money_delta+money_moving | close | 1-3k bets | 220-308 | 41.7 | -1.1 | -9.6 |  |
| money_delta+pin_value | close | 1-3k bets | 61-58 | 51.3 | 3.7 | 1.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 219-305 | 41.8 | -1.0 | -9.4 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 110-126 | 46.6 | 0.9 | -2.8 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 25-32 | 43.9 | 4.3 | 20.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 54-43 | 55.7 | 8.6 | 8.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 126-140 | 47.4 | 4.0 | 5.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 38-36 | 51.4 | 4.5 | 17.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 136-168 | 44.7 | 2.9 | 5.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 77-94 | 45.0 | 3.3 | 1.7 |  |
| money_moving+pin_rlm | close | 1-3k bets | 131-160 | 45.0 | 3.1 | 6.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 31-39 | 44.3 | 3.3 | 8.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 207-278 | 42.7 | -0.5 | -7.1 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 110-147 | 42.8 | -0.4 | -11.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 87-81 | 51.8 | 3.8 | 0.2 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 200-267 | 42.8 | -0.5 | -6.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 112-123 | 47.7 | 3.7 | 1.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 37-32 | 53.6 | 5.6 | 3.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 207-278 | 42.7 | -0.5 | -7.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-44 | 33.3 | -4.0 | -9.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 105-135 | 43.8 | 1.2 | -6.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 112-203 | 35.6 | -5.6 | -15.2 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 111-147 | 43.0 | -0.5 | -5.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 49-92 | 34.8 | -4.7 | -17.5 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 105-135 | 43.8 | 1.2 | -6.3 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 95-178 | 34.8 | -5.1 | -14.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 68-116 | 37.0 | -5.2 | -21.1 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 30-36 | 45.5 | -1.5 | 2.9 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.7 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 52-47 | 52.5 | 0.5 | -2.6 |  |
| consensus_gap+money_moving | close | 3k+ bets | 55-85 | 39.3 | -8.3 | -1.7 |  |
| consensus_gap+pin_move | close | 3k+ bets | 43-38 | 53.1 | 0.7 | 0.6 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-12 | 40.0 | -3.3 | -4.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 50-50 | 50.0 | 2.2 | 0.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 8-12 | 40.0 | -1.9 | -4.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 55-86 | 39.0 | -8.2 | -0.5 |  |
| follow_move+money_moving | close | 3k+ bets | 173-187 | 48.1 | -0.4 | -6.8 |  |
| follow_move+pin_move | close | 3k+ bets | 163-168 | 49.2 | -0.8 | -5.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 51-56 | 47.7 | 4.3 | 1.7 |  |
| follow_move+pin_value | close | 3k+ bets | 54-57 | 48.6 | -1.0 | -8.4 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 82-89 | 48.0 | 4.4 | 1.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 172-186 | 48.0 | 0.1 | -5.4 |  |
| money_moving+pin_move | close | 3k+ bets | 112-140 | 44.4 | -3.9 | -13.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 55-72 | 43.3 | 0.9 | -8.4 |  |
| money_moving+pin_value | close | 3k+ bets | 66-84 | 44.0 | -4.7 | -12.6 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 79-86 | 47.9 | 4.3 | 0.9 |  |
| money_moving+sharp_gap | close | 3k+ bets | 333-369 | 47.4 | -0.2 | -3.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 53-64 | 45.3 | 1.2 | -4.6 |  |
| pin_move+pin_value | close | 3k+ bets | 59-72 | 45.0 | -4.5 | -15.1 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 53-56 | 48.6 | 3.7 | 2.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 110-141 | 43.8 | -4.2 | -13.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 15-21 | 41.7 | -6.7 | -20.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 51-56 | 47.7 | 4.3 | 1.7 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 56-75 | 42.7 | 0.3 | -9.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 16-15 | 51.6 | 1.5 | -2.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 66-85 | 43.7 | -5.1 | -13.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 82-89 | 48.0 | 4.4 | 1.2 |  |
| follow_move+money_delta | close | 3k+ bets | 65-77 | 45.8 | 1.5 | -5.6 |  |
| money_level+money_moving | close | 3k+ bets | 212-207 | 50.6 | -1.6 | -6.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 206-204 | 50.2 | -1.6 | -5.9 |  |
| follow_move+money_level | close | 3k+ bets | 170-137 | 55.4 | -0.7 | -7.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 26-19 | 57.8 | 9.9 | 18.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 79-73 | 52.0 | -6.2 | -12.0 |  |
| money_level+pin_move | close | 3k+ bets | 92-102 | 47.4 | -7.0 | -15.3 |  |
| money_level+pin_value | close | 3k+ bets | 64-79 | 44.8 | -5.8 | -16.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 15-20 | 42.9 | 1.4 | -5.3 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 108-133 | 44.8 | 2.3 | -5.0 |  |
| money_delta+money_moving | close | 3k+ bets | 100-121 | 45.2 | 2.4 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 46-60 | 43.4 | 2.3 | -5.3 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 61-76 | 44.5 | 2.2 | -5.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 58-75 | 43.6 | 1.3 | -7.7 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-28 | 39.1 | -1.4 | 17.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 30-44 | 40.5 | -0.7 | -13.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 98-118 | 45.4 | 2.7 | 2.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 62-69 | 47.3 | 3.7 | -0.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 27-38 | 41.5 | 0.4 | -9.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 17-23 | 42.5 | -6.7 | -19.1 |  |
| money_delta+money_level | close | 3k+ bets | 41-33 | 55.4 | 8.5 | 12.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 16-14 | 53.3 | 6.9 | 14.2 |  |
| money_delta+pin_value | close | 3k+ bets | 29-26 | 52.7 | 4.7 | -0.3 |  |
| money_delta+pin_move | close | 3k+ bets | 53-64 | 45.3 | -0.6 | -9.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 35-40 | 46.7 | 3.6 | -3.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 45-41 | 52.3 | 9.2 | 10.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.2 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 149-120 | 55.4 | 2.9 | -5.2 |  |
| money_level+sharp_gap | close | <1k bets | 153-121 | 55.8 | 3.0 | -5.2 |  |
| money_moving+sharp_gap | close | <1k bets | 218-231 | 48.6 | 1.0 | -6.9 |  |
| consensus_gap+money_level | close | <1k bets | 51-36 | 58.6 | 0.4 | -12.0 |  |
| consensus_gap+money_moving | close | <1k bets | 33-51 | 39.3 | -5.7 | -22.2 |  |
| consensus_gap+pin_move | close | <1k bets | 12-17 | 41.4 | -9.3 | -14.5 |  |
| consensus_gap+pin_value | close | <1k bets | 27-27 | 50.0 | 5.1 | 11.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 34-53 | 39.1 | -5.9 | -23.3 |  |
| money_level+pin_move | close | <1k bets | 69-61 | 53.1 | -0.2 | -4.9 |  |
| money_level+pin_value | close | <1k bets | 42-38 | 52.5 | 2.8 | -1.7 |  |
| money_moving+pin_move | close | <1k bets | 71-70 | 50.4 | 2.9 | 5.9 |  |
| money_moving+pin_value | close | <1k bets | 37-34 | 52.1 | 5.4 | 11.9 |  |
| pin_move+pin_value | close | <1k bets | 45-38 | 54.2 | 5.2 | 6.8 |  |
| pin_move+sharp_gap | close | <1k bets | 71-71 | 50.0 | 2.2 | 2.9 |  |
| pin_value+sharp_gap | close | <1k bets | 37-33 | 52.9 | 5.9 | 13.5 |  |
| follow_move+money_delta | close | <1k bets | 32-44 | 42.1 | -1.5 | -13.2 |  |
| follow_move+money_moving | close | <1k bets | 112-108 | 50.9 | 2.7 | -1.7 |  |
| follow_move+pin_move | close | <1k bets | 89-81 | 52.4 | 2.1 | 3.0 |  |
| follow_move+sharp_gap | close | <1k bets | 113-108 | 51.1 | 2.5 | -3.0 |  |
| money_delta+money_moving | close | <1k bets | 44-78 | 36.1 | -4.2 | -19.4 |  |
| money_delta+pin_move | close | <1k bets | 18-31 | 36.7 | -7.5 | -23.6 |  |
| money_delta+sharp_gap | close | <1k bets | 44-78 | 36.1 | -4.2 | -19.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 59-85 | 41.0 | -1.2 | -11.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.4 | 3.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-25 | 40.5 | -0.1 | -11.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-33 | 43.1 | 1.5 | -9.1 |  |
| money_moving+rlm_quiet | close | <1k bets | 39-36 | 52.0 | 10.6 | 18.3 |  |
| money_moving+rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.4 | 3.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-31 | 50.0 | 9.6 | 14.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 38-36 | 51.4 | 9.5 | 13.9 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 53-57 | 48.2 | 5.4 | 3.2 |  |
| follow_move+money_level | close | <1k bets | 128-85 | 60.1 | 2.8 | -5.6 |  |
| consensus_gap+money_delta | close | <1k bets | 8-25 | 24.2 | -11.2 | -37.2 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.2 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 16-27 | 37.2 | -2.4 | -15.9 |  |
| money_moving+pin_rlm | close | <1k bets | 37-39 | 48.7 | 7.0 | 13.8 |  |
| pin_rlm+sharp_gap | close | <1k bets | 37-39 | 48.7 | 7.0 | 13.8 |  |
| money_delta+pin_value | close | <1k bets | 12-10 | 54.5 | 8.3 | 19.7 |  |
| consensus_gap+follow_move | close | <1k bets | 21-22 | 48.8 | -3.7 | -21.9 |  |
| follow_move+pin_rlm | close | <1k bets | 30-27 | 52.6 | 9.4 | 19.0 |  |
| follow_move+pin_value | close | <1k bets | 32-22 | 59.3 | 10.3 | 12.5 |  |
| pin_move+pin_rlm | close | <1k bets | 35-31 | 53.0 | 9.3 | 21.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 29-26 | 52.7 | 7.5 | 23.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 8.0 | 18.3 |  |
| pin_rlm+pin_value | close | <1k bets | 10-5 | 66.7 | 21.9 | 49.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 19-13 | 59.4 | 18.2 | 44.4 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 9.4 | 19.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 9-8 | 52.9 | 3.6 | 1.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 7-3 | 70.0 | 21.3 | 33.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -6.8 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-24 | 38.5 | -5.8 | -23.1 |  |
| money_level+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 0.3 | -10.3 |  |
| money_level+pin_rlm | close | <1k bets | 12-13 | 48.0 | 2.8 | -6.0 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-7 | 12.5 | -23.6 | -76.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 65-59 | 52.4 | 0.2 | -2.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 73-88 | 45.3 | -3.3 | -4.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 66-59 | 52.8 | 1.2 | 9.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 18-20 | 47.4 | 5.1 | 29.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 96-97 | 49.7 | 2.6 | -0.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 20-16 | 55.6 | 10.4 | 18.2 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 71-86 | 45.2 | -2.6 | -3.6 |  |
| follow_move+money_moving | close | pin $1-2k | 262-300 | 46.6 | -2.1 | -6.9 |  |
| follow_move+pin_move | close | pin $1-2k | 277-304 | 47.7 | -1.9 | -5.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 89-94 | 48.6 | 3.9 | 8.4 |  |
| follow_move+pin_value | close | pin $1-2k | 99-109 | 47.6 | -1.9 | -10.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 128-137 | 48.3 | 3.4 | 4.4 |  |
| follow_move+sharp_gap | close | pin $1-2k | 266-299 | 47.1 | -1.6 | -6.2 |  |
| money_moving+pin_move | close | pin $1-2k | 234-248 | 48.5 | -0.2 | -0.3 |  |
| money_moving+pin_rlm | close | pin $1-2k | 101-110 | 47.9 | 3.9 | 11.6 |  |
| money_moving+pin_value | close | pin $1-2k | 116-146 | 44.3 | -3.9 | -13.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 126-130 | 49.2 | 4.0 | 6.4 |  |
| money_moving+sharp_gap | close | pin $1-2k | 448-493 | 47.6 | -0.7 | -4.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 101-105 | 49.0 | 4.3 | 12.5 |  |
| pin_move+pin_value | close | pin $1-2k | 118-141 | 45.6 | -4.2 | -12.7 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 98-95 | 50.8 | 5.1 | 11.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 236-253 | 48.3 | -0.2 | -1.0 |  |
| pin_rlm+pin_value | close | pin $1-2k | 25-34 | 42.4 | -6.0 | -13.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 89-94 | 48.6 | 3.9 | 8.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 104-117 | 47.1 | 3.5 | 9.3 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 29-29 | 50.0 | 0.9 | -4.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 116-143 | 44.8 | -3.3 | -12.3 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 128-137 | 48.3 | 3.4 | 4.4 |  |
| follow_move+money_level | close | pin $1-2k | 263-242 | 52.1 | -1.8 | -8.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 56-46 | 54.9 | 7.2 | 7.0 |  |
| money_level+sharp_gap | close | pin $1-2k | 311-306 | 50.4 | -1.0 | -6.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-16 | 38.5 | -3.7 | -10.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 119-175 | 40.5 | -3.2 | -9.7 |  |
| money_level+money_moving | close | pin $1-2k | 314-309 | 50.4 | -1.1 | -6.9 |  |
| consensus_gap+money_level | close | pin $1-2k | 101-82 | 55.2 | -1.7 | -5.2 |  |
| money_level+pin_value | close | pin $1-2k | 134-131 | 50.6 | 0.7 | -5.9 |  |
| money_level+pin_move | close | pin $1-2k | 214-199 | 51.8 | -0.6 | -5.3 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 68-92 | 42.5 | -1.0 | 0.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 85-105 | 44.7 | -0.3 | 2.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 42-60 | 41.2 | -1.9 | 4.0 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 55-78 | 41.4 | -1.2 | 1.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 69-93 | 42.6 | -1.0 | -0.1 |  |
| money_level+pin_rlm | close | pin $1-2k | 39-34 | 53.4 | 7.3 | 5.3 |  |
| follow_move+money_delta | close | pin $1-2k | 97-107 | 47.5 | 1.8 | -3.3 |  |
| money_delta+money_moving | close | pin $1-2k | 128-146 | 46.7 | 2.5 | -0.4 |  |
| money_delta+pin_move | close | pin $1-2k | 92-94 | 49.5 | 2.7 | 3.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 61-68 | 47.3 | 4.2 | 4.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 72-75 | 49.0 | 4.5 | 1.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 128-144 | 47.1 | 2.9 | 0.3 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.2 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 59-51 | 53.6 | 5.6 | 4.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 23-28 | 45.1 | 3.4 | 8.5 |  |
| money_delta+pin_value | close | pin $1-2k | 51-52 | 49.5 | 1.3 | -2.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 38-61 | 38.4 | -5.0 | -17.1 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 23-41 | 35.9 | -13.0 | -30.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 58-44 | 56.9 | 2.9 | -3.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 13-30 | 30.2 | -6.0 | -38.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 115-80 | 59.0 | -2.9 | -7.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 64-93 | 40.8 | -6.6 | -7.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 58-51 | 53.2 | 1.7 | 0.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 64-69 | 48.1 | 3.4 | 6.2 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-18 | 21.7 | -13.9 | -52.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 65-97 | 40.1 | -7.4 | -7.4 |  |
| follow_move+money_delta | close | pin $2k+ | 52-76 | 40.6 | 0.2 | -14.9 |  |
| follow_move+money_level | close | pin $2k+ | 213-145 | 59.5 | 0.7 | -4.6 |  |
| follow_move+money_moving | close | pin $2k+ | 185-200 | 48.1 | 0.9 | -7.9 |  |
| follow_move+pin_move | close | pin $2k+ | 251-236 | 51.5 | 1.7 | -2.5 |  |
| follow_move+pin_value | close | pin $2k+ | 60-48 | 55.6 | 7.1 | 13.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 66-102 | 39.3 | 1.9 | -13.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 182-201 | 47.5 | 0.5 | -8.4 |  |
| money_delta+money_level | close | pin $2k+ | 37-31 | 54.4 | 10.3 | 11.9 |  |
| money_delta+money_moving | close | pin $2k+ | 95-138 | 40.8 | 1.7 | -10.3 |  |
| money_delta+pin_move | close | pin $2k+ | 51-83 | 38.1 | -4.1 | -22.2 |  |
| money_delta+pin_value | close | pin $2k+ | 28-30 | 48.3 | 2.8 | -7.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-54 | 37.9 | 0.7 | -17.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 93-137 | 40.4 | 1.4 | -10.9 |  |
| money_level+money_moving | close | pin $2k+ | 258-240 | 51.8 | -0.7 | -5.9 |  |
| money_level+pin_move | close | pin $2k+ | 163-136 | 54.5 | -1.4 | -5.5 |  |
| money_level+pin_value | close | pin $2k+ | 87-90 | 49.2 | -0.6 | -9.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-22 | 46.3 | 0.9 | -4.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 254-243 | 51.1 | -1.3 | -6.6 |  |
| money_moving+pin_move | close | pin $2k+ | 163-183 | 47.1 | 0.3 | -7.1 |  |
| money_moving+pin_value | close | pin $2k+ | 91-104 | 46.7 | -0.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 66-100 | 39.8 | 2.4 | -12.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 379-437 | 46.4 | 0.0 | -5.5 |  |
| pin_move+pin_value | close | pin $2k+ | 85-75 | 53.1 | 4.2 | 2.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 51-70 | 42.1 | 3.4 | -6.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 162-186 | 46.6 | -0.3 | -7.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-9 | 52.6 | 6.5 | 2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 91-108 | 45.7 | -1.1 | -2.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 66-102 | 39.3 | 1.9 | -13.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 11-27 | 28.9 | -6.1 | -15.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-19 | 34.5 | 0.5 | -26.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 51-83 | 38.1 | 1.7 | -14.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 120-143 | 45.6 | 7.1 | 3.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 68-114 | 37.4 | 1.3 | -9.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 56-82 | 40.6 | 4.5 | -9.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 57-81 | 41.3 | 3.4 | -6.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 83-97 | 46.1 | 5.9 | 1.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 33-62 | 34.7 | 1.3 | -19.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 51-83 | 38.1 | 1.7 | -14.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 68-116 | 37.0 | 0.9 | -10.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 41-70 | 36.9 | 3.5 | -14.6 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 55-83 | 39.9 | 3.6 | -11.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 36-66 | 35.3 | -1.1 | -18.1 |  |
| money_level+pin_rlm | close | pin $2k+ | 18-17 | 51.4 | 7.4 | 7.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-18 | 43.8 | 1.5 | 14.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 33-48 | 40.7 | 3.3 | -13.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-11 | 54.2 | 10.9 | 44.9 |  |
| follow_move+money_delta | close | pin limit <$1k | 43-54 | 44.3 | -4.8 | -14.9 |  |
| money_level+money_moving | close | pin limit <$1k | 110-117 | 48.5 | -1.4 | -7.3 |  |
| money_level+sharp_gap | close | pin limit <$1k | 105-111 | 48.6 | -1.2 | -6.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 168-185 | 47.6 | -1.8 | -6.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 35-32 | 52.2 | 1.4 | -3.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 22-16 | 57.9 | 9.0 | 20.8 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 49-45 | 52.1 | 2.5 | 3.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 109-120 | 47.6 | -1.8 | -8.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 113-119 | 48.7 | -0.7 | -6.5 |  |
| money_level+pin_move | close | pin limit <$1k | 84-71 | 54.2 | 4.2 | 3.4 |  |
| money_level+pin_value | close | pin limit <$1k | 79-56 | 58.5 | 8.2 | 10.9 |  |
| pin_move+pin_value | close | pin limit <$1k | 69-48 | 59.0 | 9.0 | 15.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 26-15 | 63.4 | 13.9 | 17.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 30-29 | 50.8 | 2.0 | 3.8 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 32-31 | 50.8 | 1.8 | 3.2 |  |
| follow_move+money_level | close | pin limit <$1k | 88-82 | 51.8 | 1.5 | -1.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 99-97 | 50.5 | 1.0 | -3.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 58-39 | 59.8 | 10.0 | 13.5 |  |
| money_moving+pin_move | close | pin limit <$1k | 92-94 | 49.5 | 0.1 | -3.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 64-51 | 55.7 | 6.0 | 9.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 93-94 | 49.7 | 0.4 | -2.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 65-56 | 53.7 | 4.0 | 5.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 69-71 | 49.3 | 0.0 | -5.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 43-46 | 48.3 | -0.7 | -7.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 59-65 | 47.6 | -1.5 | -5.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 11-8 | 57.9 | 10.4 | 33.0 |  |
| money_delta+money_level | close | pin limit <$1k | 27-30 | 47.4 | -2.1 | -9.2 |  |
| money_delta+pin_value | close | pin limit <$1k | 23-12 | 65.7 | 16.5 | 37.4 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 58-63 | 47.9 | -1.1 | -4.5 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 38-44 | 46.3 | -2.5 | -5.9 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-4 | 66.7 | 20.2 | 63.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 31-27 | 53.4 | 5.0 | 10.1 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 54-47 | 53.5 | 4.8 | 11.3 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 56-49 | 53.3 | 4.4 | 6.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 24-10 | 70.6 | 21.6 | 47.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 57-49 | 53.8 | 5.1 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.9 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 20-15 | 57.1 | 7.6 | 9.3 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 16-22 | 42.1 | -6.3 | -19.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 34-40 | 45.9 | -3.1 | -11.6 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 46-41 | 52.9 | 3.8 | 1.6 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 69-62 | 52.7 | 3.7 | 1.5 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 35-36 | 49.3 | 0.4 | -5.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 37-45 | 45.1 | -3.9 | -13.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 64-59 | 52.0 | 3.1 | 0.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 46-41 | 52.9 | 3.8 | 1.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 20-21 | 48.8 | 0.3 | -6.2 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 46-41 | 52.9 | 3.8 | 1.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 36-36 | 50.0 | 1.1 | -4.0 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 69-62 | 52.7 | 3.7 | 1.5 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 7.4 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 28-23 | 54.9 | 5.8 | 6.4 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 21-12 | 63.6 | 14.1 | 21.9 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.8 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.7 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.3 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 57-65 | 46.7 | 10.1 | 24.7 | 0.68 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.2 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.3 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.2 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.2 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.6 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.1 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 51.0 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.8 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.3 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 725-647 | 52.8 | 2.2 | -3.2 | 0.2 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 61-61 | 50.0 | 0.3 | -5.6 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.8 | 46.1 | 0.63 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.8 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.7 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.4 | 59.7 | 0.33 |
| money_level | early | <1k bets | 224-157 | 58.8 | -0.1 | -7.4 | -0.31 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.5 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.5 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.9 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.0 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 182-168 | 52.0 | 2.9 | 3.7 | 0.28 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.9 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.4 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.6 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.3 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 135-116 | 53.8 | 3.3 | 2.5 | 0.22 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.8 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.5 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.3 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.6 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 59-62 | 48.8 | -0.4 | -7.8 | 0.15 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.2 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 54-42 | 56.2 | 6.4 | 6.5 | 0.1 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.6 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -10.8 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.5 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 358-399 | 47.3 | -2.6 | -9.8 | 0.41 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -1.9 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.5 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 26-38 | 40.6 | -9.5 | -17.9 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.8 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.3 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.9 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.7 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.3 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.5 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.0 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.9 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.3 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.8 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.2 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.3 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.5 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -2.9 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.8 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.6 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.0 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.5 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.5 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.8 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.3 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.3 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.8 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.7 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.7 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 55-57 | 49.1 | -4.4 | -6.9 | 1.03 |
| consensus_gap+money_level | early | <1k bets | 55-41 | 57.3 | -6.3 | -11.8 | -0.17 |
| consensus_gap+sharp_gap | early | <1k bets | 40-57 | 41.2 | -9.0 | -11.5 | 0.51 |
| follow_move+money_level | early | <1k bets | 108-53 | 67.1 | 7.2 | -0.8 | -0.01 |
| follow_move+sharp_gap | early | <1k bets | 93-55 | 62.8 | 13.5 | 24.3 | 0.56 |
| money_level+sharp_gap | early | <1k bets | 123-87 | 58.6 | 2.3 | -4.2 | -0.05 |
| follow_move+money_moving | early | <1k bets | 67-44 | 60.4 | 9.2 | 22.8 | 0.51 |
| money_level+money_moving | early | <1k bets | 77-52 | 59.7 | 2.1 | -3.8 | -0.12 |
| money_moving+sharp_gap | early | <1k bets | 80-71 | 53.0 | 4.7 | 9.5 | 0.4 |
| consensus_gap+money_moving | early | <1k bets | 22-26 | 45.8 | -4.4 | -7.9 | 0.69 |
| follow_move+pin_value | early | <1k bets | 18-16 | 52.9 | 3.3 | -0.3 | -0.1 |
| follow_move+rlm_quiet | early | <1k bets | 57-65 | 46.7 | 10.1 | 24.7 | 0.68 |
| money_moving+rlm_quiet | early | <1k bets | 21-20 | 51.2 | 13.5 | 59.0 | 0.92 |
| rlm_quiet+sharp_gap | early | <1k bets | 28-24 | 53.8 | 16.1 | 52.9 | 0.53 |
| follow_move+rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.8 | 46.1 | 0.63 |
| rlm_quiet+rlm_ratio | early | <1k bets | 25-18 | 58.1 | 20.8 | 71.6 | 0.43 |
| rlm_ratio+sharp_gap | early | <1k bets | 36-30 | 54.5 | 15.8 | 46.1 | 0.63 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.1 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.6 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 23-26 | 46.9 | -0.5 | -11.8 | 0.25 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -43.9 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.9 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 15.2 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.4 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -10.0 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 5-6 | 45.5 | 9.3 | 72.6 | 1.1 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.5 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.4 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.4 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.2 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.8 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.3 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 2.0 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 19-12 | 61.3 | 21.2 | 91.3 | 1.14 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 8.3 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.5 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.6 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.5 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.8 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.1 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.7 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.7 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.7 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -40.0 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -0.7 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.2 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 2.9 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.8 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.3 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.9 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -10.0 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -10.0 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.2 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.1 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.8 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.1 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.8 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.5 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.2 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -3.7 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.0 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.7 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.3 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.5 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.4 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.6 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -0.67 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.1 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.3 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.4 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.8 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.5 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.3 | -19.3 | 0.28 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.5 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 27-20 | 57.4 | 8.0 | 7.0 | 0.16 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.8 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.8 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.0 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.2 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 21-20 | 51.2 | 2.1 | -3.4 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.3 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.8 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 19-15 | 55.9 | 6.7 | 5.6 | -0.12 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.8 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.8 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 46.3 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.4 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.8 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.3 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.3 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.6 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.8 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.7 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 37.0 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.2 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.3 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.5 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.5 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.0 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.6 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -17.1 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.5 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.7 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.7 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 117-171 | 40.6 | -2.0 | -7.3 |  |
| rlm_quiet | close | 3k+ bets | 64-73 | 46.7 | 4.0 | -2.7 |  |
| rlm_quiet | close | <1k bets | 37-57 | 39.4 | -3.7 | -14.0 |  |
| rlm_quiet | close | pin $1-2k | 73-94 | 43.7 | -0.5 | -3.8 |  |
| rlm_quiet | close | pin $2k+ | 67-80 | 45.6 | 5.5 | 6.8 |  |
| rlm_quiet | close | pin limit <$1k | 33-35 | 48.5 | 0.7 | -6.4 |  |
| pin_move | close | 1-3k bets | 222-202 | 52.4 | 3.4 | 4.1 |  |
| pin_move | close | 3k+ bets | 86-101 | 46.0 | -4.5 | -13.0 |  |
| pin_move | close | <1k bets | 63-52 | 54.8 | 5.3 | 10.6 |  |
| pin_move | close | pin $1-2k | 167-162 | 50.8 | 1.7 | 2.6 |  |
| pin_move | close | pin $2k+ | 147-143 | 50.7 | 0.8 | -1.8 |  |
| pin_move | close | pin limit <$1k | 57-53 | 51.8 | 2.4 | -0.9 |  |
| money_delta | close | 1-3k bets | 99-133 | 42.7 | -0.2 | -11.7 |  |
| money_delta | close | 3k+ bets | 52-49 | 51.5 | 7.2 | 4.3 |  |
| money_delta | close | <1k bets | 23-42 | 35.4 | -8.2 | -17.5 |  |
| money_delta | close | pin $1-2k | 69-75 | 47.9 | 2.6 | -2.7 |  |
| money_delta | close | pin $2k+ | 46-64 | 41.8 | 1.5 | -10.5 |  |
| money_delta | close | pin limit <$1k | 21-25 | 45.7 | -1.9 | -12.4 |  |
| pin_rlm | close | 1-3k bets | 49-74 | 39.8 | -1.0 | -11.8 |  |
| pin_rlm | close | 3k+ bets | 24-29 | 45.3 | 2.7 | -8.8 |  |
| pin_rlm | close | <1k bets | 16-18 | 47.1 | 4.0 | 17.3 |  |
| pin_rlm | close | pin $1-2k | 43-51 | 45.7 | 2.6 | 7.2 |  |
| pin_rlm | close | pin $2k+ | 30-50 | 37.5 | 0.3 | -18.4 |  |
| pin_rlm | close | pin limit <$1k | 16-20 | 44.4 | -3.2 | -14.8 |  |
| follow_move | close | 1-3k bets | 312-349 | 47.2 | -1.7 | -7.4 |  |
| follow_move | close | 3k+ bets | 137-133 | 50.7 | 1.8 | -4.6 |  |
| follow_move | close | <1k bets | 107-102 | 51.2 | 1.8 | -3.9 |  |
| follow_move | close | pin $1-2k | 185-200 | 48.1 | -0.9 | -5.8 |  |
| follow_move | close | pin $2k+ | 174-169 | 50.7 | 1.2 | -1.6 |  |
| follow_move | close | pin limit <$1k | 72-67 | 51.8 | 2.4 | -1.3 |  |
| rlm_ratio | close | 1-3k bets | 81-123 | 39.7 | -1.8 | -11.9 |  |
| rlm_ratio | close | 3k+ bets | 34-45 | 43.0 | 0.7 | -11.1 |  |
| rlm_ratio | close | <1k bets | 27-31 | 46.6 | 3.7 | 5.4 |  |
| rlm_ratio | close | pin $1-2k | 58-64 | 47.5 | 4.2 | 6.6 |  |
| rlm_ratio | close | pin $2k+ | 28-49 | 36.4 | -0.4 | -19.8 |  |
| rlm_ratio | close | pin limit <$1k | 25-28 | 47.2 | -0.6 | -9.5 |  |
| money_level | close | 1-3k bets | 409-307 | 57.1 | 2.1 | -2.3 |  |
| money_level | close | 3k+ bets | 154-157 | 49.5 | -5.1 | -13.7 |  |
| money_level | close | <1k bets | 140-82 | 63.1 | 7.5 | 2.5 |  |
| money_level | close | pin $1-2k | 219-199 | 52.4 | -1.4 | -8.1 |  |
| money_level | close | pin $2k+ | 203-168 | 54.7 | -1.5 | -8.9 |  |
| money_level | close | pin limit <$1k | 80-68 | 54.1 | 2.5 | 2.3 |  |
| sharp_gap | close | 1-3k bets | 315-363 | 46.5 | -1.3 | -9.4 |  |
| sharp_gap | close | 3k+ bets | 132-164 | 44.6 | -3.1 | -12.8 |  |
| sharp_gap | close | <1k bets | 111-99 | 52.9 | 5.2 | 1.2 |  |
| sharp_gap | close | pin $1-2k | 189-206 | 47.8 | 0.2 | -4.5 |  |
| sharp_gap | close | pin $2k+ | 161-193 | 45.5 | -1.3 | -10.7 |  |
| sharp_gap | close | pin limit <$1k | 65-75 | 46.4 | -2.9 | -11.3 |  |
| money_moving | close | 1-3k bets | 325-358 | 47.6 | -0.4 | -7.5 |  |
| money_moving | close | 3k+ bets | 136-161 | 45.8 | -2.5 | -11.7 |  |
| money_moving | close | <1k bets | 110-98 | 52.9 | 5.4 | 1.5 |  |
| money_moving | close | pin $1-2k | 193-203 | 48.7 | 0.8 | -3.3 |  |
| money_moving | close | pin $2k+ | 166-189 | 46.8 | -0.1 | -8.7 |  |
| money_moving | close | pin limit <$1k | 69-76 | 47.6 | -1.8 | -9.0 |  |
| pin_value | close | 1-3k bets | 164-135 | 54.8 | 5.1 | 6.7 |  |
| pin_value | close | 3k+ bets | 43-64 | 40.2 | -9.9 | -23.9 |  |
| pin_value | close | <1k bets | 42-41 | 50.6 | 2.3 | 0.0 |  |
| pin_value | close | pin $1-2k | 116-117 | 49.8 | 0.3 | -4.1 |  |
| pin_value | close | pin $2k+ | 77-77 | 50.0 | 0.9 | 0.2 |  |
| pin_value | close | pin limit <$1k | 58-47 | 55.2 | 4.8 | 5.1 |  |
| consensus_gap | close | 1-3k bets | 125-90 | 58.1 | 5.2 | 3.7 |  |
| consensus_gap | close | 3k+ bets | 51-50 | 50.5 | -5.2 | -13.4 |  |
| consensus_gap | close | <1k bets | 42-28 | 60.0 | 7.8 | -0.3 |  |
| consensus_gap | close | pin $1-2k | 61-48 | 56.0 | 3.0 | 3.9 |  |
| consensus_gap | close | pin $2k+ | 87-52 | 62.6 | 6.0 | 8.8 |  |
| consensus_gap | close | pin limit <$1k | 15-16 | 48.4 | -0.6 | -7.8 |  |
| follow_move+pin_move | close | 1-3k bets | 152-161 | 48.6 | -0.0 | -4.1 |  |
| money_delta+money_moving | close | 1-3k bets | 81-107 | 43.1 | 1.3 | -9.4 |  |
| money_delta+sharp_gap | close | 1-3k bets | 81-106 | 43.3 | 1.6 | -8.9 |  |
| money_moving+sharp_gap | close | 1-3k bets | 309-349 | 47.0 | -0.9 | -8.2 |  |
| consensus_gap+money_level | close | 1-3k bets | 82-46 | 64.1 | 5.3 | 2.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 117-171 | 40.6 | -2.0 | -7.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 59-79 | 42.8 | -0.4 | -4.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 40-29 | 58.0 | 7.6 | 6.2 |  |
| follow_move+money_level | close | 1-3k bets | 148-120 | 55.2 | 0.2 | -3.9 |  |
| money_level+money_moving | close | 1-3k bets | 222-191 | 53.8 | 1.6 | -2.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 214-191 | 52.8 | 0.8 | -4.2 |  |
| consensus_gap+money_moving | close | 1-3k bets | 45-44 | 50.6 | 0.5 | -5.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 38-18 | 67.9 | 17.8 | 38.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 45-34 | 57.0 | 7.6 | 6.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 45-46 | 49.5 | -0.4 | -7.8 |  |
| follow_move+money_moving | close | 1-3k bets | 168-205 | 45.0 | -2.4 | -9.7 |  |
| follow_move+pin_value | close | 1-3k bets | 57-40 | 58.8 | 8.2 | 20.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 168-208 | 44.7 | -2.7 | -10.6 |  |
| money_level+pin_move | close | 1-3k bets | 107-67 | 61.5 | 8.3 | 11.3 |  |
| money_level+pin_value | close | 1-3k bets | 83-60 | 58.0 | 7.5 | 7.7 |  |
| money_moving+pin_move | close | 1-3k bets | 114-105 | 52.1 | 4.7 | 3.7 |  |
| money_moving+pin_value | close | 1-3k bets | 68-61 | 52.7 | 3.7 | -0.8 |  |
| pin_move+pin_value | close | 1-3k bets | 69-56 | 55.2 | 4.3 | 4.1 |  |
| pin_move+sharp_gap | close | 1-3k bets | 111-111 | 50.0 | 2.8 | -0.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 67-64 | 51.1 | 2.0 | -3.8 |  |
| follow_move+money_delta | close | 1-3k bets | 60-87 | 40.8 | -2.1 | -15.6 |  |
| money_delta+pin_move | close | 1-3k bets | 40-46 | 46.5 | 3.8 | -7.9 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 37-63 | 37.0 | -4.2 | -20.7 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 81-123 | 39.7 | -1.8 | -11.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 57-100 | 36.3 | -4.6 | -14.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 80-117 | 40.6 | -1.0 | -9.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 45-90 | 33.3 | -6.4 | -18.9 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 56-103 | 35.2 | -5.8 | -17.5 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 81-123 | 39.7 | -1.8 | -11.9 |  |
| money_delta+money_level | close | 1-3k bets | 29-24 | 54.7 | 8.9 | 8.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-14 | 41.7 | 2.3 | -12.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 12-9 | 57.1 | 16.1 | 18.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 44-70 | 38.6 | -2.0 | -18.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 8-5 | 61.5 | 18.7 | 35.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 15-14 | 51.7 | 7.3 | 2.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 49-69 | 41.5 | 0.4 | -8.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 49-74 | 39.8 | -1.0 | -11.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 28-25 | 52.8 | 7.2 | 2.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 10-7 | 58.8 | 19.2 | 17.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 43-63 | 40.6 | -0.0 | -9.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 28-40 | 41.2 | 1.5 | -17.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 47-62 | 43.1 | 1.4 | -4.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 45-55 | 45.0 | 3.3 | -0.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 25-50 | 33.3 | -6.1 | -18.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 43-63 | 40.6 | -0.0 | -9.3 |  |
| money_delta+pin_value | close | 1-3k bets | 17-13 | 56.7 | 10.1 | 8.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 16-16 | 50.0 | 2.1 | 27.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 12-10 | 54.5 | 6.3 | 5.0 |  |
| pin_rlm+pin_value | close | 1-3k bets | 9-12 | 42.9 | -5.2 | -16.4 |  |
| money_level+money_moving | close | 3k+ bets | 70-86 | 44.9 | -7.5 | -16.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 65-86 | 43.0 | -8.9 | -18.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 131-159 | 45.2 | -2.7 | -11.9 |  |
| follow_move+money_delta | close | 3k+ bets | 27-30 | 47.4 | 4.1 | -3.4 |  |
| follow_move+money_level | close | 3k+ bets | 51-47 | 52.0 | -4.1 | -15.3 |  |
| follow_move+money_moving | close | 3k+ bets | 72-81 | 47.1 | -0.6 | -10.5 |  |
| follow_move+pin_move | close | 3k+ bets | 71-78 | 47.7 | -2.4 | -9.8 |  |
| follow_move+pin_rlm | close | 3k+ bets | 21-25 | 45.7 | 3.7 | -7.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 34-45 | 43.0 | 0.7 | -11.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 69-81 | 46.0 | -1.0 | -10.1 |  |
| money_delta+money_level | close | 3k+ bets | 10-11 | 47.6 | -1.3 | -1.0 |  |
| money_delta+money_moving | close | 3k+ bets | 40-38 | 51.3 | 7.8 | 4.4 |  |
| money_delta+pin_move | close | 3k+ bets | 18-22 | 45.0 | -1.7 | -13.4 |  |
| money_delta+pin_rlm | close | 3k+ bets | 14-13 | 51.9 | 7.0 | 1.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 17-17 | 50.0 | 8.5 | 3.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-38 | 51.3 | 7.8 | 4.4 |  |
| money_level+pin_move | close | 3k+ bets | 26-41 | 38.8 | -17.8 | -35.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-5 | 16.7 | -34.6 | -67.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -19.5 | -42.3 |  |
| money_moving+pin_move | close | 3k+ bets | 41-57 | 41.8 | -7.1 | -20.4 |  |
| money_moving+pin_rlm | close | 3k+ bets | 24-27 | 47.1 | 4.4 | -5.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 33-44 | 42.9 | 0.4 | -12.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 22-24 | 47.8 | 3.6 | -5.3 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 20-24 | 45.5 | 1.8 | -9.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 39-58 | 40.2 | -8.3 | -22.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 21-25 | 45.7 | 3.7 | -7.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 24-29 | 45.3 | 2.7 | -8.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 34-45 | 43.0 | 0.7 | -11.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 35-29 | 54.7 | -5.5 | -10.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 22-33 | 40.0 | -12.4 | -26.8 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 21-34 | 38.2 | -13.5 | -28.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 64-73 | 46.7 | 4.0 | -2.7 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 36-39 | 48.0 | 4.2 | -0.6 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 20-20 | 50.0 | 9.2 | 4.3 |  |
| money_level+pin_value | close | 3k+ bets | 19-36 | 34.5 | -17.0 | -34.9 |  |
| money_moving+pin_value | close | 3k+ bets | 26-35 | 42.6 | -7.9 | -19.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-37 | 41.3 | -9.5 | -22.1 |  |
| consensus_gap+follow_move | close | 3k+ bets | 22-20 | 52.4 | -1.8 | -10.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 15-17 | 46.9 | -3.5 | -11.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 37-44 | 45.7 | 2.8 | -7.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 38-44 | 46.3 | 3.6 | -5.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 16-21 | 43.2 | 2.5 | -11.7 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 27-36 | 42.9 | 1.6 | -10.5 |  |
| pin_move+pin_value | close | 3k+ bets | 26-32 | 44.8 | -5.4 | -15.2 |  |
| follow_move+pin_value | close | 3k+ bets | 21-24 | 46.7 | -3.0 | -11.7 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-5 | 54.5 | 9.6 | 12.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 21-19 | 52.5 | -1.6 | -7.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 8-8 | 50.0 | 5.2 | -5.2 |  |
| money_delta+pin_value | close | 3k+ bets | 11-7 | 61.1 | 8.9 | 16.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 10-11 | 47.6 | -1.2 | -9.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-6 | 45.5 | -0.6 | -13.5 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 4-6 | 40.0 | -2.6 | -23.6 |  |
| pin_rlm+pin_value | close | 3k+ bets | 9-6 | 60.0 | 9.4 | 13.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 7-5 | 58.3 | 9.1 | 10.8 |  |
| consensus_gap+money_level | close | <1k bets | 33-9 | 78.6 | 19.0 | 17.3 |  |
| consensus_gap+money_moving | close | <1k bets | 16-11 | 59.3 | 9.0 | 4.6 |  |
| consensus_gap+pin_value | close | <1k bets | 13-13 | 50.0 | 3.0 | 7.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-12 | 58.6 | 8.4 | 2.2 |  |
| follow_move+pin_move | close | <1k bets | 47-39 | 54.7 | 5.0 | 12.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 37-57 | 39.4 | -3.7 | -14.0 |  |
| money_level+money_moving | close | <1k bets | 73-43 | 62.9 | 10.4 | 7.0 |  |
| money_level+pin_value | close | <1k bets | 24-21 | 53.3 | 4.3 | 0.2 |  |
| money_level+sharp_gap | close | <1k bets | 74-44 | 62.7 | 9.9 | 6.3 |  |
| money_moving+pin_value | close | <1k bets | 20-18 | 52.6 | 5.6 | 9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 108-96 | 52.9 | 5.5 | 2.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 19-16 | 54.3 | 8.2 | 31.4 |  |
| pin_value+sharp_gap | close | <1k bets | 20-18 | 52.6 | 5.6 | 9.3 |  |
| follow_move+money_moving | close | <1k bets | 58-45 | 56.3 | 9.2 | 12.1 |  |
| follow_move+sharp_gap | close | <1k bets | 57-45 | 55.9 | 8.7 | 12.3 |  |
| money_level+pin_move | close | <1k bets | 35-26 | 57.4 | 5.1 | 4.8 |  |
| money_moving+rlm_quiet | close | <1k bets | 25-24 | 51.0 | 9.3 | 17.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 25-23 | 52.1 | 10.1 | 19.7 |  |
| follow_move+money_delta | close | <1k bets | 14-24 | 36.8 | -8.1 | -23.1 |  |
| follow_move+pin_rlm | close | <1k bets | 14-16 | 46.7 | 3.0 | 20.5 |  |
| follow_move+pin_value | close | <1k bets | 14-10 | 58.3 | 9.6 | 11.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 27-31 | 46.6 | 3.7 | 5.4 |  |
| money_delta+money_moving | close | <1k bets | 17-32 | 34.7 | -6.1 | -14.0 |  |
| money_delta+pin_move | close | <1k bets | 5-14 | 26.3 | -18.8 | -36.4 |  |
| money_delta+pin_rlm | close | <1k bets | 4-13 | 23.5 | -17.6 | -39.9 |  |
| money_delta+pin_value | close | <1k bets | 6-2 | 75.0 | 29.2 | 88.1 |  |
| money_delta+rlm_quiet | close | <1k bets | 9-15 | 37.5 | -4.6 | -17.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 9-18 | 33.3 | -8.3 | -26.8 |  |
| money_delta+sharp_gap | close | <1k bets | 17-32 | 34.7 | -6.1 | -14.0 |  |
| money_moving+pin_move | close | <1k bets | 35-29 | 54.7 | 7.7 | 18.0 |  |
| money_moving+pin_rlm | close | <1k bets | 16-18 | 47.1 | 4.0 | 17.3 |  |
| money_moving+rlm_ratio | close | <1k bets | 27-31 | 46.6 | 3.7 | 5.4 |  |
| pin_move+pin_rlm | close | <1k bets | 16-15 | 51.6 | 7.5 | 28.7 |  |
| pin_move+pin_value | close | <1k bets | 20-18 | 52.6 | 3.3 | -0.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 14-14 | 50.0 | 5.5 | 29.1 |  |
| pin_move+sharp_gap | close | <1k bets | 35-29 | 54.7 | 7.7 | 18.0 |  |
| pin_rlm+pin_value | close | <1k bets | 5-2 | 71.4 | 24.3 | 36.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 12-8 | 60.0 | 18.9 | 61.6 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 14-16 | 46.7 | 3.0 | 20.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 16-18 | 47.1 | 4.0 | 17.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 6-4 | 60.0 | 11.4 | 15.3 |  |
| pin_value+rlm_ratio | close | <1k bets | 3-2 | 60.0 | 12.3 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 21-21 | 50.0 | 8.9 | 18.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 27-31 | 46.6 | 3.7 | 5.4 |  |
| consensus_gap+follow_move | close | <1k bets | 12-2 | 85.7 | 28.4 | 39.2 |  |
| consensus_gap+pin_move | close | <1k bets | 6-4 | 60.0 | 8.8 | 8.3 |  |
| follow_move+money_level | close | <1k bets | 53-26 | 67.1 | 10.6 | 10.6 |  |
| money_delta+money_level | close | <1k bets | 3-7 | 30.0 | -15.8 | -35.4 |  |
| money_level+pin_rlm | close | <1k bets | 3-7 | 30.0 | -18.3 | -43.5 |  |
| money_level+rlm_ratio | close | <1k bets | 5-8 | 38.5 | -8.5 | -27.2 |  |
| consensus_gap+money_delta | close | <1k bets | 4-3 | 57.1 | 13.3 | 58.7 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 52.3 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-2 | 33.3 | -3.6 | -36.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 56.2 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 51-54 | 48.6 | 5.1 | 0.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 51-54 | 48.6 | 5.1 | 0.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 185-197 | 48.4 | 0.7 | -3.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 24-13 | 64.9 | 12.0 | 15.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 38-26 | 59.4 | 1.9 | -3.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 20-24 | 45.5 | -3.5 | -7.6 |  |
| consensus_gap+pin_move | close | pin $1-2k | 24-16 | 60.0 | 9.6 | 20.9 |  |
| consensus_gap+pin_value | close | pin $1-2k | 31-27 | 53.4 | 4.3 | 6.6 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 20-24 | 45.5 | -3.5 | -6.9 |  |
| follow_move+money_level | close | pin $1-2k | 85-73 | 53.8 | 0.1 | -5.0 |  |
| follow_move+money_moving | close | pin $1-2k | 110-113 | 49.3 | 1.9 | 0.9 |  |
| follow_move+pin_move | close | pin $1-2k | 113-132 | 46.1 | -2.4 | -5.1 |  |
| follow_move+pin_value | close | pin $1-2k | 43-42 | 50.6 | 1.0 | -4.2 |  |
| follow_move+sharp_gap | close | pin $1-2k | 111-115 | 49.1 | 1.6 | 0.5 |  |
| money_level+money_moving | close | pin $1-2k | 118-113 | 51.1 | -0.2 | -6.6 |  |
| money_level+pin_move | close | pin $1-2k | 72-66 | 52.2 | -0.1 | -4.4 |  |
| money_level+pin_value | close | pin $1-2k | 60-54 | 52.6 | 2.5 | -2.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 114-114 | 50.0 | -1.0 | -8.0 |  |
| money_moving+pin_move | close | pin $1-2k | 90-85 | 51.4 | 3.5 | 7.2 |  |
| money_moving+pin_value | close | pin $1-2k | 51-49 | 51.0 | 2.5 | -0.2 |  |
| pin_move+pin_value | close | pin $1-2k | 48-54 | 47.1 | -3.3 | -11.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 89-91 | 49.4 | 1.9 | 3.5 |  |
| pin_value+sharp_gap | close | pin $1-2k | 51-49 | 51.0 | 2.5 | -0.2 |  |
| follow_move+money_delta | close | pin $1-2k | 43-50 | 46.2 | 1.1 | -7.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 73-94 | 43.7 | -0.5 | -3.8 |  |
| money_delta+pin_move | close | pin $1-2k | 34-31 | 52.3 | 7.2 | 5.1 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 26-36 | 41.9 | -1.8 | -15.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 52-59 | 46.8 | 2.0 | 7.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 40-44 | 47.6 | 4.3 | 13.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 58-64 | 47.5 | 4.2 | 6.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 43-45 | 48.9 | 5.0 | 14.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 41-41 | 50.0 | 6.0 | 18.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 27-34 | 44.3 | 1.9 | 13.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 40-44 | 47.6 | 4.3 | 13.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 43-51 | 45.7 | 2.6 | 7.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 35-46 | 43.2 | 1.0 | 5.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 45-53 | 45.9 | 2.7 | 6.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 58-64 | 47.5 | 4.2 | 6.6 |  |
| money_delta+money_level | close | pin $1-2k | 17-14 | 54.8 | 7.3 | 7.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 24-26 | 48.0 | 5.9 | -1.7 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 30-34 | 46.9 | 4.2 | -5.0 |  |
| money_level+pin_rlm | close | pin $1-2k | 10-11 | 47.6 | 2.7 | -5.3 |  |
| money_level+rlm_ratio | close | pin $1-2k | 16-13 | 55.2 | 9.4 | 7.4 |  |
| money_moving+pin_rlm | close | pin $1-2k | 43-46 | 48.3 | 4.7 | 13.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 58-60 | 49.2 | 5.5 | 10.3 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 45-53 | 45.9 | 2.8 | 6.4 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 7-5 | 58.3 | 15.6 | 15.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 15-19 | 44.1 | -4.1 | -14.2 |  |
| money_delta+pin_value | close | pin $1-2k | 14-10 | 58.3 | 12.1 | 27.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 7-3 | 70.0 | 28.7 | 75.5 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 6-2 | 75.0 | 31.7 | 50.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 10-9 | 52.6 | 3.9 | 2.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 11-8 | 57.9 | 10.1 | 12.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 5-2 | 71.4 | 25.3 | 44.9 |  |
| follow_move+pin_move | close | pin $2k+ | 118-112 | 51.3 | 1.4 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 61-34 | 64.2 | 3.5 | 0.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 67-80 | 45.6 | 5.5 | 6.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 48-56 | 46.2 | 4.7 | 1.7 |  |
| money_level+money_moving | close | pin $2k+ | 108-107 | 50.2 | -1.7 | -8.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 104-109 | 48.8 | -3.0 | -10.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 161-188 | 46.1 | -0.6 | -9.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 30-23 | 56.6 | 7.6 | 6.2 |  |
| follow_move+money_level | close | pin $2k+ | 74-57 | 56.5 | -1.8 | -9.1 |  |
| follow_move+money_moving | close | pin $2k+ | 78-96 | 44.8 | -1.8 | -13.9 |  |
| follow_move+sharp_gap | close | pin $2k+ | 74-96 | 43.5 | -2.9 | -15.5 |  |
| money_level+pin_move | close | pin $2k+ | 62-47 | 56.9 | -0.4 | -4.7 |  |
| money_moving+pin_move | close | pin $2k+ | 67-76 | 46.9 | -0.1 | -9.2 |  |
| pin_move+sharp_gap | close | pin $2k+ | 66-78 | 45.8 | -1.1 | -10.6 |  |
| money_delta+money_level | close | pin $2k+ | 13-10 | 56.5 | 12.5 | 19.3 |  |
| money_delta+money_moving | close | pin $2k+ | 39-58 | 40.2 | 0.7 | -13.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 39-58 | 40.2 | 0.7 | -13.2 |  |
| consensus_gap+money_moving | close | pin $2k+ | 33-32 | 50.8 | -1.5 | -4.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 32-33 | 49.2 | -3.0 | -6.3 |  |
| money_level+pin_value | close | pin $2k+ | 33-40 | 45.2 | -4.9 | -16.1 |  |
| money_moving+pin_value | close | pin $2k+ | 35-40 | 46.7 | -2.5 | -12.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 35-43 | 44.9 | -4.8 | -16.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 7-7 | 50.0 | 6.5 | 6.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 3-8 | 27.3 | -18.8 | -46.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 30-48 | 38.5 | 1.3 | -16.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 30-50 | 37.5 | 0.3 | -18.4 |  |
| follow_move+money_delta | close | pin $2k+ | 21-38 | 35.6 | -3.6 | -24.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 28-49 | 36.4 | -0.4 | -19.8 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 14-30 | 31.8 | -4.9 | -31.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 28-48 | 36.8 | 0.2 | -18.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 28-49 | 36.4 | -0.4 | -19.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 5-9 | 35.7 | -8.1 | -31.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 31-16 | 66.0 | 9.4 | 12.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 34-19 | 64.2 | 10.6 | 20.4 |  |
| follow_move+pin_value | close | pin $2k+ | 27-17 | 61.4 | 10.5 | 36.9 |  |
| pin_move+pin_value | close | pin $2k+ | 39-30 | 56.5 | 5.7 | 5.9 |  |
| follow_move+pin_rlm | close | pin $2k+ | 24-41 | 36.9 | 1.1 | -18.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 24-41 | 36.9 | 1.1 | -18.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 9-4 | 69.2 | 20.4 | 105.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 30-46 | 39.5 | 1.8 | -12.7 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 29-46 | 38.7 | 0.7 | -15.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 17-28 | 37.8 | 0.3 | -18.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 21-37 | 36.2 | 1.3 | -17.5 |  |
| money_delta+pin_move | close | pin $2k+ | 20-37 | 35.1 | -6.6 | -29.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 15-30 | 33.3 | -4.6 | -30.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 26-36 | 41.9 | 3.7 | -9.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 24-33 | 42.1 | 4.2 | -9.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 20-34 | 37.0 | 1.9 | -17.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 6-4 | 60.0 | 14.5 | 24.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-6 | 50.0 | 8.6 | 6.1 |  |
| money_delta+pin_value | close | pin $2k+ | 10-8 | 55.6 | 4.6 | 5.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-5 | 50.0 | 9.1 | 9.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 6-2 | 75.0 | 24.6 | 41.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 8-5 | 61.5 | 11.8 | 16.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 8-5 | 61.5 | 13.3 | 17.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 7-7 | 50.0 | -2.0 | -5.6 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 8-12 | 40.0 | -8.2 | -23.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 13-14 | 48.1 | -1.5 | -8.6 |  |
| follow_move+money_level | close | pin limit <$1k | 34-28 | 54.8 | 3.9 | 3.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 44-47 | 48.4 | -0.7 | -7.4 |  |
| follow_move+pin_value | close | pin limit <$1k | 22-16 | 57.9 | 7.8 | 10.1 |  |
| money_level+money_moving | close | pin limit <$1k | 41-41 | 50.0 | -0.8 | -4.7 |  |
| money_level+pin_value | close | pin limit <$1k | 33-24 | 57.9 | 6.2 | 9.9 |  |
| money_moving+pin_value | close | pin limit <$1k | 28-26 | 51.9 | 1.8 | -1.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 39-37 | 51.3 | 2.3 | -1.6 |  |
| money_level+pin_move | close | pin limit <$1k | 34-24 | 58.6 | 7.9 | 11.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 64-72 | 47.1 | -2.3 | -10.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 28-23 | 54.9 | 4.8 | 4.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 33-35 | 48.5 | 0.7 | -6.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 33-33 | 50.0 | 0.9 | -4.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 4-2 | 66.7 | 20.9 | 28.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 7-6 | 53.8 | 5.6 | 2.9 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-2 | 50.0 | 6.3 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 11.7 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 5.0 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 8-13 | 38.1 | -10.0 | -27.2 |  |
| follow_move+money_delta | close | pin limit <$1k | 12-17 | 41.4 | -6.1 | -20.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 14-19 | 42.4 | -5.2 | -18.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 25-28 | 47.2 | -0.6 | -9.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 43-46 | 48.3 | -0.7 | -7.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 16-20 | 44.4 | -3.1 | -14.6 |  |
| money_delta+pin_move | close | pin limit <$1k | 9-14 | 39.1 | -8.1 | -25.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 7-10 | 41.2 | -5.6 | -20.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 7-5 | 58.3 | 12.0 | 12.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 10-15 | 40.0 | -7.3 | -22.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 16-20 | 44.4 | -3.1 | -14.6 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 16-20 | 44.4 | -3.2 | -14.8 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 18-20 | 47.4 | -0.2 | -8.7 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 24-27 | 47.1 | -0.7 | -9.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 16-20 | 44.4 | -3.2 | -14.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 14-19 | 42.4 | -5.2 | -18.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 14-19 | 42.4 | -5.2 | -18.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 30-32 | 48.4 | -0.6 | -7.5 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 6-11 | 35.3 | -11.7 | -31.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 14-19 | 42.4 | -5.2 | -18.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 16-20 | 44.4 | -3.2 | -14.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 15-18 | 45.5 | -1.9 | -12.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 18-20 | 47.4 | -0.2 | -8.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 25-28 | 47.2 | -0.6 | -9.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 10-4 | 71.4 | 23.1 | 35.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 8-8 | 50.0 | 2.0 | -4.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 5-7 | 41.7 | -6.4 | -20.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 27-28 | 49.1 | -0.9 | -6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 37-40 | 48.1 | -2.8 | -8.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 5-6 | 45.5 | -2.3 | -13.3 |  |
| money_delta+money_level | close | pin limit <$1k | 2-11 | 15.4 | -32.3 | -70.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -2.3 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 7-9 | 43.8 | -4.5 | -16.2 |  |
| rlm_quiet | early | <1k bets | 30-37 | 44.8 | 6.6 | 27.3 | 1.05 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 18.4 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.4 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -16.0 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -31.2 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.8 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.5 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 331-324 | 50.5 | 1.5 | -1.6 | 0.2 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 5.7 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 14-22 | 38.9 | -9.3 | -23.5 | -0.08 |
| rlm_ratio | early | <1k bets | 13-17 | 43.3 | 2.6 | 51.8 | 0.67 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 29.7 | 37.6 | -0.43 |
| money_level | early | <1k bets | 84-68 | 55.3 | -3.0 | -12.0 | -0.54 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -23.2 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 11.1 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 66-70 | 48.5 | -1.5 | 2.3 | 0.18 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -37.3 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 13.8 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 57-47 | 54.8 | 5.8 | 17.0 | 0.53 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -56.2 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.5 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 23-23 | 50.0 | 0.3 | -5.4 | 0.19 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -15.3 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 18-12 | 60.0 | 9.7 | 13.7 | 0.14 |
| consensus_gap | early | <1k bets | 183-163 | 52.9 | 0.6 | -3.8 | 0.46 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 11.0 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 8-4 | 66.7 | 16.3 | 26.7 | 0.08 |
| follow_move+money_level | early | <1k bets | 32-20 | 61.5 | 3.6 | -8.2 | -0.01 |
| follow_move+sharp_gap | early | <1k bets | 30-28 | 51.7 | 3.8 | 25.5 | 0.66 |
| money_level+sharp_gap | early | <1k bets | 44-40 | 52.4 | -3.9 | -13.5 | -0.36 |
| follow_move+money_moving | early | <1k bets | 26-21 | 55.3 | 7.7 | 39.9 | 0.74 |
| money_level+money_moving | early | <1k bets | 28-18 | 60.9 | 4.8 | 2.1 | 0.19 |
| consensus_gap+money_level | early | <1k bets | 28-20 | 58.3 | -3.6 | -12.3 | -0.69 |
| follow_move+rlm_quiet | early | <1k bets | 30-37 | 44.8 | 6.6 | 27.3 | 1.05 |
| follow_move+rlm_ratio | early | <1k bets | 13-17 | 43.3 | 2.6 | 51.8 | 0.67 |
| rlm_quiet+rlm_ratio | early | <1k bets | 11-11 | 50.0 | 10.9 | 88.2 | 0.81 |
| rlm_quiet+sharp_gap | early | <1k bets | 12-14 | 46.2 | 6.3 | 66.6 | 1.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 13-17 | 43.3 | 2.6 | 51.8 | 0.67 |
| consensus_gap+follow_move | early | <1k bets | 29-24 | 54.7 | -0.1 | 7.1 | 1.23 |
| money_moving+rlm_quiet | early | <1k bets | 12-12 | 50.0 | 10.8 | 80.2 | 1.26 |
| money_moving+rlm_ratio | early | <1k bets | 10-7 | 58.8 | 18.9 | 126.9 | 1.78 |
| money_moving+sharp_gap | early | <1k bets | 34-31 | 52.3 | 5.1 | 27.3 | 0.7 |
| consensus_gap+money_moving | early | <1k bets | 12-7 | 63.2 | 10.7 | 47.8 | 1.34 |
| consensus_gap+sharp_gap | early | <1k bets | 18-19 | 48.6 | -6.5 | -0.1 | -0.29 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -20.3 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -10.8 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.0 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.6 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.5 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.0 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.5 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 5-5 | 50.0 | 0.8 | -4.1 | -0.3 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -6.2 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 10-3 | 76.9 | 28.0 | 45.4 | -0.15 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -14.1 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -4.2 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -22.0 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.4 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -35.4 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.4 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.4 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.1 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.1 | 326.7 | 1.33 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 2.3 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -46.9 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 18.4 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -56.1 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -34.6 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -56.2 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 28.1 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -26.9 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -68.4 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 22.8 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -14.6 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | -1.8 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -1.8 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 68.4 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 56.2 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -13.6 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 5-3 | 62.5 | 13.6 | 19.9 | -0.38 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.2 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 14.6 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 28.0 | 48.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 25.4 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.4 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 12.7 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -28.1 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 15.1 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.3 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.1 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -15.0 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 52.3 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 12.1 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 29.7 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.7 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 29.7 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 16.0 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.4 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -1.1 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 29.7 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.4 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 2.3 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -47.7 | -100.0 | 1.0 |
