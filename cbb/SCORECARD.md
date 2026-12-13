# CBB scorecard

Generated 2026-12-13 13:55 UTC. 1604 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 905 on or after it (forward).**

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
sample ran **47.6% favourites** (n=1601) and **49.6% overs** (n=1604) and **71.9% moneyline favourites** (n=1439).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=905 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 39-53 | 42.4 | 39.0 | 3.4 | +15.23 | 16.6 | 0.56 | 43.5 | DROP: below break-even |
| pin_move | both | 19-29 | 39.6 | 51.3 | -11.8 | -10.67 | -22.2 | 0.38 | 43.8 | DROP: below break-even |
| money_delta | both | 5-6 | 45.5 | 36.6 | 8.8 | +1.47 | 13.3 | 2.23 | 81.8 | keep collecting (11/30) |
| pin_rlm | both | 1-4 | 20.0 | 41.1 | -21.1 | -3.0 | -60.0 | -1.1 | 20.0 | keep collecting (5/30) |
| follow_move | both | 796-732 | 52.1 | 49.8 | 2.3 | -22.67 | -1.5 | 0.08 | 39.2 | no edge shown yet |
| rlm_ratio | both | 18-23 | 43.9 | 40.0 | 3.9 | +17.96 | 43.8 | 0.43 | 51.2 | no edge shown yet |
| money_level | both | 126-86 | 59.4 | 58.0 | 1.4 | -12.18 | -5.7 | -0.28 | 36.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 100-89 | 52.9 | 49.2 | 3.7 | +17.38 | 9.2 | 0.13 | 41.3 | no edge shown yet |
| money_moving | both | 86-57 | 60.1 | 49.6 | 10.5 | +36.77 | 25.7 | 0.28 | 43.4 | PROMOTE: beats break-even and its own base rate |
| pin_value | both | 35-38 | 47.9 | 49.7 | -1.8 | -7.0 | -9.6 | 0.1 | 37.0 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 408-369 | 52.5 | 52.5 | 0.1 | -39.83 | -5.1 | 0.43 | 45.9 | no edge shown yet |
| follow_move+money_level | both | 54-25 | 68.4 | 59.0 | 9.3 | +1.8 | 2.3 | 0.13 | 39.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 46-36 | 56.1 | 48.4 | 7.7 | +21.28 | 25.9 | 0.44 | 41.5 | no edge shown yet |
| money_level+sharp_gap | both | 71-48 | 59.7 | 55.3 | 4.3 | -1.53 | -1.3 | -0.13 | 37.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | both | 39-26 | 60.0 | 49.7 | 10.3 | +25.45 | 39.2 | 0.48 | 41.5 | no edge shown yet |
| money_level+money_moving | both | 48-22 | 68.6 | 55.9 | 12.7 | +8.76 | 12.5 | 0.12 | 40.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 39-22 | 63.9 | 62.8 | 1.1 | -1.17 | -1.9 | -0.38 | 31.1 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 39-53 | 42.4 | 39.0 | 3.4 | +15.23 | 16.6 | 0.56 | 43.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 18-23 | 43.9 | 40.0 | 3.9 | +17.96 | 43.8 | 0.43 | 51.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-15 | 44.4 | 37.0 | 7.4 | +20.11 | 74.5 | 0.18 | 44.4 | keep collecting (27/30) |
| rlm_quiet+sharp_gap | both | 14-19 | 42.4 | 38.8 | 3.6 | +17.97 | 54.4 | 0.43 | 42.4 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 18-23 | 43.9 | 40.0 | 3.9 | +17.96 | 43.8 | 0.43 | 51.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 65-37 | 63.7 | 56.1 | 7.7 | +17.33 | 17.0 | 1.0 | 54.9 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 15-16 | 48.4 | 40.7 | 7.6 | +21.8 | 70.3 | 0.71 | 45.2 | no edge shown yet |
| money_moving+rlm_ratio | both | 12-9 | 57.1 | 38.2 | 18.9 | +25.27 | 120.3 | 1.46 | 61.9 | keep collecting (21/30) |
| money_moving+sharp_gap | both | 55-37 | 59.8 | 47.3 | 12.4 | +36.2 | 39.4 | 0.42 | 44.6 | no edge shown yet |
| consensus_gap+money_moving | both | 16-9 | 64.0 | 52.4 | 11.6 | +10.34 | 41.4 | 0.81 | 52.0 | keep collecting (25/30) |
| consensus_gap+sharp_gap | both | 26-23 | 53.1 | 54.1 | -1.1 | +1.57 | 3.2 | -0.06 | 36.7 | no edge shown yet |
| money_level+rlm_ratio | both | 6-8 | 42.9 | 45.6 | -2.8 | -2.14 | -15.3 | 0.9 | 64.3 | keep collecting (14/30) |
| follow_move+pin_move | both | 10-15 | 40.0 | 48.8 | -8.8 | -4.19 | -16.7 | 0.48 | 40.0 | keep collecting (25/30) |
| follow_move+money_delta | both | 4-2 | 66.7 | 39.2 | 27.4 | +4.56 | 76.0 | 2.28 | 83.3 | keep collecting (6/30) |
| money_delta+money_level | both | 2-3 | 40.0 | 41.2 | -1.2 | -1.09 | -21.8 | 1.34 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | both | 5-6 | 45.5 | 36.6 | 8.8 | +1.47 | 13.3 | 2.23 | 81.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-2 | 66.7 | 39.2 | 27.4 | +4.56 | 76.0 | 2.28 | 83.3 | keep collecting (6/30) |
| money_delta+sharp_gap | both | 5-6 | 45.5 | 36.6 | 8.8 | +1.47 | 13.3 | 2.23 | 81.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 10-9 | 52.6 | 49.8 | 2.8 | +0.03 | 0.2 | -0.47 | 15.8 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-3 | 66.7 | 56.6 | 10.1 | +2.09 | 23.3 | -0.02 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 16-9 | 64.0 | 48.3 | 15.7 | +4.99 | 20.0 | -0.06 | 32.0 | keep collecting (25/30) |
| money_level+pin_move | both | 4-5 | 44.4 | 46.6 | -2.1 | -1.3 | -14.5 | 0.11 | 11.1 | keep collecting (9/30) |
| money_level+pin_value | both | 6-4 | 60.0 | 51.6 | 8.4 | +1.31 | 13.1 | 0.37 | 30.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-15 | 34.8 | 50.2 | -15.4 | -7.78 | -33.8 | 0.31 | 39.1 | keep collecting (23/30) |
| money_moving+pin_value | both | 6-2 | 75.0 | 52.7 | 22.3 | +3.4 | 42.5 | 0.59 | 62.5 | keep collecting (8/30) |
| pin_value+sharp_gap | both | 4-6 | 40.0 | 51.9 | -11.9 | -2.5 | -25.0 | 0.57 | 40.0 | keep collecting (10/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 39.8 | 10.2 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 43.1 | 56.9 | +10.98 | 366.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 50.3 | 49.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 44.1 | -19.1 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 49.0 | -15.7 | -1.0 | -33.3 | 0.5 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 44.1 | -19.1 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 41.1 | -21.1 | -3.0 | -60.0 | -1.1 | 20.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 2-6 | 25.0 | 43.9 | -18.9 | -4.15 | -51.9 | -0.16 | 12.5 | keep collecting (8/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 29.3 | 37.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.9 | 34.1 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 3-1 | 75.0 | 48.7 | 26.3 | +1.8 | 45.0 | 0.5 | 50.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 35.2 | -1.9 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 35.2 | -1.9 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.2 | 11.8 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-1 | 50.0 | 38.2 | 11.8 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 22-37 | 37.3 | 32.8 | 4.5 | +15.64 | 26.5 | 0.6 | 40.7 | DROP: below break-even |
| rlm_quiet | spread | 1-1 | 50.0 | 47.1 | 2.9 | -0.09 | -4.5 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet | total | 16-15 | 51.6 | 50.2 | 1.4 | -0.32 | -1.0 | 0.52 | 48.4 | no edge shown yet |
| pin_move | moneyline | 4-6 | 40.0 | 58.3 | -18.3 | -1.38 | -13.8 | 0.83 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 5-9 | 35.7 | 48.7 | -13.0 | -4.47 | -31.9 | 0.21 | 28.6 | keep collecting (14/30) |
| pin_move | total | 10-14 | 41.7 | 50.0 | -8.3 | -4.82 | -20.1 | 0.29 | 45.8 | keep collecting (24/30) |
| money_delta | moneyline | 2-5 | 28.6 | 29.3 | -0.7 | -0.35 | -5.0 | 1.93 | 85.7 | keep collecting (7/30) |
| money_delta | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | total | 2-1 | 66.7 | 50.3 | 16.4 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-4 | 0.0 | 39.6 | -39.6 | -4.0 | -100.0 | -1.38 | 25.0 | keep collecting (4/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 302-255 | 54.2 | 49.1 | 5.1 | -1.15 | -0.2 | -0.04 | 40.0 | no edge shown yet |
| follow_move | spread | 215-206 | 51.1 | 50.4 | 0.6 | -5.49 | -1.3 | 0.03 | 33.0 | no edge shown yet |
| follow_move | total | 279-271 | 50.7 | 50.0 | 0.7 | -16.04 | -2.9 | 0.25 | 43.1 | no edge shown yet |
| rlm_ratio | moneyline | 8-16 | 33.3 | 32.7 | 0.6 | +15.78 | 65.7 | -0.1 | 37.5 | keep collecting (24/30) |
| rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 9-6 | 60.0 | 50.2 | 9.8 | +2.19 | 14.6 | 1.0 | 73.3 | keep collecting (15/30) |
| money_level | moneyline | 74-43 | 63.2 | 64.7 | -1.5 | -16.44 | -14.1 | -0.37 | 36.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 5-2 | 71.4 | 49.6 | 21.8 | +2.61 | 37.3 | 0.71 | 42.9 | keep collecting (7/30) |
| money_level | total | 47-41 | 53.4 | 49.8 | 3.6 | +1.66 | 1.9 | -0.24 | 35.2 | no edge shown yet |
| sharp_gap | moneyline | 50-53 | 48.5 | 48.6 | -0.0 | +7.93 | 7.7 | -0.13 | 40.8 | no edge shown yet |
| sharp_gap | spread | 4-3 | 57.1 | 50.4 | 6.7 | +0.67 | 9.5 | 1.0 | 57.1 | keep collecting (7/30) |
| sharp_gap | total | 46-33 | 58.2 | 50.0 | 8.2 | +8.79 | 11.1 | 0.39 | 40.5 | no edge shown yet |
| money_moving | moneyline | 41-34 | 54.7 | 49.2 | 5.5 | +18.58 | 24.8 | 0.33 | 49.3 | no edge shown yet |
| money_moving | spread | 3-2 | 60.0 | 50.6 | 9.4 | +0.76 | 15.1 | 1.0 | 40.0 | keep collecting (5/30) |
| money_moving | total | 42-21 | 66.7 | 50.1 | 16.6 | +17.44 | 27.7 | 0.16 | 36.5 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.9 | -56.9 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 16-18 | 47.1 | 49.0 | -1.9 | -4.17 | -12.3 | 0.24 | 35.3 | no edge shown yet |
| pin_value | total | 19-17 | 52.8 | 49.9 | 2.9 | +0.17 | 0.5 | -0.25 | 33.3 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 194-189 | 50.7 | 55.4 | -4.7 | -48.76 | -12.7 | 0.42 | 47.0 | no edge shown yet |
| consensus_gap | spread | 93-63 | 59.6 | 49.1 | 10.5 | +16.96 | 10.9 | 0.26 | 39.1 | PROMOTE: beats break-even and its own base rate |
| consensus_gap | total | 121-117 | 50.8 | 50.0 | 0.9 | -8.03 | -3.4 | 0.54 | 48.7 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 66.4 | -1.8 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 22-37 | 37.3 | 32.8 | 4.5 | +15.64 | 26.5 | 0.6 | 40.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-16 | 33.3 | 32.7 | 0.6 | +15.78 | 65.7 | -0.1 | 37.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 21-19 | 52.5 | 46.9 | 5.6 | +15.47 | 38.7 | 0.1 | 32.5 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-12 | 36.8 | 31.5 | 5.4 | +18.56 | 97.7 | -0.01 | 36.8 | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 7-13 | 35.0 | 31.4 | 3.6 | +17.56 | 87.8 | 0.26 | 40.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 8-16 | 33.3 | 32.7 | 0.6 | +15.78 | 65.7 | -0.1 | 37.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 40-20 | 66.7 | 60.4 | 6.3 | +11.9 | 19.8 | 0.78 | 48.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | moneyline | 10-7 | 58.8 | 53.7 | 5.2 | +6.95 | 40.9 | 0.96 | 52.9 | keep collecting (17/30) |
| consensus_gap+sharp_gap | moneyline | 18-16 | 52.9 | 56.1 | -3.2 | +1.48 | 4.3 | -0.12 | 41.2 | no edge shown yet |
| money_level+money_moving | moneyline | 24-12 | 66.7 | 61.5 | 5.2 | -3.09 | -8.6 | 0.26 | 44.4 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 37-26 | 58.7 | 60.2 | -1.5 | -10.35 | -16.4 | -0.43 | 34.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 24-24 | 50.0 | 44.8 | 5.2 | +20.95 | 43.6 | 0.54 | 52.1 | no edge shown yet |
| follow_move+money_level | moneyline | 32-11 | 74.4 | 66.9 | 7.6 | -4.23 | -9.8 | -0.13 | 32.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 22-15 | 59.5 | 49.4 | 10.0 | +20.88 | 56.4 | 0.38 | 40.5 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 35.5 | 4.5 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 32.2 | 17.8 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 37.6 | -17.6 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 0-4 | 0.0 | 39.6 | -39.6 | -4.0 | -100.0 | -1.38 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-5 | 28.6 | 29.3 | -0.7 | -0.35 | -5.0 | 1.93 | 85.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-5 | 28.6 | 29.3 | -0.7 | -0.35 | -5.0 | 1.93 | 85.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 29.3 | 37.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 29.3 | 37.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 29.3 | 37.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 4-1 | 80.0 | 45.9 | 34.1 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 2-3 | 40.0 | 45.9 | -5.9 | +0.43 | 8.7 | 0.58 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 70.7 | -4.1 | +0.55 | 18.4 | 0.93 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 29.3 | 70.7 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-1 | 80.0 | 48.2 | 31.8 | +2.7 | 54.0 | 1.0 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | spread | 2-1 | 66.7 | 49.0 | 17.6 | +0.85 | 28.2 | 1.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 3-1 | 75.0 | 48.5 | 26.5 | +1.76 | 43.9 | 1.5 | 50.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.76 | 43.9 | 1.0 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.67 | 27.8 | 1.0 | 50.0 | keep collecting (6/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 3-2 | 60.0 | 50.6 | 9.4 | +0.76 | 15.1 | 1.0 | 40.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 49.4 | -9.4 | -1.24 | -24.9 | -0.4 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-5 | 28.6 | 47.9 | -19.3 | -3.32 | -47.4 | 0.43 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 8-3 | 72.7 | 48.1 | 24.6 | +3.75 | 34.1 | 0.09 | 27.3 | keep collecting (11/30) |
| follow_move+pin_move | spread | 3-4 | 42.9 | 48.7 | -5.9 | -1.21 | -17.3 | 0.0 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 49.0 | 17.6 | +0.68 | 22.7 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-3 | 50.0 | 49.0 | 1.0 | -0.41 | -6.9 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | spread | 3-0 | 100.0 | 47.1 | 52.9 | +2.79 | 93.0 | -0.33 | 0.0 | keep collecting (3/30) |
| money_moving+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.15 | -7.7 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.15 | -7.7 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | spread | 1-1 | 50.0 | 47.1 | 2.9 | -0.09 | -4.5 | 0.0 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | spread | 2-0 | 100.0 | 47.1 | 52.9 | +1.85 | 92.3 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | spread | 2-0 | 100.0 | 47.1 | 52.9 | +1.85 | 92.3 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.1 | 52.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+money_level | total | 18-13 | 58.1 | 49.9 | 8.2 | +3.33 | 10.7 | 0.35 | 48.4 | no edge shown yet |
| follow_move+sharp_gap | total | 22-16 | 57.9 | 50.0 | 7.9 | +4.05 | 10.7 | 0.68 | 50.0 | no edge shown yet |
| money_level+sharp_gap | total | 30-20 | 60.0 | 49.8 | 10.2 | +7.16 | 14.3 | 0.1 | 40.0 | no edge shown yet |
| follow_move+money_moving | total | 15-10 | 60.0 | 50.1 | 9.9 | +3.72 | 14.9 | 0.48 | 44.0 | keep collecting (25/30) |
| money_level+money_moving | total | 21-9 | 70.0 | 49.9 | 20.1 | +10.09 | 33.6 | -0.17 | 36.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | total | 16-15 | 51.6 | 50.2 | 1.4 | -0.32 | -1.0 | 0.52 | 48.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-6 | 60.0 | 50.2 | 9.8 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 50.3 | 12.2 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-6 | 53.8 | 50.2 | 3.6 | +0.41 | 3.1 | 0.69 | 46.2 | keep collecting (13/30) |
| rlm_ratio+sharp_gap | total | 9-6 | 60.0 | 50.2 | 9.8 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-4 | 63.6 | 50.3 | 13.4 | +2.45 | 22.3 | 0.27 | 36.4 | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 50.3 | 29.7 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 28-11 | 71.8 | 50.0 | 21.8 | +14.5 | 37.2 | 0.21 | 35.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-8 | 38.5 | 50.0 | -11.6 | -3.41 | -26.2 | 0.69 | 46.2 | keep collecting (13/30) |
| consensus_gap+follow_move | total | 22-14 | 61.1 | 50.1 | 11.0 | +5.85 | 16.2 | 1.33 | 66.7 | no edge shown yet |
| consensus_gap+money_level | total | 7-5 | 58.3 | 49.8 | 8.6 | +1.25 | 10.4 | -0.25 | 16.7 | keep collecting (12/30) |
| consensus_gap+sharp_gap | total | 7-7 | 50.0 | 49.9 | 0.1 | -0.75 | -5.4 | 0.07 | 28.6 | keep collecting (14/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 50.3 | -0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 50.3 | -0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 50.3 | 16.4 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 50.3 | -0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 50.3 | 16.4 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 50.1 | 7.0 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 8-6 | 57.1 | 49.9 | 7.2 | +1.28 | 9.1 | -0.5 | 21.4 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 49.9 | 16.8 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 8-5 | 61.5 | 49.9 | 11.7 | +2.24 | 17.2 | -0.54 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 49.7 | -29.7 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| money_level+pin_value | total | 5-3 | 62.5 | 49.8 | 12.7 | +1.47 | 18.3 | 0.25 | 25.0 | keep collecting (8/30) |
| pin_move+pin_value | total | 6-9 | 40.0 | 49.9 | -9.9 | -3.46 | -23.1 | 0.13 | 40.0 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 50.3 | 49.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 50.1 | 21.3 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 50.3 | 49.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 50.2 | 49.8 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 49.8 | -6.9 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 49.7 | -49.7 | -4.0 | -100.0 | 0.75 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 50.3 | -0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 359-514 | 41.1 | 41.7 | -0.6 | -64.68 | -7.4 |  |  | DROP: below break-even |
| pin_move | both | 695-704 | 49.7 | 49.4 | 0.3 | -22.38 | -1.6 |  |  | DROP: below break-even |
| money_delta | both | 389-468 | 45.4 | 43.6 | 1.8 | -9.98 | -1.2 |  |  | DROP: below break-even |
| pin_rlm | both | 181-235 | 43.5 | 41.1 | 2.4 | +0.61 | 0.1 |  |  | DROP: below break-even |
| follow_move | both | 1079-1102 | 49.5 | 49.6 | -0.1 | -128.01 | -5.9 |  |  | DROP: below break-even |
| rlm_ratio | both | 262-345 | 43.2 | 41.8 | 1.4 | -17.87 | -2.9 |  |  | DROP: below break-even |
| money_level | both | 1410-1110 | 56.0 | 55.3 | 0.7 | -139.47 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1133-1268 | 47.2 | 47.9 | -0.7 | -171.02 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 1148-1259 | 47.7 | 48.1 | -0.4 | -154.89 | -6.4 |  |  | DROP: below break-even |
| pin_value | both | 482-464 | 51.0 | 49.2 | 1.8 | +3.33 | 0.4 |  |  | no edge shown yet |
| consensus_gap | both | 419-342 | 55.1 | 53.8 | 1.3 | -23.35 | -3.1 |  |  | no edge shown yet |
| follow_move+pin_move | both | 515-523 | 49.6 | 49.4 | 0.2 | -14.39 | -1.4 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 292-379 | 43.5 | 42.2 | 1.3 | -10.85 | -1.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 293-377 | 43.7 | 42.2 | 1.5 | -7.94 | -1.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1115-1240 | 47.3 | 47.9 | -0.5 | -154.81 | -6.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 290-164 | 63.9 | 60.6 | 3.3 | -2.61 | -0.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 359-514 | 41.1 | 41.7 | -0.6 | -64.68 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 184-219 | 45.7 | 43.0 | 2.6 | +18.96 | 4.7 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 132-99 | 57.1 | 54.9 | 2.3 | -8.36 | -3.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 561-442 | 55.9 | 55.7 | 0.2 | -57.27 | -5.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 719-645 | 52.7 | 52.6 | 0.1 | -86.13 | -6.3 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 706-646 | 52.2 | 52.5 | -0.3 | -93.09 | -6.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 169-170 | 49.9 | 50.9 | -1.0 | -17.52 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 105-84 | 55.6 | 52.8 | 2.7 | +8.84 | 4.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 127-124 | 50.6 | 48.2 | 2.4 | +8.59 | 3.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 168-174 | 49.1 | 50.5 | -1.4 | -20.41 | -6.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 560-621 | 47.4 | 47.7 | -0.3 | -62.25 | -5.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 165-145 | 53.2 | 49.8 | 3.4 | +11.87 | 3.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 555-625 | 47.0 | 47.6 | -0.5 | -66.25 | -5.6 |  |  | DROP: below break-even |
| money_level+pin_move | both | 337-315 | 51.7 | 53.3 | -1.6 | -44.9 | -6.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 237-230 | 50.7 | 50.1 | 0.7 | -23.68 | -5.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 368-399 | 48.0 | 47.6 | 0.3 | -11.3 | -1.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 220-227 | 49.2 | 48.6 | 0.6 | -6.53 | -1.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 211-214 | 49.6 | 49.9 | -0.3 | -25.77 | -6.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 363-406 | 47.2 | 47.5 | -0.3 | -20.73 | -2.7 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 220-233 | 48.6 | 48.7 | -0.2 | -12.61 | -2.8 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 190-256 | 42.6 | 43.2 | -0.6 | -35.92 | -8.1 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 125-155 | 44.6 | 44.3 | 0.4 | -8.01 | -2.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 114-176 | 39.3 | 40.5 | -1.2 | -27.02 | -9.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 262-345 | 43.2 | 41.8 | 1.4 | -17.87 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 205-286 | 41.8 | 41.1 | 0.6 | -13.2 | -2.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 258-337 | 43.4 | 41.8 | 1.5 | -14.32 | -2.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 167-252 | 39.9 | 40.0 | -0.2 | -14.95 | -3.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 204-289 | 41.4 | 41.2 | 0.2 | -17.01 | -3.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 262-345 | 43.2 | 41.8 | 1.4 | -17.87 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 85-91 | 48.3 | 46.6 | 1.7 | -8.35 | -4.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 22-43 | 33.8 | 39.9 | -6.0 | -21.18 | -32.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 24-27 | 47.1 | 39.7 | 7.4 | -3.08 | -6.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 130-186 | 41.1 | 41.0 | 0.1 | -21.94 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 20-26 | 43.5 | 41.1 | 2.4 | -4.71 | -10.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 45-42 | 51.7 | 46.2 | 5.5 | +0.32 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 180-228 | 44.1 | 41.2 | 3.0 | +6.66 | 1.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 181-235 | 43.5 | 41.1 | 2.4 | +0.61 | 0.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 73-73 | 50.0 | 46.1 | 3.9 | -4.14 | -2.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 44-40 | 52.4 | 40.8 | 11.6 | +23.05 | 27.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 152-175 | 46.5 | 41.7 | 4.8 | +26.75 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 93-132 | 41.3 | 40.4 | 1.0 | -11.46 | -5.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 174-189 | 47.9 | 42.7 | 5.2 | +33.16 | 9.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 153-164 | 48.3 | 43.1 | 5.2 | +31.55 | 10.0 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 96-131 | 42.3 | 39.7 | 2.6 | +17.64 | 7.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 152-175 | 46.5 | 41.7 | 4.8 | +26.75 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 84-68 | 55.3 | 47.0 | 8.3 | +29.4 | 19.3 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 48-52 | 48.0 | 48.7 | -0.7 | +1.73 | 1.7 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 41-34 | 54.7 | 47.9 | 6.8 | +3.34 | 4.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 43-44 | 49.4 | 46.6 | 2.8 | -4.11 | -4.7 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 108-263 | 29.1 | 29.8 | -0.7 | -46.15 | -12.4 |  |  | DROP: below break-even |
| rlm_quiet | spread | 76-74 | 50.7 | 51.2 | -0.6 | -3.3 | -2.2 |  |  | no edge shown yet |
| rlm_quiet | total | 175-177 | 49.7 | 50.3 | -0.5 | -15.23 | -4.3 |  |  | no edge shown yet |
| pin_move | moneyline | 181-186 | 49.3 | 47.0 | 2.3 | +26.95 | 7.3 |  |  | no edge shown yet |
| pin_move | spread | 257-247 | 51.0 | 50.4 | 0.6 | -12.63 | -2.5 |  |  | no edge shown yet |
| pin_move | total | 257-271 | 48.7 | 50.0 | -1.4 | -36.71 | -7.0 |  |  | DROP: below break-even |
| money_delta | moneyline | 94-203 | 31.6 | 30.8 | 0.8 | -14.51 | -4.9 |  |  | DROP: below break-even |
| money_delta | spread | 115-117 | 49.6 | 50.6 | -1.0 | -12.75 | -5.5 |  |  | no edge shown yet |
| money_delta | total | 180-148 | 54.9 | 50.2 | 4.7 | +17.28 | 5.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 56-136 | 29.2 | 30.4 | -1.2 | -14.97 | -7.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 35-24 | 59.3 | 50.3 | 9.0 | +7.71 | 13.1 |  |  | no edge shown yet |
| pin_rlm | total | 90-75 | 54.5 | 50.2 | 4.3 | +7.87 | 4.8 |  |  | no edge shown yet |
| follow_move | moneyline | 374-405 | 48.0 | 48.5 | -0.5 | -76.53 | -9.8 |  |  | DROP: below break-even |
| follow_move | spread | 318-310 | 50.6 | 50.4 | 0.2 | -17.72 | -2.8 |  |  | no edge shown yet |
| follow_move | total | 387-387 | 50.0 | 50.0 | -0.0 | -33.76 | -4.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 72-183 | 28.2 | 30.1 | -1.9 | -30.11 | -11.8 |  |  | DROP: below break-even |
| rlm_ratio | spread | 43-36 | 54.4 | 50.5 | 3.9 | +3.21 | 4.1 |  |  | no edge shown yet |
| rlm_ratio | total | 147-126 | 53.8 | 50.2 | 3.6 | +9.03 | 3.3 |  |  | no edge shown yet |
| money_level | moneyline | 572-269 | 68.0 | 66.6 | 1.4 | -51.94 | -6.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 401-377 | 51.5 | 49.4 | 2.2 | -16.07 | -2.1 |  |  | no edge shown yet |
| money_level | total | 437-464 | 48.5 | 49.8 | -1.3 | -71.47 | -7.9 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 316-453 | 41.1 | 43.6 | -2.5 | -96.51 | -12.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 387-386 | 50.1 | 49.7 | 0.4 | -37.26 | -4.8 |  |  | no edge shown yet |
| sharp_gap | total | 430-429 | 50.1 | 50.0 | 0.0 | -37.25 | -4.3 |  |  | no edge shown yet |
| money_moving | moneyline | 326-442 | 42.4 | 44.2 | -1.7 | -82.98 | -10.8 |  |  | DROP: below break-even |
| money_moving | spread | 388-385 | 50.2 | 49.7 | 0.5 | -35.35 | -4.6 |  |  | no edge shown yet |
| money_moving | total | 434-432 | 50.1 | 50.0 | 0.1 | -36.57 | -4.2 |  |  | no edge shown yet |
| pin_value | moneyline | 24-49 | 32.9 | 38.9 | -6.1 | +13.36 | 18.3 |  |  | DROP: below break-even |
| pin_value | spread | 219-193 | 53.2 | 50.1 | 3.0 | -2.6 | -0.6 |  |  | no edge shown yet |
| pin_value | total | 239-222 | 51.8 | 49.9 | 1.9 | -7.43 | -1.6 |  |  | no edge shown yet |
| consensus_gap | moneyline | 233-182 | 56.1 | 57.0 | -0.9 | -26.95 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 80-72 | 52.6 | 49.8 | 2.9 | -2.97 | -2.0 |  |  | no edge shown yet |
| consensus_gap | total | 106-88 | 54.6 | 49.9 | 4.7 | +6.58 | 3.4 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 189-78 | 70.8 | 68.4 | 2.4 | -4.71 | -1.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 147-152 | 49.2 | 47.2 | 2.0 | +19.73 | 6.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 108-263 | 29.1 | 29.8 | -0.7 | -46.15 | -12.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 60-90 | 40.0 | 30.1 | 9.9 | +33.08 | 22.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 74-58 | 56.1 | 58.5 | -2.4 | -18.58 | -14.1 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 234-121 | 65.9 | 66.4 | -0.5 | -32.82 | -9.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 306-434 | 41.4 | 43.6 | -2.2 | -82.03 | -11.1 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 159-237 | 40.2 | 43.0 | -2.8 | -44.23 | -11.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 152-238 | 39.0 | 42.5 | -3.5 | -47.04 | -12.1 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 212-139 | 60.4 | 61.4 | -1.0 | -36.31 | -10.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 203-142 | 58.8 | 61.0 | -2.2 | -41.7 | -12.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 72-183 | 28.2 | 30.1 | -1.9 | -30.11 | -11.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 61-157 | 28.0 | 29.5 | -1.5 | -16.87 | -7.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 71-178 | 28.5 | 30.1 | -1.6 | -26.83 | -10.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 55-151 | 26.7 | 29.3 | -2.6 | -17.25 | -8.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 61-157 | 28.0 | 29.5 | -1.5 | -16.73 | -7.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 72-183 | 28.2 | 30.1 | -1.9 | -30.11 | -11.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 78-90 | 46.4 | 52.0 | -5.5 | -17.81 | -10.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 5-30 | 14.3 | 30.5 | -16.2 | -23.52 | -67.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 5-21 | 19.2 | 29.3 | -10.0 | -14.04 | -54.0 |  |  | keep collecting (26/30) |
| consensus_gap+sharp_gap | moneyline | 77-93 | 45.3 | 51.2 | -5.9 | -19.69 | -11.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-15 | 31.8 | 31.2 | 0.7 | -5.3 | -24.1 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | moneyline | 10-16 | 38.5 | 37.2 | 1.2 | -5.58 | -21.5 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | moneyline | 56-131 | 29.9 | 30.4 | -0.4 | -9.97 | -5.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 56-136 | 29.2 | 30.4 | -1.2 | -14.97 | -7.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-22 | 37.1 | 37.6 | -0.4 | +10.49 | 30.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-25 | 34.2 | 34.7 | -0.5 | -10.69 | -28.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 47-26 | 64.4 | 57.1 | 7.3 | +15.72 | 21.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 90-62 | 59.2 | 64.7 | -5.5 | -14.49 | -9.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 14-28 | 33.3 | 31.3 | 2.1 | +8.21 | 19.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 51-122 | 29.5 | 31.7 | -2.2 | -29.57 | -17.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 48-94 | 33.8 | 30.4 | 3.4 | +12.21 | 8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 85-189 | 31.0 | 30.5 | 0.5 | -9.86 | -3.6 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 31-60 | 34.1 | 31.6 | 2.5 | +1.19 | 1.3 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 31-84 | 27.0 | 30.7 | -3.8 | -20.36 | -17.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 39-100 | 28.1 | 29.6 | -1.5 | -20.27 | -14.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 40-110 | 26.7 | 30.7 | -4.0 | -28.6 | -19.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 85-188 | 31.1 | 30.5 | 0.6 | -8.86 | -3.2 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 78-113 | 40.8 | 40.3 | 0.5 | +11.61 | 6.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 49-90 | 35.3 | 30.5 | 4.8 | +17.58 | 12.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 42-74 | 36.2 | 30.7 | 5.5 | +19.81 | 17.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 75-116 | 39.3 | 39.7 | -0.4 | +7.96 | 4.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 37-78 | 32.2 | 29.3 | 2.9 | +16.24 | 14.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 48-94 | 33.8 | 30.4 | 3.4 | +12.21 | 8.6 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-11 | 26.7 | 43.1 | -16.4 | +2.32 | 15.4 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | moneyline | 2-7 | 22.2 | 29.3 | -7.1 | +4.98 | 55.3 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 19-24 | 44.2 | 36.0 | 8.2 | -1.21 | -2.8 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-12 | 36.8 | 59.8 | -23.0 | -7.52 | -39.6 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 7-16 | 30.4 | 43.7 | -13.3 | -8.75 | -38.1 |  |  | keep collecting (23/30) |
| money_delta+pin_value | moneyline | 7-17 | 29.2 | 29.3 | -0.1 | +11.38 | 47.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | moneyline | 12-29 | 29.3 | 36.4 | -7.1 | +7.52 | 18.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 12-31 | 27.9 | 38.0 | -10.0 | +5.52 | 12.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-13 | 13.3 | 29.3 | -15.9 | -9.98 | -66.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 29.3 | -16.8 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 174-164 | 51.5 | 50.5 | 0.9 | -4.29 | -1.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 387-385 | 50.1 | 49.7 | 0.5 | -36.26 | -4.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 76-74 | 50.7 | 51.2 | -0.6 | -3.3 | -2.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 296-282 | 51.2 | 49.3 | 1.9 | -15.75 | -2.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 296-283 | 51.1 | 49.3 | 1.8 | -16.75 | -2.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 42-45 | 48.3 | 51.4 | -3.2 | -5.89 | -6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 57-53 | 51.8 | 49.9 | 1.9 | -3.72 | -3.4 |  |  | no edge shown yet |
| follow_move+money_level | spread | 147-130 | 53.1 | 49.9 | 3.2 | +4.22 | 1.5 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 158-142 | 52.7 | 50.2 | 2.5 | +2.11 | 0.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 158-143 | 52.5 | 50.2 | 2.3 | +1.11 | 0.4 |  |  | no edge shown yet |
| money_level+pin_move | spread | 125-110 | 53.2 | 49.9 | 3.3 | +2.76 | 1.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 136-123 | 52.5 | 50.1 | 2.4 | -0.38 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 136-124 | 52.3 | 50.1 | 2.2 | -1.38 | -0.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 34-30 | 53.1 | 49.8 | 3.3 | +0.66 | 1.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 72-75 | 49.0 | 50.4 | -1.4 | -9.99 | -6.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 72-75 | 49.0 | 50.4 | -1.4 | -9.99 | -6.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 37-33 | 52.9 | 49.2 | 3.7 | -1.23 | -1.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 36-37 | 49.3 | 49.6 | -0.2 | -6.01 | -8.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 36-37 | 49.3 | 49.6 | -0.2 | -6.01 | -8.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 100-87 | 53.5 | 49.5 | 4.0 | -0.72 | -0.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 99-96 | 50.8 | 49.7 | 1.1 | -10.26 | -5.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 99-96 | 50.8 | 49.7 | 1.1 | -10.26 | -5.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 45-49 | 47.9 | 50.9 | -3.1 | -7.68 | -8.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 43-36 | 54.4 | 50.5 | 3.9 | +3.21 | 4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 15-16 | 48.4 | 50.9 | -2.5 | -2.32 | -7.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 43-36 | 54.4 | 50.5 | 3.9 | +3.21 | 4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 43-36 | 54.4 | 50.5 | 3.9 | +3.21 | 4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 63-43 | 59.4 | 50.5 | 8.9 | +12.32 | 11.6 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 95-84 | 53.1 | 50.6 | 2.5 | -1.05 | -0.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 25-27 | 48.1 | 50.3 | -2.3 | -5.26 | -10.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 18-11 | 62.1 | 50.3 | 11.8 | +4.6 | 15.9 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_quiet | spread | 4-3 | 57.1 | 52.9 | 4.2 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | spread | 11-12 | 47.8 | 51.9 | -4.1 | -2.25 | -9.8 |  |  | keep collecting (23/30) |
| money_delta+rlm_quiet | spread | 17-25 | 40.5 | 51.1 | -10.6 | -9.22 | -22.0 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 24-25 | 49.0 | 51.1 | -2.2 | -2.98 | -6.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 11-10 | 52.4 | 51.5 | 0.8 | +0.09 | 0.4 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | spread | 24-25 | 49.0 | 51.1 | -2.2 | -2.98 | -6.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 10-6 | 62.5 | 50.7 | 11.8 | +2.69 | 16.8 |  |  | keep collecting (16/30) |
| money_delta+pin_move | spread | 35-38 | 47.9 | 50.7 | -2.7 | -6.42 | -8.8 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 34-23 | 59.6 | 50.5 | 9.2 | +6.98 | 12.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 35-24 | 59.3 | 50.3 | 9.0 | +7.71 | 13.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 35-24 | 59.3 | 50.3 | 9.0 | +7.71 | 13.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.45 | 11.2 |  |  | keep collecting (22/30) |
| pin_rlm+sharp_gap | spread | 35-24 | 59.3 | 50.3 | 9.0 | +7.71 | 13.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 51.8 | 28.2 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 26-20 | 56.5 | 50.0 | 6.5 | +3.71 | 8.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 32-20 | 61.5 | 50.2 | 11.3 | +9.08 | 17.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 9-4 | 69.2 | 49.8 | 19.5 | +3.9 | 30.0 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | spread | 27-16 | 62.8 | 50.3 | 12.5 | +8.63 | 20.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 16-12 | 57.1 | 51.0 | 6.1 | +2.57 | 9.2 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | spread | 9-5 | 64.3 | 51.3 | 13.0 | +3.33 | 23.8 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | spread | 27-16 | 62.8 | 50.3 | 12.5 | +8.63 | 20.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 18-12 | 60.0 | 49.8 | 10.2 | +4.26 | 14.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 5-6 | 45.5 | 50.3 | -4.8 | -1.66 | -15.1 |  |  | keep collecting (11/30) |
| money_delta+money_moving | total | 135-115 | 54.0 | 50.2 | 3.8 | +9.0 | 3.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 136-114 | 54.4 | 50.2 | 4.2 | +10.91 | 4.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 422-421 | 50.1 | 50.0 | 0.0 | -36.52 | -4.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 175-177 | 49.7 | 50.3 | -0.5 | -15.23 | -4.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 40-30 | 57.1 | 49.9 | 7.2 | +5.61 | 8.0 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 64-53 | 54.7 | 49.8 | 4.9 | +3.33 | 2.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 55-43 | 56.1 | 50.0 | 6.2 | +6.29 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 33-31 | 51.6 | 49.9 | 1.6 | -1.62 | -2.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 57-49 | 53.8 | 49.9 | 3.8 | +1.82 | 1.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 55-44 | 55.6 | 50.0 | 5.6 | +5.29 | 5.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 180-191 | 48.5 | 49.8 | -1.3 | -28.67 | -7.7 |  |  | no edge shown yet |
| follow_move+money_moving | total | 243-242 | 50.1 | 50.1 | 0.0 | -20.13 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 194-207 | 48.4 | 50.0 | -1.7 | -29.83 | -7.4 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 98-91 | 51.9 | 50.0 | 1.9 | -2.76 | -1.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 245-244 | 50.1 | 50.1 | 0.0 | -20.32 | -4.2 |  |  | no edge shown yet |
| money_level+money_moving | total | 211-224 | 48.5 | 49.8 | -1.3 | -34.07 | -7.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 122-143 | 46.0 | 49.8 | -3.8 | -33.18 | -12.5 |  |  | DROP: below break-even |
| money_level+pin_value | total | 130-131 | 49.8 | 49.8 | 0.0 | -15.45 | -5.9 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 207-221 | 48.4 | 49.8 | -1.5 | -34.64 | -8.1 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 154-163 | 48.6 | 50.1 | -1.5 | -22.54 | -7.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 109-102 | 51.7 | 50.0 | 1.7 | -3.79 | -1.8 |  |  | no edge shown yet |
| pin_move+pin_value | total | 109-114 | 48.9 | 50.0 | -1.1 | -15.97 | -7.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 152-166 | 47.8 | 50.1 | -2.3 | -27.31 | -8.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | total | 109-106 | 50.7 | 50.0 | 0.7 | -7.87 | -3.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 94-85 | 52.5 | 50.2 | 2.3 | +1.34 | 0.7 |  |  | no edge shown yet |
| money_delta+pin_move | total | 59-57 | 50.9 | 50.2 | 0.6 | -2.79 | -2.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 58-51 | 53.2 | 50.3 | 2.9 | +2.48 | 2.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 82-84 | 49.4 | 50.2 | -0.8 | -8.23 | -5.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 147-126 | 53.8 | 50.2 | 3.6 | +9.03 | 3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 75-60 | 55.6 | 50.2 | 5.3 | +8.99 | 6.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 120-104 | 53.6 | 50.3 | 3.3 | +6.65 | 3.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 144-123 | 53.9 | 50.2 | 3.7 | +9.3 | 3.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 101-91 | 52.6 | 50.3 | 2.3 | +2.21 | 1.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 119-107 | 52.7 | 50.3 | 2.4 | +2.7 | 1.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 147-126 | 53.8 | 50.2 | 3.6 | +9.03 | 3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 20-6 | 76.9 | 50.2 | 26.7 | +12.15 | 46.7 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | total | 13-10 | 56.5 | 50.3 | 6.3 | +1.83 | 8.0 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | total | 15-5 | 75.0 | 50.2 | 24.8 | +8.52 | 42.6 |  |  | keep collecting (20/30) |
| money_delta+pin_value | total | 43-28 | 60.6 | 50.2 | 10.4 | +11.04 | 15.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 35-33 | 51.5 | 50.3 | 1.2 | -1.0 | -1.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 31-23 | 57.4 | 50.2 | 7.2 | +5.06 | 9.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 77-65 | 54.2 | 50.2 | 4.0 | +5.92 | 4.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 32-37 | 46.4 | 50.1 | -3.7 | -7.79 | -11.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 46-36 | 56.1 | 50.3 | 5.8 | +6.34 | 7.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 17-14 | 54.8 | 50.2 | 4.6 | +1.64 | 5.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 34-28 | 54.8 | 50.1 | 4.7 | +2.83 | 4.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 89-73 | 54.9 | 50.2 | 4.7 | +8.92 | 5.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 90-75 | 54.5 | 50.2 | 4.3 | +7.87 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 79-70 | 53.0 | 50.2 | 2.8 | +2.66 | 1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 77-65 | 54.2 | 50.2 | 4.0 | +5.92 | 4.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 90-75 | 54.5 | 50.2 | 4.3 | +7.87 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 50-48 | 51.0 | 50.3 | 0.8 | -1.92 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 8-5 | 61.5 | 50.2 | 11.3 | +2.25 | 17.3 |  |  | keep collecting (13/30) |
| pin_rlm+pin_value | total | 28-22 | 56.0 | 50.2 | 5.8 | +3.41 | 6.8 |  |  | no edge shown yet |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The engine was built by looking at these, so a strong record here is expected and proves nothing. n=699 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-37 | 45.6 | 35.9 | 9.7 | +10.5 | 15.4 | 0.15 | 42.6 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | both | 5-9 | 35.7 | 48.2 | -12.5 | -5.1 | -36.4 | 0.22 | 50.0 | keep collecting (14/30) |
| money_delta | both | 10-8 | 55.6 | 42.3 | 13.3 | +3.43 | 19.1 | -0.09 | 33.3 | keep collecting (18/30) |
| pin_rlm | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | both | 481-415 | 53.7 | 52.4 | 1.3 | -53.26 | -5.9 | 0.18 | 41.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | both | 30-18 | 62.5 | 38.5 | 24.0 | +20.45 | 42.6 | 0.37 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | both | 173-112 | 60.7 | 59.1 | 1.6 | -12.99 | -4.6 | -0.09 | 40.0 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 147-123 | 54.4 | 48.4 | 6.1 | +18.81 | 7.0 | 0.28 | 43.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 104-83 | 55.6 | 51.3 | 4.3 | -0.88 | -0.5 | 0.06 | 42.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | both | 51-49 | 51.0 | 48.4 | 2.6 | -3.69 | -3.7 | 0.09 | 37.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.0 | -31.0 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 225-293 | 43.4 | 47.2 | -3.8 | -60.45 | -11.7 | 0.38 | 45.2 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_level | both | 33-28 | 54.1 | 63.9 | -9.8 | -9.61 | -15.8 | 0.35 | 49.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 17-23 | 42.5 | 46.8 | -4.3 | -6.42 | -16.1 | 0.25 | 42.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | both | 20-28 | 41.7 | 46.6 | -5.0 | -10.7 | -22.3 | 0.38 | 47.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | both | 31-37 | 45.6 | 35.9 | 9.7 | +10.5 | 15.4 | 0.15 | 42.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 30-18 | 62.5 | 38.5 | 24.0 | +20.45 | 42.6 | 0.37 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 77-39 | 66.4 | 50.1 | 16.3 | +24.25 | 20.9 | 0.36 | 47.4 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 66-41 | 61.7 | 58.1 | 3.5 | -0.93 | -0.9 | -0.12 | 47.7 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_value | both | 11-9 | 55.0 | 49.9 | 5.1 | +0.81 | 4.0 | 0.4 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 9-6 | 60.0 | 49.9 | 10.1 | +1.88 | 12.5 | 0.27 | 33.3 | keep collecting (15/30) |
| rlm_quiet+rlm_ratio | both | 17-11 | 60.7 | 35.9 | 24.8 | +14.16 | 50.6 | -0.12 | 46.4 | keep collecting (28/30) |
| rlm_quiet+sharp_gap | both | 19-14 | 57.6 | 35.9 | 21.7 | +12.97 | 39.3 | -0.13 | 45.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | both | 30-18 | 62.5 | 38.5 | 24.0 | +20.45 | 42.6 | 0.37 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 99-61 | 61.9 | 55.7 | 6.1 | +4.1 | 2.6 | 0.16 | 43.8 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 62-49 | 55.9 | 48.9 | 6.9 | +4.94 | 4.4 | 0.22 | 45.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_level | both | 3-3 | 50.0 | 46.4 | 3.6 | +0.46 | 7.6 | 1.3 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | both | 9-8 | 52.9 | 41.8 | 11.1 | +2.53 | 14.9 | -0.1 | 35.3 | keep collecting (17/30) |
| money_delta+pin_value | both | 3-1 | 75.0 | 50.0 | 25.0 | +1.61 | 40.3 | 0.0 | 25.0 | keep collecting (4/30) |
| money_delta+sharp_gap | both | 7-6 | 53.8 | 41.1 | 12.7 | +2.78 | 21.4 | -0.13 | 46.2 | keep collecting (13/30) |
| pin_value+sharp_gap | both | 13-8 | 61.9 | 48.9 | 13.0 | +3.66 | 17.4 | -0.18 | 33.3 | keep collecting (21/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 32-42 | 43.2 | 51.2 | -8.0 | -16.02 | -21.6 | 0.74 | 55.4 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | both | 4-7 | 36.4 | 37.2 | -0.9 | -2.99 | -27.1 | 0.95 | 72.7 | keep collecting (11/30) |
| follow_move+pin_value | both | 20-18 | 52.6 | 48.9 | 3.7 | -0.59 | -1.6 | -0.11 | 28.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 42.2 | -25.5 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 26-46 | 36.1 | 45.3 | -9.2 | -11.29 | -15.7 | 0.84 | 48.6 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | both | 93-46 | 66.9 | 60.3 | 6.7 | -0.42 | -0.3 | 0.03 | 43.9 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 11-7 | 61.1 | 41.3 | 19.8 | +4.43 | 24.6 | 1.22 | 61.1 | keep collecting (18/30) |
| pin_value+rlm_ratio | both | 2-2 | 50.0 | 44.3 | 5.7 | -0.18 | -4.5 | -1.7 | 25.0 | keep collecting (4/30) |
| follow_move+money_moving | both | 54-30 | 64.3 | 53.2 | 11.1 | +8.83 | 10.5 | 0.31 | 51.2 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 3-0 | 100.0 | 49.1 | 50.9 | +2.61 | 87.1 | 0.0 | 0.0 | keep collecting (3/30) |
| follow_move+money_delta | both | 5-4 | 55.6 | 42.0 | 13.5 | +2.95 | 32.8 | 0.27 | 44.4 | keep collecting (9/30) |
| money_delta+rlm_quiet | both | 2-2 | 50.0 | 38.0 | 12.0 | +1.53 | 38.3 | -2.1 | 0.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | both | 11-11 | 50.0 | 36.1 | 13.9 | +3.87 | 17.6 | 0.26 | 40.9 | keep collecting (22/30) |
| money_moving+rlm_ratio | both | 12-8 | 60.0 | 40.8 | 19.2 | +6.66 | 33.3 | 0.16 | 45.0 | keep collecting (20/30) |
| consensus_gap+rlm_ratio | both | 4-4 | 50.0 | 38.5 | 11.5 | +0.09 | 1.1 | 0.69 | 62.5 | keep collecting (8/30) |
| pin_move+pin_value | both | 1-4 | 20.0 | 49.2 | -29.2 | -3.09 | -61.8 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | both | 5-3 | 62.5 | 52.4 | 10.1 | +0.9 | 11.2 | 0.42 | 62.5 | keep collecting (8/30) |
| consensus_gap+pin_move | both | 0-5 | 0.0 | 44.6 | -44.6 | -5.0 | -100.0 | 0.26 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | both | 2-2 | 50.0 | 55.7 | -5.7 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.1 | -51.1 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-1 | 66.7 | 49.8 | 16.8 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | both | 2-1 | 66.7 | 34.5 | 32.2 | +3.34 | 111.3 | 0.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 16-25 | 39.0 | 26.5 | 12.5 | +8.89 | 21.7 | -0.07 | 43.9 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.7 | 10.3 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 12-10 | 54.5 | 50.3 | 4.2 | +0.95 | 4.3 | 0.77 | 50.0 | keep collecting (22/30) |
| pin_move | moneyline | 2-3 | 40.0 | 45.3 | -5.3 | -1.87 | -37.4 | 0.02 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-4 | 20.0 | 49.7 | -29.7 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.14 | -3.5 | 0.25 | 50.0 | keep collecting (4/30) |
| money_delta | moneyline | 2-4 | 33.3 | 26.5 | 6.8 | +0.34 | 5.7 | -1.45 | 33.3 | keep collecting (6/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 7-3 | 70.0 | 50.2 | 19.8 | +3.26 | 32.6 | 0.6 | 30.0 | keep collecting (10/30) |
| pin_rlm | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | moneyline | 198-128 | 60.7 | 56.9 | 3.8 | -25.62 | -7.9 | 0.18 | 45.7 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 131-144 | 47.6 | 49.8 | -2.1 | -23.37 | -8.5 | 0.0 | 34.2 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 152-143 | 51.5 | 50.0 | 1.6 | -4.27 | -1.4 | 0.34 | 44.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 13-11 | 54.2 | 26.5 | 27.6 | +11.71 | 48.8 | 0.4 | 58.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.84 | 16.8 | -0.6 | 0.0 | keep collecting (5/30) |
| rlm_ratio | total | 14-5 | 73.7 | 50.4 | 23.3 | +7.9 | 41.6 | 0.58 | 52.6 | keep collecting (19/30) |
| money_level | moneyline | 99-39 | 71.7 | 69.1 | 2.7 | -7.07 | -5.1 | -0.22 | 44.9 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-17 | 51.4 | 49.5 | 2.0 | -0.78 | -2.2 | 0.91 | 51.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | total | 56-56 | 50.0 | 49.8 | 0.2 | -5.14 | -4.6 | -0.24 | 30.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 62-63 | 49.6 | 46.4 | 3.2 | +1.62 | 1.3 | 0.3 | 48.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 21-14 | 60.0 | 49.9 | 10.1 | +4.91 | 14.0 | 0.69 | 40.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 64-46 | 58.2 | 50.1 | 8.1 | +12.28 | 11.2 | 0.14 | 37.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 45-42 | 51.7 | 53.0 | -1.2 | -13.37 | -15.4 | -0.15 | 46.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 19-5 | 79.2 | 49.4 | 29.7 | +12.09 | 50.4 | 0.38 | 45.8 | keep collecting (24/30) |
| money_moving | total | 40-36 | 52.6 | 50.0 | 2.6 | +0.41 | 0.5 | 0.21 | 36.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | moneyline | 2-6 | 25.0 | 32.4 | -7.4 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| pin_value | spread | 25-20 | 55.6 | 49.6 | 6.0 | +1.99 | 4.4 | 0.24 | 37.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 24-23 | 51.1 | 50.0 | 1.1 | -1.38 | -2.9 | -0.02 | 34.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 91-167 | 35.3 | 44.7 | -9.5 | -53.07 | -20.6 | 0.15 | 42.2 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 66-61 | 52.0 | 49.3 | 2.6 | -3.34 | -2.6 | 0.37 | 41.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 68-65 | 51.1 | 49.9 | 1.2 | -4.04 | -3.0 | 0.85 | 54.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | moneyline | 47-19 | 71.2 | 64.2 | 7.0 | -1.07 | -1.6 | 0.04 | 53.0 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+follow_move | moneyline | 11-22 | 33.3 | 53.6 | -20.2 | -14.69 | -44.5 | 0.2 | 54.5 | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 32.4 | -7.4 | -4.31 | -53.8 | -0.08 | 50.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-5 | 16.7 | 26.5 | -9.9 | -3.68 | -61.3 | 1.07 | 83.3 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.8 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 16-25 | 39.0 | 26.5 | 12.5 | +8.89 | 21.7 | -0.07 | 43.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 31-13 | 70.5 | 70.3 | 0.2 | -4.88 | -11.1 | -0.65 | 50.0 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 15-37 | 28.8 | 43.7 | -14.8 | -12.03 | -23.1 | 0.86 | 50.0 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 60-16 | 78.9 | 69.2 | 9.8 | -0.41 | -0.5 | -0.24 | 46.1 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 29-13 | 69.0 | 56.7 | 12.3 | +2.95 | 7.0 | 0.07 | 52.4 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 24-19 | 55.8 | 70.2 | -14.4 | -8.46 | -19.7 | 0.12 | 48.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+sharp_gap | moneyline | 37-18 | 67.3 | 50.4 | 16.8 | +8.83 | 16.1 | 0.22 | 52.7 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 23-26 | 46.9 | 47.6 | -0.7 | -7.51 | -15.3 | 0.02 | 51.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-21 | 27.6 | 46.0 | -18.4 | -12.26 | -42.3 | 0.24 | 48.3 | keep collecting (29/30) |
| follow_move+rlm_ratio | moneyline | 13-11 | 54.2 | 26.5 | 27.6 | +11.71 | 48.8 | 0.4 | 58.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 9-8 | 52.9 | 26.5 | 26.4 | +9.84 | 57.9 | -0.25 | 47.1 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | moneyline | 9-11 | 45.0 | 26.5 | 18.5 | +6.84 | 34.2 | -0.41 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 13-11 | 54.2 | 26.5 | 27.6 | +11.71 | 48.8 | 0.4 | 58.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -1.68 | -42.0 | 1.12 | 75.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | moneyline | 5-8 | 38.5 | 26.5 | 11.9 | +1.49 | 11.5 | 0.36 | 46.2 | keep collecting (13/30) |
| money_moving+rlm_ratio | moneyline | 4-4 | 50.0 | 26.5 | 23.5 | +3.22 | 40.2 | 0.16 | 50.0 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 26.5 | 6.8 | +0.34 | 5.7 | -1.45 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-3 | 40.0 | 26.5 | 13.5 | +1.34 | 26.8 | -1.74 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_move | moneyline | 0-3 | 0.0 | 42.2 | -42.2 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 2-1 | 66.7 | 57.8 | 8.8 | +0.13 | 4.3 | 0.13 | 66.7 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 2-1 | 66.7 | 57.8 | 8.8 | +0.13 | 4.3 | 0.13 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.13 | 56.5 | -0.1 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 4-3 | 57.1 | 26.5 | 30.6 | +1.87 | 26.7 | 2.0 | 85.7 | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 26.5 | 40.1 | +3.34 | 111.3 | -1.53 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | +1.7 | 85.0 | -4.2 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | moneyline | 2-0 | 100.0 | 26.5 | 73.5 | +4.34 | 217.0 | 0.3 | 50.0 | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.64 | 164.0 | 3.8 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 48.3 | -2.8 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 48.3 | 35.1 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 11-8 | 57.9 | 49.0 | 8.9 | +1.43 | 7.6 | 0.47 | 47.4 | keep collecting (19/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.7 | 10.3 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.84 | 16.8 | -0.6 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-6 | 62.5 | 49.1 | 13.4 | +3.09 | 19.3 | 0.62 | 37.5 | keep collecting (16/30) |
| money_level+money_moving | spread | 11-5 | 68.8 | 49.1 | 19.6 | +5.03 | 31.4 | 1.0 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 49.3 | -6.4 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-2 | 66.7 | 49.4 | 17.2 | +1.41 | 23.5 | 0.5 | 50.0 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.84 | 16.8 | -0.6 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 15-11 | 57.7 | 49.5 | 8.2 | +2.53 | 9.7 | 1.04 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 11-3 | 78.6 | 49.5 | 29.1 | +6.94 | 49.6 | 0.64 | 50.0 | keep collecting (14/30) |
| pin_value+sharp_gap | spread | 2-1 | 66.7 | 49.4 | 17.2 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 9-12 | 42.9 | 48.8 | -5.9 | -4.2 | -20.0 | 0.9 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 48.3 | 14.2 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 11-9 | 55.0 | 49.0 | 6.0 | +1.04 | 5.2 | 0.7 | 45.0 | keep collecting (20/30) |
| follow_move+pin_value | spread | 12-7 | 63.2 | 49.2 | 14.0 | +3.45 | 18.2 | 0.26 | 31.6 | keep collecting (19/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-2 | 81.8 | 48.6 | 33.2 | +6.22 | 56.6 | 0.36 | 45.5 | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.93 | 31.1 | 0.0 | 0.0 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | spread | 1-3 | 25.0 | 49.1 | -24.1 | -2.09 | -52.3 | 0.25 | 25.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 0-2 | 0.0 | 48.3 | -48.3 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 48.3 | -14.9 | -1.09 | -36.4 | 0.33 | 33.3 | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 12-10 | 54.5 | 50.3 | 4.2 | +0.95 | 4.3 | 0.77 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 24-23 | 51.1 | 49.8 | 1.2 | -1.08 | -2.3 | 0.0 | 38.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | total | 37-31 | 54.4 | 49.9 | 4.5 | +2.65 | 3.9 | -0.06 | 33.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 28-20 | 58.3 | 50.1 | 8.2 | +5.5 | 11.5 | 0.29 | 37.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-5 | 61.5 | 50.2 | 11.3 | +2.23 | 17.2 | 0.23 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 5-4 | 55.6 | 50.2 | 5.4 | +0.47 | 5.2 | 0.11 | 22.2 | keep collecting (9/30) |
| pin_value+sharp_gap | total | 11-6 | 64.7 | 50.1 | 14.6 | +3.92 | 23.1 | -0.06 | 29.4 | keep collecting (17/30) |
| follow_move+money_level | total | 22-21 | 51.2 | 49.8 | 1.4 | -1.06 | -2.5 | 0.19 | 39.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | total | 7-9 | 43.8 | 49.9 | -6.2 | -2.75 | -17.2 | -0.31 | 25.0 | keep collecting (16/30) |
| follow_move+rlm_ratio | total | 14-5 | 73.7 | 50.4 | 23.3 | +7.9 | 41.6 | 0.58 | 52.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 30-15 | 66.7 | 50.1 | 16.6 | +12.33 | 27.4 | 0.44 | 44.4 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 5-3 | 62.5 | 50.4 | 12.1 | +1.63 | 20.4 | 1.0 | 62.5 | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.82 | 27.3 | -0.67 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | total | 14-5 | 73.7 | 50.4 | 23.3 | +7.9 | 41.6 | 0.58 | 52.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 16-15 | 51.6 | 50.0 | 1.6 | -0.35 | -1.1 | 0.61 | 51.6 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | total | 4-3 | 57.1 | 49.8 | 7.4 | +0.53 | 7.5 | -0.43 | 14.3 | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.53 | 50.5 | -0.4 | 0.0 | keep collecting (5/30) |
| consensus_gap+pin_value | total | 7-14 | 33.3 | 49.9 | -16.5 | -7.83 | -37.3 | 0.48 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | total | 6-6 | 50.0 | 50.2 | -0.2 | -0.58 | -4.8 | -0.08 | 25.0 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 6-4 | 60.0 | 50.3 | 9.7 | +1.58 | 15.8 | 0.4 | 50.0 | keep collecting (10/30) |
| consensus_gap+follow_move | total | 12-8 | 60.0 | 49.9 | 10.1 | +2.88 | 14.4 | 1.45 | 65.0 | keep collecting (20/30) |
| consensus_gap+money_delta | total | 2-0 | 100.0 | 49.5 | 50.5 | +1.78 | 88.9 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | total | 2-3 | 40.0 | 50.1 | -10.1 | -1.22 | -24.4 | 1.4 | 60.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 6-3 | 66.7 | 50.2 | 16.5 | +2.35 | 26.1 | 0.67 | 33.3 | keep collecting (9/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 5-2 | 71.4 | 50.1 | 21.4 | +2.44 | 34.9 | 0.86 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 4-3 | 57.1 | 50.4 | 6.8 | +0.64 | 9.1 | 0.43 | 42.9 | keep collecting (7/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 7-2 | 77.8 | 50.4 | 27.4 | +4.41 | 49.0 | 0.44 | 55.6 | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 9-2 | 81.8 | 50.4 | 31.4 | +6.22 | 56.6 | 0.64 | 54.5 | keep collecting (11/30) |
| money_delta+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | 0.75 | 50.0 | keep collecting (4/30) |
| follow_move+pin_move | total | 2-0 | 100.0 | 50.5 | 49.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.5 | -0.5 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 3-1 | 75.0 | 50.5 | 24.5 | +1.77 | 44.2 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | both | 501-517 | 49.2 | 49.9 | -0.7 | -45.09 | -4.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | both | 322-432 | 42.7 | 43.9 | -1.2 | -59.46 | -7.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | both | 872-776 | 52.9 | 52.0 | 0.9 | -89.52 | -5.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | both | 1101-824 | 57.2 | 55.6 | 1.6 | -75.17 | -3.9 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 863-994 | 46.5 | 47.5 | -1.0 | -120.3 | -6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | both | 863-995 | 46.4 | 47.8 | -1.3 | -129.82 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | both | 362-366 | 49.7 | 47.9 | 1.9 | +3.96 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 334-456 | 42.3 | 47.1 | -4.8 | -92.55 | -11.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | both | 129-127 | 50.4 | 51.2 | -0.8 | -13.45 | -5.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 150-245 | 38.0 | 44.2 | -6.2 | -33.19 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | both | 84-88 | 48.8 | 50.6 | -1.7 | +0.72 | 0.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | both | 23-42 | 35.4 | 36.6 | -1.2 | +7.03 | 10.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_value | both | 138-148 | 48.3 | 45.5 | 2.7 | +6.96 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | both | 25-43 | 36.8 | 39.6 | -2.8 | -1.66 | -2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+sharp_gap | both | 149-249 | 37.4 | 43.6 | -6.2 | -34.18 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_moving | both | 468-494 | 48.6 | 49.5 | -0.8 | -63.33 | -6.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_move | both | 361-364 | 49.8 | 50.3 | -0.5 | -36.17 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | both | 127-122 | 51.0 | 49.0 | 2.0 | -8.87 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 473-491 | 49.1 | 49.3 | -0.2 | -53.21 | -5.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_move | both | 303-342 | 47.0 | 48.6 | -1.6 | -34.53 | -5.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | both | 135-163 | 45.3 | 42.0 | 3.3 | +21.16 | 7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_value | both | 160-187 | 46.1 | 47.2 | -1.1 | -13.51 | -3.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_ratio | both | 195-221 | 46.9 | 44.6 | 2.2 | +3.18 | 0.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+sharp_gap | both | 827-955 | 46.4 | 47.5 | -1.1 | -112.79 | -6.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | both | 130-139 | 48.3 | 44.1 | 4.2 | +18.34 | 6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | both | 160-161 | 49.8 | 49.0 | 0.8 | -7.39 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | both | 117-116 | 50.2 | 45.7 | 4.5 | +11.09 | 4.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | both | 310-342 | 47.5 | 48.5 | -1.0 | -28.29 | -4.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+pin_value | both | 40-42 | 48.8 | 45.7 | 3.1 | +11.58 | 14.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 38-33 | 53.5 | 48.7 | 4.8 | +1.73 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | both | 162-188 | 46.3 | 47.2 | -0.9 | -12.71 | -3.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio+sharp_gap | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 153-181 | 45.8 | 46.0 | -0.2 | -23.36 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+money_moving | both | 604-541 | 52.8 | 52.4 | 0.3 | -51.41 | -4.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | both | 596-532 | 52.8 | 52.2 | 0.6 | -43.04 | -3.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | both | 571-405 | 58.5 | 56.7 | 1.8 | -46.23 | -4.7 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 95-82 | 53.7 | 48.5 | 5.2 | +9.68 | 5.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 206-170 | 54.8 | 57.9 | -3.1 | -25.57 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | both | 295-277 | 51.6 | 53.1 | -1.5 | -35.06 | -6.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | both | 178-162 | 52.4 | 49.9 | 2.5 | -7.27 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-47 | 28.8 | 36.2 | -7.4 | -9.07 | -13.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 103-154 | 40.1 | 42.0 | -2.0 | -17.93 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_moving | both | 231-340 | 40.5 | 42.4 | -2.0 | -51.37 | -9.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_delta | both | 42-112 | 27.3 | 36.5 | -9.2 | -32.77 | -21.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | both | 118-115 | 50.6 | 46.9 | 3.7 | +8.47 | 3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | both | 70-73 | 49.0 | 47.0 | 2.0 | -5.75 | -4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | both | 228-335 | 40.5 | 42.4 | -1.9 | -49.54 | -8.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 82-124 | 39.8 | 40.4 | -0.6 | -7.69 | -3.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_quiet | both | 95-152 | 38.5 | 41.9 | -3.4 | -21.83 | -8.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_quiet | both | 50-90 | 35.7 | 42.8 | -7.1 | -30.59 | -21.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | both | 90-113 | 44.3 | 44.2 | 0.2 | -8.46 | -4.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | both | 43-66 | 39.4 | 40.8 | -1.4 | -10.64 | -9.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 119-145 | 45.1 | 46.4 | -1.3 | -15.02 | -5.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_rlm | both | 63-46 | 57.8 | 46.6 | 11.2 | +16.25 | 14.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_rlm | both | 82-100 | 45.1 | 42.1 | 2.9 | +6.43 | 3.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | both | 111-119 | 48.3 | 45.1 | 3.2 | +0.1 | 0.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 24-37 | 39.3 | 47.4 | -8.0 | -14.58 | -23.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet | spread | 47-47 | 50.0 | 50.6 | -0.6 | -3.47 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | total | 88-108 | 44.9 | 50.2 | -5.3 | -27.36 | -14.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | moneyline | 104-106 | 49.5 | 48.9 | 0.6 | +3.83 | 1.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | spread | 195-216 | 47.4 | 50.1 | -2.7 | -38.32 | -9.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | total | 202-195 | 50.9 | 50.1 | 0.8 | -10.61 | -2.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | moneyline | 50-169 | 22.8 | 28.0 | -5.2 | -44.72 | -20.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | spread | 125-128 | 49.4 | 50.6 | -1.2 | -14.21 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | total | 147-135 | 52.1 | 50.3 | 1.9 | -0.52 | -0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | moneyline | 321-205 | 61.0 | 56.5 | 4.5 | -20.13 | -3.8 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 250-266 | 48.4 | 49.7 | -1.2 | -38.95 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 301-305 | 49.7 | 50.0 | -0.4 | -30.45 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | moneyline | 423-160 | 72.6 | 69.1 | 3.4 | -24.77 | -4.2 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 320-335 | 48.9 | 49.4 | -0.6 | -46.44 | -7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | total | 358-329 | 52.1 | 49.9 | 2.2 | -3.96 | -0.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 206-331 | 38.4 | 41.6 | -3.2 | -53.65 | -10.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | spread | 329-318 | 50.9 | 49.7 | 1.1 | -21.13 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 328-345 | 48.7 | 50.1 | -1.4 | -45.52 | -6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | moneyline | 214-321 | 40.0 | 42.6 | -2.6 | -44.6 | -8.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | spread | 326-321 | 50.4 | 49.7 | 0.7 | -27.01 | -4.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | total | 323-353 | 47.8 | 50.1 | -2.3 | -58.21 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | moneyline | 18-55 | 24.7 | 30.4 | -5.7 | +9.87 | 13.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | spread | 163-150 | 52.1 | 49.7 | 2.4 | -7.73 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 181-161 | 52.9 | 49.9 | 3.0 | +1.82 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 141-279 | 33.6 | 44.9 | -11.3 | -83.94 | -20.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 86-75 | 53.4 | 49.4 | 4.0 | -1.7 | -1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 107-102 | 51.2 | 49.8 | 1.4 | -6.91 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 148-84 | 63.8 | 63.2 | 0.6 | -7.24 | -3.1 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 139-82 | 62.9 | 62.6 | 0.3 | -6.86 | -3.1 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 192-307 | 38.5 | 41.5 | -3.0 | -40.89 | -8.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | moneyline | 52-67 | 43.7 | 53.4 | -9.7 | -20.43 | -17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-36 | 16.3 | 28.7 | -12.4 | -8.64 | -20.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 96-68 | 58.5 | 68.9 | -10.4 | -19.37 | -11.8 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 55-157 | 25.9 | 39.6 | -13.6 | -27.75 | -13.1 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.6 pts from its base (39.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 250-79 | 76.0 | 70.6 | 5.4 | -11.21 | -3.4 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 106-109 | 49.3 | 48.4 | 0.9 | -7.16 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | moneyline | 47-152 | 23.6 | 27.7 | -4.1 | -30.69 | -15.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+sharp_gap | moneyline | 45-151 | 23.0 | 27.7 | -4.8 | -31.88 | -16.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 53-162 | 24.7 | 38.5 | -13.9 | -30.63 | -14.2 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.9 pts from its base (38.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | moneyline | 103-108 | 48.8 | 47.4 | 1.4 | -6.58 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 25-67 | 27.2 | 27.5 | -0.4 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 26-68 | 27.7 | 27.5 | 0.1 | -2.41 | -2.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | moneyline | 28-38 | 42.4 | 52.1 | -9.7 | +1.93 | 2.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 10-31 | 24.4 | 28.8 | -4.4 | +6.65 | 16.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 4-30 | 11.8 | 29.3 | -17.5 | -7.04 | -20.7 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | moneyline | 84-68 | 55.3 | 51.2 | 4.0 | +7.19 | 4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 47-66 | 41.6 | 41.9 | -0.3 | +8.53 | 7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | moneyline | 38-75 | 33.6 | 28.2 | 5.4 | +20.41 | 18.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 38-76 | 33.3 | 29.8 | 3.5 | +4.86 | 4.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | moneyline | 28-49 | 36.4 | 28.3 | 8.0 | +15.03 | 19.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 24-33 | 42.1 | 28.2 | 13.9 | +10.71 | 18.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 22-31 | 41.5 | 30.1 | 11.4 | +9.12 | 17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+sharp_gap | moneyline | 47-67 | 41.2 | 41.3 | -0.1 | +7.35 | 6.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 15-33 | 31.2 | 28.5 | 2.8 | -3.34 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 25-65 | 27.8 | 27.6 | 0.2 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 11-84 | 11.6 | 28.0 | -16.4 | -31.62 | -33.3 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 13-45 | 22.4 | 29.8 | -7.3 | +1.38 | 2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_move | moneyline | 16-37 | 30.2 | 30.1 | 0.1 | -1.16 | -2.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_rlm | moneyline | 22-47 | 31.9 | 28.6 | 3.3 | +4.63 | 6.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_value | moneyline | 2-18 | 10.0 | 26.5 | -16.5 | -11.18 | -55.9 |  |  | keep collecting (20/30) |
| money_moving+pin_value | moneyline | 10-33 | 23.3 | 29.8 | -6.5 | +8.44 | 19.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_value | moneyline | 6-10 | 37.5 | 32.4 | 5.1 | +6.27 | 39.2 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | moneyline | 5-11 | 31.2 | 26.5 | 4.7 | +11.07 | 69.2 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | moneyline | 10-35 | 22.2 | 29.7 | -7.4 | +6.44 | 14.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_delta | moneyline | 24-47 | 33.8 | 30.5 | 3.3 | -6.89 | -9.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | moneyline | 14-24 | 36.8 | 30.2 | 6.6 | +5.11 | 13.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 22-38 | 36.7 | 30.4 | 6.2 | +0.2 | 0.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | moneyline | 67-43 | 60.9 | 66.6 | -5.7 | -7.77 | -7.1 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 11-10 | 52.4 | 31.0 | 21.4 | +4.77 | 22.7 |  |  | keep collecting (21/30) |
| money_level+rlm_ratio | moneyline | 13-11 | 54.2 | 38.3 | 15.9 | +6.1 | 25.4 |  |  | keep collecting (24/30) |
| money_delta+rlm_quiet | moneyline | 16-35 | 31.4 | 29.3 | 2.1 | -6.75 | -13.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | moneyline | 5-2 | 71.4 | 66.8 | 4.7 | +0.68 | 9.7 |  |  | keep collecting (7/30) |
| follow_move+pin_value | moneyline | 2-7 | 22.2 | 31.7 | -9.5 | -4.79 | -53.3 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 26.5 | -12.2 | -4.48 | -64.0 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -1.48 | -37.0 |  |  | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 34-27 | 55.7 | 48.9 | 6.8 | +1.9 | 3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | spread | 48-42 | 53.3 | 49.2 | 4.1 | -1.14 | -1.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | spread | 25-28 | 47.2 | 49.4 | -2.2 | -6.73 | -12.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.49 | -8.1 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 61-45 | 57.5 | 49.3 | 8.2 | +6.78 | 6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.67 | -8.3 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 47-42 | 52.8 | 49.4 | 3.4 | -2.03 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | spread | 160-163 | 49.5 | 49.5 | 0.1 | -18.3 | -5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_move | spread | 123-141 | 46.6 | 49.9 | -3.3 | -28.95 | -11.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_rlm | spread | 19-20 | 48.7 | 50.6 | -1.9 | -2.65 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | spread | 56-51 | 52.3 | 49.2 | 3.1 | -2.23 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 161-162 | 49.8 | 49.5 | 0.4 | -16.17 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_move | spread | 117-131 | 47.2 | 49.9 | -2.7 | -25.0 | -10.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | spread | 23-24 | 48.9 | 50.7 | -1.8 | -3.04 | -6.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | spread | 80-80 | 50.0 | 49.4 | 0.6 | -11.0 | -6.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | spread | 40-43 | 48.2 | 50.1 | -1.9 | -6.79 | -8.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | spread | 321-313 | 50.6 | 49.7 | 0.9 | -23.51 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 73-81 | 47.4 | 49.8 | -2.4 | -16.7 | -10.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | spread | 22-27 | 44.9 | 50.5 | -5.6 | -6.94 | -14.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | spread | 120-131 | 47.8 | 49.9 | -2.1 | -22.27 | -8.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+pin_value | spread | 7-10 | 41.2 | 50.5 | -9.3 | -3.88 | -22.8 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | spread | 19-20 | 48.7 | 50.6 | -1.9 | -2.65 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 7-8 | 46.7 | 49.7 | -3.0 | -2.01 | -13.4 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 80-80 | 50.0 | 49.5 | 0.5 | -11.06 | -6.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 153-166 | 48.0 | 49.3 | -1.3 | -27.74 | -8.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+rlm_ratio | spread | 21-28 | 42.9 | 49.9 | -7.0 | -9.13 | -18.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | spread | 251-249 | 50.2 | 49.5 | 0.7 | -22.89 | -4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | spread | 57-47 | 54.8 | 49.1 | 5.7 | +1.72 | 1.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | spread | 250-250 | 50.0 | 49.4 | 0.6 | -24.81 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | spread | 107-130 | 45.1 | 49.7 | -4.5 | -33.49 | -14.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | spread | 87-88 | 49.7 | 49.3 | 0.5 | -12.92 | -7.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | spread | 14-14 | 50.0 | 50.4 | -0.4 | -2.09 | -7.5 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 38-49 | 43.7 | 50.2 | -6.5 | -14.62 | -16.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | spread | 41-41 | 50.0 | 50.0 | -0.0 | -4.08 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | spread | 70-77 | 47.6 | 50.3 | -2.7 | -13.85 | -9.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | spread | 33-27 | 55.0 | 50.4 | 4.6 | +1.79 | 3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | spread | 69-75 | 47.9 | 50.3 | -2.4 | -12.83 | -8.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | spread | 47-47 | 50.0 | 50.6 | -0.6 | -3.47 | -3.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 15-5 | 75.0 | 50.7 | 24.3 | +8.68 | 43.4 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | spread | 23-12 | 65.7 | 50.7 | 15.0 | +9.07 | 25.9 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 14-11 | 56.0 | 50.3 | 5.7 | +1.57 | 6.3 |  |  | keep collecting (25/30) |
| money_delta+pin_move | spread | 36-47 | 43.4 | 50.7 | -7.3 | -14.09 | -17.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | spread | 16-27 | 37.2 | 50.0 | -12.8 | -12.78 | -29.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 13-17 | 43.3 | 50.6 | -7.2 | -5.31 | -17.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_quiet | spread | 14-19 | 42.4 | 50.8 | -8.4 | -6.07 | -18.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | spread | 22-12 | 64.7 | 50.7 | 14.0 | +8.12 | 23.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | spread | 26-23 | 53.1 | 50.8 | 2.3 | +1.15 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 51.3 | 15.3 | +2.56 | 28.4 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | spread | 2-3 | 40.0 | 50.3 | -10.3 | -1.33 | -26.7 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.52 | -6.5 |  |  | keep collecting (8/30) |
| follow_move+money_delta | total | 91-85 | 51.7 | 50.3 | 1.5 | -1.85 | -1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | total | 206-207 | 49.9 | 50.0 | -0.1 | -19.36 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | total | 206-201 | 50.6 | 50.0 | 0.6 | -13.29 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 314-335 | 48.4 | 50.1 | -1.7 | -48.4 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_level | total | 53-55 | 49.1 | 49.6 | -0.6 | -7.92 | -7.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | total | 31-22 | 58.5 | 49.8 | 8.7 | +5.52 | 10.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | total | 64-58 | 52.5 | 49.7 | 2.7 | -1.2 | -1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | total | 202-222 | 47.6 | 50.1 | -2.4 | -37.87 | -8.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | total | 209-221 | 48.6 | 50.1 | -1.5 | -30.47 | -7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | total | 121-104 | 53.8 | 50.0 | 3.8 | +6.2 | 2.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | total | 86-72 | 54.4 | 49.8 | 4.7 | +4.97 | 3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | total | 81-70 | 53.6 | 50.0 | 3.6 | +3.04 | 2.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | total | 88-108 | 44.9 | 50.2 | -5.3 | -27.36 | -14.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 139-145 | 48.9 | 50.2 | -1.2 | -18.06 | -6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+sharp_gap | total | 54-74 | 42.2 | 50.3 | -8.1 | -24.59 | -19.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_moving | total | 114-111 | 50.7 | 50.3 | 0.4 | -6.83 | -3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | total | 168-160 | 51.2 | 49.9 | 1.3 | -7.29 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | total | 69-64 | 51.9 | 50.0 | 1.9 | -1.84 | -1.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | total | 70-74 | 48.6 | 50.0 | -1.4 | -10.95 | -7.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | total | 72-73 | 49.7 | 50.0 | -0.4 | -8.09 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | total | 47-46 | 50.5 | 49.8 | 0.8 | -4.31 | -4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | total | 49-45 | 52.1 | 49.8 | 2.3 | -1.52 | -1.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | total | 43-33 | 56.6 | 49.7 | 6.9 | +5.08 | 6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | total | 17-14 | 54.8 | 50.0 | 4.9 | +0.94 | 3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | total | 10-8 | 55.6 | 50.1 | 5.5 | +0.9 | 5.0 |  |  | keep collecting (18/30) |
| money_delta+rlm_quiet | total | 20-36 | 35.7 | 50.4 | -14.7 | -17.76 | -31.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+sharp_gap | total | 114-109 | 51.1 | 50.3 | 0.8 | -4.82 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | total | 48-73 | 39.7 | 50.3 | -10.6 | -29.08 | -24.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 63-50 | 55.8 | 50.2 | 5.5 | +7.44 | 6.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_move | total | 67-61 | 52.3 | 50.3 | 2.0 | +0.23 | 0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | total | 143-144 | 49.8 | 50.2 | -0.3 | -13.37 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_move | total | 154-155 | 49.8 | 50.1 | -0.3 | -14.42 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | total | 19-27 | 41.3 | 50.2 | -8.9 | -9.58 | -20.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_rlm | total | 10-8 | 55.6 | 49.9 | 5.6 | +0.87 | 4.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | total | 17-9 | 65.4 | 49.8 | 15.5 | +6.04 | 23.2 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | total | 65-57 | 53.3 | 50.3 | 3.0 | +2.75 | 2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 38-25 | 60.3 | 50.3 | 10.0 | +9.91 | 15.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+rlm_ratio | total | 61-43 | 58.7 | 50.2 | 8.4 | +12.72 | 12.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_rlm | total | 74-64 | 53.6 | 50.3 | 3.3 | +3.79 | 2.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | total | 117-102 | 53.4 | 50.3 | 3.1 | +5.11 | 2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 73-58 | 55.7 | 50.3 | 5.4 | +8.92 | 6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+pin_value | total | 28-21 | 57.1 | 50.2 | 6.9 | +4.4 | 9.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | total | 65-57 | 53.3 | 50.3 | 3.0 | +2.75 | 2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 30-22 | 57.7 | 50.2 | 7.5 | +5.22 | 10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 47-36 | 56.6 | 50.4 | 6.2 | +7.11 | 8.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | total | 73-54 | 57.5 | 50.3 | 7.2 | +12.68 | 10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | total | 35-28 | 55.6 | 50.2 | 5.4 | +3.64 | 5.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | total | 40-57 | 41.2 | 50.2 | -9.0 | -20.32 | -20.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | total | 22-30 | 42.3 | 50.4 | -8.1 | -9.86 | -19.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+rlm_ratio | total | 42-54 | 43.8 | 50.4 | -6.6 | -15.5 | -16.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

# Pooled (fit + forward together)

Kept for continuity. **Contaminated** — it mixes the games the engine was built
on with the games testing it. Use the forward table for any decision.

## EARLY  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 70-90 | 43.8 | 37.8 | 6.0 | +25.72 | 16.1 | 0.39 | 43.1 | DROP: below break-even |
| pin_move | both | 24-38 | 38.7 | 50.8 | -12.1 | -15.78 | -25.4 | 0.35 | 45.2 | DROP: below break-even |
| money_delta | both | 15-14 | 51.7 | 40.2 | 11.5 | +4.9 | 16.9 | 0.79 | 51.7 | keep collecting (29/30) |
| pin_rlm | both | 2-6 | 25.0 | 36.0 | -11.0 | -4.07 | -50.9 | -1.06 | 37.5 | keep collecting (8/30) |
| follow_move | both | 1277-1147 | 52.7 | 50.7 | 2.0 | -75.93 | -3.1 | 0.12 | 40.2 | no edge shown yet |
| rlm_ratio | both | 48-41 | 53.9 | 39.4 | 14.5 | +38.41 | 43.2 | 0.4 | 50.6 | no edge shown yet |
| money_level | both | 299-198 | 60.2 | 58.4 | 1.7 | -25.17 | -5.1 | -0.17 | 38.4 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 247-212 | 53.8 | 48.8 | 5.0 | +36.19 | 7.9 | 0.22 | 42.3 | no edge shown yet |
| money_moving | both | 190-140 | 57.6 | 50.5 | 7.1 | +35.9 | 10.9 | 0.16 | 42.7 | PROMOTE: beats break-even and its own base rate |
| pin_value | both | 86-87 | 49.7 | 49.0 | 0.7 | -10.69 | -6.2 | 0.1 | 37.0 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.3 | -34.6 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 633-662 | 48.9 | 50.5 | -1.6 | -100.28 | -7.7 | 0.41 | 45.6 | DROP: below break-even |
| consensus_gap+money_level | both | 72-50 | 59.0 | 63.2 | -4.1 | -10.78 | -8.8 | -0.02 | 40.2 | no edge shown yet |
| consensus_gap+money_moving | both | 33-32 | 50.8 | 49.1 | 1.7 | +3.92 | 6.0 | 0.47 | 46.2 | no edge shown yet |
| consensus_gap+pin_value | both | 36-37 | 49.3 | 47.2 | 2.1 | -5.71 | -7.8 | 0.23 | 42.5 | no edge shown yet |
| follow_move+rlm_quiet | both | 70-90 | 43.8 | 37.8 | 6.0 | +25.72 | 16.1 | 0.39 | 43.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 48-41 | 53.9 | 39.4 | 14.5 | +38.41 | 43.2 | 0.4 | 50.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 123-75 | 62.1 | 49.3 | 12.8 | +45.52 | 23.0 | 0.4 | 44.9 | !! CHECK: follow_move+sharp_gap early both all sits +12.8 pts from its base (49.3%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 114-63 | 64.4 | 57.0 | 7.4 | +7.82 | 4.4 | -0.02 | 44.6 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 17-13 | 56.7 | 50.4 | 6.3 | +2.12 | 7.1 | 0.39 | 40.0 | no edge shown yet |
| money_moving+pin_value | both | 15-8 | 65.2 | 50.8 | 14.4 | +5.27 | 22.9 | 0.38 | 43.5 | keep collecting (23/30) |
| rlm_quiet+rlm_ratio | both | 29-26 | 52.7 | 36.6 | 16.1 | +34.26 | 62.3 | 0.03 | 45.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 33-33 | 50.0 | 37.5 | 12.5 | +30.94 | 46.9 | 0.15 | 43.9 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 48-41 | 53.9 | 39.4 | 14.5 | +38.41 | 43.2 | 0.4 | 50.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 170-109 | 60.9 | 55.4 | 5.5 | +2.57 | 0.9 | 0.04 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 117-86 | 57.6 | 48.2 | 9.5 | +41.14 | 20.3 | 0.31 | 44.8 | no edge shown yet |
| money_delta+money_level | both | 5-6 | 45.5 | 44.1 | 1.3 | -0.63 | -5.8 | 1.32 | 72.7 | keep collecting (11/30) |
| money_delta+money_moving | both | 14-14 | 50.0 | 39.8 | 10.2 | +3.99 | 14.3 | 0.81 | 53.6 | keep collecting (28/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.1 | 29.9 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 12-12 | 50.0 | 39.1 | 10.9 | +4.25 | 17.7 | 0.95 | 62.5 | keep collecting (24/30) |
| pin_value+sharp_gap | both | 17-14 | 54.8 | 49.9 | 4.9 | +1.16 | 3.7 | 0.06 | 35.5 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 97-79 | 55.1 | 54.1 | 1.0 | +1.31 | 0.7 | 0.89 | 55.1 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.4 | 9.6 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 30-27 | 52.6 | 49.2 | 3.5 | -0.56 | -1.0 | -0.23 | 24.6 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-6 | 25.0 | 44.5 | -19.5 | -4.26 | -53.2 | -0.47 | 25.0 | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 52-69 | 43.0 | 49.1 | -6.1 | -9.73 | -8.0 | 0.48 | 43.8 | DROP: below break-even |
| follow_move+money_level | both | 147-71 | 67.4 | 59.5 | 7.9 | +1.38 | 0.6 | 0.07 | 42.2 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 17-15 | 53.1 | 43.5 | 9.6 | +2.29 | 7.2 | 1.08 | 62.5 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.4 | 20.2 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 93-56 | 62.4 | 51.5 | 10.9 | +34.28 | 23.0 | 0.38 | 47.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.1 | 34.9 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 9-6 | 60.0 | 41.0 | 19.0 | +7.51 | 50.1 | 1.07 | 60.0 | keep collecting (15/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.1 | 23.0 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 26-27 | 49.1 | 38.9 | 10.2 | +25.67 | 48.4 | 0.52 | 43.4 | no edge shown yet |
| money_moving+rlm_ratio | both | 24-17 | 58.5 | 39.4 | 19.1 | +31.93 | 77.9 | 0.83 | 53.7 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 7-4 | 63.6 | 40.2 | 23.4 | +11.07 | 100.6 | 0.75 | 63.6 | keep collecting (11/30) |
| pin_move+pin_value | both | 9-19 | 32.1 | 50.1 | -18.0 | -10.87 | -38.8 | 0.29 | 35.7 | keep collecting (28/30) |
| follow_move+pin_move | both | 15-18 | 45.5 | 49.6 | -4.1 | -3.29 | -10.0 | 0.46 | 45.5 | no edge shown yet |
| consensus_gap+pin_move | both | 6-8 | 42.9 | 52.6 | -9.7 | -2.91 | -20.8 | 0.08 | 42.9 | keep collecting (14/30) |
| money_level+pin_move | both | 6-7 | 46.2 | 49.3 | -3.1 | -2.17 | -16.7 | 0.11 | 23.1 | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-4 | 33.3 | 38.7 | -5.3 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 2-4 | 33.3 | 38.7 | -5.3 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 2-6 | 25.0 | 36.0 | -11.0 | -4.07 | -50.9 | -1.06 | 37.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 51.1 | -51.1 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 4-7 | 36.4 | 45.4 | -9.1 | -4.02 | -36.6 | -0.14 | 18.2 | keep collecting (11/30) |
| money_level+pin_rlm | both | 2-2 | 50.0 | 43.9 | 6.1 | -0.07 | -1.8 | 0.5 | 50.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 2-2 | 50.0 | 33.0 | 17.0 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 33.0 | 17.0 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-3 | 66.7 | 37.7 | 29.0 | +7.9 | 87.8 | 1.81 | 77.8 | keep collecting (9/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 34.6 | -1.3 | -1.0 | -33.3 | -0.47 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | both | 3-1 | 75.0 | 49.0 | 26.0 | +1.8 | 45.0 | 0.5 | 50.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 37.9 | 12.1 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-62 | 38.0 | 30.3 | 7.7 | +24.53 | 24.5 | 0.33 | 42.0 | DROP: below break-even |
| rlm_quiet | spread | 4-3 | 57.1 | 49.0 | 8.2 | +0.56 | 8.0 | -0.57 | 14.3 | keep collecting (7/30) |
| rlm_quiet | total | 28-25 | 52.8 | 50.3 | 2.5 | +0.63 | 1.2 | 0.62 | 49.1 | no edge shown yet |
| pin_move | moneyline | 6-9 | 40.0 | 54.4 | -14.4 | -3.25 | -21.7 | 0.56 | 60.0 | keep collecting (15/30) |
| pin_move | spread | 6-13 | 31.6 | 49.1 | -17.5 | -7.56 | -39.8 | 0.26 | 31.6 | keep collecting (19/30) |
| pin_move | total | 12-16 | 42.9 | 50.0 | -7.1 | -4.96 | -17.7 | 0.29 | 46.4 | keep collecting (28/30) |
| money_delta | moneyline | 4-9 | 30.8 | 28.1 | 2.6 | -0.01 | -0.1 | 0.37 | 61.5 | keep collecting (13/30) |
| money_delta | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| money_delta | total | 9-4 | 69.2 | 50.2 | 19.0 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-6 | 14.3 | 34.4 | -20.1 | -5.07 | -72.5 | -1.21 | 42.9 | keep collecting (7/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 500-383 | 56.6 | 51.8 | 4.9 | -26.76 | -3.0 | 0.04 | 42.1 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 346-350 | 49.7 | 50.1 | -0.4 | -28.87 | -4.1 | 0.02 | 33.5 | no edge shown yet |
| follow_move | total | 431-414 | 51.0 | 50.0 | 1.0 | -20.31 | -2.4 | 0.28 | 43.7 | no edge shown yet |
| rlm_ratio | moneyline | 21-27 | 43.8 | 30.0 | 13.8 | +27.49 | 57.3 | 0.15 | 47.9 | no edge shown yet |
| rlm_ratio | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.84 | 12.0 | 0.29 | 14.3 | keep collecting (7/30) |
| rlm_ratio | total | 23-11 | 67.6 | 50.3 | 17.4 | +10.08 | 29.7 | 0.76 | 61.8 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 173-82 | 67.8 | 66.7 | 1.1 | -23.51 | -9.2 | -0.29 | 41.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 23-19 | 54.8 | 49.3 | 5.4 | +1.83 | 4.4 | 0.88 | 50.0 | no edge shown yet |
| money_level | total | 103-97 | 51.5 | 49.8 | 1.7 | -3.48 | -1.7 | -0.24 | 32.5 | no edge shown yet |
| sharp_gap | moneyline | 112-116 | 49.1 | 47.5 | 1.6 | +9.55 | 4.2 | 0.11 | 45.2 | no edge shown yet |
| sharp_gap | spread | 25-17 | 59.5 | 49.9 | 9.6 | +5.58 | 13.3 | 0.74 | 42.9 | no edge shown yet |
| sharp_gap | total | 110-79 | 58.2 | 50.0 | 8.2 | +21.07 | 11.1 | 0.24 | 38.6 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 86-76 | 53.1 | 51.1 | 2.0 | +5.21 | 3.2 | 0.07 | 47.5 | no edge shown yet |
| money_moving | spread | 22-7 | 75.9 | 49.4 | 26.4 | +12.84 | 44.3 | 0.48 | 44.8 | keep collecting (29/30) |
| money_moving | total | 82-57 | 59.0 | 50.0 | 9.0 | +17.85 | 12.8 | 0.19 | 36.7 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 2-9 | 18.2 | 40.1 | -21.9 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 41-38 | 51.9 | 49.3 | 2.6 | -2.18 | -2.8 | 0.24 | 36.7 | no edge shown yet |
| pin_value | total | 43-40 | 51.8 | 49.9 | 1.9 | -1.21 | -1.5 | -0.12 | 33.7 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.4 | -19.1 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 285-356 | 44.5 | 51.4 | -6.9 | -101.83 | -15.9 | 0.31 | 45.1 | DROP: below break-even |
| consensus_gap | spread | 159-124 | 56.2 | 49.2 | 7.0 | +13.62 | 4.8 | 0.31 | 40.3 | no edge shown yet |
| consensus_gap | total | 189-182 | 50.9 | 50.0 | 1.0 | -12.07 | -3.3 | 0.65 | 50.7 | no edge shown yet |
| money_level+sharp_gap | moneyline | 84-45 | 65.1 | 62.0 | 3.1 | -11.42 | -8.9 | -0.19 | 44.2 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 51-42 | 54.8 | 58.2 | -3.4 | -2.79 | -3.0 | 0.58 | 50.5 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.0 | -10.8 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 36.1 | 9.4 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 38-62 | 38.0 | 30.3 | 7.7 | +24.53 | 24.5 | 0.33 | 42.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 55-25 | 68.8 | 65.8 | 2.9 | -7.97 | -10.0 | -0.24 | 47.5 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-53 | 38.4 | 49.0 | -10.6 | -10.55 | -12.3 | 0.47 | 46.5 | DROP: below break-even |
| follow_move+money_level | moneyline | 92-27 | 77.3 | 67.8 | 9.5 | -4.64 | -3.9 | -0.2 | 41.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 51-28 | 64.6 | 53.0 | 11.5 | +23.83 | 30.2 | 0.21 | 46.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 55-36 | 60.4 | 68.0 | -7.6 | -11.71 | -12.9 | -0.17 | 41.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 58-37 | 61.1 | 48.8 | 12.2 | +24.3 | 25.6 | 0.17 | 44.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 47-50 | 48.5 | 46.2 | 2.3 | +13.44 | 13.9 | 0.28 | 51.5 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 18-28 | 39.1 | 49.0 | -9.9 | -5.32 | -11.6 | 0.51 | 50.0 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-27 | 43.8 | 30.0 | 13.8 | +27.49 | 57.3 | 0.15 | 47.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-20 | 44.4 | 29.4 | 15.1 | +28.4 | 78.9 | -0.12 | 41.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-24 | 40.0 | 29.2 | 10.8 | +24.4 | 61.0 | -0.07 | 42.5 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 21-27 | 43.8 | 30.0 | 13.8 | +27.49 | 57.3 | 0.15 | 47.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.1 | 11.9 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-20 | 39.4 | 32.1 | 7.3 | +20.84 | 63.2 | 0.72 | 48.5 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-11 | 50.0 | 30.1 | 19.9 | +25.85 | 117.5 | 0.95 | 54.5 | keep collecting (22/30) |
| money_delta+money_moving | moneyline | 4-9 | 30.8 | 28.1 | 2.6 | -0.01 | -0.1 | 0.37 | 61.5 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-8 | 33.3 | 28.1 | 5.2 | +0.99 | 8.2 | 0.4 | 66.7 | keep collecting (12/30) |
| consensus_gap+pin_move | moneyline | 2-4 | 33.3 | 57.3 | -24.0 | -2.45 | -40.8 | 0.52 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +0.56 | 7.1 | 0.41 | 62.5 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-6 | 14.3 | 34.4 | -20.1 | -5.07 | -72.5 | -1.21 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.1 | 10.9 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 31.8 | 9.9 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 28.1 | 5.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.1 | 5.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.1 | 38.5 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.1 | 31.9 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.1 | 51.9 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -0.7 | 50.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.1 | 5.2 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-6 | 50.0 | 47.6 | 2.4 | -0.84 | -7.0 | 1.58 | 66.7 | keep collecting (12/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 47.6 | 38.1 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 19-11 | 63.3 | 48.6 | 14.8 | +5.19 | 17.3 | 0.33 | 40.0 | no edge shown yet |
| follow_move+rlm_quiet | spread | 4-3 | 57.1 | 49.0 | 8.2 | +0.56 | 8.0 | -0.57 | 14.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-7 | 65.0 | 48.8 | 16.2 | +4.84 | 24.2 | 0.8 | 40.0 | keep collecting (20/30) |
| money_level+money_moving | spread | 14-6 | 70.0 | 49.0 | 21.0 | +6.78 | 33.9 | 1.0 | 60.0 | keep collecting (20/30) |
| money_level+pin_value | spread | 4-4 | 50.0 | 48.8 | 1.2 | -0.58 | -7.2 | 0.62 | 62.5 | keep collecting (8/30) |
| money_moving+pin_value | spread | 5-3 | 62.5 | 49.4 | 13.1 | +1.25 | 15.7 | 0.5 | 50.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.83 | 27.8 | 0.33 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 19-13 | 59.4 | 49.4 | 10.0 | +4.19 | 13.1 | 1.03 | 46.9 | no edge shown yet |
| money_moving+sharp_gap | spread | 14-5 | 73.7 | 49.6 | 24.1 | +7.7 | 40.5 | 0.74 | 47.4 | keep collecting (19/30) |
| pin_value+sharp_gap | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.59 | 11.8 | 0.6 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 12-15 | 44.4 | 48.5 | -4.0 | -4.62 | -17.1 | 0.96 | 48.1 | keep collecting (27/30) |
| consensus_gap+sharp_gap | spread | 6-3 | 66.7 | 47.6 | 19.1 | +2.16 | 24.0 | 1.89 | 66.7 | keep collecting (9/30) |
| follow_move+money_level | spread | 15-10 | 60.0 | 48.6 | 11.4 | +3.74 | 14.9 | 0.76 | 44.0 | keep collecting (25/30) |
| follow_move+pin_value | spread | 14-10 | 58.3 | 49.0 | 9.3 | +2.21 | 9.2 | 0.12 | 25.0 | keep collecting (24/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 47.6 | 52.4 | +1.83 | 91.6 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_moving | spread | 11-3 | 78.6 | 48.3 | 30.3 | +7.07 | 50.5 | 0.64 | 42.9 | keep collecting (14/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.6 | 52.4 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-2 | 60.0 | 51.4 | 8.6 | +0.93 | 18.6 | 1.0 | 20.0 | keep collecting (5/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-8 | 27.3 | 48.5 | -21.2 | -5.41 | -49.2 | 0.36 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | spread | 2-3 | 40.0 | 48.6 | -8.6 | -1.32 | -26.4 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.3 | -23.0 | 0.1 | 20.0 | keep collecting (10/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.4 | -52.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-0 | 100.0 | 47.6 | 52.4 | +2.79 | 93.0 | -0.33 | 0.0 | keep collecting (3/30) |
| money_moving+pin_move | spread | 2-0 | 100.0 | 47.6 | 52.4 | +1.85 | 92.3 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | spread | 2-0 | 100.0 | 47.6 | 52.4 | +1.85 | 92.3 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 28-25 | 52.8 | 50.3 | 2.5 | +0.63 | 1.2 | 0.62 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 45-32 | 58.4 | 49.8 | 8.6 | +9.02 | 11.7 | -0.06 | 37.7 | no edge shown yet |
| money_level+sharp_gap | total | 67-51 | 56.8 | 49.9 | 6.9 | +9.8 | 8.3 | 0.01 | 36.4 | no edge shown yet |
| money_moving+sharp_gap | total | 56-31 | 64.4 | 50.1 | 14.3 | +20.0 | 23.0 | 0.25 | 36.8 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.24 | 28.6 | keep collecting (21/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.2 | 21.3 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 14-10 | 58.3 | 50.0 | 8.4 | +2.57 | 10.7 | 0.08 | 29.2 | keep collecting (24/30) |
| follow_move+money_level | total | 40-34 | 54.1 | 49.8 | 4.2 | +2.28 | 3.1 | 0.26 | 43.2 | no edge shown yet |
| follow_move+pin_value | total | 15-15 | 50.0 | 49.9 | 0.1 | -1.48 | -4.9 | -0.4 | 23.3 | no edge shown yet |
| follow_move+rlm_ratio | total | 23-11 | 67.6 | 50.3 | 17.4 | +10.08 | 29.7 | 0.76 | 61.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 52-31 | 62.7 | 50.0 | 12.6 | +16.38 | 19.7 | 0.55 | 47.0 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 9-6 | 60.0 | 50.2 | 9.8 | +2.27 | 15.1 | 1.2 | 73.3 | keep collecting (15/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 50.1 | 29.9 | +2.6 | 51.9 | -0.2 | 40.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 23-11 | 67.6 | 50.3 | 17.4 | +10.08 | 29.7 | 0.76 | 61.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 31-25 | 55.4 | 50.1 | 5.3 | +3.38 | 6.0 | 0.55 | 48.2 | no edge shown yet |
| consensus_gap+money_level | total | 11-8 | 57.9 | 49.7 | 8.2 | +1.77 | 9.3 | -0.32 | 15.8 | keep collecting (19/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 15-19 | 44.1 | 49.9 | -5.8 | -5.6 | -16.5 | 0.09 | 41.2 | no edge shown yet |
| consensus_gap+sharp_gap | total | 13-13 | 50.0 | 50.0 | 0.0 | -1.33 | -5.1 | 0.0 | 26.9 | keep collecting (26/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 50.3 | 16.4 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 34-22 | 60.7 | 50.1 | 10.6 | +8.72 | 15.6 | 1.38 | 66.1 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 50.2 | -7.3 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 50.2 | 16.5 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 50.1 | 19.9 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.3 | 10.8 | +3.09 | 17.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_value+rlm_quiet | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 0.0 | 25.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 50.3 | 20.3 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 16-8 | 66.7 | 50.3 | 16.4 | +6.63 | 27.6 | 0.67 | 50.0 | keep collecting (24/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.1 | -0.1 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.1 | -3.4 | -1.55 | -10.3 | 0.73 | 53.3 | keep collecting (15/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.4 | -50.4 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.4 | -0.4 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 5-1 | 83.3 | 50.2 | 33.1 | +3.55 | 59.2 | 0.33 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | total | 1-5 | 16.7 | 49.6 | -33.0 | -4.09 | -68.2 | 0.33 | 16.7 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-10 | 37.5 | 49.9 | -12.4 | -4.46 | -27.9 | 0.12 | 37.5 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 49.6 | -49.6 | -5.0 | -100.0 | 0.6 | 20.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 50.4 | -17.0 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 49.9 | 16.8 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 50.4 | -0.4 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 548-779 | 41.3 | 41.7 | -0.4 | -97.94 | -7.4 |  |  | DROP: below break-even |
| pin_move | both | 1196-1221 | 49.5 | 49.6 | -0.1 | -67.47 | -2.8 |  |  | DROP: below break-even |
| money_delta | both | 711-900 | 44.1 | 43.8 | 0.4 | -69.44 | -4.3 |  |  | DROP: below break-even |
| pin_rlm | both | 322-402 | 44.5 | 41.5 | 3.0 | +23.73 | 3.3 |  |  | DROP: below break-even |
| follow_move | both | 1951-1878 | 51.0 | 50.5 | 0.4 | -217.53 | -5.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 465-573 | 44.8 | 42.8 | 2.0 | -13.77 | -1.3 |  |  | DROP: below break-even |
| money_level | both | 2511-1934 | 56.5 | 55.4 | 1.1 | -214.64 | -4.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1996-2262 | 46.9 | 47.7 | -0.8 | -291.32 | -6.8 |  |  | DROP: below break-even |
| money_moving | both | 2011-2254 | 47.2 | 47.9 | -0.8 | -284.71 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 844-830 | 50.4 | 48.6 | 1.8 | +7.29 | 0.4 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 753-798 | 48.5 | 50.5 | -2.0 | -115.9 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 261-226 | 53.6 | 53.0 | 0.6 | -21.81 | -4.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 319-415 | 43.5 | 47.5 | -4.0 | -50.71 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 189-172 | 52.4 | 51.7 | 0.6 | +9.56 | 2.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 43-68 | 38.7 | 38.8 | -0.1 | +2.32 | 2.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 265-272 | 49.3 | 46.8 | 2.5 | +15.55 | 2.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 49-70 | 41.2 | 39.8 | 1.4 | -4.75 | -4.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 317-423 | 42.8 | 47.0 | -4.2 | -54.58 | -7.4 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1028-1115 | 48.0 | 48.4 | -0.4 | -125.58 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 876-887 | 49.7 | 49.7 | 0.0 | -50.57 | -2.9 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 261-292 | 47.2 | 42.7 | 4.5 | +30.16 | 5.5 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 292-267 | 52.2 | 49.4 | 2.8 | +3.01 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 465-573 | 44.8 | 42.8 | 2.0 | -13.77 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1028-1116 | 47.9 | 48.3 | -0.3 | -119.47 | -5.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 671-741 | 47.5 | 48.0 | -0.5 | -45.83 | -3.2 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 315-391 | 44.6 | 41.5 | 3.1 | +27.82 | 3.9 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 380-414 | 47.9 | 48.0 | -0.1 | -20.04 | -2.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 453-558 | 44.8 | 42.9 | 1.9 | -11.13 | -1.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1942-2195 | 46.9 | 47.7 | -0.8 | -267.6 | -6.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 304-328 | 48.1 | 43.3 | 4.8 | +51.5 | 8.1 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 371-375 | 49.7 | 49.5 | 0.2 | -33.16 | -4.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 270-280 | 49.1 | 44.1 | 5.0 | +42.65 | 7.8 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 673-748 | 47.4 | 47.9 | -0.6 | -49.02 | -3.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 83-86 | 49.1 | 46.2 | 2.9 | +7.47 | 4.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 261-292 | 47.2 | 42.7 | 4.5 | +30.16 | 5.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 322-402 | 44.5 | 41.5 | 3.0 | +23.73 | 3.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 79-67 | 54.1 | 48.3 | 5.8 | +5.08 | 3.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 382-421 | 47.6 | 48.0 | -0.5 | -25.32 | -3.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 465-573 | 44.8 | 42.8 | 2.0 | -13.77 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 343-437 | 44.0 | 44.3 | -0.3 | -59.27 | -7.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1323-1186 | 52.7 | 52.5 | 0.2 | -137.54 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1302-1178 | 52.5 | 52.3 | 0.2 | -136.13 | -5.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 1132-847 | 57.2 | 56.1 | 1.1 | -103.5 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 168-155 | 52.0 | 47.4 | 4.7 | +5.54 | 1.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 496-334 | 59.8 | 59.4 | 0.3 | -28.19 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 632-592 | 51.6 | 53.2 | -1.5 | -79.96 | -6.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 415-392 | 51.4 | 49.9 | 1.5 | -30.95 | -3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 41-90 | 31.3 | 38.2 | -6.9 | -30.25 | -23.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 548-779 | 41.3 | 41.7 | -0.4 | -97.94 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 307-443 | 40.9 | 41.3 | -0.4 | -34.94 | -4.7 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 523-719 | 42.1 | 42.3 | -0.2 | -62.21 | -5.0 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 86-152 | 36.1 | 38.5 | -2.3 | -9.72 | -4.1 |  |  | DROP: below break-even |
| money_delta+money_level | both | 203-206 | 49.6 | 46.8 | 2.8 | +0.12 | 0.0 |  |  | no edge shown yet |
| money_delta+pin_value | both | 154-141 | 52.2 | 47.0 | 5.2 | +23.65 | 8.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 521-712 | 42.3 | 42.3 | -0.1 | -57.48 | -4.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 249-376 | 39.8 | 40.0 | -0.2 | -22.64 | -3.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 300-438 | 40.7 | 41.2 | -0.6 | -35.03 | -4.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 164-266 | 38.1 | 41.1 | -2.9 | -57.61 | -13.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 274-332 | 45.2 | 43.3 | 1.9 | +10.5 | 1.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 139-197 | 41.4 | 39.9 | 1.5 | +7.0 | 2.1 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 244-300 | 44.9 | 45.3 | -0.4 | -23.03 | -4.2 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 108-88 | 55.1 | 46.5 | 8.6 | +16.56 | 8.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 175-232 | 43.0 | 41.1 | 1.9 | -5.02 | -1.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 241-305 | 44.1 | 42.6 | 1.6 | -21.84 | -4.0 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 72-89 | 44.7 | 48.2 | -3.5 | -12.84 | -8.0 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.4 | 49.6 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 162-373 | 30.3 | 28.8 | 1.5 | -48.57 | -9.1 |  |  | DROP: below break-even |
| rlm_quiet | spread | 123-121 | 50.4 | 50.9 | -0.5 | -6.77 | -2.8 |  |  | no edge shown yet |
| rlm_quiet | total | 263-285 | 48.0 | 50.3 | -2.3 | -42.59 | -7.8 |  |  | DROP: below break-even |
| pin_move | moneyline | 285-292 | 49.4 | 47.6 | 1.8 | +30.78 | 5.3 |  |  | no edge shown yet |
| pin_move | spread | 452-463 | 49.4 | 50.3 | -0.9 | -50.94 | -5.6 |  |  | DROP: below break-even |
| pin_move | total | 459-466 | 49.6 | 50.1 | -0.4 | -47.32 | -5.1 |  |  | DROP: below break-even |
| money_delta | moneyline | 144-372 | 27.9 | 29.7 | -1.8 | -59.23 | -11.5 |  |  | DROP: below break-even |
| money_delta | spread | 240-245 | 49.5 | 50.7 | -1.2 | -26.97 | -5.6 |  |  | no edge shown yet |
| money_delta | total | 327-283 | 53.6 | 50.3 | 3.4 | +16.76 | 2.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 95-213 | 30.8 | 29.4 | 1.4 | +4.84 | 1.6 |  |  | DROP: below break-even |
| pin_rlm | spread | 60-48 | 55.6 | 50.6 | 4.9 | +6.5 | 6.0 |  |  | no edge shown yet |
| pin_rlm | total | 167-141 | 54.2 | 50.3 | 3.9 | +12.39 | 4.0 |  |  | no edge shown yet |
| follow_move | moneyline | 695-610 | 53.3 | 51.5 | 1.8 | -96.66 | -7.4 |  |  | no edge shown yet |
| follow_move | spread | 568-576 | 49.7 | 50.0 | -0.3 | -56.66 | -5.0 |  |  | DROP: below break-even |
| follow_move | total | 688-692 | 49.9 | 50.0 | -0.2 | -64.21 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 111-263 | 29.7 | 29.7 | 0.0 | -27.85 | -7.4 |  |  | DROP: below break-even |
| rlm_ratio | spread | 85-80 | 51.5 | 50.3 | 1.2 | -2.64 | -1.6 |  |  | no edge shown yet |
| rlm_ratio | total | 269-230 | 53.9 | 50.3 | 3.6 | +16.72 | 3.4 |  |  | no edge shown yet |
| money_level | moneyline | 995-429 | 69.9 | 67.6 | 2.3 | -76.71 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 721-712 | 50.3 | 49.4 | 1.0 | -62.51 | -4.4 |  |  | DROP: below break-even |
| money_level | total | 795-793 | 50.1 | 49.8 | 0.3 | -75.43 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 522-784 | 40.0 | 42.8 | -2.8 | -150.16 | -11.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 716-704 | 50.4 | 49.7 | 0.8 | -58.39 | -4.1 |  |  | no edge shown yet |
| sharp_gap | total | 758-774 | 49.5 | 50.1 | -0.6 | -82.77 | -5.4 |  |  | DROP: below break-even |
| money_moving | moneyline | 540-763 | 41.4 | 43.5 | -2.1 | -127.58 | -9.8 |  |  | DROP: below break-even |
| money_moving | spread | 714-706 | 50.3 | 49.6 | 0.6 | -62.35 | -4.4 |  |  | DROP: below break-even |
| money_moving | total | 757-785 | 49.1 | 50.1 | -1.0 | -94.77 | -6.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 42-104 | 28.8 | 35.0 | -6.3 | +23.23 | 15.9 |  |  | DROP: below break-even |
| pin_value | spread | 382-343 | 52.7 | 49.9 | 2.8 | -10.33 | -1.4 |  |  | no edge shown yet |
| pin_value | total | 420-383 | 52.3 | 49.9 | 2.4 | -5.61 | -0.7 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 374-461 | 44.8 | 51.3 | -6.5 | -110.89 | -13.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 166-147 | 53.0 | 49.5 | 3.6 | -4.67 | -1.5 |  |  | no edge shown yet |
| consensus_gap | total | 213-190 | 52.9 | 49.9 | 3.0 | -0.33 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 360-223 | 61.7 | 62.1 | -0.4 | -43.55 | -7.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 342-224 | 60.4 | 61.7 | -1.2 | -48.56 | -8.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 498-741 | 40.2 | 42.8 | -2.6 | -122.92 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 126-125 | 50.2 | 56.2 | -6.0 | -39.0 | -15.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-66 | 15.4 | 29.8 | -14.4 | -32.16 | -41.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 162-373 | 30.3 | 28.8 | 1.5 | -48.57 | -9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 285-146 | 66.1 | 68.7 | -2.6 | -24.08 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 133-247 | 35.0 | 45.5 | -10.5 | -45.56 | -12.0 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 484-200 | 70.8 | 68.2 | 2.5 | -44.03 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 265-346 | 43.4 | 44.7 | -1.3 | -51.38 | -8.4 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 132-341 | 27.9 | 29.3 | -1.4 | -40.55 | -8.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 130-339 | 27.7 | 29.4 | -1.6 | -40.74 | -8.7 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 130-255 | 33.8 | 44.6 | -10.8 | -50.32 | -13.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 255-346 | 42.4 | 44.0 | -1.6 | -53.62 | -8.9 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 86-224 | 27.7 | 28.6 | -0.8 | -17.75 | -5.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 87-225 | 27.9 | 28.6 | -0.7 | -19.15 | -6.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 75-64 | 54.0 | 54.9 | -0.9 | +17.65 | 12.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-46 | 27.0 | 30.2 | -3.2 | +1.35 | 2.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-51 | 15.0 | 29.6 | -14.6 | -21.08 | -35.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 231-220 | 51.2 | 48.4 | 2.8 | +26.92 | 6.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 73-134 | 35.3 | 29.8 | 5.4 | +15.51 | 7.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 111-263 | 29.7 | 29.7 | 0.0 | -27.85 | -7.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 125-179 | 41.1 | 40.8 | 0.3 | +20.14 | 6.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 94-206 | 31.3 | 29.5 | 1.9 | +10.44 | 3.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 109-254 | 30.0 | 29.7 | 0.3 | -21.97 | -6.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 77-139 | 35.6 | 29.6 | 6.1 | +32.6 | 15.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 84-123 | 40.6 | 29.2 | 11.4 | +43.79 | 21.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 64-105 | 37.9 | 30.2 | 7.7 | +28.93 | 17.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 122-183 | 40.0 | 40.2 | -0.2 | +15.31 | 5.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 52-111 | 31.9 | 28.7 | 3.2 | +12.89 | 7.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 73-134 | 35.3 | 29.8 | 5.4 | +15.51 | 7.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 95-213 | 30.8 | 29.4 | 1.4 | +4.84 | 1.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 80-216 | 27.0 | 28.4 | -1.4 | -18.13 | -6.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 111-263 | 29.7 | 29.7 | 0.0 | -27.85 | -7.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 25-112 | 18.2 | 29.7 | -11.5 | -23.4 | -17.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-67 | 28.0 | 33.3 | -5.4 | +11.87 | 12.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 47-97 | 32.6 | 30.9 | 1.8 | +0.03 | 0.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 53-131 | 28.8 | 29.8 | -1.0 | -15.73 | -8.5 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-35 | 20.5 | 28.1 | -7.7 | +0.2 | 0.5 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 22-62 | 26.2 | 33.3 | -7.2 | +15.96 | 19.0 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-26 | 33.3 | 39.4 | -6.0 | -2.48 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-24 | 22.6 | 28.1 | -5.6 | +1.09 | 3.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 22-66 | 25.0 | 34.1 | -9.1 | +11.96 | 13.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 75-169 | 30.7 | 31.0 | -0.3 | -36.46 | -14.9 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 33-48 | 40.7 | 33.5 | 7.2 | +3.89 | 4.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 62-148 | 29.5 | 30.2 | -0.7 | -28.4 | -13.5 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 157-105 | 59.9 | 65.5 | -5.6 | -22.25 | -8.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-26 | 44.7 | 34.7 | 10.0 | -0.81 | -1.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-36 | 41.9 | 35.9 | 6.0 | -4.59 | -7.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 55-135 | 28.9 | 29.1 | -0.1 | -27.03 | -14.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-14 | 46.2 | 61.8 | -15.6 | -6.83 | -26.3 |  |  | keep collecting (26/30) |
| follow_move+pin_value | moneyline | 6-18 | 25.0 | 39.1 | -14.1 | -2.48 | -10.3 |  |  | keep collecting (24/30) |
| pin_value+rlm_quiet | moneyline | 3-13 | 18.8 | 28.1 | -9.4 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 28.1 | -11.5 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 52-38 | 57.8 | 49.0 | 8.7 | +6.51 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 84-79 | 51.5 | 49.2 | 2.3 | -7.14 | -4.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 50-55 | 47.6 | 49.7 | -2.1 | -11.98 | -11.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-9 | 47.1 | 50.1 | -3.1 | -2.15 | -12.7 |  |  | keep collecting (17/30) |
| consensus_gap+pin_value | spread | 118-98 | 54.6 | 49.5 | 5.1 | +3.07 | 1.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.6 | 11.0 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 83-79 | 51.2 | 49.3 | 1.9 | -8.04 | -5.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 318-305 | 51.0 | 49.7 | 1.4 | -16.2 | -2.6 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 297-305 | 49.3 | 50.2 | -0.9 | -33.24 | -5.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 46-36 | 56.1 | 50.5 | 5.6 | +5.98 | 7.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 119-94 | 55.9 | 49.7 | 6.2 | +10.09 | 4.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 85-80 | 51.5 | 50.3 | 1.2 | -2.64 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 319-305 | 51.1 | 49.7 | 1.4 | -15.06 | -2.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 253-254 | 49.9 | 49.9 | -0.0 | -25.37 | -5.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 58-48 | 54.7 | 50.6 | 4.1 | +4.67 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 179-176 | 50.4 | 49.5 | 0.9 | -21.26 | -6.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 83-79 | 51.2 | 50.3 | 1.0 | -3.57 | -2.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 708-698 | 50.4 | 49.7 | 0.7 | -59.76 | -4.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 60-48 | 55.6 | 50.6 | 4.9 | +6.5 | 6.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 168-165 | 50.5 | 50.1 | 0.3 | -17.75 | -5.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 54-47 | 53.5 | 50.4 | 3.1 | +2.14 | 2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 256-255 | 50.1 | 49.9 | 0.2 | -23.64 | -4.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 20-19 | 51.3 | 50.4 | 0.9 | -1.43 | -3.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 46-36 | 56.1 | 50.5 | 5.6 | +5.98 | 7.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 60-48 | 55.6 | 50.6 | 4.9 | +6.5 | 6.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 16-12 | 57.1 | 49.7 | 7.5 | +1.89 | 6.8 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | spread | 179-176 | 50.4 | 49.5 | 0.9 | -21.32 | -6.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 85-80 | 51.5 | 50.3 | 1.2 | -2.64 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 300-296 | 50.3 | 49.4 | 0.9 | -23.52 | -3.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 47-48 | 49.5 | 49.9 | -0.5 | -5.42 | -5.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 547-532 | 50.7 | 49.4 | 1.3 | -39.64 | -3.7 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 94-80 | 54.0 | 48.9 | 5.1 | +0.49 | 0.3 |  |  | no edge shown yet |
| money_level+money_moving | spread | 546-532 | 50.6 | 49.3 | 1.3 | -40.56 | -3.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 232-240 | 49.2 | 49.7 | -0.6 | -30.73 | -6.5 |  |  | no edge shown yet |
| money_level+pin_value | spread | 187-175 | 51.7 | 49.3 | 2.4 | -13.63 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 24-20 | 54.5 | 50.5 | 4.0 | +0.6 | 1.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 83-98 | 45.9 | 50.5 | -4.7 | -22.3 | -12.3 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 75-71 | 51.4 | 50.0 | 1.4 | -3.42 | -2.3 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 142-152 | 48.3 | 50.4 | -2.1 | -23.84 | -8.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 67-50 | 57.3 | 50.5 | 6.8 | +8.77 | 7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 141-150 | 48.5 | 50.4 | -1.9 | -22.82 | -7.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 123-121 | 50.4 | 50.9 | -0.5 | -6.77 | -2.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 26-15 | 63.4 | 51.1 | 12.3 | +8.78 | 21.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 47-37 | 56.0 | 51.0 | 5.0 | +6.1 | 7.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 32-23 | 58.2 | 50.1 | 8.1 | +5.83 | 10.6 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 71-85 | 45.5 | 50.8 | -5.3 | -20.5 | -13.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 31-43 | 41.9 | 50.3 | -8.4 | -15.1 | -20.4 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 29-29 | 50.0 | 50.8 | -0.8 | -2.74 | -4.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 31-44 | 41.3 | 51.0 | -9.7 | -15.29 | -20.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 46-37 | 55.4 | 51.0 | 4.5 | +5.14 | 6.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 68-68 | 50.0 | 51.2 | -1.2 | -4.74 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 15-8 | 65.2 | 51.4 | 13.9 | +5.89 | 25.6 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_quiet | spread | 6-6 | 50.0 | 51.6 | -1.6 | -0.82 | -6.9 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 15-16 | 48.4 | 50.9 | -2.5 | -2.76 | -8.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 185-170 | 52.1 | 50.2 | 1.9 | -0.51 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 417-431 | 49.2 | 49.9 | -0.7 | -53.43 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 413-422 | 49.5 | 49.9 | -0.4 | -47.93 | -5.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 736-756 | 49.3 | 50.1 | -0.7 | -84.92 | -5.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 117-108 | 52.0 | 49.7 | 2.3 | -4.59 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 64-53 | 54.7 | 49.9 | 4.8 | +3.9 | 3.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 121-107 | 53.1 | 49.9 | 3.2 | +0.62 | 0.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 445-464 | 49.0 | 50.1 | -1.1 | -58.0 | -6.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 454-465 | 49.4 | 50.1 | -0.7 | -50.79 | -5.5 |  |  | DROP: below break-even |
| money_level+pin_move | total | 243-247 | 49.6 | 49.9 | -0.3 | -26.98 | -5.5 |  |  | no edge shown yet |
| money_level+pin_value | total | 216-203 | 51.6 | 49.8 | 1.8 | -10.48 | -2.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 190-184 | 50.8 | 50.0 | 0.8 | -12.92 | -3.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 263-285 | 48.0 | 50.3 | -2.3 | -42.59 | -7.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 293-308 | 48.8 | 50.1 | -1.3 | -40.6 | -6.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 173-181 | 48.9 | 50.3 | -1.4 | -21.88 | -6.2 |  |  | no edge shown yet |
| money_delta+money_moving | total | 249-226 | 52.4 | 50.3 | 2.2 | +2.17 | 0.5 |  |  | no edge shown yet |
| follow_move+money_level | total | 348-351 | 49.8 | 49.9 | -0.1 | -35.96 | -5.1 |  |  | no edge shown yet |
| follow_move+pin_value | total | 167-155 | 51.9 | 50.0 | 1.9 | -4.61 | -1.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 179-176 | 50.4 | 50.0 | 0.4 | -14.74 | -4.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 181-179 | 50.3 | 50.0 | 0.3 | -15.96 | -4.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 102-89 | 53.4 | 49.9 | 3.5 | +1.99 | 1.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 104-89 | 53.9 | 49.9 | 4.0 | +3.78 | 2.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 83-63 | 56.8 | 49.9 | 7.0 | +10.69 | 7.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 37-20 | 64.9 | 50.1 | 14.8 | +13.09 | 23.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 23-18 | 56.1 | 50.2 | 5.9 | +2.73 | 6.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 78-87 | 47.3 | 50.3 | -3.1 | -15.29 | -9.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 250-223 | 52.9 | 50.3 | 2.6 | +6.08 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 168-177 | 48.7 | 50.3 | -1.6 | -22.42 | -6.5 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 95-87 | 52.2 | 50.2 | 2.0 | -0.35 | -0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 126-118 | 51.6 | 50.3 | 1.4 | -2.56 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 295-310 | 48.8 | 50.1 | -1.3 | -40.69 | -6.7 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 348-362 | 49.0 | 50.1 | -1.0 | -44.25 | -6.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 54-60 | 47.4 | 50.3 | -2.9 | -10.58 | -9.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 18-13 | 58.1 | 50.1 | 8.0 | +3.12 | 10.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 32-14 | 69.6 | 50.0 | 19.5 | +14.56 | 31.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 142-122 | 53.8 | 50.3 | 3.5 | +8.67 | 3.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 269-230 | 53.9 | 50.3 | 3.6 | +16.72 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 55-39 | 58.5 | 50.3 | 8.2 | +11.55 | 12.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 95-71 | 57.2 | 50.2 | 7.1 | +15.55 | 9.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 163-137 | 54.3 | 50.3 | 4.0 | +12.7 | 4.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 261-225 | 53.7 | 50.3 | 3.4 | +14.41 | 3.0 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 167-141 | 54.2 | 50.3 | 3.9 | +12.39 | 4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 152-128 | 54.3 | 50.3 | 4.0 | +11.58 | 4.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 56-43 | 56.6 | 50.3 | 6.3 | +7.81 | 7.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 142-122 | 53.8 | 50.3 | 3.5 | +8.67 | 3.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 167-141 | 54.2 | 50.3 | 3.9 | +12.39 | 4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 61-45 | 57.5 | 50.2 | 7.3 | +10.29 | 9.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 269-230 | 53.9 | 50.3 | 3.6 | +16.72 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 93-72 | 56.4 | 50.3 | 6.0 | +13.45 | 8.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 148-114 | 56.5 | 50.3 | 6.2 | +21.66 | 8.3 |  |  | no edge shown yet |
| money_delta+pin_value | total | 78-56 | 58.2 | 50.2 | 8.0 | +14.68 | 11.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 122-141 | 46.4 | 50.3 | -3.9 | -28.55 | -10.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 72-78 | 48.0 | 50.3 | -2.3 | -11.78 | -7.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 143-145 | 49.7 | 50.3 | -0.7 | -13.29 | -4.6 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.4 | 49.6 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 320-484 | 39.8 | -1.8 | -10.2 |  |
| rlm_quiet | close | 3k+ bets | 147-191 | 43.5 | 1.6 | -3.9 |  |
| rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.8 | -1.4 |  |
| rlm_quiet | close | pin $1-2k | 166-234 | 41.5 | -2.6 | -8.8 |  |
| rlm_quiet | close | pin $2k+ | 161-209 | 43.5 | 6.2 | 4.5 |  |
| rlm_quiet | close | pin limit <$1k | 92-83 | 52.6 | 2.5 | 1.1 |  |
| pin_move | close | 1-3k bets | 729-713 | 50.6 | 1.3 | -1.2 |  |
| pin_move | close | 3k+ bets | 311-348 | 47.2 | -2.6 | -7.4 |  |
| pin_move | close | <1k bets | 156-157 | 49.8 | -0.4 | 0.5 |  |
| pin_move | close | pin $1-2k | 556-550 | 50.3 | 0.3 | -1.2 |  |
| pin_move | close | pin $2k+ | 458-483 | 48.7 | -0.3 | -3.9 |  |
| pin_move | close | pin limit <$1k | 182-188 | 49.2 | -0.7 | -4.8 |  |
| money_delta | close | 1-3k bets | 425-530 | 44.5 | 0.4 | -6.5 |  |
| money_delta | close | 3k+ bets | 200-243 | 45.1 | 1.6 | 0.3 |  |
| money_delta | close | <1k bets | 86-127 | 40.4 | -2.4 | -4.1 |  |
| money_delta | close | pin $1-2k | 255-265 | 49.0 | 3.3 | 3.7 |  |
| money_delta | close | pin $2k+ | 196-273 | 41.8 | 1.2 | -5.6 |  |
| money_delta | close | pin limit <$1k | 102-95 | 51.8 | 1.8 | 1.5 |  |
| pin_rlm | close | 1-3k bets | 195-234 | 45.5 | 3.9 | 4.6 |  |
| pin_rlm | close | 3k+ bets | 84-118 | 41.6 | 0.3 | -5.8 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.6 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 145-163 | 47.1 | 2.9 | 6.6 |  |
| pin_rlm | close | pin $2k+ | 108-182 | 37.2 | 2.2 | -4.1 |  |
| pin_rlm | close | pin limit <$1k | 69-57 | 54.8 | 5.2 | 12.2 |  |
| follow_move | close | 1-3k bets | 1181-1135 | 51.0 | 0.8 | -5.6 |  |
| follow_move | close | 3k+ bets | 471-474 | 49.8 | -0.9 | -6.3 |  |
| follow_move | close | <1k bets | 299-266 | 52.9 | 1.5 | -4.6 |  |
| follow_move | close | pin $1-2k | 617-639 | 49.1 | -1.2 | -6.8 |  |
| follow_move | close | pin $2k+ | 567-511 | 52.6 | 1.9 | -1.3 |  |
| follow_move | close | pin limit <$1k | 230-223 | 50.8 | 0.7 | -3.1 |  |
| rlm_ratio | close | 1-3k bets | 287-360 | 44.4 | 1.4 | -3.0 |  |
| rlm_ratio | close | 3k+ bets | 111-145 | 43.4 | 0.7 | -4.9 |  |
| rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| rlm_ratio | close | pin $1-2k | 174-182 | 48.9 | 3.6 | 4.9 |  |
| rlm_ratio | close | pin $2k+ | 104-151 | 40.8 | 4.1 | -2.0 |  |
| rlm_ratio | close | pin limit <$1k | 87-70 | 55.4 | 5.5 | 6.8 |  |
| money_level | close | 1-3k bets | 1545-1133 | 57.7 | 2.3 | -3.0 |  |
| money_level | close | 3k+ bets | 601-524 | 53.4 | -1.6 | -7.2 |  |
| money_level | close | <1k bets | 365-272 | 57.3 | 1.3 | -7.5 |  |
| money_level | close | pin $1-2k | 744-673 | 52.5 | -1.0 | -7.0 |  |
| money_level | close | pin $2k+ | 712-566 | 55.7 | -1.8 | -7.6 |  |
| money_level | close | pin limit <$1k | 255-263 | 49.2 | -0.8 | -6.6 |  |
| sharp_gap | close | 1-3k bets | 1204-1354 | 47.1 | -0.6 | -7.2 |  |
| sharp_gap | close | 3k+ bets | 500-594 | 45.7 | -1.8 | -6.3 |  |
| sharp_gap | close | <1k bets | 292-310 | 48.5 | 0.2 | -5.6 |  |
| sharp_gap | close | pin $1-2k | 649-709 | 47.8 | -0.5 | -4.1 |  |
| sharp_gap | close | pin $2k+ | 554-678 | 45.0 | -1.1 | -6.2 |  |
| sharp_gap | close | pin limit <$1k | 247-249 | 49.8 | -0.1 | -2.9 |  |
| money_moving | close | 1-3k bets | 1216-1351 | 47.4 | -0.6 | -7.2 |  |
| money_moving | close | 3k+ bets | 505-591 | 46.1 | -1.7 | -6.4 |  |
| money_moving | close | <1k bets | 290-308 | 48.5 | 0.3 | -4.6 |  |
| money_moving | close | pin $1-2k | 649-712 | 47.7 | -0.8 | -4.4 |  |
| money_moving | close | pin $2k+ | 563-670 | 45.7 | -0.5 | -5.4 |  |
| money_moving | close | pin limit <$1k | 244-258 | 48.6 | -1.2 | -5.2 |  |
| pin_value | close | 1-3k bets | 527-497 | 51.5 | 3.0 | 3.0 |  |
| pin_value | close | 3k+ bets | 192-228 | 45.7 | -3.4 | -11.6 |  |
| pin_value | close | <1k bets | 123-104 | 54.2 | 5.9 | 10.3 |  |
| pin_value | close | pin $1-2k | 393-408 | 49.1 | 0.2 | -2.9 |  |
| pin_value | close | pin $2k+ | 255-269 | 48.7 | 1.2 | 0.6 |  |
| pin_value | close | pin limit <$1k | 196-153 | 56.2 | 6.4 | 7.8 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.6 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.6 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 454-467 | 49.3 | -1.2 | -7.7 |  |
| consensus_gap | close | 3k+ bets | 192-199 | 49.1 | -2.9 | -3.0 |  |
| consensus_gap | close | <1k bets | 106-129 | 45.1 | -3.7 | -13.1 |  |
| consensus_gap | close | pin $1-2k | 227-213 | 51.6 | 0.8 | 4.2 |  |
| consensus_gap | close | pin $2k+ | 238-221 | 51.9 | -2.2 | -2.9 |  |
| consensus_gap | close | pin limit <$1k | 79-72 | 52.3 | 2.6 | 1.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 159-137 | 53.7 | 2.0 | -2.0 |  |
| consensus_gap+money_level | close | 1-3k bets | 309-180 | 63.2 | 3.7 | 3.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 194-243 | 44.4 | -2.6 | -7.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 117-97 | 54.7 | 4.1 | 9.6 |  |
| consensus_gap+pin_value | close | 1-3k bets | 167-171 | 49.4 | 2.7 | 2.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 193-248 | 43.8 | -2.8 | -8.4 |  |
| follow_move+money_level | close | 1-3k bets | 702-507 | 58.1 | 2.3 | -3.5 |  |
| follow_move+money_moving | close | 1-3k bets | 637-682 | 48.3 | 0.0 | -5.4 |  |
| follow_move+pin_move | close | 1-3k bets | 525-526 | 50.0 | 0.6 | -3.4 |  |
| follow_move+pin_value | close | 1-3k bets | 178-160 | 52.7 | 3.4 | 2.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 638-682 | 48.3 | 0.2 | -4.9 |  |
| money_level+money_moving | close | 1-3k bets | 822-703 | 53.9 | 1.4 | -3.2 |  |
| money_level+pin_move | close | 1-3k bets | 400-348 | 53.5 | 0.7 | -2.8 |  |
| money_level+pin_value | close | 1-3k bets | 268-224 | 54.5 | 4.7 | 1.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 803-695 | 53.6 | 1.3 | -3.1 |  |
| money_moving+pin_move | close | 1-3k bets | 423-432 | 49.5 | 1.5 | -0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 240-248 | 49.2 | 1.3 | -0.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1169-1309 | 47.2 | -0.5 | -6.8 |  |
| pin_move+pin_value | close | 1-3k bets | 230-217 | 51.5 | 2.0 | -0.9 |  |
| pin_move+sharp_gap | close | 1-3k bets | 427-436 | 49.5 | 1.6 | -0.5 |  |
| pin_value+sharp_gap | close | 1-3k bets | 243-255 | 48.8 | 1.0 | -1.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 320-484 | 39.8 | -1.8 | -10.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 176-279 | 38.7 | -2.4 | -9.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 45-91 | 33.1 | -5.3 | -17.2 |  |
| follow_move+money_delta | close | 1-3k bets | 213-260 | 45.0 | 0.2 | -8.6 |  |
| money_delta+money_level | close | 1-3k bets | 128-120 | 51.6 | 4.0 | 4.5 |  |
| money_delta+money_moving | close | 1-3k bets | 308-431 | 41.7 | -0.9 | -9.6 |  |
| money_delta+pin_value | close | 1-3k bets | 91-78 | 53.8 | 6.8 | 11.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 308-427 | 41.9 | -0.7 | -9.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 152-168 | 47.5 | 2.1 | -2.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 29-46 | 38.7 | 0.3 | 3.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 70-50 | 58.3 | 10.9 | 12.9 |  |
| pin_move+pin_rlm | close | 1-3k bets | 184-189 | 49.3 | 6.0 | 8.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 53-53 | 50.0 | 4.1 | 9.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 195-234 | 45.5 | 3.9 | 4.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 104-134 | 43.7 | 2.4 | -3.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 190-226 | 45.7 | 4.1 | 5.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 34-49 | 41.0 | 1.4 | -1.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 287-360 | 44.4 | 1.4 | -3.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 146-192 | 43.2 | 0.2 | -10.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 111-97 | 53.4 | 5.2 | 3.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 279-349 | 44.4 | 1.4 | -2.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 162-160 | 50.3 | 6.1 | 7.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 50-42 | 54.3 | 6.4 | 4.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 287-360 | 44.4 | 1.4 | -3.0 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 23-58 | 28.4 | -8.4 | -23.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 153-170 | 47.4 | 4.7 | 2.7 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 170-276 | 38.1 | -2.9 | -10.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 156-199 | 43.9 | 0.7 | -4.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 77-120 | 39.1 | -0.5 | -6.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 153-170 | 47.4 | 4.7 | 2.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 144-240 | 37.5 | -2.3 | -8.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 95-163 | 36.8 | -4.6 | -20.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 40-52 | 43.5 | -3.8 | -5.4 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.6 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 73-63 | 53.7 | -1.2 | -4.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 81-110 | 42.4 | -6.2 | -0.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 57-54 | 51.4 | -2.2 | -4.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -2.5 | -8.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 67-70 | 48.9 | 1.2 | -0.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 11-13 | 45.8 | 3.8 | 3.1 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 80-111 | 41.9 | -6.3 | -0.2 |  |
| follow_move+money_moving | close | 3k+ bets | 245-296 | 45.3 | -3.2 | -10.6 |  |
| follow_move+pin_move | close | 3k+ bets | 244-252 | 49.2 | -0.8 | -3.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 74-87 | 46.0 | 3.4 | 2.8 |  |
| follow_move+pin_value | close | 3k+ bets | 73-81 | 47.4 | -2.3 | -10.6 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 111-145 | 43.4 | 0.7 | -4.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 244-297 | 45.1 | -2.9 | -9.9 |  |
| money_moving+pin_move | close | 3k+ bets | 167-217 | 43.5 | -4.7 | -11.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 82-115 | 41.6 | 0.5 | -5.4 |  |
| money_moving+pin_value | close | 3k+ bets | 91-124 | 42.3 | -6.1 | -15.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 107-141 | 43.1 | 0.5 | -5.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 490-578 | 45.9 | -1.7 | -6.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 79-100 | 44.1 | 1.1 | -0.8 |  |
| pin_move+pin_value | close | 3k+ bets | 89-110 | 44.7 | -4.8 | -15.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 74-87 | 46.0 | 2.1 | 0.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 165-219 | 43.0 | -4.9 | -12.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 20-27 | 42.6 | -4.6 | -19.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 74-87 | 46.0 | 3.4 | 2.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 84-118 | 41.6 | 0.3 | -5.8 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 20-22 | 47.6 | -1.0 | -9.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 91-125 | 42.1 | -6.4 | -15.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 111-145 | 43.4 | 0.7 | -4.9 |  |
| follow_move+money_delta | close | 3k+ bets | 87-120 | 42.0 | -1.6 | -8.7 |  |
| money_level+money_moving | close | 3k+ bets | 310-315 | 49.6 | -2.7 | -8.6 |  |
| money_level+sharp_gap | close | 3k+ bets | 303-313 | 49.2 | -2.8 | -8.5 |  |
| follow_move+money_level | close | 3k+ bets | 262-228 | 53.5 | -2.5 | -9.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-35 | 50.7 | 4.3 | 1.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 119-106 | 52.9 | -6.2 | -12.4 |  |
| money_level+pin_move | close | 3k+ bets | 151-161 | 48.4 | -5.6 | -12.8 |  |
| money_level+pin_value | close | 3k+ bets | 95-117 | 44.8 | -5.4 | -16.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-24 | 40.0 | -1.5 | -12.5 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 147-191 | 43.5 | 1.6 | -3.9 |  |
| money_delta+money_moving | close | 3k+ bets | 153-190 | 44.6 | 2.0 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 64-97 | 39.8 | -0.6 | -7.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 82-119 | 40.8 | -0.8 | -8.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 79-117 | 40.3 | -1.4 | -9.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 30-35 | 46.2 | 5.8 | 25.1 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 44-69 | 38.9 | -1.7 | -8.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 151-187 | 44.7 | 2.2 | 3.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 83-100 | 45.4 | 2.6 | 1.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 40-59 | 40.4 | 0.1 | -2.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-29 | 39.6 | -9.5 | -24.7 |  |
| money_delta+money_level | close | 3k+ bets | 57-57 | 50.0 | 3.9 | 0.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-23 | 52.1 | 7.1 | 7.6 |  |
| money_delta+pin_value | close | 3k+ bets | 45-51 | 46.9 | -0.3 | -7.6 |  |
| money_delta+pin_move | close | 3k+ bets | 70-93 | 42.9 | -2.3 | -6.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 51-63 | 44.7 | 3.5 | 4.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 61-71 | 46.2 | 4.1 | 4.7 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.6 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 191-164 | 53.8 | 0.7 | -8.8 |  |
| money_level+sharp_gap | close | <1k bets | 196-166 | 54.1 | 0.8 | -9.0 |  |
| money_moving+sharp_gap | close | <1k bets | 283-304 | 48.2 | 0.1 | -5.1 |  |
| consensus_gap+money_level | close | <1k bets | 68-47 | 59.1 | -0.8 | -12.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-62 | 41.5 | -5.9 | -14.8 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.5 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-31 | 49.2 | 3.4 | 15.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-64 | 40.7 | -6.3 | -16.1 |  |
| money_level+pin_move | close | <1k bets | 81-80 | 50.3 | -3.3 | -10.0 |  |
| money_level+pin_value | close | <1k bets | 52-50 | 51.0 | 1.0 | -4.3 |  |
| money_moving+pin_move | close | <1k bets | 81-89 | 47.6 | -0.2 | 5.3 |  |
| money_moving+pin_value | close | <1k bets | 49-41 | 54.4 | 6.6 | 17.5 |  |
| pin_move+pin_value | close | <1k bets | 52-47 | 52.5 | 3.0 | 3.0 |  |
| pin_move+sharp_gap | close | <1k bets | 81-90 | 47.4 | -0.8 | 2.8 |  |
| pin_value+sharp_gap | close | <1k bets | 48-40 | 54.5 | 6.5 | 18.0 |  |
| follow_move+money_delta | close | <1k bets | 43-57 | 43.0 | -0.3 | -0.8 |  |
| follow_move+money_moving | close | <1k bets | 146-134 | 52.1 | 3.2 | 2.3 |  |
| follow_move+pin_move | close | <1k bets | 107-106 | 50.2 | -0.2 | 2.8 |  |
| follow_move+sharp_gap | close | <1k bets | 146-134 | 52.1 | 2.8 | 0.6 |  |
| money_delta+money_moving | close | <1k bets | 62-98 | 38.8 | -2.0 | -1.1 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.4 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 62-98 | 38.8 | -2.0 | -1.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.8 | -1.4 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-34 | 42.4 | 2.2 | 9.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-42 | 44.7 | 3.1 | 8.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-45 | 53.1 | 11.6 | 29.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-39 | 51.2 | 10.9 | 27.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.3 | 25.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| follow_move+money_level | close | <1k bets | 168-109 | 60.6 | 2.9 | -5.0 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -5.9 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.5 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.7 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.6 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.6 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.3 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-26 | 52.7 | -2.4 | -17.9 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.7 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.5 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-33 | 51.5 | 6.6 | 32.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.2 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.6 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.6 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 11.8 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.1 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-29 | 38.3 | -6.1 | -24.2 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.2 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.4 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.8 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.8 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 86-71 | 54.8 | 1.7 | -0.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 99-109 | 47.6 | -1.0 | 5.0 |  |
| consensus_gap+pin_move | close | pin $1-2k | 87-77 | 53.0 | 1.1 | 7.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-23 | 47.7 | 5.6 | 26.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 122-127 | 49.0 | 1.8 | 0.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 97-107 | 47.5 | -0.4 | 5.9 |  |
| follow_move+money_moving | close | pin $1-2k | 357-388 | 47.9 | -1.0 | -4.8 |  |
| follow_move+pin_move | close | pin $1-2k | 398-417 | 48.8 | -1.1 | -4.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 124-130 | 48.8 | 3.4 | 7.4 |  |
| follow_move+pin_value | close | pin $1-2k | 138-144 | 48.9 | -0.7 | -7.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 174-182 | 48.9 | 3.6 | 4.9 |  |
| follow_move+sharp_gap | close | pin $1-2k | 361-387 | 48.3 | -0.6 | -4.3 |  |
| money_moving+pin_move | close | pin $1-2k | 317-338 | 48.4 | -0.5 | -1.3 |  |
| money_moving+pin_rlm | close | pin $1-2k | 141-156 | 47.5 | 3.0 | 7.8 |  |
| money_moving+pin_value | close | pin $1-2k | 167-193 | 46.4 | -2.1 | -7.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 171-175 | 49.4 | 3.9 | 6.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 631-691 | 47.7 | -0.6 | -4.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 142-145 | 49.5 | 4.1 | 10.9 |  |
| pin_move+pin_value | close | pin $1-2k | 170-191 | 47.1 | -2.7 | -9.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 135-130 | 50.9 | 4.6 | 10.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 320-343 | 48.3 | -0.4 | -1.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 37-43 | 46.2 | -2.0 | -7.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 124-130 | 48.8 | 3.4 | 7.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 145-163 | 47.1 | 2.9 | 6.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 39-38 | 50.6 | 1.6 | -3.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 167-190 | 46.8 | -1.6 | -6.8 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 174-182 | 48.9 | 3.6 | 4.9 |  |
| follow_move+money_level | close | pin $1-2k | 360-320 | 52.9 | -1.0 | -6.9 |  |
| money_level+rlm_ratio | close | pin $1-2k | 69-58 | 54.3 | 6.6 | 5.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 409-411 | 49.9 | -1.4 | -7.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-20 | 35.5 | -6.5 | -18.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 166-234 | 41.5 | -2.6 | -8.8 |  |
| money_level+money_moving | close | pin $1-2k | 412-415 | 49.8 | -1.6 | -8.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 139-108 | 56.3 | -0.4 | -3.9 |  |
| money_level+pin_value | close | pin $1-2k | 193-185 | 51.1 | 1.2 | -4.7 |  |
| money_level+pin_move | close | pin $1-2k | 293-283 | 50.9 | -1.6 | -7.2 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 101-128 | 44.1 | 0.0 | 1.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 117-147 | 44.3 | -1.3 | -0.2 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 62-86 | 41.9 | -2.0 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 82-109 | 42.9 | -0.4 | 2.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 101-130 | 43.7 | -0.4 | 0.4 |  |
| money_level+pin_rlm | close | pin $1-2k | 48-42 | 53.3 | 6.8 | 4.7 |  |
| follow_move+money_delta | close | pin $1-2k | 132-147 | 47.3 | 1.6 | -2.4 |  |
| money_delta+money_moving | close | pin $1-2k | 182-208 | 46.7 | 2.4 | 2.4 |  |
| money_delta+pin_move | close | pin $1-2k | 122-127 | 49.0 | 2.3 | 2.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 83-95 | 46.6 | 3.2 | 3.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 95-104 | 47.7 | 3.2 | 1.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 182-206 | 46.9 | 2.6 | 2.9 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.6 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 74-68 | 52.1 | 4.3 | 1.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 32-33 | 49.2 | 7.6 | 32.0 |  |
| money_delta+pin_value | close | pin $1-2k | 76-70 | 52.1 | 3.7 | 5.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 55-87 | 38.7 | -4.3 | -13.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-54 | 35.7 | -13.5 | -31.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 78-59 | 56.9 | -0.4 | -6.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 19-46 | 29.2 | -6.6 | -36.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 161-112 | 59.0 | -4.8 | -9.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 85-129 | 39.7 | -8.2 | -12.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 73-70 | 51.0 | -1.5 | -5.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 84-91 | 48.0 | 3.2 | 6.7 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-20 | 23.1 | -11.3 | -49.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 86-133 | 39.3 | -8.6 | -12.1 |  |
| follow_move+money_delta | close | pin $2k+ | 79-114 | 40.9 | 0.8 | -7.8 |  |
| follow_move+money_level | close | pin $2k+ | 317-222 | 58.8 | -0.3 | -5.0 |  |
| follow_move+money_moving | close | pin $2k+ | 264-294 | 47.3 | 0.7 | -4.3 |  |
| follow_move+pin_move | close | pin $2k+ | 355-338 | 51.2 | 2.0 | 0.6 |  |
| follow_move+pin_value | close | pin $2k+ | 76-67 | 53.1 | 4.9 | 7.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 104-151 | 40.8 | 4.1 | -2.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 259-295 | 46.8 | 0.4 | -4.9 |  |
| money_delta+money_level | close | pin $2k+ | 53-50 | 51.5 | 7.0 | 4.4 |  |
| money_delta+money_moving | close | pin $2k+ | 144-218 | 39.8 | 1.4 | -5.6 |  |
| money_delta+pin_move | close | pin $2k+ | 77-121 | 38.9 | -2.5 | -12.1 |  |
| money_delta+pin_value | close | pin $2k+ | 46-56 | 45.1 | 1.2 | -2.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 50-79 | 38.8 | 2.2 | -5.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 142-216 | 39.7 | 1.2 | -5.7 |  |
| money_level+money_moving | close | pin $2k+ | 370-356 | 51.0 | -1.9 | -7.3 |  |
| money_level+pin_move | close | pin $2k+ | 237-202 | 54.0 | -1.7 | -5.5 |  |
| money_level+pin_value | close | pin $2k+ | 116-118 | 49.6 | -0.6 | -8.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 35-35 | 50.0 | 5.3 | 1.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 365-361 | 50.3 | -2.4 | -7.9 |  |
| money_moving+pin_move | close | pin $2k+ | 238-278 | 46.1 | -0.0 | -4.4 |  |
| money_moving+pin_value | close | pin $2k+ | 125-148 | 45.8 | -0.6 | -1.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 104-149 | 41.1 | 4.5 | -1.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 547-663 | 45.2 | -0.8 | -5.7 |  |
| pin_move+pin_value | close | pin $2k+ | 113-112 | 50.2 | 1.5 | -4.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 83-103 | 44.6 | 6.7 | 7.3 |  |
| pin_move+sharp_gap | close | pin $2k+ | 236-281 | 45.6 | -0.4 | -4.9 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 13-16 | 44.8 | 1.4 | -13.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 125-153 | 45.0 | -1.6 | -3.1 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 104-151 | 40.8 | 4.1 | -2.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-40 | 24.5 | -9.5 | -31.7 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-23 | 30.3 | -4.0 | -35.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 85-117 | 42.1 | 6.3 | 4.1 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 161-209 | 43.5 | 6.2 | 4.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 108-180 | 37.5 | 2.5 | -3.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 80-121 | 39.8 | 5.0 | -0.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 94-126 | 42.7 | 5.9 | 4.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 114-139 | 45.1 | 6.5 | 6.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 52-88 | 37.1 | 4.8 | 2.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 85-117 | 42.1 | 6.3 | 4.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 108-182 | 37.2 | 2.2 | -4.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 61-104 | 37.0 | 4.5 | -1.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 79-121 | 39.5 | 4.6 | -0.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 55-104 | 34.6 | -0.3 | -10.6 |  |
| money_level+pin_rlm | close | pin $2k+ | 35-26 | 57.4 | 13.7 | 15.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 19-31 | 38.0 | -2.3 | -7.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 45-76 | 37.2 | 0.6 | -9.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-20 | 44.4 | 1.0 | 12.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 55-61 | 47.4 | -2.5 | -8.9 |  |
| money_level+money_moving | close | pin limit <$1k | 134-148 | 47.5 | -2.3 | -9.2 |  |
| money_level+sharp_gap | close | pin limit <$1k | 131-141 | 48.2 | -1.7 | -8.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 232-237 | 49.5 | -0.4 | -3.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 42-43 | 49.4 | -0.7 | -8.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 29-25 | 53.7 | 4.8 | 9.5 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 59-54 | 52.2 | 2.9 | 2.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 141-148 | 48.8 | -1.1 | -6.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 146-146 | 50.0 | 0.1 | -4.1 |  |
| money_level+pin_move | close | pin limit <$1k | 102-107 | 48.8 | -1.1 | -7.1 |  |
| money_level+pin_value | close | pin limit <$1k | 106-89 | 54.4 | 4.6 | 2.8 |  |
| pin_move+pin_value | close | pin limit <$1k | 88-72 | 55.0 | 5.1 | 7.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 32-19 | 62.7 | 13.2 | 16.9 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 38-40 | 48.7 | -0.2 | -2.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 40-42 | 48.8 | -0.3 | -2.2 |  |
| follow_move+money_level | close | pin limit <$1k | 115-120 | 48.9 | -1.2 | -7.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 123-132 | 48.2 | -1.7 | -7.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 78-56 | 58.2 | 8.2 | 10.5 |  |
| money_moving+pin_move | close | pin limit <$1k | 116-125 | 48.1 | -1.7 | -6.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 88-73 | 54.7 | 4.9 | 6.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 117-124 | 48.5 | -1.3 | -5.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 90-78 | 53.6 | 3.8 | 4.4 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 92-83 | 52.6 | 2.5 | 1.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 60-51 | 54.1 | 4.1 | 3.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 82-80 | 50.6 | 0.7 | -0.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-10 | 58.3 | 10.1 | 29.5 |  |
| money_delta+money_level | close | pin limit <$1k | 28-33 | 45.9 | -4.3 | -12.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 32-15 | 68.1 | 18.4 | 39.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 81-78 | 50.9 | 1.1 | 0.4 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 45-52 | 46.4 | -3.3 | -6.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 9-5 | 64.3 | 17.4 | 54.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 37-33 | 52.9 | 3.5 | 7.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 66-55 | 54.5 | 5.0 | 12.1 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 68-57 | 54.4 | 4.6 | 8.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 27-12 | 69.2 | 19.6 | 43.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 69-57 | 54.8 | 5.2 | 12.2 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 9-4 | 69.2 | 20.7 | 32.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 26-15 | 63.4 | 13.2 | 21.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 27-26 | 50.9 | 1.3 | -1.9 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 43-46 | 48.3 | -1.5 | -6.9 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 52-45 | 53.6 | 3.8 | 3.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 87-70 | 55.4 | 5.5 | 6.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 45-41 | 52.3 | 2.5 | 0.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 54-51 | 51.4 | 1.5 | -1.0 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 81-67 | 54.7 | 4.9 | 5.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 52-47 | 52.5 | 2.7 | 1.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 25-23 | 52.1 | 2.7 | 0.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 52-45 | 53.6 | 3.8 | 3.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 51-40 | 56.0 | 6.2 | 7.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 87-70 | 55.4 | 5.5 | 6.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-20 | 55.6 | 5.3 | 6.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 30-26 | 53.6 | 3.7 | 3.7 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 27-13 | 67.5 | 17.3 | 29.3 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 9-6 | 60.0 | 11.4 | 15.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.6 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-9 | 25.0 | -15.3 | -19.1 | -0.02 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.4 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 65-78 | 45.5 | 8.5 | 20.4 | 0.43 |
| rlm_quiet | early | pin $1-2k | 4-9 | 30.8 | -4.3 | -3.0 | -0.42 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -15.9 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 1-2 | 33.3 | -15.6 | -38.4 | -0.33 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.3 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 21-32 | 39.6 | -10.6 | -23.6 | 0.2 |
| pin_move | early | pin $1-2k | 7-16 | 30.4 | -20.1 | -38.0 | 0.3 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.3 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 15-22 | 40.5 | -9.9 | -24.1 | 0.34 |
| money_delta | early | 1-3k bets | 2-2 | 50.0 | 5.6 | -7.4 | -0.43 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 12-12 | 50.0 | 10.8 | 17.5 | 1.02 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.2 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.3 | 88.6 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -18.8 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.1 | -100.0 | -1.57 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 28-23 | 54.9 | 3.8 | -1.1 | 0.09 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.0 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1077-947 | 53.2 | 2.5 | -2.1 | 0.12 |
| follow_move | early | pin $1-2k | 50-43 | 53.8 | 4.2 | 2.6 | -0.39 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.2 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 73-66 | 52.5 | 2.6 | -0.5 | -0.14 |
| rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 25.8 | 75.0 | -0.12 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.5 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 40-36 | 52.6 | 14.3 | 42.0 | 0.48 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.7 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 11-2 | 84.6 | 41.3 | 70.0 | 0.38 |
| money_level | early | 1-3k bets | 35-20 | 63.6 | 8.1 | 4.5 | 0.12 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.4 | -7.7 | -0.39 |
| money_level | early | <1k bets | 257-174 | 59.6 | 0.7 | -6.7 | -0.2 |
| money_level | early | pin $1-2k | 28-15 | 65.1 | 3.7 | 1.8 | 0.0 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.6 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 35-33 | 51.5 | -0.1 | -3.5 | 0.25 |
| sharp_gap | early | 1-3k bets | 31-24 | 56.4 | 9.2 | 19.7 | -0.03 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.5 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 212-182 | 53.8 | 4.8 | 7.2 | 0.26 |
| sharp_gap | early | pin $1-2k | 20-21 | 48.8 | -4.0 | -10.8 | -0.41 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -6.1 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 39-23 | 62.9 | 14.6 | 28.2 | 0.18 |
| money_moving | early | 1-3k bets | 28-12 | 70.0 | 20.1 | 33.7 | 0.09 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.2 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 155-127 | 55.0 | 4.4 | 6.2 | 0.2 |
| money_moving | early | pin $1-2k | 12-13 | 48.0 | -7.1 | -24.5 | 0.21 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.3 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.6 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 15-11 | 57.7 | 9.2 | 8.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.4 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 69-74 | 48.3 | -0.9 | -8.8 | 0.11 |
| pin_value | early | pin $1-2k | 23-36 | 39.0 | -8.7 | -26.9 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 62-51 | 54.9 | 5.1 | 3.8 | 0.05 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.6 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 11-18 | 37.9 | -8.1 | -19.4 | -0.06 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.1 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 531-559 | 48.7 | -1.9 | -8.7 | 0.42 |
| consensus_gap | early | pin $1-2k | 30-33 | 47.6 | -2.3 | -11.4 | 0.37 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.1 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 30-43 | 41.1 | -9.0 | -17.8 | 0.21 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.4 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-2 | 50.0 | 5.6 | -7.4 | -0.43 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -10.1 | -37.7 | -0.57 |
| money_level+money_moving | early | 1-3k bets | 19-5 | 79.2 | 23.7 | 33.1 | 0.26 |
| money_level+pin_value | early | 1-3k bets | 8-5 | 61.5 | 11.9 | 15.8 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 22-13 | 62.9 | 11.4 | 14.6 | 0.09 |
| money_moving+pin_value | early | 1-3k bets | 8-4 | 66.7 | 17.2 | 24.8 | -0.08 |
| money_moving+sharp_gap | early | 1-3k bets | 17-8 | 68.0 | 21.2 | 40.4 | 0.1 |
| pin_value+sharp_gap | early | 1-3k bets | 10-5 | 66.7 | 16.8 | 25.6 | -0.2 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 7-6 | 53.8 | 7.1 | -6.3 | 0.33 |
| consensus_gap+pin_value | early | 1-3k bets | 8-5 | 61.5 | 14.8 | 14.3 | 0.23 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.3 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 9-8 | 52.9 | 5.2 | -1.0 | -0.24 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-9 | 25.0 | -15.3 | -19.1 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -18.7 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 6-7 | 46.2 | -9.5 | -25.9 | 0.12 |
| consensus_gap+sharp_gap | early | 1-3k bets | 6-8 | 42.9 | 2.9 | 11.4 | -0.01 |
| follow_move+money_level | early | 1-3k bets | 21-11 | 65.6 | 10.0 | 3.6 | 0.18 |
| follow_move+sharp_gap | early | 1-3k bets | 16-10 | 61.5 | 12.7 | 25.9 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 25.8 | 75.0 | -0.12 |
| money_level+rlm_ratio | early | 1-3k bets | 5-1 | 83.3 | 32.1 | 60.3 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 7-3 | 70.0 | 25.8 | 75.0 | -0.12 |
| follow_move+money_moving | early | 1-3k bets | 15-5 | 75.0 | 23.4 | 26.1 | 0.21 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.9 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 7-5 | 58.3 | 16.4 | 45.5 | -0.1 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.4 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.6 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.3 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.5 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | 3.3 | 57.6 | -0.24 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.1 | -6.5 | 0.65 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.4 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-1 | 50.0 | 1.4 | -7.7 | 0.0 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 1.4 | -7.7 | 0.0 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 84.7 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 84.7 | 0.0 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.4 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.5 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -24.8 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.9 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.4 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.5 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.1 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 24.6 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -4.7 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.3 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.3 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.1 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 84-70 | 54.5 | 0.2 | 1.1 | 1.0 |
| consensus_gap+money_level | early | <1k bets | 65-43 | 60.2 | -4.0 | -7.6 | -0.04 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 124-58 | 68.1 | 7.8 | 0.4 | 0.06 |
| follow_move+sharp_gap | early | <1k bets | 106-62 | 63.1 | 13.7 | 24.3 | 0.47 |
| money_level+sharp_gap | early | <1k bets | 144-92 | 61.0 | 4.8 | -0.6 | 0.04 |
| follow_move+money_moving | early | <1k bets | 76-51 | 59.8 | 8.5 | 21.7 | 0.44 |
| money_level+money_moving | early | <1k bets | 90-57 | 61.2 | 3.7 | -2.2 | -0.03 |
| money_moving+sharp_gap | early | <1k bets | 97-77 | 55.7 | 7.3 | 16.8 | 0.37 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.7 | -4.6 | 0.59 |
| follow_move+money_delta | early | <1k bets | 6-6 | 50.0 | 10.8 | 40.1 | 1.34 |
| money_delta+money_level | early | <1k bets | 4-5 | 44.4 | 1.6 | -7.0 | 1.5 |
| money_delta+money_moving | early | <1k bets | 11-12 | 47.8 | 9.1 | 14.3 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 10-10 | 50.0 | 11.9 | 21.9 | 1.23 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 65-78 | 45.5 | 8.5 | 20.4 | 0.43 |
| money_moving+rlm_quiet | early | <1k bets | 24-25 | 49.0 | 10.0 | 52.6 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 31-29 | 51.7 | 14.3 | 48.4 | 0.2 |
| follow_move+rlm_ratio | early | <1k bets | 40-36 | 52.6 | 14.3 | 42.0 | 0.48 |
| rlm_quiet+rlm_ratio | early | <1k bets | 27-23 | 54.0 | 17.5 | 62.8 | 0.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 40-36 | 52.6 | 14.3 | 42.0 | 0.48 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.0 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.4 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-32 | 45.8 | -1.6 | -14.3 | 0.22 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.3 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.1 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.6 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.1 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.8 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.2 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.9 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.9 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -18.8 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.7 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.4 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -51.1 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.4 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.4 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.7 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-15 | 57.1 | 18.3 | 85.7 | 1.0 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.0 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.4 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 5.2 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.2 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.2 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.0 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.6 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | -0.4 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 10-5 | 66.7 | 4.2 | 11.4 | 0.19 |
| consensus_gap+money_moving | early | pin $1-2k | 3-3 | 50.0 | -6.5 | -3.0 | 0.25 |
| consensus_gap+pin_value | early | pin $1-2k | 11-13 | 45.8 | 1.7 | -15.5 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-9 | 30.8 | -4.3 | -3.0 | -0.42 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.7 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 10-9 | 52.6 | -1.8 | 3.8 | -0.72 |
| money_level+money_moving | early | pin $1-2k | 11-8 | 57.9 | -2.1 | -11.0 | 0.09 |
| money_level+pin_value | early | pin $1-2k | 3-5 | 37.5 | -14.0 | -30.1 | 0.59 |
| money_moving+pin_value | early | pin $1-2k | 2-4 | 33.3 | -20.4 | -38.7 | 0.78 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.0 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -19.1 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -12.7 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -40.3 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -36.2 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.4 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -36.2 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 17-11 | 60.7 | 0.7 | -4.1 | -0.28 |
| money_moving+sharp_gap | early | pin $1-2k | 6-10 | 37.5 | -16.4 | -41.0 | 0.17 |
| pin_value+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -24.9 | -53.0 | -0.14 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -3.9 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.1 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.1 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.3 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 13-7 | 65.0 | 2.5 | -1.1 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.1 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 5-3 | 62.5 | -0.6 | -10.1 | -0.11 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 6-5 | 54.5 | 0.8 | -7.9 | -0.77 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.1 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 3-3 | 50.0 | 0.8 | -10.9 | 0.1 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 2-6 | 25.0 | -23.7 | -54.0 | 0.25 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.9 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.2 | -33.3 | 0.09 |
| money_level+pin_move | early | pin $1-2k | 2-1 | 66.7 | 18.4 | 26.3 | -0.33 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -38.9 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -18.7 | -53.8 | -1.07 |
| money_moving+pin_move | early | pin $1-2k | 1-0 | 100.0 | 52.4 | 84.7 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.3 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.4 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 4.9 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -28.1 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -15.9 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.1 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.0 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.3 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.3 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 29-20 | 59.2 | 9.7 | 10.3 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.6 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 14-8 | 63.6 | 13.6 | 20.6 | 0.32 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.0 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-8 | 65.2 | 15.3 | 23.5 | 0.13 |
| consensus_gap+follow_move | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -17.1 | 0.39 |
| consensus_gap+money_level | early | pin limit <$1k | 7-7 | 50.0 | -4.3 | -11.4 | 0.29 |
| consensus_gap+pin_value | early | pin limit <$1k | 24-24 | 50.0 | 1.2 | -5.9 | 0.25 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 20.7 | 59.1 | 0.83 |
| follow_move+money_level | early | pin limit <$1k | 17-14 | 54.8 | 3.7 | 3.7 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 23-17 | 57.5 | 8.0 | 8.8 | -0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 19-10 | 65.5 | 18.0 | 26.2 | 0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 11-2 | 84.6 | 41.3 | 70.0 | 0.38 |
| money_level+rlm_ratio | early | pin limit <$1k | 10-1 | 90.9 | 46.7 | 77.0 | 0.47 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 29.9 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 11-2 | 84.6 | 41.3 | 70.0 | 0.38 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 28.9 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.0 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.3 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.6 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.1 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 11.1 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.7 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.3 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.2 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.5 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.4 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.4 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.8 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.9 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 49.6 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.6 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | -0.4 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.4 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 119-173 | 40.8 | -1.0 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 46-62 | 42.6 | -0.1 | -5.9 |  |
| rlm_quiet | close | <1k bets | 24-30 | 44.4 | 2.2 | -5.9 |  |
| rlm_quiet | close | pin $1-2k | 47-85 | 35.6 | -7.7 | -19.0 |  |
| rlm_quiet | close | pin $2k+ | 55-65 | 45.8 | 8.1 | -1.0 |  |
| rlm_quiet | close | pin limit <$1k | 37-37 | 50.0 | 0.0 | -4.2 |  |
| pin_move | close | 1-3k bets | 312-316 | 49.7 | -0.1 | -3.1 |  |
| pin_move | close | 3k+ bets | 122-129 | 48.6 | -1.1 | -6.1 |  |
| pin_move | close | <1k bets | 67-72 | 48.2 | -2.4 | -7.3 |  |
| pin_move | close | pin $1-2k | 235-238 | 49.7 | -0.7 | -2.6 |  |
| pin_move | close | pin $2k+ | 177-194 | 47.7 | -1.5 | -8.9 |  |
| pin_move | close | pin limit <$1k | 89-85 | 51.1 | 1.3 | 0.3 |  |
| money_delta | close | 1-3k bets | 202-260 | 43.7 | -0.9 | -7.4 |  |
| money_delta | close | 3k+ bets | 81-110 | 42.4 | -0.6 | -1.6 |  |
| money_delta | close | <1k bets | 39-62 | 38.6 | -3.8 | -21.8 |  |
| money_delta | close | pin $1-2k | 116-118 | 49.6 | 3.7 | 3.5 |  |
| money_delta | close | pin $2k+ | 83-117 | 41.5 | 0.4 | -11.6 |  |
| money_delta | close | pin limit <$1k | 50-54 | 48.1 | -1.8 | -3.7 |  |
| pin_rlm | close | 1-3k bets | 88-97 | 47.6 | 5.3 | 16.0 |  |
| pin_rlm | close | 3k+ bets | 32-48 | 40.0 | -2.2 | -12.5 |  |
| pin_rlm | close | <1k bets | 21-22 | 48.8 | 8.0 | 8.4 |  |
| pin_rlm | close | pin $1-2k | 61-68 | 47.3 | 3.2 | 9.2 |  |
| pin_rlm | close | pin $2k+ | 39-70 | 35.8 | 0.8 | -5.6 |  |
| pin_rlm | close | pin limit <$1k | 41-29 | 58.6 | 9.2 | 24.9 |  |
| follow_move | close | 1-3k bets | 555-485 | 53.4 | 1.7 | -4.4 |  |
| follow_move | close | 3k+ bets | 193-180 | 51.7 | -0.2 | -4.6 |  |
| follow_move | close | <1k bets | 124-111 | 52.8 | -0.6 | -11.3 |  |
| follow_move | close | pin $1-2k | 262-289 | 47.5 | -3.7 | -11.5 |  |
| follow_move | close | pin $2k+ | 224-186 | 54.6 | 2.5 | -3.6 |  |
| follow_move | close | pin limit <$1k | 108-105 | 50.7 | 0.6 | -3.3 |  |
| rlm_ratio | close | 1-3k bets | 128-156 | 45.1 | 0.3 | -2.9 |  |
| rlm_ratio | close | 3k+ bets | 49-46 | 51.6 | 7.0 | 12.7 |  |
| rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| rlm_ratio | close | pin $1-2k | 70-75 | 48.3 | 1.6 | 1.1 |  |
| rlm_ratio | close | pin $2k+ | 40-54 | 42.6 | 4.1 | -5.5 |  |
| rlm_ratio | close | pin limit <$1k | 44-34 | 56.4 | 6.7 | 8.9 |  |
| money_level | close | 1-3k bets | 705-503 | 58.4 | 2.7 | -2.1 |  |
| money_level | close | 3k+ bets | 247-196 | 55.8 | 0.6 | -3.1 |  |
| money_level | close | <1k bets | 149-124 | 54.6 | -1.4 | -12.6 |  |
| money_level | close | pin $1-2k | 325-283 | 53.5 | -0.5 | -4.9 |  |
| money_level | close | pin $2k+ | 285-222 | 56.2 | -1.2 | -7.4 |  |
| money_level | close | pin limit <$1k | 127-122 | 51.0 | 0.9 | -3.0 |  |
| sharp_gap | close | 1-3k bets | 532-630 | 45.8 | -1.6 | -8.3 |  |
| sharp_gap | close | 3k+ bets | 214-220 | 49.3 | 1.9 | 4.2 |  |
| sharp_gap | close | <1k bets | 117-143 | 45.0 | -3.2 | -16.0 |  |
| sharp_gap | close | pin $1-2k | 281-309 | 47.6 | -1.2 | -5.1 |  |
| sharp_gap | close | pin $2k+ | 227-263 | 46.3 | 0.1 | -3.5 |  |
| sharp_gap | close | pin limit <$1k | 119-122 | 49.4 | -0.4 | -1.6 |  |
| money_moving | close | 1-3k bets | 535-629 | 46.0 | -1.9 | -8.8 |  |
| money_moving | close | 3k+ bets | 213-222 | 49.0 | 1.3 | 2.7 |  |
| money_moving | close | <1k bets | 115-143 | 44.6 | -3.2 | -15.0 |  |
| money_moving | close | pin $1-2k | 277-314 | 46.9 | -2.2 | -6.4 |  |
| money_moving | close | pin $2k+ | 228-261 | 46.6 | 0.3 | -3.4 |  |
| money_moving | close | pin limit <$1k | 113-129 | 46.7 | -3.0 | -6.8 |  |
| pin_value | close | 1-3k bets | 222-235 | 48.6 | 0.8 | -0.3 |  |
| pin_value | close | 3k+ bets | 84-86 | 49.4 | 0.9 | -3.4 |  |
| pin_value | close | <1k bets | 56-45 | 55.4 | 8.2 | 11.1 |  |
| pin_value | close | pin $1-2k | 167-188 | 47.0 | -1.2 | -4.9 |  |
| pin_value | close | pin $2k+ | 101-114 | 47.0 | 1.0 | -1.6 |  |
| pin_value | close | pin limit <$1k | 94-64 | 59.5 | 9.9 | 15.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.3 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.3 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 212-280 | 43.1 | -4.7 | -12.9 |  |
| consensus_gap | close | 3k+ bets | 82-97 | 45.8 | -1.8 | 4.4 |  |
| consensus_gap | close | <1k bets | 40-78 | 33.9 | -9.6 | -30.7 |  |
| consensus_gap | close | pin $1-2k | 111-121 | 47.8 | -1.1 | -0.9 |  |
| consensus_gap | close | pin $2k+ | 84-109 | 43.5 | -5.4 | -8.2 |  |
| consensus_gap | close | pin limit <$1k | 51-43 | 54.3 | 4.1 | 5.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 89-80 | 52.7 | 0.8 | -0.8 |  |
| consensus_gap+money_level | close | 1-3k bets | 142-97 | 59.4 | 0.6 | 1.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 99-153 | 39.3 | -5.5 | -10.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 55-56 | 49.5 | -1.2 | 1.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 88-101 | 46.6 | 0.8 | -1.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 97-156 | 38.3 | -5.7 | -11.6 |  |
| follow_move+money_level | close | 1-3k bets | 374-254 | 59.6 | 3.2 | -2.8 |  |
| follow_move+money_moving | close | 1-3k bets | 307-321 | 48.9 | -0.6 | -6.5 |  |
| follow_move+pin_move | close | 1-3k bets | 226-226 | 50.0 | -0.1 | -4.8 |  |
| follow_move+pin_value | close | 1-3k bets | 75-77 | 49.3 | 0.7 | -6.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 308-319 | 49.1 | -0.1 | -5.1 |  |
| money_level+money_moving | close | 1-3k bets | 383-337 | 53.2 | 0.7 | -3.4 |  |
| money_level+pin_move | close | 1-3k bets | 194-177 | 52.3 | -0.4 | -4.6 |  |
| money_level+pin_value | close | 1-3k bets | 112-101 | 52.6 | 3.0 | -1.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 373-331 | 53.0 | 0.8 | -2.9 |  |
| money_moving+pin_move | close | 1-3k bets | 195-213 | 47.8 | -1.1 | -3.5 |  |
| money_moving+pin_value | close | 1-3k bets | 102-122 | 45.5 | -1.9 | -5.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 508-601 | 45.8 | -1.7 | -7.9 |  |
| pin_move+pin_value | close | 1-3k bets | 101-101 | 50.0 | 1.0 | -1.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 202-212 | 48.8 | 0.0 | -1.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 104-125 | 45.4 | -1.8 | -5.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 119-173 | 40.8 | -1.0 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 64-106 | 37.6 | -4.2 | -10.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 26-68 | 27.7 | -9.4 | -25.3 |  |
| follow_move+money_delta | close | 1-3k bets | 96-112 | 46.2 | -0.9 | -8.3 |  |
| money_delta+money_level | close | 1-3k bets | 75-75 | 50.0 | 2.1 | 3.4 |  |
| money_delta+money_moving | close | 1-3k bets | 142-210 | 40.3 | -2.7 | -11.3 |  |
| money_delta+pin_value | close | 1-3k bets | 45-46 | 49.5 | 1.9 | -1.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 141-208 | 40.4 | -2.7 | -11.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 71-84 | 45.8 | -1.6 | -1.9 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 17-29 | 37.0 | -0.2 | 11.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 39-30 | 56.5 | 8.4 | 8.8 |  |
| pin_move+pin_rlm | close | 1-3k bets | 80-80 | 50.0 | 5.6 | 11.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 29-24 | 54.7 | 8.5 | 30.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 88-97 | 47.6 | 5.3 | 16.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 49-57 | 46.2 | 3.1 | 11.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 83-94 | 46.9 | 4.6 | 15.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 19-30 | 38.8 | -1.6 | 4.1 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 128-156 | 45.1 | 0.3 | -2.9 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 66-78 | 45.8 | -0.2 | -7.5 |  |
| money_level+rlm_ratio | close | 1-3k bets | 59-57 | 50.9 | 1.2 | -1.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 122-151 | 44.7 | -0.2 | -3.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 68-68 | 50.0 | 4.1 | 3.7 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 25-22 | 53.2 | 5.2 | 2.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 128-156 | 45.1 | 0.3 | -2.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 12-30 | 28.6 | -7.0 | -7.2 |  |
| follow_move+pin_rlm | close | 1-3k bets | 63-72 | 46.7 | 2.2 | -2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 57-106 | 35.0 | -6.8 | -15.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 54-70 | 43.5 | -0.4 | -6.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 25-42 | 37.3 | -2.4 | -13.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 63-72 | 46.7 | 2.2 | -2.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 52-88 | 37.1 | -3.0 | -7.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 31-55 | 36.0 | -7.6 | -23.4 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 14-21 | 40.0 | -5.5 | -22.1 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.5 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 31-27 | 53.4 | 3.7 | 4.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 34-52 | 39.5 | -4.5 | 15.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 23-19 | 54.8 | 4.5 | 10.3 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -6.3 | 6.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 36-33 | 52.2 | 5.7 | 6.8 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 4-6 | 40.0 | -0.6 | 14.9 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-52 | 40.2 | -3.7 | 18.4 |  |
| follow_move+money_moving | close | 3k+ bets | 104-108 | 49.1 | -0.1 | -2.6 |  |
| follow_move+pin_move | close | 3k+ bets | 93-93 | 50.0 | -0.1 | -2.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 30-33 | 47.6 | 3.2 | 5.1 |  |
| follow_move+pin_value | close | 3k+ bets | 34-33 | 50.7 | 0.8 | -4.7 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 49-46 | 51.6 | 7.0 | 12.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 106-107 | 49.8 | 1.1 | -0.5 |  |
| money_moving+pin_move | close | 3k+ bets | 72-85 | 45.9 | -2.2 | -8.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 31-47 | 39.7 | -2.2 | -12.8 |  |
| money_moving+pin_value | close | 3k+ bets | 41-49 | 45.6 | -1.9 | -6.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 47-44 | 51.6 | 7.1 | 13.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 206-212 | 49.3 | 1.8 | 4.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 31-42 | 42.5 | -1.2 | -6.9 |  |
| pin_move+pin_value | close | 3k+ bets | 34-40 | 45.9 | -3.6 | -13.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 33-34 | 49.3 | 3.7 | 7.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 72-85 | 45.9 | -1.9 | -8.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-15 | 28.6 | -17.5 | -45.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 30-33 | 47.6 | 3.2 | 5.1 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 32-48 | 40.0 | -2.2 | -12.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 9-10 | 47.4 | -2.9 | -10.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 41-48 | 46.1 | -1.5 | -5.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 49-46 | 51.6 | 7.0 | 12.7 |  |
| follow_move+money_delta | close | 3k+ bets | 39-48 | 44.8 | -0.2 | -4.5 |  |
| money_level+money_moving | close | 3k+ bets | 143-121 | 54.2 | 2.0 | 0.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 142-118 | 54.6 | 2.7 | 1.9 |  |
| follow_move+money_level | close | 3k+ bets | 120-91 | 56.9 | 0.5 | -3.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 23-12 | 65.7 | 18.8 | 35.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 45-46 | 49.5 | -7.1 | -14.1 |  |
| money_level+pin_move | close | 3k+ bets | 67-62 | 51.9 | -1.5 | -4.5 |  |
| money_level+pin_value | close | 3k+ bets | 48-43 | 52.7 | 2.5 | -2.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 7-12 | 36.8 | -0.8 | -5.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 46-62 | 42.6 | -0.1 | -5.9 |  |
| money_delta+money_moving | close | 3k+ bets | 62-84 | 42.5 | 0.4 | 3.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 20-26 | 43.5 | 1.9 | 4.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 25-34 | 42.4 | 0.0 | -2.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 23-33 | 41.1 | -1.3 | -3.6 |  |
| consensus_gap+money_delta | close | 3k+ bets | 12-23 | 34.3 | -3.9 | 18.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 11-25 | 30.6 | -11.9 | -26.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 60-81 | 42.6 | 0.6 | 4.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 26-32 | 44.8 | 0.6 | -2.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 11-19 | 36.7 | -5.9 | -12.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 7-12 | 36.8 | -13.2 | -29.6 |  |
| money_delta+money_level | close | 3k+ bets | 31-22 | 58.5 | 12.7 | 18.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 15-9 | 62.5 | 17.9 | 34.6 |  |
| money_delta+pin_value | close | 3k+ bets | 18-19 | 48.6 | 2.8 | -8.3 |  |
| money_delta+pin_move | close | 3k+ bets | 35-43 | 44.9 | -0.4 | -8.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 21-28 | 42.9 | 1.0 | -8.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 29-25 | 53.7 | 9.5 | 18.4 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.3 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 78-82 | 48.8 | -4.0 | -16.8 |  |
| money_level+sharp_gap | close | <1k bets | 81-82 | 49.7 | -3.4 | -16.2 |  |
| money_moving+sharp_gap | close | <1k bets | 113-141 | 44.5 | -3.5 | -16.1 |  |
| consensus_gap+money_level | close | <1k bets | 19-27 | 41.3 | -14.5 | -36.5 |  |
| consensus_gap+money_moving | close | <1k bets | 17-40 | 29.8 | -11.7 | -34.9 |  |
| consensus_gap+pin_move | close | <1k bets | 6-13 | 31.6 | -18.3 | -26.5 |  |
| consensus_gap+pin_value | close | <1k bets | 14-14 | 50.0 | 8.0 | 15.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-41 | 29.3 | -12.0 | -36.0 |  |
| money_level+pin_move | close | <1k bets | 34-38 | 47.2 | -7.0 | -17.1 |  |
| money_level+pin_value | close | <1k bets | 18-18 | 50.0 | -0.3 | -6.8 |  |
| money_moving+pin_move | close | <1k bets | 36-44 | 45.0 | -3.0 | -7.8 |  |
| money_moving+pin_value | close | <1k bets | 17-16 | 51.5 | 6.1 | 14.9 |  |
| pin_move+pin_value | close | <1k bets | 25-20 | 55.6 | 7.3 | 12.9 |  |
| pin_move+sharp_gap | close | <1k bets | 36-45 | 44.4 | -4.2 | -12.9 |  |
| pin_value+sharp_gap | close | <1k bets | 17-15 | 53.1 | 7.1 | 18.5 |  |
| follow_move+money_delta | close | <1k bets | 18-21 | 46.2 | 3.4 | -5.7 |  |
| follow_move+money_moving | close | <1k bets | 57-65 | 46.7 | -3.4 | -14.0 |  |
| follow_move+pin_move | close | <1k bets | 42-45 | 48.3 | -3.1 | -10.4 |  |
| follow_move+sharp_gap | close | <1k bets | 59-65 | 47.6 | -3.3 | -16.2 |  |
| money_delta+money_moving | close | <1k bets | 27-46 | 37.0 | -3.4 | -23.1 |  |
| money_delta+pin_move | close | <1k bets | 13-18 | 41.9 | -2.2 | -18.2 |  |
| money_delta+sharp_gap | close | <1k bets | 27-46 | 37.0 | -3.4 | -23.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 24-30 | 44.4 | 2.2 | -5.9 |  |
| follow_move+rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| money_delta+rlm_quiet | close | <1k bets | 8-10 | 44.4 | 4.9 | -4.3 |  |
| money_delta+rlm_ratio | close | <1k bets | 16-16 | 50.0 | 8.0 | 3.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 11.9 | 18.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 10-10 | 50.0 | 10.3 | 5.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 14-14 | 50.0 | 7.5 | 2.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| follow_move+money_level | close | <1k bets | 77-60 | 56.2 | -2.3 | -15.4 |  |
| consensus_gap+money_delta | close | <1k bets | 4-21 | 16.0 | -16.1 | -61.6 |  |
| consensus_gap+pin_rlm | close | <1k bets | 3-7 | 30.0 | -1.2 | 12.2 |  |
| money_delta+pin_rlm | close | <1k bets | 12-15 | 44.4 | 5.7 | -3.9 |  |
| money_moving+pin_rlm | close | <1k bets | 21-22 | 48.8 | 8.0 | 8.4 |  |
| pin_rlm+sharp_gap | close | <1k bets | 21-22 | 48.8 | 8.0 | 8.4 |  |
| money_delta+pin_value | close | <1k bets | 7-8 | 46.7 | 0.3 | -12.0 |  |
| consensus_gap+follow_move | close | <1k bets | 9-20 | 31.0 | -19.2 | -51.4 |  |
| follow_move+pin_rlm | close | <1k bets | 16-12 | 57.1 | 13.7 | 13.1 |  |
| follow_move+pin_value | close | <1k bets | 18-12 | 60.0 | 11.1 | 13.8 |  |
| pin_move+pin_rlm | close | <1k bets | 19-17 | 52.8 | 9.1 | 11.8 |  |
| pin_move+rlm_quiet | close | <1k bets | 10-11 | 47.6 | 2.1 | 4.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 16-14 | 53.3 | 8.0 | 4.2 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 21.3 | 60.8 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 7-5 | 58.3 | 15.9 | 15.8 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 16-12 | 57.1 | 13.7 | 13.1 |  |
| pin_value+rlm_quiet | close | <1k bets | 3-4 | 42.9 | -6.7 | -17.6 |  |
| pin_value+rlm_ratio | close | <1k bets | 4-1 | 80.0 | 30.4 | 51.7 |  |
| money_delta+money_level | close | <1k bets | 12-18 | 40.0 | -3.8 | -21.6 |  |
| money_level+pin_rlm | close | <1k bets | 9-7 | 56.2 | 13.3 | 11.6 |  |
| money_level+rlm_ratio | close | <1k bets | 13-13 | 50.0 | 4.5 | -1.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-7 | 22.2 | -11.9 | -57.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 0-5 | 0.0 | -35.7 | -100.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 42-46 | 47.7 | -4.5 | -8.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 55-65 | 45.8 | -2.5 | -2.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 44-44 | 50.0 | -2.5 | 5.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 13-18 | 41.9 | 1.1 | 25.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 67-71 | 48.6 | 2.6 | -2.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 14-14 | 50.0 | 4.5 | 9.0 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 53-63 | 45.7 | -1.4 | -1.7 |  |
| follow_move+money_moving | close | pin $1-2k | 155-190 | 44.9 | -5.1 | -12.1 |  |
| follow_move+pin_move | close | pin $1-2k | 166-177 | 48.4 | -2.3 | -7.1 |  |
| follow_move+pin_rlm | close | pin $1-2k | 49-52 | 48.5 | 2.2 | 2.4 |  |
| follow_move+pin_value | close | pin $1-2k | 57-68 | 45.6 | -3.9 | -14.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 70-75 | 48.3 | 1.6 | 1.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 158-187 | 45.8 | -4.1 | -10.8 |  |
| money_moving+pin_move | close | pin $1-2k | 146-167 | 46.6 | -2.7 | -5.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 58-66 | 46.8 | 2.4 | 8.5 |  |
| money_moving+pin_value | close | pin $1-2k | 67-98 | 40.6 | -7.4 | -20.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 68-72 | 48.6 | 1.5 | 1.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 269-301 | 47.2 | -1.7 | -5.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 58-62 | 48.3 | 2.9 | 9.1 |  |
| pin_move+pin_value | close | pin $1-2k | 72-91 | 44.2 | -5.4 | -14.7 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 57-56 | 50.4 | 3.2 | 4.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 149-166 | 47.3 | -1.9 | -4.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 15-25 | 37.5 | -10.9 | -21.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 49-52 | 48.5 | 2.2 | 2.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 61-68 | 47.3 | 3.2 | 9.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 18-21 | 46.2 | -3.8 | -12.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 67-95 | 41.4 | -6.5 | -19.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 70-75 | 48.3 | 1.6 | 1.1 |  |
| follow_move+money_level | close | pin $1-2k | 181-171 | 51.4 | -3.1 | -10.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 40-34 | 54.1 | 5.3 | 5.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 200-194 | 50.8 | -1.1 | -5.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 3-11 | 21.4 | -20.4 | -31.6 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 47-85 | 35.6 | -7.7 | -19.0 |  |
| money_level+money_moving | close | pin $1-2k | 199-198 | 50.1 | -1.9 | -7.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 65-57 | 53.3 | -3.4 | -5.6 |  |
| money_level+pin_value | close | pin $1-2k | 76-78 | 49.4 | -0.6 | -7.7 |  |
| money_level+pin_move | close | pin $1-2k | 143-137 | 51.1 | -1.8 | -6.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 23-41 | 35.9 | -8.4 | -10.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 34-49 | 41.0 | -4.6 | -6.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 15-27 | 35.7 | -8.9 | -12.8 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 20-33 | 37.7 | -5.9 | -6.9 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 24-42 | 36.4 | -7.8 | -12.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 29-24 | 54.7 | 8.0 | 7.6 |  |
| follow_move+money_delta | close | pin $1-2k | 55-59 | 48.2 | 1.8 | -0.5 |  |
| money_delta+money_moving | close | pin $1-2k | 80-95 | 45.7 | 1.2 | -1.1 |  |
| money_delta+pin_move | close | pin $1-2k | 59-65 | 47.6 | 0.1 | 0.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 37-43 | 46.2 | 2.5 | 7.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 42-42 | 50.0 | 3.8 | 5.3 |  |
| money_delta+sharp_gap | close | pin $1-2k | 80-93 | 46.2 | 1.6 | 0.0 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.3 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 42-38 | 52.5 | 4.5 | 2.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 17-26 | 39.5 | -1.3 | -7.7 |  |
| money_delta+pin_value | close | pin $1-2k | 39-43 | 47.6 | -1.0 | -10.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 12-26 | 31.6 | -11.2 | -22.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 8-23 | 25.8 | -23.6 | -50.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 27-28 | 49.1 | -2.0 | -17.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 7-28 | 20.0 | -12.0 | -60.6 |  |
| consensus_gap+money_level | close | pin $2k+ | 55-48 | 53.4 | -9.2 | -16.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 31-63 | 33.0 | -9.6 | -10.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 24-34 | 41.4 | -7.1 | -21.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 34-46 | 42.5 | 0.9 | 6.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 0-13 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 33-66 | 33.3 | -9.8 | -9.9 |  |
| follow_move+money_delta | close | pin $2k+ | 31-40 | 43.7 | 1.1 | -9.3 |  |
| follow_move+money_level | close | pin $2k+ | 140-89 | 61.1 | 1.6 | -2.4 |  |
| follow_move+money_moving | close | pin $2k+ | 110-107 | 50.7 | 2.7 | -3.0 |  |
| follow_move+pin_move | close | pin $2k+ | 134-127 | 51.3 | 1.5 | -2.9 |  |
| follow_move+pin_value | close | pin $2k+ | 33-31 | 51.6 | 4.2 | -2.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 40-54 | 42.6 | 4.1 | -5.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 111-108 | 50.7 | 2.8 | -2.7 |  |
| money_delta+money_level | close | pin $2k+ | 25-22 | 53.2 | 9.2 | 7.5 |  |
| money_delta+money_moving | close | pin $2k+ | 57-85 | 40.1 | 1.5 | -10.8 |  |
| money_delta+pin_move | close | pin $2k+ | 31-50 | 38.3 | -4.1 | -21.1 |  |
| money_delta+pin_value | close | pin $2k+ | 18-22 | 45.0 | 2.3 | -14.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 19-25 | 43.2 | 3.8 | -6.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 55-84 | 39.6 | 0.9 | -11.9 |  |
| money_level+money_moving | close | pin $2k+ | 152-137 | 52.6 | -0.2 | -4.7 |  |
| money_level+pin_move | close | pin $2k+ | 101-92 | 52.3 | -2.6 | -7.5 |  |
| money_level+pin_value | close | pin $2k+ | 55-51 | 51.9 | 1.9 | -4.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 14-13 | 51.9 | 5.3 | 8.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 152-138 | 52.4 | -0.4 | -4.7 |  |
| money_moving+pin_move | close | pin $2k+ | 97-113 | 46.2 | -0.6 | -7.4 |  |
| money_moving+pin_value | close | pin $2k+ | 56-64 | 46.7 | 1.6 | 6.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 40-53 | 43.0 | 4.4 | -4.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 222-257 | 46.3 | 0.2 | -3.4 |  |
| pin_move+pin_value | close | pin $2k+ | 46-45 | 50.5 | 2.8 | -0.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 28-38 | 42.4 | 2.7 | -2.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 97-114 | 46.0 | -0.8 | -7.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 4-7 | 36.4 | -5.5 | -26.4 |  |
| pin_value+sharp_gap | close | pin $2k+ | 56-65 | 46.3 | 1.3 | 5.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 40-54 | 42.6 | 4.1 | -5.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 4-22 | 15.4 | -13.0 | -33.5 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 4-13 | 23.5 | -4.3 | -49.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 28-43 | 39.4 | 2.0 | -9.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 55-65 | 45.8 | 8.1 | -1.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 39-70 | 35.8 | 0.8 | -5.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 28-38 | 42.4 | 6.7 | -4.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 32-48 | 40.0 | 2.6 | -5.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 36-43 | 45.6 | 5.8 | -0.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 14-29 | 32.6 | 0.3 | -18.9 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 28-43 | 39.4 | 2.0 | -9.2 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 39-70 | 35.8 | 0.8 | -5.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 22-34 | 39.3 | 6.3 | -7.7 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 28-39 | 41.8 | 6.2 | -5.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 21-40 | 34.4 | -0.8 | -14.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 15-10 | 60.0 | 18.3 | 27.1 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-13 | 31.6 | -4.1 | 13.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 16-22 | 42.1 | 2.9 | -12.4 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-7 | 36.4 | -0.6 | -26.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 31-37 | 45.6 | -4.4 | -12.5 |  |
| money_level+money_moving | close | pin limit <$1k | 70-77 | 47.6 | -2.2 | -8.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 70-71 | 49.6 | -0.2 | -4.8 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 106-113 | 48.4 | -1.3 | -3.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 29-25 | 53.7 | 3.2 | -0.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 16-10 | 61.5 | 12.8 | 32.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 37-31 | 54.4 | 5.2 | 8.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 67-74 | 47.5 | -2.2 | -8.7 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 72-73 | 49.7 | -0.1 | -4.7 |  |
| money_level+pin_move | close | pin limit <$1k | 51-48 | 51.5 | 1.5 | -1.7 |  |
| money_level+pin_value | close | pin limit <$1k | 47-33 | 58.8 | 9.1 | 11.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 42-25 | 62.7 | 13.2 | 25.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 19-10 | 65.5 | 15.3 | 20.3 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 23-17 | 57.5 | 8.4 | 19.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 25-18 | 58.1 | 8.9 | 19.9 |  |
| follow_move+money_level | close | pin limit <$1k | 55-54 | 50.5 | 0.2 | -4.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 61-60 | 50.4 | 0.5 | -3.6 |  |
| follow_move+pin_value | close | pin limit <$1k | 37-23 | 61.7 | 12.0 | 16.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 60-62 | 49.2 | -0.6 | -2.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 37-25 | 59.7 | 10.3 | 20.3 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 64-62 | 50.8 | 1.0 | 0.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 39-28 | 58.2 | 8.7 | 17.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 37-37 | 50.0 | 0.0 | -4.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 26-26 | 50.0 | 0.1 | -4.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 43-45 | 48.9 | -0.9 | -1.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-6 | 53.8 | 5.8 | 35.2 |  |
| money_delta+money_level | close | pin limit <$1k | 25-19 | 56.8 | 6.6 | 8.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 13-8 | 61.9 | 13.0 | 38.5 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 42-43 | 49.4 | -0.4 | -0.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 29-30 | 49.2 | -0.5 | 1.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-2 | 75.0 | 28.1 | 96.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 24-17 | 58.5 | 9.3 | 23.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 38-27 | 58.5 | 9.2 | 25.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 40-29 | 58.0 | 8.3 | 17.5 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 19-4 | 82.6 | 33.5 | 76.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 41-29 | 58.6 | 9.2 | 24.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-1 | 80.0 | 29.9 | 51.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 12-7 | 63.2 | 13.0 | 20.9 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 9-17 | 34.6 | -15.0 | -33.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 20-21 | 48.8 | -1.0 | -6.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 32-22 | 59.3 | 9.3 | 14.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 44-34 | 56.4 | 6.7 | 8.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 25-21 | 54.3 | 4.5 | 4.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 20-26 | 43.5 | -6.4 | -16.6 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 40-32 | 55.6 | 5.9 | 7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 32-22 | 59.3 | 9.3 | 14.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 14-10 | 58.3 | 8.9 | 11.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 32-22 | 59.3 | 9.3 | 14.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 21-18 | 53.8 | 4.1 | 3.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 44-34 | 56.4 | 6.7 | 8.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 19-12 | 61.3 | 10.9 | 17.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 21-14 | 60.0 | 10.3 | 16.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 16-5 | 76.2 | 26.0 | 46.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 5-3 | 62.5 | 12.6 | 18.4 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.5 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -3.3 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -50.6 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 28-29 | 49.1 | 13.8 | 20.7 | 0.2 |
| rlm_quiet | early | pin $1-2k | 1-5 | 16.7 | -14.1 | -3.3 | -0.95 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 5-7 | 41.7 | -2.3 | -15.0 | 0.27 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 5-8 | 38.5 | -9.6 | -31.5 | 0.32 |
| pin_move | early | pin $1-2k | 0-3 | 0.0 | -34.9 | -100.0 | 0.23 |
| pin_move | early | pin limit <$1k | 5-6 | 45.5 | -6.4 | -19.1 | 0.22 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 8-7 | 53.3 | 12.6 | 18.2 | -0.18 |
| money_delta | early | pin $1-2k | 0-2 | 0.0 | -39.1 | -100.0 | 2.5 |
| money_delta | early | pin limit <$1k | 4-0 | 100.0 | 50.3 | 88.0 | -0.25 |
| pin_rlm | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.2 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -50.6 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 399-335 | 54.4 | 2.1 | -5.8 | 0.19 |
| follow_move | early | pin $1-2k | 27-18 | 60.0 | 5.9 | 6.9 | -0.29 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 47-40 | 54.0 | 3.8 | 0.7 | -0.11 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.9 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 24-14 | 63.2 | 26.0 | 39.0 | 0.52 |
| rlm_ratio | early | pin $1-2k | 2-3 | 40.0 | 3.4 | 55.6 | -1.52 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 43.2 | 77.5 | 0.29 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 0.8 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 42.6 | 59.7 | 0.33 |
| money_level | early | <1k bets | 144-92 | 61.0 | 1.3 | -4.9 | -0.12 |
| money_level | early | pin $1-2k | 21-8 | 72.4 | 7.2 | 7.1 | 0.01 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.6 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 24-26 | 48.0 | -5.3 | -11.4 | 0.22 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.5 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.1 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 120-101 | 54.3 | 5.7 | 4.3 | 0.34 |
| sharp_gap | early | pin $1-2k | 16-11 | 59.3 | 6.5 | 9.8 | -0.37 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 29-18 | 61.7 | 13.1 | 27.9 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.4 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 50.6 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 80-72 | 52.6 | 0.9 | -8.8 | 0.04 |
| money_moving | early | pin $1-2k | 8-9 | 47.1 | -11.1 | -35.5 | 0.2 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 23-9 | 71.9 | 22.7 | 52.0 | 0.42 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 7.9 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 37-39 | 48.7 | 0.4 | -7.9 | 0.12 |
| pin_value | early | pin $1-2k | 13-19 | 40.6 | -5.3 | -23.6 | 0.12 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 37-30 | 55.2 | 5.6 | 4.5 | 0.09 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -26.4 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.4 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.6 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 180-238 | 43.1 | -4.4 | -14.3 | 0.36 |
| consensus_gap | early | pin $1-2k | 12-21 | 36.4 | -9.1 | -30.4 | 0.55 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 18-34 | 34.6 | -15.6 | -28.2 | 0.28 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -0.6 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.0 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 4.5 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.0 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 13.8 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.4 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.5 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -1.3 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 7.8 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -0.4 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.3 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -3.3 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.1 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -21.5 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -2.5 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 2.6 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.9 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.8 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 23.9 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.0 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.6 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 12.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 19.0 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 17.7 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 17.7 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -50.6 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 50.6 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 38.0 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 49.5 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 26-34 | 43.3 | -8.4 | -20.8 | 0.86 |
| consensus_gap+money_level | early | <1k bets | 28-21 | 57.1 | -8.4 | -10.9 | 0.38 |
| consensus_gap+sharp_gap | early | <1k bets | 22-39 | 36.1 | -10.4 | -19.9 | 0.95 |
| follow_move+money_level | early | <1k bets | 78-35 | 69.0 | 7.6 | 1.1 | 0.02 |
| follow_move+sharp_gap | early | <1k bets | 65-29 | 69.1 | 18.5 | 21.4 | 0.47 |
| money_level+sharp_gap | early | <1k bets | 81-48 | 62.8 | 6.1 | 1.9 | 0.18 |
| follow_move+money_moving | early | <1k bets | 42-25 | 62.7 | 8.6 | 6.8 | 0.34 |
| money_level+money_moving | early | <1k bets | 51-36 | 58.6 | -0.3 | -8.0 | -0.22 |
| money_moving+sharp_gap | early | <1k bets | 48-42 | 53.3 | 3.7 | -4.9 | 0.21 |
| consensus_gap+money_moving | early | <1k bets | 10-19 | 34.5 | -13.7 | -44.4 | 0.26 |
| follow_move+money_delta | early | <1k bets | 3-4 | 42.9 | 2.8 | 17.8 | 0.34 |
| money_delta+money_level | early | <1k bets | 3-2 | 60.0 | 14.7 | 29.2 | 1.36 |
| money_delta+money_moving | early | <1k bets | 7-7 | 50.0 | 9.9 | 13.0 | -0.19 |
| money_delta+sharp_gap | early | <1k bets | 6-5 | 54.5 | 15.1 | 26.5 | -0.25 |
| follow_move+pin_value | early | <1k bets | 13-11 | 54.2 | 4.5 | 1.3 | -0.01 |
| follow_move+rlm_quiet | early | <1k bets | 28-29 | 49.1 | 13.8 | 20.7 | 0.2 |
| money_moving+rlm_quiet | early | <1k bets | 9-9 | 50.0 | 14.3 | 22.0 | 0.38 |
| rlm_quiet+sharp_gap | early | <1k bets | 17-11 | 60.7 | 24.9 | 36.0 | -0.07 |
| follow_move+rlm_ratio | early | <1k bets | 24-14 | 63.2 | 26.0 | 39.0 | 0.52 |
| rlm_quiet+rlm_ratio | early | <1k bets | 15-8 | 65.2 | 29.4 | 49.0 | -0.05 |
| rlm_ratio+sharp_gap | early | <1k bets | 24-14 | 63.2 | 26.0 | 39.0 | 0.52 |
| pin_move+pin_value | early | <1k bets | 1-4 | 20.0 | -29.2 | -61.8 | 0.2 |
| follow_move+pin_move | early | <1k bets | 5-3 | 62.5 | 10.1 | 11.2 | 0.42 |
| consensus_gap+pin_value | early | <1k bets | 13-23 | 36.1 | -10.4 | -32.5 | 0.4 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 0-5 | 0.0 | -44.6 | -100.0 | 0.26 |
| money_level+pin_move | early | <1k bets | 2-2 | 50.0 | -5.7 | -21.8 | 0.1 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-5 | 37.5 | -1.0 | -22.7 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 4-3 | 57.1 | 16.9 | 15.6 | 0.6 |
| follow_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 11.5 | -4.5 | -1.9 |
| pin_value+sharp_gap | early | <1k bets | 5-4 | 55.6 | 8.4 | 6.1 | -0.09 |
| money_level+pin_value | early | <1k bets | 4-4 | 50.0 | 0.1 | -4.5 | 0.88 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 1-2 | 33.3 | -17.2 | -36.4 | 1.33 |
| money_level+rlm_ratio | early | <1k bets | 7-6 | 53.8 | 16.3 | 12.9 | 1.69 |
| money_moving+rlm_ratio | early | <1k bets | 9-6 | 60.0 | 19.3 | 38.2 | 0.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 0.0 |
| pin_move+sharp_gap | early | <1k bets | 2-1 | 66.7 | 16.8 | 4.3 | -0.07 |
| money_level+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_delta+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -1.2 | 23.3 | -2.8 |
| money_delta+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 32.2 | 111.3 | 0.87 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | pin $1-2k | 5-4 | 55.6 | -9.5 | -12.6 | 0.71 |
| consensus_gap+money_moving | early | pin $1-2k | 1-2 | 33.3 | -31.7 | -38.9 | 1.27 |
| consensus_gap+pin_value | early | pin $1-2k | 5-10 | 33.3 | -8.2 | -38.7 | 0.31 |
| follow_move+rlm_quiet | early | pin $1-2k | 1-5 | 16.7 | -14.1 | -3.3 | -0.95 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-3 | 40.0 | 3.4 | 55.6 | -1.52 |
| follow_move+sharp_gap | early | pin $1-2k | 9-4 | 69.2 | 13.8 | 37.5 | -0.83 |
| money_level+money_moving | early | pin $1-2k | 8-5 | 61.5 | -4.5 | -15.6 | 0.07 |
| money_level+pin_value | early | pin $1-2k | 2-3 | 40.0 | -9.0 | -25.2 | 0.6 |
| money_moving+pin_value | early | pin $1-2k | 1-2 | 33.3 | -16.8 | -38.9 | 0.67 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -7.8 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -7.8 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-3 | 40.0 | 3.4 | 55.6 | -1.52 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_delta+money_moving | early | pin $1-2k | 0-2 | 0.0 | -39.1 | -100.0 | 2.5 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.1 | -100.0 | 2.5 |
| money_level+sharp_gap | early | pin $1-2k | 13-4 | 76.5 | 12.7 | 17.1 | -0.25 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -16.9 | -45.4 | 0.08 |
| pin_value+sharp_gap | early | pin $1-2k | 1-2 | 33.3 | -8.8 | -36.4 | -1.27 |
| consensus_gap+follow_move | early | pin $1-2k | 4-7 | 36.4 | -13.5 | -37.6 | 0.49 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -26.5 | -100.0 | -0.97 |
| follow_move+pin_value | early | pin $1-2k | 6-6 | 50.0 | 2.2 | -7.6 | -0.27 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 11-4 | 73.3 | 8.0 | 6.6 | -0.07 |
| money_level+rlm_ratio | early | pin $1-2k | 1-0 | 100.0 | 48.3 | 98.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 4-2 | 66.7 | 1.2 | -10.9 | -0.15 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -16.7 | -46.8 | -0.12 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -0.15 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -51.7 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -51.7 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -51.7 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-7 | 41.7 | -2.3 | -15.0 | 0.27 |
| money_level+money_moving | early | pin limit <$1k | 13-7 | 65.0 | 12.7 | 20.2 | 0.48 |
| money_level+sharp_gap | early | pin limit <$1k | 20-16 | 55.6 | 4.9 | 1.6 | 0.14 |
| money_moving+sharp_gap | early | pin limit <$1k | 18-5 | 78.3 | 30.2 | 70.1 | 0.35 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 9.8 | 13.8 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 7-4 | 63.6 | 13.7 | 20.1 | 0.18 |
| pin_value+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 16.7 | 26.4 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 6-9 | 40.0 | -12.2 | -25.7 | 0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 3-7 | 30.0 | -26.7 | -51.9 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 14-18 | 43.8 | -5.2 | -17.9 | 0.43 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 6-4 | 60.0 | 15.0 | 53.2 | 0.9 |
| follow_move+money_level | early | pin limit <$1k | 11-11 | 50.0 | -4.0 | -7.4 | -0.04 |
| follow_move+pin_value | early | pin limit <$1k | 14-12 | 53.8 | 4.4 | 1.2 | -0.04 |
| follow_move+sharp_gap | early | pin limit <$1k | 13-7 | 65.0 | 16.4 | 24.2 | -0.07 |
| follow_move+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 43.2 | 77.5 | 0.29 |
| money_level+rlm_ratio | early | pin limit <$1k | 6-0 | 100.0 | 53.7 | 92.6 | 0.42 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 16.5 | 27.3 | -0.67 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 43.2 | 77.5 | 0.29 |
| consensus_gap+money_delta | early | pin limit <$1k | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 22.7 | 72.3 | 0.54 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.6 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 9-3 | 75.0 | 25.4 | 43.3 | 0.33 |
| money_delta+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.6 | 87.1 | -0.33 |
| money_delta+pin_value | early | pin limit <$1k | 3-0 | 100.0 | 50.6 | 87.1 | -0.33 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-1 | 75.0 | 25.3 | 41.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 45.3 | -0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | -0.5 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 12.0 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 24.5 | 51.6 | -0.07 |
| pin_move+pin_value | early | pin limit <$1k | 1-4 | 20.0 | -29.2 | -61.8 | 0.2 |
| follow_move+pin_move | early | pin limit <$1k | 5-3 | 62.5 | 10.1 | 11.2 | 0.42 |
| consensus_gap+pin_move | early | pin limit <$1k | 0-3 | 0.0 | -56.7 | -100.0 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -5.7 | -21.8 | 0.1 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 4.3 | -0.07 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_level+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| rlm_quiet | close | 1-3k bets | 201-311 | 39.3 | -2.4 | -11.4 |  |
| rlm_quiet | close | 3k+ bets | 101-129 | 43.9 | 2.2 | -3.0 |  |
| rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.3 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 119-149 | 44.4 | -0.2 | -3.8 |  |
| rlm_quiet | close | pin $2k+ | 106-144 | 42.4 | 5.0 | 7.2 |  |
| rlm_quiet | close | pin limit <$1k | 55-46 | 54.5 | 4.4 | 5.1 |  |
| pin_move | close | 1-3k bets | 417-397 | 51.2 | 2.3 | 0.3 |  |
| pin_move | close | 3k+ bets | 189-219 | 46.3 | -3.6 | -8.2 |  |
| pin_move | close | <1k bets | 89-85 | 51.1 | 1.3 | 6.8 |  |
| pin_move | close | pin $1-2k | 321-312 | 50.7 | 1.0 | -0.1 |  |
| pin_move | close | pin $2k+ | 281-289 | 49.3 | 0.5 | -0.6 |  |
| pin_move | close | pin limit <$1k | 93-103 | 47.4 | -2.5 | -9.3 |  |
| money_delta | close | 1-3k bets | 223-270 | 45.2 | 1.7 | -5.6 |  |
| money_delta | close | 3k+ bets | 119-133 | 47.2 | 3.4 | 1.8 |  |
| money_delta | close | <1k bets | 47-65 | 42.0 | -1.1 | 11.8 |  |
| money_delta | close | pin $1-2k | 139-147 | 48.6 | 3.1 | 3.9 |  |
| money_delta | close | pin $2k+ | 113-156 | 42.0 | 1.8 | -1.2 |  |
| money_delta | close | pin limit <$1k | 52-41 | 55.9 | 5.9 | 7.3 |  |
| pin_rlm | close | 1-3k bets | 107-137 | 43.9 | 2.8 | -4.0 |  |
| pin_rlm | close | 3k+ bets | 52-70 | 42.6 | 1.9 | -1.4 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 84-95 | 46.9 | 2.6 | 4.7 |  |
| pin_rlm | close | pin $2k+ | 69-112 | 38.1 | 2.9 | -3.2 |  |
| pin_rlm | close | pin limit <$1k | 28-28 | 50.0 | 0.1 | -3.7 |  |
| follow_move | close | 1-3k bets | 626-650 | 49.1 | -0.1 | -6.5 |  |
| follow_move | close | 3k+ bets | 278-294 | 48.6 | -1.5 | -7.4 |  |
| follow_move | close | <1k bets | 175-155 | 53.0 | 2.8 | 0.1 |  |
| follow_move | close | pin $1-2k | 355-350 | 50.4 | 0.6 | -3.2 |  |
| follow_move | close | pin $2k+ | 343-325 | 51.3 | 1.5 | 0.1 |  |
| follow_move | close | pin limit <$1k | 122-118 | 50.8 | 0.7 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 159-204 | 43.8 | 2.1 | -3.0 |  |
| rlm_ratio | close | 3k+ bets | 62-99 | 38.5 | -3.2 | -15.2 |  |
| rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 104-107 | 49.3 | 4.8 | 7.5 |  |
| rlm_ratio | close | pin $2k+ | 64-97 | 39.8 | 3.9 | 0.0 |  |
| rlm_ratio | close | pin limit <$1k | 43-36 | 54.4 | 4.5 | 4.6 |  |
| money_level | close | 1-3k bets | 840-630 | 57.1 | 1.9 | -3.7 |  |
| money_level | close | 3k+ bets | 354-328 | 51.9 | -3.0 | -9.8 |  |
| money_level | close | <1k bets | 216-148 | 59.3 | 3.4 | -3.7 |  |
| money_level | close | pin $1-2k | 419-390 | 51.8 | -1.5 | -8.6 |  |
| money_level | close | pin $2k+ | 427-344 | 55.4 | -2.2 | -7.7 |  |
| money_level | close | pin limit <$1k | 128-141 | 47.6 | -2.4 | -9.9 |  |
| sharp_gap | close | 1-3k bets | 672-724 | 48.1 | 0.3 | -6.3 |  |
| sharp_gap | close | 3k+ bets | 286-374 | 43.3 | -4.2 | -13.2 |  |
| sharp_gap | close | <1k bets | 175-167 | 51.2 | 2.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 368-400 | 47.9 | -0.1 | -3.4 |  |
| sharp_gap | close | pin $2k+ | 327-415 | 44.1 | -1.9 | -8.0 |  |
| sharp_gap | close | pin limit <$1k | 128-127 | 50.2 | 0.3 | -4.0 |  |
| money_moving | close | 1-3k bets | 681-722 | 48.5 | 0.5 | -5.8 |  |
| money_moving | close | 3k+ bets | 292-369 | 44.2 | -3.7 | -12.3 |  |
| money_moving | close | <1k bets | 175-165 | 51.5 | 3.0 | 3.3 |  |
| money_moving | close | pin $1-2k | 372-398 | 48.3 | 0.2 | -2.9 |  |
| money_moving | close | pin $2k+ | 335-409 | 45.0 | -1.2 | -6.6 |  |
| money_moving | close | pin limit <$1k | 131-129 | 50.4 | 0.5 | -3.6 |  |
| pin_value | close | 1-3k bets | 305-262 | 53.8 | 4.7 | 5.7 |  |
| pin_value | close | 3k+ bets | 108-142 | 43.2 | -6.4 | -17.2 |  |
| pin_value | close | <1k bets | 67-59 | 53.2 | 4.2 | 9.7 |  |
| pin_value | close | pin $1-2k | 226-220 | 50.7 | 1.4 | -1.3 |  |
| pin_value | close | pin $2k+ | 154-155 | 49.8 | 1.3 | 2.1 |  |
| pin_value | close | pin limit <$1k | 102-89 | 53.4 | 3.5 | 1.4 |  |
| consensus_gap | close | 1-3k bets | 242-187 | 56.4 | 3.2 | -1.9 |  |
| consensus_gap | close | 3k+ bets | 110-102 | 51.9 | -3.4 | -9.2 |  |
| consensus_gap | close | <1k bets | 66-51 | 56.4 | 2.9 | 4.5 |  |
| consensus_gap | close | pin $1-2k | 116-92 | 55.8 | 3.1 | 9.9 |  |
| consensus_gap | close | pin $2k+ | 154-112 | 57.9 | 0.4 | 0.9 |  |
| consensus_gap | close | pin limit <$1k | 28-29 | 49.1 | -0.1 | -6.5 |  |
| follow_move+pin_move | close | 1-3k bets | 299-300 | 49.9 | 1.0 | -2.4 |  |
| money_delta+money_moving | close | 1-3k bets | 166-221 | 42.9 | 0.8 | -8.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 167-219 | 43.3 | 1.1 | -7.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 661-708 | 48.3 | 0.4 | -5.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 167-83 | 66.8 | 6.5 | 4.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 201-311 | 39.3 | -2.4 | -11.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 102-129 | 44.2 | 1.2 | -2.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 70-57 | 55.1 | 3.5 | -3.7 |  |
| follow_move+money_level | close | 1-3k bets | 328-253 | 56.5 | 1.1 | -4.1 |  |
| money_level+money_moving | close | 1-3k bets | 439-366 | 54.5 | 2.0 | -3.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 430-364 | 54.2 | 1.8 | -3.4 |  |
| consensus_gap+money_moving | close | 1-3k bets | 95-90 | 51.4 | 1.8 | -3.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 62-41 | 60.2 | 9.7 | 18.5 |  |
| consensus_gap+pin_value | close | 1-3k bets | 79-70 | 53.0 | 5.3 | 5.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 96-92 | 51.1 | 1.7 | -4.0 |  |
| follow_move+money_moving | close | 1-3k bets | 330-361 | 47.8 | 0.4 | -4.5 |  |
| follow_move+pin_value | close | 1-3k bets | 103-83 | 55.4 | 5.5 | 9.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 330-363 | 47.6 | 0.3 | -4.7 |  |
| money_level+pin_move | close | 1-3k bets | 206-171 | 54.6 | 1.8 | -1.1 |  |
| money_level+pin_value | close | 1-3k bets | 156-123 | 55.9 | 6.0 | 4.3 |  |
| money_moving+pin_move | close | 1-3k bets | 228-219 | 51.0 | 3.8 | 1.9 |  |
| money_moving+pin_value | close | 1-3k bets | 138-126 | 52.3 | 4.0 | 4.1 |  |
| pin_move+pin_value | close | 1-3k bets | 129-116 | 52.7 | 2.8 | -0.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 225-224 | 50.1 | 3.0 | 0.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 139-130 | 51.7 | 3.3 | 2.8 |  |
| follow_move+money_delta | close | 1-3k bets | 117-148 | 44.2 | 0.9 | -8.8 |  |
| money_delta+pin_move | close | 1-3k bets | 81-84 | 49.1 | 5.4 | -2.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 64-108 | 37.2 | -3.4 | -19.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 159-204 | 43.8 | 2.1 | -3.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 113-170 | 39.9 | -0.8 | -6.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 157-198 | 44.2 | 2.4 | -1.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 92-152 | 37.7 | -2.1 | -9.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 112-173 | 39.3 | -1.5 | -8.5 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 159-204 | 43.8 | 2.1 | -3.0 |  |
| money_delta+money_level | close | 1-3k bets | 53-45 | 54.1 | 7.1 | 6.0 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 11-28 | 28.2 | -9.4 | -41.0 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 15-19 | 44.1 | 6.1 | -9.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 80-114 | 41.2 | 0.3 | -12.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 12-17 | 41.4 | 2.0 | -9.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 31-20 | 60.8 | 14.4 | 18.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 107-132 | 44.8 | 3.6 | -1.9 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 107-137 | 43.9 | 2.8 | -4.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 52-40 | 56.5 | 10.1 | 10.1 |  |
| consensus_gap+money_delta | close | 1-3k bets | 19-23 | 45.2 | 5.5 | 0.9 |  |
| follow_move+pin_rlm | close | 1-3k bets | 90-98 | 47.9 | 6.2 | 6.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 55-77 | 41.7 | 1.7 | -15.9 |  |
| pin_move+pin_rlm | close | 1-3k bets | 104-109 | 48.8 | 6.3 | 5.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 94-92 | 50.5 | 7.5 | 9.5 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 52-78 | 40.0 | 0.3 | -3.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 90-98 | 47.9 | 6.2 | 6.4 |  |
| money_delta+pin_value | close | 1-3k bets | 46-32 | 59.0 | 12.7 | 26.3 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 26-31 | 45.6 | -2.7 | 4.9 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 25-20 | 55.6 | 7.7 | 6.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 24-29 | 45.3 | -0.3 | -11.8 |  |
| money_level+money_moving | close | 3k+ bets | 167-194 | 46.3 | -6.1 | -15.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 161-195 | 45.2 | -6.8 | -16.1 |  |
| money_moving+sharp_gap | close | 3k+ bets | 284-366 | 43.7 | -4.0 | -12.6 |  |
| follow_move+money_delta | close | 3k+ bets | 48-72 | 40.0 | -2.7 | -11.7 |  |
| follow_move+money_level | close | 3k+ bets | 142-137 | 50.9 | -4.9 | -13.5 |  |
| follow_move+money_moving | close | 3k+ bets | 141-188 | 42.9 | -5.2 | -15.7 |  |
| follow_move+pin_move | close | 3k+ bets | 151-159 | 48.7 | -1.3 | -4.0 |  |
| follow_move+pin_rlm | close | 3k+ bets | 44-54 | 44.9 | 3.5 | 1.4 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 62-99 | 38.5 | -3.2 | -15.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 138-190 | 42.1 | -5.6 | -15.9 |  |
| money_delta+money_level | close | 3k+ bets | 26-35 | 42.6 | -3.6 | -15.4 |  |
| money_delta+money_moving | close | 3k+ bets | 91-106 | 46.2 | 3.3 | 2.6 |  |
| money_delta+pin_move | close | 3k+ bets | 35-50 | 41.2 | -4.1 | -4.6 |  |
| money_delta+pin_rlm | close | 3k+ bets | 30-35 | 46.2 | 5.4 | 14.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 32-46 | 41.0 | 0.2 | -4.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 91-106 | 46.2 | 3.3 | 2.6 |  |
| money_level+pin_move | close | 3k+ bets | 84-99 | 45.9 | -8.5 | -18.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-14 | 41.7 | -3.5 | -19.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-23 | 36.1 | -9.7 | -30.5 |  |
| money_moving+pin_move | close | 3k+ bets | 95-132 | 41.9 | -6.4 | -14.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 51-68 | 42.9 | 2.2 | -0.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 60-97 | 38.2 | -3.5 | -16.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 48-58 | 45.3 | 2.8 | 3.4 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 41-53 | 43.6 | 0.9 | -3.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 93-134 | 41.0 | -7.0 | -14.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 44-54 | 44.9 | 3.5 | 1.4 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 52-70 | 42.6 | 1.9 | -1.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 62-99 | 38.5 | -3.2 | -15.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 74-60 | 55.2 | -5.4 | -11.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 47-58 | 44.8 | -7.2 | -14.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 45-59 | 43.3 | -8.1 | -15.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 101-129 | 43.9 | 2.2 | -3.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 57-68 | 45.6 | 3.2 | 3.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 33-44 | 42.9 | 2.8 | 0.4 |  |
| money_level+pin_value | close | 3k+ bets | 47-74 | 38.8 | -11.6 | -27.0 |  |
| money_moving+pin_value | close | 3k+ bets | 50-75 | 40.0 | -9.1 | -21.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 50-77 | 39.4 | -9.9 | -22.9 |  |
| consensus_gap+follow_move | close | 3k+ bets | 42-36 | 53.8 | -4.5 | -11.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 31-37 | 45.6 | -3.4 | -8.7 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 56-84 | 40.0 | -1.7 | -11.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 57-85 | 40.1 | -1.4 | -11.0 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 29-40 | 42.0 | 2.5 | 1.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 44-71 | 38.3 | -1.8 | -11.8 |  |
| pin_move+pin_value | close | 3k+ bets | 55-70 | 44.0 | -5.8 | -16.9 |  |
| follow_move+pin_value | close | 3k+ bets | 39-48 | 44.8 | -4.9 | -15.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-12 | 60.0 | 17.7 | 32.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 34-35 | 49.3 | -6.1 | -13.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-12 | 42.9 | -1.7 | -18.9 |  |
| money_delta+pin_value | close | 3k+ bets | 27-32 | 45.8 | -2.3 | -7.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-17 | 41.4 | -7.3 | -21.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 7-9 | 43.8 | -0.2 | -17.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 7-7 | 50.0 | 7.1 | -5.3 |  |
| pin_rlm+pin_value | close | 3k+ bets | 14-12 | 53.8 | 6.0 | 2.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 11-12 | 47.8 | 0.5 | -8.9 |  |
| consensus_gap+money_level | close | <1k bets | 49-20 | 71.0 | 8.7 | 3.6 |  |
| consensus_gap+money_moving | close | <1k bets | 27-22 | 55.1 | 1.8 | 8.5 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | -0.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-23 | 54.0 | 1.2 | 7.1 |  |
| follow_move+pin_move | close | <1k bets | 65-61 | 51.6 | 1.7 | 11.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.3 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 113-82 | 57.9 | 4.5 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 34-32 | 51.5 | 1.7 | -3.0 |  |
| money_level+sharp_gap | close | <1k bets | 115-84 | 57.8 | 4.2 | -3.0 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.0 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 170-163 | 51.1 | 2.8 | 3.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-22 | 53.2 | 8.3 | 44.8 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.3 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 89-69 | 56.3 | 8.1 | 14.8 |  |
| follow_move+sharp_gap | close | <1k bets | 87-69 | 55.8 | 7.4 | 13.9 |  |
| money_level+pin_move | close | <1k bets | 47-42 | 52.8 | -0.3 | -4.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-32 | 52.9 | 11.3 | 33.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-31 | 53.0 | 11.3 | 34.5 |  |
| follow_move+money_delta | close | <1k bets | 25-36 | 41.0 | -2.8 | 2.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.4 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 13.9 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 35-52 | 40.2 | -0.8 | 17.4 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.6 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.6 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.5 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-24 | 41.5 | 0.8 | 15.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-26 | 40.9 | -0.6 | 11.7 |  |
| money_delta+sharp_gap | close | <1k bets | 35-52 | 40.2 | -0.8 | 17.4 |  |
| money_moving+pin_move | close | <1k bets | 45-45 | 50.0 | 2.2 | 16.9 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.1 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.4 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 4.7 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 45-45 | 50.0 | 2.2 | 16.9 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 12.6 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 13.7 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.4 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.0 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.2 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-29 | 51.7 | 10.8 | 35.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 20-6 | 76.9 | 16.7 | 19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -3.5 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 91-49 | 65.0 | 7.8 | 5.2 |  |
| money_delta+money_level | close | <1k bets | 6-11 | 35.3 | -9.9 | -28.8 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.3 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.5 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.2 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.4 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.3 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.9 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 102-113 | 47.4 | 3.4 | 5.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 102-113 | 47.4 | 3.4 | 5.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 362-390 | 48.1 | 0.1 | -2.7 |  |
| consensus_gap+follow_move | close | pin $1-2k | 44-25 | 63.8 | 9.5 | 10.5 |  |
| consensus_gap+money_level | close | pin $1-2k | 74-51 | 59.2 | 2.5 | -2.3 |  |
| consensus_gap+money_moving | close | pin $1-2k | 44-44 | 50.0 | 1.1 | 15.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 43-33 | 56.6 | 5.0 | 9.1 |  |
| consensus_gap+pin_value | close | pin $1-2k | 55-56 | 49.5 | 1.1 | 4.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 44-44 | 50.0 | 1.1 | 15.8 |  |
| follow_move+money_level | close | pin $1-2k | 179-149 | 54.6 | 1.0 | -3.5 |  |
| follow_move+money_moving | close | pin $1-2k | 202-198 | 50.5 | 2.4 | 1.4 |  |
| follow_move+pin_move | close | pin $1-2k | 232-240 | 49.2 | -0.4 | -2.3 |  |
| follow_move+pin_value | close | pin $1-2k | 81-76 | 51.6 | 1.7 | -2.3 |  |
| follow_move+sharp_gap | close | pin $1-2k | 203-200 | 50.4 | 2.2 | 1.2 |  |
| money_level+money_moving | close | pin $1-2k | 213-217 | 49.5 | -1.4 | -8.8 |  |
| money_level+pin_move | close | pin $1-2k | 150-146 | 50.7 | -1.5 | -7.5 |  |
| money_level+pin_value | close | pin $1-2k | 117-107 | 52.2 | 2.4 | -2.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 209-217 | 49.1 | -1.8 | -9.4 |  |
| money_moving+pin_move | close | pin $1-2k | 171-171 | 50.0 | 1.5 | 2.2 |  |
| money_moving+pin_value | close | pin $1-2k | 100-95 | 51.3 | 2.4 | 3.4 |  |
| pin_move+pin_value | close | pin $1-2k | 98-100 | 49.5 | -0.5 | -6.0 |  |
| pin_move+sharp_gap | close | pin $1-2k | 171-177 | 49.1 | 1.0 | 0.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 100-95 | 51.3 | 2.4 | 3.4 |  |
| follow_move+money_delta | close | pin $1-2k | 77-88 | 46.7 | 1.3 | -3.7 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 119-149 | 44.4 | -0.2 | -3.8 |  |
| money_delta+pin_move | close | pin $1-2k | 63-62 | 50.4 | 4.5 | 4.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 43-61 | 41.3 | -1.9 | -10.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 83-98 | 45.9 | 0.2 | 2.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 75-78 | 49.0 | 4.1 | 10.7 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 104-107 | 49.3 | 4.8 | 7.5 |  |
| pin_move+pin_rlm | close | pin $1-2k | 84-83 | 50.3 | 4.9 | 12.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 78-74 | 51.3 | 5.5 | 15.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 47-59 | 44.3 | 0.5 | 8.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 75-78 | 49.0 | 4.1 | 10.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 84-95 | 46.9 | 2.6 | 4.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 62-76 | 44.9 | 1.5 | 5.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 77-88 | 46.7 | 2.4 | 5.6 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 104-107 | 49.3 | 4.8 | 7.5 |  |
| money_delta+money_level | close | pin $1-2k | 32-30 | 51.6 | 4.2 | -0.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 46-52 | 46.9 | 3.8 | 0.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 53-62 | 46.1 | 2.5 | -1.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 19-18 | 51.4 | 5.3 | 0.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 29-24 | 54.7 | 8.3 | 6.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 83-90 | 48.0 | 3.4 | 7.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 103-103 | 50.0 | 5.3 | 9.2 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 78-87 | 47.3 | 3.2 | 6.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-9 | 47.1 | 5.0 | -7.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-31 | 41.5 | -7.7 | -19.8 |  |
| money_delta+pin_value | close | pin $1-2k | 37-27 | 57.8 | 9.9 | 24.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 15-7 | 68.2 | 26.1 | 109.8 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.4 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 22-18 | 55.0 | 6.8 | 7.4 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 21-17 | 55.3 | 6.8 | 5.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-5 | 61.5 | 17.6 | 27.2 |  |
| follow_move+pin_move | close | pin $2k+ | 221-211 | 51.2 | 2.2 | 2.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 106-64 | 62.4 | -2.0 | -4.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 106-144 | 42.4 | 5.0 | 7.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 78-96 | 44.8 | 6.5 | 10.1 |  |
| money_level+money_moving | close | pin $2k+ | 218-219 | 49.9 | -2.9 | -9.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 213-223 | 48.9 | -3.8 | -10.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 325-406 | 44.5 | -1.6 | -7.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 50-45 | 52.6 | 5.3 | 7.2 |  |
| follow_move+money_level | close | pin $2k+ | 177-133 | 57.1 | -1.9 | -6.8 |  |
| follow_move+money_moving | close | pin $2k+ | 154-187 | 45.2 | -0.7 | -5.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 148-187 | 44.2 | -1.4 | -6.3 |  |
| money_level+pin_move | close | pin $2k+ | 136-110 | 55.3 | -0.9 | -3.9 |  |
| money_moving+pin_move | close | pin $2k+ | 141-165 | 46.1 | 0.2 | -2.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 139-167 | 45.4 | -0.3 | -3.2 |  |
| money_delta+money_level | close | pin $2k+ | 28-28 | 50.0 | 5.1 | 1.7 |  |
| money_delta+money_moving | close | pin $2k+ | 87-133 | 39.5 | 1.2 | -2.3 |  |
| money_delta+sharp_gap | close | pin $2k+ | 87-132 | 39.7 | 1.3 | -1.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 54-66 | 45.0 | -6.8 | -13.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 53-67 | 44.2 | -7.2 | -13.9 |  |
| money_level+pin_value | close | pin $2k+ | 61-67 | 47.7 | -3.0 | -11.3 |  |
| money_moving+pin_value | close | pin $2k+ | 69-84 | 45.1 | -2.4 | -7.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 69-88 | 43.9 | -3.8 | -9.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-18 | 33.3 | -5.2 | -30.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 20-16 | 55.6 | 10.7 | 7.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 69-110 | 38.5 | 3.4 | -2.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 69-112 | 38.1 | 2.9 | -3.2 |  |
| follow_move+money_delta | close | pin $2k+ | 48-74 | 39.3 | 0.3 | -7.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 64-97 | 39.8 | 3.9 | 0.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 31-54 | 36.5 | 0.9 | -5.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 64-96 | 40.0 | 4.2 | 0.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 64-97 | 39.8 | 3.9 | 0.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 21-22 | 48.8 | 5.0 | -3.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 51-31 | 62.2 | 1.2 | 0.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 49-36 | 57.6 | 2.6 | 6.1 |  |
| follow_move+pin_value | close | pin $2k+ | 43-36 | 54.4 | 5.2 | 14.6 |  |
| pin_move+pin_value | close | pin $2k+ | 67-67 | 50.0 | 0.4 | -6.2 |  |
| follow_move+pin_rlm | close | pin $2k+ | 57-74 | 43.5 | 8.3 | 11.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 57-74 | 43.5 | 8.3 | 11.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-13 | 48.0 | 1.5 | 29.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 52-83 | 38.5 | 3.9 | 1.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 51-82 | 38.3 | 3.4 | 1.5 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 29-54 | 34.9 | -0.9 | -8.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 39-70 | 35.8 | 3.3 | 2.1 |  |
| money_delta+pin_move | close | pin $2k+ | 46-71 | 39.3 | -1.5 | -5.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 34-64 | 34.7 | -0.1 | -8.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 62-78 | 44.3 | 7.7 | 10.6 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 55-65 | 45.8 | 8.7 | 12.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 38-59 | 39.2 | 6.4 | 11.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 12-18 | 40.0 | 0.6 | -8.3 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-10 | 37.5 | -2.9 | -20.4 |  |
| money_delta+pin_value | close | pin $2k+ | 28-34 | 45.2 | 0.5 | 5.4 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-7 | 46.2 | 8.6 | 0.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 9-9 | 50.0 | 5.7 | -5.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-18 | 41.9 | -0.9 | -20.7 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 13-9 | 59.1 | 10.1 | 12.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 13-18 | 41.9 | -7.7 | -21.1 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 15-23 | 39.5 | -9.3 | -24.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 22-23 | 48.9 | -0.5 | -7.2 |  |
| follow_move+money_level | close | pin limit <$1k | 60-66 | 47.6 | -2.6 | -10.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 74-74 | 50.0 | -0.0 | -4.1 |  |
| follow_move+pin_value | close | pin limit <$1k | 41-33 | 55.4 | 5.2 | 5.3 |  |
| money_level+money_moving | close | pin limit <$1k | 64-71 | 47.4 | -2.6 | -9.9 |  |
| money_level+pin_value | close | pin limit <$1k | 59-56 | 51.3 | 1.3 | -3.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 51-48 | 51.5 | 1.6 | -2.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 62-72 | 46.3 | -3.7 | -11.4 |  |
| money_level+pin_move | close | pin limit <$1k | 51-59 | 46.4 | -3.6 | -11.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 126-124 | 50.4 | 0.5 | -3.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 46-47 | 49.5 | -0.7 | -5.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 55-46 | 54.5 | 4.4 | 5.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 56-63 | 47.1 | -2.9 | -9.9 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-4 | 63.6 | 15.3 | 22.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 13-15 | 46.4 | -2.7 | -11.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 3-3 | 50.0 | 3.2 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 5-3 | 62.5 | 14.8 | 21.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 4-3 | 57.1 | 9.9 | 11.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 15-24 | 38.5 | -10.4 | -26.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 24-24 | 50.0 | 0.2 | -3.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 20-23 | 46.5 | -3.2 | -10.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 43-36 | 54.4 | 4.5 | 4.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 74-73 | 50.3 | 0.3 | -3.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 39-35 | 52.7 | 2.7 | 1.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 16-22 | 42.1 | -7.6 | -18.9 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 13-16 | 44.8 | -4.7 | -13.4 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 18-9 | 66.7 | 17.2 | 28.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 20-20 | 50.0 | 0.3 | -3.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 39-35 | 52.7 | 2.7 | 1.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 28-28 | 50.0 | 0.1 | -3.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 34-25 | 57.6 | 7.7 | 11.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 41-35 | 53.9 | 4.0 | 3.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 28-28 | 50.0 | 0.1 | -3.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 23-25 | 47.9 | -1.9 | -7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 20-25 | 44.4 | -5.3 | -14.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 53-62 | 46.1 | -3.9 | -11.7 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 11-13 | 45.8 | -3.5 | -11.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 20-23 | 46.5 | -3.2 | -10.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 28-28 | 50.0 | 0.1 | -3.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 30-22 | 57.7 | 7.8 | 11.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 34-25 | 57.6 | 7.7 | 11.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 43-36 | 54.4 | 4.5 | 4.6 |  |
| money_delta+pin_value | close | pin limit <$1k | 19-7 | 73.1 | 22.9 | 39.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 14-8 | 63.6 | 13.4 | 22.0 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 11-8 | 57.9 | 7.7 | 10.7 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 51-50 | 50.5 | 0.6 | -4.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 61-70 | 46.6 | -3.4 | -11.5 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 8-8 | 50.0 | -0.3 | -4.0 |  |
| money_delta+money_level | close | pin limit <$1k | 3-14 | 17.6 | -32.6 | -65.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-8 | 42.9 | -7.3 | -17.9 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 9-12 | 42.9 | -7.3 | -18.0 |  |
| rlm_quiet | early | 1-3k bets | 0-3 | 0.0 | -48.8 | -100.0 | 0.0 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 41.1 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 37-49 | 43.0 | 5.0 | 20.3 | 0.57 |
| rlm_quiet | early | pin $1-2k | 3-4 | 42.9 | 4.7 | -2.8 | 0.03 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -8.9 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | -0.3 | -4.5 | 0.25 |
| pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.6 | -7.7 | 0.0 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.8 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 16-24 | 40.0 | -10.8 | -21.0 | 0.17 |
| pin_move | early | pin $1-2k | 7-13 | 35.0 | -17.3 | -28.7 | 0.31 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 41.1 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 10-16 | 38.5 | -11.5 | -26.2 | 0.39 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 8.2 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| follow_move | early | 1-3k bets | 6-3 | 66.7 | 10.8 | -1.4 | 0.51 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 10.8 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 678-612 | 52.6 | 2.7 | -0.1 | 0.08 |
| follow_move | early | pin $1-2k | 23-25 | 47.9 | 2.0 | -1.4 | -0.48 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 16.1 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 26-26 | 50.0 | 0.5 | -2.4 | -0.18 |
| rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.0 | 0.0 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.6 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 16-22 | 42.1 | 2.8 | 45.0 | 0.43 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 38.2 | 58.2 | 0.54 |
| money_level | early | 1-3k bets | 9-0 | 100.0 | 43.4 | 62.7 | 0.51 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.6 | -41.4 | -0.75 |
| money_level | early | <1k bets | 113-82 | 57.9 | -0.5 | -8.8 | -0.29 |
| money_level | early | pin $1-2k | 7-7 | 50.0 | -5.5 | -9.0 | -0.02 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 11-7 | 61.1 | 13.6 | 18.2 | 0.32 |
| sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 19.3 | 16.1 | -0.32 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.3 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 92-81 | 53.2 | 3.6 | 11.0 | 0.15 |
| sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -24.3 | -50.4 | -0.49 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.4 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 10-5 | 66.7 | 19.5 | 29.1 | 0.38 |
| money_moving | early | 1-3k bets | 6-1 | 85.7 | 32.7 | 38.4 | -0.23 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.5 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 75-55 | 57.7 | 8.3 | 23.7 | 0.39 |
| money_moving | early | pin $1-2k | 4-4 | 50.0 | -0.1 | -1.4 | 0.24 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.4 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 35.6 | 64.3 | 0.05 |
| pin_value | early | 1-3k bets | 2-1 | 66.7 | 17.8 | 23.9 | 0.0 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 32-35 | 47.8 | -2.1 | -9.8 | 0.1 |
| pin_value | early | pin $1-2k | 10-17 | 37.0 | -12.4 | -30.8 | 0.29 |
| pin_value | early | pin limit <$1k | 25-21 | 54.3 | 4.4 | 2.9 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -50.3 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -7.1 | -0.68 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 351-321 | 52.2 | -0.1 | -5.2 | 0.46 |
| consensus_gap | early | pin $1-2k | 18-12 | 60.0 | 5.8 | 9.5 | 0.17 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 12-9 | 57.1 | 7.1 | 8.0 | 0.03 |
| follow_move+rlm_quiet | early | 1-3k bets | 0-3 | 0.0 | -48.8 | -100.0 | 0.0 |
| money_level+money_moving | early | 1-3k bets | 6-0 | 100.0 | 43.0 | 61.5 | 0.18 |
| money_level+sharp_gap | early | 1-3k bets | 6-0 | 100.0 | 47.0 | 74.1 | 0.17 |
| money_moving+sharp_gap | early | 1-3k bets | 4-1 | 80.0 | 29.9 | 33.3 | -0.54 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.6 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 2-1 | 66.7 | 17.8 | 23.9 | 0.0 |
| follow_move+sharp_gap | early | 1-3k bets | 4-1 | 80.0 | 27.1 | 32.5 | 0.2 |
| pin_move+pin_value | early | 1-3k bets | 1-1 | 50.0 | 1.6 | -7.7 | 0.0 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 1.6 | -7.7 | 0.0 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 17.8 | 23.9 | 0.0 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 1-1 | 50.0 | 11.8 | -7.7 | -1.35 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 24.6 | 23.9 | -0.9 |
| follow_move+money_level | early | 1-3k bets | 6-0 | 100.0 | 40.7 | 47.8 | 0.77 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| consensus_gap+follow_move | early | 1-3k bets | 2-0 | 100.0 | 51.6 | 85.9 | 0.0 |
| consensus_gap+money_level | early | 1-3k bets | 2-0 | 100.0 | 51.6 | 85.9 | 0.0 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.9 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 2-0 | 100.0 | 51.6 | 85.9 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 3-0 | 100.0 | 37.2 | 30.6 | 0.37 |
| money_level+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.9 | 84.7 | 0.0 |
| money_level+pin_value | early | 1-3k bets | 2-0 | 100.0 | 51.6 | 85.9 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.9 | 84.7 | 0.0 |
| money_moving+pin_value | early | 1-3k bets | 1-0 | 100.0 | 52.9 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.0 | 0.0 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.0 | 0.0 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -4.3 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 41.1 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.8 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.6 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -15.5 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.6 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.6 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.6 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.7 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 11.8 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.6 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.6 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 41.1 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -29.3 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 46-23 | 66.7 | 7.4 | -0.8 | 0.12 |
| follow_move+sharp_gap | early | <1k bets | 41-33 | 55.4 | 7.3 | 27.9 | 0.46 |
| money_level+sharp_gap | early | <1k bets | 63-44 | 58.9 | 2.9 | -3.6 | -0.14 |
| follow_move+money_moving | early | <1k bets | 34-26 | 56.7 | 7.9 | 38.4 | 0.56 |
| money_level+money_moving | early | <1k bets | 39-21 | 65.0 | 8.8 | 6.1 | 0.25 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | -0.6 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 37-49 | 43.0 | 5.0 | 20.3 | 0.57 |
| follow_move+rlm_ratio | early | <1k bets | 16-22 | 42.1 | 2.8 | 45.0 | 0.43 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 7.4 | 74.5 | 0.18 |
| rlm_quiet+sharp_gap | early | <1k bets | 14-18 | 43.8 | 5.3 | 59.3 | 0.44 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-22 | 42.1 | 2.8 | 45.0 | 0.43 |
| consensus_gap+follow_move | early | <1k bets | 58-36 | 61.7 | 5.9 | 15.0 | 1.09 |
| money_moving+rlm_quiet | early | <1k bets | 15-16 | 48.4 | 7.6 | 70.3 | 0.71 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 17.2 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 49-35 | 58.3 | 11.0 | 40.1 | 0.54 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 11.6 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.2 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.4 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.9 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.3 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.8 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 8.2 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.3 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 8.2 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.4 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.3 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-9 | 60.9 | 12.6 | 14.2 | -0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -12.5 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.3 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.7 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 12.5 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.2 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.5 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 37.4 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.4 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | -0.3 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -29.3 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -29.3 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 49.7 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -50.3 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 2-6 | 25.0 | -23.5 | -54.0 | 0.25 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-4 | 42.9 | 4.7 | -2.8 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 3-3 | 50.0 | 0.4 | -1.0 | 0.15 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -22.5 | -38.4 | 0.57 |
| money_level+sharp_gap | early | pin $1-2k | 4-7 | 36.4 | -19.0 | -36.9 | -0.33 |
| money_moving+pin_value | early | pin $1-2k | 1-2 | 33.3 | -23.6 | -38.4 | 0.9 |
| money_moving+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -16.7 | -33.6 | 0.32 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -34.0 | -63.1 | 0.54 |
| consensus_gap+pin_value | early | pin $1-2k | 6-3 | 66.7 | 18.9 | 23.2 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 2-3 | 40.0 | -17.1 | -24.2 | 0.1 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -36.2 | -69.2 | -0.47 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.7 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -70.7 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.7 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.3 | -33.3 | 0.09 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.3 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 23.5 | 47.4 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 22.3 | 38.8 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-1 | 66.7 | 17.6 | 32.9 | -0.77 |
| follow_move+money_moving | early | pin $1-2k | 1-1 | 50.0 | -8.9 | -7.7 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-1 | 66.7 | 18.7 | 26.3 | -0.33 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-1 | 75.0 | 16.1 | 33.7 | 0.23 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -18.9 | -53.8 | -1.07 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-0 | 100.0 | 52.9 | 84.7 | 0.0 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -8.9 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 23.6 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 23.6 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.4 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 41.1 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 41.1 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 29.3 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.7 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 14.3 | 22.8 | -0.64 |
| consensus_gap+money_level | early | pin limit <$1k | 4-0 | 100.0 | 50.1 | 89.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.7 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 13.9 | 18.1 | -0.09 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.4 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | -0.3 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 21.2 | 30.8 | 0.3 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -25.6 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 5-2 | 71.4 | 21.6 | 35.2 | 0.29 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.4 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.1 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.1 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 26.0 | -0.33 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 49.7 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 6-3 | 66.7 | 21.3 | 30.8 | 0.19 |
| follow_move+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 38.2 | 58.2 | 0.54 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.5 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 38.2 | 58.2 | 0.54 |
| money_level+sharp_gap | early | pin limit <$1k | 9-4 | 69.2 | 22.5 | 34.3 | 0.52 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 49.8 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.2 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-2 | 60.0 | 10.2 | 13.0 | 0.6 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 4-1 | 80.0 | 38.2 | 58.2 | 0.54 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -42.9 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | -0.3 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 0.0 |
