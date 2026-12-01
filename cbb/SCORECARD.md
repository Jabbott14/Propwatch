# CBB scorecard

Generated 2026-12-01 06:11 UTC. 1155 graded games (31 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 471 on or after it (forward).**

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
sample ran **46.3% favourites** (n=1154) and **50.9% overs** (n=1155) and **71.4% moneyline favourites** (n=1025).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=471 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 30-40 | 42.9 | 37.7 | 5.2 | +15.32 | 21.9 | 1.01 | 51.4 | DROP: below break-even |
| pin_move | both | 9-20 | 31.0 | 50.9 | -19.9 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 36.5 | 7.9 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 404-392 | 50.8 | 48.9 | 1.8 | -16.13 | -2.0 | 0.14 | 39.8 | no edge shown yet |
| rlm_ratio | both | 13-17 | 43.3 | 40.4 | 2.9 | +15.53 | 51.8 | 0.67 | 56.7 | no edge shown yet |
| money_level | both | 91-68 | 57.2 | 58.6 | -1.3 | -13.6 | -8.6 | -0.54 | 32.7 | no edge shown yet |
| sharp_gap | both | 72-70 | 50.7 | 50.5 | 0.2 | +6.84 | 4.8 | 0.15 | 44.4 | no edge shown yet |
| money_moving | both | 61-49 | 55.5 | 48.9 | 6.5 | +18.45 | 16.8 | 0.52 | 49.1 | no edge shown yet |
| pin_value | both | 24-24 | 50.0 | 49.7 | 0.3 | -2.63 | -5.5 | 0.21 | 39.6 | no edge shown yet |
| consensus_gap | both | 216-189 | 53.3 | 52.5 | 0.8 | -14.2 | -3.5 | 0.45 | 48.1 | no edge shown yet |
| follow_move+money_level | both | 34-20 | 63.0 | 58.3 | 4.7 | -2.71 | -5.0 | -0.04 | 35.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | both | 32-28 | 53.3 | 48.3 | 5.1 | +16.3 | 27.2 | 0.61 | 46.7 | no edge shown yet |
| money_level+sharp_gap | both | 50-40 | 55.6 | 56.8 | -1.2 | -7.65 | -8.5 | -0.36 | 36.7 | no edge shown yet |
| follow_move+money_moving | both | 27-22 | 55.1 | 47.3 | 7.8 | +18.68 | 38.1 | 0.72 | 46.9 | no edge shown yet |
| money_level+money_moving | both | 32-18 | 64.0 | 56.3 | 7.7 | +3.76 | 7.5 | 0.17 | 42.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 28-20 | 58.3 | 62.2 | -3.9 | -5.89 | -12.3 | -0.69 | 29.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 30-40 | 42.9 | 37.7 | 5.2 | +15.32 | 21.9 | 1.01 | 51.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-17 | 43.3 | 40.4 | 2.9 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 11-11 | 50.0 | 38.8 | 11.2 | +19.41 | 88.2 | 0.81 | 54.5 | keep collecting (22/30) |
| rlm_quiet+sharp_gap | both | 12-14 | 46.2 | 39.5 | 6.7 | +17.31 | 66.6 | 1.08 | 53.8 | keep collecting (26/30) |
| rlm_ratio+sharp_gap | both | 13-17 | 43.3 | 40.4 | 2.9 | +15.53 | 51.8 | 0.67 | 56.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 31-24 | 56.4 | 55.0 | 1.4 | +5.01 | 9.1 | 1.16 | 58.2 | no edge shown yet |
| money_moving+rlm_quiet | both | 12-13 | 48.0 | 38.5 | 9.5 | +18.24 | 73.0 | 1.18 | 52.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 10-7 | 58.8 | 39.6 | 19.2 | +21.57 | 126.9 | 1.78 | 70.6 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 38-31 | 55.1 | 47.7 | 7.4 | +20.53 | 29.8 | 0.66 | 52.2 | no edge shown yet |
| consensus_gap+money_moving | both | 12-7 | 63.2 | 52.4 | 10.7 | +9.08 | 47.8 | 1.34 | 63.2 | keep collecting (19/30) |
| consensus_gap+sharp_gap | both | 18-19 | 48.6 | 55.3 | -6.7 | -0.02 | -0.1 | -0.29 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 45.0 | -20.0 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.0 | -13.7 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 37.6 | 22.4 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.2 | -14.2 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.5 | 7.9 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 37.6 | 22.4 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.5 | 7.9 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 5-5 | 50.0 | 49.1 | 0.9 | -0.41 | -4.1 | -0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 56.2 | -6.2 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 10-3 | 76.9 | 49.0 | 27.9 | +5.9 | 45.4 | -0.15 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 47.6 | -14.3 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 54.2 | 2.9 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 50.2 | -23.6 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.3 | 13.4 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 55.0 | -21.7 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.2 | 60.8 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.5 | -45.5 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 31.2 | 35.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 2-1 | 66.7 | 31.2 | 35.5 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 47.3 | 2.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 47.3 | -47.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 17-27 | 38.6 | 32.0 | 6.6 | +16.41 | 37.3 | 1.17 | 47.7 | DROP: below break-even |
| rlm_quiet | total | 13-13 | 50.0 | 47.3 | 2.7 | -1.09 | -4.2 | 0.73 | 57.7 | keep collecting (26/30) |
| pin_move | moneyline | 1-4 | 20.0 | 61.3 | -41.3 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 47.0 | -34.5 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.7 | -5.9 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 31.2 | 2.2 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 47.3 | 19.3 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 158-135 | 53.9 | 47.1 | 6.8 | +14.24 | 4.9 | -0.06 | 37.9 | no edge shown yet |
| follow_move | spread | 98-103 | 48.8 | 51.0 | -2.2 | -12.1 | -6.0 | 0.05 | 31.8 | no edge shown yet |
| follow_move | total | 148-154 | 49.0 | 49.3 | -0.3 | -18.27 | -6.1 | 0.38 | 47.0 | no edge shown yet |
| rlm_ratio | moneyline | 7-11 | 38.9 | 35.3 | 3.5 | +16.08 | 89.3 | 0.34 | 44.4 | keep collecting (18/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 47.3 | 7.2 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 50-34 | 59.5 | 64.4 | -4.8 | -16.87 | -20.1 | -0.72 | 32.1 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 40-33 | 54.8 | 52.1 | 2.6 | +3.32 | 4.6 | -0.4 | 32.9 | no edge shown yet |
| sharp_gap | moneyline | 35-39 | 47.3 | 50.5 | -3.2 | +4.29 | 5.8 | -0.11 | 45.9 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 56.1 | -56.1 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 37-29 | 56.1 | 50.2 | 5.8 | +4.55 | 6.9 | 0.36 | 40.9 | no edge shown yet |
| money_moving | moneyline | 28-26 | 51.9 | 47.9 | 3.9 | +11.37 | 21.0 | 0.72 | 55.6 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 56.1 | -56.1 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 33-21 | 61.1 | 49.7 | 11.4 | +9.08 | 16.8 | 0.22 | 40.7 | no edge shown yet |
| pin_value | moneyline | 0-2 | 0.0 | 68.8 | -68.8 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 11-13 | 45.8 | 47.5 | -1.6 | -3.42 | -14.3 | 0.17 | 29.2 | keep collecting (24/30) |
| pin_value | total | 13-9 | 59.1 | 50.5 | 8.6 | +2.79 | 12.7 | 0.09 | 45.5 | keep collecting (22/30) |
| consensus_gap | moneyline | 104-95 | 52.3 | 55.8 | -3.5 | -19.92 | -10.0 | 0.45 | 50.3 | no edge shown yet |
| consensus_gap | spread | 43-30 | 58.9 | 48.1 | 10.8 | +7.53 | 10.3 | 0.32 | 41.1 | no edge shown yet |
| consensus_gap | total | 69-64 | 51.9 | 50.1 | 1.7 | -1.8 | -1.4 | 0.53 | 48.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 23-15 | 60.5 | 64.9 | -4.4 | -5.39 | -14.2 | -0.79 | 31.6 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 17-27 | 38.6 | 32.0 | 6.6 | +16.41 | 37.3 | 1.17 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 7-11 | 38.9 | 35.3 | 3.5 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 15-14 | 51.7 | 46.8 | 5.0 | +14.8 | 51.0 | 0.36 | 37.9 | keep collecting (29/30) |
| rlm_quiet+rlm_ratio | moneyline | 6-8 | 42.9 | 33.8 | 9.0 | +17.86 | 127.6 | 0.92 | 50.0 | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 6-9 | 40.0 | 33.7 | 6.3 | +16.86 | 112.4 | 1.21 | 53.3 | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 7-11 | 38.9 | 35.3 | 3.5 | +16.08 | 89.3 | 0.34 | 44.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 21-11 | 65.6 | 59.4 | 6.2 | +8.92 | 27.9 | 1.06 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-5 | 61.5 | 54.3 | 7.2 | +7.4 | 56.9 | 1.65 | 61.5 | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 14-12 | 53.8 | 57.2 | -3.4 | +3.38 | 13.0 | -0.46 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | moneyline | 14-8 | 63.6 | 62.0 | 1.6 | -2.61 | -11.8 | 0.44 | 45.5 | keep collecting (22/30) |
| money_level+sharp_gap | moneyline | 25-21 | 54.3 | 61.5 | -7.1 | -11.29 | -24.6 | -0.77 | 34.8 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 15-18 | 45.5 | 44.9 | 0.6 | +12.63 | 38.3 | 0.93 | 63.6 | no edge shown yet |
| follow_move+money_level | moneyline | 20-8 | 71.4 | 64.8 | 6.6 | -3.51 | -12.5 | -0.48 | 21.4 | keep collecting (28/30) |
| follow_move+money_moving | moneyline | 15-11 | 57.7 | 45.7 | 12.0 | +18.69 | 71.9 | 0.66 | 42.3 | keep collecting (26/30) |
| money_moving+rlm_quiet | moneyline | 7-9 | 43.8 | 33.5 | 10.2 | +17.65 | 110.3 | 1.59 | 56.2 | keep collecting (16/30) |
| money_moving+rlm_ratio | moneyline | 6-5 | 54.5 | 34.6 | 20.0 | +19.93 | 181.2 | 1.75 | 63.6 | keep collecting (11/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 68.8 | -68.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 68.8 | -68.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 68.8 | -68.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | moneyline | 1-3 | 25.0 | 40.6 | -15.6 | -1.78 | -44.5 | -1.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 31.2 | 2.2 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 31.2 | 2.2 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 31.2 | -31.2 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 31.2 | 35.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 31.2 | 35.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 31.2 | 35.5 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 2-1 | 66.7 | 31.2 | 35.5 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 68.8 | -68.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 68.8 | -68.8 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 31.2 | 68.8 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 56.1 | -56.1 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-2 | 33.3 | 48.0 | -14.6 | -1.09 | -36.4 | -0.33 | 0.0 | keep collecting (3/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 46.4 | -46.4 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 46.4 | 33.6 | +2.41 | 48.1 | -0.4 | 0.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 48.0 | -14.6 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 2.5 | 100.0 | keep collecting (2/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 43.9 | 56.1 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 13-11 | 54.2 | 51.3 | 2.8 | +0.86 | 3.6 | 0.29 | 50.0 | keep collecting (24/30) |
| follow_move+sharp_gap | total | 17-13 | 56.7 | 49.5 | 7.2 | +2.5 | 8.3 | 0.7 | 53.3 | no edge shown yet |
| money_level+sharp_gap | total | 25-18 | 58.1 | 51.8 | 6.3 | +4.65 | 10.8 | -0.05 | 37.2 | no edge shown yet |
| follow_move+money_moving | total | 12-10 | 54.5 | 48.8 | 5.8 | +0.99 | 4.5 | 0.59 | 50.0 | keep collecting (22/30) |
| money_level+money_moving | total | 18-9 | 66.7 | 51.7 | 15.0 | +7.36 | 27.3 | -0.22 | 37.0 | keep collecting (27/30) |
| follow_move+rlm_quiet | total | 13-13 | 50.0 | 47.3 | 2.7 | -1.09 | -4.2 | 0.73 | 57.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 47.3 | 7.2 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 47.3 | 15.2 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 47.3 | 7.2 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 47.3 | 7.2 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 5-4 | 55.6 | 47.3 | 8.2 | +0.59 | 6.5 | 0.44 | 44.4 | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 47.3 | 32.7 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 23-11 | 67.6 | 50.0 | 17.6 | +9.91 | 29.1 | 0.26 | 38.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 3-5 | 37.5 | 48.7 | -11.2 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 9-12 | 42.9 | 48.6 | -5.8 | -3.82 | -18.2 | 1.19 | 66.7 | keep collecting (21/30) |
| consensus_gap+money_level | total | 5-5 | 50.0 | 52.1 | -2.1 | -0.49 | -4.9 | -0.3 | 20.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-7 | 36.4 | 50.7 | -14.4 | -3.4 | -30.9 | 0.09 | 36.4 | keep collecting (11/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 47.3 | 2.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 47.3 | 2.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 47.3 | 19.3 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 47.3 | 2.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 47.3 | 19.3 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 1-2 | 33.3 | 47.3 | -14.0 | -1.09 | -36.4 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_value | total | 4-3 | 57.1 | 49.6 | 7.5 | +0.68 | 9.7 | -0.29 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 6-2 | 75.0 | 50.7 | 24.3 | +3.5 | 43.7 | 0.0 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 52.7 | -27.7 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 51.8 | 14.9 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.3 | -5.9 | -1.28 | -14.2 | 0.78 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 4-2 | 66.7 | 48.2 | 18.4 | +1.68 | 28.0 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 4-0 | 100.0 | 48.7 | 51.3 | +3.64 | 91.0 | 0.5 | 75.0 | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 47.3 | 52.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 51.3 | -1.3 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 52.7 | -52.7 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 47.3 | 2.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 47.3 | -47.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 219-307 | 41.6 | 42.3 | -0.6 | -41.0 | -7.8 |  |  | DROP: below break-even |
| pin_move | both | 380-369 | 50.7 | 49.5 | 1.3 | -1.82 | -0.2 |  |  | no edge shown yet |
| money_delta | both | 176-233 | 43.0 | 43.0 | 0.0 | -41.44 | -10.1 |  |  | DROP: below break-even |
| pin_rlm | both | 90-123 | 42.3 | 41.2 | 1.0 | -14.29 | -6.7 |  |  | DROP: below break-even |
| follow_move | both | 566-599 | 48.6 | 48.9 | -0.4 | -75.25 | -6.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 143-201 | 41.6 | 41.6 | -0.0 | -30.91 | -9.0 |  |  | DROP: below break-even |
| money_level | both | 722-559 | 56.4 | 55.2 | 1.1 | -54.08 | -4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 570-646 | 46.9 | 47.7 | -0.9 | -110.32 | -9.1 |  |  | DROP: below break-even |
| money_moving | both | 583-637 | 47.8 | 48.0 | -0.2 | -94.12 | -7.7 |  |  | DROP: below break-even |
| pin_value | both | 256-247 | 50.9 | 49.6 | 1.3 | -5.72 | -1.1 |  |  | no edge shown yet |
| consensus_gap | both | 222-173 | 56.2 | 53.6 | 2.6 | -8.95 | -2.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 276-289 | 48.8 | 49.1 | -0.3 | -23.01 | -4.1 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 139-184 | 43.0 | 41.7 | 1.3 | -27.16 | -8.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 139-183 | 43.2 | 41.7 | 1.5 | -26.15 | -8.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 560-624 | 47.3 | 47.8 | -0.5 | -94.38 | -8.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 153-86 | 64.0 | 59.5 | 4.6 | +2.31 | 1.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 219-307 | 41.6 | 42.3 | -0.6 | -41.0 | -7.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 114-137 | 45.4 | 43.4 | 2.0 | +0.88 | 0.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 76-51 | 59.8 | 52.6 | 7.2 | +6.2 | 4.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | both | 259-200 | 56.4 | 55.6 | 0.8 | -19.26 | -4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 377-333 | 53.1 | 52.4 | 0.7 | -33.96 | -4.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 365-334 | 52.2 | 52.3 | -0.1 | -41.61 | -6.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 85-90 | 48.6 | 50.8 | -2.3 | -19.58 | -11.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 66-41 | 61.7 | 51.7 | 9.9 | +20.44 | 19.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 74-67 | 52.5 | 49.1 | 3.4 | +1.81 | 1.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 85-94 | 47.5 | 50.5 | -3.0 | -23.44 | -13.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 303-341 | 47.0 | 47.3 | -0.3 | -45.14 | -7.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 93-76 | 55.0 | 50.0 | 5.0 | +16.42 | 9.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 299-344 | 46.5 | 47.2 | -0.7 | -47.85 | -7.4 |  |  | DROP: below break-even |
| money_level+pin_move | both | 174-144 | 54.7 | 53.9 | 0.8 | -6.75 | -2.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 130-121 | 51.8 | 50.6 | 1.2 | -8.6 | -3.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 194-203 | 48.9 | 47.8 | 1.1 | -8.86 | -2.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 116-119 | 49.4 | 49.0 | 0.4 | -12.72 | -5.4 |  |  | no edge shown yet |
| pin_move+pin_value | both | 117-108 | 52.0 | 50.5 | 1.5 | -4.15 | -1.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 189-210 | 47.4 | 47.5 | -0.1 | -18.98 | -4.8 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 115-124 | 48.1 | 49.2 | -1.0 | -18.63 | -7.8 |  |  | no edge shown yet |
| follow_move+money_delta | both | 101-145 | 41.1 | 42.9 | -1.8 | -37.59 | -15.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 63-85 | 42.6 | 43.7 | -1.1 | -22.07 | -14.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 66-102 | 39.3 | 40.7 | -1.4 | -27.09 | -16.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 143-201 | 41.6 | 41.6 | -0.0 | -30.91 | -9.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 119-171 | 41.0 | 41.2 | -0.1 | -23.86 | -8.2 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 141-194 | 42.1 | 41.7 | 0.4 | -26.54 | -7.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 93-149 | 38.4 | 40.0 | -1.5 | -26.34 | -10.9 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 119-173 | 40.8 | 41.2 | -0.4 | -25.76 | -8.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 143-201 | 41.6 | 41.6 | -0.0 | -30.91 | -9.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 43-43 | 50.0 | 46.3 | 3.7 | +0.37 | 0.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-24 | 44.2 | 40.9 | 3.3 | -4.87 | -11.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 17-15 | 53.1 | 41.4 | 11.7 | +2.48 | 7.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 70-107 | 39.5 | 40.5 | -0.9 | -28.62 | -16.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 14-11 | 56.0 | 44.1 | 11.9 | +3.99 | 16.0 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | both | 20-26 | 43.5 | 46.0 | -2.5 | -6.76 | -14.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 90-116 | 43.7 | 41.4 | 2.3 | -7.29 | -3.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 90-123 | 42.3 | 41.2 | 1.0 | -14.29 | -6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 37-40 | 48.1 | 46.2 | 1.9 | -5.24 | -6.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 20-16 | 55.6 | 41.6 | 14.0 | +7.44 | 20.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 79-106 | 42.7 | 41.0 | 1.7 | -8.03 | -4.3 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 46-68 | 40.4 | 40.6 | -0.3 | -20.14 | -17.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 86-102 | 45.7 | 42.4 | 3.4 | +1.57 | 0.8 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 80-94 | 46.0 | 42.3 | 3.6 | +3.37 | 1.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 53-81 | 39.6 | 39.6 | -0.0 | -8.14 | -6.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 79-106 | 42.7 | 41.0 | 1.7 | -8.03 | -4.3 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 35-24 | 59.3 | 47.6 | 11.7 | +11.5 | 19.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 32-31 | 50.8 | 48.0 | 2.8 | +8.14 | 12.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 22-17 | 56.4 | 48.2 | 8.2 | +3.2 | 8.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 23-20 | 53.5 | 48.5 | 5.0 | +1.14 | 2.7 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 66-146 | 31.1 | 31.9 | -0.7 | -21.88 | -10.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 49-40 | 55.1 | 53.6 | 1.5 | +5.68 | 6.4 |  |  | no edge shown yet |
| rlm_quiet | total | 104-121 | 46.2 | 47.6 | -1.3 | -24.8 | -11.0 |  |  | DROP: below break-even |
| pin_move | moneyline | 106-100 | 51.5 | 47.3 | 4.2 | +17.63 | 8.6 |  |  | no edge shown yet |
| pin_move | spread | 138-128 | 51.9 | 51.2 | 0.7 | -2.52 | -0.9 |  |  | no edge shown yet |
| pin_move | total | 136-141 | 49.1 | 49.4 | -0.3 | -16.92 | -6.1 |  |  | no edge shown yet |
| money_delta | moneyline | 47-106 | 30.7 | 33.1 | -2.4 | -32.73 | -21.4 |  |  | DROP: below break-even |
| money_delta | spread | 39-46 | 45.9 | 51.4 | -5.5 | -10.35 | -12.2 |  |  | no edge shown yet |
| money_delta | total | 90-81 | 52.6 | 47.7 | 4.9 | +1.64 | 1.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 27-69 | 28.1 | 32.3 | -4.2 | -17.92 | -18.7 |  |  | DROP: below break-even |
| pin_rlm | spread | 15-10 | 60.0 | 51.2 | 8.8 | +3.62 | 14.5 |  |  | keep collecting (25/30) |
| pin_rlm | total | 48-44 | 52.2 | 47.8 | 4.4 | +0.01 | 0.0 |  |  | no edge shown yet |
| follow_move | moneyline | 190-221 | 46.2 | 47.1 | -0.9 | -41.28 | -10.0 |  |  | DROP: below break-even |
| follow_move | spread | 169-162 | 51.1 | 51.1 | -0.1 | -7.55 | -2.3 |  |  | no edge shown yet |
| follow_move | total | 207-216 | 48.9 | 49.0 | -0.1 | -26.42 | -6.2 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 40-105 | 27.6 | 31.9 | -4.3 | -29.15 | -20.1 |  |  | DROP: below break-even |
| rlm_ratio | spread | 23-16 | 59.0 | 51.7 | 7.3 | +4.76 | 12.2 |  |  | no edge shown yet |
| rlm_ratio | total | 80-80 | 50.0 | 47.9 | 2.1 | -6.52 | -4.1 |  |  | no edge shown yet |
| money_level | moneyline | 291-148 | 66.3 | 64.9 | 1.4 | -30.2 | -6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 192-182 | 51.3 | 48.3 | 3.1 | -10.07 | -2.7 |  |  | no edge shown yet |
| money_level | total | 239-229 | 51.1 | 51.8 | -0.7 | -13.81 | -3.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 158-243 | 39.4 | 44.2 | -4.8 | -80.24 | -20.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 188-183 | 50.7 | 49.1 | 1.6 | -13.87 | -3.7 |  |  | no edge shown yet |
| sharp_gap | total | 224-220 | 50.5 | 49.8 | 0.7 | -16.2 | -3.6 |  |  | no edge shown yet |
| money_moving | moneyline | 166-233 | 41.6 | 44.9 | -3.2 | -67.52 | -16.9 |  |  | DROP: below break-even |
| money_moving | spread | 188-183 | 50.7 | 49.1 | 1.6 | -13.87 | -3.7 |  |  | no edge shown yet |
| money_moving | total | 229-221 | 50.9 | 49.8 | 1.1 | -12.73 | -2.8 |  |  | no edge shown yet |
| pin_value | moneyline | 14-22 | 38.9 | 43.7 | -4.8 | +5.59 | 15.5 |  |  | DROP: below break-even |
| pin_value | spread | 115-105 | 52.3 | 49.6 | 2.7 | -5.52 | -2.5 |  |  | no edge shown yet |
| pin_value | total | 127-120 | 51.4 | 50.4 | 1.0 | -5.79 | -2.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 117-90 | 56.5 | 56.8 | -0.3 | -18.22 | -8.8 |  |  | no edge shown yet |
| consensus_gap | spread | 47-40 | 54.0 | 49.1 | 4.9 | +0.42 | 0.5 |  |  | no edge shown yet |
| consensus_gap | total | 58-43 | 57.4 | 50.7 | 6.7 | +8.84 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 96-39 | 71.1 | 66.6 | 4.5 | -0.36 | -0.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 84-87 | 49.1 | 46.8 | 2.3 | +3.55 | 2.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 66-146 | 31.1 | 31.9 | -0.7 | -21.88 | -10.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 35-55 | 38.9 | 32.0 | 6.9 | +9.69 | 10.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 38-30 | 55.9 | 55.0 | 0.9 | -6.37 | -9.4 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 106-62 | 63.1 | 64.6 | -1.5 | -19.76 | -11.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 152-227 | 40.1 | 44.2 | -4.1 | -66.64 | -17.6 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 86-135 | 38.9 | 42.9 | -4.0 | -36.77 | -16.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 81-137 | 37.2 | 42.4 | -5.2 | -39.38 | -18.1 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 107-78 | 57.8 | 60.1 | -2.2 | -21.65 | -11.7 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 100-81 | 55.2 | 59.7 | -4.4 | -26.88 | -14.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 40-105 | 27.6 | 31.9 | -4.3 | -29.15 | -20.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 35-91 | 27.8 | 31.5 | -3.7 | -21.14 | -16.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 39-101 | 27.9 | 32.0 | -4.1 | -26.87 | -19.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 31-86 | 26.5 | 31.2 | -4.7 | -20.38 | -17.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 35-91 | 27.8 | 31.5 | -3.7 | -21.0 | -16.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 40-105 | 27.6 | 31.9 | -4.3 | -29.15 | -20.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 36-44 | 45.0 | 52.4 | -7.4 | -16.8 | -21.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-17 | 22.7 | 32.9 | -10.1 | -10.52 | -47.8 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | moneyline | 4-10 | 28.6 | 31.2 | -2.6 | -4.12 | -29.4 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | moneyline | 36-47 | 43.4 | 51.6 | -8.2 | -19.66 | -23.7 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-5 | 50.0 | 34.9 | 15.1 | +1.98 | 19.8 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | moneyline | 5-8 | 38.5 | 39.9 | -1.4 | -2.48 | -19.1 |  |  | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 27-64 | 29.7 | 32.4 | -2.7 | -12.92 | -14.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 27-69 | 28.1 | 32.3 | -4.2 | -17.92 | -18.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-9 | 40.0 | 43.7 | -3.7 | +0.07 | 0.5 |  |  | keep collecting (15/30) |
| money_level+rlm_ratio | moneyline | 6-14 | 30.0 | 36.8 | -6.8 | -7.34 | -36.7 |  |  | keep collecting (20/30) |
| consensus_gap+pin_move | moneyline | 31-13 | 70.5 | 54.3 | 16.2 | +17.6 | 40.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 53-30 | 63.9 | 63.9 | 0.0 | -1.38 | -1.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 7-11 | 38.9 | 33.2 | 5.6 | +0.77 | 4.3 |  |  | keep collecting (18/30) |
| follow_move+money_delta | moneyline | 28-71 | 28.3 | 33.8 | -5.5 | -30.57 | -30.9 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 23-59 | 28.0 | 32.1 | -4.0 | -12.44 | -15.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 44-98 | 31.0 | 32.7 | -1.8 | -28.06 | -19.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 15-34 | 30.6 | 32.7 | -2.1 | -15.04 | -30.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 15-42 | 26.3 | 32.5 | -6.2 | -22.62 | -39.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 20-59 | 25.3 | 31.6 | -6.3 | -26.69 | -33.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 22-65 | 25.3 | 32.5 | -7.2 | -30.75 | -35.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 44-98 | 31.0 | 32.7 | -1.8 | -28.06 | -19.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 40-57 | 41.2 | 41.6 | -0.4 | -2.18 | -2.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 23-48 | 32.4 | 32.2 | 0.2 | -2.06 | -2.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 20-45 | 30.8 | 32.3 | -1.5 | -2.52 | -3.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 38-62 | 38.0 | 41.0 | -3.0 | -7.57 | -7.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 18-50 | 26.5 | 31.2 | -4.7 | -9.26 | -13.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 23-59 | 28.0 | 32.1 | -4.0 | -12.44 | -15.2 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-3 | 57.1 | 52.7 | 4.5 | +10.32 | 147.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 2-1 | 66.7 | 31.2 | 35.5 | +10.98 | 366.0 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 13-9 | 59.1 | 39.7 | 19.4 | +7.11 | 32.3 |  |  | keep collecting (22/30) |
| money_level+pin_value | moneyline | 6-7 | 46.2 | 60.1 | -14.0 | -3.36 | -25.9 |  |  | keep collecting (13/30) |
| pin_move+pin_value | moneyline | 6-5 | 54.5 | 51.7 | 2.8 | +0.61 | 5.5 |  |  | keep collecting (11/30) |
| money_delta+pin_value | moneyline | 2-4 | 33.3 | 31.2 | 2.2 | +1.88 | 31.3 |  |  | keep collecting (6/30) |
| money_moving+pin_value | moneyline | 4-9 | 30.8 | 39.9 | -9.1 | -1.67 | -12.8 |  |  | keep collecting (13/30) |
| pin_value+sharp_gap | moneyline | 4-11 | 26.7 | 43.7 | -17.1 | -3.67 | -24.4 |  |  | keep collecting (15/30) |
| pin_rlm+pin_value | moneyline | 1-1 | 50.0 | 31.2 | 18.8 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 31.2 | 68.8 | +1.38 | 138.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | spread | 91-91 | 50.0 | 51.3 | -1.3 | -8.02 | -4.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 188-183 | 50.7 | 49.1 | 1.6 | -13.87 | -3.7 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 49-40 | 55.1 | 53.6 | 1.5 | +5.68 | 6.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 144-137 | 51.2 | 48.3 | 3.0 | -7.96 | -2.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 144-137 | 51.2 | 48.3 | 3.0 | -7.96 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 29-28 | 50.9 | 53.7 | -2.8 | -0.95 | -1.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 34-32 | 51.5 | 49.1 | 2.4 | -2.66 | -4.0 |  |  | no edge shown yet |
| follow_move+money_level | spread | 69-55 | 55.6 | 49.8 | 5.8 | +7.37 | 5.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 81-69 | 54.0 | 50.6 | 3.4 | +4.4 | 2.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 81-69 | 54.0 | 50.6 | 3.4 | +4.4 | 2.9 |  |  | no edge shown yet |
| money_level+pin_move | spread | 59-50 | 54.1 | 49.6 | 4.5 | +2.69 | 2.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 69-62 | 52.7 | 50.2 | 2.4 | -0.05 | -0.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 69-62 | 52.7 | 50.2 | 2.4 | -0.05 | -0.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 15-13 | 53.6 | 49.1 | 4.4 | +0.47 | 1.7 |  |  | keep collecting (28/30) |
| money_delta+money_moving | spread | 28-31 | 47.5 | 50.5 | -3.1 | -5.67 | -9.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 28-31 | 47.5 | 50.5 | -3.1 | -5.67 | -9.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 22-24 | 47.8 | 47.4 | 0.5 | -5.21 | -11.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 17-21 | 44.7 | 48.4 | -3.7 | -6.45 | -17.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 17-21 | 44.7 | 48.4 | -3.7 | -6.45 | -17.0 |  |  | no edge shown yet |
| money_level+pin_value | spread | 55-53 | 50.9 | 47.9 | 3.1 | -5.79 | -5.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 51-56 | 47.7 | 48.8 | -1.1 | -11.95 | -11.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 51-56 | 47.7 | 48.8 | -1.1 | -11.95 | -11.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 19-22 | 46.3 | 52.5 | -6.2 | -4.73 | -11.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 23-16 | 59.0 | 51.7 | 7.3 | +4.76 | 12.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 7-7 | 50.0 | 51.7 | -1.7 | -0.69 | -4.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | spread | 23-16 | 59.0 | 51.7 | 7.3 | +4.76 | 12.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 23-16 | 59.0 | 51.7 | 7.3 | +4.76 | 12.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 37-25 | 59.7 | 50.6 | 9.1 | +7.17 | 11.6 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 55-43 | 56.1 | 51.1 | 5.0 | +4.79 | 4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 16-16 | 50.0 | 50.0 | 0.0 | -2.18 | -6.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 15-7 | 68.2 | 50.0 | 18.2 | +5.92 | 26.9 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_quiet | spread | 4-0 | 100.0 | 56.1 | 43.9 | +3.51 | 87.8 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 7-5 | 58.3 | 54.0 | 4.3 | +1.18 | 9.8 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 11-11 | 50.0 | 53.3 | -3.3 | -0.75 | -3.4 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | spread | 17-13 | 56.7 | 53.2 | 3.4 | +2.54 | 8.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-4 | 66.7 | 54.0 | 12.6 | +3.24 | 27.0 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | spread | 17-13 | 56.7 | 53.2 | 3.4 | +2.54 | 8.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 3-3 | 50.0 | 54.0 | -4.0 | -0.37 | -6.1 |  |  | keep collecting (6/30) |
| money_delta+pin_move | spread | 14-18 | 43.8 | 52.3 | -8.5 | -5.26 | -16.4 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 12-7 | 63.2 | 52.2 | 10.9 | +3.65 | 19.2 |  |  | keep collecting (19/30) |
| money_moving+pin_rlm | spread | 15-10 | 60.0 | 51.2 | 8.8 | +3.62 | 14.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 15-10 | 60.0 | 51.2 | 8.8 | +3.62 | 14.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 7-4 | 63.6 | 53.9 | 9.8 | +2.19 | 19.9 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 15-10 | 60.0 | 51.2 | 8.8 | +3.62 | 14.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 53.6 | 26.4 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 13-8 | 61.9 | 50.9 | 11.0 | +3.7 | 17.6 |  |  | keep collecting (21/30) |
| pin_move+rlm_ratio | spread | 15-7 | 68.2 | 50.0 | 18.2 | +6.57 | 29.9 |  |  | keep collecting (22/30) |
| pin_value+rlm_ratio | spread | 5-1 | 83.3 | 52.0 | 31.3 | +3.38 | 56.4 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | spread | 11-6 | 64.7 | 49.6 | 15.1 | +4.1 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 7-6 | 53.8 | 53.3 | 0.6 | +0.4 | 3.1 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 6-1 | 85.7 | 52.6 | 33.1 | +4.48 | 64.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 11-6 | 64.7 | 49.6 | 15.1 | +4.1 | 24.1 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | spread | 5-7 | 41.7 | 49.0 | -7.3 | -2.46 | -20.5 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | spread | 4-3 | 57.1 | 52.6 | 4.5 | +0.47 | 6.7 |  |  | keep collecting (7/30) |
| money_delta+money_moving | total | 67-55 | 54.9 | 47.8 | 7.1 | +6.57 | 5.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 67-54 | 55.4 | 47.8 | 7.5 | +7.57 | 6.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 220-214 | 50.7 | 49.8 | 0.9 | -13.87 | -3.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 104-121 | 46.2 | 47.6 | -1.3 | -24.8 | -11.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 23-14 | 62.2 | 49.8 | 12.4 | +6.64 | 18.0 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 35-23 | 60.3 | 52.4 | 8.0 | +7.88 | 13.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 32-25 | 56.1 | 50.3 | 5.8 | +3.67 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 19-12 | 61.3 | 49.9 | 11.4 | +5.02 | 16.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 34-26 | 56.7 | 50.4 | 6.2 | +4.4 | 7.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 32-26 | 55.2 | 50.3 | 4.9 | +2.67 | 4.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 84-83 | 50.3 | 50.9 | -0.6 | -6.87 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 136-137 | 49.8 | 49.1 | 0.7 | -12.77 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 101-111 | 47.6 | 49.1 | -1.5 | -18.54 | -8.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 52-48 | 52.0 | 49.5 | 2.5 | -1.08 | -1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 137-138 | 49.8 | 49.1 | 0.7 | -12.87 | -4.7 |  |  | no edge shown yet |
| money_level+money_moving | total | 126-118 | 51.6 | 51.4 | 0.3 | -4.35 | -1.8 |  |  | no edge shown yet |
| money_level+pin_move | total | 62-64 | 49.2 | 51.1 | -1.9 | -8.05 | -6.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 69-61 | 53.1 | 51.9 | 1.2 | +0.56 | 0.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 121-116 | 51.1 | 51.4 | -0.3 | -6.78 | -2.9 |  |  | no edge shown yet |
| money_moving+pin_move | total | 85-84 | 50.3 | 49.4 | 0.9 | -6.63 | -3.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 61-54 | 53.0 | 50.2 | 2.8 | +0.89 | 0.8 |  |  | no edge shown yet |
| pin_move+pin_value | total | 56-60 | 48.3 | 49.8 | -1.5 | -9.55 | -8.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 82-86 | 48.8 | 49.3 | -0.5 | -11.36 | -6.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 60-57 | 51.3 | 50.2 | 1.1 | -3.02 | -2.6 |  |  | no edge shown yet |
| follow_move+money_delta | total | 54-52 | 50.9 | 47.6 | 3.3 | -2.29 | -2.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 34-33 | 50.7 | 47.6 | 3.2 | -1.76 | -2.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 35-32 | 52.2 | 47.3 | 4.9 | +0.36 | 0.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 50-54 | 48.1 | 47.7 | 0.4 | -7.85 | -7.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 80-80 | 50.0 | 47.9 | 2.1 | -6.52 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 41-35 | 53.9 | 47.6 | 6.3 | +2.82 | 3.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 67-67 | 50.0 | 47.6 | 2.4 | -5.25 | -3.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 79-77 | 50.6 | 47.9 | 2.8 | -4.43 | -2.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 54-59 | 47.8 | 47.6 | 0.2 | -9.2 | -8.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 67-69 | 49.3 | 47.6 | 1.7 | -7.3 | -5.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 80-80 | 50.0 | 47.9 | 2.1 | -6.52 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 10-2 | 83.3 | 47.8 | 35.5 | +7.03 | 58.6 |  |  | keep collecting (12/30) |
| consensus_gap+rlm_quiet | total | 10-7 | 58.8 | 47.7 | 11.2 | +2.13 | 12.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | total | 9-4 | 69.2 | 47.8 | 21.5 | +4.17 | 32.0 |  |  | keep collecting (13/30) |
| money_delta+pin_value | total | 21-13 | 61.8 | 48.0 | 13.8 | +5.98 | 17.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 23-25 | 47.9 | 47.6 | 0.3 | -4.01 | -8.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 16-16 | 50.0 | 48.0 | 2.0 | -1.56 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 45-41 | 52.3 | 47.8 | 4.5 | +0.32 | 0.4 |  |  | no edge shown yet |
| money_delta+money_level | total | 15-21 | 41.7 | 48.2 | -6.6 | -7.21 | -20.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 24-20 | 54.5 | 47.5 | 7.1 | +2.08 | 4.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 10-11 | 47.6 | 48.1 | -0.5 | -1.82 | -8.7 |  |  | keep collecting (21/30) |
| money_level+rlm_ratio | total | 18-18 | 50.0 | 48.7 | 1.3 | -1.6 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 48-42 | 53.3 | 47.8 | 5.5 | +2.01 | 2.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 48-44 | 52.2 | 47.8 | 4.4 | +0.01 | 0.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 45-42 | 51.7 | 47.9 | 3.8 | -0.68 | -0.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 45-41 | 52.3 | 47.8 | 4.5 | +0.32 | 0.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 48-44 | 52.2 | 47.8 | 4.4 | +0.01 | 0.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 29-30 | 49.2 | 47.7 | 1.4 | -3.36 | -5.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 5-3 | 62.5 | 48.0 | 14.5 | +1.54 | 19.3 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | total | 15-15 | 50.0 | 47.7 | 2.3 | -1.43 | -4.8 |  |  | no edge shown yet |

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
| rlm_quiet | both | 60-76 | 44.1 | 36.8 | 7.3 | +25.9 | 19.0 | 0.61 | 47.8 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.5 | -18.0 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 39.8 | 14.0 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 878-794 | 52.5 | 50.6 | 1.9 | -60.61 | -3.6 | 0.16 | 41.0 | no edge shown yet |
| rlm_ratio | both | 42-34 | 55.3 | 39.5 | 15.8 | +36.07 | 47.5 | 0.52 | 53.9 | no edge shown yet |
| money_level | both | 260-177 | 59.5 | 58.6 | 0.9 | -24.93 | -5.7 | -0.27 | 36.8 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 215-190 | 53.1 | 49.1 | 4.0 | +25.93 | 6.4 | 0.24 | 43.7 | no edge shown yet |
| money_moving | both | 163-129 | 55.8 | 50.3 | 5.6 | +19.64 | 6.7 | 0.22 | 44.5 | no edge shown yet |
| pin_value | both | 74-73 | 50.3 | 48.9 | 1.4 | -7.23 | -4.9 | 0.13 | 38.1 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.2 | -32.2 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 435-479 | 47.6 | 49.8 | -2.2 | -75.66 | -8.3 | 0.42 | 46.4 | DROP: below break-even |
| consensus_gap+money_level | both | 60-48 | 55.6 | 62.8 | -7.2 | -15.59 | -14.4 | -0.12 | 39.8 | no edge shown yet |
| consensus_gap+money_moving | both | 29-30 | 49.2 | 48.9 | 0.3 | +2.66 | 4.5 | 0.6 | 49.2 | no edge shown yet |
| consensus_gap+pin_value | both | 30-31 | 49.2 | 47.1 | 2.0 | -4.8 | -7.9 | 0.27 | 44.3 | no edge shown yet |
| follow_move+rlm_quiet | both | 60-76 | 44.1 | 36.8 | 7.3 | +25.9 | 19.0 | 0.61 | 47.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 42-34 | 55.3 | 39.5 | 15.8 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 107-65 | 62.2 | 49.3 | 12.9 | +41.61 | 24.2 | 0.46 | 47.7 | !! CHECK: follow_move+sharp_gap early both all sits +12.9 pts from its base (49.3%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 96-57 | 62.7 | 57.1 | 5.6 | +3.89 | 2.5 | -0.06 | 45.1 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.3 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.6 | 11.3 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 27-21 | 56.2 | 37.2 | 19.0 | +33.65 | 70.1 | 0.34 | 52.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 30-27 | 52.6 | 37.7 | 15.0 | +30.38 | 53.3 | 0.45 | 50.9 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 42-34 | 55.3 | 39.5 | 15.8 | +36.07 | 47.5 | 0.52 | 53.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 147-100 | 59.5 | 55.8 | 3.7 | -3.48 | -1.4 | -0.04 | 40.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 98-78 | 55.7 | 48.2 | 7.5 | +26.54 | 15.1 | 0.38 | 47.7 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.0 | 1.5 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.5 | 12.5 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.8 | 30.2 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 38.7 | 13.6 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.9 | -50.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 63-65 | 49.2 | 53.0 | -3.8 | -10.0 | -7.8 | 0.91 | 56.2 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 6-8 | 42.9 | 35.7 | 7.1 | +6.81 | 48.7 | 1.03 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 25-23 | 52.1 | 48.8 | 3.3 | -1.0 | -2.1 | -0.15 | 29.2 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 42.9 | -26.2 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 44-64 | 40.7 | 49.1 | -8.4 | -10.32 | -9.6 | 0.48 | 45.4 | DROP: below break-even |
| follow_move+money_level | both | 125-64 | 66.1 | 59.2 | 6.9 | -1.47 | -0.8 | -0.01 | 41.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 42.8 | 7.2 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.4 | 14.6 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 80-50 | 61.5 | 50.7 | 10.9 | +29.48 | 22.7 | 0.46 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.3 | 50.7 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 39.5 | 22.0 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.0 | 23.1 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 23-23 | 50.0 | 37.5 | 12.5 | +23.11 | 50.2 | 0.78 | 47.8 | no edge shown yet |
| money_moving+rlm_ratio | both | 22-14 | 61.1 | 40.3 | 20.8 | +29.23 | 81.2 | 0.95 | 58.3 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 38.8 | 21.2 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.2 | -25.2 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.0 | -4.0 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.4 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 50.1 | -10.1 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.4 | -51.4 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.9 | -13.6 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.9 | -9.5 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 28.6 | 21.4 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 28.6 | 21.4 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.3 | 26.2 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.1 | 0.9 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 33-51 | 39.3 | 29.1 | 10.2 | +26.3 | 31.3 | 0.59 | 46.4 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 24-23 | 51.1 | 49.2 | 1.8 | -1.05 | -2.2 | 0.79 | 55.3 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.3 | -24.3 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.6 | -33.2 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 49.9 | -4.9 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.6 | 4.7 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.4 | 25.6 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 353-261 | 57.5 | 51.7 | 5.7 | -9.85 | -1.6 | 0.07 | 42.2 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 226-243 | 48.2 | 50.0 | -1.8 | -34.31 | -7.3 | 0.04 | 33.3 | DROP: below break-even |
| follow_move | total | 299-290 | 50.8 | 49.9 | 0.9 | -16.45 | -2.8 | 0.36 | 45.8 | no edge shown yet |
| rlm_ratio | moneyline | 20-21 | 48.8 | 30.7 | 18.1 | +28.79 | 70.2 | 0.4 | 53.7 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.2 | 16.3 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 146-73 | 66.7 | 66.9 | -0.2 | -24.37 | -11.1 | -0.43 | 39.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.8 | 1.2 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 96-86 | 52.7 | 50.5 | 2.2 | +1.19 | 0.7 | -0.32 | 30.8 | no edge shown yet |
| sharp_gap | moneyline | 96-100 | 49.0 | 48.3 | 0.7 | +7.88 | 4.0 | 0.16 | 48.5 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.8 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 99-74 | 57.2 | 49.9 | 7.3 | +16.05 | 9.3 | 0.22 | 38.7 | no edge shown yet |
| money_moving | moneyline | 72-67 | 51.8 | 50.8 | 1.0 | -1.03 | -0.7 | 0.19 | 50.4 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.0 | 23.0 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 73-55 | 57.0 | 49.9 | 7.1 | +11.49 | 9.0 | 0.2 | 37.5 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.4 | -21.4 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 36-33 | 52.2 | 48.9 | 3.3 | -1.43 | -2.1 | 0.22 | 34.8 | no edge shown yet |
| pin_value | total | 36-32 | 52.9 | 50.1 | 2.9 | +0.51 | 0.7 | 0.01 | 38.2 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.7 | -20.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 193-259 | 42.7 | 50.2 | -7.5 | -70.52 | -15.6 | 0.28 | 45.8 | DROP: below break-even |
| consensus_gap | spread | 107-91 | 54.0 | 48.7 | 5.4 | +2.44 | 1.2 | 0.33 | 40.4 | no edge shown yet |
| consensus_gap | total | 135-129 | 51.1 | 50.1 | 1.1 | -7.58 | -2.9 | 0.72 | 51.9 | no edge shown yet |
| money_level+sharp_gap | moneyline | 71-40 | 64.0 | 62.9 | 1.0 | -12.39 | -11.2 | -0.29 | 45.9 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 32-33 | 49.2 | 56.9 | -7.7 | -5.77 | -8.9 | 0.63 | 52.3 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 33.9 | -8.9 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 3-6 | 33.3 | 28.6 | 4.7 | +6.12 | 68.0 | 1.16 | 88.9 | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.9 | -9.5 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 33-51 | 39.3 | 29.1 | 10.2 | +26.3 | 31.3 | 0.59 | 46.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 44-21 | 67.7 | 66.8 | 0.9 | -7.51 | -11.6 | -0.3 | 49.2 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 29-48 | 37.7 | 49.2 | -11.5 | -7.65 | -9.9 | 0.45 | 46.8 | DROP: below break-even |
| follow_move+money_level | moneyline | 78-24 | 76.5 | 67.2 | 9.3 | -4.25 | -4.2 | -0.32 | 39.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 43-23 | 65.2 | 51.9 | 13.2 | +22.61 | 34.3 | 0.31 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 46-34 | 57.5 | 67.7 | -10.2 | -13.94 | -17.4 | -0.33 | 40.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 51-31 | 62.2 | 49.0 | 13.2 | +24.61 | 30.0 | 0.29 | 48.8 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 37-43 | 46.2 | 46.3 | -0.0 | +6.09 | 7.6 | 0.4 | 57.5 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-26 | 38.1 | 49.0 | -10.9 | -4.86 | -11.6 | 0.68 | 52.4 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 20-21 | 48.8 | 30.7 | 18.1 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 15-15 | 50.0 | 30.0 | 20.0 | +28.7 | 95.7 | 0.31 | 50.0 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 15-19 | 44.1 | 29.8 | 14.3 | +24.7 | 72.6 | 0.31 | 50.0 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 20-21 | 48.8 | 30.7 | 18.1 | +28.79 | 70.2 | 0.4 | 53.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.6 | 11.4 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 12-16 | 42.9 | 30.1 | 12.7 | +20.14 | 71.9 | 1.1 | 53.6 | keep collecting (28/30) |
| money_moving+rlm_ratio | moneyline | 10-8 | 55.6 | 31.0 | 24.6 | +24.15 | 134.2 | 1.17 | 61.1 | keep collecting (18/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.6 | 4.7 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.6 | 7.8 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-1 | 66.7 | 42.9 | 23.8 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 5-6 | 45.5 | 32.5 | 13.0 | +0.09 | 0.8 | 0.65 | 63.6 | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.9 | -9.5 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-1 | 50.0 | 28.6 | 21.4 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 1-1 | 50.0 | 28.6 | 21.4 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.6 | 38.1 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.6 | 31.4 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.6 | 51.4 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.6 | 4.7 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.3 | -0.8 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.3 | 37.1 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 15-9 | 62.5 | 47.8 | 14.7 | +3.84 | 16.0 | 0.29 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.5 | 10.4 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.1 | 14.4 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.4 | -5.5 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.7 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 48.9 | 5.0 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.3 | 17.4 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 10-12 | 45.5 | 47.6 | -2.2 | -3.3 | -15.0 | 1.0 | 50.0 | keep collecting (22/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.3 | 16.2 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.0 | 6.6 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-9 | 59.1 | 48.3 | 10.8 | +2.36 | 10.7 | 0.18 | 27.3 | keep collecting (22/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.3 | 53.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.3 | 53.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.3 | 53.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.5 | 27.5 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.3 | 53.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.3 | 53.7 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.7 | -3.7 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.2 | 15.4 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 47.9 | -36.8 | -7.09 | -78.8 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 0-3 | 0.0 | 48.8 | -48.8 | -3.0 | -100.0 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_move | spread | 2-4 | 33.3 | 47.5 | -14.2 | -2.15 | -35.8 | 0.0 | 16.7 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.7 | -53.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.3 | 53.7 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 24-23 | 51.1 | 49.2 | 1.8 | -1.05 | -2.2 | 0.79 | 55.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 42-30 | 58.3 | 50.4 | 8.0 | +8.29 | 11.5 | -0.12 | 36.1 | no edge shown yet |
| money_level+sharp_gap | total | 62-48 | 56.4 | 50.3 | 6.0 | +8.29 | 7.5 | -0.07 | 34.5 | no edge shown yet |
| money_moving+sharp_gap | total | 51-30 | 63.0 | 49.9 | 13.1 | +16.41 | 20.3 | 0.26 | 37.0 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.9 | -50.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.7 | 19.6 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 35-30 | 53.8 | 50.4 | 3.4 | +1.8 | 2.8 | 0.2 | 43.1 | no edge shown yet |
| follow_move+pin_value | total | 11-12 | 47.8 | 50.0 | -2.2 | -2.08 | -9.0 | -0.3 | 30.4 | keep collecting (23/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.2 | 16.3 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 46-27 | 63.0 | 49.9 | 13.2 | +14.91 | 20.4 | 0.55 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.3 | 5.3 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.5 | 25.5 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.2 | 16.3 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 28-24 | 53.8 | 49.8 | 4.1 | +1.65 | 3.2 | 0.58 | 50.0 | no edge shown yet |
| consensus_gap+money_level | total | 9-8 | 52.9 | 50.6 | 2.4 | +0.03 | 0.2 | -0.35 | 17.6 | keep collecting (17/30) |
| consensus_gap+money_moving | total | 8-3 | 72.7 | 49.9 | 22.8 | +4.2 | 38.2 | 0.18 | 36.4 | keep collecting (11/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.2 | -5.4 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 10-13 | 43.5 | 50.0 | -6.5 | -3.98 | -17.3 | 0.0 | 30.4 | keep collecting (23/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.3 | 17.3 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 21-20 | 51.2 | 49.8 | 1.4 | -0.94 | -2.3 | 1.32 | 65.9 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.3 | 49.7 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.4 | 0.6 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.4 | 23.3 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.7 | 50.3 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.5 | 28.3 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 9-7 | 56.2 | 49.2 | 7.0 | +1.22 | 7.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.2 | 19.5 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.2 | 17.5 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 5-5 | 50.0 | 49.5 | 0.5 | -0.37 | -3.7 | 1.0 | 70.0 | keep collecting (10/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.5 | 10.5 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.1 | 0.9 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.1 | 30.9 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.9 | -30.9 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 4-6 | 40.0 | 50.2 | -10.2 | -2.28 | -22.8 | 0.7 | 50.0 | keep collecting (10/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.9 | -50.9 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.1 | -15.8 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.1 | 0.9 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 401-563 | 41.6 | 42.0 | -0.4 | -74.92 | -7.8 |  |  | DROP: below break-even |
| pin_move | both | 876-869 | 50.2 | 49.7 | 0.5 | -35.31 | -2.0 |  |  | DROP: below break-even |
| money_delta | both | 492-655 | 42.9 | 43.8 | -0.9 | -98.61 | -8.6 |  |  | DROP: below break-even |
| pin_rlm | both | 230-284 | 44.7 | 41.8 | 2.9 | +12.99 | 2.5 |  |  | DROP: below break-even |
| follow_move | both | 1422-1362 | 51.1 | 50.5 | 0.6 | -164.85 | -5.9 |  |  | no edge shown yet |
| rlm_ratio | both | 343-426 | 44.6 | 43.1 | 1.5 | -29.76 | -3.9 |  |  | DROP: below break-even |
| money_level | both | 1804-1363 | 57.0 | 55.3 | 1.7 | -120.92 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1415-1621 | 46.6 | 47.5 | -0.9 | -228.91 | -7.5 |  |  | DROP: below break-even |
| money_moving | both | 1429-1612 | 47.0 | 47.8 | -0.8 | -220.32 | -7.2 |  |  | DROP: below break-even |
| pin_value | both | 611-607 | 50.2 | 48.6 | 1.6 | -1.96 | -0.2 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 51.2 | 15.4 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 552-621 | 47.1 | 49.6 | -2.6 | -96.55 | -8.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 203-178 | 53.3 | 51.7 | 1.6 | -9.02 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 232-331 | 41.2 | 46.7 | -5.5 | -51.39 | -9.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 147-126 | 53.8 | 51.2 | 2.6 | +21.55 | 7.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 37-51 | 42.0 | 39.6 | 2.4 | +13.02 | 14.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 209-214 | 49.4 | 46.9 | 2.5 | +7.16 | 1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 42-58 | 42.0 | 40.7 | 1.3 | +0.82 | 0.8 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 231-339 | 40.5 | 46.3 | -5.7 | -56.23 | -9.9 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 760-827 | 47.9 | 48.4 | -0.5 | -111.46 | -7.0 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 633-645 | 49.5 | 49.7 | -0.1 | -55.75 | -4.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 187-220 | 45.9 | 42.7 | 3.2 | -3.46 | -0.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 218-197 | 52.5 | 49.3 | 3.2 | +6.77 | 1.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 343-426 | 44.6 | 43.1 | 1.5 | -29.76 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 761-827 | 47.9 | 48.2 | -0.3 | -104.06 | -6.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 493-534 | 48.0 | 48.2 | -0.2 | -36.84 | -3.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 224-273 | 45.1 | 41.9 | 3.2 | +18.03 | 3.6 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 273-305 | 47.2 | 47.9 | -0.7 | -27.85 | -4.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 333-412 | 44.7 | 43.2 | 1.5 | -26.3 | -3.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1371-1561 | 46.8 | 47.6 | -0.8 | -204.61 | -7.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 215-236 | 47.7 | 43.5 | 4.2 | +23.07 | 5.1 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 274-265 | 50.8 | 49.6 | 1.3 | -10.16 | -1.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 196-207 | 48.6 | 44.2 | 4.4 | +15.62 | 3.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 495-542 | 47.7 | 48.0 | -0.3 | -41.72 | -4.0 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 63-62 | 50.4 | 46.9 | 3.5 | +12.73 | 10.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 187-220 | 45.9 | 42.7 | 3.2 | -3.46 | -0.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 230-284 | 44.7 | 41.8 | 2.9 | +12.99 | 2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 60-50 | 54.5 | 48.6 | 5.9 | +4.94 | 4.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 274-311 | 46.8 | 48.0 | -1.1 | -32.96 | -5.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 343-426 | 44.6 | 43.1 | 1.5 | -29.76 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 252-321 | 44.0 | 44.5 | -0.6 | -60.06 | -10.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 973-864 | 53.0 | 52.2 | 0.7 | -80.27 | -4.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 952-856 | 52.7 | 52.1 | 0.6 | -80.47 | -4.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 823-601 | 57.8 | 55.9 | 1.9 | -63.85 | -4.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 132-121 | 52.2 | 47.6 | 4.6 | +5.44 | 2.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 355-251 | 58.6 | 58.5 | 0.0 | -21.27 | -3.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 467-413 | 53.1 | 53.3 | -0.2 | -35.51 | -4.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 304-280 | 52.1 | 50.0 | 2.1 | -16.33 | -2.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 38-71 | 34.9 | 38.4 | -3.6 | -13.95 | -12.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 401-563 | 41.6 | 42.0 | -0.4 | -74.92 | -7.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 217-322 | 40.3 | 41.4 | -1.2 | -46.49 | -8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 365-514 | 41.5 | 42.3 | -0.7 | -75.33 | -8.6 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 61-125 | 32.8 | 38.4 | -5.6 | -23.24 | -12.5 |  |  | DROP: below break-even |
| money_delta+money_level | both | 160-154 | 51.0 | 46.8 | 4.1 | +11.96 | 3.8 |  |  | no edge shown yet |
| money_delta+pin_value | both | 103-96 | 51.8 | 47.4 | 4.4 | +4.93 | 2.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 362-508 | 41.6 | 42.2 | -0.6 | -72.5 | -8.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 172-271 | 38.8 | 40.0 | -1.2 | -37.98 | -8.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 209-317 | 39.7 | 41.3 | -1.6 | -47.49 | -9.0 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 115-189 | 37.8 | 41.5 | -3.7 | -57.87 | -19.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 202-245 | 45.2 | 43.6 | 1.6 | -5.36 | -1.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 95-145 | 39.6 | 39.9 | -0.3 | -18.62 | -7.8 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.2 | 15.4 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 181-224 | 44.7 | 45.4 | -0.8 | -32.0 | -7.9 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 83-70 | 54.2 | 46.5 | 7.7 | +11.49 | 7.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 128-163 | 44.0 | 41.6 | 2.4 | -8.71 | -3.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 180-223 | 44.7 | 42.8 | 1.9 | -28.72 | -7.1 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 56-67 | 45.5 | 47.9 | -2.4 | -5.43 | -4.4 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.1 | 50.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 118-256 | 31.6 | 29.4 | 2.2 | -29.34 | -7.8 |  |  | DROP: below break-even |
| rlm_quiet | spread | 94-84 | 52.8 | 51.7 | 1.1 | +3.35 | 1.9 |  |  | no edge shown yet |
| rlm_quiet | total | 189-223 | 45.9 | 49.4 | -3.5 | -48.93 | -11.9 |  |  | DROP: below break-even |
| pin_move | moneyline | 209-203 | 50.7 | 48.1 | 2.6 | +22.62 | 5.5 |  |  | no edge shown yet |
| pin_move | spread | 332-336 | 49.7 | 50.5 | -0.8 | -33.67 | -5.0 |  |  | no edge shown yet |
| pin_move | total | 335-330 | 50.4 | 49.8 | 0.6 | -24.26 | -3.6 |  |  | no edge shown yet |
| money_delta | moneyline | 96-271 | 26.2 | 30.3 | -4.2 | -76.65 | -20.9 |  |  | DROP: below break-even |
| money_delta | spread | 161-171 | 48.5 | 51.2 | -2.7 | -24.26 | -7.3 |  |  | no edge shown yet |
| money_delta | total | 235-213 | 52.5 | 49.4 | 3.1 | +2.3 | 0.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 65-143 | 31.2 | 30.0 | 1.2 | +3.05 | 1.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 40-33 | 54.8 | 51.3 | 3.5 | +3.41 | 4.7 |  |  | no edge shown yet |
| pin_rlm | total | 125-108 | 53.6 | 49.3 | 4.3 | +6.53 | 2.8 |  |  | no edge shown yet |
| follow_move | moneyline | 503-426 | 54.1 | 51.8 | 2.3 | -67.13 | -7.2 |  |  | no edge shown yet |
| follow_move | spread | 416-423 | 49.6 | 49.8 | -0.2 | -44.3 | -5.3 |  |  | DROP: below break-even |
| follow_move | total | 503-513 | 49.5 | 49.8 | -0.3 | -53.42 | -5.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 77-185 | 29.4 | 30.4 | -1.0 | -31.93 | -12.2 |  |  | DROP: below break-even |
| rlm_ratio | spread | 64-59 | 52.0 | 50.5 | 1.5 | -1.0 | -0.8 |  |  | no edge shown yet |
| rlm_ratio | total | 202-182 | 52.6 | 49.4 | 3.2 | +3.17 | 0.8 |  |  | no edge shown yet |
| money_level | moneyline | 707-305 | 69.9 | 67.2 | 2.6 | -52.98 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 507-508 | 50.0 | 48.8 | 1.1 | -51.92 | -5.1 |  |  | DROP: below break-even |
| money_level | total | 590-550 | 51.8 | 50.4 | 1.4 | -16.02 | -1.4 |  |  | no edge shown yet |
| sharp_gap | moneyline | 359-569 | 38.7 | 42.8 | -4.1 | -134.39 | -14.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 511-493 | 50.9 | 49.4 | 1.5 | -32.43 | -3.2 |  |  | no edge shown yet |
| sharp_gap | total | 545-559 | 49.4 | 49.8 | -0.5 | -62.09 | -5.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 375-549 | 40.6 | 43.6 | -3.1 | -112.62 | -12.2 |  |  | DROP: below break-even |
| money_moving | spread | 508-496 | 50.6 | 49.3 | 1.3 | -38.3 | -3.8 |  |  | no edge shown yet |
| money_moving | total | 546-567 | 49.1 | 49.9 | -0.8 | -69.39 | -6.2 |  |  | DROP: below break-even |
| pin_value | moneyline | 32-76 | 29.6 | 35.7 | -6.1 | +16.46 | 15.2 |  |  | DROP: below break-even |
| pin_value | spread | 274-253 | 52.0 | 49.5 | 2.5 | -14.8 | -2.8 |  |  | no edge shown yet |
| pin_value | total | 305-278 | 52.3 | 50.1 | 2.2 | -3.62 | -0.6 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.7 | 46.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 257-362 | 41.5 | 49.5 | -8.0 | -95.55 | -15.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 132-115 | 53.4 | 49.0 | 4.5 | -2.11 | -0.9 |  |  | no edge shown yet |
| consensus_gap | total | 163-144 | 53.1 | 50.4 | 2.7 | +1.11 | 0.4 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 252-161 | 61.0 | 61.8 | -0.8 | -28.36 | -6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 236-162 | 59.3 | 61.3 | -2.0 | -33.2 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 339-529 | 39.1 | 42.7 | -3.7 | -108.02 | -12.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 90-97 | 48.1 | 54.0 | -5.9 | -26.79 | -14.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-53 | 18.5 | 30.6 | -12.1 | -19.16 | -29.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 118-256 | 31.6 | 29.4 | 2.2 | -29.34 | -7.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 191-104 | 64.7 | 68.1 | -3.3 | -17.13 | -5.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 91-197 | 31.6 | 44.1 | -12.5 | -40.55 | -14.1 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -12.5 pts from its base (44.1%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 351-141 | 71.3 | 68.0 | 3.3 | -31.51 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 187-244 | 43.4 | 45.1 | -1.7 | -49.43 | -11.5 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 90-246 | 26.8 | 30.0 | -3.2 | -57.95 | -17.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 88-245 | 26.4 | 30.0 | -3.6 | -59.14 | -17.8 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 89-205 | 30.3 | 43.2 | -12.9 | -46.29 | -15.7 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -12.9 pts from its base (43.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 179-245 | 42.2 | 44.3 | -2.1 | -51.46 | -12.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 58-158 | 26.9 | 29.2 | -2.3 | -27.06 | -12.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 59-159 | 27.1 | 29.2 | -2.1 | -28.46 | -13.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 59-49 | 54.6 | 53.6 | 1.1 | +21.53 | 19.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-34 | 30.6 | 31.2 | -0.6 | +10.63 | 21.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-40 | 16.7 | 30.4 | -13.7 | -11.16 | -23.2 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 167-155 | 51.9 | 48.7 | 3.2 | +8.9 | 2.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 47-99 | 32.2 | 30.3 | 1.8 | -10.98 | -7.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 77-185 | 29.4 | 30.4 | -1.0 | -31.93 | -12.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 86-121 | 41.5 | 41.8 | -0.3 | +6.51 | 3.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 64-136 | 32.0 | 30.1 | 1.9 | +8.65 | 4.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 75-177 | 29.8 | 30.5 | -0.7 | -27.05 | -10.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 50-95 | 34.5 | 30.1 | 4.4 | +13.12 | 9.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 58-88 | 39.7 | 29.8 | 10.0 | +18.56 | 12.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 41-76 | 35.0 | 30.8 | 4.3 | +4.75 | 4.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 84-127 | 39.8 | 41.2 | -1.4 | -0.06 | -0.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 32-83 | 27.8 | 29.3 | -1.5 | -14.45 | -12.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 47-99 | 32.2 | 30.3 | 1.8 | -10.98 | -7.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 65-143 | 31.2 | 30.0 | 1.2 | +3.05 | 1.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 54-151 | 26.3 | 29.0 | -2.7 | -26.3 | -12.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 77-185 | 29.4 | 30.4 | -1.0 | -31.93 | -12.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 18-92 | 16.4 | 30.1 | -13.8 | -27.85 | -25.3 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 19-54 | 26.0 | 33.9 | -7.8 | +1.45 | 2.0 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 31-69 | 31.0 | 31.2 | -0.2 | -14.21 | -14.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 37-86 | 30.1 | 30.3 | -0.2 | -14.99 | -12.2 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 4-22 | 15.4 | 28.6 | -13.2 | -9.3 | -35.8 |  |  | keep collecting (26/30) |
| money_moving+pin_value | moneyline | 14-42 | 25.0 | 33.2 | -8.2 | +6.77 | 12.1 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-14 | 46.2 | 41.8 | 4.4 | +7.88 | 30.3 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | moneyline | 6-12 | 33.3 | 28.6 | 4.7 | +11.45 | 63.6 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | moneyline | 14-46 | 23.3 | 34.3 | -11.0 | +2.77 | 4.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 51-118 | 30.2 | 31.9 | -1.7 | -40.66 | -24.1 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 27-32 | 45.8 | 34.4 | 11.4 | +13.22 | 22.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 43-103 | 29.5 | 30.9 | -1.5 | -33.75 | -23.1 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 120-72 | 62.5 | 65.6 | -3.1 | -8.15 | -4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 16-17 | 48.5 | 35.1 | 13.4 | +3.29 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 19-25 | 43.2 | 37.3 | 5.8 | -1.25 | -2.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 35-94 | 27.1 | 29.9 | -2.8 | -36.65 | -28.4 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-9 | 55.0 | 62.8 | -7.8 | -2.68 | -13.4 |  |  | keep collecting (20/30) |
| follow_move+pin_value | moneyline | 6-10 | 37.5 | 42.0 | -4.5 | +5.52 | 34.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 3-7 | 30.0 | 28.6 | 1.4 | +6.5 | 65.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 2-3 | 40.0 | 28.6 | 11.4 | -0.1 | -2.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 49-34 | 59.0 | 48.2 | 10.8 | +7.83 | 9.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 64-63 | 50.4 | 48.6 | 1.8 | -8.42 | -6.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 40-44 | 47.6 | 49.2 | -1.6 | -9.74 | -11.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 7-6 | 53.8 | 50.9 | 3.0 | -0.02 | -0.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | spread | 94-77 | 55.0 | 48.9 | 6.1 | +3.28 | 1.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.9 | 10.7 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 63-63 | 50.0 | 48.8 | 1.2 | -9.32 | -7.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 238-229 | 51.0 | 49.3 | 1.7 | -13.7 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 214-228 | 48.4 | 50.2 | -1.8 | -32.96 | -7.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 30-25 | 54.5 | 50.7 | 3.8 | +2.45 | 4.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 93-76 | 55.0 | 49.1 | 5.9 | +4.95 | 2.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 64-59 | 52.0 | 50.5 | 1.5 | -1.0 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 239-228 | 51.2 | 49.4 | 1.8 | -11.57 | -2.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 185-188 | 49.6 | 49.9 | -0.3 | -20.88 | -5.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 38-33 | 53.5 | 51.2 | 2.3 | +1.58 | 2.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 130-136 | 48.9 | 49.0 | -0.1 | -23.78 | -8.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 62-58 | 51.7 | 50.4 | 1.2 | -1.93 | -1.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 503-488 | 50.8 | 49.4 | 1.4 | -34.8 | -3.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 40-33 | 54.8 | 51.3 | 3.5 | +3.41 | 4.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 127-123 | 50.8 | 50.0 | 0.8 | -11.75 | -4.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 37-33 | 52.9 | 50.6 | 2.2 | +0.63 | 0.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 188-188 | 50.0 | 49.9 | 0.1 | -18.15 | -4.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 14-14 | 50.0 | 51.6 | -1.6 | -1.69 | -6.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_ratio | spread | 30-25 | 54.5 | 50.7 | 3.8 | +2.45 | 4.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 40-33 | 54.8 | 51.3 | 3.5 | +3.41 | 4.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 12-9 | 57.1 | 49.8 | 7.3 | +1.37 | 6.5 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 130-136 | 48.9 | 49.0 | -0.2 | -23.84 | -9.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 64-59 | 52.0 | 50.5 | 1.5 | -1.0 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 221-219 | 50.2 | 48.8 | 1.4 | -19.32 | -4.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 34-36 | 48.6 | 50.0 | -1.4 | -5.43 | -7.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 392-380 | 50.8 | 48.9 | 1.9 | -27.51 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 78-70 | 52.7 | 48.1 | 4.6 | -3.33 | -2.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 391-381 | 50.6 | 48.8 | 1.8 | -29.43 | -3.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 165-176 | 48.4 | 49.5 | -1.1 | -27.64 | -8.1 |  |  | no edge shown yet |
| money_level+pin_value | spread | 140-140 | 50.0 | 48.5 | 1.5 | -19.44 | -6.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 17-17 | 50.0 | 51.1 | -1.1 | -2.46 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 57-69 | 45.2 | 50.8 | -5.5 | -17.35 | -13.8 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 55-53 | 50.9 | 49.9 | 1.0 | -3.49 | -3.2 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 96-105 | 47.8 | 50.6 | -2.9 | -18.31 | -9.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 44-34 | 56.4 | 51.0 | 5.5 | +4.52 | 5.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 95-103 | 48.0 | 50.6 | -2.6 | -17.29 | -8.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 94-84 | 52.8 | 51.7 | 1.1 | +3.35 | 1.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-8 | 73.3 | 51.7 | 21.6 | +12.02 | 40.1 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 38-23 | 62.3 | 51.8 | 10.5 | +11.76 | 19.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 19-18 | 51.4 | 50.3 | 1.0 | -0.89 | -2.4 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 50-63 | 44.2 | 51.5 | -7.2 | -17.35 | -15.4 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 23-33 | 41.1 | 50.3 | -9.2 | -12.47 | -22.3 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.7 | 46.3 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 20-22 | 47.6 | 51.4 | -3.8 | -3.9 | -9.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 25-28 | 47.2 | 51.9 | -4.7 | -4.82 | -9.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 37-23 | 61.7 | 51.7 | 9.9 | +10.81 | 18.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 55-49 | 52.9 | 52.1 | 0.8 | +2.2 | 2.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-3 | 80.0 | 52.2 | 27.8 | +8.04 | 53.6 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_quiet | spread | 6-3 | 66.7 | 52.1 | 14.6 | +2.18 | 24.2 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | spread | 11-9 | 55.0 | 50.7 | 4.3 | +0.66 | 3.3 |  |  | keep collecting (20/30) |
| follow_move+money_delta | total | 144-134 | 51.8 | 49.4 | 2.4 | -2.05 | -0.7 |  |  | no edge shown yet |
| money_level+money_moving | total | 330-322 | 50.6 | 50.2 | 0.4 | -22.48 | -3.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 324-314 | 50.8 | 50.2 | 0.6 | -19.76 | -3.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 529-544 | 49.3 | 49.8 | -0.5 | -61.78 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 86-77 | 52.8 | 50.7 | 2.0 | -0.82 | -0.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 48-33 | 59.3 | 50.3 | 9.0 | +9.76 | 12.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 96-83 | 53.6 | 50.4 | 3.3 | +2.43 | 1.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 335-354 | 48.6 | 49.8 | -1.2 | -48.33 | -7.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 343-354 | 49.2 | 49.8 | -0.6 | -41.03 | -5.9 |  |  | DROP: below break-even |
| money_level+pin_move | total | 182-165 | 52.4 | 50.1 | 2.3 | +0.27 | 0.1 |  |  | no edge shown yet |
| money_level+pin_value | total | 153-131 | 53.9 | 50.5 | 3.3 | +5.79 | 2.0 |  |  | no edge shown yet |
| pin_move+pin_value | total | 135-128 | 51.3 | 50.0 | 1.4 | -6.29 | -2.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 189-223 | 45.9 | 49.4 | -3.5 | -48.93 | -11.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 222-225 | 49.7 | 49.7 | -0.1 | -22.47 | -5.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 120-140 | 46.2 | 49.3 | -3.1 | -29.79 | -11.5 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 179-163 | 52.3 | 49.4 | 2.9 | +0.93 | 0.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 251-241 | 51.0 | 50.2 | 0.8 | -13.02 | -2.6 |  |  | no edge shown yet |
| follow_move+pin_value | total | 119-111 | 51.7 | 50.0 | 1.8 | -3.7 | -1.6 |  |  | no edge shown yet |
| money_moving+pin_value | total | 129-127 | 50.4 | 50.0 | 0.4 | -10.84 | -4.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 130-129 | 50.2 | 50.0 | 0.2 | -11.89 | -4.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 77-71 | 52.0 | 50.3 | 1.7 | -2.41 | -1.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 79-71 | 52.7 | 50.3 | 2.4 | -0.62 | -0.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 64-47 | 57.7 | 50.4 | 7.3 | +9.94 | 9.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 26-16 | 61.9 | 49.9 | 12.0 | +7.06 | 16.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 20-15 | 57.1 | 49.6 | 7.6 | +3.04 | 8.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 55-67 | 45.1 | 49.2 | -4.1 | -16.41 | -13.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 179-160 | 52.8 | 49.4 | 3.4 | +3.93 | 1.2 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 114-136 | 45.6 | 49.3 | -3.7 | -31.24 | -12.5 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 78-69 | 53.1 | 49.5 | 3.5 | +2.23 | 1.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 100-92 | 52.1 | 49.3 | 2.8 | -0.44 | -0.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 223-227 | 49.6 | 49.7 | -0.2 | -23.51 | -5.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 252-262 | 49.0 | 49.8 | -0.7 | -31.69 | -6.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 42-51 | 45.2 | 49.4 | -4.2 | -12.59 | -13.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 15-11 | 57.7 | 49.9 | 7.8 | +2.42 | 9.3 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | total | 26-13 | 66.7 | 49.9 | 16.7 | +10.21 | 26.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 110-96 | 53.4 | 49.3 | 4.1 | +5.08 | 2.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 202-182 | 52.6 | 49.4 | 3.2 | +3.17 | 0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 48-35 | 57.8 | 49.4 | 8.5 | +9.09 | 10.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 79-60 | 56.8 | 49.6 | 7.2 | +12.12 | 8.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 122-104 | 54.0 | 49.3 | 4.6 | +7.79 | 3.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 196-177 | 52.5 | 49.4 | 3.1 | +2.67 | 0.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 125-108 | 53.6 | 49.3 | 4.3 | +6.53 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 118-98 | 54.6 | 49.4 | 5.2 | +10.24 | 4.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 43-36 | 54.4 | 49.4 | 5.0 | +2.97 | 3.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 110-96 | 53.4 | 49.3 | 4.1 | +5.08 | 2.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 125-108 | 53.6 | 49.3 | 4.3 | +6.53 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 46-38 | 54.8 | 49.5 | 5.2 | +3.67 | 4.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 202-182 | 52.6 | 49.4 | 3.2 | +3.17 | 0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 71-55 | 56.3 | 49.2 | 7.1 | +10.18 | 8.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 114-87 | 56.7 | 49.3 | 7.4 | +17.5 | 8.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 55-40 | 57.9 | 49.5 | 8.4 | +9.71 | 10.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 89-108 | 45.2 | 49.4 | -4.2 | -26.12 | -13.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 51-59 | 46.4 | 49.3 | -2.9 | -12.21 | -11.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 96-112 | 46.2 | 49.2 | -3.1 | -23.7 | -11.4 |  |  | DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 233-342 | 40.5 | -1.4 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 109-136 | 44.5 | 2.2 | -5.0 |  |
| rlm_quiet | close | <1k bets | 59-85 | 41.0 | -1.1 | -11.2 |  |
| rlm_quiet | close | pin $1-2k | 119-179 | 39.9 | -3.5 | -10.9 |  |
| rlm_quiet | close | pin $2k+ | 121-143 | 45.8 | 7.5 | 4.2 |  |
| rlm_quiet | close | pin limit <$1k | 69-71 | 49.3 | 0.1 | -5.3 |  |
| pin_move | close | 1-3k bets | 532-511 | 51.0 | 1.7 | 0.2 |  |
| pin_move | close | 3k+ bets | 214-235 | 47.7 | -2.4 | -9.0 |  |
| pin_move | close | <1k bets | 130-120 | 52.0 | 2.0 | 2.4 |  |
| pin_move | close | pin $1-2k | 404-397 | 50.4 | 0.7 | 0.0 |  |
| pin_move | close | pin $2k+ | 325-334 | 49.3 | -0.3 | -5.5 |  |
| pin_move | close | pin limit <$1k | 147-138 | 51.6 | 2.0 | 0.2 |  |
| money_delta | close | 1-3k bets | 299-388 | 43.5 | -0.7 | -8.5 |  |
| money_delta | close | 3k+ bets | 132-163 | 44.7 | 1.1 | -2.0 |  |
| money_delta | close | <1k bets | 61-104 | 37.0 | -5.6 | -20.8 |  |
| money_delta | close | pin $1-2k | 181-196 | 48.0 | 2.4 | -0.6 |  |
| money_delta | close | pin $2k+ | 129-177 | 42.2 | 1.2 | -10.0 |  |
| money_delta | close | pin limit <$1k | 72-81 | 47.1 | -2.0 | -6.9 |  |
| pin_rlm | close | 1-3k bets | 136-169 | 44.6 | 2.9 | 5.0 |  |
| pin_rlm | close | 3k+ bets | 57-76 | 42.9 | 0.6 | -9.6 |  |
| pin_rlm | close | <1k bets | 37-39 | 48.7 | 7.1 | 13.8 |  |
| pin_rlm | close | pin $1-2k | 105-119 | 46.9 | 3.5 | 8.8 |  |
| pin_rlm | close | pin $2k+ | 68-116 | 37.0 | 1.0 | -10.2 |  |
| pin_rlm | close | pin limit <$1k | 57-49 | 53.8 | 5.2 | 11.4 |  |
| follow_move | close | 1-3k bets | 860-832 | 50.8 | 0.5 | -5.7 |  |
| follow_move | close | 3k+ bets | 335-317 | 51.4 | 0.8 | -4.8 |  |
| follow_move | close | <1k bets | 227-210 | 51.9 | 0.8 | -7.7 |  |
| follow_move | close | pin $1-2k | 445-490 | 47.6 | -2.4 | -9.3 |  |
| follow_move | close | pin $2k+ | 397-354 | 52.9 | 2.2 | -2.5 |  |
| follow_move | close | pin limit <$1k | 180-172 | 51.1 | 1.4 | -2.5 |  |
| rlm_ratio | close | 1-3k bets | 207-279 | 42.6 | -0.5 | -7.3 |  |
| rlm_ratio | close | 3k+ bets | 83-90 | 48.0 | 4.6 | 1.2 |  |
| rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.5 | 3.2 |  |
| rlm_ratio | close | pin $1-2k | 129-139 | 48.1 | 3.4 | 4.0 |  |
| rlm_ratio | close | pin $2k+ | 66-102 | 39.3 | 2.0 | -13.2 |  |
| rlm_ratio | close | pin limit <$1k | 69-62 | 52.7 | 3.8 | 1.5 |  |
| money_level | close | 1-3k bets | 1108-802 | 58.0 | 2.7 | -2.0 |  |
| money_level | close | 3k+ bets | 411-357 | 53.5 | -1.4 | -7.1 |  |
| money_level | close | <1k bets | 285-200 | 58.8 | 2.9 | -5.1 |  |
| money_level | close | pin $1-2k | 544-482 | 53.0 | -0.8 | -6.2 |  |
| money_level | close | pin $2k+ | 485-387 | 55.6 | -1.4 | -7.9 |  |
| money_level | close | pin limit <$1k | 209-189 | 52.5 | 2.0 | -0.3 |  |
| sharp_gap | close | 1-3k bets | 839-988 | 45.9 | -1.6 | -8.9 |  |
| sharp_gap | close | 3k+ bets | 351-393 | 47.2 | -0.4 | -3.7 |  |
| sharp_gap | close | <1k bets | 225-236 | 48.8 | 1.1 | -7.4 |  |
| sharp_gap | close | pin $1-2k | 467-520 | 47.3 | -0.9 | -5.6 |  |
| sharp_gap | close | pin $2k+ | 386-452 | 46.1 | -0.4 | -6.3 |  |
| sharp_gap | close | pin limit <$1k | 183-199 | 47.9 | -1.5 | -5.9 |  |
| money_moving | close | 1-3k bets | 853-981 | 46.5 | -1.3 | -8.5 |  |
| money_moving | close | 3k+ bets | 354-392 | 47.5 | -0.5 | -4.1 |  |
| money_moving | close | <1k bets | 222-235 | 48.6 | 1.1 | -6.7 |  |
| money_moving | close | pin $1-2k | 467-522 | 47.2 | -1.2 | -5.8 |  |
| money_moving | close | pin $2k+ | 392-446 | 46.8 | 0.2 | -5.5 |  |
| money_moving | close | pin limit <$1k | 183-205 | 47.2 | -2.3 | -7.4 |  |
| pin_value | close | 1-3k bets | 385-366 | 51.3 | 2.7 | 2.9 |  |
| pin_value | close | 3k+ bets | 128-155 | 45.2 | -3.7 | -12.5 |  |
| pin_value | close | <1k bets | 96-85 | 53.0 | 5.1 | 5.7 |  |
| pin_value | close | pin $1-2k | 280-304 | 47.9 | -0.8 | -4.9 |  |
| pin_value | close | pin $2k+ | 179-191 | 48.4 | 1.1 | -0.6 |  |
| pin_value | close | pin limit <$1k | 152-112 | 57.6 | 7.5 | 11.0 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.3 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.3 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 334-364 | 47.9 | -1.9 | -7.4 |  |
| consensus_gap | close | 3k+ bets | 135-149 | 47.5 | -3.4 | -2.7 |  |
| consensus_gap | close | <1k bets | 82-106 | 43.6 | -3.7 | -19.4 |  |
| consensus_gap | close | pin $1-2k | 169-170 | 49.9 | -0.6 | -0.4 |  |
| consensus_gap | close | pin $2k+ | 170-157 | 52.0 | -0.6 | -0.0 |  |
| consensus_gap | close | pin limit <$1k | 66-59 | 52.8 | 2.6 | 2.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 128-109 | 54.0 | 2.7 | 0.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 222-140 | 61.3 | 2.6 | 2.3 |  |
| consensus_gap+money_moving | close | 1-3k bets | 142-193 | 42.4 | -4.3 | -8.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 91-71 | 56.2 | 5.4 | 15.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 131-134 | 49.4 | 2.4 | 1.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 140-198 | 41.4 | -4.8 | -10.1 |  |
| follow_move+money_level | close | 1-3k bets | 519-373 | 58.2 | 2.6 | -3.1 |  |
| follow_move+money_moving | close | 1-3k bets | 471-525 | 47.3 | -1.1 | -8.0 |  |
| follow_move+pin_move | close | 1-3k bets | 376-387 | 49.3 | -0.0 | -4.9 |  |
| follow_move+pin_value | close | 1-3k bets | 131-117 | 52.8 | 3.6 | 3.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 472-526 | 47.3 | -0.9 | -7.5 |  |
| money_level+money_moving | close | 1-3k bets | 603-526 | 53.4 | 1.2 | -3.2 |  |
| money_level+pin_move | close | 1-3k bets | 301-242 | 55.4 | 2.7 | 0.9 |  |
| money_level+pin_value | close | 1-3k bets | 195-160 | 54.9 | 5.1 | 2.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 584-520 | 52.9 | 1.0 | -3.5 |  |
| money_moving+pin_move | close | 1-3k bets | 307-315 | 49.4 | 1.1 | -1.0 |  |
| money_moving+pin_value | close | 1-3k bets | 168-183 | 47.9 | -0.1 | -4.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 811-946 | 46.2 | -1.4 | -8.2 |  |
| pin_move+pin_value | close | 1-3k bets | 168-154 | 52.2 | 2.5 | 1.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 311-321 | 49.2 | 1.1 | -1.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 169-189 | 47.2 | -0.7 | -5.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 233-342 | 40.5 | -1.4 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 118-209 | 36.1 | -5.0 | -14.7 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-71 | 33.0 | -5.6 | -16.8 |  |
| follow_move+money_delta | close | 1-3k bets | 155-198 | 43.9 | -1.0 | -11.3 |  |
| money_delta+money_level | close | 1-3k bets | 103-96 | 51.8 | 4.4 | 5.8 |  |
| money_delta+money_moving | close | 1-3k bets | 220-311 | 41.4 | -1.2 | -10.2 |  |
| money_delta+pin_value | close | 1-3k bets | 61-58 | 51.3 | 3.7 | 1.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 219-308 | 41.6 | -1.1 | -9.9 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 110-127 | 46.4 | 0.8 | -3.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 25-32 | 43.9 | 4.4 | 20.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 54-43 | 55.7 | 8.7 | 8.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 126-140 | 47.4 | 4.1 | 5.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 38-36 | 51.4 | 4.6 | 17.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 136-169 | 44.6 | 2.9 | 5.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 77-95 | 44.8 | 3.2 | 1.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 131-161 | 44.9 | 3.1 | 6.2 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 31-39 | 44.3 | 3.4 | 8.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 207-279 | 42.6 | -0.5 | -7.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 110-148 | 42.6 | -0.4 | -12.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 87-81 | 51.8 | 3.9 | 0.2 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 200-268 | 42.7 | -0.5 | -6.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 112-123 | 47.7 | 3.8 | 1.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 37-32 | 53.6 | 5.6 | 3.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 207-279 | 42.6 | -0.5 | -7.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-44 | 33.3 | -3.8 | -9.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 105-136 | 43.6 | 1.2 | -6.7 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 112-205 | 35.3 | -5.7 | -15.7 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 111-148 | 42.9 | -0.5 | -6.3 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 49-93 | 34.5 | -4.7 | -18.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 105-136 | 43.6 | 1.2 | -6.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 95-179 | 34.7 | -5.0 | -14.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 68-118 | 36.6 | -5.3 | -22.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 30-36 | 45.5 | -1.4 | 2.9 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.9 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 54-47 | 53.5 | 1.3 | -1.6 |  |
| consensus_gap+money_moving | close | 3k+ bets | 57-87 | 39.6 | -8.1 | -2.4 |  |
| consensus_gap+pin_move | close | 3k+ bets | 44-38 | 53.7 | 1.3 | 1.6 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-12 | 40.0 | -3.2 | -4.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 50-53 | 48.5 | 0.9 | -2.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 8-12 | 40.0 | -1.8 | -4.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 57-88 | 39.3 | -8.0 | -1.3 |  |
| follow_move+money_moving | close | 3k+ bets | 177-191 | 48.1 | -0.3 | -6.8 |  |
| follow_move+pin_move | close | 3k+ bets | 168-174 | 49.1 | -1.0 | -6.0 |  |
| follow_move+pin_rlm | close | 3k+ bets | 52-57 | 47.7 | 4.5 | 1.7 |  |
| follow_move+pin_value | close | 3k+ bets | 55-57 | 49.1 | -0.6 | -7.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 83-90 | 48.0 | 4.6 | 1.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 176-190 | 48.1 | 0.2 | -5.4 |  |
| money_moving+pin_move | close | 3k+ bets | 115-146 | 44.1 | -4.3 | -13.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 56-73 | 43.4 | 1.2 | -8.3 |  |
| money_moving+pin_value | close | 3k+ bets | 68-87 | 43.9 | -4.6 | -13.0 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 80-87 | 47.9 | 4.5 | 0.9 |  |
| money_moving+sharp_gap | close | 3k+ bets | 342-380 | 47.4 | -0.3 | -3.5 |  |
| pin_move+pin_rlm | close | 3k+ bets | 54-65 | 45.4 | 1.5 | -4.6 |  |
| pin_move+pin_value | close | 3k+ bets | 61-72 | 45.9 | -3.7 | -13.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 54-57 | 48.6 | 3.9 | 2.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 113-147 | 43.5 | -4.6 | -14.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 15-21 | 41.7 | -6.6 | -20.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 52-57 | 47.7 | 4.5 | 1.7 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 57-76 | 42.9 | 0.6 | -9.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 16-15 | 51.6 | 1.5 | -2.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 68-88 | 43.6 | -5.0 | -13.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 83-90 | 48.0 | 4.6 | 1.2 |  |
| follow_move+money_delta | close | 3k+ bets | 65-79 | 45.1 | 1.0 | -6.9 |  |
| money_level+money_moving | close | 3k+ bets | 221-214 | 50.8 | -1.4 | -6.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 215-211 | 50.5 | -1.4 | -5.6 |  |
| follow_move+money_level | close | 3k+ bets | 176-140 | 55.7 | -0.4 | -6.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 27-19 | 58.7 | 10.9 | 19.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 82-75 | 52.2 | -5.9 | -12.3 |  |
| money_level+pin_move | close | 3k+ bets | 97-107 | 47.5 | -7.0 | -15.2 |  |
| money_level+pin_value | close | 3k+ bets | 67-81 | 45.3 | -5.2 | -15.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 15-20 | 42.9 | 1.5 | -5.3 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 109-136 | 44.5 | 2.2 | -5.0 |  |
| money_delta+money_moving | close | 3k+ bets | 101-125 | 44.7 | 2.1 | 1.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 46-61 | 43.0 | 2.1 | -6.2 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 61-77 | 44.2 | 2.1 | -6.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 58-76 | 43.3 | 1.1 | -8.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-29 | 38.3 | -1.9 | 14.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 30-46 | 39.5 | -1.6 | -16.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 99-122 | 44.8 | 2.3 | 1.4 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 62-71 | 46.6 | 3.1 | -1.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 27-39 | 40.9 | 0.1 | -10.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 17-23 | 42.5 | -6.6 | -19.1 |  |
| money_delta+money_level | close | 3k+ bets | 42-34 | 55.3 | 8.5 | 12.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 17-14 | 54.8 | 8.5 | 16.9 |  |
| money_delta+pin_value | close | 3k+ bets | 30-28 | 51.7 | 4.3 | -2.2 |  |
| money_delta+pin_move | close | 3k+ bets | 53-66 | 44.5 | -1.2 | -10.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 35-41 | 46.1 | 3.3 | -4.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 45-42 | 51.7 | 8.9 | 9.0 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.3 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 149-120 | 55.4 | 2.9 | -5.2 |  |
| money_level+sharp_gap | close | <1k bets | 153-121 | 55.8 | 3.0 | -5.2 |  |
| money_moving+sharp_gap | close | <1k bets | 218-231 | 48.6 | 1.1 | -6.9 |  |
| consensus_gap+money_level | close | <1k bets | 51-36 | 58.6 | 0.3 | -12.0 |  |
| consensus_gap+money_moving | close | <1k bets | 33-51 | 39.3 | -5.7 | -22.2 |  |
| consensus_gap+pin_move | close | <1k bets | 12-17 | 41.4 | -9.3 | -14.5 |  |
| consensus_gap+pin_value | close | <1k bets | 27-27 | 50.0 | 5.1 | 11.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 34-53 | 39.1 | -5.8 | -23.3 |  |
| money_level+pin_move | close | <1k bets | 69-61 | 53.1 | -0.2 | -4.9 |  |
| money_level+pin_value | close | <1k bets | 42-38 | 52.5 | 2.7 | -1.7 |  |
| money_moving+pin_move | close | <1k bets | 71-70 | 50.4 | 2.9 | 5.9 |  |
| money_moving+pin_value | close | <1k bets | 37-34 | 52.1 | 5.4 | 11.9 |  |
| pin_move+pin_value | close | <1k bets | 45-38 | 54.2 | 5.2 | 6.8 |  |
| pin_move+sharp_gap | close | <1k bets | 71-71 | 50.0 | 2.3 | 2.9 |  |
| pin_value+sharp_gap | close | <1k bets | 37-33 | 52.9 | 5.9 | 13.5 |  |
| follow_move+money_delta | close | <1k bets | 32-44 | 42.1 | -1.4 | -13.2 |  |
| follow_move+money_moving | close | <1k bets | 112-108 | 50.9 | 2.8 | -1.7 |  |
| follow_move+pin_move | close | <1k bets | 89-81 | 52.4 | 2.1 | 3.0 |  |
| follow_move+sharp_gap | close | <1k bets | 113-108 | 51.1 | 2.5 | -3.0 |  |
| money_delta+money_moving | close | <1k bets | 44-78 | 36.1 | -4.1 | -19.4 |  |
| money_delta+pin_move | close | <1k bets | 18-31 | 36.7 | -7.4 | -23.6 |  |
| money_delta+sharp_gap | close | <1k bets | 44-78 | 36.1 | -4.1 | -19.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 59-85 | 41.0 | -1.1 | -11.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.5 | 3.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-25 | 40.5 | 0.0 | -11.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-33 | 43.1 | 1.6 | -9.1 |  |
| money_moving+rlm_quiet | close | <1k bets | 39-36 | 52.0 | 10.8 | 18.3 |  |
| money_moving+rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.5 | 3.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-31 | 50.0 | 9.7 | 14.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 38-36 | 51.4 | 9.7 | 13.9 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 53-57 | 48.2 | 5.5 | 3.2 |  |
| follow_move+money_level | close | <1k bets | 128-85 | 60.1 | 2.7 | -5.6 |  |
| consensus_gap+money_delta | close | <1k bets | 8-25 | 24.2 | -11.1 | -37.2 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.3 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 16-27 | 37.2 | -2.2 | -15.9 |  |
| money_moving+pin_rlm | close | <1k bets | 37-39 | 48.7 | 7.1 | 13.8 |  |
| pin_rlm+sharp_gap | close | <1k bets | 37-39 | 48.7 | 7.1 | 13.8 |  |
| money_delta+pin_value | close | <1k bets | 12-10 | 54.5 | 8.3 | 19.7 |  |
| consensus_gap+follow_move | close | <1k bets | 21-22 | 48.8 | -3.8 | -21.9 |  |
| follow_move+pin_rlm | close | <1k bets | 30-27 | 52.6 | 9.5 | 19.0 |  |
| follow_move+pin_value | close | <1k bets | 32-22 | 59.3 | 10.3 | 12.5 |  |
| pin_move+pin_rlm | close | <1k bets | 35-31 | 53.0 | 9.5 | 21.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 29-26 | 52.7 | 7.6 | 23.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 8.1 | 18.3 |  |
| pin_rlm+pin_value | close | <1k bets | 10-5 | 66.7 | 22.1 | 49.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 19-13 | 59.4 | 18.4 | 44.4 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 9.5 | 19.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 9-8 | 52.9 | 3.7 | 1.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 7-3 | 70.0 | 21.5 | 33.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -6.7 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-24 | 38.5 | -5.7 | -23.1 |  |
| money_level+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 0.4 | -10.3 |  |
| money_level+pin_rlm | close | <1k bets | 12-13 | 48.0 | 2.9 | -6.0 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-7 | 12.5 | -23.4 | -76.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 65-59 | 52.4 | 0.1 | -2.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 73-90 | 44.8 | -3.7 | -5.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 66-59 | 52.8 | 1.1 | 9.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 18-20 | 47.4 | 5.2 | 29.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 96-100 | 49.0 | 1.9 | -2.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 20-16 | 55.6 | 10.4 | 18.2 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 71-88 | 44.7 | -3.1 | -4.9 |  |
| follow_move+money_moving | close | pin $1-2k | 263-305 | 46.3 | -2.3 | -7.5 |  |
| follow_move+pin_move | close | pin $1-2k | 279-309 | 47.4 | -2.1 | -6.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 90-96 | 48.4 | 3.9 | 7.7 |  |
| follow_move+pin_value | close | pin $1-2k | 99-109 | 47.6 | -1.9 | -10.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 129-139 | 48.1 | 3.4 | 4.0 |  |
| follow_move+sharp_gap | close | pin $1-2k | 267-304 | 46.8 | -1.8 | -6.9 |  |
| money_moving+pin_move | close | pin $1-2k | 235-253 | 48.2 | -0.5 | -1.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 102-112 | 47.7 | 3.9 | 10.9 |  |
| money_moving+pin_value | close | pin $1-2k | 116-148 | 43.9 | -4.1 | -13.9 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 127-132 | 49.0 | 4.0 | 5.9 |  |
| money_moving+sharp_gap | close | pin $1-2k | 451-503 | 47.3 | -0.9 | -5.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 102-106 | 49.0 | 4.5 | 12.3 |  |
| pin_move+pin_value | close | pin $1-2k | 119-141 | 45.8 | -4.0 | -12.4 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 99-96 | 50.8 | 5.2 | 11.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 237-258 | 47.9 | -0.5 | -1.8 |  |
| pin_rlm+pin_value | close | pin $1-2k | 25-34 | 42.4 | -6.0 | -13.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 90-96 | 48.4 | 3.9 | 7.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 105-119 | 46.9 | 3.5 | 8.8 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 29-29 | 50.0 | 1.0 | -4.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 116-145 | 44.4 | -3.6 | -12.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 129-139 | 48.1 | 3.4 | 4.0 |  |
| follow_move+money_level | close | pin $1-2k | 264-244 | 52.0 | -1.9 | -8.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 57-46 | 55.3 | 7.7 | 7.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 314-312 | 50.2 | -1.2 | -7.1 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-16 | 38.5 | -3.6 | -10.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 119-179 | 39.9 | -3.5 | -10.9 |  |
| money_level+money_moving | close | pin $1-2k | 317-315 | 50.2 | -1.3 | -7.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 101-84 | 54.6 | -2.2 | -6.2 |  |
| money_level+pin_value | close | pin $1-2k | 135-133 | 50.4 | 0.5 | -6.2 |  |
| money_level+pin_move | close | pin $1-2k | 216-202 | 51.7 | -0.8 | -5.5 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 68-95 | 41.7 | -1.4 | -1.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 85-108 | 44.0 | -0.7 | 0.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 42-62 | 40.4 | -2.2 | 2.0 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 55-80 | 40.7 | -1.4 | -0.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 69-96 | 41.8 | -1.3 | -1.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 40-34 | 54.1 | 8.0 | 6.6 |  |
| follow_move+money_delta | close | pin $1-2k | 97-111 | 46.6 | 1.2 | -5.2 |  |
| money_delta+money_moving | close | pin $1-2k | 128-151 | 45.9 | 2.0 | -2.2 |  |
| money_delta+pin_move | close | pin $1-2k | 92-97 | 48.7 | 2.2 | 1.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 61-70 | 46.6 | 3.8 | 3.0 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 72-77 | 48.3 | 4.2 | 0.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 128-149 | 46.2 | 2.3 | -1.5 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.3 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 59-52 | 53.2 | 5.3 | 3.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 23-29 | 44.2 | 2.8 | 6.4 |  |
| money_delta+pin_value | close | pin $1-2k | 51-53 | 49.0 | 1.1 | -3.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 38-65 | 36.9 | -6.0 | -20.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 23-41 | 35.9 | -12.9 | -30.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 58-44 | 56.9 | 2.8 | -3.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 13-30 | 30.2 | -5.9 | -38.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 115-80 | 59.0 | -3.0 | -7.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 64-93 | 40.8 | -6.5 | -7.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 58-51 | 53.2 | 1.7 | 0.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 64-69 | 48.1 | 3.4 | 6.2 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-18 | 21.7 | -13.8 | -52.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 65-97 | 40.1 | -7.4 | -7.4 |  |
| follow_move+money_delta | close | pin $2k+ | 52-76 | 40.6 | 0.3 | -14.9 |  |
| follow_move+money_level | close | pin $2k+ | 215-146 | 59.6 | 0.7 | -4.6 |  |
| follow_move+money_moving | close | pin $2k+ | 186-201 | 48.1 | 0.9 | -7.9 |  |
| follow_move+pin_move | close | pin $2k+ | 253-238 | 51.5 | 1.7 | -2.7 |  |
| follow_move+pin_value | close | pin $2k+ | 61-48 | 56.0 | 7.5 | 14.3 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 66-102 | 39.3 | 2.0 | -13.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 183-202 | 47.5 | 0.5 | -8.4 |  |
| money_delta+money_level | close | pin $2k+ | 38-31 | 55.1 | 10.9 | 13.0 |  |
| money_delta+money_moving | close | pin $2k+ | 96-139 | 40.9 | 1.9 | -10.3 |  |
| money_delta+pin_move | close | pin $2k+ | 51-83 | 38.1 | -4.0 | -22.2 |  |
| money_delta+pin_value | close | pin $2k+ | 29-31 | 48.3 | 3.0 | -7.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-54 | 37.9 | 0.8 | -17.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 94-138 | 40.5 | 1.5 | -10.9 |  |
| money_level+money_moving | close | pin $2k+ | 260-243 | 51.7 | -0.8 | -6.1 |  |
| money_level+pin_move | close | pin $2k+ | 165-139 | 54.3 | -1.8 | -6.1 |  |
| money_level+pin_value | close | pin $2k+ | 89-90 | 49.7 | -0.1 | -7.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-22 | 46.3 | 1.0 | -4.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 256-246 | 51.0 | -1.5 | -6.8 |  |
| money_moving+pin_move | close | pin $2k+ | 164-186 | 46.9 | -0.1 | -7.6 |  |
| money_moving+pin_value | close | pin $2k+ | 93-105 | 47.0 | 0.3 | -0.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 66-100 | 39.8 | 2.5 | -12.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 381-441 | 46.4 | -0.1 | -5.7 |  |
| pin_move+pin_value | close | pin $2k+ | 86-75 | 53.4 | 4.5 | 2.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 51-70 | 42.1 | 3.5 | -6.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 163-189 | 46.3 | -0.6 | -8.2 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-9 | 52.6 | 6.6 | 2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 93-109 | 46.0 | -0.8 | -2.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 66-102 | 39.3 | 2.0 | -13.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 11-27 | 28.9 | -6.0 | -15.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-19 | 34.5 | 0.7 | -26.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 51-83 | 38.1 | 1.8 | -14.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 121-143 | 45.8 | 7.5 | 4.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 68-114 | 37.4 | 1.4 | -9.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 56-82 | 40.6 | 4.6 | -9.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 57-81 | 41.3 | 3.5 | -6.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 83-97 | 46.1 | 6.0 | 1.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 33-62 | 34.7 | 1.5 | -19.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 51-83 | 38.1 | 1.8 | -14.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 68-116 | 37.0 | 1.0 | -10.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 41-70 | 36.9 | 3.7 | -14.6 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 55-83 | 39.9 | 3.7 | -11.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 36-66 | 35.3 | -1.0 | -18.1 |  |
| money_level+pin_rlm | close | pin $2k+ | 18-17 | 51.4 | 7.5 | 7.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-18 | 43.8 | 1.6 | 14.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 33-48 | 40.7 | 3.4 | -13.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-11 | 54.2 | 11.0 | 44.9 |  |
| follow_move+money_delta | close | pin limit <$1k | 43-54 | 44.3 | -4.7 | -14.9 |  |
| money_level+money_moving | close | pin limit <$1k | 113-118 | 48.9 | -1.0 | -6.4 |  |
| money_level+sharp_gap | close | pin limit <$1k | 108-112 | 49.1 | -0.8 | -6.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 171-187 | 47.8 | -1.6 | -6.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 36-32 | 52.9 | 2.0 | -1.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 23-16 | 59.0 | 10.0 | 22.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 49-45 | 52.1 | 2.5 | 3.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 111-121 | 47.8 | -1.5 | -8.2 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 115-120 | 48.9 | -0.4 | -6.1 |  |
| money_level+pin_move | close | pin limit <$1k | 86-72 | 54.4 | 4.4 | 3.8 |  |
| money_level+pin_value | close | pin limit <$1k | 80-57 | 58.4 | 8.0 | 10.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 69-49 | 58.5 | 8.5 | 14.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 27-15 | 64.3 | 14.7 | 19.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 31-29 | 51.7 | 2.7 | 5.2 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 33-31 | 51.6 | 2.5 | 4.5 |  |
| follow_move+money_level | close | pin limit <$1k | 90-83 | 52.0 | 1.8 | -1.4 |  |
| follow_move+pin_move | close | pin limit <$1k | 101-98 | 50.8 | 1.3 | -2.8 |  |
| follow_move+pin_value | close | pin limit <$1k | 58-40 | 59.2 | 9.4 | 12.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 94-95 | 49.7 | 0.4 | -2.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 64-52 | 55.2 | 5.5 | 8.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 95-95 | 50.0 | 0.7 | -2.1 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 65-57 | 53.3 | 3.6 | 4.8 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 69-71 | 49.3 | 0.1 | -5.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 43-46 | 48.3 | -0.6 | -7.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 59-66 | 47.2 | -1.8 | -6.0 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 11-8 | 57.9 | 10.4 | 33.0 |  |
| money_delta+money_level | close | pin limit <$1k | 27-30 | 47.4 | -2.0 | -9.2 |  |
| money_delta+pin_value | close | pin limit <$1k | 23-12 | 65.7 | 16.6 | 37.4 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 58-64 | 47.5 | -1.4 | -5.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 38-44 | 46.3 | -2.4 | -5.9 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-4 | 66.7 | 20.2 | 63.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 31-27 | 53.4 | 5.2 | 10.1 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 54-47 | 53.5 | 4.9 | 11.3 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 56-49 | 53.3 | 4.5 | 6.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 24-10 | 70.6 | 21.7 | 47.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 57-49 | 53.8 | 5.2 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 19.0 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 20-15 | 57.1 | 7.7 | 9.3 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 16-22 | 42.1 | -6.2 | -19.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 34-40 | 45.9 | -3.0 | -11.6 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 46-41 | 52.9 | 4.0 | 1.6 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 69-62 | 52.7 | 3.8 | 1.5 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 35-36 | 49.3 | 0.6 | -5.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 37-45 | 45.1 | -3.7 | -13.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 64-59 | 52.0 | 3.2 | 0.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 46-41 | 52.9 | 4.0 | 1.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 20-21 | 48.8 | 0.4 | -6.2 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 46-41 | 52.9 | 4.0 | 1.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 36-36 | 50.0 | 1.3 | -4.0 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 69-62 | 52.7 | 3.8 | 1.5 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 7.5 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 28-23 | 54.9 | 6.0 | 6.4 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 21-12 | 63.6 | 14.2 | 21.9 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.9 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.9 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.3 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 57-67 | 46.0 | 9.6 | 22.7 | 0.67 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.1 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.3 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.2 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.2 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.7 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 51.1 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.8 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.3 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 729-651 | 52.8 | 2.2 | -3.2 | 0.2 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 61-61 | 50.0 | 0.3 | -5.6 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.9 | 46.1 | 0.63 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.9 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.7 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.4 | 59.7 | 0.33 |
| money_level | early | <1k bets | 229-157 | 59.3 | 0.2 | -6.6 | -0.31 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.4 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.6 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.9 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.1 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 187-168 | 52.7 | 3.4 | 4.4 | 0.28 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.9 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.4 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.7 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.3 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 138-118 | 53.9 | 3.5 | 2.4 | 0.23 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.8 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.4 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.6 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 59-62 | 48.8 | -0.4 | -7.8 | 0.15 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.2 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 54-42 | 56.2 | 6.4 | 6.5 | 0.1 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.6 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -10.8 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.6 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 358-399 | 47.3 | -2.6 | -9.8 | 0.41 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -1.9 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 26-38 | 40.6 | -9.5 | -17.9 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.7 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.3 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.9 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.8 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.3 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.6 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.1 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 17.0 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.3 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.8 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.1 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.3 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.6 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -2.8 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.8 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.7 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.1 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.5 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.4 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.5 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.4 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.8 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.3 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.3 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.7 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.9 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 55-57 | 49.1 | -4.4 | -6.9 | 1.03 |
| consensus_gap+money_level | early | <1k bets | 55-41 | 57.3 | -6.5 | -11.8 | -0.17 |
| consensus_gap+sharp_gap | early | <1k bets | 40-57 | 41.2 | -9.0 | -11.5 | 0.51 |
| follow_move+money_level | early | <1k bets | 110-53 | 67.5 | 7.5 | 0.2 | -0.02 |
| follow_move+sharp_gap | early | <1k bets | 95-55 | 63.3 | 13.8 | 25.0 | 0.54 |
| money_level+sharp_gap | early | <1k bets | 128-87 | 59.5 | 3.0 | -2.8 | -0.06 |
| follow_move+money_moving | early | <1k bets | 68-45 | 60.2 | 9.3 | 22.3 | 0.5 |
| money_level+money_moving | early | <1k bets | 80-52 | 60.6 | 2.9 | -2.3 | -0.11 |
| money_moving+sharp_gap | early | <1k bets | 83-71 | 53.9 | 5.4 | 10.6 | 0.4 |
| consensus_gap+money_moving | early | <1k bets | 22-26 | 45.8 | -4.4 | -7.9 | 0.69 |
| follow_move+pin_value | early | <1k bets | 18-16 | 52.9 | 3.3 | -0.3 | -0.1 |
| follow_move+rlm_quiet | early | <1k bets | 57-67 | 46.0 | 9.6 | 22.7 | 0.67 |
| money_moving+rlm_quiet | early | <1k bets | 21-21 | 50.0 | 12.7 | 55.2 | 0.88 |
| rlm_quiet+sharp_gap | early | <1k bets | 28-24 | 53.8 | 16.2 | 52.9 | 0.53 |
| follow_move+rlm_ratio | early | <1k bets | 36-30 | 54.5 | 15.9 | 46.1 | 0.63 |
| rlm_quiet+rlm_ratio | early | <1k bets | 25-18 | 58.1 | 21.0 | 71.6 | 0.43 |
| rlm_ratio+sharp_gap | early | <1k bets | 36-30 | 54.5 | 15.9 | 46.1 | 0.63 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.1 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.6 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 23-26 | 46.9 | -0.5 | -11.8 | 0.25 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -43.8 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 12.0 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 15.3 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.4 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -10.1 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 5-6 | 45.5 | 9.4 | 72.6 | 1.1 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.7 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.3 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.3 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.4 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.3 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.9 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.4 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.3 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 2.2 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 19-12 | 61.3 | 21.3 | 91.3 | 1.14 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 8.4 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.6 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.5 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.6 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.0 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.2 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.9 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.9 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.8 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -40.1 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -0.7 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.1 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 2.9 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.9 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.4 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -9.9 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -9.9 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.2 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.7 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.9 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.5 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.7 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.2 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -3.6 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.0 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.6 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.2 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.6 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.5 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.7 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -0.67 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.1 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.4 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.4 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.7 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.7 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.7 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.7 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.3 | -19.3 | 0.28 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.5 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 27-20 | 57.4 | 8.0 | 7.0 | 0.16 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.8 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.8 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.0 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.2 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 21-20 | 51.2 | 2.0 | -3.4 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.3 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.8 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 19-15 | 55.9 | 6.7 | 5.6 | -0.12 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.9 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.9 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 46.4 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.5 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.9 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.2 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.3 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.3 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.2 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.6 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.2 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.2 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.7 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 37.1 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.3 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.3 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.6 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.5 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.0 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.6 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -17.2 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.6 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.9 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.9 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.9 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 117-174 | 40.2 | -1.9 | -8.3 |  |
| rlm_quiet | close | 3k+ bets | 65-76 | 46.1 | 3.9 | -2.7 |  |
| rlm_quiet | close | <1k bets | 37-57 | 39.4 | -3.4 | -14.0 |  |
| rlm_quiet | close | pin $1-2k | 73-98 | 42.7 | -1.0 | -6.1 |  |
| rlm_quiet | close | pin $2k+ | 68-80 | 45.9 | 6.2 | 8.7 |  |
| rlm_quiet | close | pin limit <$1k | 33-35 | 48.5 | 1.0 | -6.4 |  |
| pin_move | close | 1-3k bets | 224-205 | 52.2 | 3.4 | 3.8 |  |
| pin_move | close | 3k+ bets | 93-109 | 46.0 | -4.7 | -13.5 |  |
| pin_move | close | <1k bets | 63-52 | 54.8 | 5.3 | 10.6 |  |
| pin_move | close | pin $1-2k | 172-168 | 50.6 | 1.5 | 1.9 |  |
| pin_move | close | pin $2k+ | 149-147 | 50.3 | 0.4 | -2.7 |  |
| pin_move | close | pin limit <$1k | 59-54 | 52.2 | 2.8 | -0.2 |  |
| money_delta | close | 1-3k bets | 100-137 | 42.2 | -0.4 | -12.8 |  |
| money_delta | close | 3k+ bets | 53-54 | 49.5 | 5.7 | 0.2 |  |
| money_delta | close | <1k bets | 23-42 | 35.4 | -7.9 | -17.5 |  |
| money_delta | close | pin $1-2k | 69-81 | 46.0 | 1.3 | -6.6 |  |
| money_delta | close | pin $2k+ | 47-65 | 42.0 | 1.8 | -10.5 |  |
| money_delta | close | pin limit <$1k | 22-27 | 44.9 | -2.3 | -13.9 |  |
| pin_rlm | close | 1-3k bets | 49-75 | 39.5 | -0.9 | -12.5 |  |
| pin_rlm | close | 3k+ bets | 25-30 | 45.5 | 3.4 | -8.5 |  |
| pin_rlm | close | <1k bets | 16-18 | 47.1 | 4.3 | 17.3 |  |
| pin_rlm | close | pin $1-2k | 44-53 | 45.4 | 2.8 | 6.0 |  |
| pin_rlm | close | pin $2k+ | 30-50 | 37.5 | 0.6 | -18.4 |  |
| pin_rlm | close | pin limit <$1k | 16-20 | 44.4 | -2.9 | -14.8 |  |
| follow_move | close | 1-3k bets | 314-354 | 47.0 | -1.8 | -7.8 |  |
| follow_move | close | 3k+ bets | 145-140 | 50.9 | 1.9 | -4.3 |  |
| follow_move | close | <1k bets | 107-102 | 51.2 | 1.9 | -3.9 |  |
| follow_move | close | pin $1-2k | 188-207 | 47.6 | -1.2 | -6.8 |  |
| follow_move | close | pin $2k+ | 177-171 | 50.9 | 1.4 | -1.1 |  |
| follow_move | close | pin limit <$1k | 74-68 | 52.1 | 2.8 | -0.7 |  |
| rlm_ratio | close | 1-3k bets | 81-124 | 39.5 | -1.7 | -12.3 |  |
| rlm_ratio | close | 3k+ bets | 35-46 | 43.2 | 1.2 | -10.8 |  |
| rlm_ratio | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| rlm_ratio | close | pin $1-2k | 59-66 | 47.2 | 4.3 | 5.7 |  |
| rlm_ratio | close | pin $2k+ | 28-49 | 36.4 | -0.1 | -19.8 |  |
| rlm_ratio | close | pin limit <$1k | 25-28 | 47.2 | -0.3 | -9.5 |  |
| money_level | close | 1-3k bets | 415-310 | 57.2 | 2.0 | -2.2 |  |
| money_level | close | 3k+ bets | 167-164 | 50.5 | -4.3 | -12.4 |  |
| money_level | close | <1k bets | 140-82 | 63.1 | 7.3 | 2.5 |  |
| money_level | close | pin $1-2k | 226-205 | 52.4 | -1.5 | -8.2 |  |
| money_level | close | pin $2k+ | 206-171 | 54.6 | -1.8 | -9.1 |  |
| money_level | close | pin limit <$1k | 84-69 | 54.9 | 3.1 | 3.9 |  |
| sharp_gap | close | 1-3k bets | 318-369 | 46.3 | -1.5 | -9.9 |  |
| sharp_gap | close | 3k+ bets | 141-175 | 44.6 | -3.1 | -13.2 |  |
| sharp_gap | close | <1k bets | 111-99 | 52.9 | 5.2 | 1.2 |  |
| sharp_gap | close | pin $1-2k | 192-216 | 47.1 | -0.4 | -6.2 |  |
| sharp_gap | close | pin $2k+ | 163-197 | 45.3 | -1.5 | -11.1 |  |
| sharp_gap | close | pin limit <$1k | 68-77 | 46.9 | -2.5 | -10.4 |  |
| money_moving | close | 1-3k bets | 328-364 | 47.4 | -0.6 | -8.0 |  |
| money_moving | close | 3k+ bets | 145-172 | 45.7 | -2.5 | -12.2 |  |
| money_moving | close | <1k bets | 110-98 | 52.9 | 5.4 | 1.5 |  |
| money_moving | close | pin $1-2k | 196-213 | 47.9 | 0.2 | -5.0 |  |
| money_moving | close | pin $2k+ | 168-193 | 46.5 | -0.3 | -9.2 |  |
| money_moving | close | pin limit <$1k | 72-78 | 48.0 | -1.4 | -8.3 |  |
| pin_value | close | 1-3k bets | 165-136 | 54.8 | 5.0 | 6.6 |  |
| pin_value | close | 3k+ bets | 47-69 | 40.5 | -9.4 | -23.4 |  |
| pin_value | close | <1k bets | 42-41 | 50.6 | 2.2 | 0.0 |  |
| pin_value | close | pin $1-2k | 117-120 | 49.4 | -0.1 | -5.0 |  |
| pin_value | close | pin $2k+ | 80-78 | 50.6 | 1.6 | 1.2 |  |
| pin_value | close | pin limit <$1k | 59-49 | 54.6 | 4.1 | 3.9 |  |
| consensus_gap | close | 1-3k bets | 125-90 | 58.1 | 5.1 | 3.7 |  |
| consensus_gap | close | 3k+ bets | 54-54 | 50.0 | -5.7 | -15.3 |  |
| consensus_gap | close | <1k bets | 42-28 | 60.0 | 7.7 | -0.3 |  |
| consensus_gap | close | pin $1-2k | 61-51 | 54.5 | 1.6 | 1.1 |  |
| consensus_gap | close | pin $2k+ | 87-52 | 62.6 | 5.8 | 8.8 |  |
| consensus_gap | close | pin limit <$1k | 16-16 | 50.0 | 0.8 | -4.8 |  |
| follow_move+pin_move | close | 1-3k bets | 153-163 | 48.4 | -0.0 | -4.4 |  |
| money_delta+money_moving | close | 1-3k bets | 81-110 | 42.4 | 1.0 | -10.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 81-109 | 42.6 | 1.2 | -10.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 312-355 | 46.8 | -1.0 | -8.7 |  |
| consensus_gap+money_level | close | 1-3k bets | 82-46 | 64.1 | 5.0 | 2.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 117-174 | 40.2 | -1.9 | -8.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 59-80 | 42.4 | -0.4 | -5.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 40-29 | 58.0 | 7.5 | 6.2 |  |
| follow_move+money_level | close | 1-3k bets | 149-121 | 55.2 | 0.1 | -3.9 |  |
| money_level+money_moving | close | 1-3k bets | 225-194 | 53.7 | 1.4 | -3.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 217-194 | 52.8 | 0.6 | -4.4 |  |
| consensus_gap+money_moving | close | 1-3k bets | 45-44 | 50.6 | 0.4 | -5.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 38-18 | 67.9 | 17.8 | 38.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 45-34 | 57.0 | 7.6 | 6.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 45-46 | 49.5 | -0.4 | -7.8 |  |
| follow_move+money_moving | close | 1-3k bets | 169-208 | 44.8 | -2.5 | -10.1 |  |
| follow_move+pin_value | close | 1-3k bets | 57-41 | 58.2 | 7.6 | 19.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 169-211 | 44.5 | -2.8 | -11.0 |  |
| money_level+pin_move | close | 1-3k bets | 108-69 | 61.0 | 7.7 | 10.5 |  |
| money_level+pin_value | close | 1-3k bets | 84-61 | 57.9 | 7.2 | 7.5 |  |
| money_moving+pin_move | close | 1-3k bets | 115-108 | 51.6 | 4.3 | 2.7 |  |
| money_moving+pin_value | close | 1-3k bets | 68-62 | 52.3 | 3.2 | -1.6 |  |
| pin_move+pin_value | close | 1-3k bets | 69-57 | 54.8 | 3.9 | 3.2 |  |
| pin_move+sharp_gap | close | 1-3k bets | 112-114 | 49.6 | 2.5 | -1.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 67-65 | 50.8 | 1.5 | -4.5 |  |
| follow_move+money_delta | close | 1-3k bets | 60-89 | 40.3 | -2.1 | -16.7 |  |
| money_delta+pin_move | close | 1-3k bets | 40-47 | 46.0 | 3.8 | -9.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 37-65 | 36.3 | -4.4 | -22.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 81-124 | 39.5 | -1.7 | -12.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 57-102 | 35.8 | -4.6 | -15.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 80-118 | 40.4 | -0.9 | -10.2 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 45-91 | 33.1 | -6.3 | -19.5 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 56-105 | 34.8 | -5.8 | -18.5 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 81-124 | 39.5 | -1.7 | -12.3 |  |
| money_delta+money_level | close | 1-3k bets | 29-24 | 54.7 | 9.1 | 8.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-14 | 41.7 | 2.7 | -12.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 12-9 | 57.1 | 16.4 | 18.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 44-71 | 38.3 | -1.9 | -18.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 8-5 | 61.5 | 18.9 | 35.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 15-14 | 51.7 | 7.5 | 2.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 49-70 | 41.2 | 0.5 | -8.8 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 49-75 | 39.5 | -0.9 | -12.5 |  |
| money_level+rlm_ratio | close | 1-3k bets | 28-25 | 52.8 | 7.4 | 2.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 10-7 | 58.8 | 19.5 | 17.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 43-64 | 40.2 | 0.0 | -10.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 28-41 | 40.6 | 1.4 | -18.5 |  |
| pin_move+pin_rlm | close | 1-3k bets | 47-62 | 43.1 | 1.8 | -4.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 45-55 | 45.0 | 3.6 | -0.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 25-51 | 32.9 | -6.0 | -19.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 43-64 | 40.2 | 0.0 | -10.1 |  |
| money_delta+pin_value | close | 1-3k bets | 17-13 | 56.7 | 10.3 | 8.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 16-16 | 50.0 | 2.4 | 27.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 12-10 | 54.5 | 6.6 | 5.0 |  |
| pin_rlm+pin_value | close | 1-3k bets | 9-12 | 42.9 | -4.9 | -16.4 |  |
| money_level+money_moving | close | 3k+ bets | 79-93 | 45.9 | -6.5 | -15.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 74-93 | 44.3 | -7.7 | -16.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 140-170 | 45.2 | -2.7 | -12.4 |  |
| follow_move+money_delta | close | 3k+ bets | 27-32 | 45.8 | 2.9 | -6.6 |  |
| follow_move+money_level | close | 3k+ bets | 57-50 | 53.3 | -2.9 | -13.3 |  |
| follow_move+money_moving | close | 3k+ bets | 76-85 | 47.2 | -0.4 | -10.2 |  |
| follow_move+pin_move | close | 3k+ bets | 76-84 | 47.5 | -2.7 | -10.8 |  |
| follow_move+pin_rlm | close | 3k+ bets | 22-26 | 45.8 | 4.4 | -6.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 35-46 | 43.2 | 1.2 | -10.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 73-85 | 46.2 | -0.8 | -9.8 |  |
| money_delta+money_level | close | 3k+ bets | 11-12 | 47.8 | -0.5 | -1.6 |  |
| money_delta+money_moving | close | 3k+ bets | 41-42 | 49.4 | 6.4 | 0.4 |  |
| money_delta+pin_move | close | 3k+ bets | 18-24 | 42.9 | -3.3 | -17.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 14-14 | 50.0 | 5.9 | -2.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 17-18 | 48.6 | 7.7 | 0.4 |  |
| money_delta+sharp_gap | close | 3k+ bets | 41-42 | 49.4 | 6.4 | 0.4 |  |
| money_level+pin_move | close | 3k+ bets | 31-46 | 40.3 | -16.3 | -32.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 2-5 | 28.6 | -21.5 | -43.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-7 | 36.4 | -12.6 | -29.5 |  |
| money_moving+pin_move | close | 3k+ bets | 44-63 | 41.1 | -7.9 | -21.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 25-28 | 47.2 | 5.0 | -5.0 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 34-45 | 43.0 | 1.0 | -12.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 23-25 | 47.9 | 4.2 | -5.1 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 21-25 | 45.7 | 2.5 | -9.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 42-64 | 39.6 | -9.0 | -23.3 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 22-26 | 45.8 | 4.4 | -6.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 25-30 | 45.5 | 3.4 | -8.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 35-46 | 43.2 | 1.2 | -10.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 38-31 | 55.1 | -4.8 | -11.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 24-35 | 40.7 | -11.5 | -26.8 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 23-36 | 39.0 | -12.5 | -28.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 65-76 | 46.1 | 3.9 | -2.7 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 36-41 | 46.8 | 3.3 | -3.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 20-22 | 47.6 | 7.2 | -0.6 |  |
| money_level+pin_value | close | 3k+ bets | 22-38 | 36.7 | -14.7 | -31.0 |  |
| money_moving+pin_value | close | 3k+ bets | 28-38 | 42.4 | -7.5 | -20.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 28-40 | 41.2 | -9.0 | -22.4 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-20 | 54.5 | 0.1 | -8.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 15-20 | 42.9 | -6.9 | -18.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 37-45 | 45.1 | 2.7 | -8.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 38-45 | 45.8 | 3.5 | -6.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | 1.9 | -14.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 27-37 | 42.2 | 1.4 | -11.9 |  |
| pin_move+pin_value | close | 3k+ bets | 28-32 | 46.7 | -3.7 | -11.8 |  |
| follow_move+pin_value | close | 3k+ bets | 22-24 | 47.8 | -1.8 | -9.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-6 | 50.0 | 6.5 | 2.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 22-19 | 53.7 | -0.4 | -5.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 8-8 | 50.0 | 5.5 | -5.2 |  |
| money_delta+pin_value | close | 3k+ bets | 12-9 | 57.1 | 6.9 | 8.4 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 10-11 | 47.6 | -1.0 | -9.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-6 | 45.5 | -0.3 | -13.5 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 4-6 | 40.0 | -2.3 | -23.6 |  |
| pin_rlm+pin_value | close | 3k+ bets | 9-6 | 60.0 | 9.6 | 13.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 7-5 | 58.3 | 9.4 | 10.8 |  |
| consensus_gap+money_level | close | <1k bets | 33-9 | 78.6 | 18.7 | 17.3 |  |
| consensus_gap+money_moving | close | <1k bets | 16-11 | 59.3 | 9.0 | 4.6 |  |
| consensus_gap+pin_value | close | <1k bets | 13-13 | 50.0 | 3.0 | 7.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-12 | 58.6 | 8.3 | 2.2 |  |
| follow_move+pin_move | close | <1k bets | 47-39 | 54.7 | 5.0 | 12.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 37-57 | 39.4 | -3.4 | -14.0 |  |
| money_level+money_moving | close | <1k bets | 73-43 | 62.9 | 10.2 | 7.0 |  |
| money_level+pin_value | close | <1k bets | 24-21 | 53.3 | 4.1 | 0.2 |  |
| money_level+sharp_gap | close | <1k bets | 74-44 | 62.7 | 9.7 | 6.3 |  |
| money_moving+pin_value | close | <1k bets | 20-18 | 52.6 | 5.6 | 9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 108-96 | 52.9 | 5.6 | 2.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 19-16 | 54.3 | 8.5 | 31.4 |  |
| pin_value+sharp_gap | close | <1k bets | 20-18 | 52.6 | 5.6 | 9.3 |  |
| follow_move+money_moving | close | <1k bets | 58-45 | 56.3 | 9.4 | 12.1 |  |
| follow_move+sharp_gap | close | <1k bets | 57-45 | 55.9 | 8.8 | 12.3 |  |
| money_level+pin_move | close | <1k bets | 35-26 | 57.4 | 4.9 | 4.8 |  |
| money_moving+rlm_quiet | close | <1k bets | 25-24 | 51.0 | 9.7 | 17.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 25-23 | 52.1 | 10.5 | 19.7 |  |
| follow_move+money_delta | close | <1k bets | 14-24 | 36.8 | -7.9 | -23.1 |  |
| follow_move+pin_rlm | close | <1k bets | 14-16 | 46.7 | 3.3 | 20.5 |  |
| follow_move+pin_value | close | <1k bets | 14-10 | 58.3 | 9.6 | 11.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| money_delta+money_moving | close | <1k bets | 17-32 | 34.7 | -5.7 | -14.0 |  |
| money_delta+pin_move | close | <1k bets | 5-14 | 26.3 | -18.5 | -36.4 |  |
| money_delta+pin_rlm | close | <1k bets | 4-13 | 23.5 | -17.3 | -39.9 |  |
| money_delta+pin_value | close | <1k bets | 6-2 | 75.0 | 29.4 | 88.1 |  |
| money_delta+rlm_quiet | close | <1k bets | 9-15 | 37.5 | -4.2 | -17.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 9-18 | 33.3 | -8.0 | -26.8 |  |
| money_delta+sharp_gap | close | <1k bets | 17-32 | 34.7 | -5.7 | -14.0 |  |
| money_moving+pin_move | close | <1k bets | 35-29 | 54.7 | 7.7 | 18.0 |  |
| money_moving+pin_rlm | close | <1k bets | 16-18 | 47.1 | 4.3 | 17.3 |  |
| money_moving+rlm_ratio | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| pin_move+pin_rlm | close | <1k bets | 16-15 | 51.6 | 7.7 | 28.7 |  |
| pin_move+pin_value | close | <1k bets | 20-18 | 52.6 | 3.3 | -0.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 14-14 | 50.0 | 5.8 | 29.1 |  |
| pin_move+sharp_gap | close | <1k bets | 35-29 | 54.7 | 7.7 | 18.0 |  |
| pin_rlm+pin_value | close | <1k bets | 5-2 | 71.4 | 24.6 | 36.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 12-8 | 60.0 | 19.2 | 61.6 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 14-16 | 46.7 | 3.3 | 20.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 16-18 | 47.1 | 4.3 | 17.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 6-4 | 60.0 | 11.8 | 15.3 |  |
| pin_value+rlm_ratio | close | <1k bets | 3-2 | 60.0 | 12.7 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 21-21 | 50.0 | 9.3 | 18.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| consensus_gap+follow_move | close | <1k bets | 12-2 | 85.7 | 28.3 | 39.2 |  |
| consensus_gap+pin_move | close | <1k bets | 6-4 | 60.0 | 8.7 | 8.3 |  |
| follow_move+money_level | close | <1k bets | 53-26 | 67.1 | 10.4 | 10.6 |  |
| money_delta+money_level | close | <1k bets | 3-7 | 30.0 | -15.6 | -35.4 |  |
| money_level+pin_rlm | close | <1k bets | 3-7 | 30.0 | -18.3 | -43.5 |  |
| money_level+rlm_ratio | close | <1k bets | 5-8 | 38.5 | -8.3 | -27.2 |  |
| consensus_gap+money_delta | close | <1k bets | 4-3 | 57.1 | 13.4 | 58.7 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 52.7 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-2 | 33.3 | -3.2 | -36.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 56.1 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 51-59 | 46.4 | 3.6 | -4.0 |  |
| money_delta+sharp_gap | close | pin $1-2k | 51-59 | 46.4 | 3.6 | -4.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 188-207 | 47.6 | 0.1 | -4.7 |  |
| consensus_gap+follow_move | close | pin $1-2k | 24-13 | 64.9 | 11.9 | 15.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 38-28 | 57.6 | 0.5 | -6.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 20-26 | 43.5 | -5.0 | -11.6 |  |
| consensus_gap+pin_move | close | pin $1-2k | 24-16 | 60.0 | 9.6 | 20.9 |  |
| consensus_gap+pin_value | close | pin $1-2k | 31-30 | 50.8 | 1.9 | 1.4 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 20-26 | 43.5 | -5.0 | -11.0 |  |
| follow_move+money_level | close | pin $1-2k | 86-75 | 53.4 | -0.4 | -5.5 |  |
| follow_move+money_moving | close | pin $1-2k | 111-118 | 48.5 | 1.4 | -0.9 |  |
| follow_move+pin_move | close | pin $1-2k | 115-137 | 45.6 | -2.8 | -6.4 |  |
| follow_move+pin_value | close | pin $1-2k | 43-42 | 50.6 | 1.0 | -4.2 |  |
| follow_move+sharp_gap | close | pin $1-2k | 112-120 | 48.3 | 1.0 | -1.3 |  |
| money_level+money_moving | close | pin $1-2k | 121-119 | 50.4 | -0.8 | -7.6 |  |
| money_level+pin_move | close | pin $1-2k | 74-69 | 51.7 | -0.6 | -5.1 |  |
| money_level+pin_value | close | pin $1-2k | 61-56 | 52.1 | 2.0 | -3.5 |  |
| money_level+sharp_gap | close | pin $1-2k | 117-120 | 49.4 | -1.6 | -9.0 |  |
| money_moving+pin_move | close | pin $1-2k | 91-90 | 50.3 | 2.5 | 4.7 |  |
| money_moving+pin_value | close | pin $1-2k | 51-51 | 50.0 | 1.7 | -2.1 |  |
| pin_move+pin_value | close | pin $1-2k | 49-54 | 47.6 | -2.8 | -10.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 90-96 | 48.4 | 1.1 | 1.3 |  |
| pin_value+sharp_gap | close | pin $1-2k | 51-51 | 50.0 | 1.7 | -2.1 |  |
| follow_move+money_delta | close | pin $1-2k | 43-54 | 44.3 | -0.1 | -11.7 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 73-98 | 42.7 | -1.0 | -6.1 |  |
| money_delta+pin_move | close | pin $1-2k | 34-34 | 50.0 | 5.6 | 0.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 26-40 | 39.4 | -3.5 | -20.6 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 52-62 | 45.6 | 1.3 | 4.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 41-46 | 47.1 | 4.4 | 11.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 59-66 | 47.2 | 4.3 | 5.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 44-46 | 48.9 | 5.4 | 14.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 42-42 | 50.0 | 6.4 | 17.6 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 27-36 | 42.9 | 1.2 | 10.2 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 41-46 | 47.1 | 4.4 | 11.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 44-53 | 45.4 | 2.8 | 6.0 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 35-48 | 42.2 | 0.6 | 2.6 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 45-56 | 44.6 | 2.0 | 3.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 59-66 | 47.2 | 4.3 | 5.7 |  |
| money_delta+money_level | close | pin $1-2k | 17-15 | 53.1 | 6.2 | 4.2 |  |
| money_delta+pin_rlm | close | pin $1-2k | 24-28 | 46.2 | 4.8 | -5.4 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 30-36 | 45.5 | 3.5 | -7.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 11-11 | 50.0 | 5.3 | -0.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 17-13 | 56.7 | 11.1 | 10.4 |  |
| money_moving+pin_rlm | close | pin $1-2k | 44-48 | 47.8 | 4.8 | 11.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 59-62 | 48.8 | 5.6 | 9.2 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 45-56 | 44.6 | 2.1 | 3.2 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 7-5 | 58.3 | 15.8 | 15.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 15-19 | 44.1 | -3.8 | -14.2 |  |
| money_delta+pin_value | close | pin $1-2k | 14-11 | 56.0 | 10.6 | 22.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 7-4 | 63.6 | 23.5 | 59.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 6-2 | 75.0 | 32.0 | 50.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 10-9 | 52.6 | 4.2 | 2.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 11-8 | 57.9 | 10.3 | 12.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 5-2 | 71.4 | 25.5 | 44.9 |  |
| follow_move+pin_move | close | pin $2k+ | 120-114 | 51.3 | 1.3 | -2.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 61-34 | 64.2 | 3.2 | 0.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 68-80 | 45.9 | 6.2 | 8.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 48-56 | 46.2 | 5.0 | 1.7 |  |
| money_level+money_moving | close | pin $2k+ | 110-110 | 50.0 | -2.1 | -9.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 106-112 | 48.6 | -3.4 | -10.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 163-192 | 45.9 | -0.8 | -9.9 |  |
| consensus_gap+pin_value | close | pin $2k+ | 30-23 | 56.6 | 7.6 | 6.2 |  |
| follow_move+money_level | close | pin $2k+ | 76-58 | 56.7 | -1.8 | -8.9 |  |
| follow_move+money_moving | close | pin $2k+ | 79-97 | 44.9 | -1.8 | -13.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 75-97 | 43.6 | -2.9 | -15.4 |  |
| money_level+pin_move | close | pin $2k+ | 64-50 | 56.1 | -1.4 | -6.2 |  |
| money_moving+pin_move | close | pin $2k+ | 68-79 | 46.3 | -0.8 | -10.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 67-81 | 45.3 | -1.8 | -11.8 |  |
| money_delta+money_level | close | pin $2k+ | 14-10 | 58.3 | 14.0 | 22.0 |  |
| money_delta+money_moving | close | pin $2k+ | 40-59 | 40.4 | 1.0 | -13.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 40-59 | 40.4 | 1.0 | -13.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 33-32 | 50.8 | -1.5 | -4.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 32-33 | 49.2 | -3.1 | -6.3 |  |
| money_level+pin_value | close | pin $2k+ | 35-40 | 46.7 | -3.6 | -13.3 |  |
| money_moving+pin_value | close | pin $2k+ | 37-41 | 47.4 | -1.7 | -11.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 37-44 | 45.7 | -3.9 | -14.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 7-7 | 50.0 | 6.7 | 6.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 3-8 | 27.3 | -18.8 | -46.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 30-48 | 38.5 | 1.7 | -16.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 30-50 | 37.5 | 0.6 | -18.4 |  |
| follow_move+money_delta | close | pin $2k+ | 21-38 | 35.6 | -3.3 | -24.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 28-49 | 36.4 | -0.1 | -19.8 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 14-30 | 31.8 | -4.5 | -31.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 28-48 | 36.8 | 0.5 | -18.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 28-49 | 36.4 | -0.1 | -19.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 5-9 | 35.7 | -8.0 | -31.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 31-16 | 66.0 | 9.3 | 12.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 34-19 | 64.2 | 10.6 | 20.4 |  |
| follow_move+pin_value | close | pin $2k+ | 28-17 | 62.2 | 11.3 | 38.0 |  |
| pin_move+pin_value | close | pin $2k+ | 40-30 | 57.1 | 6.3 | 7.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 24-41 | 36.9 | 1.4 | -18.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 24-41 | 36.9 | 1.4 | -18.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 9-4 | 69.2 | 20.6 | 105.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 30-46 | 39.5 | 2.1 | -12.7 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 29-46 | 38.7 | 1.0 | -15.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 17-28 | 37.8 | 0.6 | -18.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 21-37 | 36.2 | 1.7 | -17.5 |  |
| money_delta+pin_move | close | pin $2k+ | 20-37 | 35.1 | -6.4 | -29.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 15-30 | 33.3 | -4.3 | -30.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 26-36 | 41.9 | 4.0 | -9.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 24-33 | 42.1 | 4.5 | -9.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 20-34 | 37.0 | 2.2 | -17.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 6-4 | 60.0 | 14.8 | 24.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-6 | 50.0 | 8.9 | 6.1 |  |
| money_delta+pin_value | close | pin $2k+ | 11-9 | 55.0 | 4.9 | 4.2 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-5 | 50.0 | 9.4 | 9.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 6-2 | 75.0 | 24.8 | 41.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 8-5 | 61.5 | 11.9 | 16.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 9-5 | 64.3 | 15.8 | 22.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 8-7 | 53.3 | 1.0 | 0.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 9-12 | 42.9 | -5.5 | -18.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 13-14 | 48.1 | -1.5 | -8.6 |  |
| follow_move+money_level | close | pin limit <$1k | 36-29 | 55.4 | 4.3 | 4.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 46-48 | 48.9 | -0.1 | -6.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 22-17 | 56.4 | 6.3 | 7.3 |  |
| money_level+money_moving | close | pin limit <$1k | 44-42 | 51.2 | 0.1 | -2.6 |  |
| money_level+pin_value | close | pin limit <$1k | 34-25 | 57.6 | 5.6 | 9.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 28-27 | 50.9 | 0.8 | -3.3 |  |
| follow_move+pin_move | close | pin limit <$1k | 41-38 | 51.9 | 2.9 | -0.5 |  |
| money_level+pin_move | close | pin limit <$1k | 36-25 | 59.0 | 8.1 | 12.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 67-74 | 47.5 | -1.8 | -9.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 28-24 | 53.8 | 3.7 | 2.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 33-35 | 48.5 | 1.0 | -6.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 35-34 | 50.7 | 1.6 | -3.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 4-2 | 66.7 | 21.1 | 28.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-2 | 50.0 | 6.7 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 12.1 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 5.4 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 9-13 | 40.9 | -7.4 | -21.9 |  |
| follow_move+money_delta | close | pin limit <$1k | 12-17 | 41.4 | -5.8 | -20.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 14-19 | 42.4 | -4.9 | -18.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 25-28 | 47.2 | -0.3 | -9.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 45-47 | 48.9 | -0.1 | -6.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 16-21 | 43.2 | -4.0 | -16.9 |  |
| money_delta+pin_move | close | pin limit <$1k | 9-14 | 39.1 | -7.7 | -25.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 7-10 | 41.2 | -5.2 | -20.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 7-5 | 58.3 | 12.3 | 12.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 10-15 | 40.0 | -6.9 | -22.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 16-21 | 43.2 | -4.0 | -16.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 16-20 | 44.4 | -2.9 | -14.8 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 18-20 | 47.4 | 0.2 | -8.7 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 24-27 | 47.1 | -0.4 | -9.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 16-20 | 44.4 | -2.9 | -14.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 14-19 | 42.4 | -4.9 | -18.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 14-19 | 42.4 | -4.9 | -18.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 32-33 | 49.2 | 0.2 | -6.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 6-11 | 35.3 | -11.4 | -31.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 14-19 | 42.4 | -4.9 | -18.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 16-20 | 44.4 | -2.9 | -14.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 15-18 | 45.5 | -1.6 | -12.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 18-20 | 47.4 | 0.2 | -8.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 25-28 | 47.2 | -0.3 | -9.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 10-4 | 71.4 | 23.3 | 35.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 8-8 | 50.0 | 2.3 | -4.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 5-7 | 41.7 | -6.1 | -20.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 27-29 | 48.2 | -1.9 | -8.4 |  |
| money_level+sharp_gap | close | pin limit <$1k | 40-41 | 49.4 | -1.7 | -5.9 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 5-6 | 45.5 | -1.9 | -13.3 |  |
| money_delta+money_level | close | pin limit <$1k | 2-11 | 15.4 | -32.0 | -70.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -2.0 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 7-9 | 43.8 | -4.3 | -16.2 |  |
| rlm_quiet | early | <1k bets | 30-39 | 43.5 | 5.9 | 23.6 | 1.01 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 18.8 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.0 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -16.0 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -31.4 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.7 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.9 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -31.2 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 335-328 | 50.5 | 1.5 | -1.6 | 0.19 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 5.9 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 14-22 | 38.9 | -9.2 | -23.5 | -0.08 |
| rlm_ratio | early | <1k bets | 13-17 | 43.3 | 2.9 | 51.8 | 0.67 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 30.1 | 37.6 | -0.43 |
| money_level | early | <1k bets | 89-68 | 56.7 | -2.0 | -9.8 | -0.53 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -23.5 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 10.9 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 71-70 | 50.4 | -0.1 | 4.2 | 0.16 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -37.5 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 13.8 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 60-49 | 55.0 | 6.1 | 16.1 | 0.53 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -56.2 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.6 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 23-23 | 50.0 | 0.2 | -5.4 | 0.19 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -15.4 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 18-12 | 60.0 | 9.6 | 13.7 | 0.14 |
| consensus_gap | early | <1k bets | 183-163 | 52.9 | 0.5 | -3.8 | 0.46 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 10.9 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 8-4 | 66.7 | 16.2 | 26.7 | 0.08 |
| follow_move+money_level | early | <1k bets | 34-20 | 63.0 | 4.7 | -5.0 | -0.04 |
| follow_move+sharp_gap | early | <1k bets | 32-28 | 53.3 | 5.1 | 27.2 | 0.61 |
| money_level+sharp_gap | early | <1k bets | 49-40 | 55.1 | -1.8 | -9.6 | -0.35 |
| follow_move+money_moving | early | <1k bets | 27-22 | 55.1 | 7.8 | 38.1 | 0.72 |
| money_level+money_moving | early | <1k bets | 31-18 | 63.3 | 6.9 | 5.9 | 0.2 |
| consensus_gap+money_level | early | <1k bets | 28-20 | 58.3 | -3.9 | -12.3 | -0.69 |
| follow_move+rlm_quiet | early | <1k bets | 30-39 | 43.5 | 5.9 | 23.6 | 1.01 |
| follow_move+rlm_ratio | early | <1k bets | 13-17 | 43.3 | 2.9 | 51.8 | 0.67 |
| rlm_quiet+rlm_ratio | early | <1k bets | 11-11 | 50.0 | 11.2 | 88.2 | 0.81 |
| rlm_quiet+sharp_gap | early | <1k bets | 12-14 | 46.2 | 6.7 | 66.6 | 1.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 13-17 | 43.3 | 2.9 | 51.8 | 0.67 |
| consensus_gap+follow_move | early | <1k bets | 29-24 | 54.7 | -0.1 | 7.1 | 1.23 |
| money_moving+rlm_quiet | early | <1k bets | 12-13 | 48.0 | 9.5 | 73.0 | 1.18 |
| money_moving+rlm_ratio | early | <1k bets | 10-7 | 58.8 | 19.2 | 126.9 | 1.78 |
| money_moving+sharp_gap | early | <1k bets | 37-31 | 54.4 | 6.8 | 28.9 | 0.69 |
| consensus_gap+money_moving | early | <1k bets | 12-7 | 63.2 | 10.7 | 47.8 | 1.34 |
| consensus_gap+sharp_gap | early | <1k bets | 18-19 | 48.6 | -6.7 | -0.1 | -0.29 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -20.0 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -10.6 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.4 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.2 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.9 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.4 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.9 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 5-5 | 50.0 | 0.9 | -4.1 | -0.3 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -6.2 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 10-3 | 76.9 | 27.9 | 45.4 | -0.15 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -14.3 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -4.5 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -22.1 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.6 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -35.5 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.8 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.5 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.5 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.5 | 326.7 | 1.33 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 2.7 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -47.0 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 18.8 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -56.3 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -34.9 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.4 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -56.2 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -62.4 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 28.0 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -27.2 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -68.8 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 22.9 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -14.6 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | -2.2 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -2.2 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 68.8 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 56.1 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -31.2 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -31.2 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -31.2 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -68.8 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -13.4 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 5-3 | 62.5 | 13.6 | 19.9 | -0.38 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.1 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 14.6 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 27.9 | 48.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 25.6 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.0 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 12.9 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -28.4 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 14.9 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.7 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.2 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -15.0 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -47.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 52.7 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 12.1 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 30.1 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.7 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 30.1 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 15.9 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.3 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.8 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.7 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -1.3 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 30.1 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.5 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 2.7 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -31.2 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -47.3 | -100.0 | 1.0 |
