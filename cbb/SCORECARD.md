# CBB scorecard

Generated 2026-11-29 20:57 UTC. 1108 graded games (51 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 424 on or after it (forward).**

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
sample ran **46.1% favourites** (n=1107) and **50.5% overs** (n=1108) and **70.7% moneyline favourites** (n=980).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=424 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 30-38 | 44.1 | 39.5 | 4.7 | +17.32 | 25.5 | 1.05 | 52.9 | no edge shown yet |
| pin_move | both | 9-20 | 31.0 | 50.7 | -19.6 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 38.2 | 6.2 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 369-360 | 50.6 | 49.1 | 1.5 | -15.22 | -2.1 | 0.12 | 40.1 | no edge shown yet |
| rlm_ratio | both | 13-17 | 43.3 | 41.8 | 1.6 | +15.53 | 51.8 | 0.67 | 56.7 | no edge shown yet |
| money_level | both | 85-68 | 55.6 | 57.3 | -1.8 | -17.4 | -11.4 | -0.55 | 32.7 | no edge shown yet |
| sharp_gap | both | 67-70 | 48.9 | 50.0 | -1.1 | +3.99 | 2.9 | 0.17 | 44.5 | no edge shown yet |
| money_moving | both | 58-47 | 55.2 | 49.2 | 6.0 | +18.53 | 17.7 | 0.51 | 49.5 | no edge shown yet |
| pin_value | both | 24-24 | 50.0 | 49.4 | 0.6 | -2.63 | -5.5 | 0.21 | 39.6 | no edge shown yet |
| consensus_gap | both | 207-181 | 53.4 | 52.2 | 1.1 | -13.65 | -3.5 | 0.44 | 48.5 | no edge shown yet |
| follow_move+money_level | both | 32-20 | 61.5 | 57.1 | 4.4 | -4.24 | -8.2 | -0.01 | 34.6 | no edge shown yet |
| follow_move+sharp_gap | both | 30-28 | 51.7 | 48.2 | 3.5 | +14.77 | 25.5 | 0.66 | 46.6 | no edge shown yet |
| money_level+sharp_gap | both | 45-40 | 52.9 | 55.6 | -2.6 | -10.5 | -12.4 | -0.37 | 36.5 | no edge shown yet |
| follow_move+money_moving | both | 26-21 | 55.3 | 48.0 | 7.4 | +18.77 | 39.9 | 0.74 | 46.8 | no edge shown yet |
| money_level+money_moving | both | 29-18 | 61.7 | 55.3 | 6.4 | +1.84 | 3.9 | 0.16 | 42.6 | no edge shown yet |
| consensus_gap+money_level | both | 28-20 | 58.3 | 60.8 | -2.5 | -5.89 | -12.3 | -0.69 | 29.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 30-38 | 44.1 | 39.5 | 4.7 | +17.32 | 25.5 | 1.05 | 52.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-17 | 43.3 | 41.8 | 1.6 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 11-11 | 50.0 | 40.2 | 9.8 | +19.41 | 88.2 | 0.81 | 54.5 | keep collecting (22/30) |
| rlm_quiet+sharp_gap | both | 12-14 | 46.2 | 40.9 | 5.3 | +17.31 | 66.6 | 1.08 | 53.8 | keep collecting (26/30) |
| rlm_ratio+sharp_gap | both | 13-17 | 43.3 | 41.8 | 1.6 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 30-24 | 55.6 | 55.0 | 0.6 | +3.55 | 6.6 | 0.89 | 57.4 | no edge shown yet |
| money_moving+rlm_quiet | both | 12-12 | 50.0 | 40.3 | 9.7 | +19.24 | 80.2 | 1.26 | 54.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | both | 10-7 | 58.8 | 41.0 | 17.8 | +21.57 | 126.9 | 1.78 | 70.6 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 35-31 | 53.0 | 47.6 | 5.4 | +18.62 | 28.2 | 0.68 | 53.0 | no edge shown yet |
| consensus_gap+money_moving | both | 12-7 | 63.2 | 52.3 | 10.8 | +9.08 | 47.8 | 1.34 | 63.2 | keep collecting (19/30) |
| consensus_gap+sharp_gap | both | 18-19 | 48.6 | 54.7 | -6.0 | -0.02 | -0.1 | -0.29 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 46.0 | -21.0 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.5 | -14.1 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 39.2 | 20.8 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 40.8 | -15.8 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 38.2 | 6.2 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 39.2 | 20.8 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 38.2 | 6.2 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 5-5 | 50.0 | 49.2 | 0.8 | -0.41 | -4.1 | -0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 55.9 | -5.9 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 10-3 | 76.9 | 48.7 | 28.2 | +5.9 | 45.4 | -0.15 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 47.2 | -13.8 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.3 | 3.8 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 49.9 | -23.2 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.4 | 13.3 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.5 | -21.2 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 40.8 | 59.2 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.5 | -45.5 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 33.2 | 33.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 2-1 | 66.7 | 33.2 | 33.5 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 17-25 | 40.5 | 34.0 | 6.5 | +18.41 | 43.8 | 1.25 | 50.0 | DROP: below break-even |
| rlm_quiet | total | 13-13 | 50.0 | 48.3 | 1.7 | -1.09 | -4.2 | 0.73 | 57.7 | keep collecting (26/30) |
| pin_move | moneyline | 1-4 | 20.0 | 60.1 | -40.1 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 46.6 | -34.1 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.8 | -6.0 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 33.2 | 0.2 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 48.3 | 18.3 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 146-124 | 54.1 | 47.5 | 6.6 | +15.35 | 5.7 | -0.13 | 38.1 | no edge shown yet |
| follow_move | spread | 89-96 | 48.1 | 51.0 | -2.9 | -13.5 | -7.3 | 0.04 | 31.4 | no edge shown yet |
| follow_move | total | 134-140 | 48.9 | 49.5 | -0.6 | -17.07 | -6.2 | 0.43 | 47.8 | no edge shown yet |
| rlm_ratio | moneyline | 7-11 | 38.9 | 36.9 | 2.0 | +16.08 | 89.3 | 0.34 | 44.4 | keep collecting (18/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 47-34 | 58.0 | 62.7 | -4.7 | -17.9 | -22.1 | -0.72 | 32.1 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 37-33 | 52.9 | 51.3 | 1.5 | +0.55 | 0.8 | -0.41 | 32.9 | no edge shown yet |
| sharp_gap | moneyline | 32-39 | 45.1 | 49.8 | -4.7 | +3.25 | 4.6 | -0.08 | 46.5 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 56.8 | -56.8 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 35-29 | 54.7 | 50.1 | 4.6 | +2.74 | 4.3 | 0.36 | 40.6 | no edge shown yet |
| money_moving | moneyline | 27-24 | 52.9 | 48.3 | 4.6 | +13.27 | 26.0 | 0.73 | 56.9 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 56.8 | -56.8 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 31-21 | 59.6 | 49.7 | 9.9 | +7.26 | 14.0 | 0.21 | 40.4 | no edge shown yet |
| pin_value | moneyline | 0-2 | 0.0 | 66.8 | -66.8 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 11-13 | 45.8 | 47.2 | -1.3 | -3.42 | -14.3 | 0.17 | 29.2 | keep collecting (24/30) |
| pin_value | total | 13-9 | 59.1 | 50.3 | 8.8 | +2.79 | 12.7 | 0.09 | 45.5 | keep collecting (22/30) |
| consensus_gap | moneyline | 100-92 | 52.1 | 55.3 | -3.2 | -19.95 | -10.4 | 0.42 | 51.0 | no edge shown yet |
| consensus_gap | spread | 43-27 | 61.4 | 47.9 | 13.6 | +10.53 | 15.0 | 0.37 | 41.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap | total | 64-62 | 50.8 | 50.1 | 0.7 | -4.23 | -3.4 | 0.5 | 48.4 | no edge shown yet |
| consensus_gap+money_level | moneyline | 23-15 | 60.5 | 63.3 | -2.8 | -5.39 | -14.2 | -0.79 | 31.6 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 17-25 | 40.5 | 34.0 | 6.5 | +18.41 | 43.8 | 1.25 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 7-11 | 38.9 | 36.9 | 2.0 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-14 | 50.0 | 46.4 | 3.6 | +14.18 | 50.6 | 0.48 | 39.3 | keep collecting (28/30) |
| rlm_quiet+rlm_ratio | moneyline | 6-8 | 42.9 | 35.6 | 7.3 | +17.86 | 127.6 | 0.92 | 50.0 | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 6-9 | 40.0 | 35.4 | 4.6 | +16.86 | 112.4 | 1.21 | 53.3 | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 7-11 | 38.9 | 36.9 | 2.0 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 20-11 | 64.5 | 59.2 | 5.3 | +7.46 | 24.1 | 0.57 | 48.4 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-5 | 61.5 | 53.9 | 7.7 | +7.4 | 56.9 | 1.65 | 61.5 | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 14-12 | 53.8 | 56.5 | -2.6 | +3.38 | 13.0 | -0.46 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | moneyline | 13-8 | 61.9 | 60.4 | 1.5 | -2.7 | -12.9 | 0.46 | 47.6 | keep collecting (21/30) |
| money_level+sharp_gap | moneyline | 22-21 | 51.2 | 59.8 | -8.6 | -12.33 | -28.7 | -0.77 | 34.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 14-18 | 43.8 | 44.7 | -1.0 | +12.53 | 39.2 | 0.96 | 65.6 | no edge shown yet |
| follow_move+money_level | moneyline | 19-8 | 70.4 | 63.1 | 7.3 | -4.14 | -15.3 | -0.39 | 22.2 | keep collecting (27/30) |
| follow_move+money_moving | moneyline | 15-10 | 60.0 | 46.6 | 13.4 | +19.69 | 78.8 | 0.72 | 44.0 | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-8 | 46.7 | 35.4 | 11.3 | +18.65 | 124.3 | 1.75 | 60.0 | keep collecting (15/30) |
| money_moving+rlm_ratio | moneyline | 6-5 | 54.5 | 36.2 | 18.3 | +19.93 | 181.2 | 1.75 | 63.6 | keep collecting (11/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 66.8 | -66.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 66.8 | -66.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 66.8 | -66.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | moneyline | 1-3 | 25.0 | 41.6 | -16.6 | -1.78 | -44.5 | -1.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 33.2 | 0.2 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 33.2 | 0.2 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 33.2 | -33.2 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 33.2 | 33.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 33.2 | 33.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 33.2 | 33.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 2-1 | 66.7 | 33.2 | 33.5 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 0-1 | 0.0 | 33.2 | -33.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 66.8 | -66.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 66.8 | -66.8 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 33.2 | 66.8 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 56.8 | -56.8 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-2 | 33.3 | 47.7 | -14.4 | -1.09 | -36.4 | -0.33 | 0.0 | keep collecting (3/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 45.9 | -45.9 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 45.9 | 34.1 | +2.41 | 48.1 | -0.4 | 0.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 47.7 | -14.4 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 2.5 | 100.0 | keep collecting (2/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 43.2 | 56.8 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 56.8 | -56.8 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 12-11 | 52.2 | 50.8 | 1.4 | -0.05 | -0.2 | 0.26 | 47.8 | keep collecting (23/30) |
| follow_move+sharp_gap | total | 16-13 | 55.2 | 49.6 | 5.6 | +1.59 | 5.5 | 0.69 | 51.7 | keep collecting (29/30) |
| money_level+sharp_gap | total | 23-18 | 56.1 | 51.1 | 5.0 | +2.83 | 6.9 | -0.07 | 36.6 | no edge shown yet |
| follow_move+money_moving | total | 11-10 | 52.4 | 49.1 | 3.2 | +0.08 | 0.4 | 0.57 | 47.6 | keep collecting (21/30) |
| money_level+money_moving | total | 16-9 | 64.0 | 51.0 | 13.0 | +5.54 | 22.2 | -0.28 | 36.0 | keep collecting (25/30) |
| follow_move+rlm_quiet | total | 13-13 | 50.0 | 48.3 | 1.7 | -1.09 | -4.2 | 0.73 | 57.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 48.3 | 14.2 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 5-4 | 55.6 | 48.3 | 7.2 | +0.59 | 6.5 | 0.44 | 44.4 | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 48.3 | 31.7 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 21-11 | 65.6 | 49.9 | 15.7 | +8.09 | 25.3 | 0.25 | 37.5 | no edge shown yet |
| follow_move+pin_move | total | 3-5 | 37.5 | 49.2 | -11.7 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 9-12 | 42.9 | 49.1 | -6.3 | -3.82 | -18.2 | 1.19 | 66.7 | keep collecting (21/30) |
| consensus_gap+money_level | total | 5-5 | 50.0 | 51.3 | -1.3 | -0.49 | -4.9 | -0.3 | 20.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-7 | 36.4 | 50.5 | -14.1 | -3.4 | -30.9 | 0.09 | 36.4 | keep collecting (11/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 48.3 | 18.3 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 48.3 | 18.3 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 1-2 | 33.3 | 48.3 | -15.0 | -1.09 | -36.4 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_value | total | 4-3 | 57.1 | 49.8 | 7.4 | +0.68 | 9.7 | -0.29 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 6-2 | 75.0 | 50.4 | 24.6 | +3.5 | 43.7 | 0.0 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 51.7 | -26.7 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 51.1 | 15.6 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.2 | -5.7 | -1.28 | -14.2 | 0.78 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 4-2 | 66.7 | 48.9 | 17.8 | +1.68 | 28.0 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 4-0 | 100.0 | 49.2 | 50.8 | +3.64 | 91.0 | 0.5 | 75.0 | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.8 | -0.8 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 48.3 | 1.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 199-268 | 42.6 | 43.5 | -0.8 | -24.65 | -5.3 |  |  | DROP: below break-even |
| pin_move | both | 333-329 | 50.3 | 49.6 | 0.7 | -4.47 | -0.7 |  |  | no edge shown yet |
| money_delta | both | 163-202 | 44.7 | 44.2 | 0.5 | -26.34 | -7.2 |  |  | DROP: below break-even |
| pin_rlm | both | 81-109 | 42.6 | 42.8 | -0.2 | -10.75 | -5.7 |  |  | DROP: below break-even |
| follow_move | both | 517-532 | 49.3 | 49.3 | 0.0 | -50.25 | -4.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 134-181 | 42.5 | 43.1 | -0.6 | -21.44 | -6.8 |  |  | DROP: below break-even |
| money_level | both | 637-506 | 55.7 | 54.4 | 1.3 | -55.16 | -4.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 508-576 | 46.9 | 48.0 | -1.1 | -93.19 | -8.6 |  |  | DROP: below break-even |
| money_moving | both | 521-567 | 47.9 | 48.2 | -0.3 | -76.99 | -7.1 |  |  | DROP: below break-even |
| pin_value | both | 229-218 | 51.2 | 49.6 | 1.7 | -0.63 | -0.1 |  |  | no edge shown yet |
| consensus_gap | both | 204-158 | 56.4 | 53.1 | 3.2 | -3.58 | -1.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 242-258 | 48.4 | 49.3 | -0.9 | -22.96 | -4.6 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 131-163 | 44.6 | 43.1 | 1.4 | -17.44 | -5.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 131-162 | 44.7 | 43.1 | 1.6 | -16.44 | -5.6 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 498-554 | 47.3 | 48.0 | -0.7 | -77.25 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 138-78 | 63.9 | 58.5 | 5.4 | +3.23 | 1.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | both | 199-268 | 42.6 | 43.5 | -0.8 | -24.65 | -5.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 98-124 | 44.1 | 44.3 | -0.2 | -3.1 | -1.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 70-49 | 58.8 | 52.3 | 6.6 | +4.37 | 3.7 |  |  | no edge shown yet |
| follow_move+money_level | both | 234-180 | 56.5 | 54.9 | 1.6 | -15.47 | -3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 327-296 | 52.5 | 51.9 | 0.6 | -33.8 | -5.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 315-297 | 51.5 | 51.8 | -0.3 | -41.46 | -6.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 77-82 | 48.4 | 50.7 | -2.3 | -15.96 | -10.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 61-38 | 61.6 | 51.6 | 10.0 | +19.18 | 19.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 68-58 | 54.0 | 49.1 | 4.8 | +5.66 | 4.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 77-86 | 47.2 | 50.4 | -3.1 | -19.82 | -12.2 |  |  | no edge shown yet |
| follow_move+money_moving | both | 278-305 | 47.7 | 47.9 | -0.2 | -32.38 | -5.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 84-69 | 54.9 | 50.1 | 4.8 | +15.34 | 10.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 274-308 | 47.1 | 47.8 | -0.7 | -35.09 | -6.0 |  |  | DROP: below break-even |
| money_level+pin_move | both | 149-124 | 54.6 | 53.4 | 1.2 | -7.29 | -2.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 111-105 | 51.4 | 50.1 | 1.3 | -9.27 | -4.3 |  |  | no edge shown yet |
| money_moving+pin_move | both | 170-177 | 49.0 | 48.1 | 0.9 | -6.07 | -1.7 |  |  | no edge shown yet |
| money_moving+pin_value | both | 103-104 | 49.8 | 49.1 | 0.7 | -9.21 | -4.4 |  |  | no edge shown yet |
| pin_move+pin_value | both | 101-98 | 50.8 | 50.6 | 0.2 | -8.41 | -4.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 165-184 | 47.3 | 47.9 | -0.6 | -16.19 | -4.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 102-109 | 48.3 | 49.2 | -0.9 | -15.12 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 96-127 | 43.0 | 44.3 | -1.2 | -25.5 | -11.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 59-74 | 44.4 | 45.2 | -0.8 | -16.06 | -12.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 62-86 | 41.9 | 42.1 | -0.3 | -16.08 | -10.9 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 134-181 | 42.5 | 43.1 | -0.6 | -21.44 | -6.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 112-152 | 42.4 | 42.8 | -0.4 | -13.5 | -5.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 132-174 | 43.1 | 43.2 | -0.1 | -17.07 | -5.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 87-133 | 39.5 | 41.7 | -2.1 | -18.07 | -8.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 112-154 | 42.1 | 42.8 | -0.7 | -15.4 | -5.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 134-181 | 42.5 | 43.1 | -0.6 | -21.44 | -6.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 41-41 | 50.0 | 47.1 | 2.9 | +0.61 | 0.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 17-23 | 42.5 | 41.7 | 0.8 | -5.54 | -13.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 16-15 | 51.6 | 42.5 | 9.1 | +1.57 | 5.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 67-95 | 41.4 | 42.3 | -1.0 | -20.64 | -12.7 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 12-10 | 54.5 | 44.4 | 10.1 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | both | 16-23 | 41.0 | 46.9 | -5.9 | -7.39 | -19.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 81-102 | 44.3 | 43.0 | 1.3 | -3.74 | -2.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 81-109 | 42.6 | 42.8 | -0.2 | -10.75 | -5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 34-37 | 47.9 | 47.0 | 0.9 | -5.04 | -7.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 20-14 | 58.8 | 43.4 | 15.4 | +9.44 | 27.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 71-94 | 43.0 | 42.6 | 0.4 | -5.65 | -3.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 43-59 | 42.2 | 42.7 | -0.6 | -15.16 | -14.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 77-92 | 45.6 | 43.8 | 1.8 | +1.11 | 0.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 72-85 | 45.9 | 43.8 | 2.1 | +2.74 | 1.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 48-71 | 40.3 | 41.4 | -1.0 | -4.96 | -4.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 71-94 | 43.0 | 42.6 | 0.4 | -5.65 | -3.4 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 32-20 | 61.5 | 49.1 | 12.5 | +12.84 | 24.7 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 28-30 | 48.3 | 49.0 | -0.7 | +5.49 | 9.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 20-17 | 54.1 | 48.9 | 5.1 | +1.39 | 3.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 20-19 | 51.3 | 49.3 | 1.9 | -0.51 | -1.3 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 62-125 | 33.2 | 33.7 | -0.6 | -8.62 | -4.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 40-36 | 52.6 | 54.0 | -1.3 | +1.19 | 1.6 |  |  | no edge shown yet |
| rlm_quiet | total | 97-107 | 47.5 | 48.5 | -0.9 | -17.22 | -8.4 |  |  | no edge shown yet |
| pin_move | moneyline | 97-87 | 52.7 | 47.6 | 5.1 | +22.81 | 12.4 |  |  | no edge shown yet |
| pin_move | spread | 119-114 | 51.1 | 51.1 | -0.1 | -6.15 | -2.6 |  |  | no edge shown yet |
| pin_move | total | 117-128 | 47.8 | 49.6 | -1.8 | -21.12 | -8.6 |  |  | no edge shown yet |
| money_delta | moneyline | 45-89 | 33.6 | 35.2 | -1.6 | -21.58 | -16.1 |  |  | DROP: below break-even |
| money_delta | spread | 35-39 | 47.3 | 51.1 | -3.8 | -7.0 | -9.5 |  |  | no edge shown yet |
| money_delta | total | 83-74 | 52.9 | 48.6 | 4.3 | +2.23 | 1.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 25-57 | 30.5 | 34.4 | -3.9 | -10.0 | -12.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 11-9 | 55.0 | 51.4 | 3.6 | +0.98 | 4.9 |  |  | keep collecting (20/30) |
| pin_rlm | total | 45-43 | 51.1 | 48.6 | 2.5 | -1.72 | -2.0 |  |  | no edge shown yet |
| follow_move | moneyline | 175-194 | 47.4 | 47.7 | -0.2 | -25.09 | -6.8 |  |  | DROP: below break-even |
| follow_move | spread | 151-145 | 51.0 | 51.1 | -0.1 | -7.26 | -2.5 |  |  | no edge shown yet |
| follow_move | total | 191-193 | 49.7 | 49.4 | 0.4 | -17.89 | -4.7 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 38-89 | 29.9 | 34.0 | -4.0 | -17.23 | -13.6 |  |  | DROP: below break-even |
| rlm_ratio | spread | 20-15 | 57.1 | 51.8 | 5.4 | +2.95 | 8.4 |  |  | no edge shown yet |
| rlm_ratio | total | 76-77 | 49.7 | 48.7 | 1.0 | -7.16 | -4.7 |  |  | no edge shown yet |
| money_level | moneyline | 256-138 | 65.0 | 63.2 | 1.7 | -29.57 | -7.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 170-158 | 51.8 | 48.0 | 3.8 | -5.73 | -1.7 |  |  | no edge shown yet |
| money_level | total | 211-210 | 50.1 | 51.1 | -0.9 | -19.86 | -4.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 144-215 | 40.1 | 45.0 | -4.9 | -61.81 | -17.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 165-162 | 50.5 | 49.0 | 1.4 | -13.62 | -4.2 |  |  | no edge shown yet |
| sharp_gap | total | 199-199 | 50.0 | 49.8 | 0.2 | -17.76 | -4.5 |  |  | no edge shown yet |
| money_moving | moneyline | 152-205 | 42.6 | 45.6 | -3.0 | -49.08 | -13.7 |  |  | DROP: below break-even |
| money_moving | spread | 165-162 | 50.5 | 49.0 | 1.4 | -13.62 | -4.2 |  |  | no edge shown yet |
| money_moving | total | 204-200 | 50.5 | 49.8 | 0.7 | -14.29 | -3.5 |  |  | no edge shown yet |
| pin_value | moneyline | 14-17 | 45.2 | 46.2 | -1.0 | +10.59 | 34.2 |  |  | no edge shown yet |
| pin_value | spread | 107-90 | 54.3 | 49.3 | 5.0 | +2.63 | 1.3 |  |  | no edge shown yet |
| pin_value | total | 108-111 | 49.3 | 50.2 | -0.9 | -13.85 | -6.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 108-84 | 56.2 | 56.1 | 0.1 | -14.02 | -7.3 |  |  | no edge shown yet |
| consensus_gap | spread | 42-32 | 56.8 | 48.7 | 8.1 | +4.14 | 5.6 |  |  | no edge shown yet |
| consensus_gap | total | 54-42 | 56.2 | 50.4 | 5.8 | +6.3 | 6.6 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 88-37 | 70.4 | 64.9 | 5.5 | +0.59 | 0.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | moneyline | 76-77 | 49.7 | 47.2 | 2.4 | +6.58 | 4.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 62-125 | 33.2 | 33.7 | -0.6 | -8.62 | -4.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 32-48 | 40.0 | 33.6 | 6.4 | +11.85 | 14.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 35-29 | 54.7 | 54.2 | 0.5 | -6.52 | -10.2 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 96-57 | 62.7 | 63.1 | -0.3 | -17.43 | -11.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 138-199 | 40.9 | 45.0 | -4.0 | -48.2 | -14.3 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 81-117 | 40.9 | 44.2 | -3.3 | -23.82 | -12.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 76-119 | 39.0 | 43.7 | -4.7 | -26.43 | -13.6 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 96-72 | 57.1 | 59.0 | -1.9 | -17.49 | -10.4 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 89-75 | 54.3 | 58.6 | -4.4 | -22.71 | -13.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 38-89 | 29.9 | 34.0 | -4.0 | -17.23 | -13.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 33-77 | 30.0 | 33.5 | -3.5 | -11.22 | -10.2 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 37-85 | 30.3 | 34.0 | -3.7 | -14.95 | -12.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 29-73 | 28.4 | 33.2 | -4.7 | -11.46 | -11.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 33-77 | 30.0 | 33.5 | -3.5 | -11.08 | -10.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 38-89 | 29.9 | 34.0 | -4.0 | -17.23 | -13.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 33-42 | 44.0 | 52.0 | -8.0 | -14.84 | -19.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 4-16 | 20.0 | 33.2 | -13.2 | -10.28 | -51.4 |  |  | keep collecting (20/30) |
| consensus_gap+rlm_ratio | moneyline | 4-10 | 28.6 | 33.2 | -4.6 | -4.12 | -29.4 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | moneyline | 33-45 | 42.3 | 51.3 | -9.0 | -17.7 | -22.7 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-5 | 50.0 | 36.5 | 13.5 | +1.98 | 19.8 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | moneyline | 5-6 | 45.5 | 42.3 | 3.1 | -0.48 | -4.4 |  |  | keep collecting (11/30) |
| money_moving+pin_rlm | moneyline | 25-52 | 32.5 | 34.5 | -2.0 | -5.0 | -6.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 25-57 | 30.5 | 34.4 | -3.9 | -10.0 | -12.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-8 | 42.9 | 45.2 | -2.3 | +1.07 | 7.6 |  |  | keep collecting (14/30) |
| money_level+rlm_ratio | moneyline | 6-12 | 33.3 | 38.8 | -5.4 | -5.34 | -29.7 |  |  | keep collecting (18/30) |
| consensus_gap+pin_move | moneyline | 30-13 | 69.8 | 53.5 | 16.2 | +16.84 | 39.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 48-26 | 64.9 | 62.7 | 2.1 | +0.04 | 0.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 7-9 | 43.8 | 35.3 | 8.5 | +2.77 | 17.3 |  |  | keep collecting (16/30) |
| follow_move+money_delta | moneyline | 27-59 | 31.4 | 35.9 | -4.5 | -20.77 | -24.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 21-48 | 30.4 | 34.1 | -3.7 | -5.52 | -8.0 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 42-82 | 33.9 | 34.8 | -0.9 | -17.91 | -14.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 14-26 | 35.0 | 34.8 | 0.2 | -9.24 | -23.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 14-33 | 29.8 | 34.6 | -4.8 | -15.82 | -33.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 19-49 | 27.9 | 33.7 | -5.7 | -18.89 | -27.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 21-54 | 28.0 | 34.5 | -6.5 | -21.95 | -29.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 42-82 | 33.9 | 34.8 | -0.9 | -17.91 | -14.4 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 36-47 | 43.4 | 42.9 | 0.5 | +2.8 | 3.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 21-40 | 34.4 | 34.3 | 0.2 | +1.86 | 3.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 18-37 | 32.7 | 34.4 | -1.7 | +1.4 | 2.5 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 34-52 | 39.5 | 42.2 | -2.6 | -2.59 | -3.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 16-41 | 28.1 | 33.2 | -5.1 | -4.34 | -7.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 21-48 | 30.4 | 34.1 | -3.7 | -5.52 | -8.0 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-3 | 57.1 | 52.4 | 4.7 | +10.32 | 147.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 2-1 | 66.7 | 33.2 | 33.5 | +10.98 | 366.0 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 13-7 | 65.0 | 41.6 | 23.4 | +9.11 | 45.6 |  |  | keep collecting (20/30) |
| money_level+pin_value | moneyline | 6-6 | 50.0 | 61.2 | -11.2 | -2.36 | -19.7 |  |  | keep collecting (12/30) |
| pin_move+pin_value | moneyline | 6-4 | 60.0 | 53.4 | 6.6 | +1.61 | 16.1 |  |  | keep collecting (10/30) |
| money_delta+pin_value | moneyline | 2-1 | 66.7 | 33.2 | 33.5 | +4.88 | 162.7 |  |  | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 4-6 | 40.0 | 43.3 | -3.3 | +1.33 | 13.3 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 4-8 | 33.3 | 47.2 | -13.9 | -0.67 | -5.6 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | moneyline | 1-1 | 50.0 | 33.2 | 16.8 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 33.2 | 66.8 | +1.38 | 138.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | spread | 78-81 | 49.1 | 51.2 | -2.2 | -10.22 | -6.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 165-162 | 50.5 | 49.0 | 1.4 | -13.62 | -4.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 40-36 | 52.6 | 54.0 | -1.3 | +1.19 | 1.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 125-119 | 51.2 | 48.0 | 3.2 | -7.0 | -2.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 125-119 | 51.2 | 48.0 | 3.2 | -7.0 | -2.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 22-26 | 45.8 | 54.0 | -8.2 | -5.58 | -11.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 30-25 | 54.5 | 48.9 | 5.7 | +0.96 | 1.7 |  |  | no edge shown yet |
| follow_move+money_level | spread | 62-49 | 55.9 | 49.7 | 6.2 | +6.97 | 6.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 71-63 | 53.0 | 50.7 | 2.3 | +1.21 | 0.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 71-63 | 53.0 | 50.7 | 2.3 | +1.21 | 0.9 |  |  | no edge shown yet |
| money_level+pin_move | spread | 51-42 | 54.8 | 49.2 | 5.6 | +3.46 | 3.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 59-54 | 52.2 | 50.1 | 2.2 | -1.2 | -1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 59-54 | 52.2 | 50.1 | 2.2 | -1.2 | -1.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 14-13 | 51.9 | 48.7 | 3.1 | -0.38 | -1.4 |  |  | keep collecting (27/30) |
| money_delta+money_moving | spread | 26-29 | 47.3 | 50.4 | -3.1 | -5.42 | -9.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 26-29 | 47.3 | 50.4 | -3.1 | -5.42 | -9.9 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 18-18 | 50.0 | 46.6 | 3.4 | -2.62 | -7.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 15-16 | 48.4 | 48.5 | -0.1 | -3.12 | -10.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 15-16 | 48.4 | 48.5 | -0.1 | -3.12 | -10.1 |  |  | no edge shown yet |
| money_level+pin_value | spread | 49-43 | 53.3 | 47.3 | 5.9 | -0.89 | -1.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 47-48 | 49.5 | 48.6 | 0.8 | -7.33 | -7.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 47-48 | 49.5 | 48.6 | 0.8 | -7.33 | -7.7 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 17-18 | 48.6 | 52.5 | -4.0 | -2.62 | -7.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 20-15 | 57.1 | 51.8 | 5.4 | +2.95 | 8.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 7-7 | 50.0 | 52.0 | -2.0 | -0.69 | -4.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | spread | 20-15 | 57.1 | 51.8 | 5.4 | +2.95 | 8.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 20-15 | 57.1 | 51.8 | 5.4 | +2.95 | 8.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 36-22 | 62.1 | 50.5 | 11.6 | +9.3 | 16.0 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 52-39 | 57.1 | 51.1 | 6.0 | +6.21 | 6.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 15-14 | 51.7 | 50.2 | 1.5 | -1.01 | -3.5 |  |  | keep collecting (29/30) |
| consensus_gap+follow_move | spread | 15-6 | 71.4 | 50.3 | 21.1 | +6.92 | 33.0 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_quiet | spread | 4-0 | 100.0 | 56.8 | 43.2 | +3.51 | 87.8 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 7-5 | 58.3 | 54.6 | 3.8 | +1.18 | 9.8 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 9-7 | 56.2 | 53.4 | 2.8 | +1.36 | 8.5 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | spread | 15-12 | 55.6 | 53.8 | 1.8 | +1.71 | 6.3 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | spread | 7-4 | 63.6 | 54.4 | 9.3 | +2.32 | 21.1 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | spread | 15-12 | 55.6 | 53.8 | 1.8 | +1.71 | 6.3 |  |  | keep collecting (27/30) |
| consensus_gap+money_delta | spread | 3-3 | 50.0 | 54.6 | -4.6 | -0.37 | -6.1 |  |  | keep collecting (6/30) |
| money_delta+pin_move | spread | 13-16 | 44.8 | 52.1 | -7.3 | -4.24 | -14.6 |  |  | keep collecting (29/30) |
| money_delta+pin_value | spread | 11-7 | 61.1 | 52.3 | 8.8 | +2.8 | 15.5 |  |  | keep collecting (18/30) |
| money_moving+pin_rlm | spread | 11-9 | 55.0 | 51.4 | 3.6 | +0.98 | 4.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 11-9 | 55.0 | 51.4 | 3.6 | +0.98 | 4.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 6-3 | 66.7 | 55.3 | 11.3 | +2.36 | 26.2 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 11-9 | 55.0 | 51.4 | 3.6 | +0.98 | 4.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 54.1 | 25.9 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 11-7 | 61.1 | 50.8 | 10.4 | +2.81 | 15.6 |  |  | keep collecting (18/30) |
| pin_move+rlm_ratio | spread | 12-7 | 63.2 | 49.6 | 13.5 | +3.75 | 19.8 |  |  | keep collecting (19/30) |
| pin_value+rlm_ratio | spread | 5-1 | 83.3 | 52.3 | 31.1 | +3.38 | 56.4 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | spread | 8-6 | 57.1 | 49.0 | 8.1 | +1.28 | 9.2 |  |  | keep collecting (14/30) |
| money_delta+pin_rlm | spread | 7-6 | 53.8 | 53.7 | 0.2 | +0.4 | 3.1 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 5-1 | 83.3 | 52.3 | 31.1 | +3.55 | 59.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 8-6 | 57.1 | 49.0 | 8.1 | +1.28 | 9.2 |  |  | keep collecting (14/30) |
| money_level+pin_rlm | spread | 2-6 | 25.0 | 48.3 | -23.3 | -4.18 | -52.3 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 3-2 | 60.0 | 54.1 | 5.9 | +0.63 | 12.7 |  |  | keep collecting (5/30) |
| money_delta+money_moving | total | 63-52 | 54.8 | 48.7 | 6.1 | +5.89 | 5.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 63-51 | 55.3 | 48.7 | 6.6 | +6.89 | 6.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 195-193 | 50.3 | 49.8 | 0.5 | -15.43 | -4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 97-107 | 47.5 | 48.5 | -0.9 | -17.22 | -8.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 20-14 | 58.8 | 49.8 | 9.0 | +3.97 | 11.7 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 32-23 | 58.2 | 51.5 | 6.7 | +5.25 | 9.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 29-24 | 54.7 | 50.2 | 4.5 | +2.0 | 3.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 16-11 | 59.3 | 49.9 | 9.3 | +3.35 | 12.4 |  |  | keep collecting (27/30) |
| consensus_gap+pin_value | total | 32-25 | 56.1 | 50.3 | 5.8 | +3.63 | 6.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 29-25 | 53.7 | 50.2 | 3.5 | +1.0 | 1.9 |  |  | no edge shown yet |
| follow_move+money_level | total | 76-74 | 50.7 | 50.5 | 0.2 | -5.01 | -3.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 126-125 | 50.2 | 49.4 | 0.8 | -9.77 | -3.9 |  |  | no edge shown yet |
| follow_move+pin_move | total | 88-100 | 46.8 | 49.4 | -2.6 | -19.33 | -10.3 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 44-44 | 50.0 | 49.6 | 0.4 | -4.29 | -4.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 127-126 | 50.2 | 49.4 | 0.8 | -9.87 | -3.9 |  |  | no edge shown yet |
| money_level+money_moving | total | 106-105 | 50.2 | 50.8 | -0.5 | -9.31 | -4.4 |  |  | no edge shown yet |
| money_level+pin_move | total | 50-56 | 47.2 | 50.6 | -3.4 | -10.79 | -10.2 |  |  | no edge shown yet |
| money_level+pin_value | total | 56-56 | 50.0 | 51.1 | -1.1 | -6.02 | -5.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 101-103 | 49.5 | 50.8 | -1.3 | -11.75 | -5.8 |  |  | no edge shown yet |
| money_moving+pin_move | total | 75-76 | 49.7 | 49.5 | 0.2 | -7.66 | -5.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 52-50 | 51.0 | 50.0 | 0.9 | -3.21 | -3.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 43-55 | 43.9 | 49.8 | -5.9 | -16.23 | -16.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | total | 72-78 | 48.0 | 49.4 | -1.4 | -12.39 | -8.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 51-53 | 49.0 | 50.0 | -1.0 | -7.12 | -6.8 |  |  | no edge shown yet |
| follow_move+money_delta | total | 52-50 | 51.0 | 48.5 | 2.5 | -2.11 | -2.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 32-32 | 50.0 | 48.5 | 1.5 | -2.58 | -4.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 34-30 | 53.1 | 48.3 | 4.8 | +1.45 | 2.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 44-50 | 46.8 | 48.6 | -1.8 | -9.36 | -10.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 76-77 | 49.7 | 48.7 | 1.0 | -7.16 | -4.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 39-34 | 53.4 | 48.5 | 4.9 | +2.0 | 2.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 64-63 | 50.4 | 48.5 | 1.9 | -3.98 | -3.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 75-74 | 50.3 | 48.7 | 1.6 | -5.07 | -3.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 51-56 | 47.7 | 48.5 | -0.8 | -8.93 | -8.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 64-65 | 49.6 | 48.5 | 1.1 | -6.03 | -4.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 76-77 | 49.7 | 48.7 | 1.0 | -7.16 | -4.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 10-2 | 83.3 | 48.6 | 34.7 | +7.03 | 58.6 |  |  | keep collecting (12/30) |
| consensus_gap+rlm_quiet | total | 9-7 | 56.2 | 48.6 | 7.7 | +1.22 | 7.7 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | total | 8-4 | 66.7 | 48.6 | 18.0 | +3.26 | 27.1 |  |  | keep collecting (12/30) |
| money_delta+pin_value | total | 19-12 | 61.3 | 48.8 | 12.5 | +5.16 | 16.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 19-24 | 44.2 | 48.5 | -4.3 | -6.67 | -15.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 14-16 | 46.7 | 48.8 | -2.1 | -3.38 | -11.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 42-40 | 51.2 | 48.7 | 2.5 | -1.4 | -1.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 14-21 | 40.0 | 48.9 | -8.9 | -8.12 | -23.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 22-20 | 52.4 | 48.4 | 4.0 | +0.26 | 0.6 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 9-11 | 45.0 | 48.8 | -3.8 | -2.73 | -13.6 |  |  | keep collecting (20/30) |
| money_level+rlm_ratio | total | 17-18 | 48.6 | 49.2 | -0.6 | -2.51 | -7.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 45-41 | 52.3 | 48.7 | 3.7 | +0.28 | 0.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 45-43 | 51.1 | 48.6 | 2.5 | -1.72 | -2.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 42-41 | 50.6 | 48.7 | 1.9 | -2.4 | -2.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 42-40 | 51.2 | 48.7 | 2.5 | -1.4 | -1.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 45-43 | 51.1 | 48.6 | 2.5 | -1.72 | -2.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 27-29 | 48.2 | 48.6 | -0.4 | -4.17 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 4-3 | 57.1 | 48.8 | 8.3 | +0.64 | 9.1 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | total | 13-15 | 46.4 | 48.6 | -2.2 | -3.25 | -11.6 |  |  | keep collecting (28/30) |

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
| rlm_quiet | both | 60-74 | 44.8 | 37.5 | 7.3 | +27.9 | 20.8 | 0.62 | 48.5 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.5 | -17.9 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 40.3 | 13.5 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 843-762 | 52.5 | 50.7 | 1.9 | -59.69 | -3.7 | 0.16 | 41.1 | no edge shown yet |
| rlm_ratio | both | 42-34 | 55.3 | 40.0 | 15.3 | +36.07 | 47.5 | 0.52 | 53.9 | no edge shown yet |
| money_level | both | 254-177 | 58.9 | 58.2 | 0.8 | -28.74 | -6.7 | -0.27 | 36.9 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 210-190 | 52.5 | 49.0 | 3.5 | +23.08 | 5.8 | 0.25 | 43.8 | no edge shown yet |
| money_moving | both | 160-127 | 55.7 | 50.3 | 5.4 | +19.72 | 6.9 | 0.21 | 44.6 | no edge shown yet |
| pin_value | both | 74-73 | 50.3 | 48.9 | 1.4 | -7.23 | -4.9 | 0.13 | 38.1 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.4 | -32.4 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 426-471 | 47.5 | 49.8 | -2.3 | -75.11 | -8.4 | 0.41 | 46.5 | DROP: below break-even |
| consensus_gap+money_level | both | 60-48 | 55.6 | 62.3 | -6.7 | -15.59 | -14.4 | -0.12 | 39.8 | no edge shown yet |
| consensus_gap+money_moving | both | 29-30 | 49.2 | 48.9 | 0.3 | +2.66 | 4.5 | 0.6 | 49.2 | no edge shown yet |
| consensus_gap+pin_value | both | 30-31 | 49.2 | 47.1 | 2.1 | -4.8 | -7.9 | 0.27 | 44.3 | no edge shown yet |
| follow_move+rlm_quiet | both | 60-74 | 44.8 | 37.5 | 7.3 | +27.9 | 20.8 | 0.62 | 48.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 42-34 | 55.3 | 40.0 | 15.3 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 105-65 | 61.8 | 49.2 | 12.6 | +40.08 | 23.6 | 0.47 | 47.6 | !! CHECK: follow_move+sharp_gap early both all sits +12.6 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 93-57 | 62.0 | 56.8 | 5.2 | +1.98 | 1.3 | -0.07 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.3 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.7 | 11.2 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 27-21 | 56.2 | 37.8 | 18.5 | +33.65 | 70.1 | 0.34 | 52.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 30-27 | 52.6 | 38.2 | 14.4 | +30.38 | 53.3 | 0.45 | 50.9 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 42-34 | 55.3 | 40.0 | 15.3 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 142-100 | 58.7 | 55.4 | 3.3 | -6.33 | -2.6 | -0.04 | 40.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 95-78 | 54.9 | 48.1 | 6.8 | +24.62 | 14.2 | 0.38 | 48.0 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.4 | 1.1 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.9 | 12.1 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.2 | 13.2 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 62-65 | 48.8 | 53.1 | -4.3 | -11.46 | -9.0 | 0.79 | 55.9 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 6-8 | 42.9 | 36.3 | 6.6 | +6.81 | 48.7 | 1.03 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 25-23 | 52.1 | 48.8 | 3.3 | -1.0 | -2.1 | -0.15 | 29.2 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 43.1 | -26.4 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 44-64 | 40.7 | 49.1 | -8.4 | -10.32 | -9.6 | 0.48 | 45.4 | DROP: below break-even |
| follow_move+money_level | both | 123-64 | 65.8 | 58.8 | 7.0 | -3.0 | -1.6 | -0.0 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 43.3 | 6.7 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 79-49 | 61.7 | 50.8 | 10.9 | +29.57 | 23.1 | 0.46 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.1 | 50.9 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 40.0 | 21.5 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.6 | 22.6 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 23-22 | 51.1 | 38.2 | 12.9 | +24.11 | 53.6 | 0.81 | 48.9 | no edge shown yet |
| money_moving+rlm_ratio | both | 22-14 | 61.1 | 40.8 | 20.3 | +29.23 | 81.2 | 0.95 | 58.3 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.4 | 20.6 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.1 | -25.1 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.1 | -4.1 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.3 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.8 | -9.8 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.6 | -14.6 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.6 | -14.6 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.8 | -13.4 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.1 | -9.8 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.9 | 25.6 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.5 | 0.5 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 33-49 | 40.2 | 29.8 | 10.5 | +28.3 | 34.5 | 0.61 | 47.6 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.2 | 10.8 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 24-23 | 51.1 | 49.6 | 1.4 | -1.05 | -2.2 | 0.79 | 55.3 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.1 | -24.1 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.5 | -33.1 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 50.0 | -5.0 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.3 | 4.0 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.7 | 25.3 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 341-250 | 57.7 | 51.9 | 5.8 | -8.74 | -1.5 | 0.04 | 42.5 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 217-236 | 47.9 | 49.9 | -2.0 | -35.7 | -7.9 | 0.03 | 33.1 | DROP: below break-even |
| follow_move | total | 285-276 | 50.8 | 49.9 | 0.9 | -15.25 | -2.7 | 0.39 | 46.2 | no edge shown yet |
| rlm_ratio | moneyline | 20-21 | 48.8 | 31.3 | 17.5 | +28.79 | 70.2 | 0.4 | 53.7 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.6 | -2.6 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.6 | 15.9 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 143-73 | 66.2 | 66.3 | -0.1 | -25.4 | -11.8 | -0.43 | 39.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.7 | 1.3 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 93-86 | 52.0 | 50.3 | 1.7 | -1.58 | -0.9 | -0.33 | 30.7 | no edge shown yet |
| sharp_gap | moneyline | 93-100 | 48.2 | 48.0 | 0.2 | +6.85 | 3.5 | 0.17 | 48.7 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.8 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 97-74 | 56.7 | 50.0 | 6.8 | +14.23 | 8.3 | 0.22 | 38.6 | no edge shown yet |
| money_moving | moneyline | 71-65 | 52.2 | 50.9 | 1.3 | +0.87 | 0.6 | 0.18 | 50.7 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 48.9 | 23.1 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 71-55 | 56.3 | 50.0 | 6.4 | +9.68 | 7.7 | 0.19 | 37.3 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.7 | -21.7 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 36-33 | 52.2 | 48.8 | 3.4 | -1.43 | -2.1 | 0.22 | 34.8 | no edge shown yet |
| pin_value | total | 36-32 | 52.9 | 50.0 | 2.9 | +0.51 | 0.7 | 0.01 | 38.2 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.9 | -20.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 189-256 | 42.5 | 50.1 | -7.7 | -70.55 | -15.9 | 0.26 | 46.1 | DROP: below break-even |
| consensus_gap | spread | 107-88 | 54.9 | 48.6 | 6.3 | +5.44 | 2.8 | 0.35 | 40.5 | no edge shown yet |
| consensus_gap | total | 130-127 | 50.6 | 50.0 | 0.5 | -10.01 | -3.9 | 0.71 | 51.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 68-40 | 63.0 | 62.3 | 0.7 | -13.42 | -12.4 | -0.28 | 46.3 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 31-33 | 48.4 | 57.1 | -8.7 | -7.23 | -11.3 | 0.38 | 51.6 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 34.5 | -9.5 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 3-6 | 33.3 | 29.3 | 4.0 | +6.12 | 68.0 | 1.16 | 88.9 | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 43.1 | -9.8 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 33-49 | 40.2 | 29.8 | 10.5 | +28.3 | 34.5 | 0.61 | 47.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 43-21 | 67.2 | 66.2 | 1.0 | -7.61 | -11.9 | -0.3 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 29-48 | 37.7 | 49.2 | -11.5 | -7.65 | -9.9 | 0.45 | 46.8 | DROP: below break-even |
| follow_move+money_level | moneyline | 77-24 | 76.2 | 66.6 | 9.6 | -4.88 | -4.8 | -0.3 | 39.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 43-22 | 66.2 | 52.2 | 13.9 | +23.61 | 36.3 | 0.33 | 50.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 46-34 | 57.5 | 67.1 | -9.6 | -13.94 | -17.4 | -0.33 | 40.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 50-31 | 61.7 | 48.7 | 13.0 | +23.99 | 29.6 | 0.32 | 49.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 36-43 | 45.6 | 46.1 | -0.5 | +6.0 | 7.6 | 0.41 | 58.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-26 | 38.1 | 49.0 | -10.9 | -4.86 | -11.6 | 0.68 | 52.4 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 20-21 | 48.8 | 31.3 | 17.5 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 15-15 | 50.0 | 30.7 | 19.3 | +28.7 | 95.7 | 0.31 | 50.0 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 15-19 | 44.1 | 30.5 | 13.6 | +24.7 | 72.6 | 0.31 | 50.0 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 20-21 | 48.8 | 31.3 | 17.5 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 29.3 | 10.7 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 12-15 | 44.4 | 30.8 | 13.6 | +21.14 | 78.3 | 1.17 | 55.6 | keep collecting (27/30) |
| money_moving+rlm_ratio | moneyline | 10-8 | 55.6 | 31.6 | 24.0 | +24.15 | 134.2 | 1.17 | 61.1 | keep collecting (18/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 29.3 | 4.0 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 29.3 | 7.1 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-3 | 25.0 | 39.6 | -14.6 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-3 | 25.0 | 39.6 | -14.6 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-1 | 66.7 | 43.1 | 23.6 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 5-6 | 45.5 | 33.1 | 12.4 | +0.09 | 0.8 | 0.65 | 63.6 | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 43.1 | -9.8 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 29.3 | 37.4 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 29.3 | 30.7 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 29.3 | 50.7 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 29.3 | 4.0 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.1 | -0.6 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.1 | 37.3 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 15-9 | 62.5 | 47.7 | 14.8 | +3.84 | 16.0 | 0.29 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.2 | 10.8 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.6 | -2.6 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.4 | 10.4 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.0 | 14.5 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.3 | -5.5 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.4 | 7.7 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.6 | -2.6 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 48.8 | 5.1 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.2 | 17.5 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 10-12 | 45.5 | 47.5 | -2.0 | -3.3 | -15.0 | 1.0 | 50.0 | keep collecting (22/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.1 | 16.4 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 47.9 | 6.7 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-9 | 59.1 | 48.2 | 10.9 | +2.36 | 10.7 | 0.18 | 27.3 | keep collecting (22/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.4 | 27.6 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.1 | 53.9 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.9 | -3.9 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.3 | 15.4 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 47.8 | -36.7 | -7.09 | -78.8 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 0-3 | 0.0 | 48.7 | -48.7 | -3.0 | -100.0 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_move | spread | 2-4 | 33.3 | 47.4 | -14.0 | -2.15 | -35.8 | 0.0 | 16.7 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 24-23 | 51.1 | 49.6 | 1.4 | -1.05 | -2.2 | 0.79 | 55.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 40-30 | 57.1 | 50.2 | 7.0 | +6.47 | 9.2 | -0.14 | 35.7 | no edge shown yet |
| money_level+sharp_gap | total | 60-48 | 55.6 | 50.2 | 5.4 | +6.47 | 6.0 | -0.08 | 34.3 | no edge shown yet |
| money_moving+sharp_gap | total | 49-30 | 62.0 | 49.9 | 12.1 | +14.59 | 18.5 | 0.25 | 36.7 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.8 | 19.4 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 34-30 | 53.1 | 50.2 | 2.9 | +0.9 | 1.4 | 0.19 | 42.2 | no edge shown yet |
| follow_move+pin_value | total | 11-12 | 47.8 | 50.0 | -2.2 | -2.08 | -9.0 | -0.3 | 30.4 | keep collecting (23/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.6 | 15.9 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 45-27 | 62.5 | 49.9 | 12.6 | +14.0 | 19.5 | 0.54 | 47.2 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.6 | 4.9 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.8 | 25.2 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.6 | 15.9 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 27-24 | 52.9 | 49.9 | 3.1 | +0.74 | 1.4 | 0.57 | 49.0 | no edge shown yet |
| consensus_gap+money_level | total | 9-8 | 52.9 | 50.3 | 2.6 | +0.03 | 0.2 | -0.35 | 17.6 | keep collecting (17/30) |
| consensus_gap+money_moving | total | 8-3 | 72.7 | 50.0 | 22.8 | +4.2 | 38.2 | 0.18 | 36.4 | keep collecting (11/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.1 | -5.3 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 10-13 | 43.5 | 50.0 | -6.5 | -3.98 | -17.3 | 0.0 | 30.4 | keep collecting (23/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.7 | 17.0 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 21-20 | 51.2 | 49.9 | 1.3 | -0.94 | -2.3 | 1.32 | 65.9 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.2 | 49.8 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.7 | 0.3 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.7 | 23.0 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.8 | 50.2 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.7 | 28.0 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 9-7 | 56.2 | 49.6 | 6.6 | +1.22 | 7.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.6 | 19.1 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.6 | 17.1 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 5-5 | 50.0 | 49.7 | 0.3 | -0.37 | -3.7 | 1.0 | 70.0 | keep collecting (10/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.7 | 10.3 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.5 | 0.5 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.5 | 30.5 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.5 | -30.5 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 4-6 | 40.0 | 50.1 | -10.1 | -2.28 | -22.8 | 0.7 | 50.0 | keep collecting (10/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.5 | -16.2 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 381-524 | 42.1 | 42.5 | -0.4 | -58.57 | -6.5 |  |  | DROP: below break-even |
| pin_move | both | 829-829 | 50.0 | 49.7 | 0.3 | -37.96 | -2.3 |  |  | DROP: below break-even |
| money_delta | both | 479-624 | 43.4 | 44.3 | -0.8 | -83.51 | -7.6 |  |  | DROP: below break-even |
| pin_rlm | both | 221-270 | 45.0 | 42.4 | 2.6 | +16.54 | 3.4 |  |  | DROP: below break-even |
| follow_move | both | 1373-1295 | 51.5 | 50.6 | 0.9 | -139.85 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | both | 334-406 | 45.1 | 43.7 | 1.4 | -20.29 | -2.7 |  |  | DROP: below break-even |
| money_level | both | 1719-1310 | 56.8 | 55.0 | 1.8 | -121.99 | -4.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1353-1551 | 46.6 | 47.6 | -1.1 | -211.78 | -7.3 |  |  | DROP: below break-even |
| money_moving | both | 1367-1542 | 47.0 | 47.9 | -0.9 | -203.19 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 584-578 | 50.3 | 48.6 | 1.7 | +3.14 | 0.3 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.3 | 15.4 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 534-606 | 46.8 | 49.4 | -2.6 | -91.18 | -8.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 197-176 | 52.8 | 51.5 | 1.3 | -10.85 | -2.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 224-323 | 41.0 | 46.6 | -5.7 | -47.76 | -8.7 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 142-123 | 53.6 | 51.1 | 2.5 | +20.29 | 7.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 35-50 | 41.2 | 39.6 | 1.5 | +12.28 | 14.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 203-205 | 49.8 | 46.9 | 2.9 | +11.01 | 2.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 41-58 | 41.4 | 40.9 | 0.5 | -0.09 | -0.1 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 223-331 | 40.3 | 46.2 | -6.0 | -52.61 | -9.5 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 735-791 | 48.2 | 48.6 | -0.4 | -98.7 | -6.5 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 599-614 | 49.4 | 49.7 | -0.4 | -55.71 | -4.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 179-208 | 46.3 | 43.5 | 2.8 | -1.08 | -0.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 209-190 | 52.4 | 49.3 | 3.1 | +5.69 | 1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 334-406 | 45.1 | 43.7 | 1.4 | -20.29 | -2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 736-791 | 48.2 | 48.4 | -0.2 | -91.3 | -6.0 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 469-508 | 48.0 | 48.4 | -0.4 | -34.05 | -3.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 215-259 | 45.4 | 42.5 | 2.8 | +21.57 | 4.6 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 260-290 | 47.3 | 47.9 | -0.7 | -24.33 | -4.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 324-392 | 45.3 | 43.8 | 1.5 | -16.83 | -2.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1309-1491 | 46.8 | 47.7 | -0.9 | -187.48 | -6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 206-226 | 47.7 | 44.1 | 3.6 | +22.61 | 5.2 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 258-255 | 50.3 | 49.6 | 0.7 | -14.41 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 188-198 | 48.7 | 44.8 | 3.9 | +15.0 | 3.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 471-516 | 47.7 | 48.2 | -0.5 | -38.93 | -3.9 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 60-61 | 49.6 | 47.1 | 2.5 | +11.08 | 9.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 179-208 | 46.3 | 43.5 | 2.8 | -1.08 | -0.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 221-270 | 45.0 | 42.4 | 2.6 | +16.54 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 58-50 | 53.7 | 48.8 | 4.9 | +3.12 | 2.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 261-296 | 46.9 | 48.0 | -1.1 | -29.44 | -5.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 334-406 | 45.1 | 43.7 | 1.4 | -20.29 | -2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 247-303 | 44.9 | 45.1 | -0.2 | -47.97 | -8.7 |  |  | DROP: below break-even |
| money_level+money_moving | both | 923-827 | 52.7 | 52.1 | 0.7 | -80.12 | -4.6 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 902-819 | 52.4 | 51.9 | 0.5 | -80.31 | -4.7 |  |  | no edge shown yet |
| follow_move+money_level | both | 798-581 | 57.9 | 55.7 | 2.2 | -60.06 | -4.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 129-118 | 52.2 | 47.9 | 4.4 | +5.64 | 2.3 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 340-243 | 58.3 | 58.2 | 0.1 | -20.36 | -3.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 442-393 | 52.9 | 53.1 | -0.2 | -36.06 | -4.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 285-264 | 51.9 | 49.8 | 2.1 | -17.01 | -3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 36-70 | 34.0 | 38.6 | -4.6 | -14.61 | -13.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 381-524 | 42.1 | 42.5 | -0.4 | -58.57 | -6.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 210-303 | 40.9 | 42.1 | -1.2 | -36.13 | -7.0 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 357-493 | 42.0 | 42.8 | -0.8 | -65.61 | -7.7 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 61-123 | 33.2 | 38.9 | -5.8 | -21.24 | -11.5 |  |  | DROP: below break-even |
| money_delta+money_level | both | 158-152 | 51.0 | 47.1 | 3.9 | +12.2 | 3.9 |  |  | no edge shown yet |
| money_delta+pin_value | both | 100-92 | 52.1 | 47.8 | 4.3 | +6.27 | 3.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 354-487 | 42.1 | 42.8 | -0.7 | -62.78 | -7.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 166-255 | 39.4 | 40.8 | -1.4 | -29.71 | -7.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 202-298 | 40.4 | 42.0 | -1.6 | -37.13 | -7.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 111-173 | 39.1 | 42.1 | -3.0 | -46.87 | -16.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 186-232 | 44.5 | 43.9 | 0.6 | -9.34 | -2.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 90-135 | 40.0 | 40.8 | -0.8 | -15.45 | -6.9 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.3 | 15.4 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 177-213 | 45.4 | 46.1 | -0.7 | -26.0 | -6.7 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 79-67 | 54.1 | 46.9 | 7.2 | +10.86 | 7.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 125-154 | 44.8 | 42.4 | 2.4 | -3.73 | -1.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 177-211 | 45.6 | 43.6 | 2.0 | -20.74 | -5.3 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 52-66 | 44.1 | 48.1 | -4.1 | -8.09 | -6.9 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 114-235 | 32.7 | 30.0 | 2.7 | -16.08 | -4.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 85-80 | 51.5 | 51.7 | -0.2 | -1.14 | -0.7 |  |  | no edge shown yet |
| rlm_quiet | total | 182-209 | 46.5 | 49.7 | -3.1 | -41.35 | -10.6 |  |  | DROP: below break-even |
| pin_move | moneyline | 200-190 | 51.3 | 48.3 | 3.0 | +27.8 | 7.1 |  |  | no edge shown yet |
| pin_move | spread | 313-322 | 49.3 | 50.4 | -1.1 | -37.3 | -5.9 |  |  | DROP: below break-even |
| pin_move | total | 316-317 | 49.9 | 49.9 | 0.0 | -28.46 | -4.5 |  |  | no edge shown yet |
| money_delta | moneyline | 94-254 | 27.0 | 31.1 | -4.1 | -65.5 | -18.8 |  |  | DROP: below break-even |
| money_delta | spread | 157-164 | 48.9 | 51.2 | -2.3 | -20.9 | -6.5 |  |  | no edge shown yet |
| money_delta | total | 228-206 | 52.5 | 49.7 | 2.8 | +2.89 | 0.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 63-131 | 32.5 | 30.8 | 1.7 | +10.97 | 5.7 |  |  | DROP: below break-even |
| pin_rlm | spread | 36-32 | 52.9 | 51.4 | 1.6 | +0.76 | 1.1 |  |  | no edge shown yet |
| pin_rlm | total | 122-107 | 53.3 | 49.7 | 3.6 | +4.81 | 2.1 |  |  | no edge shown yet |
| follow_move | moneyline | 488-399 | 55.0 | 52.1 | 2.9 | -50.94 | -5.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 398-406 | 49.5 | 49.7 | -0.2 | -44.01 | -5.5 |  |  | DROP: below break-even |
| follow_move | total | 487-490 | 49.8 | 49.9 | -0.1 | -44.89 | -4.6 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 75-169 | 30.7 | 31.2 | -0.4 | -20.01 | -8.2 |  |  | DROP: below break-even |
| rlm_ratio | spread | 61-58 | 51.3 | 50.5 | 0.8 | -2.82 | -2.4 |  |  | no edge shown yet |
| rlm_ratio | total | 198-179 | 52.5 | 49.7 | 2.8 | +2.53 | 0.7 |  |  | no edge shown yet |
| money_level | moneyline | 672-295 | 69.5 | 66.6 | 2.8 | -52.35 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 485-484 | 50.1 | 48.8 | 1.3 | -47.58 | -4.9 |  |  | no edge shown yet |
| money_level | total | 562-531 | 51.4 | 50.2 | 1.2 | -22.06 | -2.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 345-541 | 38.9 | 43.1 | -4.1 | -115.96 | -13.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 488-472 | 50.8 | 49.4 | 1.5 | -32.18 | -3.4 |  |  | no edge shown yet |
| sharp_gap | total | 520-538 | 49.1 | 49.9 | -0.8 | -63.64 | -6.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 361-521 | 40.9 | 43.9 | -3.0 | -94.19 | -10.7 |  |  | DROP: below break-even |
| money_moving | spread | 485-475 | 50.5 | 49.3 | 1.2 | -38.05 | -4.0 |  |  | no edge shown yet |
| money_moving | total | 521-546 | 48.8 | 49.9 | -1.1 | -70.95 | -6.6 |  |  | DROP: below break-even |
| pin_value | moneyline | 32-71 | 31.1 | 36.5 | -5.5 | +21.46 | 20.8 |  |  | DROP: below break-even |
| pin_value | spread | 266-238 | 52.8 | 49.4 | 3.4 | -6.64 | -1.3 |  |  | no edge shown yet |
| pin_value | total | 286-269 | 51.5 | 50.1 | 1.5 | -11.68 | -2.1 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.9 | 46.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 248-356 | 41.1 | 49.3 | -8.3 | -91.36 | -15.1 |  |  | DROP: below break-even |
| consensus_gap | spread | 127-107 | 54.3 | 48.8 | 5.4 | +1.6 | 0.7 |  |  | no edge shown yet |
| consensus_gap | total | 159-143 | 52.6 | 50.2 | 2.5 | -1.43 | -0.5 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 241-155 | 60.9 | 61.4 | -0.5 | -24.19 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 225-156 | 59.1 | 60.9 | -1.9 | -29.03 | -7.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 325-501 | 39.3 | 43.0 | -3.7 | -89.59 | -10.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 87-96 | 47.5 | 53.7 | -6.2 | -26.95 | -14.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 11-52 | 17.5 | 30.6 | -13.1 | -18.92 | -30.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 114-235 | 32.7 | 30.0 | 2.7 | -16.08 | -4.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 183-102 | 64.2 | 67.5 | -3.3 | -16.18 | -5.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 88-195 | 31.1 | 44.1 | -13.0 | -38.59 | -13.6 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.0 pts from its base (44.1%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 341-136 | 71.5 | 67.5 | 4.0 | -29.18 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 182-226 | 44.6 | 45.7 | -1.1 | -36.48 | -8.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 88-230 | 27.7 | 30.7 | -3.0 | -47.8 | -15.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 86-229 | 27.3 | 30.7 | -3.4 | -48.99 | -15.6 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 86-203 | 29.8 | 43.2 | -13.4 | -44.33 | -15.3 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.4 pts from its base (43.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 174-227 | 43.4 | 45.0 | -1.6 | -38.51 | -9.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 56-144 | 28.0 | 29.9 | -1.9 | -17.14 | -8.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 57-145 | 28.2 | 29.9 | -1.7 | -18.54 | -9.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 58-49 | 54.2 | 53.3 | 0.9 | +20.77 | 19.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-34 | 30.6 | 31.8 | -1.2 | +10.63 | 21.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-40 | 16.7 | 31.0 | -14.3 | -11.16 | -23.2 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 159-145 | 52.3 | 48.9 | 3.4 | +11.93 | 3.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 45-88 | 33.8 | 31.2 | 2.7 | -4.06 | -3.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 75-169 | 30.7 | 31.2 | -0.4 | -20.01 | -8.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 82-111 | 42.5 | 42.4 | 0.1 | +11.49 | 6.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 62-124 | 33.3 | 30.8 | 2.5 | +16.57 | 8.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 73-161 | 31.2 | 31.2 | -0.0 | -15.13 | -6.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 48-87 | 35.6 | 30.8 | 4.7 | +17.04 | 12.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 55-81 | 40.4 | 30.2 | 10.2 | +20.72 | 15.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 39-68 | 36.4 | 31.6 | 4.8 | +8.67 | 8.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 80-117 | 40.6 | 41.7 | -1.1 | +4.92 | 2.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 30-74 | 28.8 | 30.1 | -1.2 | -9.53 | -9.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 45-88 | 33.8 | 31.2 | 2.7 | -4.06 | -3.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 63-131 | 32.5 | 30.8 | 1.7 | +10.97 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 52-138 | 27.4 | 29.7 | -2.4 | -17.38 | -9.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 75-169 | 30.7 | 31.2 | -0.4 | -20.01 | -8.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 18-90 | 16.7 | 30.8 | -14.2 | -25.85 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 19-53 | 26.4 | 34.5 | -8.1 | +2.45 | 3.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 30-61 | 33.0 | 32.0 | 0.9 | -8.41 | -9.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 36-77 | 31.9 | 31.1 | 0.7 | -8.19 | -7.2 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 4-19 | 17.4 | 29.3 | -11.9 | -6.3 | -27.4 |  |  | keep collecting (23/30) |
| money_moving+pin_value | moneyline | 14-39 | 26.4 | 34.0 | -7.6 | +9.77 | 18.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-13 | 48.0 | 42.5 | 5.5 | +8.88 | 35.5 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | moneyline | 6-12 | 33.3 | 29.3 | 4.0 | +11.45 | 63.6 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | moneyline | 14-43 | 24.6 | 35.1 | -10.5 | +5.77 | 10.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 50-106 | 32.1 | 32.7 | -0.7 | -30.86 | -19.8 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 27-30 | 47.4 | 35.1 | 12.3 | +15.22 | 26.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 42-92 | 31.3 | 31.8 | -0.4 | -24.95 | -18.6 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 115-68 | 62.8 | 65.3 | -2.4 | -6.73 | -3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 16-15 | 51.6 | 36.0 | 15.6 | +5.29 | 17.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 19-23 | 45.2 | 38.2 | 7.1 | +0.75 | 1.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 34-84 | 28.8 | 30.7 | -1.9 | -28.85 | -24.4 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-8 | 57.9 | 64.2 | -6.3 | -1.68 | -8.8 |  |  | keep collecting (19/30) |
| follow_move+pin_value | moneyline | 6-10 | 37.5 | 42.2 | -4.7 | +5.52 | 34.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 3-7 | 30.0 | 29.3 | 0.7 | +6.5 | 65.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 2-3 | 40.0 | 29.3 | 10.7 | -0.1 | -2.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 49-33 | 59.8 | 48.2 | 11.6 | +8.83 | 10.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 62-58 | 51.7 | 48.5 | 3.2 | -5.09 | -4.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 39-42 | 48.1 | 49.2 | -1.0 | -8.57 | -10.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-5 | 54.5 | 51.1 | 3.5 | +0.15 | 1.3 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 90-70 | 56.2 | 48.8 | 7.5 | +6.91 | 4.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.9 | 10.6 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 61-58 | 51.3 | 48.7 | 2.5 | -5.98 | -5.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 228-223 | 50.6 | 49.2 | 1.3 | -16.9 | -3.7 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 201-218 | 48.0 | 50.2 | -2.2 | -35.17 | -8.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 27-25 | 51.9 | 50.8 | 1.2 | -0.37 | -0.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 92-73 | 55.8 | 49.0 | 6.8 | +7.08 | 4.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 61-58 | 51.3 | 50.5 | 0.8 | -2.82 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 229-222 | 50.8 | 49.3 | 1.5 | -14.77 | -3.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 175-180 | 49.3 | 49.8 | -0.5 | -22.03 | -6.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 34-32 | 51.5 | 51.3 | 0.2 | -1.06 | -1.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 126-128 | 49.6 | 48.9 | 0.7 | -19.16 | -7.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 59-57 | 50.9 | 50.4 | 0.5 | -3.75 | -3.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 480-467 | 50.7 | 49.3 | 1.4 | -34.55 | -3.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 36-32 | 52.9 | 51.4 | 1.6 | +0.76 | 1.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 124-119 | 51.0 | 49.9 | 1.1 | -10.33 | -4.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 34-33 | 50.7 | 50.6 | 0.1 | -2.19 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 178-180 | 49.7 | 49.8 | -0.1 | -19.3 | -5.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 13-13 | 50.0 | 51.8 | -1.8 | -1.52 | -5.9 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_ratio | spread | 27-25 | 51.9 | 50.8 | 1.2 | -0.37 | -0.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 36-32 | 52.9 | 51.4 | 1.6 | +0.76 | 1.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 12-9 | 57.1 | 49.8 | 7.3 | +1.37 | 6.5 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 126-128 | 49.6 | 49.0 | 0.6 | -19.22 | -7.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 61-58 | 51.3 | 50.5 | 0.8 | -2.82 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 214-213 | 50.1 | 48.7 | 1.4 | -19.72 | -4.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 32-35 | 47.8 | 49.9 | -2.2 | -6.32 | -9.4 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 373-362 | 50.7 | 48.8 | 2.0 | -26.56 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 74-64 | 53.6 | 47.9 | 5.7 | -0.73 | -0.5 |  |  | no edge shown yet |
| money_level+money_moving | spread | 372-363 | 50.6 | 48.8 | 1.9 | -28.47 | -3.9 |  |  | no edge shown yet |
| money_level+pin_move | spread | 157-168 | 48.3 | 49.4 | -1.1 | -26.87 | -8.3 |  |  | no edge shown yet |
| money_level+pin_value | spread | 134-130 | 50.8 | 48.4 | 2.4 | -14.53 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 17-17 | 50.0 | 51.2 | -1.2 | -2.46 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 55-65 | 45.8 | 50.7 | -4.9 | -15.24 | -12.7 |  |  | no edge shown yet |
| money_delta+money_level | spread | 54-53 | 50.5 | 49.9 | 0.6 | -4.34 | -4.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 94-103 | 47.7 | 50.7 | -2.9 | -18.06 | -9.2 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 43-34 | 55.8 | 51.0 | 4.9 | +3.68 | 4.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 93-101 | 47.9 | 50.6 | -2.7 | -17.04 | -8.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 85-80 | 51.5 | 51.7 | -0.2 | -1.14 | -0.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 21-8 | 72.4 | 51.8 | 20.7 | +11.09 | 38.2 |  |  | keep collecting (29/30) |
| rlm_quiet+sharp_gap | spread | 36-22 | 62.1 | 51.9 | 10.2 | +10.93 | 18.8 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 16-17 | 48.5 | 50.4 | -1.9 | -2.61 | -7.9 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 49-61 | 44.5 | 51.5 | -7.0 | -16.33 | -14.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 23-33 | 41.1 | 50.3 | -9.2 | -12.47 | -22.3 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.9 | 46.1 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 20-22 | 47.6 | 51.5 | -3.9 | -3.9 | -9.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 23-24 | 48.9 | 51.9 | -3.0 | -2.71 | -5.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 35-22 | 61.4 | 51.9 | 9.5 | +9.98 | 17.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 48-47 | 50.5 | 52.1 | -1.6 | -2.43 | -2.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 11-3 | 78.6 | 52.2 | 26.3 | +7.11 | 50.8 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_quiet | spread | 6-3 | 66.7 | 52.2 | 14.5 | +2.18 | 24.2 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | spread | 11-9 | 55.0 | 50.8 | 4.2 | +0.66 | 3.3 |  |  | keep collecting (20/30) |
| follow_move+money_delta | total | 142-132 | 51.8 | 49.7 | 2.1 | -1.86 | -0.7 |  |  | no edge shown yet |
| money_level+money_moving | total | 310-309 | 50.1 | 50.1 | 0.0 | -27.45 | -4.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 304-301 | 50.2 | 50.1 | 0.2 | -24.73 | -4.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 504-523 | 49.1 | 49.9 | -0.8 | -63.34 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 83-77 | 51.9 | 50.4 | 1.5 | -3.45 | -2.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 45-32 | 58.4 | 50.1 | 8.3 | +8.09 | 10.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 94-82 | 53.4 | 50.2 | 3.2 | +1.65 | 0.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 325-342 | 48.7 | 49.9 | -1.2 | -45.33 | -6.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 333-342 | 49.3 | 49.9 | -0.5 | -38.03 | -5.6 |  |  | DROP: below break-even |
| money_level+pin_move | total | 170-157 | 52.0 | 50.0 | 1.9 | -2.46 | -0.8 |  |  | no edge shown yet |
| money_level+pin_value | total | 140-126 | 52.6 | 50.2 | 2.4 | -0.8 | -0.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 122-123 | 49.8 | 50.0 | -0.2 | -12.97 | -5.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 182-209 | 46.5 | 49.7 | -3.1 | -41.35 | -10.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 212-217 | 49.4 | 49.9 | -0.4 | -23.51 | -5.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 117-136 | 46.2 | 49.7 | -3.4 | -28.52 | -11.3 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 175-160 | 52.2 | 49.7 | 2.5 | +0.25 | 0.1 |  |  | no edge shown yet |
| follow_move+money_level | total | 243-232 | 51.2 | 50.1 | 1.1 | -11.16 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_value | total | 111-107 | 50.9 | 50.0 | 0.9 | -6.91 | -3.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 120-123 | 49.4 | 50.0 | -0.6 | -14.94 | -6.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 121-125 | 49.2 | 50.0 | -0.8 | -15.99 | -6.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 74-70 | 51.4 | 50.2 | 1.2 | -4.08 | -2.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 76-70 | 52.1 | 50.1 | 1.9 | -2.3 | -1.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 61-47 | 56.5 | 50.2 | 6.3 | +7.27 | 6.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 26-16 | 61.9 | 49.9 | 12.0 | +7.06 | 16.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 19-15 | 55.9 | 49.8 | 6.1 | +2.13 | 6.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 54-65 | 45.4 | 49.6 | -4.2 | -15.32 | -12.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 175-157 | 52.7 | 49.7 | 3.0 | +3.25 | 1.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 111-132 | 45.7 | 49.7 | -4.0 | -29.97 | -12.3 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 77-69 | 52.7 | 49.8 | 3.0 | +1.32 | 0.9 |  |  | no edge shown yet |
| money_delta+pin_move | total | 98-91 | 51.9 | 49.7 | 2.2 | -1.26 | -0.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 213-219 | 49.3 | 49.9 | -0.5 | -24.55 | -5.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 239-251 | 48.8 | 49.9 | -1.1 | -32.47 | -6.6 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 38-50 | 43.2 | 49.7 | -6.5 | -15.25 | -17.3 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | total | 14-11 | 56.0 | 49.9 | 6.1 | +1.51 | 6.0 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | total | 25-13 | 65.8 | 50.0 | 15.8 | +9.3 | 24.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 107-95 | 53.0 | 49.7 | 3.3 | +3.35 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 198-179 | 52.5 | 49.7 | 2.8 | +2.53 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 47-35 | 57.3 | 49.7 | 7.6 | +8.18 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 78-60 | 56.5 | 49.8 | 6.7 | +11.21 | 8.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 119-103 | 53.6 | 49.7 | 3.9 | +6.07 | 2.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 192-174 | 52.5 | 49.7 | 2.8 | +2.04 | 0.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 122-107 | 53.3 | 49.7 | 3.6 | +4.81 | 2.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 115-97 | 54.2 | 49.7 | 4.5 | +8.51 | 4.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 41-36 | 53.2 | 49.7 | 3.5 | +1.15 | 1.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 107-95 | 53.0 | 49.7 | 3.3 | +3.35 | 1.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 122-107 | 53.3 | 49.7 | 3.6 | +4.81 | 2.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 44-38 | 53.7 | 49.8 | 3.9 | +1.85 | 2.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 198-179 | 52.5 | 49.7 | 2.8 | +2.53 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 69-55 | 55.6 | 49.6 | 6.0 | +8.37 | 6.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 112-86 | 56.6 | 49.7 | 6.9 | +16.68 | 8.4 |  |  | no edge shown yet |
| money_delta+pin_value | total | 53-39 | 57.6 | 49.8 | 7.8 | +8.89 | 9.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 83-104 | 44.4 | 49.7 | -5.3 | -27.63 | -14.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 49-58 | 45.8 | 49.6 | -3.8 | -13.03 | -12.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 93-109 | 46.0 | 49.6 | -3.6 | -23.42 | -11.6 |  |  | DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 225-322 | 41.1 | -1.3 | -6.2 |  |
| rlm_quiet | close | 3k+ bets | 103-133 | 43.6 | 1.0 | -7.4 |  |
| rlm_quiet | close | <1k bets | 53-69 | 43.4 | 1.1 | -5.7 |  |
| rlm_quiet | close | pin $1-2k | 111-166 | 40.1 | -3.9 | -10.1 |  |
| rlm_quiet | close | pin $2k+ | 115-138 | 45.5 | 6.7 | 3.0 |  |
| rlm_quiet | close | pin limit <$1k | 66-64 | 50.8 | 1.3 | -2.4 |  |
| pin_move | close | 1-3k bets | 510-489 | 51.1 | 1.6 | 0.5 |  |
| pin_move | close | 3k+ bets | 201-227 | 47.0 | -3.1 | -10.3 |  |
| pin_move | close | <1k bets | 118-110 | 51.8 | 1.5 | 1.8 |  |
| pin_move | close | pin $1-2k | 382-376 | 50.4 | 0.6 | 0.1 |  |
| pin_move | close | pin $2k+ | 311-321 | 49.2 | -0.4 | -5.5 |  |
| pin_move | close | pin limit <$1k | 136-132 | 50.7 | 1.1 | -1.3 |  |
| money_delta | close | 1-3k bets | 291-371 | 44.0 | -0.7 | -7.4 |  |
| money_delta | close | 3k+ bets | 131-158 | 45.3 | 1.3 | -0.7 |  |
| money_delta | close | <1k bets | 57-95 | 37.5 | -5.6 | -21.7 |  |
| money_delta | close | pin $1-2k | 177-178 | 49.9 | 3.7 | 3.0 |  |
| money_delta | close | pin $2k+ | 127-169 | 42.9 | 1.4 | -8.3 |  |
| money_delta | close | pin limit <$1k | 68-80 | 45.9 | -3.4 | -9.0 |  |
| pin_rlm | close | 1-3k bets | 133-160 | 45.4 | 3.2 | 7.3 |  |
| pin_rlm | close | 3k+ bets | 54-75 | 41.9 | -0.9 | -12.0 |  |
| pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 15.3 |  |
| pin_rlm | close | pin $1-2k | 99-110 | 47.4 | 3.2 | 10.4 |  |
| pin_rlm | close | pin $2k+ | 66-112 | 37.1 | 0.5 | -9.8 |  |
| pin_rlm | close | pin limit <$1k | 56-48 | 53.8 | 4.9 | 11.7 |  |
| follow_move | close | 1-3k bets | 839-794 | 51.4 | 1.0 | -4.6 |  |
| follow_move | close | 3k+ bets | 322-310 | 50.9 | 0.4 | -5.8 |  |
| follow_move | close | <1k bets | 212-188 | 53.0 | 1.7 | -6.1 |  |
| follow_move | close | pin $1-2k | 426-466 | 47.8 | -2.4 | -9.0 |  |
| follow_move | close | pin $2k+ | 384-340 | 53.0 | 2.4 | -2.3 |  |
| follow_move | close | pin limit <$1k | 173-161 | 51.8 | 2.0 | -1.2 |  |
| rlm_ratio | close | 1-3k bets | 204-266 | 43.4 | -0.3 | -5.3 |  |
| rlm_ratio | close | 3k+ bets | 80-89 | 47.3 | 3.4 | -0.4 |  |
| rlm_ratio | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| rlm_ratio | close | pin $1-2k | 123-130 | 48.6 | 3.1 | 5.1 |  |
| rlm_ratio | close | pin $2k+ | 65-97 | 40.1 | 2.1 | -11.7 |  |
| rlm_ratio | close | pin limit <$1k | 68-60 | 53.1 | 3.9 | 2.4 |  |
| money_level | close | 1-3k bets | 1065-777 | 57.8 | 2.8 | -2.3 |  |
| money_level | close | 3k+ bets | 398-344 | 53.6 | -1.0 | -6.8 |  |
| money_level | close | <1k bets | 256-185 | 58.0 | 2.6 | -5.9 |  |
| money_level | close | pin $1-2k | 516-457 | 53.0 | -0.5 | -6.0 |  |
| money_level | close | pin $2k+ | 467-375 | 55.5 | -1.2 | -8.1 |  |
| money_level | close | pin limit <$1k | 195-182 | 51.7 | 1.4 | -1.8 |  |
| sharp_gap | close | 1-3k bets | 812-952 | 46.0 | -1.5 | -8.4 |  |
| sharp_gap | close | 3k+ bets | 339-380 | 47.1 | -0.5 | -3.5 |  |
| sharp_gap | close | <1k bets | 202-215 | 48.4 | 0.4 | -8.2 |  |
| sharp_gap | close | pin $1-2k | 447-489 | 47.8 | -0.7 | -4.6 |  |
| sharp_gap | close | pin $2k+ | 373-438 | 46.0 | -0.6 | -6.2 |  |
| sharp_gap | close | pin limit <$1k | 175-186 | 48.5 | -1.0 | -4.7 |  |
| money_moving | close | 1-3k bets | 826-945 | 46.6 | -1.2 | -7.9 |  |
| money_moving | close | 3k+ bets | 342-379 | 47.4 | -0.6 | -4.0 |  |
| money_moving | close | <1k bets | 199-214 | 48.2 | 0.4 | -7.4 |  |
| money_moving | close | pin $1-2k | 447-491 | 47.7 | -1.0 | -4.9 |  |
| money_moving | close | pin $2k+ | 379-432 | 46.7 | 0.1 | -5.3 |  |
| money_moving | close | pin limit <$1k | 175-192 | 47.7 | -1.8 | -6.2 |  |
| pin_value | close | 1-3k bets | 371-350 | 51.5 | 2.8 | 3.5 |  |
| pin_value | close | 3k+ bets | 123-149 | 45.2 | -3.8 | -12.4 |  |
| pin_value | close | <1k bets | 88-78 | 53.0 | 5.2 | 6.2 |  |
| pin_value | close | pin $1-2k | 269-288 | 48.3 | -0.5 | -4.0 |  |
| pin_value | close | pin $2k+ | 173-184 | 48.5 | 1.1 | -0.1 |  |
| pin_value | close | pin limit <$1k | 142-106 | 57.3 | 7.4 | 10.4 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.1 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 330-360 | 47.8 | -1.9 | -7.3 |  |
| consensus_gap | close | 3k+ bets | 130-144 | 47.4 | -3.2 | -1.9 |  |
| consensus_gap | close | <1k bets | 73-100 | 42.2 | -4.6 | -20.1 |  |
| consensus_gap | close | pin $1-2k | 164-163 | 50.2 | -0.1 | 0.7 |  |
| consensus_gap | close | pin $2k+ | 166-155 | 51.7 | -0.7 | -0.2 |  |
| consensus_gap | close | pin limit <$1k | 64-58 | 52.5 | 2.5 | 1.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 127-107 | 54.3 | 3.0 | 1.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 218-138 | 61.2 | 2.8 | 2.2 |  |
| consensus_gap+money_moving | close | 1-3k bets | 141-190 | 42.6 | -4.1 | -8.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 90-68 | 57.0 | 6.3 | 16.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 129-131 | 49.6 | 2.7 | 1.5 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 139-195 | 41.6 | -4.6 | -9.6 |  |
| follow_move+money_level | close | 1-3k bets | 507-360 | 58.5 | 3.1 | -2.7 |  |
| follow_move+money_moving | close | 1-3k bets | 461-502 | 47.9 | -0.7 | -6.8 |  |
| follow_move+pin_move | close | 1-3k bets | 360-371 | 49.2 | -0.1 | -4.8 |  |
| follow_move+pin_value | close | 1-3k bets | 125-112 | 52.7 | 3.6 | 3.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 462-503 | 47.9 | -0.5 | -6.2 |  |
| money_level+money_moving | close | 1-3k bets | 579-507 | 53.3 | 1.3 | -3.3 |  |
| money_level+pin_move | close | 1-3k bets | 286-231 | 55.3 | 2.7 | 0.6 |  |
| money_level+pin_value | close | 1-3k bets | 185-153 | 54.7 | 5.1 | 2.2 |  |
| money_level+sharp_gap | close | 1-3k bets | 560-501 | 52.8 | 1.0 | -3.5 |  |
| money_moving+pin_move | close | 1-3k bets | 295-300 | 49.6 | 1.2 | -0.2 |  |
| money_moving+pin_value | close | 1-3k bets | 163-176 | 48.1 | 0.2 | -3.7 |  |
| money_moving+sharp_gap | close | 1-3k bets | 784-910 | 46.3 | -1.4 | -7.6 |  |
| pin_move+pin_value | close | 1-3k bets | 159-146 | 52.1 | 2.4 | 1.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 299-306 | 49.4 | 1.2 | -0.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 164-182 | 47.4 | -0.5 | -5.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 225-322 | 41.1 | -1.3 | -6.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 117-198 | 37.1 | -4.7 | -12.1 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-71 | 33.0 | -6.0 | -16.8 |  |
| follow_move+money_delta | close | 1-3k bets | 151-187 | 44.7 | -0.9 | -9.7 |  |
| money_delta+money_level | close | 1-3k bets | 102-95 | 51.8 | 4.1 | 5.9 |  |
| money_delta+money_moving | close | 1-3k bets | 216-298 | 42.0 | -1.1 | -8.7 |  |
| money_delta+pin_value | close | 1-3k bets | 60-56 | 51.7 | 3.8 | 2.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 215-295 | 42.2 | -1.0 | -8.4 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 107-121 | 46.9 | 0.7 | -2.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 25-31 | 44.6 | 5.1 | 23.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 52-40 | 56.5 | 9.1 | 9.7 |  |
| pin_move+pin_rlm | close | 1-3k bets | 123-133 | 48.0 | 4.3 | 7.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 37-35 | 51.4 | 4.5 | 18.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 133-160 | 45.4 | 3.2 | 7.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 75-89 | 45.7 | 3.3 | 3.7 |  |
| money_moving+pin_rlm | close | 1-3k bets | 128-152 | 45.7 | 3.3 | 8.7 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 31-39 | 44.3 | 3.1 | 8.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 204-266 | 43.4 | -0.3 | -5.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 108-139 | 43.7 | -0.1 | -9.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 85-78 | 52.1 | 3.9 | 1.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 197-255 | 43.6 | -0.2 | -4.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 109-117 | 48.2 | 3.8 | 2.6 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 36-32 | 52.9 | 4.7 | 1.8 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 204-266 | 43.4 | -0.3 | -5.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-43 | 33.8 | -4.0 | -7.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 102-128 | 44.3 | 1.2 | -4.7 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 111-194 | 36.4 | -5.3 | -13.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 105-143 | 42.3 | -1.4 | -6.8 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 48-87 | 35.6 | -4.4 | -15.2 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 102-128 | 44.3 | 1.2 | -4.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 94-170 | 35.6 | -4.8 | -12.2 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 65-109 | 37.4 | -5.3 | -19.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 27-36 | 42.9 | -4.2 | -1.3 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.5 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 50-47 | 51.5 | -0.2 | -4.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 54-84 | 39.1 | -8.5 | -1.7 |  |
| consensus_gap+pin_move | close | 3k+ bets | 41-38 | 51.9 | -0.2 | -1.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 7-12 | 36.8 | -6.4 | -9.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 49-49 | 50.0 | 2.3 | 0.4 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 7-12 | 36.8 | -4.9 | -9.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 54-85 | 38.8 | -8.4 | -0.5 |  |
| follow_move+money_moving | close | 3k+ bets | 170-187 | 47.6 | -0.9 | -7.9 |  |
| follow_move+pin_move | close | 3k+ bets | 158-168 | 48.5 | -1.6 | -7.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 49-56 | 46.7 | 2.9 | -0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 53-57 | 48.2 | -1.5 | -9.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 80-89 | 47.3 | 3.4 | -0.4 |  |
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
| pin_rlm+rlm_ratio | close | 3k+ bets | 49-56 | 46.7 | 2.9 | -0.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 54-75 | 41.9 | -0.9 | -12.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 15-15 | 50.0 | -0.3 | -5.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 65-84 | 43.6 | -5.2 | -13.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 80-89 | 47.3 | 3.4 | -0.4 |  |
| follow_move+money_delta | close | 3k+ bets | 65-77 | 45.8 | 1.2 | -5.6 |  |
| money_level+money_moving | close | 3k+ bets | 212-205 | 50.8 | -1.3 | -5.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 206-202 | 50.5 | -1.3 | -5.4 |  |
| follow_move+money_level | close | 3k+ bets | 170-137 | 55.4 | -0.5 | -7.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 26-19 | 57.8 | 9.8 | 18.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 79-72 | 52.3 | -5.6 | -11.4 |  |
| money_level+pin_move | close | 3k+ bets | 92-102 | 47.4 | -6.9 | -15.3 |  |
| money_level+pin_value | close | 3k+ bets | 64-78 | 45.1 | -5.4 | -16.1 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 13-20 | 39.4 | -1.2 | -10.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 103-133 | 43.6 | 1.0 | -7.4 |  |
| money_delta+money_moving | close | 3k+ bets | 100-121 | 45.2 | 2.2 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 44-60 | 42.3 | 0.8 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 58-76 | 43.3 | 0.7 | -8.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 55-75 | 42.3 | -0.3 | -10.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-28 | 39.1 | -1.7 | 17.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 30-44 | 40.5 | -1.1 | -13.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 98-118 | 45.4 | 2.4 | 2.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 57-69 | 45.2 | 1.5 | -4.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 25-38 | 39.7 | -1.8 | -14.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 16-23 | 41.0 | -8.3 | -22.0 |  |
| money_delta+money_level | close | 3k+ bets | 41-33 | 55.4 | 8.3 | 12.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 16-14 | 53.3 | 6.7 | 14.2 |  |
| money_delta+pin_value | close | 3k+ bets | 29-26 | 52.7 | 4.5 | -0.3 |  |
| money_delta+pin_move | close | 3k+ bets | 53-64 | 45.3 | -0.9 | -9.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 35-40 | 46.7 | 3.3 | -3.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 45-41 | 52.3 | 8.9 | 10.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.1 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 132-111 | 54.3 | 2.0 | -6.7 |  |
| money_level+sharp_gap | close | <1k bets | 136-112 | 54.8 | 2.1 | -6.7 |  |
| money_moving+sharp_gap | close | <1k bets | 195-210 | 48.1 | 0.4 | -7.7 |  |
| consensus_gap+money_level | close | <1k bets | 43-33 | 56.6 | -0.9 | -14.2 |  |
| consensus_gap+money_moving | close | <1k bets | 29-49 | 37.2 | -7.4 | -23.5 |  |
| consensus_gap+pin_move | close | <1k bets | 11-17 | 39.3 | -11.5 | -18.0 |  |
| consensus_gap+pin_value | close | <1k bets | 24-25 | 49.0 | 4.4 | 11.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 30-51 | 37.0 | -7.5 | -24.6 |  |
| money_level+pin_move | close | <1k bets | 64-57 | 52.9 | -0.3 | -5.5 |  |
| money_level+pin_value | close | <1k bets | 36-32 | 52.9 | 3.4 | -1.0 |  |
| money_moving+pin_move | close | <1k bets | 65-65 | 50.0 | 2.1 | 5.0 |  |
| money_moving+pin_value | close | <1k bets | 32-30 | 51.6 | 5.2 | 13.0 |  |
| pin_move+pin_value | close | <1k bets | 41-36 | 53.2 | 4.3 | 5.3 |  |
| pin_move+sharp_gap | close | <1k bets | 65-66 | 49.6 | 1.4 | 1.8 |  |
| pin_value+sharp_gap | close | <1k bets | 32-29 | 52.5 | 5.7 | 14.8 |  |
| follow_move+money_delta | close | <1k bets | 31-39 | 44.3 | 0.3 | -10.3 |  |
| follow_move+money_moving | close | <1k bets | 104-99 | 51.2 | 2.6 | -1.2 |  |
| follow_move+pin_move | close | <1k bets | 81-72 | 52.9 | 2.4 | 3.7 |  |
| follow_move+sharp_gap | close | <1k bets | 105-99 | 51.5 | 2.3 | -2.7 |  |
| money_delta+money_moving | close | <1k bets | 41-74 | 35.7 | -5.5 | -23.0 |  |
| money_delta+pin_move | close | <1k bets | 17-28 | 37.8 | -7.0 | -23.9 |  |
| money_delta+sharp_gap | close | <1k bets | 41-74 | 35.7 | -5.5 | -23.0 |  |
| follow_move+rlm_quiet | close | <1k bets | 53-69 | 43.4 | 1.1 | -5.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 16-20 | 44.4 | 3.7 | -5.7 |  |
| money_delta+rlm_ratio | close | <1k bets | 24-31 | 43.6 | 1.0 | -10.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-29 | 55.4 | 13.1 | 25.7 |  |
| money_moving+rlm_ratio | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 28-25 | 52.8 | 11.3 | 20.4 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-29 | 54.7 | 11.9 | 20.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 50-51 | 49.5 | 5.8 | 5.4 |  |
| follow_move+money_level | close | <1k bets | 121-81 | 59.9 | 3.0 | -5.8 |  |
| consensus_gap+money_delta | close | <1k bets | 8-24 | 25.0 | -11.0 | -35.2 |  |
| consensus_gap+pin_rlm | close | <1k bets | 3-7 | 30.0 | -3.4 | 12.2 |  |
| money_delta+pin_rlm | close | <1k bets | 15-25 | 37.5 | -3.2 | -17.6 |  |
| money_moving+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 15.3 |  |
| pin_rlm+sharp_gap | close | <1k bets | 34-35 | 49.3 | 6.6 | 15.3 |  |
| money_delta+pin_value | close | <1k bets | 11-10 | 52.4 | 6.3 | 16.3 |  |
| consensus_gap+follow_move | close | <1k bets | 20-22 | 47.6 | -4.4 | -23.3 |  |
| follow_move+pin_rlm | close | <1k bets | 28-24 | 53.8 | 9.5 | 20.6 |  |
| follow_move+pin_value | close | <1k bets | 31-20 | 60.8 | 11.9 | 15.4 |  |
| pin_move+pin_rlm | close | <1k bets | 32-29 | 52.5 | 8.0 | 20.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 24-20 | 54.5 | 9.2 | 29.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 28-25 | 52.8 | 7.2 | 17.5 |  |
| pin_rlm+pin_value | close | <1k bets | 9-5 | 64.3 | 19.3 | 47.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 20.1 | 52.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 28-24 | 53.8 | 9.5 | 20.6 |  |
| pin_value+rlm_quiet | close | <1k bets | 9-7 | 56.2 | 6.7 | 8.1 |  |
| pin_value+rlm_ratio | close | <1k bets | 7-3 | 70.0 | 21.1 | 33.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -7.1 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-24 | 38.5 | -6.0 | -23.1 |  |
| money_level+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 0.1 | -10.3 |  |
| money_level+pin_rlm | close | <1k bets | 11-13 | 45.8 | 0.5 | -9.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-7 | 12.5 | -23.9 | -76.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 63-59 | 51.6 | -0.3 | -3.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 72-86 | 45.6 | -3.0 | -3.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 65-58 | 52.8 | 1.3 | 10.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 17-19 | 47.2 | 5.3 | 31.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 93-94 | 49.7 | 2.7 | -0.2 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 19-16 | 54.3 | 9.2 | 16.2 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 70-84 | 45.5 | -2.4 | -3.0 |  |
| follow_move+money_moving | close | pin $1-2k | 253-290 | 46.6 | -2.4 | -7.1 |  |
| follow_move+pin_move | close | pin $1-2k | 264-292 | 47.5 | -2.2 | -6.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 84-89 | 48.6 | 3.2 | 8.4 |  |
| follow_move+pin_value | close | pin $1-2k | 94-106 | 47.0 | -2.4 | -11.2 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 123-130 | 48.6 | 3.1 | 5.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 257-289 | 47.1 | -1.9 | -6.4 |  |
| money_moving+pin_move | close | pin $1-2k | 226-239 | 48.6 | -0.4 | -0.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 96-103 | 48.2 | 3.7 | 12.8 |  |
| money_moving+pin_value | close | pin $1-2k | 111-140 | 44.2 | -4.0 | -13.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 121-123 | 49.6 | 3.8 | 7.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 431-472 | 47.7 | -0.8 | -4.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 96-100 | 49.0 | 3.8 | 12.7 |  |
| pin_move+pin_value | close | pin $1-2k | 112-136 | 45.2 | -4.6 | -13.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 93-91 | 50.5 | 4.3 | 10.9 |  |
| pin_move+sharp_gap | close | pin $1-2k | 228-244 | 48.3 | -0.4 | -0.9 |  |
| pin_rlm+pin_value | close | pin $1-2k | 23-33 | 41.1 | -7.4 | -16.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 84-89 | 48.6 | 3.2 | 8.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 99-110 | 47.4 | 3.2 | 10.4 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 27-29 | 48.2 | -0.9 | -8.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 111-137 | 44.8 | -3.4 | -12.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 123-130 | 48.6 | 3.1 | 5.1 |  |
| follow_move+money_level | close | pin $1-2k | 256-237 | 51.9 | -1.8 | -8.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 55-45 | 55.0 | 7.1 | 7.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 301-295 | 50.5 | -0.9 | -6.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 9-16 | 36.0 | -6.1 | -14.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 111-166 | 40.1 | -3.9 | -10.1 |  |
| money_level+money_moving | close | pin $1-2k | 304-298 | 50.5 | -1.0 | -6.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 98-78 | 55.7 | -0.9 | -4.0 |  |
| money_level+pin_value | close | pin $1-2k | 129-123 | 51.2 | 1.4 | -4.7 |  |
| money_level+pin_move | close | pin $1-2k | 208-191 | 52.1 | -0.2 | -4.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 64-87 | 42.4 | -1.7 | 0.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 77-100 | 43.5 | -1.8 | 0.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 38-56 | 40.4 | -3.4 | 3.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 51-73 | 41.1 | -2.0 | 1.2 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 65-88 | 42.5 | -1.7 | -0.1 |  |
| money_level+pin_rlm | close | pin $1-2k | 38-32 | 54.3 | 7.9 | 7.1 |  |
| follow_move+money_delta | close | pin $1-2k | 95-100 | 48.7 | 2.4 | -1.5 |  |
| money_delta+money_moving | close | pin $1-2k | 124-139 | 47.1 | 2.5 | 0.4 |  |
| money_delta+pin_move | close | pin $1-2k | 90-90 | 50.0 | 2.9 | 3.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 59-64 | 48.0 | 4.1 | 5.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 70-70 | 50.0 | 4.8 | 3.0 |  |
| money_delta+sharp_gap | close | pin $1-2k | 124-137 | 47.5 | 2.9 | 1.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 59-51 | 53.6 | 5.5 | 4.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 23-28 | 45.1 | 3.2 | 8.5 |  |
| money_delta+pin_value | close | pin $1-2k | 50-51 | 49.5 | 1.2 | -2.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 36-55 | 39.6 | -4.4 | -15.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 20-41 | 32.8 | -16.3 | -36.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 57-43 | 57.0 | 3.2 | -3.4 |  |
| consensus_gap+money_delta | close | pin $2k+ | 13-30 | 30.2 | -6.4 | -38.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 112-78 | 58.9 | -2.8 | -7.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 62-91 | 40.5 | -6.8 | -6.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 56-50 | 52.8 | 1.4 | -0.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 62-67 | 48.1 | 3.3 | 6.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-18 | 21.7 | -14.3 | -52.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 63-95 | 39.9 | -7.7 | -7.3 |  |
| follow_move+money_delta | close | pin $2k+ | 51-71 | 41.8 | 0.9 | -12.3 |  |
| follow_move+money_level | close | pin $2k+ | 208-141 | 59.6 | 1.0 | -4.5 |  |
| follow_move+money_moving | close | pin $2k+ | 179-192 | 48.2 | 0.9 | -7.6 |  |
| follow_move+pin_move | close | pin $2k+ | 242-229 | 51.4 | 1.6 | -2.8 |  |
| follow_move+pin_value | close | pin $2k+ | 60-47 | 56.1 | 7.6 | 14.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 65-97 | 40.1 | 2.1 | -11.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 176-193 | 47.7 | 0.5 | -8.1 |  |
| money_delta+money_level | close | pin $2k+ | 37-30 | 55.2 | 10.7 | 13.6 |  |
| money_delta+money_moving | close | pin $2k+ | 95-133 | 41.7 | 2.2 | -8.3 |  |
| money_delta+pin_move | close | pin $2k+ | 50-79 | 38.8 | -3.9 | -20.7 |  |
| money_delta+pin_value | close | pin $2k+ | 28-29 | 49.1 | 3.1 | -6.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-50 | 39.8 | 1.8 | -13.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 93-132 | 41.3 | 1.8 | -9.0 |  |
| money_level+money_moving | close | pin $2k+ | 249-235 | 51.4 | -0.9 | -6.5 |  |
| money_level+pin_move | close | pin $2k+ | 156-132 | 54.2 | -1.7 | -6.2 |  |
| money_level+pin_value | close | pin $2k+ | 84-87 | 49.1 | -0.6 | -9.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-21 | 47.5 | 1.6 | -2.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 245-238 | 50.7 | -1.6 | -7.2 |  |
| money_moving+pin_move | close | pin $2k+ | 155-178 | 46.5 | -0.4 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 89-102 | 46.6 | -0.1 | -0.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 65-95 | 40.6 | 2.6 | -10.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 368-427 | 46.3 | -0.2 | -5.6 |  |
| pin_move+pin_value | close | pin $2k+ | 83-73 | 53.2 | 4.1 | 2.4 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 50-67 | 42.7 | 3.3 | -5.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 154-181 | 46.0 | -1.0 | -8.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-9 | 52.6 | 6.3 | 2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 89-106 | 45.6 | -1.2 | -2.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 65-97 | 40.1 | 2.1 | -11.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -8.1 | -17.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 9-19 | 32.1 | -0.9 | -30.3 |  |
| follow_move+pin_rlm | close | pin $2k+ | 50-79 | 38.8 | 1.7 | -13.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 115-138 | 45.5 | 6.7 | 3.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 66-110 | 37.5 | 0.9 | -8.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 54-77 | 41.2 | 4.6 | -8.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 55-78 | 41.4 | 2.9 | -6.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 78-95 | 45.1 | 4.7 | -1.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 32-59 | 35.2 | 1.1 | -18.7 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 50-79 | 38.8 | 1.7 | -13.2 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 66-112 | 37.1 | 0.5 | -9.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 40-66 | 37.7 | 3.6 | -13.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 53-78 | 40.5 | 3.7 | -10.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 36-63 | 36.4 | -0.6 | -15.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 17-16 | 51.5 | 7.0 | 8.5 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-18 | 41.9 | -0.6 | 12.4 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 32-44 | 42.1 | 4.3 | -10.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-11 | 54.2 | 10.7 | 44.9 |  |
| follow_move+money_delta | close | pin limit <$1k | 42-54 | 43.8 | -5.6 | -16.0 |  |
| money_level+money_moving | close | pin limit <$1k | 105-111 | 48.6 | -1.2 | -7.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 100-105 | 48.8 | -1.0 | -6.6 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 163-174 | 48.4 | -1.1 | -4.7 |  |
| consensus_gap+money_level | close | pin limit <$1k | 34-32 | 51.5 | 0.9 | -4.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 21-15 | 58.3 | 9.6 | 22.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 48-44 | 52.2 | 2.7 | 3.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 108-114 | 48.6 | -0.8 | -6.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 112-113 | 49.8 | 0.3 | -4.5 |  |
| money_level+pin_move | close | pin limit <$1k | 78-70 | 52.7 | 2.8 | 0.6 |  |
| money_level+pin_value | close | pin limit <$1k | 72-54 | 57.1 | 7.0 | 8.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 63-46 | 57.8 | 7.9 | 13.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 25-15 | 62.5 | 13.1 | 16.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 30-28 | 51.7 | 2.9 | 5.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 32-30 | 51.6 | 2.6 | 4.8 |  |
| follow_move+money_level | close | pin limit <$1k | 86-79 | 52.1 | 1.9 | -1.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 93-93 | 50.0 | 0.4 | -4.2 |  |
| follow_move+pin_value | close | pin limit <$1k | 55-37 | 59.8 | 10.0 | 13.5 |  |
| money_moving+pin_move | close | pin limit <$1k | 88-91 | 49.2 | -0.3 | -3.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 60-48 | 55.6 | 6.0 | 9.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 89-91 | 49.4 | 0.0 | -3.0 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 61-53 | 53.5 | 3.9 | 5.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 66-64 | 50.8 | 1.3 | -2.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 43-43 | 50.0 | 0.7 | -4.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 58-65 | 47.2 | -2.1 | -6.0 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 11-8 | 57.9 | 10.3 | 33.0 |  |
| money_delta+money_level | close | pin limit <$1k | 26-30 | 46.4 | -3.2 | -11.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 22-12 | 64.7 | 15.4 | 35.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 57-63 | 47.5 | -1.7 | -5.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 37-44 | 45.7 | -3.4 | -7.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-4 | 66.7 | 20.1 | 63.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 30-27 | 52.6 | 4.0 | 8.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 53-46 | 53.5 | 4.6 | 11.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 55-48 | 53.4 | 4.3 | 6.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 24-10 | 70.6 | 21.4 | 47.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 56-48 | 53.8 | 4.9 | 11.7 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.7 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 19-14 | 57.6 | 7.8 | 10.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 16-22 | 42.1 | -6.6 | -19.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 31-37 | 45.6 | -3.6 | -12.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 45-40 | 52.9 | 3.7 | 1.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 68-60 | 53.1 | 3.9 | 2.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 34-36 | 48.6 | -0.5 | -6.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 37-42 | 46.8 | -2.4 | -9.9 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 63-57 | 52.5 | 3.3 | 1.2 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 45-40 | 52.9 | 3.7 | 1.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 20-20 | 50.0 | 1.3 | -3.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 45-40 | 52.9 | 3.7 | 1.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 36-34 | 51.4 | 2.3 | -1.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 68-60 | 53.1 | 3.9 | 2.4 |  |
| money_level+pin_rlm | close | pin limit <$1k | 24-19 | 55.8 | 6.1 | 7.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 27-23 | 54.0 | 4.7 | 4.7 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 21-12 | 63.6 | 13.9 | 21.9 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.5 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.9 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.2 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 57-65 | 46.7 | 9.6 | 24.7 | 0.68 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.8 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.5 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.5 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.2 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.1 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.5 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.2 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.5 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 51.0 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.6 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.8 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.2 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 713-636 | 52.9 | 2.2 | -3.4 | 0.19 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.6 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 61-61 | 50.0 | 0.3 | -5.6 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.9 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.4 | 46.1 | 0.63 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -11.1 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.6 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.5 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.8 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.6 | 59.7 | 0.33 |
| money_level | early | <1k bets | 224-157 | 58.8 | 0.2 | -7.4 | -0.31 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.8 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.3 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.8 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 6.9 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 182-168 | 52.0 | 2.9 | 3.7 | 0.28 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.8 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.6 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.3 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.6 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.2 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 135-116 | 53.8 | 3.3 | 2.5 | 0.22 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.6 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.3 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.3 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.5 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.9 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 59-62 | 48.8 | -0.3 | -7.8 | 0.15 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.2 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.9 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 54-42 | 56.2 | 6.4 | 6.5 | 0.1 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.5 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.8 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -10.8 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.3 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 351-394 | 47.1 | -2.7 | -10.0 | 0.38 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -1.9 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.3 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 26-38 | 40.6 | -9.4 | -17.9 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.9 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.5 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.5 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.2 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 18.0 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.5 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.5 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 18.8 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.8 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.5 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.2 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.9 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.5 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.3 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.9 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.3 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.1 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.9 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.6 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 27.8 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.5 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.7 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.4 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.7 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.5 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.4 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.4 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.9 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.9 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.9 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.2 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.9 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.9 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.2 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.9 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.9 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.9 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.9 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.9 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.9 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.5 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 54-57 | 48.6 | -5.0 | -8.3 | 0.89 |
| consensus_gap+money_level | early | <1k bets | 55-41 | 57.3 | -5.9 | -11.8 | -0.17 |
| consensus_gap+sharp_gap | early | <1k bets | 40-57 | 41.2 | -9.0 | -11.5 | 0.51 |
| follow_move+money_level | early | <1k bets | 108-53 | 67.1 | 7.5 | -0.8 | -0.01 |
| follow_move+sharp_gap | early | <1k bets | 93-55 | 62.8 | 13.4 | 24.3 | 0.56 |
| money_level+sharp_gap | early | <1k bets | 123-87 | 58.6 | 2.6 | -4.2 | -0.05 |
| follow_move+money_moving | early | <1k bets | 67-44 | 60.4 | 9.2 | 22.8 | 0.51 |
| money_level+money_moving | early | <1k bets | 77-52 | 59.7 | 2.4 | -3.8 | -0.12 |
| money_moving+sharp_gap | early | <1k bets | 80-71 | 53.0 | 4.6 | 9.5 | 0.4 |
| consensus_gap+money_moving | early | <1k bets | 22-26 | 45.8 | -4.4 | -7.9 | 0.69 |
| follow_move+pin_value | early | <1k bets | 18-16 | 52.9 | 3.4 | -0.3 | -0.1 |
| follow_move+rlm_quiet | early | <1k bets | 57-65 | 46.7 | 9.6 | 24.7 | 0.68 |
| money_moving+rlm_quiet | early | <1k bets | 21-20 | 51.2 | 13.1 | 59.0 | 0.92 |
| rlm_quiet+sharp_gap | early | <1k bets | 28-24 | 53.8 | 15.6 | 52.9 | 0.53 |
| follow_move+rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.4 | 46.1 | 0.63 |
| rlm_quiet+rlm_ratio | early | <1k bets | 25-18 | 58.1 | 20.4 | 71.6 | 0.43 |
| rlm_ratio+sharp_gap | early | <1k bets | 36-30 | 54.5 | 15.4 | 46.1 | 0.63 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.0 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.7 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 23-26 | 46.9 | -0.5 | -11.8 | 0.25 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -44.3 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.5 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.8 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.3 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.8 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 5-6 | 45.5 | 8.8 | 72.6 | 1.1 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.1 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.6 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.6 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.6 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.9 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.7 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.5 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.4 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 1.7 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 19-12 | 61.3 | 20.8 | 91.3 | 1.14 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 7.9 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.4 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.8 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.0 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.3 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.6 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.5 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.5 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.2 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -39.6 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -0.8 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.8 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -11.1 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 3.1 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.5 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.2 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -10.4 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -10.4 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -11.1 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.6 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.5 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.9 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.5 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.5 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.3 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.3 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -4.3 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.3 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.7 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.3 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.0 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.5 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | -0.67 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.0 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.7 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.4 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.9 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.3 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.9 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.6 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.6 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.9 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.9 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.6 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.5 | -19.3 | 0.28 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.5 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 27-20 | 57.4 | 8.0 | 7.0 | 0.16 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.7 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -9.7 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.0 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 21-20 | 51.2 | 2.1 | -3.4 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.2 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.9 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 19-15 | 55.9 | 6.8 | 5.6 | -0.12 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.8 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.5 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 46.0 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.2 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.5 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.2 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.2 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.3 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.5 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.5 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.2 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.1 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.3 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.4 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.1 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.5 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.9 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.4 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.5 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.5 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 109-154 | 41.4 | -2.0 | -4.4 |  |
| rlm_quiet | close | 3k+ bets | 59-73 | 44.7 | 1.4 | -6.9 |  |
| rlm_quiet | close | <1k bets | 31-41 | 43.1 | -0.6 | -5.5 |  |
| rlm_quiet | close | pin $1-2k | 65-85 | 43.3 | -1.6 | -4.0 |  |
| rlm_quiet | close | pin $2k+ | 62-75 | 45.3 | 4.3 | 6.9 |  |
| rlm_quiet | close | pin limit <$1k | 30-28 | 51.7 | 3.4 | -0.2 |  |
| pin_move | close | 1-3k bets | 202-183 | 52.5 | 3.4 | 5.0 |  |
| pin_move | close | 3k+ bets | 80-101 | 44.2 | -6.4 | -17.0 |  |
| pin_move | close | <1k bets | 51-42 | 54.8 | 5.3 | 11.0 |  |
| pin_move | close | pin $1-2k | 150-147 | 50.5 | 1.3 | 2.3 |  |
| pin_move | close | pin $2k+ | 135-134 | 50.2 | 0.1 | -2.6 |  |
| pin_move | close | pin limit <$1k | 48-48 | 50.0 | 0.5 | -4.4 |  |
| money_delta | close | 1-3k bets | 92-120 | 43.4 | -0.3 | -9.7 |  |
| money_delta | close | 3k+ bets | 52-49 | 51.5 | 6.5 | 4.3 |  |
| money_delta | close | <1k bets | 19-33 | 36.5 | -8.0 | -19.3 |  |
| money_delta | close | pin $1-2k | 65-63 | 50.8 | 4.6 | 2.5 |  |
| money_delta | close | pin $2k+ | 45-57 | 44.1 | 2.7 | -5.5 |  |
| money_delta | close | pin limit <$1k | 18-26 | 40.9 | -7.2 | -21.5 |  |
| pin_rlm | close | 1-3k bets | 46-66 | 41.1 | -0.8 | -8.2 |  |
| pin_rlm | close | 3k+ bets | 22-29 | 43.1 | -0.3 | -14.6 |  |
| pin_rlm | close | <1k bets | 13-14 | 48.1 | 2.9 | 21.9 |  |
| pin_rlm | close | pin $1-2k | 38-44 | 46.3 | 2.1 | 9.7 |  |
| pin_rlm | close | pin $2k+ | 28-46 | 37.8 | -0.8 | -18.2 |  |
| pin_rlm | close | pin limit <$1k | 15-19 | 44.1 | -4.1 | -15.4 |  |
| follow_move | close | 1-3k bets | 293-316 | 48.1 | -1.1 | -5.0 |  |
| follow_move | close | 3k+ bets | 132-133 | 49.8 | 0.7 | -6.7 |  |
| follow_move | close | <1k bets | 92-80 | 53.5 | 4.0 | 0.6 |  |
| follow_move | close | pin $1-2k | 169-183 | 48.0 | -1.2 | -5.6 |  |
| follow_move | close | pin $2k+ | 164-157 | 51.1 | 1.5 | -0.7 |  |
| follow_move | close | pin limit <$1k | 67-57 | 54.0 | 4.5 | 2.9 |  |
| rlm_ratio | close | 1-3k bets | 78-111 | 41.3 | -1.4 | -7.9 |  |
| rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -1.7 | -15.0 |  |
| rlm_ratio | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| rlm_ratio | close | pin $1-2k | 53-57 | 48.2 | 3.6 | 8.4 |  |
| rlm_ratio | close | pin $2k+ | 27-44 | 38.0 | -0.3 | -17.1 |  |
| rlm_ratio | close | pin limit <$1k | 24-26 | 48.0 | -0.3 | -7.9 |  |
| money_level | close | 1-3k bets | 372-285 | 56.6 | 2.2 | -3.0 |  |
| money_level | close | 3k+ bets | 154-151 | 50.5 | -3.6 | -12.0 |  |
| money_level | close | <1k bets | 111-67 | 62.4 | 7.6 | 2.4 |  |
| money_level | close | pin $1-2k | 198-180 | 52.4 | -0.8 | -7.9 |  |
| money_level | close | pin $2k+ | 188-159 | 54.2 | -1.3 | -9.6 |  |
| money_level | close | pin limit <$1k | 70-62 | 53.0 | 1.9 | 0.3 |  |
| sharp_gap | close | 1-3k bets | 291-333 | 46.6 | -1.2 | -8.5 |  |
| sharp_gap | close | 3k+ bets | 129-162 | 44.3 | -3.7 | -13.6 |  |
| sharp_gap | close | <1k bets | 88-78 | 53.0 | 4.8 | 1.4 |  |
| sharp_gap | close | pin $1-2k | 172-185 | 48.2 | 0.1 | -3.8 |  |
| sharp_gap | close | pin $2k+ | 150-183 | 45.0 | -2.0 | -11.3 |  |
| sharp_gap | close | pin limit <$1k | 60-64 | 48.4 | -0.9 | -7.5 |  |
| money_moving | close | 1-3k bets | 301-328 | 47.9 | -0.2 | -6.4 |  |
| money_moving | close | 3k+ bets | 133-159 | 45.5 | -2.9 | -12.5 |  |
| money_moving | close | <1k bets | 87-77 | 53.0 | 5.0 | 1.9 |  |
| money_moving | close | pin $1-2k | 176-182 | 49.2 | 0.8 | -2.5 |  |
| money_moving | close | pin $2k+ | 155-179 | 46.4 | -0.7 | -9.2 |  |
| money_moving | close | pin limit <$1k | 64-65 | 49.6 | 0.2 | -5.2 |  |
| pin_value | close | 1-3k bets | 151-120 | 55.7 | 5.9 | 8.6 |  |
| pin_value | close | 3k+ bets | 42-63 | 40.0 | -10.2 | -24.3 |  |
| pin_value | close | <1k bets | 34-34 | 50.0 | 2.2 | -0.1 |  |
| pin_value | close | pin $1-2k | 106-104 | 50.5 | 1.1 | -2.6 |  |
| pin_value | close | pin $2k+ | 74-71 | 51.0 | 1.7 | 2.6 |  |
| pin_value | close | pin limit <$1k | 49-43 | 53.3 | 3.0 | 1.3 |  |
| consensus_gap | close | 1-3k bets | 121-86 | 58.5 | 5.8 | 4.4 |  |
| consensus_gap | close | 3k+ bets | 49-49 | 50.0 | -5.2 | -14.5 |  |
| consensus_gap | close | <1k bets | 33-22 | 60.0 | 8.6 | 2.8 |  |
| consensus_gap | close | pin $1-2k | 56-44 | 56.0 | 3.7 | 5.0 |  |
| consensus_gap | close | pin $2k+ | 83-50 | 62.4 | 6.3 | 8.8 |  |
| consensus_gap | close | pin limit <$1k | 14-15 | 48.3 | -0.7 | -7.9 |  |
| follow_move+pin_move | close | 1-3k bets | 137-147 | 48.2 | -0.5 | -4.1 |  |
| money_delta+money_moving | close | 1-3k bets | 77-97 | 44.3 | 1.5 | -6.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 77-96 | 44.5 | 1.8 | -6.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 285-319 | 47.2 | -0.7 | -7.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 78-44 | 63.9 | 5.9 | 1.5 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 109-154 | 41.4 | -2.0 | -4.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 53-75 | 41.4 | -2.6 | -6.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 39-27 | 59.1 | 8.4 | 8.2 |  |
| follow_move+money_level | close | 1-3k bets | 137-108 | 55.9 | 1.3 | -2.4 |  |
| money_level+money_moving | close | 1-3k bets | 201-175 | 53.5 | 1.7 | -3.2 |  |
| money_level+sharp_gap | close | 1-3k bets | 193-175 | 52.4 | 0.9 | -4.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 44-41 | 51.8 | 1.8 | -3.4 |  |
| consensus_gap+pin_move | close | 1-3k bets | 37-15 | 71.2 | 21.1 | 45.9 |  |
| consensus_gap+pin_value | close | 1-3k bets | 43-31 | 58.1 | 8.8 | 9.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 44-43 | 50.6 | 0.8 | -5.7 |  |
| follow_move+money_moving | close | 1-3k bets | 159-185 | 46.2 | -1.6 | -6.8 |  |
| follow_move+pin_value | close | 1-3k bets | 51-36 | 58.6 | 8.1 | 21.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 159-188 | 45.8 | -2.0 | -7.8 |  |
| money_level+pin_move | close | 1-3k bets | 93-58 | 61.6 | 8.7 | 11.3 |  |
| money_level+pin_value | close | 1-3k bets | 74-54 | 57.8 | 7.7 | 7.1 |  |
| money_moving+pin_move | close | 1-3k bets | 103-93 | 52.6 | 5.0 | 5.6 |  |
| money_moving+pin_value | close | 1-3k bets | 63-55 | 53.4 | 4.5 | 0.4 |  |
| pin_move+pin_value | close | 1-3k bets | 60-49 | 55.0 | 4.0 | 3.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 100-99 | 50.3 | 2.9 | 1.1 |  |
| pin_value+sharp_gap | close | 1-3k bets | 62-58 | 51.7 | 2.6 | -2.8 |  |
| follow_move+money_delta | close | 1-3k bets | 56-78 | 41.8 | -2.2 | -13.1 |  |
| money_delta+pin_move | close | 1-3k bets | 37-41 | 47.4 | 3.5 | -5.9 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 34-56 | 37.8 | -4.4 | -18.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 78-111 | 41.3 | -1.4 | -7.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 56-91 | 38.1 | -4.1 | -10.3 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 77-105 | 42.3 | -0.5 | -5.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 44-82 | 34.9 | -6.2 | -14.6 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 55-94 | 36.9 | -5.3 | -13.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 78-111 | 41.3 | -1.4 | -7.9 |  |
| money_delta+money_level | close | 1-3k bets | 28-23 | 54.9 | 8.5 | 8.6 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-13 | 43.5 | 2.6 | -8.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 12-9 | 57.1 | 15.1 | 18.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 42-62 | 40.4 | -1.6 | -13.8 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 8-4 | 66.7 | 24.1 | 47.0 |  |
| money_level+pin_rlm | close | 1-3k bets | 13-11 | 54.2 | 9.2 | 7.7 |  |
| money_moving+pin_rlm | close | 1-3k bets | 46-61 | 43.0 | 0.9 | -3.9 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 46-66 | 41.1 | -0.8 | -8.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 26-22 | 54.2 | 7.8 | 5.7 |  |
| consensus_gap+money_delta | close | 1-3k bets | 10-7 | 58.8 | 18.0 | 17.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 40-56 | 41.7 | -0.1 | -5.8 |  |
| money_delta+pin_rlm | close | 1-3k bets | 26-35 | 42.6 | 1.5 | -14.1 |  |
| pin_move+pin_rlm | close | 1-3k bets | 44-55 | 44.4 | 1.8 | -0.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 42-49 | 46.2 | 3.3 | 2.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 24-45 | 34.8 | -5.9 | -14.5 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 40-56 | 41.7 | -0.1 | -5.8 |  |
| money_delta+pin_value | close | 1-3k bets | 16-11 | 59.3 | 11.7 | 14.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 13-16 | 44.8 | -3.8 | 20.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 11-10 | 52.4 | 3.7 | 0.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 8-11 | 42.1 | -6.2 | -17.7 |  |
| money_level+money_moving | close | 3k+ bets | 70-84 | 45.5 | -6.6 | -15.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 65-84 | 43.6 | -8.1 | -17.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 128-157 | 44.9 | -3.2 | -12.7 |  |
| follow_move+money_delta | close | 3k+ bets | 27-30 | 47.4 | 3.3 | -3.4 |  |
| follow_move+money_level | close | 3k+ bets | 51-47 | 52.0 | -3.4 | -15.3 |  |
| follow_move+money_moving | close | 3k+ bets | 69-81 | 46.0 | -2.0 | -13.2 |  |
| follow_move+pin_move | close | 3k+ bets | 66-78 | 45.8 | -4.3 | -13.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 19-25 | 43.2 | 0.4 | -13.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -1.7 | -15.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 66-81 | 44.9 | -2.5 | -12.8 |  |
| money_delta+money_level | close | 3k+ bets | 10-11 | 47.6 | -1.6 | -1.0 |  |
| money_delta+money_moving | close | 3k+ bets | 40-38 | 51.3 | 7.0 | 4.4 |  |
| money_delta+pin_move | close | 3k+ bets | 18-22 | 45.0 | -2.4 | -13.4 |  |
| money_delta+pin_rlm | close | 3k+ bets | 14-13 | 51.9 | 6.2 | 1.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 17-17 | 50.0 | 7.6 | 3.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-38 | 51.3 | 7.0 | 4.4 |  |
| money_level+pin_move | close | 3k+ bets | 26-41 | 38.8 | -17.1 | -35.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-5 | 16.7 | -35.1 | -67.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -19.7 | -42.3 |  |
| money_moving+pin_move | close | 3k+ bets | 38-57 | 40.0 | -9.3 | -25.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 22-27 | 44.9 | 1.3 | -11.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 31-44 | 41.3 | -2.0 | -16.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 20-24 | 45.5 | 0.3 | -11.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 18-24 | 42.9 | -1.7 | -16.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 36-58 | 38.3 | -10.6 | -26.7 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 19-25 | 43.2 | 0.4 | -13.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 22-29 | 43.1 | -0.3 | -14.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 32-45 | 41.6 | -1.7 | -15.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 35-28 | 55.6 | -3.7 | -8.7 |  |
| consensus_gap+money_moving | close | 3k+ bets | 21-32 | 39.6 | -12.6 | -27.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 20-33 | 37.7 | -13.9 | -29.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 59-73 | 44.7 | 1.4 | -6.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 31-39 | 44.3 | 0.1 | -8.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 20-20 | 50.0 | 8.2 | 4.3 |  |
| money_level+pin_value | close | 3k+ bets | 19-35 | 35.2 | -16.1 | -33.7 |  |
| money_moving+pin_value | close | 3k+ bets | 25-34 | 42.4 | -8.2 | -20.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-36 | 41.0 | -9.9 | -22.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-20 | 50.0 | -3.7 | -15.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 14-16 | 46.7 | -3.8 | -11.4 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 34-44 | 43.6 | -0.1 | -12.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 35-44 | 44.3 | 0.8 | -10.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | -1.8 | -20.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 25-36 | 41.0 | -1.3 | -15.4 |  |
| pin_move+pin_value | close | 3k+ bets | 25-32 | 43.9 | -6.6 | -17.1 |  |
| follow_move+pin_value | close | 3k+ bets | 20-24 | 45.5 | -4.4 | -14.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-5 | 54.5 | 8.6 | 12.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 19-19 | 50.0 | -3.7 | -12.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 6-8 | 42.9 | -0.9 | -17.9 |  |
| money_delta+pin_value | close | 3k+ bets | 11-7 | 61.1 | 8.4 | 16.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 9-11 | 45.0 | -4.4 | -14.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 4-6 | 40.0 | -6.7 | -24.0 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-6 | 33.3 | -9.6 | -36.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 8-6 | 57.1 | 5.9 | 8.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 6-5 | 54.5 | 4.8 | 3.6 |  |
| consensus_gap+money_level | close | <1k bets | 25-6 | 80.6 | 22.2 | 22.3 |  |
| consensus_gap+money_moving | close | <1k bets | 12-9 | 57.1 | 7.2 | 7.3 |  |
| consensus_gap+pin_value | close | <1k bets | 10-11 | 47.6 | 1.3 | 6.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 13-10 | 56.5 | 6.5 | 4.2 |  |
| follow_move+pin_move | close | <1k bets | 39-30 | 56.5 | 6.7 | 16.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 31-41 | 43.1 | -0.6 | -5.5 |  |
| money_level+money_moving | close | <1k bets | 56-34 | 62.2 | 9.9 | 6.3 |  |
| money_level+pin_value | close | <1k bets | 18-15 | 54.5 | 6.4 | 2.4 |  |
| money_level+sharp_gap | close | <1k bets | 57-35 | 62.0 | 9.3 | 5.4 |  |
| money_moving+pin_value | close | <1k bets | 15-14 | 51.7 | 5.3 | 10.8 |  |
| money_moving+sharp_gap | close | <1k bets | 85-75 | 53.1 | 5.2 | 3.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 14-10 | 58.3 | 11.9 | 46.1 |  |
| pin_value+sharp_gap | close | <1k bets | 15-14 | 51.7 | 5.3 | 10.8 |  |
| follow_move+money_moving | close | <1k bets | 50-36 | 58.1 | 10.2 | 15.9 |  |
| follow_move+sharp_gap | close | <1k bets | 49-36 | 57.6 | 9.6 | 16.2 |  |
| money_level+pin_move | close | <1k bets | 30-22 | 57.7 | 5.9 | 5.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 22-17 | 56.4 | 13.0 | 29.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 22-16 | 57.9 | 14.3 | 32.7 |  |
| follow_move+money_delta | close | <1k bets | 13-19 | 40.6 | -5.2 | -18.7 |  |
| follow_move+pin_rlm | close | <1k bets | 12-13 | 48.0 | 2.4 | 24.1 |  |
| follow_move+pin_value | close | <1k bets | 13-8 | 61.9 | 13.4 | 17.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| money_delta+money_moving | close | <1k bets | 14-28 | 33.3 | -9.4 | -22.8 |  |
| money_delta+pin_move | close | <1k bets | 4-11 | 26.7 | -19.3 | -40.8 |  |
| money_delta+pin_rlm | close | <1k bets | 3-11 | 21.4 | -22.4 | -49.9 |  |
| money_delta+pin_value | close | <1k bets | 5-2 | 71.4 | 25.5 | 87.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 8-10 | 44.4 | 1.9 | -7.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 8-16 | 33.3 | -10.3 | -31.0 |  |
| money_delta+sharp_gap | close | <1k bets | 14-28 | 33.3 | -9.4 | -22.8 |  |
| money_moving+pin_move | close | <1k bets | 29-24 | 54.7 | 7.1 | 18.4 |  |
| money_moving+pin_rlm | close | <1k bets | 13-14 | 48.1 | 2.9 | 21.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| pin_move+pin_rlm | close | <1k bets | 13-13 | 50.0 | 4.3 | 26.6 |  |
| pin_move+pin_value | close | <1k bets | 16-16 | 50.0 | 0.9 | -5.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 12-12 | 50.0 | 3.8 | 29.2 |  |
| pin_move+sharp_gap | close | <1k bets | 29-24 | 54.7 | 7.1 | 18.4 |  |
| pin_rlm+pin_value | close | <1k bets | 4-2 | 66.7 | 18.3 | 28.6 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 10-5 | 66.7 | 23.2 | 81.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 12-13 | 48.0 | 2.4 | 24.1 |  |
| pin_rlm+sharp_gap | close | <1k bets | 13-14 | 48.1 | 2.9 | 21.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 6-3 | 66.7 | 17.4 | 28.1 |  |
| pin_value+rlm_ratio | close | <1k bets | 3-2 | 60.0 | 11.7 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 18-15 | 54.5 | 11.6 | 29.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 24-25 | 49.0 | 4.5 | 10.4 |  |
| consensus_gap+follow_move | close | <1k bets | 11-2 | 84.6 | 28.8 | 39.3 |  |
| consensus_gap+pin_move | close | <1k bets | 5-4 | 55.6 | 4.1 | -0.0 |  |
| follow_move+money_level | close | <1k bets | 46-22 | 67.6 | 12.1 | 12.4 |  |
| money_delta+money_level | close | <1k bets | 3-7 | 30.0 | -16.1 | -35.4 |  |
| money_level+pin_rlm | close | <1k bets | 2-7 | 22.2 | -26.7 | -57.6 |  |
| money_level+rlm_ratio | close | <1k bets | 5-8 | 38.5 | -8.7 | -27.2 |  |
| consensus_gap+money_delta | close | <1k bets | 4-2 | 66.7 | 20.6 | 85.2 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 51.7 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-2 | 33.3 | -4.9 | -36.4 |  |
| money_delta+money_moving | close | pin $1-2k | 47-47 | 50.0 | 5.4 | 2.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 47-47 | 50.0 | 5.4 | 2.8 |  |
| money_moving+sharp_gap | close | pin $1-2k | 168-176 | 48.8 | 0.7 | -2.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 22-13 | 62.9 | 10.5 | 13.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 35-22 | 61.4 | 5.0 | 1.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 19-22 | 46.3 | -2.5 | -5.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 23-15 | 60.5 | 10.2 | 22.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 28-24 | 53.8 | 5.0 | 8.1 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 19-22 | 46.3 | -2.5 | -4.8 |  |
| follow_move+money_level | close | pin $1-2k | 78-68 | 53.4 | 0.2 | -5.2 |  |
| follow_move+money_moving | close | pin $1-2k | 101-103 | 49.5 | 1.5 | 1.2 |  |
| follow_move+pin_move | close | pin $1-2k | 100-120 | 45.5 | -3.2 | -6.1 |  |
| follow_move+pin_value | close | pin $1-2k | 38-39 | 49.4 | -0.1 | -6.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 102-105 | 49.3 | 1.1 | 0.7 |  |
| money_level+money_moving | close | pin $1-2k | 108-102 | 51.4 | 0.3 | -6.2 |  |
| money_level+pin_move | close | pin $1-2k | 66-58 | 53.2 | 1.4 | -2.5 |  |
| money_level+pin_value | close | pin $1-2k | 55-46 | 54.5 | 4.9 | 0.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 104-103 | 50.2 | -0.7 | -7.8 |  |
| money_moving+pin_move | close | pin $1-2k | 82-76 | 51.9 | 3.5 | 8.2 |  |
| money_moving+pin_value | close | pin $1-2k | 46-43 | 51.7 | 3.3 | 1.5 |  |
| pin_move+pin_value | close | pin $1-2k | 42-49 | 46.2 | -4.1 | -12.8 |  |
| pin_move+sharp_gap | close | pin $1-2k | 81-82 | 49.7 | 1.8 | 4.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 46-43 | 51.7 | 3.3 | 1.5 |  |
| follow_move+money_delta | close | pin $1-2k | 41-43 | 48.8 | 2.6 | -4.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 65-85 | 43.3 | -1.6 | -4.0 |  |
| money_delta+pin_move | close | pin $1-2k | 32-27 | 54.2 | 8.2 | 7.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 24-30 | 44.4 | -0.4 | -12.4 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 44-54 | 44.9 | -0.5 | 4.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 35-39 | 47.3 | 2.8 | 13.7 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 53-57 | 48.2 | 3.6 | 8.4 |  |
| pin_move+pin_rlm | close | pin $1-2k | 38-40 | 48.7 | 3.9 | 15.3 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 36-37 | 49.3 | 4.2 | 17.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 23-30 | 43.4 | -0.4 | 14.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 35-39 | 47.3 | 2.8 | 13.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 38-44 | 46.3 | 2.1 | 9.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 31-41 | 43.1 | -0.4 | 5.8 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 41-48 | 46.1 | 1.6 | 7.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 53-57 | 48.2 | 3.6 | 8.4 |  |
| money_delta+money_level | close | pin $1-2k | 17-14 | 54.8 | 7.2 | 7.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 22-22 | 50.0 | 6.0 | 0.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 28-29 | 49.1 | 4.9 | -2.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 9-9 | 50.0 | 5.1 | -0.2 |  |
| money_level+rlm_ratio | close | pin $1-2k | 15-12 | 55.6 | 9.2 | 8.3 |  |
| money_moving+pin_rlm | close | pin $1-2k | 38-39 | 49.4 | 4.6 | 16.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 53-53 | 50.0 | 5.2 | 12.5 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 41-48 | 46.1 | 1.8 | 7.1 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 6-5 | 54.5 | 11.3 | 8.2 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 12-19 | 38.7 | -10.2 | -24.4 |  |
| money_delta+pin_value | close | pin $1-2k | 13-9 | 59.1 | 12.5 | 30.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 7-3 | 70.0 | 27.9 | 75.5 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 5-2 | 71.4 | 27.9 | 44.9 |  |
| pin_rlm+pin_value | close | pin $1-2k | 8-8 | 50.0 | 1.1 | -2.0 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 9-8 | 52.9 | 4.7 | 3.0 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 4-1 | 80.0 | 35.4 | 64.7 |  |
| follow_move+pin_move | close | pin $2k+ | 109-105 | 50.9 | 0.9 | -3.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 58-32 | 64.4 | 4.3 | 0.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 62-75 | 45.3 | 4.3 | 6.9 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 43-54 | 44.3 | 2.2 | -1.7 |  |
| money_level+money_moving | close | pin $2k+ | 99-102 | 49.3 | -2.4 | -10.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 95-104 | 47.7 | -3.8 | -12.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 150-178 | 45.7 | -1.3 | -10.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 28-21 | 57.1 | 7.9 | 7.4 |  |
| follow_move+money_level | close | pin $2k+ | 69-53 | 56.6 | -1.2 | -8.9 |  |
| follow_move+money_moving | close | pin $2k+ | 72-88 | 45.0 | -2.2 | -13.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 68-88 | 43.6 | -3.5 | -15.4 |  |
| money_level+pin_move | close | pin $2k+ | 55-43 | 56.1 | -0.9 | -6.7 |  |
| money_moving+pin_move | close | pin $2k+ | 59-71 | 45.4 | -1.9 | -11.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 58-73 | 44.3 | -3.0 | -13.5 |  |
| money_delta+money_level | close | pin $2k+ | 13-9 | 59.1 | 13.9 | 24.7 |  |
| money_delta+money_moving | close | pin $2k+ | 39-53 | 42.4 | 1.5 | -8.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 39-53 | 42.4 | 1.5 | -8.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 31-30 | 50.8 | -1.5 | -4.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 30-31 | 49.2 | -3.1 | -6.2 |  |
| money_level+pin_value | close | pin $2k+ | 30-37 | 44.8 | -5.2 | -16.8 |  |
| money_moving+pin_value | close | pin $2k+ | 33-38 | 46.5 | -2.9 | -12.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 33-41 | 44.6 | -5.2 | -16.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 6-7 | 46.2 | 1.8 | 0.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 2-7 | 22.2 | -25.9 | -55.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 28-44 | 38.9 | 0.3 | -15.9 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 28-46 | 37.8 | -0.8 | -18.2 |  |
| follow_move+money_delta | close | pin $2k+ | 20-33 | 37.7 | -2.8 | -19.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 27-44 | 38.0 | -0.3 | -17.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 14-26 | 35.0 | -3.4 | -24.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 27-43 | 38.6 | 0.4 | -15.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 27-44 | 38.0 | -0.3 | -17.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 5-8 | 38.5 | -6.9 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 30-15 | 66.7 | 10.6 | 13.3 |  |
| consensus_gap+pin_move | close | pin $2k+ | 32-18 | 64.0 | 10.7 | 20.4 |  |
| follow_move+pin_value | close | pin $2k+ | 27-16 | 62.8 | 11.6 | 40.1 |  |
| pin_move+pin_value | close | pin $2k+ | 37-28 | 56.9 | 5.6 | 6.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 23-37 | 38.3 | 0.9 | -16.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 23-37 | 38.3 | 0.9 | -16.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 9-4 | 69.2 | 19.7 | 105.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 28-41 | 40.6 | 1.5 | -10.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 27-41 | 39.7 | 0.4 | -13.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 16-24 | 40.0 | 1.4 | -13.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 20-33 | 37.7 | 1.1 | -15.1 |  |
| money_delta+pin_move | close | pin $2k+ | 19-33 | 36.5 | -6.6 | -26.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 15-27 | 35.7 | -3.9 | -25.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 24-33 | 42.1 | 2.4 | -9.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 23-30 | 43.4 | 3.9 | -7.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 19-31 | 38.0 | 1.2 | -16.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 6-4 | 60.0 | 13.5 | 24.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 5-6 | 45.5 | 5.2 | -0.2 |  |
| money_delta+pin_value | close | pin $2k+ | 10-7 | 58.8 | 6.3 | 11.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-5 | 50.0 | 8.1 | 9.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 6-2 | 75.0 | 24.1 | 41.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-5 | 58.3 | 7.4 | 10.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 7-5 | 58.3 | 10.1 | 11.5 |  |
| consensus_gap+money_level | close | pin limit <$1k | 6-7 | 46.2 | -5.2 | -12.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 8-11 | 42.1 | -6.2 | -19.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 12-13 | 48.0 | -1.6 | -8.8 |  |
| follow_move+money_level | close | pin limit <$1k | 32-25 | 56.1 | 5.4 | 5.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 43-41 | 51.2 | 2.0 | -1.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 19-14 | 57.6 | 7.5 | 9.5 |  |
| money_level+money_moving | close | pin limit <$1k | 36-35 | 50.7 | 0.2 | -3.4 |  |
| money_level+pin_value | close | pin limit <$1k | 26-22 | 54.2 | 3.0 | 2.8 |  |
| money_moving+pin_value | close | pin limit <$1k | 24-23 | 51.1 | 1.3 | -3.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 33-33 | 50.0 | 0.8 | -4.1 |  |
| money_level+pin_move | close | pin limit <$1k | 28-23 | 54.9 | 4.5 | 4.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 59-61 | 49.2 | -0.1 | -6.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 22-21 | 51.2 | 1.1 | -2.6 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 30-28 | 51.7 | 3.4 | -0.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 29-30 | 49.2 | 0.0 | -6.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 4-2 | 66.7 | 20.3 | 28.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 6-5 | 54.5 | 6.4 | 4.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-2 | 50.0 | 5.4 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 11.0 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 4.2 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 8-12 | 40.0 | -8.3 | -23.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 11-17 | 39.3 | -8.8 | -24.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 13-18 | 41.9 | -6.2 | -19.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 24-26 | 48.0 | -0.3 | -7.9 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 42-40 | 51.2 | 2.0 | -1.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 15-20 | 42.9 | -5.2 | -17.6 |  |
| money_delta+pin_move | close | pin limit <$1k | 8-14 | 36.4 | -11.4 | -30.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 6-10 | 37.5 | -9.9 | -27.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 7-5 | 58.3 | 11.2 | 12.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 9-15 | 37.5 | -10.4 | -27.7 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 15-20 | 42.9 | -5.2 | -17.6 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 15-19 | 44.1 | -4.1 | -15.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 18-17 | 51.4 | 3.3 | -0.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 23-25 | 47.9 | -0.4 | -8.0 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 15-19 | 44.1 | -4.1 | -15.4 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 11-16 | 40.7 | -7.4 | -21.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 13-18 | 41.9 | -6.2 | -19.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 26-29 | 47.3 | -1.7 | -9.7 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 6-10 | 37.5 | -10.1 | -27.6 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 13-18 | 41.9 | -6.2 | -19.4 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 15-19 | 44.1 | -4.1 | -15.4 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 15-16 | 48.4 | 0.4 | -6.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 18-17 | 51.4 | 3.3 | -1.0 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 24-26 | 48.0 | -0.3 | -7.9 |  |
| money_delta+pin_value | close | pin limit <$1k | 9-4 | 69.2 | 20.4 | 31.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 7-7 | 50.0 | 1.4 | -4.6 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 5-7 | 41.7 | -7.0 | -20.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 23-25 | 47.9 | -1.8 | -9.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 32-34 | 48.5 | -1.9 | -7.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 5-6 | 45.5 | -2.9 | -13.3 |  |
| money_delta+money_level | close | pin limit <$1k | 1-11 | 8.3 | -40.0 | -83.7 |  |
| money_level+pin_rlm | close | pin limit <$1k | 5-7 | 41.7 | -7.2 | -20.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 6-9 | 40.0 | -8.8 | -23.4 |  |
| rlm_quiet | early | <1k bets | 30-37 | 44.8 | 5.4 | 27.3 | 1.05 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 16.8 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -15.0 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -15.8 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -30.3 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.8 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 6.2 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -33.2 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 319-313 | 50.5 | 1.2 | -1.9 | 0.17 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 5.2 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 14-22 | 38.9 | -9.5 | -23.5 | -0.08 |
| rlm_ratio | early | <1k bets | 13-17 | 43.3 | 1.6 | 51.8 | 0.67 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 28.4 | 37.6 | -0.43 |
| money_level | early | <1k bets | 84-68 | 55.3 | -2.1 | -12.0 | -0.54 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -22.2 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 11.3 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 66-70 | 48.5 | -1.5 | 2.3 | 0.18 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -36.4 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 13.7 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 57-47 | 54.8 | 5.6 | 17.0 | 0.53 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -55.9 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.3 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 23-23 | 50.0 | 0.5 | -5.4 | 0.19 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -14.9 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 18-12 | 60.0 | 9.9 | 13.7 | 0.14 |
| consensus_gap | early | <1k bets | 176-158 | 52.7 | 0.7 | -4.1 | 0.4 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 11.3 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 8-4 | 66.7 | 16.4 | 26.7 | 0.08 |
| follow_move+money_level | early | <1k bets | 32-20 | 61.5 | 4.4 | -8.2 | -0.01 |
| follow_move+sharp_gap | early | <1k bets | 30-28 | 51.7 | 3.5 | 25.5 | 0.66 |
| money_level+sharp_gap | early | <1k bets | 44-40 | 52.4 | -3.2 | -13.5 | -0.36 |
| follow_move+money_moving | early | <1k bets | 26-21 | 55.3 | 7.4 | 39.9 | 0.74 |
| money_level+money_moving | early | <1k bets | 28-18 | 60.9 | 5.5 | 2.1 | 0.19 |
| consensus_gap+money_level | early | <1k bets | 28-20 | 58.3 | -2.5 | -12.3 | -0.69 |
| follow_move+rlm_quiet | early | <1k bets | 30-37 | 44.8 | 5.4 | 27.3 | 1.05 |
| follow_move+rlm_ratio | early | <1k bets | 13-17 | 43.3 | 1.6 | 51.8 | 0.67 |
| rlm_quiet+rlm_ratio | early | <1k bets | 11-11 | 50.0 | 9.8 | 88.2 | 0.81 |
| rlm_quiet+sharp_gap | early | <1k bets | 12-14 | 46.2 | 5.3 | 66.6 | 1.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 13-17 | 43.3 | 1.6 | 51.8 | 0.67 |
| consensus_gap+follow_move | early | <1k bets | 28-24 | 53.8 | -1.0 | 4.4 | 0.94 |
| money_moving+rlm_quiet | early | <1k bets | 12-12 | 50.0 | 9.7 | 80.2 | 1.26 |
| money_moving+rlm_ratio | early | <1k bets | 10-7 | 58.8 | 17.8 | 126.9 | 1.78 |
| money_moving+sharp_gap | early | <1k bets | 34-31 | 52.3 | 4.8 | 27.3 | 0.7 |
| consensus_gap+money_moving | early | <1k bets | 12-7 | 63.2 | 10.8 | 47.8 | 1.34 |
| consensus_gap+sharp_gap | early | <1k bets | 18-19 | 48.6 | -6.0 | -0.1 | -0.29 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -21.0 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -11.0 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 20.8 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -15.8 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 6.2 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 20.8 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 6.2 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 5-5 | 50.0 | 0.8 | -4.1 | -0.3 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -5.9 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 10-3 | 76.9 | 28.2 | 45.4 | -0.15 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.8 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.6 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -21.8 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.3 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -35.1 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 59.2 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.5 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 33.5 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 33.5 | 326.7 | 1.33 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 1.7 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -46.6 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 16.8 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -55.6 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -33.5 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -55.9 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 28.4 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -25.6 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -66.8 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 22.3 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -14.4 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | -0.2 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -0.2 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 66.8 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 56.8 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -33.2 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -33.2 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -33.2 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -66.8 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -14.1 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 5-3 | 62.5 | 13.6 | 19.9 | -0.38 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.4 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 14.4 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 28.2 | 48.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 24.8 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -15.0 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 12.2 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -28.0 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 15.6 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.7 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 39.8 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -14.7 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -48.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 51.7 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 11.7 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 28.4 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.5 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 28.4 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 15.9 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 59.2 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.8 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 28.4 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.5 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 1.7 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -33.2 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -48.3 | -100.0 | 1.0 |
