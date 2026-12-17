# CBB scorecard

Generated 2026-12-17 01:57 UTC. 1682 graded games (37 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 983 on or after it (forward).**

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
sample ran **48.1% favourites** (n=1679) and **49.9% overs** (n=1682) and **72.1% moneyline favourites** (n=1502).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=983 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-57 | 41.8 | 38.9 | 3.0 | +15.53 | 15.8 | 0.53 | 42.9 | DROP: below break-even |
| pin_move | both | 19-33 | 36.5 | 51.4 | -14.9 | -14.67 | -28.2 | 0.5 | 48.1 | DROP: below break-even |
| money_delta | both | 6-7 | 46.2 | 35.1 | 11.0 | +5.67 | 43.6 | 2.05 | 84.6 | keep collecting (13/30) |
| pin_rlm | both | 1-6 | 14.3 | 43.7 | -29.4 | -5.0 | -71.4 | -0.0 | 42.9 | keep collecting (7/30) |
| follow_move | both | 861-775 | 52.6 | 49.7 | 2.9 | -9.36 | -0.6 | 0.11 | 39.7 | no edge shown yet |
| rlm_ratio | both | 20-26 | 43.5 | 38.4 | 5.0 | +19.84 | 43.1 | 0.55 | 54.3 | no edge shown yet |
| money_level | both | 144-98 | 59.5 | 57.6 | 1.9 | -6.16 | -2.5 | -0.12 | 40.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 112-106 | 51.4 | 48.4 | 2.9 | +18.37 | 8.4 | 0.14 | 43.6 | no edge shown yet |
| money_moving | both | 95-71 | 57.2 | 49.0 | 8.3 | +35.95 | 21.7 | 0.38 | 47.6 | no edge shown yet |
| pin_value | both | 39-47 | 45.3 | 50.0 | -4.6 | -12.44 | -14.5 | 0.11 | 38.4 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 435-403 | 51.9 | 52.9 | -1.0 | -58.8 | -7.0 | 0.44 | 45.7 | no edge shown yet |
| follow_move+money_level | both | 64-31 | 67.4 | 58.2 | 9.2 | +3.33 | 3.5 | 0.41 | 47.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 53-44 | 54.6 | 47.8 | 6.9 | +21.87 | 22.5 | 0.56 | 47.4 | no edge shown yet |
| money_level+sharp_gap | both | 81-58 | 58.3 | 54.3 | 4.0 | +1.54 | 1.1 | 0.01 | 42.4 | no edge shown yet |
| follow_move+money_moving | both | 45-33 | 57.7 | 48.9 | 8.8 | +23.9 | 30.6 | 0.68 | 48.7 | no edge shown yet |
| money_level+money_moving | both | 55-30 | 64.7 | 54.3 | 10.4 | +11.41 | 13.4 | 0.36 | 48.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 41-24 | 63.1 | 63.7 | -0.6 | -2.49 | -3.8 | -0.15 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 41-57 | 41.8 | 38.9 | 3.0 | +15.53 | 15.8 | 0.53 | 42.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 20-26 | 43.5 | 38.4 | 5.0 | +19.84 | 43.1 | 0.55 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-16 | 44.8 | 36.1 | 8.8 | +22.41 | 77.3 | 0.19 | 44.8 | keep collecting (29/30) |
| rlm_quiet+sharp_gap | both | 15-21 | 41.7 | 38.2 | 3.5 | +19.27 | 53.5 | 0.41 | 41.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 20-26 | 43.5 | 38.4 | 5.0 | +19.84 | 43.1 | 0.55 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 70-42 | 62.5 | 56.6 | 5.9 | +14.47 | 12.9 | 1.03 | 55.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 15-18 | 45.5 | 39.7 | 5.8 | +19.8 | 60.0 | 0.7 | 45.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 13-12 | 52.0 | 36.4 | 15.6 | +23.85 | 95.4 | 1.56 | 68.0 | keep collecting (25/30) |
| money_moving+sharp_gap | both | 61-47 | 56.5 | 46.5 | 10.0 | +37.33 | 34.6 | 0.49 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | both | 17-10 | 63.0 | 53.0 | 9.9 | +9.58 | 35.5 | 0.87 | 55.6 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 26-23 | 53.1 | 54.3 | -1.2 | +1.57 | 3.2 | -0.06 | 36.7 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 42.5 | -1.3 | -2.56 | -15.1 | 1.18 | 70.6 | keep collecting (17/30) |
| follow_move+pin_move | both | 10-16 | 38.5 | 49.0 | -10.5 | -5.19 | -20.0 | 0.5 | 42.3 | keep collecting (26/30) |
| follow_move+money_delta | both | 4-3 | 57.1 | 37.6 | 19.6 | +3.56 | 50.8 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+money_level | both | 3-3 | 50.0 | 39.0 | 11.0 | +4.11 | 68.5 | 1.3 | 83.3 | keep collecting (6/30) |
| money_delta+money_moving | both | 6-7 | 46.2 | 35.1 | 11.0 | +5.67 | 43.6 | 2.05 | 84.6 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-3 | 57.1 | 37.6 | 19.6 | +3.56 | 50.8 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+sharp_gap | both | 6-7 | 46.2 | 35.1 | 11.0 | +5.67 | 43.6 | 2.05 | 84.6 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 10-9 | 52.6 | 49.9 | 2.7 | +0.03 | 0.2 | -0.47 | 15.8 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-3 | 66.7 | 56.9 | 9.8 | +2.09 | 23.3 | -0.02 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.7 | 6.1 | +0.82 | 2.7 | 0.08 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-8 | 33.3 | 49.7 | -16.4 | -4.3 | -35.8 | 0.39 | 33.3 | keep collecting (12/30) |
| money_level+pin_value | both | 7-5 | 58.3 | 51.9 | 6.5 | +1.22 | 10.2 | 0.56 | 41.7 | keep collecting (12/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.6 | -17.3 | -8.78 | -36.6 | 0.34 | 41.7 | keep collecting (24/30) |
| money_moving+pin_value | both | 6-3 | 66.7 | 52.5 | 14.1 | +2.4 | 26.6 | 0.63 | 66.7 | keep collecting (9/30) |
| pin_value+sharp_gap | both | 4-7 | 36.4 | 52.2 | -15.8 | -3.5 | -31.9 | 0.61 | 45.5 | keep collecting (11/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 39.3 | 10.7 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 42.9 | 57.1 | +10.98 | 366.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 44.2 | -19.2 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 54.8 | -29.8 | -2.0 | -50.0 | 0.8 | 50.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 44.2 | -19.2 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-6 | 14.3 | 43.7 | -29.4 | -5.0 | -71.4 | -0.0 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 46.4 | -29.7 | -8.15 | -67.9 | 0.52 | 41.7 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 2-2 | 50.0 | 28.8 | 21.2 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.8 | 34.2 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 52.7 | -9.9 | -1.2 | -17.2 | 0.81 | 71.4 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 1-4 | 20.0 | 41.1 | -21.1 | -3.0 | -60.0 | 0.24 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 35.2 | -1.9 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.4 | 11.6 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 49.3 | -16.0 | -1.0 | -33.3 | -0.33 | 33.3 | keep collecting (3/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 23-40 | 36.5 | 32.8 | 3.7 | +15.94 | 25.3 | 0.58 | 41.3 | DROP: below break-even |
| rlm_quiet | spread | 2-1 | 66.7 | 48.0 | 18.7 | +0.91 | 30.3 | -0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 16-16 | 50.0 | 49.9 | 0.1 | -1.32 | -4.1 | 0.5 | 46.9 | no edge shown yet |
| pin_move | moneyline | 4-8 | 33.3 | 57.1 | -23.7 | -3.38 | -28.2 | 1.15 | 66.7 | keep collecting (12/30) |
| pin_move | spread | 5-10 | 33.3 | 49.3 | -16.0 | -5.47 | -36.5 | 0.27 | 33.3 | keep collecting (15/30) |
| pin_move | total | 10-15 | 40.0 | 50.0 | -10.0 | -5.82 | -23.3 | 0.32 | 48.0 | keep collecting (25/30) |
| money_delta | moneyline | 3-6 | 33.3 | 28.8 | 4.5 | +3.85 | 42.8 | 1.74 | 88.9 | keep collecting (9/30) |
| money_delta | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | total | 2-1 | 66.7 | 49.8 | 16.8 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-6 | 0.0 | 42.9 | -42.9 | -6.0 | -100.0 | -0.0 | 50.0 | keep collecting (6/30) |
| pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 325-273 | 54.3 | 48.9 | 5.4 | -2.01 | -0.3 | 0.01 | 40.8 | no edge shown yet |
| follow_move | spread | 236-217 | 52.1 | 50.3 | 1.8 | +3.52 | 0.8 | 0.04 | 32.9 | no edge shown yet |
| follow_move | total | 300-285 | 51.3 | 50.0 | 1.3 | -10.87 | -1.9 | 0.28 | 43.8 | no edge shown yet |
| rlm_ratio | moneyline | 10-19 | 34.5 | 31.7 | 2.8 | +17.66 | 60.9 | 0.19 | 44.8 | keep collecting (29/30) |
| rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 9-6 | 60.0 | 49.9 | 10.1 | +2.19 | 14.6 | 1.0 | 73.3 | keep collecting (15/30) |
| money_level | moneyline | 83-49 | 62.9 | 63.8 | -0.9 | -12.63 | -9.6 | -0.18 | 40.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 5-6 | 45.5 | 49.5 | -4.0 | -1.39 | -12.7 | 0.82 | 54.5 | keep collecting (11/30) |
| money_level | total | 56-43 | 56.6 | 50.1 | 6.4 | +7.86 | 7.9 | -0.14 | 38.4 | no edge shown yet |
| sharp_gap | moneyline | 57-61 | 48.3 | 47.1 | 1.2 | +13.31 | 11.3 | -0.1 | 42.4 | no edge shown yet |
| sharp_gap | spread | 4-7 | 36.4 | 49.8 | -13.5 | -3.33 | -30.3 | 1.0 | 63.6 | keep collecting (11/30) |
| sharp_gap | total | 51-38 | 57.3 | 50.0 | 7.3 | +8.39 | 9.4 | 0.36 | 42.7 | no edge shown yet |
| money_moving | moneyline | 47-39 | 54.7 | 48.0 | 6.6 | +24.03 | 27.9 | 0.36 | 51.2 | no edge shown yet |
| money_moving | spread | 3-5 | 37.5 | 50.0 | -12.5 | -2.24 | -28.0 | 0.88 | 50.0 | keep collecting (8/30) |
| money_moving | total | 45-27 | 62.5 | 50.0 | 12.5 | +14.17 | 19.7 | 0.35 | 43.1 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-23 | 42.5 | 49.4 | -6.9 | -8.33 | -20.8 | 0.25 | 37.5 | no edge shown yet |
| pin_value | total | 22-21 | 51.2 | 50.1 | 1.1 | -1.1 | -2.6 | -0.21 | 34.9 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 211-204 | 50.8 | 56.1 | -5.2 | -57.44 | -13.8 | 0.45 | 47.2 | no edge shown yet |
| consensus_gap | spread | 97-71 | 57.7 | 49.3 | 8.4 | +12.37 | 7.4 | 0.28 | 39.3 | no edge shown yet |
| consensus_gap | total | 127-128 | 49.8 | 50.0 | -0.2 | -13.72 | -5.4 | 0.52 | 47.5 | no edge shown yet |
| consensus_gap+money_level | moneyline | 33-19 | 63.5 | 67.1 | -3.7 | -4.58 | -8.8 | -0.13 | 40.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 23-40 | 36.5 | 32.8 | 3.7 | +15.94 | 25.3 | 0.58 | 41.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-19 | 34.5 | 31.7 | 2.8 | +17.66 | 60.9 | 0.19 | 44.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 24-22 | 52.2 | 45.4 | 6.8 | +17.37 | 37.8 | 0.27 | 39.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-13 | 38.1 | 30.8 | 7.3 | +20.86 | 99.3 | 0.02 | 38.1 | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 8-14 | 36.4 | 30.7 | 5.6 | +19.86 | 90.3 | 0.26 | 40.9 | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 10-19 | 34.5 | 31.7 | 2.8 | +17.66 | 60.9 | 0.19 | 44.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 44-23 | 65.7 | 61.1 | 4.6 | +10.16 | 15.2 | 0.89 | 50.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 11-7 | 61.1 | 54.7 | 6.4 | +7.18 | 39.9 | 0.97 | 55.6 | keep collecting (18/30) |
| consensus_gap+sharp_gap | moneyline | 18-16 | 52.9 | 56.2 | -3.3 | +1.48 | 4.3 | -0.12 | 41.2 | no edge shown yet |
| money_level+money_moving | moneyline | 28-15 | 65.1 | 58.4 | 6.7 | +1.83 | 4.3 | 0.46 | 51.2 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 42-30 | 58.3 | 58.2 | 0.1 | -5.89 | -8.2 | -0.24 | 38.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 28-28 | 50.0 | 43.2 | 6.8 | +26.26 | 46.9 | 0.54 | 55.4 | no edge shown yet |
| follow_move+money_level | moneyline | 37-14 | 72.5 | 65.4 | 7.2 | -4.3 | -8.4 | 0.22 | 41.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 25-19 | 56.8 | 48.1 | 8.7 | +19.61 | 44.6 | 0.54 | 45.5 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-14 | 36.4 | 34.6 | 1.8 | +17.35 | 78.9 | 0.91 | 50.0 | keep collecting (22/30) |
| money_moving+rlm_ratio | moneyline | 8-10 | 44.4 | 31.1 | 13.3 | +21.21 | 117.8 | 1.56 | 66.7 | keep collecting (18/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 42.9 | -42.9 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 2-6 | 25.0 | 34.1 | -9.1 | -3.2 | -40.0 | 0.63 | 62.5 | keep collecting (8/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 42.9 | -42.9 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 0-6 | 0.0 | 42.9 | -42.9 | -6.0 | -100.0 | -0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-6 | 33.3 | 28.8 | 4.5 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 3-6 | 33.3 | 28.8 | 4.5 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.8 | 4.5 | +3.2 | 106.7 | 1.6 | 100.0 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 28.8 | 21.2 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 28.8 | 21.2 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 28.8 | 21.2 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-1 | 80.0 | 45.8 | 34.2 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 2-3 | 40.0 | 45.8 | -5.8 | +0.43 | 8.7 | 0.58 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.85 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.4 | -39.4 | -4.0 | -100.0 | 0.3 | 50.0 | keep collecting (4/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.8 | -28.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-4 | 0.0 | 39.4 | -39.4 | -4.0 | -100.0 | 0.3 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 71.2 | -4.5 | +0.55 | 18.4 | 0.93 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 28.8 | 71.2 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 28.8 | -28.8 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.2 | -71.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-2 | 66.7 | 48.7 | 18.0 | +1.7 | 28.3 | 1.17 | 50.0 | keep collecting (6/30) |
| follow_move+money_moving | spread | 2-1 | 66.7 | 49.3 | 17.3 | +0.85 | 28.2 | 1.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 3-2 | 60.0 | 48.8 | 11.2 | +0.76 | 15.1 | 1.6 | 60.0 | keep collecting (5/30) |
| money_level+money_moving | spread | 3-4 | 42.9 | 49.7 | -6.9 | -1.24 | -17.8 | 0.86 | 42.9 | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 4-6 | 40.0 | 49.6 | -9.6 | -2.33 | -23.4 | 1.0 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 3-5 | 37.5 | 50.0 | -12.5 | -2.24 | -28.0 | 0.88 | 50.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.24 | -24.9 | -0.4 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 49.0 | -24.0 | -4.32 | -54.0 | 0.5 | 37.5 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 9-5 | 64.3 | 48.6 | 15.7 | +2.58 | 18.5 | 0.21 | 28.6 | keep collecting (14/30) |
| follow_move+pin_move | spread | 3-4 | 42.9 | 49.1 | -6.3 | -1.21 | -17.3 | 0.0 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 49.3 | 17.3 | +0.68 | 22.7 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-4 | 42.9 | 49.1 | -6.3 | -1.41 | -20.2 | 1.29 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 49.0 | 26.0 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 48.0 | 18.7 | +0.91 | 30.3 | -0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.15 | -7.7 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 49.3 | 17.3 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.3 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+money_level | total | 23-15 | 60.5 | 50.1 | 10.4 | +5.94 | 15.6 | 0.55 | 55.3 | no edge shown yet |
| follow_move+sharp_gap | total | 26-20 | 56.5 | 50.0 | 6.5 | +3.75 | 8.1 | 0.74 | 54.3 | no edge shown yet |
| money_level+sharp_gap | total | 35-22 | 61.4 | 50.1 | 11.3 | +9.76 | 17.1 | 0.14 | 43.9 | no edge shown yet |
| follow_move+money_moving | total | 18-13 | 58.1 | 50.0 | 8.1 | +3.45 | 11.1 | 0.77 | 54.8 | no edge shown yet |
| money_level+money_moving | total | 24-11 | 68.6 | 50.1 | 18.5 | +10.82 | 30.9 | 0.14 | 45.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | total | 16-16 | 50.0 | 49.9 | 0.1 | -1.32 | -4.1 | 0.5 | 46.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-6 | 60.0 | 49.9 | 10.1 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.8 | 12.7 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 49.9 | 0.1 | -0.59 | -4.2 | 0.64 | 42.9 | keep collecting (14/30) |
| rlm_ratio+sharp_gap | total | 9-6 | 60.0 | 49.9 | 10.1 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-4 | 63.6 | 49.8 | 13.8 | +2.45 | 22.3 | 0.27 | 36.4 | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.8 | 30.2 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 30-14 | 68.2 | 50.0 | 18.2 | +13.32 | 30.3 | 0.36 | 43.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-9 | 35.7 | 50.0 | -14.3 | -4.41 | -31.5 | 0.71 | 50.0 | keep collecting (14/30) |
| consensus_gap+follow_move | total | 23-15 | 60.5 | 50.0 | 10.6 | +5.72 | 15.1 | 1.24 | 63.2 | no edge shown yet |
| consensus_gap+money_level | total | 7-5 | 58.3 | 50.1 | 8.2 | +1.25 | 10.4 | -0.25 | 16.7 | keep collecting (12/30) |
| consensus_gap+sharp_gap | total | 7-7 | 50.0 | 50.0 | -0.0 | -0.75 | -5.4 | 0.07 | 28.6 | keep collecting (14/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.8 | 0.2 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.8 | 0.2 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.8 | 16.8 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.8 | 0.2 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.8 | 16.8 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 49.9 | 7.2 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 8-6 | 57.1 | 50.0 | 7.1 | +1.28 | 9.1 | -0.5 | 21.4 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 8-8 | 50.0 | 50.1 | -0.1 | -0.76 | -4.8 | -0.31 | 31.2 | keep collecting (16/30) |
| money_level+pin_move | total | 1-5 | 16.7 | 50.2 | -33.5 | -4.09 | -68.2 | 0.5 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 6-3 | 66.7 | 50.1 | 16.5 | +2.38 | 26.4 | 0.44 | 33.3 | keep collecting (9/30) |
| pin_move+pin_value | total | 6-9 | 40.0 | 50.1 | -10.1 | -3.46 | -23.1 | 0.13 | 40.0 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-3 | 62.5 | 49.9 | 12.6 | +1.55 | 19.4 | 0.75 | 62.5 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.9 | 50.1 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 50.1 | -7.3 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 50.2 | -50.2 | -5.0 | -100.0 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | total | 1-2 | 33.3 | 49.9 | -16.6 | -1.05 | -34.9 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 385-549 | 41.2 | 41.5 | -0.2 | -70.92 | -7.6 |  |  | DROP: below break-even |
| pin_move | both | 753-751 | 50.1 | 49.4 | 0.7 | -19.25 | -1.3 |  |  | DROP: below break-even |
| money_delta | both | 410-509 | 44.6 | 43.5 | 1.1 | -28.81 | -3.1 |  |  | DROP: below break-even |
| pin_rlm | both | 192-248 | 43.6 | 40.9 | 2.7 | -1.99 | -0.5 |  |  | DROP: below break-even |
| follow_move | both | 1188-1176 | 50.3 | 49.7 | 0.6 | -114.99 | -4.9 |  |  | DROP: below break-even |
| rlm_ratio | both | 282-360 | 43.9 | 41.7 | 2.2 | -13.2 | -2.1 |  |  | DROP: below break-even |
| money_level | both | 1539-1195 | 56.3 | 55.5 | 0.8 | -138.9 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1233-1367 | 47.4 | 48.0 | -0.6 | -187.08 | -7.2 |  |  | DROP: below break-even |
| money_moving | both | 1244-1361 | 47.8 | 48.3 | -0.5 | -183.42 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 520-494 | 51.3 | 49.2 | 2.1 | +6.95 | 0.7 |  |  | no edge shown yet |
| consensus_gap | both | 458-370 | 55.3 | 53.8 | 1.5 | -25.25 | -3.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 566-557 | 50.4 | 49.4 | 1.0 | -4.71 | -0.4 |  |  | no edge shown yet |
| money_delta+money_moving | both | 308-414 | 42.7 | 42.2 | 0.5 | -28.5 | -3.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 308-410 | 42.9 | 42.1 | 0.8 | -24.46 | -3.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1207-1334 | 47.5 | 48.1 | -0.6 | -177.74 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 317-179 | 63.9 | 61.0 | 2.9 | -5.03 | -1.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 385-549 | 41.2 | 41.5 | -0.2 | -70.92 | -7.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 199-229 | 46.5 | 42.7 | 3.8 | +24.11 | 5.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 151-107 | 58.5 | 55.0 | 3.5 | -3.12 | -1.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 628-470 | 57.2 | 56.0 | 1.2 | -40.93 | -3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 783-694 | 53.0 | 53.0 | -0.0 | -94.48 | -6.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 772-693 | 52.7 | 52.8 | -0.1 | -97.22 | -6.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 190-184 | 50.8 | 51.3 | -0.5 | -16.57 | -4.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 118-88 | 57.3 | 53.1 | 4.2 | +14.24 | 6.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 139-129 | 51.9 | 48.3 | 3.5 | +14.18 | 5.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 188-187 | 50.1 | 50.7 | -0.6 | -18.67 | -5.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 611-657 | 48.2 | 48.0 | 0.2 | -60.57 | -4.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 187-154 | 54.8 | 49.8 | 5.1 | +22.48 | 6.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 608-660 | 47.9 | 47.8 | 0.2 | -61.01 | -4.8 |  |  | DROP: below break-even |
| money_level+pin_move | both | 372-337 | 52.5 | 53.6 | -1.1 | -39.32 | -5.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 257-242 | 51.5 | 50.3 | 1.2 | -17.98 | -3.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 394-428 | 47.9 | 47.7 | 0.2 | -19.23 | -2.3 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 236-242 | 49.4 | 48.7 | 0.7 | -7.33 | -1.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 233-225 | 50.9 | 49.9 | 1.0 | -17.2 | -3.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 389-436 | 47.2 | 47.6 | -0.4 | -28.57 | -3.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 237-247 | 49.0 | 48.8 | 0.1 | -11.5 | -2.4 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 201-273 | 42.4 | 43.2 | -0.8 | -42.28 | -8.9 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 130-163 | 44.4 | 44.0 | 0.3 | -11.54 | -3.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 118-185 | 38.9 | 40.3 | -1.4 | -31.78 | -10.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 282-360 | 43.9 | 41.7 | 2.2 | -13.2 | -2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 218-300 | 42.1 | 40.9 | 1.2 | -14.37 | -2.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 277-352 | 44.0 | 41.7 | 2.3 | -10.95 | -1.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 180-261 | 40.8 | 39.8 | 1.1 | -10.73 | -2.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 218-302 | 41.9 | 40.8 | 1.1 | -15.88 | -3.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 282-360 | 43.9 | 41.7 | 2.2 | -13.2 | -2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 92-106 | 46.5 | 46.6 | -0.1 | -17.07 | -8.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 26-46 | 36.1 | 39.3 | -3.2 | -19.93 | -27.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 27-28 | 49.1 | 39.3 | 9.8 | -0.75 | -1.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 137-194 | 41.4 | 40.9 | 0.5 | -22.93 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 22-28 | 44.0 | 40.7 | 3.3 | -4.93 | -9.9 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 47-44 | 51.6 | 46.0 | 5.7 | +0.13 | 0.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 190-240 | 44.2 | 41.0 | 3.2 | +3.76 | 0.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 192-248 | 43.6 | 40.9 | 2.7 | -1.99 | -0.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 78-77 | 50.3 | 46.2 | 4.2 | -3.6 | -2.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 47-43 | 52.2 | 39.9 | 12.3 | +25.57 | 28.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 162-183 | 47.0 | 41.5 | 5.4 | +28.2 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 96-137 | 41.2 | 39.9 | 1.3 | -13.77 | -5.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 185-200 | 48.1 | 42.6 | 5.5 | +32.56 | 8.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 164-172 | 48.8 | 43.0 | 5.8 | +33.92 | 10.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 103-136 | 43.1 | 39.5 | 3.6 | +19.33 | 8.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 162-183 | 47.0 | 41.5 | 5.4 | +28.2 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 89-73 | 54.9 | 46.8 | 8.1 | +28.83 | 17.8 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 57-56 | 50.4 | 48.4 | 2.0 | +5.77 | 5.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 49-36 | 57.6 | 48.0 | 9.6 | +8.51 | 10.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 49-45 | 52.1 | 46.7 | 5.5 | +0.27 | 0.3 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 114-281 | 28.9 | 29.5 | -0.7 | -53.58 | -13.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 84-82 | 50.6 | 50.9 | -0.3 | -4.03 | -2.4 |  |  | no edge shown yet |
| rlm_quiet | total | 187-186 | 50.1 | 49.9 | 0.3 | -13.31 | -3.6 |  |  | no edge shown yet |
| pin_move | moneyline | 192-196 | 49.5 | 47.2 | 2.3 | +24.33 | 6.3 |  |  | no edge shown yet |
| pin_move | spread | 280-267 | 51.2 | 50.3 | 0.9 | -11.5 | -2.1 |  |  | no edge shown yet |
| pin_move | total | 281-288 | 49.4 | 50.0 | -0.6 | -32.08 | -5.6 |  |  | no edge shown yet |
| money_delta | moneyline | 97-215 | 31.1 | 30.6 | 0.5 | -20.76 | -6.7 |  |  | DROP: below break-even |
| money_delta | spread | 126-136 | 48.1 | 50.5 | -2.4 | -21.74 | -8.3 |  |  | no edge shown yet |
| money_delta | total | 187-158 | 54.2 | 49.9 | 4.3 | +13.69 | 4.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 57-143 | 28.5 | 30.1 | -1.6 | -20.67 | -10.3 |  |  | DROP: below break-even |
| pin_rlm | spread | 38-26 | 59.4 | 50.4 | 9.0 | +8.37 | 13.1 |  |  | no edge shown yet |
| pin_rlm | total | 97-79 | 55.1 | 49.9 | 5.3 | +10.32 | 5.9 |  |  | no edge shown yet |
| follow_move | moneyline | 409-427 | 48.9 | 48.9 | 0.0 | -79.25 | -9.5 |  |  | DROP: below break-even |
| follow_move | spread | 353-337 | 51.2 | 50.3 | 0.9 | -12.31 | -1.8 |  |  | no edge shown yet |
| follow_move | total | 426-412 | 50.8 | 50.0 | 0.9 | -23.43 | -2.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 75-187 | 28.6 | 29.6 | -1.0 | -29.92 | -11.4 |  |  | DROP: below break-even |
| rlm_ratio | spread | 49-41 | 54.4 | 50.4 | 4.0 | +3.64 | 4.0 |  |  | no edge shown yet |
| rlm_ratio | total | 158-132 | 54.5 | 49.9 | 4.6 | +13.08 | 4.5 |  |  | no edge shown yet |
| money_level | moneyline | 620-283 | 68.7 | 67.0 | 1.6 | -53.54 | -5.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 443-413 | 51.8 | 49.6 | 2.2 | -13.94 | -1.6 |  |  | no edge shown yet |
| money_level | total | 476-499 | 48.8 | 50.1 | -1.3 | -71.43 | -7.3 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 348-479 | 42.1 | 44.0 | -1.9 | -101.66 | -12.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 419-425 | 49.6 | 49.8 | -0.2 | -47.32 | -5.6 |  |  | DROP: below break-even |
| sharp_gap | total | 466-463 | 50.2 | 50.0 | 0.2 | -38.11 | -4.1 |  |  | no edge shown yet |
| money_moving | moneyline | 356-470 | 43.1 | 44.7 | -1.6 | -97.74 | -11.8 |  |  | DROP: below break-even |
| money_moving | spread | 421-423 | 49.9 | 49.8 | 0.1 | -43.54 | -5.2 |  |  | no edge shown yet |
| money_moving | total | 467-468 | 49.9 | 50.0 | -0.0 | -42.15 | -4.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 24-52 | 31.6 | 38.3 | -6.7 | +10.36 | 13.6 |  |  | DROP: below break-even |
| pin_value | spread | 233-208 | 52.8 | 50.1 | 2.7 | -5.33 | -1.2 |  |  | no edge shown yet |
| pin_value | total | 263-234 | 52.9 | 50.0 | 2.9 | +1.93 | 0.4 |  |  | no edge shown yet |
| consensus_gap | moneyline | 252-197 | 56.1 | 57.1 | -1.0 | -33.56 | -7.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 86-75 | 53.4 | 49.8 | 3.6 | -0.76 | -0.5 |  |  | no edge shown yet |
| consensus_gap | total | 120-98 | 55.0 | 50.0 | 5.0 | +9.07 | 4.2 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 206-84 | 71.0 | 68.9 | 2.2 | -6.97 | -2.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 158-157 | 50.2 | 47.4 | 2.8 | +22.1 | 7.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 114-281 | 28.9 | 29.5 | -0.7 | -53.58 | -13.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 63-94 | 40.1 | 29.6 | 10.5 | +33.36 | 21.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 83-64 | 56.5 | 58.8 | -2.3 | -20.26 | -13.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 260-125 | 67.5 | 67.1 | 0.4 | -29.92 | -7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 333-457 | 42.2 | 44.0 | -1.8 | -93.32 | -11.8 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 177-248 | 41.6 | 43.9 | -2.2 | -47.65 | -11.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 170-246 | 40.9 | 43.2 | -2.3 | -46.72 | -11.2 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 238-150 | 61.3 | 62.1 | -0.8 | -41.04 | -10.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 229-150 | 60.4 | 61.6 | -1.2 | -43.04 | -11.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 75-187 | 28.6 | 29.6 | -1.0 | -29.92 | -11.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 63-165 | 27.6 | 29.2 | -1.5 | -21.98 | -9.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 73-182 | 28.6 | 29.6 | -1.0 | -27.94 | -11.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 58-155 | 27.2 | 28.8 | -1.6 | -17.06 | -8.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 64-163 | 28.2 | 29.0 | -0.8 | -18.54 | -8.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 75-187 | 28.6 | 29.6 | -1.0 | -29.92 | -11.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 90-100 | 47.4 | 52.7 | -5.3 | -20.87 | -11.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 6-33 | 15.4 | 29.9 | -14.5 | -24.97 | -64.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 6-22 | 21.4 | 28.8 | -7.4 | -13.49 | -48.2 |  |  | keep collecting (28/30) |
| consensus_gap+sharp_gap | moneyline | 88-102 | 46.3 | 51.6 | -5.2 | -21.97 | -11.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-17 | 29.2 | 30.6 | -1.4 | -7.3 | -30.4 |  |  | keep collecting (24/30) |
| money_level+pin_rlm | moneyline | 10-17 | 37.0 | 36.6 | 0.4 | -6.58 | -24.4 |  |  | keep collecting (27/30) |
| money_moving+pin_rlm | moneyline | 56-137 | 29.0 | 29.9 | -0.9 | -15.97 | -8.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 57-143 | 28.5 | 30.1 | -1.6 | -20.67 | -10.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-22 | 37.1 | 37.3 | -0.1 | +10.49 | 30.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-25 | 34.2 | 34.4 | -0.2 | -10.69 | -28.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 51-28 | 64.6 | 57.8 | 6.8 | +15.11 | 19.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 98-64 | 60.5 | 65.4 | -5.0 | -13.39 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 16-31 | 34.0 | 30.6 | 3.4 | +9.86 | 21.0 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 52-127 | 29.1 | 31.6 | -2.6 | -33.02 | -18.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 49-97 | 33.6 | 30.0 | 3.6 | +10.51 | 7.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 87-200 | 30.3 | 30.1 | 0.2 | -16.21 | -5.6 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 31-63 | 33.0 | 31.0 | 1.9 | -1.81 | -1.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 31-88 | 26.1 | 30.2 | -4.2 | -24.36 | -20.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 40-105 | 27.6 | 29.7 | -2.1 | -23.72 | -16.4 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 41-112 | 26.8 | 30.2 | -3.4 | -29.05 | -19.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 87-197 | 30.6 | 30.0 | 0.6 | -13.21 | -4.7 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 83-120 | 40.9 | 40.7 | 0.2 | +6.68 | 3.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 50-95 | 34.5 | 30.3 | 4.2 | +13.88 | 9.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 43-76 | 36.1 | 30.2 | 5.9 | +19.11 | 16.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 80-124 | 39.2 | 40.0 | -0.8 | +3.11 | 1.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 38-81 | 31.9 | 28.8 | 3.1 | +14.54 | 12.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 49-97 | 33.6 | 30.0 | 3.6 | +10.51 | 7.2 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-12 | 25.0 | 42.0 | -17.0 | +1.32 | 8.2 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 2-8 | 20.0 | 28.8 | -8.8 | +3.98 | 39.8 |  |  | keep collecting (10/30) |
| money_delta+money_level | moneyline | 19-27 | 41.3 | 35.2 | 6.1 | -4.21 | -9.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 7-12 | 36.8 | 60.0 | -23.2 | -7.52 | -39.6 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 7-16 | 30.4 | 43.5 | -13.1 | -8.75 | -38.1 |  |  | keep collecting (23/30) |
| money_delta+pin_value | moneyline | 7-18 | 28.0 | 28.8 | -0.8 | +10.38 | 41.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | moneyline | 12-30 | 28.6 | 35.9 | -7.3 | +6.52 | 15.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 12-32 | 27.3 | 37.5 | -10.2 | +4.52 | 10.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-13 | 13.3 | 28.8 | -15.5 | -9.98 | -66.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 28.8 | -16.3 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 192-178 | 51.9 | 50.4 | 1.5 | -1.79 | -0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 419-423 | 49.8 | 49.8 | -0.0 | -45.32 | -5.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 84-82 | 50.6 | 50.9 | -0.3 | -4.03 | -2.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 323-309 | 51.1 | 49.6 | 1.5 | -18.33 | -2.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 323-311 | 50.9 | 49.6 | 1.4 | -20.33 | -3.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 48-48 | 50.0 | 51.1 | -1.1 | -3.43 | -3.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 61-55 | 52.6 | 50.0 | 2.6 | -2.24 | -1.9 |  |  | no edge shown yet |
| follow_move+money_level | spread | 163-140 | 53.8 | 49.9 | 3.9 | +9.11 | 3.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 173-154 | 52.9 | 50.1 | 2.8 | +3.83 | 1.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 173-156 | 52.6 | 50.1 | 2.5 | +1.83 | 0.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 136-120 | 53.1 | 50.0 | 3.2 | +2.94 | 1.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 145-134 | 52.0 | 50.1 | 1.8 | -3.29 | -1.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 145-135 | 51.8 | 50.1 | 1.7 | -4.29 | -1.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 39-39 | 50.0 | 50.1 | -0.1 | -3.84 | -4.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 80-89 | 47.3 | 50.4 | -3.1 | -16.79 | -9.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 79-89 | 47.0 | 50.4 | -3.4 | -17.66 | -10.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 39-34 | 53.4 | 49.4 | 4.0 | -0.47 | -0.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 39-39 | 50.0 | 49.7 | 0.3 | -5.37 | -6.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 39-39 | 50.0 | 49.7 | 0.3 | -5.37 | -6.9 |  |  | no edge shown yet |
| money_level+pin_value | spread | 106-93 | 53.3 | 49.7 | 3.6 | -1.46 | -0.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 107-105 | 50.5 | 49.9 | 0.6 | -12.26 | -5.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 107-105 | 50.5 | 49.9 | 0.6 | -12.26 | -5.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 52-56 | 48.1 | 50.7 | -2.5 | -8.28 | -7.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 49-41 | 54.4 | 50.4 | 4.0 | +3.64 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 19-19 | 50.0 | 50.7 | -0.7 | -1.68 | -4.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 49-41 | 54.4 | 50.4 | 4.0 | +3.64 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 49-41 | 54.4 | 50.4 | 4.0 | +3.64 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 70-48 | 59.3 | 50.4 | 8.9 | +13.52 | 11.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 104-91 | 53.3 | 50.5 | 2.9 | -0.06 | -0.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 29-27 | 51.8 | 50.2 | 1.6 | -1.71 | -3.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 22-11 | 66.7 | 50.2 | 16.5 | +8.15 | 24.7 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | spread | 5-3 | 62.5 | 52.0 | 10.5 | +1.39 | 17.4 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | spread | 14-15 | 48.3 | 51.4 | -3.2 | -2.59 | -8.9 |  |  | keep collecting (29/30) |
| money_delta+rlm_quiet | spread | 19-27 | 41.3 | 50.8 | -9.5 | -9.44 | -20.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 27-27 | 50.0 | 50.9 | -0.9 | -2.32 | -4.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 13-11 | 54.2 | 51.2 | 3.0 | +0.84 | 3.5 |  |  | keep collecting (24/30) |
| rlm_quiet+sharp_gap | spread | 27-27 | 50.0 | 50.9 | -0.9 | -2.32 | -4.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 10-6 | 62.5 | 50.5 | 12.0 | +2.69 | 16.8 |  |  | keep collecting (16/30) |
| money_delta+pin_move | spread | 38-41 | 48.1 | 50.6 | -2.5 | -6.73 | -8.5 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 37-26 | 58.7 | 50.4 | 8.3 | +6.59 | 10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 38-26 | 59.4 | 50.4 | 9.0 | +8.37 | 13.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 38-26 | 59.4 | 50.4 | 9.0 | +8.37 | 13.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 16-10 | 61.5 | 50.5 | 11.1 | +4.11 | 15.8 |  |  | keep collecting (26/30) |
| pin_rlm+sharp_gap | spread | 38-26 | 59.4 | 50.4 | 9.0 | +8.37 | 13.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-1 | 83.3 | 51.3 | 32.0 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 29-23 | 55.8 | 50.1 | 5.7 | +3.44 | 6.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 36-23 | 61.0 | 50.4 | 10.6 | +9.65 | 16.3 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 12-6 | 66.7 | 50.4 | 16.2 | +4.56 | 25.3 |  |  | keep collecting (18/30) |
| follow_move+pin_rlm | spread | 30-18 | 62.5 | 50.4 | 12.1 | +9.28 | 19.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 18-12 | 60.0 | 50.8 | 9.2 | +4.35 | 14.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 11-6 | 64.7 | 51.1 | 13.7 | +4.08 | 24.0 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | spread | 30-18 | 62.5 | 50.4 | 12.1 | +9.28 | 19.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 19-12 | 61.3 | 49.9 | 11.4 | +5.17 | 16.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 141-125 | 53.0 | 49.9 | 3.1 | +4.5 | 1.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 142-124 | 53.4 | 49.9 | 3.5 | +6.41 | 2.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 455-454 | 50.1 | 50.0 | 0.1 | -39.1 | -4.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 187-186 | 50.1 | 49.9 | 0.3 | -13.31 | -3.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 46-32 | 59.0 | 50.0 | 8.9 | +8.98 | 11.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 72-61 | 54.1 | 50.1 | 4.0 | +2.41 | 1.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 61-45 | 57.5 | 50.0 | 7.5 | +9.67 | 9.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 38-33 | 53.5 | 50.0 | 3.5 | +0.84 | 1.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 65-52 | 55.6 | 50.0 | 5.5 | +5.94 | 5.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 61-46 | 57.0 | 50.0 | 7.0 | +8.67 | 8.1 |  |  | no edge shown yet |
| follow_move+money_level | total | 205-205 | 50.0 | 50.1 | -0.1 | -20.12 | -4.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 261-255 | 50.6 | 50.0 | 0.6 | -16.75 | -3.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 216-222 | 49.3 | 50.0 | -0.7 | -25.02 | -5.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 113-94 | 54.6 | 50.0 | 4.6 | +7.64 | 3.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 265-258 | 50.7 | 50.0 | 0.7 | -16.12 | -3.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 222-235 | 48.6 | 50.1 | -1.5 | -35.11 | -7.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 138-153 | 47.4 | 50.1 | -2.7 | -28.87 | -9.9 |  |  | DROP: below break-even |
| money_level+pin_value | total | 144-137 | 51.2 | 50.1 | 1.1 | -9.0 | -3.2 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 220-232 | 48.7 | 50.1 | -1.4 | -33.86 | -7.5 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 166-174 | 48.8 | 50.0 | -1.1 | -22.62 | -6.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 117-107 | 52.2 | 50.0 | 2.2 | -1.59 | -0.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 122-118 | 50.8 | 50.0 | 0.8 | -8.39 | -3.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 164-177 | 48.1 | 50.0 | -1.9 | -27.4 | -8.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | total | 118-110 | 51.8 | 50.0 | 1.7 | -3.76 | -1.6 |  |  | no edge shown yet |
| follow_move+money_delta | total | 97-90 | 51.9 | 49.9 | 2.0 | -0.98 | -0.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 61-59 | 50.8 | 49.9 | 1.0 | -3.01 | -2.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 59-53 | 52.7 | 49.8 | 2.8 | +1.39 | 1.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 88-87 | 50.3 | 49.9 | 0.4 | -5.82 | -3.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 158-132 | 54.5 | 49.9 | 4.6 | +13.08 | 4.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 77-63 | 55.0 | 49.9 | 5.1 | +7.8 | 5.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 128-108 | 54.2 | 49.9 | 4.4 | +9.94 | 4.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 155-129 | 54.6 | 49.9 | 4.7 | +13.35 | 4.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 109-95 | 53.4 | 49.9 | 3.6 | +5.49 | 2.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 127-112 | 53.1 | 49.9 | 3.3 | +4.98 | 2.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 158-132 | 54.5 | 49.9 | 4.6 | +13.08 | 4.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 21-6 | 77.8 | 49.9 | 27.9 | +13.02 | 48.2 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_quiet | total | 15-10 | 60.0 | 49.9 | 10.1 | +3.65 | 14.6 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | total | 16-5 | 76.2 | 49.9 | 26.3 | +9.43 | 44.9 |  |  | keep collecting (21/30) |
| money_delta+pin_value | total | 45-29 | 60.8 | 49.9 | 10.9 | +11.86 | 16.0 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 41-33 | 55.4 | 49.9 | 5.5 | +4.38 | 5.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 36-23 | 61.0 | 49.9 | 11.1 | +9.57 | 16.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 83-68 | 55.0 | 49.9 | 5.1 | +8.42 | 5.6 |  |  | no edge shown yet |
| money_delta+money_level | total | 34-40 | 45.9 | 49.9 | -4.0 | -9.01 | -12.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 47-37 | 56.0 | 49.9 | 6.1 | +6.25 | 7.4 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 18-15 | 54.5 | 49.9 | 4.7 | +1.55 | 4.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 36-29 | 55.4 | 49.9 | 5.5 | +3.65 | 5.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 96-77 | 55.5 | 49.9 | 5.6 | +11.37 | 6.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 97-79 | 55.1 | 49.9 | 5.3 | +10.32 | 5.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 85-73 | 53.8 | 49.9 | 3.9 | +5.16 | 3.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 83-68 | 55.0 | 49.9 | 5.1 | +8.42 | 5.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 97-79 | 55.1 | 49.9 | 5.3 | +10.32 | 5.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 54-49 | 52.4 | 49.9 | 2.6 | +0.71 | 0.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 9-5 | 64.3 | 49.9 | 14.4 | +3.16 | 22.6 |  |  | keep collecting (14/30) |
| pin_rlm+pin_value | total | 31-22 | 58.5 | 49.9 | 8.6 | +6.14 | 11.6 |  |  | no edge shown yet |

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
| rlm_quiet | both | 72-94 | 43.4 | 37.7 | 5.6 | +26.02 | 15.7 | 0.37 | 42.8 | DROP: below break-even |
| pin_move | both | 24-42 | 36.4 | 50.8 | -14.5 | -19.77 | -30.0 | 0.44 | 48.5 | DROP: below break-even |
| money_delta | both | 16-15 | 51.6 | 39.3 | 12.3 | +9.1 | 29.4 | 0.81 | 54.8 | no edge shown yet |
| pin_rlm | both | 2-8 | 20.0 | 38.8 | -18.8 | -6.07 | -60.7 | -0.3 | 50.0 | keep collecting (10/30) |
| follow_move | both | 1342-1190 | 53.0 | 50.6 | 2.4 | -62.62 | -2.5 | 0.14 | 40.4 | no edge shown yet |
| rlm_ratio | both | 50-44 | 53.2 | 38.6 | 14.6 | +40.29 | 42.9 | 0.46 | 52.1 | no edge shown yet |
| money_level | both | 317-210 | 60.2 | 58.2 | 1.9 | -19.15 | -3.6 | -0.1 | 40.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 259-229 | 53.1 | 48.4 | 4.7 | +37.18 | 7.6 | 0.22 | 43.2 | no edge shown yet |
| money_moving | both | 199-154 | 56.4 | 50.1 | 6.2 | +35.08 | 9.9 | 0.21 | 44.8 | no edge shown yet |
| pin_value | both | 90-96 | 48.4 | 49.2 | -0.8 | -16.13 | -8.7 | 0.1 | 37.6 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.0 | -34.3 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 660-696 | 48.7 | 50.8 | -2.2 | -119.25 | -8.8 | 0.42 | 45.5 | DROP: below break-even |
| consensus_gap+money_level | both | 74-52 | 58.7 | 63.7 | -4.9 | -12.1 | -9.6 | 0.09 | 42.1 | no edge shown yet |
| consensus_gap+money_moving | both | 34-33 | 50.7 | 49.5 | 1.3 | +3.15 | 4.7 | 0.5 | 47.8 | no edge shown yet |
| consensus_gap+pin_value | both | 37-42 | 46.8 | 47.5 | -0.7 | -9.88 | -12.5 | 0.26 | 41.8 | no edge shown yet |
| follow_move+rlm_quiet | both | 72-94 | 43.4 | 37.7 | 5.6 | +26.02 | 15.7 | 0.37 | 42.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 50-44 | 53.2 | 38.6 | 14.6 | +40.29 | 42.9 | 0.46 | 52.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 130-83 | 61.0 | 49.0 | 12.1 | +46.11 | 21.6 | 0.45 | 47.4 | !! CHECK: follow_move+sharp_gap early both all sits +12.1 pts from its base (49.0%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 121-71 | 63.0 | 56.2 | 6.8 | +10.47 | 5.5 | 0.09 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 18-14 | 56.2 | 50.5 | 5.7 | +2.03 | 6.3 | 0.46 | 43.8 | no edge shown yet |
| money_moving+pin_value | both | 15-9 | 62.5 | 50.9 | 11.6 | +4.27 | 17.8 | 0.4 | 45.8 | keep collecting (24/30) |
| rlm_quiet+rlm_ratio | both | 30-27 | 52.6 | 36.1 | 16.6 | +36.56 | 64.1 | 0.04 | 45.6 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 34-35 | 49.3 | 37.2 | 12.1 | +32.24 | 46.7 | 0.15 | 43.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 50-44 | 53.2 | 38.6 | 14.6 | +40.29 | 42.9 | 0.46 | 52.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 180-119 | 60.2 | 54.9 | 5.3 | +5.64 | 1.9 | 0.09 | 43.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 123-96 | 56.2 | 47.6 | 8.5 | +42.27 | 19.3 | 0.35 | 47.5 | no edge shown yet |
| money_delta+money_level | both | 6-6 | 50.0 | 42.7 | 7.3 | +4.57 | 38.1 | 1.3 | 75.0 | keep collecting (12/30) |
| money_delta+money_moving | both | 15-15 | 50.0 | 38.9 | 11.1 | +8.19 | 27.3 | 0.83 | 56.7 | no edge shown yet |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 13-13 | 50.0 | 38.1 | 11.9 | +8.45 | 32.5 | 0.96 | 65.4 | keep collecting (26/30) |
| pin_value+sharp_gap | both | 17-15 | 53.1 | 50.0 | 3.1 | +0.16 | 0.5 | 0.09 | 37.5 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 102-84 | 54.8 | 54.6 | 0.3 | -1.54 | -0.8 | 0.92 | 55.4 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.2 | 9.8 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 30-27 | 52.6 | 49.3 | 3.4 | -0.56 | -1.0 | -0.23 | 24.6 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-6 | 25.0 | 44.5 | -19.5 | -4.26 | -53.2 | -0.47 | 25.0 | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 52-69 | 43.0 | 49.1 | -6.2 | -9.73 | -8.0 | 0.48 | 43.8 | DROP: below break-even |
| follow_move+money_level | both | 157-77 | 67.1 | 59.2 | 7.9 | +2.91 | 1.2 | 0.18 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 18-17 | 51.4 | 42.0 | 9.4 | +1.87 | 5.3 | 1.2 | 65.7 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.3 | 20.3 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 99-63 | 61.1 | 51.0 | 10.1 | +32.73 | 20.2 | 0.48 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.2 | 34.8 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 9-7 | 56.2 | 40.1 | 16.1 | +6.51 | 40.7 | 1.07 | 62.5 | keep collecting (16/30) |
| money_delta+rlm_quiet | both | 4-4 | 50.0 | 33.2 | 16.8 | +4.18 | 52.3 | 0.42 | 50.0 | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 26-29 | 47.3 | 38.3 | 9.0 | +23.67 | 43.0 | 0.52 | 43.6 | no edge shown yet |
| money_moving+rlm_ratio | both | 25-20 | 55.6 | 38.2 | 17.3 | +30.51 | 67.8 | 0.94 | 57.8 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 7-4 | 63.6 | 40.0 | 23.6 | +11.07 | 100.6 | 0.75 | 63.6 | keep collecting (11/30) |
| pin_move+pin_value | both | 9-20 | 31.0 | 50.3 | -19.3 | -11.87 | -40.9 | 0.32 | 37.9 | keep collecting (29/30) |
| follow_move+pin_move | both | 15-19 | 44.1 | 49.7 | -5.6 | -4.29 | -12.6 | 0.48 | 47.1 | no edge shown yet |
| consensus_gap+pin_move | both | 6-8 | 42.9 | 52.7 | -9.9 | -2.91 | -20.8 | 0.08 | 42.9 | keep collecting (14/30) |
| money_level+pin_move | both | 6-10 | 37.5 | 51.1 | -13.6 | -5.17 | -32.3 | 0.32 | 37.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-4 | 33.3 | 38.6 | -5.3 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 2-4 | 33.3 | 38.6 | -5.3 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 2-8 | 20.0 | 38.8 | -18.8 | -6.07 | -60.7 | -0.3 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 4-11 | 26.7 | 46.9 | -20.2 | -8.02 | -53.5 | 0.4 | 40.0 | keep collecting (15/30) |
| money_level+pin_rlm | both | 2-3 | 40.0 | 49.6 | -9.6 | -1.07 | -21.5 | 0.74 | 60.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 2-4 | 33.3 | 38.6 | -5.3 | -2.07 | -34.6 | 0.28 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 33.0 | 17.0 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-4 | 60.0 | 36.6 | 23.4 | +6.9 | 69.0 | 1.74 | 80.0 | keep collecting (10/30) |
| money_moving+pin_rlm | both | 1-3 | 25.0 | 44.0 | -19.0 | -2.0 | -50.0 | 0.07 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 52.9 | -10.0 | -1.2 | -17.2 | 0.81 | 71.4 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.0 | 12.0 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 39-65 | 37.5 | 30.4 | 7.1 | +24.83 | 23.9 | 0.33 | 42.3 | DROP: below break-even |
| rlm_quiet | spread | 5-3 | 62.5 | 49.1 | 13.4 | +1.56 | 19.5 | -0.62 | 12.5 | keep collecting (8/30) |
| rlm_quiet | total | 28-26 | 51.9 | 50.1 | 1.8 | -0.37 | -0.7 | 0.61 | 48.1 | no edge shown yet |
| pin_move | moneyline | 6-11 | 35.3 | 53.9 | -18.6 | -5.25 | -30.9 | 0.82 | 64.7 | keep collecting (17/30) |
| pin_move | spread | 6-14 | 30.0 | 49.4 | -19.4 | -8.56 | -42.8 | 0.3 | 35.0 | keep collecting (20/30) |
| pin_move | total | 12-17 | 41.4 | 50.0 | -8.6 | -5.96 | -20.6 | 0.31 | 48.3 | keep collecting (29/30) |
| money_delta | moneyline | 5-10 | 33.3 | 27.9 | 5.4 | +4.19 | 27.9 | 0.47 | 66.7 | keep collecting (15/30) |
| money_delta | spread | 2-1 | 66.7 | 49.4 | 17.3 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| money_delta | total | 9-4 | 69.2 | 50.1 | 19.2 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-8 | 11.1 | 37.7 | -26.6 | -7.07 | -78.6 | -0.33 | 55.6 | keep collecting (9/30) |
| pin_rlm | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 523-401 | 56.6 | 51.6 | 5.0 | -27.62 | -3.0 | 0.07 | 42.5 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 367-361 | 50.4 | 50.1 | 0.3 | -19.86 | -2.7 | 0.03 | 33.4 | no edge shown yet |
| follow_move | total | 452-428 | 51.4 | 50.0 | 1.4 | -15.14 | -1.7 | 0.3 | 44.1 | no edge shown yet |
| rlm_ratio | moneyline | 23-30 | 43.4 | 29.6 | 13.8 | +29.37 | 55.4 | 0.29 | 50.9 | no edge shown yet |
| rlm_ratio | spread | 4-3 | 57.1 | 50.8 | 6.3 | +0.84 | 12.0 | 0.29 | 14.3 | keep collecting (7/30) |
| rlm_ratio | total | 23-11 | 67.6 | 50.1 | 17.6 | +10.08 | 29.7 | 0.76 | 61.8 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-88 | 67.4 | 66.2 | 1.2 | -19.7 | -7.3 | -0.2 | 42.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 23-23 | 50.0 | 49.4 | 0.6 | -2.17 | -4.7 | 0.89 | 52.2 | no edge shown yet |
| money_level | total | 112-99 | 53.1 | 49.9 | 3.2 | +2.73 | 1.3 | -0.19 | 34.1 | no edge shown yet |
| sharp_gap | moneyline | 119-124 | 49.0 | 46.8 | 2.2 | +14.93 | 6.1 | 0.1 | 45.7 | no edge shown yet |
| sharp_gap | spread | 25-21 | 54.3 | 49.8 | 4.5 | +1.58 | 3.4 | 0.76 | 45.7 | no edge shown yet |
| sharp_gap | total | 115-84 | 57.8 | 50.0 | 7.8 | +20.67 | 10.4 | 0.24 | 39.7 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 92-81 | 53.2 | 50.4 | 2.8 | +10.66 | 6.2 | 0.1 | 48.6 | no edge shown yet |
| money_moving | spread | 22-10 | 68.8 | 49.5 | 19.2 | +9.84 | 30.8 | 0.5 | 46.9 | PROMOTE: beats break-even and its own base rate |
| money_moving | total | 85-63 | 57.4 | 50.0 | 7.4 | +14.58 | 9.8 | 0.28 | 39.9 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.0 | -21.8 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 42-43 | 49.4 | 49.5 | -0.1 | -6.35 | -7.5 | 0.25 | 37.6 | no edge shown yet |
| pin_value | total | 46-44 | 51.1 | 50.0 | 1.1 | -2.48 | -2.8 | -0.11 | 34.4 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.5 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 302-371 | 44.9 | 52.0 | -7.1 | -110.51 | -16.4 | 0.33 | 45.3 | DROP: below break-even |
| consensus_gap | spread | 163-132 | 55.3 | 49.3 | 5.9 | +9.03 | 3.1 | 0.32 | 40.3 | no edge shown yet |
| consensus_gap | total | 195-193 | 50.3 | 50.0 | 0.3 | -17.77 | -4.6 | 0.63 | 49.7 | no edge shown yet |
| money_level+sharp_gap | moneyline | 89-49 | 64.5 | 60.9 | 3.6 | -6.96 | -5.0 | -0.11 | 45.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 55-45 | 55.0 | 58.8 | -3.8 | -4.53 | -4.5 | 0.67 | 52.0 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 32.8 | -10.6 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 35.9 | 9.5 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.6 | -9.3 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 39-65 | 37.5 | 30.4 | 7.1 | +24.83 | 23.9 | 0.33 | 42.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 59-28 | 67.8 | 64.0 | 3.8 | -3.05 | -3.5 | -0.1 | 50.6 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-53 | 38.4 | 49.0 | -10.6 | -10.55 | -12.3 | 0.47 | 46.5 | DROP: below break-even |
| follow_move+money_level | moneyline | 97-30 | 76.4 | 67.2 | 9.1 | -4.71 | -3.7 | -0.05 | 44.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 54-32 | 62.8 | 52.1 | 10.7 | +22.55 | 26.2 | 0.31 | 48.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 57-38 | 60.0 | 68.4 | -8.4 | -13.04 | -13.7 | -0.02 | 44.2 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 61-40 | 60.4 | 48.0 | 12.4 | +26.2 | 25.9 | 0.24 | 46.5 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 51-54 | 48.6 | 45.2 | 3.4 | +18.75 | 17.9 | 0.3 | 53.3 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 19-28 | 40.4 | 49.5 | -9.1 | -5.08 | -10.8 | 0.52 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 23-30 | 43.4 | 29.6 | 13.8 | +29.37 | 55.4 | 0.29 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 17-21 | 44.7 | 29.1 | 15.7 | +30.7 | 80.8 | -0.1 | 42.1 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 17-25 | 40.5 | 28.9 | 11.5 | +26.7 | 63.6 | -0.06 | 42.9 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 23-30 | 43.4 | 29.6 | 13.8 | +29.37 | 55.4 | 0.29 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 27.9 | 12.1 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-22 | 37.1 | 31.7 | 5.5 | +18.84 | 53.8 | 0.71 | 48.6 | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 12-14 | 46.2 | 29.6 | 16.6 | +24.43 | 94.0 | 1.13 | 61.5 | keep collecting (26/30) |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 27.9 | 5.4 | +4.19 | 27.9 | 0.47 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 27.9 | 7.8 | +5.19 | 37.1 | 0.5 | 71.4 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 2-4 | 33.3 | 57.4 | -24.0 | -2.45 | -40.8 | 0.52 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +0.56 | 7.1 | 0.41 | 62.5 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-3 | 40.0 | 54.4 | -14.4 | -1.87 | -37.4 | 0.42 | 60.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.7 | -16.7 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 36.7 | -16.7 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-8 | 11.1 | 37.7 | -26.6 | -7.07 | -78.6 | -0.33 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-4 | 33.3 | 42.6 | -9.3 | -2.87 | -47.8 | 0.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | moneyline | 6-9 | 40.0 | 30.8 | 9.2 | -1.33 | -8.9 | 1.27 | 73.3 | keep collecting (15/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.7 | -16.7 | -3.07 | -61.5 | 0.34 | 60.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.9 | 5.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.9 | 29.2 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.9 | 22.1 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.9 | 38.8 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 42.6 | -42.6 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 27.9 | 22.1 | +4.84 | 121.0 | 2.15 | 100.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-6 | 50.0 | 48.1 | 1.9 | -0.84 | -7.0 | 1.58 | 66.7 | keep collecting (12/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 48.1 | 37.6 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 20-13 | 60.6 | 48.8 | 11.8 | +4.02 | 12.2 | 0.36 | 39.4 | no edge shown yet |
| follow_move+rlm_quiet | spread | 5-3 | 62.5 | 49.1 | 13.4 | +1.56 | 19.5 | -0.62 | 12.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-3 | 57.1 | 50.8 | 6.3 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-8 | 61.9 | 49.0 | 12.9 | +3.84 | 18.3 | 0.86 | 42.9 | keep collecting (21/30) |
| money_level+money_moving | spread | 14-9 | 60.9 | 49.3 | 11.6 | +3.78 | 16.4 | 0.96 | 60.9 | keep collecting (23/30) |
| money_level+pin_value | spread | 4-5 | 44.4 | 49.4 | -4.9 | -1.58 | -17.5 | 0.67 | 66.7 | keep collecting (9/30) |
| money_moving+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.25 | 2.8 | 0.56 | 55.6 | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 4-3 | 57.1 | 50.8 | 6.3 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 2-1 | 66.7 | 49.4 | 17.3 | +0.83 | 27.8 | 0.33 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 19-17 | 52.8 | 49.5 | 3.3 | +0.19 | 0.5 | 1.03 | 50.0 | no edge shown yet |
| money_moving+sharp_gap | spread | 14-8 | 63.6 | 49.7 | 14.0 | +4.7 | 21.4 | 0.73 | 50.0 | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.41 | -6.9 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 12-16 | 42.9 | 48.8 | -5.9 | -5.62 | -20.1 | 1.0 | 50.0 | keep collecting (28/30) |
| consensus_gap+sharp_gap | spread | 6-3 | 66.7 | 48.1 | 18.5 | +2.16 | 24.0 | 1.89 | 66.7 | keep collecting (9/30) |
| follow_move+money_level | spread | 15-11 | 57.7 | 48.8 | 8.8 | +2.74 | 10.5 | 0.81 | 46.2 | keep collecting (26/30) |
| follow_move+pin_value | spread | 14-10 | 58.3 | 49.2 | 9.1 | +2.21 | 9.2 | 0.12 | 25.0 | keep collecting (24/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 48.1 | 51.9 | +1.83 | 91.6 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_moving | spread | 11-3 | 78.6 | 48.7 | 29.9 | +7.07 | 50.5 | 0.64 | 42.9 | keep collecting (14/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.1 | 51.9 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-2 | 60.0 | 51.1 | 8.9 | +0.93 | 18.6 | 1.0 | 20.0 | keep collecting (5/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-9 | 25.0 | 49.1 | -24.1 | -6.41 | -53.4 | 0.42 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.32 | -26.4 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 4-6 | 40.0 | 48.9 | -8.9 | -2.3 | -23.0 | 0.1 | 20.0 | keep collecting (10/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 49.1 | 25.9 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 49.4 | 17.3 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.4 | 17.3 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 48.1 | 51.9 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 28-26 | 51.9 | 50.1 | 1.8 | -0.37 | -0.7 | 0.61 | 48.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 48-34 | 58.5 | 49.9 | 8.6 | +9.74 | 11.9 | 0.06 | 41.5 | no edge shown yet |
| money_level+sharp_gap | total | 72-53 | 57.6 | 50.0 | 7.6 | +12.41 | 9.9 | 0.03 | 38.4 | no edge shown yet |
| money_moving+sharp_gap | total | 58-34 | 63.0 | 50.0 | 13.0 | +18.82 | 20.5 | 0.33 | 40.2 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 14-8 | 63.6 | 50.0 | 13.6 | +4.61 | 20.9 | 0.32 | 31.8 | keep collecting (22/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.1 | 21.4 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 14-10 | 58.3 | 50.0 | 8.3 | +2.57 | 10.7 | 0.08 | 29.2 | keep collecting (24/30) |
| follow_move+money_level | total | 45-36 | 55.6 | 49.9 | 5.6 | +4.88 | 6.0 | 0.36 | 46.9 | no edge shown yet |
| follow_move+pin_value | total | 15-15 | 50.0 | 50.0 | 0.0 | -1.48 | -4.9 | -0.4 | 23.3 | no edge shown yet |
| follow_move+rlm_ratio | total | 23-11 | 67.6 | 50.1 | 17.6 | +10.08 | 29.7 | 0.76 | 61.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 56-35 | 61.5 | 50.0 | 11.5 | +16.07 | 17.7 | 0.59 | 49.5 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 9-6 | 60.0 | 50.1 | 9.9 | +2.27 | 15.1 | 1.2 | 73.3 | keep collecting (15/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.6 | 51.9 | -0.2 | 40.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 23-11 | 67.6 | 50.1 | 17.6 | +10.08 | 29.7 | 0.76 | 61.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 34-28 | 54.8 | 50.0 | 4.8 | +3.1 | 5.0 | 0.69 | 53.2 | no edge shown yet |
| consensus_gap+money_level | total | 11-8 | 57.9 | 49.9 | 8.0 | +1.77 | 9.3 | -0.32 | 15.8 | keep collecting (19/30) |
| consensus_gap+money_moving | total | 9-4 | 69.2 | 50.0 | 19.2 | +4.07 | 31.3 | 0.31 | 38.5 | keep collecting (13/30) |
| consensus_gap+pin_value | total | 15-22 | 40.5 | 50.0 | -9.4 | -8.6 | -23.2 | 0.14 | 40.5 | no edge shown yet |
| consensus_gap+sharp_gap | total | 13-13 | 50.0 | 50.0 | 0.0 | -1.33 | -5.1 | 0.0 | 26.9 | keep collecting (26/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 50.1 | 16.6 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 35-23 | 60.3 | 50.0 | 10.3 | +8.6 | 14.8 | 1.31 | 63.8 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 50.1 | -7.2 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 50.1 | 16.6 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 50.0 | 20.0 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.1 | 11.0 | +3.09 | 17.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_value+rlm_quiet | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 0.0 | 25.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 50.1 | 20.5 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 16-9 | 64.0 | 50.1 | 13.9 | +5.63 | 22.5 | 0.64 | 48.0 | keep collecting (25/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.0 | -0.0 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.55 | -15.9 | 0.75 | 56.2 | keep collecting (16/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.1 | -0.1 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 5-1 | 83.3 | 50.1 | 33.3 | +3.55 | 59.2 | 0.33 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | total | 1-6 | 14.3 | 49.9 | -35.6 | -5.09 | -72.7 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 6-10 | 37.5 | 50.0 | -12.5 | -4.46 | -27.9 | 0.12 | 37.5 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-6 | 0.0 | 49.9 | -49.9 | -6.0 | -100.0 | 0.67 | 33.3 | keep collecting (6/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 50.1 | -16.8 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-2 | 33.3 | 50.0 | -16.7 | -1.05 | -34.9 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 574-814 | 41.4 | 41.6 | -0.2 | -104.17 | -7.5 |  |  | DROP: below break-even |
| pin_move | both | 1254-1268 | 49.7 | 49.6 | 0.2 | -64.34 | -2.6 |  |  | DROP: below break-even |
| money_delta | both | 732-941 | 43.8 | 43.7 | 0.0 | -88.27 | -5.3 |  |  | DROP: below break-even |
| pin_rlm | both | 333-415 | 44.5 | 41.4 | 3.1 | +21.14 | 2.8 |  |  | DROP: below break-even |
| follow_move | both | 2060-1952 | 51.3 | 50.6 | 0.8 | -204.52 | -5.1 |  |  | no edge shown yet |
| rlm_ratio | both | 485-588 | 45.2 | 42.8 | 2.4 | -9.1 | -0.8 |  |  | DROP: below break-even |
| money_level | both | 2640-2019 | 56.7 | 55.5 | 1.2 | -214.08 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 2096-2361 | 47.0 | 47.8 | -0.8 | -307.38 | -6.9 |  |  | DROP: below break-even |
| money_moving | both | 2107-2356 | 47.2 | 48.1 | -0.9 | -313.24 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 882-860 | 50.6 | 48.7 | 2.0 | +10.91 | 0.6 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 792-826 | 48.9 | 50.7 | -1.8 | -117.8 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 280-234 | 54.5 | 53.2 | 1.3 | -16.57 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 340-429 | 44.2 | 47.9 | -3.6 | -49.76 | -6.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 202-176 | 53.4 | 52.0 | 1.5 | +14.97 | 4.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 45-70 | 39.1 | 38.7 | 0.4 | +2.11 | 1.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 277-277 | 50.0 | 47.0 | 3.0 | +21.14 | 3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 52-71 | 42.3 | 39.6 | 2.6 | -2.41 | -2.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 337-436 | 43.6 | 47.3 | -3.7 | -52.85 | -6.8 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1079-1151 | 48.4 | 48.6 | -0.2 | -123.9 | -5.6 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 927-921 | 50.2 | 49.7 | 0.5 | -40.89 | -2.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 271-300 | 47.5 | 42.6 | 4.9 | +31.61 | 5.5 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 314-276 | 53.2 | 49.4 | 3.8 | +13.61 | 2.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 485-588 | 45.2 | 42.8 | 2.4 | -9.1 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1081-1151 | 48.4 | 48.4 | 0.0 | -114.22 | -5.1 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 697-770 | 47.5 | 48.1 | -0.6 | -53.76 | -3.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 325-403 | 44.6 | 41.4 | 3.3 | +24.92 | 3.4 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 396-429 | 48.0 | 48.1 | -0.1 | -20.84 | -2.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 472-573 | 45.2 | 42.8 | 2.3 | -7.77 | -0.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 2034-2289 | 47.1 | 47.9 | -0.8 | -290.54 | -6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 315-339 | 48.2 | 43.2 | 5.0 | +50.9 | 7.8 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 393-386 | 50.4 | 49.5 | 0.9 | -24.59 | -3.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 281-288 | 49.4 | 44.1 | 5.3 | +45.01 | 7.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 699-778 | 47.3 | 47.9 | -0.6 | -56.86 | -3.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 89-87 | 50.6 | 46.3 | 4.3 | +11.85 | 6.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 271-300 | 47.5 | 42.6 | 4.9 | +31.61 | 5.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 333-415 | 44.5 | 41.4 | 3.1 | +21.14 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 87-69 | 55.8 | 48.4 | 7.4 | +10.25 | 6.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 399-435 | 47.8 | 48.1 | -0.3 | -24.21 | -2.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 485-588 | 45.2 | 42.8 | 2.4 | -9.1 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 354-454 | 43.8 | 44.3 | -0.5 | -65.63 | -8.1 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1387-1235 | 52.9 | 52.7 | 0.2 | -145.89 | -5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1368-1225 | 52.8 | 52.6 | 0.2 | -140.27 | -5.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 1199-875 | 57.8 | 56.2 | 1.6 | -87.16 | -4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 173-159 | 52.1 | 47.4 | 4.8 | +6.09 | 1.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 523-349 | 60.0 | 59.7 | 0.3 | -30.61 | -3.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 667-614 | 52.1 | 53.3 | -1.2 | -74.38 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 435-404 | 51.8 | 50.1 | 1.8 | -25.25 | -3.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 45-93 | 32.6 | 38.0 | -5.4 | -29.0 | -21.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 574-814 | 41.4 | 41.6 | -0.2 | -104.17 | -7.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 321-456 | 41.3 | 41.2 | 0.1 | -33.81 | -4.4 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 539-754 | 41.7 | 42.3 | -0.6 | -79.87 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 89-155 | 36.5 | 38.1 | -1.7 | -7.2 | -2.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 210-221 | 48.7 | 46.8 | 2.0 | -8.6 | -2.0 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 159-146 | 52.1 | 46.9 | 5.2 | +23.08 | 7.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 536-745 | 41.8 | 42.3 | -0.4 | -74.0 | -5.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 262-385 | 40.5 | 39.9 | 0.6 | -18.42 | -2.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 313-452 | 40.9 | 41.1 | -0.2 | -36.2 | -4.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 168-275 | 37.9 | 41.0 | -3.1 | -62.37 | -14.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 289-342 | 45.8 | 43.1 | 2.7 | +15.65 | 2.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 146-202 | 42.0 | 39.8 | 2.2 | +8.68 | 2.5 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 249-308 | 44.7 | 45.1 | -0.4 | -26.56 | -4.8 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 110-90 | 55.0 | 46.3 | 8.7 | +16.38 | 8.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 178-237 | 42.9 | 40.9 | 2.0 | -7.34 | -1.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 248-313 | 44.2 | 42.5 | 1.7 | -22.83 | -4.1 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 81-93 | 46.6 | 48.1 | -1.5 | -8.81 | -5.1 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 168-391 | 30.1 | 28.7 | 1.4 | -56.0 | -10.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 131-129 | 50.4 | 50.8 | -0.4 | -7.5 | -2.9 |  |  | no edge shown yet |
| rlm_quiet | total | 275-294 | 48.3 | 50.1 | -1.8 | -40.67 | -7.1 |  |  | DROP: below break-even |
| pin_move | moneyline | 296-302 | 49.5 | 47.7 | 1.8 | +28.16 | 4.7 |  |  | no edge shown yet |
| pin_move | spread | 475-483 | 49.6 | 50.2 | -0.7 | -49.82 | -5.2 |  |  | DROP: below break-even |
| pin_move | total | 483-483 | 50.0 | 50.0 | -0.0 | -42.69 | -4.4 |  |  | no edge shown yet |
| money_delta | moneyline | 147-384 | 27.7 | 29.6 | -1.9 | -65.48 | -12.3 |  |  | DROP: below break-even |
| money_delta | spread | 251-264 | 48.7 | 50.6 | -1.8 | -35.95 | -7.0 |  |  | DROP: below break-even |
| money_delta | total | 334-293 | 53.3 | 50.1 | 3.2 | +13.17 | 2.1 |  |  | no edge shown yet |
| pin_rlm | moneyline | 96-220 | 30.4 | 29.3 | 1.1 | -0.86 | -0.3 |  |  | DROP: below break-even |
| pin_rlm | spread | 63-50 | 55.8 | 50.5 | 5.2 | +7.16 | 6.3 |  |  | no edge shown yet |
| pin_rlm | total | 174-145 | 54.5 | 50.1 | 4.5 | +14.84 | 4.7 |  |  | no edge shown yet |
| follow_move | moneyline | 730-632 | 53.6 | 51.7 | 1.9 | -99.38 | -7.3 |  |  | no edge shown yet |
| follow_move | spread | 603-603 | 50.0 | 50.0 | 0.0 | -51.26 | -4.3 |  |  | DROP: below break-even |
| follow_move | total | 727-717 | 50.3 | 50.0 | 0.3 | -53.88 | -3.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 114-267 | 29.9 | 29.4 | 0.5 | -27.66 | -7.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 91-85 | 51.7 | 50.3 | 1.4 | -2.21 | -1.3 |  |  | no edge shown yet |
| rlm_ratio | total | 280-236 | 54.3 | 50.1 | 4.2 | +20.77 | 4.0 |  |  | no edge shown yet |
| money_level | moneyline | 1043-443 | 70.2 | 67.8 | 2.3 | -78.31 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 763-748 | 50.5 | 49.5 | 1.0 | -60.38 | -4.0 |  |  | no edge shown yet |
| money_level | total | 834-828 | 50.2 | 49.9 | 0.2 | -75.39 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 554-810 | 40.6 | 43.1 | -2.4 | -155.31 | -11.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 748-743 | 50.2 | 49.8 | 0.4 | -68.45 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | total | 794-808 | 49.6 | 50.0 | -0.5 | -83.62 | -5.2 |  |  | DROP: below break-even |
| money_moving | moneyline | 570-791 | 41.9 | 43.9 | -2.0 | -142.34 | -10.5 |  |  | DROP: below break-even |
| money_moving | spread | 747-744 | 50.1 | 49.7 | 0.4 | -70.54 | -4.7 |  |  | DROP: below break-even |
| money_moving | total | 790-821 | 49.0 | 50.0 | -1.0 | -100.35 | -6.2 |  |  | DROP: below break-even |
| pin_value | moneyline | 42-107 | 28.2 | 34.7 | -6.5 | +20.23 | 13.6 |  |  | DROP: below break-even |
| pin_value | spread | 396-358 | 52.5 | 49.9 | 2.6 | -13.06 | -1.7 |  |  | no edge shown yet |
| pin_value | total | 444-395 | 52.9 | 50.0 | 2.9 | +3.75 | 0.4 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 393-476 | 45.2 | 51.5 | -6.3 | -117.5 | -13.5 |  |  | DROP: below break-even |
| consensus_gap | spread | 172-150 | 53.4 | 49.6 | 3.8 | -2.46 | -0.8 |  |  | no edge shown yet |
| consensus_gap | total | 227-200 | 53.2 | 50.0 | 3.2 | +2.16 | 0.5 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 386-234 | 62.3 | 62.5 | -0.3 | -48.28 | -7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 368-232 | 61.3 | 62.0 | -0.7 | -49.9 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 525-764 | 40.7 | 43.1 | -2.3 | -134.21 | -10.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 135-131 | 50.8 | 56.5 | -5.7 | -40.68 | -15.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-69 | 15.9 | 29.5 | -13.7 | -33.61 | -41.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 168-391 | 30.1 | 28.7 | 1.4 | -56.0 | -10.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 302-152 | 66.5 | 69.0 | -2.5 | -26.34 | -5.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 145-257 | 36.1 | 46.2 | -10.1 | -48.62 | -12.1 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 510-204 | 71.4 | 68.6 | 2.9 | -41.13 | -5.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 283-357 | 44.2 | 45.2 | -1.0 | -54.81 | -8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 134-352 | 27.6 | 29.2 | -1.6 | -46.9 | -9.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 132-348 | 27.5 | 29.1 | -1.6 | -45.09 | -9.4 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 141-264 | 34.8 | 45.0 | -10.2 | -52.6 | -13.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 273-354 | 43.5 | 44.5 | -0.9 | -53.3 | -8.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 88-232 | 27.5 | 28.4 | -0.9 | -22.86 | -7.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 90-231 | 28.0 | 28.3 | -0.3 | -20.96 | -6.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 79-66 | 54.5 | 55.3 | -0.9 | +17.04 | 11.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-48 | 26.2 | 29.9 | -3.8 | -0.65 | -1.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 10-52 | 16.1 | 29.3 | -13.2 | -20.53 | -33.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 242-225 | 51.8 | 48.5 | 3.3 | +29.29 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 74-137 | 35.1 | 29.6 | 5.5 | +13.81 | 6.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 114-267 | 29.9 | 29.4 | 0.5 | -27.66 | -7.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 130-186 | 41.1 | 41.0 | 0.1 | +15.21 | 4.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 94-212 | 30.7 | 29.2 | 1.5 | +4.44 | 1.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 111-258 | 30.1 | 29.5 | 0.6 | -23.08 | -6.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 78-144 | 35.1 | 29.5 | 5.6 | +28.9 | 13.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 87-127 | 40.7 | 28.9 | 11.7 | +44.07 | 20.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 65-107 | 37.8 | 30.0 | 7.8 | +28.23 | 16.4 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 127-191 | 39.9 | 40.4 | -0.5 | +10.46 | 3.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 53-114 | 31.7 | 28.4 | 3.3 | +11.19 | 6.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 74-137 | 35.1 | 29.6 | 5.5 | +13.81 | 6.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 96-220 | 30.4 | 29.3 | 1.1 | -0.86 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 83-220 | 27.4 | 28.2 | -0.8 | -17.94 | -5.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 114-267 | 29.9 | 29.4 | 0.5 | -27.66 | -7.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 27-115 | 19.0 | 29.5 | -10.4 | -21.75 | -15.3 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-67 | 28.0 | 33.1 | -5.2 | +11.87 | 12.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 47-100 | 32.0 | 30.6 | 1.4 | -2.97 | -2.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 53-135 | 28.2 | 29.5 | -1.4 | -19.73 | -10.5 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-36 | 20.0 | 27.9 | -7.9 | -0.8 | -1.8 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 22-63 | 25.9 | 33.1 | -7.2 | +14.96 | 17.6 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-26 | 33.3 | 39.2 | -5.9 | -2.48 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-24 | 22.6 | 27.9 | -5.3 | +1.09 | 3.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 22-67 | 24.7 | 33.9 | -9.1 | +10.96 | 12.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 76-174 | 30.4 | 31.1 | -0.7 | -39.91 | -16.0 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 33-51 | 39.3 | 33.2 | 6.1 | +0.89 | 1.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 63-150 | 29.6 | 30.0 | -0.4 | -28.85 | -13.5 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 165-107 | 60.7 | 65.9 | -5.3 | -21.16 | -7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-27 | 43.8 | 34.3 | 9.4 | -1.81 | -3.8 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-36 | 41.9 | 35.7 | 6.2 | -4.59 | -7.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 56-140 | 28.6 | 29.2 | -0.7 | -30.48 | -15.6 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-14 | 46.2 | 61.9 | -15.7 | -6.83 | -26.3 |  |  | keep collecting (26/30) |
| follow_move+pin_value | moneyline | 6-19 | 24.0 | 38.5 | -14.5 | -3.48 | -13.9 |  |  | keep collecting (25/30) |
| pin_value+rlm_quiet | moneyline | 3-14 | 17.6 | 27.9 | -10.2 | -0.5 | -2.9 |  |  | keep collecting (17/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 27.9 | -11.2 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 56-38 | 59.6 | 49.3 | 10.3 | +10.06 | 10.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 87-81 | 51.8 | 49.4 | 2.3 | -6.5 | -3.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 54-55 | 49.5 | 49.8 | -0.2 | -8.43 | -7.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 122-100 | 55.0 | 49.6 | 5.3 | +4.54 | 2.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-5 | 64.3 | 50.5 | 13.7 | +2.65 | 18.9 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 86-81 | 51.5 | 49.5 | 2.0 | -7.4 | -4.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 333-317 | 51.2 | 49.8 | 1.5 | -14.47 | -2.2 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 315-319 | 49.7 | 50.2 | -0.5 | -30.74 | -4.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 49-38 | 56.3 | 50.5 | 5.8 | +6.64 | 7.6 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 126-99 | 56.0 | 49.8 | 6.2 | +11.29 | 5.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 91-85 | 51.7 | 50.3 | 1.4 | -2.21 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 334-318 | 51.2 | 49.8 | 1.4 | -14.34 | -2.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 262-265 | 49.7 | 50.0 | -0.3 | -28.29 | -5.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 61-50 | 55.0 | 50.5 | 4.4 | +5.33 | 4.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 187-185 | 50.3 | 49.7 | 0.6 | -23.26 | -6.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 89-84 | 51.4 | 50.3 | 1.2 | -3.15 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 740-736 | 50.1 | 49.7 | 0.4 | -68.82 | -4.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 63-50 | 55.8 | 50.5 | 5.2 | +7.16 | 6.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 177-172 | 50.7 | 50.1 | 0.6 | -16.76 | -4.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 58-50 | 53.7 | 50.4 | 3.3 | +2.7 | 2.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 265-266 | 49.9 | 50.0 | -0.1 | -26.56 | -5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 23-20 | 53.5 | 50.5 | 3.0 | +0.23 | 0.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 49-38 | 56.3 | 50.5 | 5.8 | +6.64 | 7.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 63-50 | 55.8 | 50.5 | 5.2 | +7.16 | 6.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 19-14 | 57.6 | 50.1 | 7.5 | +2.55 | 7.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 187-185 | 50.3 | 49.7 | 0.6 | -23.32 | -6.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 91-85 | 51.7 | 50.3 | 1.4 | -2.21 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 316-306 | 50.8 | 49.6 | 1.2 | -18.63 | -3.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 50-51 | 49.5 | 50.0 | -0.5 | -5.69 | -5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 574-560 | 50.6 | 49.5 | 1.1 | -43.22 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 96-81 | 54.2 | 49.2 | 5.1 | +1.25 | 0.7 |  |  | no edge shown yet |
| money_level+money_moving | spread | 573-559 | 50.6 | 49.5 | 1.1 | -43.14 | -3.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 243-250 | 49.3 | 49.8 | -0.5 | -30.55 | -6.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 193-181 | 51.6 | 49.5 | 2.1 | -14.38 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 24-20 | 54.5 | 50.4 | 4.1 | +0.6 | 1.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 90-105 | 46.2 | 50.5 | -4.3 | -22.9 | -11.7 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 80-80 | 50.0 | 50.1 | -0.1 | -7.92 | -5.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 150-166 | 47.5 | 50.4 | -2.9 | -30.65 | -9.7 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 70-53 | 56.9 | 50.4 | 6.5 | +8.38 | 6.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 148-164 | 47.4 | 50.4 | -2.9 | -30.5 | -9.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 131-129 | 50.4 | 50.8 | -0.4 | -7.5 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 28-16 | 63.6 | 50.9 | 12.7 | +9.53 | 21.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 50-39 | 56.2 | 50.8 | 5.4 | +6.75 | 7.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 33-23 | 58.9 | 50.1 | 8.8 | +6.74 | 12.0 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 74-88 | 45.7 | 50.6 | -5.0 | -20.82 | -12.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 35-46 | 43.2 | 50.3 | -7.1 | -14.46 | -17.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 31-29 | 51.7 | 50.7 | 1.0 | -0.96 | -1.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 33-46 | 41.8 | 50.8 | -9.0 | -15.51 | -19.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 49-39 | 55.7 | 50.8 | 4.9 | +5.8 | 6.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 74-71 | 51.0 | 51.0 | 0.1 | -2.28 | -1.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 17-9 | 65.4 | 51.2 | 14.2 | +6.64 | 25.5 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 7-6 | 53.8 | 51.3 | 2.5 | +0.05 | 0.4 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | spread | 18-19 | 48.6 | 50.9 | -2.2 | -3.11 | -8.4 |  |  | no edge shown yet |
| follow_move+money_delta | total | 188-175 | 51.8 | 50.1 | 1.7 | -2.83 | -0.8 |  |  | no edge shown yet |
| money_level+money_moving | total | 428-442 | 49.2 | 50.0 | -0.8 | -54.47 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 426-433 | 49.6 | 50.0 | -0.4 | -47.15 | -5.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 769-789 | 49.4 | 50.0 | -0.7 | -87.5 | -5.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 125-116 | 51.9 | 49.9 | 2.0 | -5.51 | -2.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 69-55 | 55.6 | 50.0 | 5.7 | +6.36 | 5.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 129-110 | 54.0 | 50.0 | 4.0 | +4.74 | 2.0 |  |  | no edge shown yet |
| follow_move+money_moving | total | 463-477 | 49.3 | 50.0 | -0.8 | -54.62 | -5.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 474-479 | 49.7 | 50.0 | -0.3 | -46.59 | -4.9 |  |  | DROP: below break-even |
| money_level+pin_move | total | 259-257 | 50.2 | 50.0 | 0.2 | -22.67 | -4.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 230-209 | 52.4 | 49.9 | 2.5 | -4.03 | -0.9 |  |  | no edge shown yet |
| pin_move+pin_value | total | 203-188 | 51.9 | 50.0 | 1.9 | -5.34 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 275-294 | 48.3 | 50.1 | -1.8 | -40.67 | -7.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 305-319 | 48.9 | 50.0 | -1.2 | -40.68 | -6.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 181-186 | 49.3 | 50.1 | -0.8 | -19.6 | -5.3 |  |  | no edge shown yet |
| money_delta+money_moving | total | 255-236 | 51.9 | 50.1 | 1.9 | -2.33 | -0.5 |  |  | no edge shown yet |
| follow_move+money_level | total | 373-365 | 50.5 | 50.0 | 0.6 | -27.41 | -3.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 182-158 | 53.5 | 50.0 | 3.5 | +5.8 | 1.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 187-181 | 50.8 | 50.0 | 0.8 | -12.54 | -3.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 190-183 | 50.9 | 50.0 | 0.9 | -11.85 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 108-91 | 54.3 | 50.0 | 4.3 | +5.37 | 2.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 110-91 | 54.7 | 50.0 | 4.8 | +7.15 | 3.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 89-65 | 57.8 | 50.0 | 7.8 | +14.06 | 9.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 38-20 | 65.5 | 50.0 | 15.5 | +13.96 | 24.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 25-18 | 58.1 | 50.1 | 8.1 | +4.55 | 10.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 79-89 | 47.0 | 50.1 | -3.1 | -16.38 | -9.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 256-233 | 52.4 | 50.1 | 2.3 | +1.58 | 0.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 176-181 | 49.3 | 50.1 | -0.8 | -19.14 | -5.4 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 97-90 | 51.9 | 50.1 | 1.8 | -1.57 | -0.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 128-120 | 51.6 | 50.1 | 1.5 | -2.78 | -1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 307-321 | 48.9 | 50.0 | -1.1 | -40.77 | -6.5 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 370-377 | 49.5 | 50.0 | -0.5 | -39.44 | -5.3 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 60-60 | 50.0 | 50.1 | -0.1 | -5.2 | -4.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 19-13 | 59.4 | 50.0 | 9.3 | +4.03 | 12.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 33-14 | 70.2 | 50.0 | 20.2 | +15.47 | 32.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 148-125 | 54.2 | 50.1 | 4.1 | +11.17 | 4.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 280-236 | 54.3 | 50.1 | 4.2 | +20.77 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 56-40 | 58.3 | 50.1 | 8.2 | +11.45 | 11.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 97-72 | 57.4 | 50.1 | 7.3 | +16.37 | 9.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 170-141 | 54.7 | 50.1 | 4.6 | +15.15 | 4.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 272-231 | 54.1 | 50.1 | 4.0 | +18.46 | 3.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 174-145 | 54.5 | 50.1 | 4.5 | +14.84 | 4.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 158-131 | 54.7 | 50.1 | 4.6 | +14.08 | 4.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 59-43 | 57.8 | 50.1 | 7.8 | +10.53 | 10.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 148-125 | 54.2 | 50.1 | 4.1 | +11.17 | 4.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 174-145 | 54.5 | 50.1 | 4.5 | +14.84 | 4.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 66-45 | 59.5 | 50.1 | 9.4 | +14.8 | 13.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 280-236 | 54.3 | 50.1 | 4.2 | +20.77 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 94-73 | 56.3 | 50.1 | 6.2 | +13.35 | 8.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 150-117 | 56.2 | 50.1 | 6.1 | +20.48 | 7.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 80-57 | 58.4 | 50.1 | 8.3 | +15.5 | 11.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 128-144 | 47.1 | 50.1 | -3.0 | -26.13 | -9.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 76-79 | 49.0 | 50.1 | -1.1 | -9.15 | -5.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 151-149 | 50.3 | 50.1 | 0.2 | -10.0 | -3.3 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 336-510 | 39.7 | -1.7 | -11.0 |  |
| rlm_quiet | close | 3k+ bets | 154-197 | 43.9 | 2.1 | -2.7 |  |
| rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.2 | -1.1 |  |
| rlm_quiet | close | pin $1-2k | 177-246 | 41.8 | -2.0 | -7.8 |  |
| rlm_quiet | close | pin $2k+ | 168-214 | 44.0 | 6.7 | 5.0 |  |
| rlm_quiet | close | pin limit <$1k | 97-87 | 52.7 | 2.9 | 1.4 |  |
| pin_move | close | 1-3k bets | 766-740 | 50.9 | 1.6 | -0.8 |  |
| pin_move | close | 3k+ bets | 328-367 | 47.2 | -2.7 | -7.9 |  |
| pin_move | close | <1k bets | 160-158 | 50.3 | 0.1 | 1.6 |  |
| pin_move | close | pin $1-2k | 588-573 | 50.6 | 0.7 | -0.6 |  |
| pin_move | close | pin $2k+ | 473-500 | 48.6 | -0.3 | -4.3 |  |
| pin_move | close | pin limit <$1k | 193-195 | 49.7 | -0.2 | -3.8 |  |
| money_delta | close | 1-3k bets | 438-552 | 44.2 | 0.1 | -7.3 |  |
| money_delta | close | 3k+ bets | 206-257 | 44.5 | 1.2 | -0.9 |  |
| money_delta | close | <1k bets | 88-132 | 40.0 | -2.8 | -5.3 |  |
| money_delta | close | pin $1-2k | 261-282 | 48.1 | 2.5 | 1.4 |  |
| money_delta | close | pin $2k+ | 202-278 | 42.1 | 1.7 | -4.8 |  |
| money_delta | close | pin limit <$1k | 107-99 | 51.9 | 2.1 | 1.8 |  |
| pin_rlm | close | 1-3k bets | 204-242 | 45.7 | 4.3 | 4.5 |  |
| pin_rlm | close | 3k+ bets | 86-123 | 41.1 | -0.0 | -7.0 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.8 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 148-169 | 46.7 | 2.8 | 5.5 |  |
| pin_rlm | close | pin $2k+ | 109-186 | 36.9 | 2.0 | -5.1 |  |
| pin_rlm | close | pin limit <$1k | 76-60 | 55.9 | 6.4 | 13.9 |  |
| follow_move | close | 1-3k bets | 1244-1180 | 51.3 | 1.1 | -5.2 |  |
| follow_move | close | 3k+ bets | 509-497 | 50.6 | -0.4 | -5.0 |  |
| follow_move | close | <1k bets | 307-272 | 53.0 | 1.6 | -4.5 |  |
| follow_move | close | pin $1-2k | 654-666 | 49.5 | -0.7 | -5.8 |  |
| follow_move | close | pin $2k+ | 595-521 | 53.3 | 2.6 | -0.1 |  |
| follow_move | close | pin limit <$1k | 244-232 | 51.3 | 1.2 | -2.2 |  |
| rlm_ratio | close | 1-3k bets | 302-371 | 44.9 | 1.9 | -2.4 |  |
| rlm_ratio | close | 3k+ bets | 116-147 | 44.1 | 1.6 | -3.4 |  |
| rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.4 | 11.5 |  |
| rlm_ratio | close | pin $1-2k | 181-187 | 49.2 | 4.1 | 5.3 |  |
| rlm_ratio | close | pin $2k+ | 107-153 | 41.2 | 4.6 | -1.4 |  |
| rlm_ratio | close | pin limit <$1k | 95-73 | 56.5 | 6.8 | 8.9 |  |
| money_level | close | 1-3k bets | 1633-1174 | 58.2 | 2.6 | -2.3 |  |
| money_level | close | 3k+ bets | 632-559 | 53.1 | -2.1 | -7.8 |  |
| money_level | close | <1k bets | 375-281 | 57.2 | 1.0 | -7.8 |  |
| money_level | close | pin $1-2k | 784-705 | 52.7 | -1.0 | -6.7 |  |
| money_level | close | pin $2k+ | 736-584 | 55.8 | -2.0 | -7.5 |  |
| money_level | close | pin limit <$1k | 270-277 | 49.4 | -0.8 | -6.4 |  |
| sharp_gap | close | 1-3k bets | 1271-1406 | 47.5 | -0.3 | -7.0 |  |
| sharp_gap | close | 3k+ bets | 525-633 | 45.3 | -2.1 | -6.8 |  |
| sharp_gap | close | <1k bets | 300-318 | 48.5 | -0.0 | -6.0 |  |
| sharp_gap | close | pin $1-2k | 676-748 | 47.5 | -0.9 | -5.0 |  |
| sharp_gap | close | pin $2k+ | 571-701 | 44.9 | -1.2 | -6.5 |  |
| sharp_gap | close | pin limit <$1k | 266-259 | 50.7 | 0.9 | -1.3 |  |
| money_moving | close | 1-3k bets | 1281-1403 | 47.7 | -0.3 | -7.0 |  |
| money_moving | close | 3k+ bets | 528-633 | 45.5 | -2.5 | -7.9 |  |
| money_moving | close | <1k bets | 298-316 | 48.5 | 0.1 | -5.0 |  |
| money_moving | close | pin $1-2k | 675-754 | 47.2 | -1.3 | -5.6 |  |
| money_moving | close | pin $2k+ | 582-691 | 45.7 | -0.5 | -5.4 |  |
| money_moving | close | pin limit <$1k | 261-269 | 49.2 | -0.6 | -4.0 |  |
| pin_value | close | 1-3k bets | 555-516 | 51.8 | 3.3 | 3.4 |  |
| pin_value | close | 3k+ bets | 201-237 | 45.9 | -3.2 | -11.4 |  |
| pin_value | close | <1k bets | 124-106 | 53.9 | 5.6 | 9.7 |  |
| pin_value | close | pin $1-2k | 414-423 | 49.5 | 0.6 | -2.3 |  |
| pin_value | close | pin $2k+ | 258-280 | 48.0 | 0.5 | -1.0 |  |
| pin_value | close | pin limit <$1k | 210-157 | 57.2 | 7.3 | 9.8 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 476-482 | 49.7 | -0.9 | -7.8 |  |
| consensus_gap | close | 3k+ bets | 209-207 | 50.2 | -1.9 | -1.2 |  |
| consensus_gap | close | <1k bets | 106-134 | 44.2 | -4.6 | -15.0 |  |
| consensus_gap | close | pin $1-2k | 240-219 | 52.3 | 1.3 | 4.9 |  |
| consensus_gap | close | pin $2k+ | 248-225 | 52.4 | -1.8 | -1.8 |  |
| consensus_gap | close | pin limit <$1k | 83-73 | 53.2 | 3.3 | 2.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 165-141 | 53.9 | 2.3 | -1.8 |  |
| consensus_gap+money_level | close | 1-3k bets | 324-185 | 63.7 | 3.8 | 3.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 205-250 | 45.1 | -2.3 | -7.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 122-99 | 55.2 | 4.6 | 10.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 173-173 | 50.0 | 3.2 | 2.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 204-255 | 44.4 | -2.4 | -8.5 |  |
| follow_move+money_level | close | 1-3k bets | 744-518 | 59.0 | 3.1 | -1.9 |  |
| follow_move+money_moving | close | 1-3k bets | 671-700 | 48.9 | 0.6 | -4.6 |  |
| follow_move+pin_move | close | 1-3k bets | 556-547 | 50.4 | 1.1 | -2.7 |  |
| follow_move+pin_value | close | 1-3k bets | 195-166 | 54.0 | 4.7 | 4.9 |  |
| follow_move+sharp_gap | close | 1-3k bets | 674-701 | 49.0 | 0.8 | -4.1 |  |
| money_level+money_moving | close | 1-3k bets | 869-724 | 54.6 | 1.9 | -2.4 |  |
| money_level+pin_move | close | 1-3k bets | 420-358 | 54.0 | 1.2 | -1.9 |  |
| money_level+pin_value | close | 1-3k bets | 283-229 | 55.3 | 5.3 | 3.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 852-716 | 54.3 | 1.8 | -2.3 |  |
| money_moving+pin_move | close | 1-3k bets | 441-448 | 49.6 | 1.7 | -0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 252-256 | 49.6 | 1.6 | 0.2 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1234-1360 | 47.6 | -0.3 | -6.6 |  |
| pin_move+pin_value | close | 1-3k bets | 248-224 | 52.5 | 3.1 | 1.1 |  |
| pin_move+sharp_gap | close | 1-3k bets | 445-452 | 49.6 | 1.8 | -0.5 |  |
| pin_value+sharp_gap | close | 1-3k bets | 256-263 | 49.3 | 1.4 | -0.5 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 336-510 | 39.7 | -1.7 | -11.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 185-289 | 39.0 | -1.9 | -9.1 |  |
| consensus_gap+money_delta | close | 1-3k bets | 46-93 | 33.1 | -5.0 | -17.7 |  |
| follow_move+money_delta | close | 1-3k bets | 223-269 | 45.3 | 0.5 | -8.2 |  |
| money_delta+money_level | close | 1-3k bets | 135-127 | 51.5 | 3.8 | 3.9 |  |
| money_delta+money_moving | close | 1-3k bets | 319-448 | 41.6 | -1.0 | -10.1 |  |
| money_delta+pin_value | close | 1-3k bets | 96-83 | 53.6 | 6.7 | 10.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 319-444 | 41.8 | -0.8 | -9.7 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 157-175 | 47.3 | 2.0 | -3.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 30-47 | 39.0 | 0.7 | 3.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 72-51 | 58.5 | 11.2 | 13.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 193-196 | 49.6 | 6.4 | 8.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 58-54 | 51.8 | 5.8 | 12.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 204-242 | 45.7 | 4.3 | 4.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 107-138 | 43.7 | 2.6 | -4.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 199-234 | 46.0 | 4.4 | 5.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 35-50 | 41.2 | 1.8 | -1.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 302-371 | 44.9 | 1.9 | -2.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 152-197 | 43.6 | 0.6 | -9.7 |  |
| money_level+rlm_ratio | close | 1-3k bets | 116-100 | 53.7 | 5.6 | 4.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 294-360 | 45.0 | 2.0 | -1.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 171-167 | 50.6 | 6.4 | 7.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 57-44 | 56.4 | 8.3 | 8.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 302-371 | 44.9 | 1.9 | -2.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 25-61 | 29.1 | -7.5 | -23.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 161-177 | 47.6 | 5.0 | 2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 179-285 | 38.6 | -2.2 | -9.7 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 168-207 | 44.8 | 1.7 | -2.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 82-124 | 39.8 | 0.3 | -5.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 161-177 | 47.6 | 5.0 | 2.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 152-246 | 38.2 | -1.5 | -8.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 98-167 | 37.0 | -4.4 | -20.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 47-56 | 45.6 | -1.6 | -2.6 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 86-66 | 56.6 | 1.1 | -0.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 91-115 | 44.2 | -4.9 | 1.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 65-56 | 53.7 | -0.3 | -1.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-16 | 40.7 | -1.4 | -8.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 73-72 | 50.3 | 2.5 | 1.4 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 13-13 | 50.0 | 8.3 | 12.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 89-115 | 43.6 | -4.6 | 2.6 |  |
| follow_move+money_moving | close | 3k+ bets | 259-311 | 45.4 | -3.3 | -10.9 |  |
| follow_move+pin_move | close | 3k+ bets | 261-264 | 49.7 | -0.5 | -3.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 76-88 | 46.3 | 4.0 | 3.5 |  |
| follow_move+pin_value | close | 3k+ bets | 77-84 | 47.8 | -1.9 | -9.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 116-147 | 44.1 | 1.6 | -3.4 |  |
| follow_move+sharp_gap | close | 3k+ bets | 258-310 | 45.4 | -2.8 | -9.6 |  |
| money_moving+pin_move | close | 3k+ bets | 174-230 | 43.1 | -5.3 | -13.4 |  |
| money_moving+pin_rlm | close | 3k+ bets | 83-119 | 41.1 | 0.1 | -6.8 |  |
| money_moving+pin_value | close | 3k+ bets | 95-130 | 42.2 | -6.2 | -15.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 111-143 | 43.7 | 1.1 | -4.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 509-613 | 45.4 | -2.2 | -7.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 81-104 | 43.8 | 0.9 | -1.7 |  |
| pin_move+pin_value | close | 3k+ bets | 92-114 | 44.7 | -4.9 | -15.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 76-88 | 46.3 | 2.6 | 1.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 172-233 | 42.5 | -5.6 | -13.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 21-27 | 43.8 | -3.3 | -16.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 76-88 | 46.3 | 4.0 | 3.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 86-123 | 41.1 | -0.0 | -7.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 21-22 | 48.8 | 0.3 | -7.2 |  |
| pin_value+sharp_gap | close | 3k+ bets | 95-130 | 42.2 | -6.4 | -15.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 116-147 | 44.1 | 1.6 | -3.4 |  |
| follow_move+money_delta | close | 3k+ bets | 88-126 | 41.1 | -2.4 | -10.5 |  |
| money_level+money_moving | close | 3k+ bets | 322-339 | 48.7 | -3.8 | -10.6 |  |
| money_level+sharp_gap | close | 3k+ bets | 315-335 | 48.5 | -3.6 | -10.1 |  |
| follow_move+money_level | close | 3k+ bets | 283-243 | 53.8 | -2.5 | -8.7 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-36 | 50.0 | 3.7 | 0.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 131-112 | 53.9 | -5.4 | -11.0 |  |
| money_level+pin_move | close | 3k+ bets | 164-172 | 48.8 | -5.4 | -12.3 |  |
| money_level+pin_value | close | 3k+ bets | 99-122 | 44.8 | -5.6 | -16.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 18-24 | 42.9 | 1.6 | -6.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 154-197 | 43.9 | 2.1 | -2.7 |  |
| money_delta+money_moving | close | 3k+ bets | 157-203 | 43.6 | 1.2 | 1.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 69-98 | 41.3 | 1.1 | -4.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 87-120 | 42.0 | 0.6 | -5.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 83-120 | 40.9 | -0.8 | -8.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 32-36 | 47.1 | 7.5 | 29.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 45-72 | 38.5 | -2.1 | -9.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 154-198 | 43.8 | 1.5 | 1.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 85-102 | 45.5 | 2.8 | 1.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 42-60 | 41.2 | 1.0 | -1.7 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 21-29 | 42.0 | -7.0 | -20.1 |  |
| money_delta+money_level | close | 3k+ bets | 57-64 | 47.1 | 1.4 | -5.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-24 | 51.0 | 6.6 | 5.4 |  |
| money_delta+pin_value | close | 3k+ bets | 45-51 | 46.9 | -0.1 | -7.6 |  |
| money_delta+pin_move | close | 3k+ bets | 70-94 | 42.7 | -2.4 | -6.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 51-64 | 44.3 | 3.5 | 3.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 62-72 | 46.3 | 4.4 | 5.0 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 196-168 | 53.8 | 0.4 | -9.1 |  |
| money_level+sharp_gap | close | <1k bets | 201-170 | 54.2 | 0.5 | -9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 291-312 | 48.3 | -0.1 | -5.5 |  |
| consensus_gap+money_level | close | <1k bets | 68-51 | 57.1 | -2.8 | -15.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-64 | 40.7 | -6.9 | -16.4 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.7 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-32 | 48.4 | 2.5 | 13.2 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-66 | 40.0 | -7.3 | -17.6 |  |
| money_level+pin_move | close | <1k bets | 83-81 | 50.6 | -3.1 | -9.3 |  |
| money_level+pin_value | close | <1k bets | 53-52 | 50.5 | 0.3 | -5.3 |  |
| money_moving+pin_move | close | <1k bets | 82-89 | 48.0 | 0.1 | 5.8 |  |
| money_moving+pin_value | close | <1k bets | 49-42 | 53.8 | 5.9 | 16.2 |  |
| pin_move+pin_value | close | <1k bets | 53-47 | 53.0 | 3.4 | 3.9 |  |
| pin_move+sharp_gap | close | <1k bets | 82-90 | 47.7 | -0.5 | 3.3 |  |
| pin_value+sharp_gap | close | <1k bets | 48-41 | 53.9 | 5.8 | 16.7 |  |
| follow_move+money_delta | close | <1k bets | 43-59 | 42.2 | -1.2 | -2.7 |  |
| follow_move+money_moving | close | <1k bets | 149-137 | 52.1 | 2.9 | 1.5 |  |
| follow_move+pin_move | close | <1k bets | 110-107 | 50.7 | 0.3 | 3.9 |  |
| follow_move+sharp_gap | close | <1k bets | 149-137 | 52.1 | 2.5 | -0.2 |  |
| money_delta+money_moving | close | <1k bets | 63-103 | 38.0 | -3.0 | -3.5 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.2 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 63-103 | 38.0 | -3.0 | -3.5 |  |
| follow_move+rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.2 | -1.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.4 | 11.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-36 | 41.0 | 0.7 | 5.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-44 | 43.6 | 1.9 | 5.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-47 | 52.0 | 10.6 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.4 | 11.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-41 | 50.0 | 9.6 | 24.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-47 | 51.0 | 9.3 | 22.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-70 | 48.9 | 6.4 | 11.5 |  |
| follow_move+money_level | close | <1k bets | 172-111 | 60.8 | 2.8 | -4.9 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -5.8 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.6 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.5 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.8 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.8 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.3 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-27 | 51.8 | -3.8 | -19.4 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 42-25 | 62.7 | 13.2 | 19.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.6 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 36-33 | 52.2 | 7.7 | 34.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.4 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.8 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.8 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.6 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 11.9 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.2 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-30 | 37.5 | -6.9 | -25.8 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.3 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.5 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.6 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.6 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 92-72 | 56.1 | 2.9 | 2.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 107-112 | 48.9 | 0.1 | 6.2 |  |
| consensus_gap+pin_move | close | pin $1-2k | 93-79 | 54.1 | 2.0 | 8.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-24 | 46.7 | 5.0 | 23.4 |  |
| consensus_gap+pin_value | close | pin $1-2k | 129-131 | 49.6 | 2.3 | 1.3 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 105-110 | 48.8 | 0.6 | 7.0 |  |
| follow_move+money_moving | close | pin $1-2k | 372-403 | 48.0 | -0.9 | -4.9 |  |
| follow_move+pin_move | close | pin $1-2k | 425-437 | 49.3 | -0.6 | -3.6 |  |
| follow_move+pin_rlm | close | pin $1-2k | 127-135 | 48.5 | 3.3 | 6.4 |  |
| follow_move+pin_value | close | pin $1-2k | 150-150 | 50.0 | 0.3 | -5.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 181-187 | 49.2 | 4.1 | 5.3 |  |
| follow_move+sharp_gap | close | pin $1-2k | 377-401 | 48.5 | -0.4 | -4.1 |  |
| money_moving+pin_move | close | pin $1-2k | 328-353 | 48.2 | -0.7 | -2.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 143-162 | 46.9 | 2.6 | 6.2 |  |
| money_moving+pin_value | close | pin $1-2k | 176-202 | 46.6 | -2.0 | -7.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 177-180 | 49.6 | 4.2 | 6.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 657-730 | 47.4 | -1.0 | -5.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 145-150 | 49.2 | 4.0 | 10.0 |  |
| pin_move+pin_value | close | pin $1-2k | 184-196 | 48.4 | -1.4 | -7.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 138-135 | 50.5 | 4.4 | 9.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 332-358 | 48.1 | -0.5 | -2.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 39-44 | 47.0 | -1.3 | -5.9 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 127-135 | 48.5 | 3.3 | 6.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 148-169 | 46.7 | 2.8 | 5.5 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 41-39 | 51.2 | 2.1 | -2.5 |  |
| pin_value+sharp_gap | close | pin $1-2k | 176-198 | 47.1 | -1.4 | -6.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 181-187 | 49.2 | 4.1 | 5.3 |  |
| follow_move+money_level | close | pin $1-2k | 383-330 | 53.7 | -0.2 | -5.3 |  |
| money_level+rlm_ratio | close | pin $1-2k | 71-58 | 55.0 | 7.3 | 7.0 |  |
| money_level+sharp_gap | close | pin $1-2k | 428-434 | 49.7 | -1.7 | -8.1 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 12-20 | 37.5 | -4.5 | -15.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 177-246 | 41.8 | -2.0 | -7.8 |  |
| money_level+money_moving | close | pin $1-2k | 431-439 | 49.5 | -2.0 | -8.5 |  |
| consensus_gap+money_level | close | pin $1-2k | 148-112 | 56.9 | 0.2 | -2.9 |  |
| money_level+pin_value | close | pin $1-2k | 205-192 | 51.6 | 1.6 | -3.5 |  |
| money_level+pin_move | close | pin $1-2k | 315-295 | 51.6 | -0.9 | -5.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 105-134 | 43.9 | 0.2 | 1.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 123-152 | 44.7 | -0.5 | 0.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 64-90 | 41.6 | -2.0 | 1.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 87-113 | 43.5 | 0.5 | 2.6 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 106-135 | 44.0 | 0.2 | 0.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 49-43 | 53.3 | 7.0 | 4.5 |  |
| follow_move+money_delta | close | pin $1-2k | 135-155 | 46.6 | 0.9 | -4.1 |  |
| money_delta+money_moving | close | pin $1-2k | 186-224 | 45.4 | 1.3 | -0.8 |  |
| money_delta+pin_move | close | pin $1-2k | 125-132 | 48.6 | 2.2 | 1.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 85-98 | 46.4 | 3.4 | 2.7 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 97-106 | 47.8 | 3.5 | 1.0 |  |
| money_delta+sharp_gap | close | pin $1-2k | 186-221 | 45.7 | 1.5 | -0.0 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 77-75 | 50.7 | 3.0 | -1.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-34 | 49.3 | 7.9 | 30.9 |  |
| money_delta+pin_value | close | pin $1-2k | 79-73 | 52.0 | 3.8 | 4.7 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 56-92 | 37.8 | -5.0 | -15.8 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 34-57 | 37.4 | -11.6 | -28.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 85-60 | 58.6 | 1.0 | -3.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 21-47 | 30.9 | -4.4 | -29.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 166-114 | 59.3 | -4.9 | -8.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 90-133 | 40.4 | -7.8 | -10.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 78-72 | 52.0 | -0.9 | -4.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 86-92 | 48.3 | 3.4 | 7.0 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.9 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 90-137 | 39.6 | -8.3 | -10.8 |  |
| follow_move+money_delta | close | pin $2k+ | 84-115 | 42.2 | 2.0 | -5.5 |  |
| follow_move+money_level | close | pin $2k+ | 331-226 | 59.4 | 0.0 | -3.9 |  |
| follow_move+money_moving | close | pin $2k+ | 276-301 | 47.8 | 1.1 | -3.7 |  |
| follow_move+pin_move | close | pin $2k+ | 370-346 | 51.7 | 2.4 | 1.0 |  |
| follow_move+pin_value | close | pin $2k+ | 78-70 | 52.7 | 4.3 | 5.9 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 107-153 | 41.2 | 4.6 | -1.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 270-302 | 47.2 | 0.7 | -4.3 |  |
| money_delta+money_level | close | pin $2k+ | 55-51 | 51.9 | 7.3 | 5.1 |  |
| money_delta+money_moving | close | pin $2k+ | 148-221 | 40.1 | 1.9 | -4.5 |  |
| money_delta+pin_move | close | pin $2k+ | 78-123 | 38.8 | -2.4 | -12.5 |  |
| money_delta+pin_value | close | pin $2k+ | 46-58 | 44.2 | 0.4 | -4.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 52-80 | 39.4 | 2.8 | -4.7 |  |
| money_delta+sharp_gap | close | pin $2k+ | 146-219 | 40.0 | 1.7 | -4.6 |  |
| money_level+money_moving | close | pin $2k+ | 384-368 | 51.1 | -2.0 | -7.1 |  |
| money_level+pin_move | close | pin $2k+ | 245-208 | 54.1 | -1.8 | -5.6 |  |
| money_level+pin_value | close | pin $2k+ | 117-122 | 49.0 | -1.4 | -9.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 36-36 | 50.0 | 5.1 | 0.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 378-373 | 50.3 | -2.6 | -7.8 |  |
| money_moving+pin_move | close | pin $2k+ | 245-288 | 46.0 | -0.2 | -5.3 |  |
| money_moving+pin_value | close | pin $2k+ | 127-153 | 45.4 | -1.1 | -2.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 107-151 | 41.5 | 4.9 | -0.7 |  |
| money_moving+sharp_gap | close | pin $2k+ | 564-684 | 45.2 | -0.9 | -5.8 |  |
| pin_move+pin_value | close | pin $2k+ | 115-118 | 49.4 | 0.6 | -5.6 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 85-104 | 45.0 | 7.1 | 7.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 242-292 | 45.3 | -0.8 | -6.0 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 14-17 | 45.2 | 1.3 | -12.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 127-158 | 44.6 | -2.1 | -4.1 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 107-153 | 41.2 | 4.6 | -1.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-41 | 25.5 | -8.5 | -30.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-23 | 34.3 | -0.1 | -26.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 86-118 | 42.2 | 6.5 | 4.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 168-214 | 44.0 | 6.7 | 5.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 109-183 | 37.3 | 2.6 | -4.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 83-124 | 40.1 | 5.5 | 0.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 95-129 | 42.4 | 5.7 | 3.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 119-143 | 45.4 | 6.9 | 7.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 53-89 | 37.3 | 5.1 | 2.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 86-118 | 42.2 | 6.5 | 4.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 109-186 | 36.9 | 2.0 | -5.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 63-105 | 37.5 | 5.2 | -0.4 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 82-124 | 39.8 | 5.1 | -0.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 55-105 | 34.4 | -0.2 | -11.1 |  |
| money_level+pin_rlm | close | pin $2k+ | 35-26 | 57.4 | 13.8 | 15.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 20-31 | 39.2 | -1.1 | -5.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 47-76 | 38.2 | 1.8 | -7.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 17-21 | 44.7 | 1.1 | 11.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 57-63 | 47.5 | -2.2 | -8.7 |  |
| money_level+money_moving | close | pin limit <$1k | 138-150 | 47.9 | -2.0 | -8.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 136-143 | 48.7 | -1.2 | -6.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 249-246 | 50.3 | 0.5 | -1.8 |  |
| consensus_gap+money_level | close | pin limit <$1k | 44-44 | 50.0 | -0.3 | -7.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 31-25 | 55.4 | 6.3 | 12.5 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 62-54 | 53.4 | 4.0 | 4.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 151-152 | 49.8 | -0.0 | -4.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 158-151 | 51.1 | 1.3 | -2.0 |  |
| money_level+pin_move | close | pin limit <$1k | 107-111 | 49.1 | -0.9 | -6.6 |  |
| money_level+pin_value | close | pin limit <$1k | 113-90 | 55.7 | 5.7 | 5.3 |  |
| pin_move+pin_value | close | pin limit <$1k | 94-72 | 56.6 | 6.7 | 10.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 34-19 | 64.2 | 14.4 | 19.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 40-40 | 50.0 | 1.0 | 0.4 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 42-42 | 50.0 | 0.9 | 0.0 |  |
| follow_move+money_level | close | pin limit <$1k | 122-124 | 49.6 | -0.7 | -6.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 132-138 | 48.9 | -1.0 | -6.4 |  |
| follow_move+pin_value | close | pin limit <$1k | 86-56 | 60.6 | 10.5 | 15.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 124-129 | 49.0 | -0.8 | -4.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 93-74 | 55.7 | 5.9 | 8.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 125-128 | 49.4 | -0.4 | -3.7 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 96-79 | 54.9 | 5.0 | 6.8 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 97-87 | 52.7 | 2.9 | 1.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 65-53 | 55.1 | 5.3 | 5.8 |  |
| money_delta+money_moving | close | pin limit <$1k | 87-84 | 50.9 | 1.2 | 0.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-10 | 58.3 | 10.2 | 29.5 |  |
| money_delta+money_level | close | pin limit <$1k | 29-34 | 46.0 | -4.0 | -11.7 |  |
| money_delta+pin_value | close | pin limit <$1k | 34-15 | 69.4 | 19.8 | 41.2 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 86-82 | 51.2 | 1.5 | 0.8 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 46-53 | 46.5 | -3.0 | -6.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 10-5 | 66.7 | 19.6 | 56.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 38-34 | 52.8 | 3.6 | 7.6 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 73-58 | 55.7 | 6.3 | 13.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 75-60 | 55.6 | 5.9 | 10.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 30-12 | 71.4 | 21.9 | 47.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 76-60 | 55.9 | 6.4 | 13.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 10-4 | 71.4 | 22.9 | 36.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 30-15 | 66.7 | 16.6 | 27.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 28-27 | 50.9 | 1.5 | -2.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 47-47 | 50.0 | 0.3 | -3.8 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 58-47 | 55.2 | 5.6 | 6.2 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 95-73 | 56.5 | 6.8 | 8.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 47-43 | 52.2 | 2.6 | 0.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 59-52 | 53.2 | 3.4 | 2.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 89-70 | 56.0 | 6.3 | 7.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 58-49 | 54.2 | 4.5 | 4.2 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 29-23 | 55.8 | 6.5 | 7.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 58-47 | 55.2 | 5.6 | 6.2 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 56-41 | 57.7 | 8.1 | 10.9 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 95-73 | 56.5 | 6.8 | 8.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 26-21 | 55.3 | 5.2 | 6.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 32-27 | 54.2 | 4.5 | 4.9 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 32-13 | 71.1 | 21.0 | 36.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 10-6 | 62.5 | 13.8 | 19.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.9 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 4-9 | 30.8 | -10.3 | -9.9 | -0.09 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.5 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 66-82 | 44.6 | 7.7 | 19.3 | 0.42 |
| rlm_quiet | early | pin $1-2k | 5-10 | 33.3 | -1.9 | -2.6 | -0.43 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 1-4 | 20.0 | -34.4 | -63.1 | 0.34 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.0 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 21-34 | 38.2 | -11.7 | -26.4 | 0.28 |
| pin_move | early | pin $1-2k | 7-19 | 26.9 | -23.7 | -45.1 | 0.52 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.9 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 15-23 | 39.5 | -11.0 | -26.1 | 0.36 |
| money_delta | early | 1-3k bets | 2-2 | 50.0 | 5.6 | -7.4 | -0.43 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 13-13 | 50.0 | 11.9 | 32.3 | 1.03 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.3 | 88.6 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 33-24 | 57.9 | 6.8 | 4.7 | 0.18 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.2 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1126-980 | 53.5 | 2.8 | -1.6 | 0.13 |
| follow_move | early | pin $1-2k | 55-44 | 55.6 | 6.2 | 6.0 | -0.44 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.4 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 87-72 | 54.7 | 5.3 | 3.9 | -0.03 |
| rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 26.1 | 75.0 | -0.12 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 42-39 | 51.9 | 14.4 | 41.7 | 0.55 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.5 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 11-4 | 73.3 | 32.2 | 47.4 | 0.51 |
| money_level | early | 1-3k bets | 38-23 | 62.3 | 6.5 | 3.0 | 0.3 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.3 | -7.7 | -0.39 |
| money_level | early | <1k bets | 272-183 | 59.8 | 1.1 | -4.9 | -0.15 |
| money_level | early | pin $1-2k | 30-17 | 63.8 | 1.8 | 0.4 | -0.01 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.7 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 39-36 | 52.0 | 0.9 | -3.3 | 0.41 |
| sharp_gap | early | 1-3k bets | 33-28 | 54.1 | 6.8 | 14.3 | -0.03 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.4 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 222-195 | 53.2 | 4.7 | 7.6 | 0.26 |
| sharp_gap | early | pin $1-2k | 21-24 | 46.7 | -6.4 | -14.8 | -0.23 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -5.9 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 40-28 | 58.8 | 11.4 | 19.7 | 0.19 |
| money_moving | early | 1-3k bets | 29-15 | 65.9 | 15.4 | 25.8 | 0.26 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.2 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 163-138 | 54.2 | 4.0 | 6.2 | 0.24 |
| money_moving | early | pin $1-2k | 12-16 | 42.9 | -11.8 | -32.6 | 0.29 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.4 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 38-14 | 73.1 | 24.0 | 47.5 | 0.5 |
| pin_value | early | 1-3k bets | 15-13 | 53.6 | 4.8 | 0.6 | -0.11 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 73-81 | 47.4 | -1.8 | -10.4 | 0.13 |
| pin_value | early | pin $1-2k | 23-38 | 37.7 | -10.3 | -29.3 | 0.22 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 66-58 | 53.2 | 3.5 | 0.7 | 0.04 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 12-19 | 38.7 | -8.5 | -19.9 | 0.19 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.0 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 552-588 | 48.4 | -2.5 | -9.8 | 0.42 |
| consensus_gap | early | pin $1-2k | 30-33 | 47.6 | -2.4 | -11.4 | 0.37 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.0 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 37-49 | 43.0 | -8.8 | -18.5 | 0.28 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-2 | 50.0 | 5.6 | -7.4 | -0.43 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.9 | -37.7 | -0.57 |
| money_level+money_moving | early | 1-3k bets | 20-7 | 74.1 | 18.3 | 25.4 | 0.44 |
| money_level+pin_value | early | 1-3k bets | 8-6 | 57.1 | 7.4 | 7.5 | 0.07 |
| money_level+sharp_gap | early | 1-3k bets | 24-16 | 60.0 | 8.2 | 10.0 | 0.23 |
| money_moving+pin_value | early | 1-3k bets | 8-5 | 61.5 | 11.8 | 15.2 | 0.0 |
| money_moving+sharp_gap | early | 1-3k bets | 18-10 | 64.3 | 16.4 | 32.2 | 0.3 |
| pin_value+sharp_gap | early | 1-3k bets | 10-6 | 62.5 | 12.5 | 17.7 | -0.12 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 8-6 | 57.1 | 8.2 | -2.7 | 0.7 |
| consensus_gap+pin_value | early | 1-3k bets | 8-5 | 61.5 | 14.4 | 14.3 | 0.23 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.3 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 9-8 | 52.9 | 5.0 | -1.0 | -0.24 |
| follow_move+rlm_quiet | early | 1-3k bets | 4-9 | 30.8 | -10.3 | -9.9 | -0.09 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -18.9 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 7-7 | 50.0 | -7.1 | -20.9 | 0.51 |
| consensus_gap+sharp_gap | early | 1-3k bets | 6-8 | 42.9 | 2.9 | 11.4 | -0.01 |
| follow_move+money_level | early | 1-3k bets | 24-12 | 66.7 | 11.0 | 6.8 | 0.39 |
| follow_move+sharp_gap | early | 1-3k bets | 18-11 | 62.1 | 13.2 | 26.2 | 0.11 |
| follow_move+rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 26.1 | 75.0 | -0.12 |
| money_level+rlm_ratio | early | 1-3k bets | 5-1 | 83.3 | 32.4 | 60.3 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 7-3 | 70.0 | 26.1 | 75.0 | -0.12 |
| follow_move+money_moving | early | 1-3k bets | 16-5 | 76.2 | 24.5 | 29.2 | 0.34 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.7 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 7-6 | 53.8 | 11.2 | 34.3 | 0.06 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.0 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 51.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.6 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.5 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.6 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | 3.3 | 57.6 | -0.24 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.1 | -6.5 | 0.65 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.0 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.6 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -30.5 | -53.8 | 0.68 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.9 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.9 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 51.9 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.0 | -38.4 | 0.9 |
| money_moving+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.0 | -38.4 | 0.9 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.1 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.1 | -100.0 | 1.7 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.5 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -24.9 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.7 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.1 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 24.6 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.0 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 39.9 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.0 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 27.9 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 27.9 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.9 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.9 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -27.9 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 88-75 | 54.0 | -0.7 | -1.0 | 1.0 |
| consensus_gap+money_level | early | <1k bets | 66-45 | 59.5 | -5.2 | -9.0 | 0.03 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 131-63 | 67.5 | 7.6 | 0.5 | 0.16 |
| follow_move+sharp_gap | early | <1k bets | 111-69 | 61.7 | 12.7 | 22.5 | 0.52 |
| money_level+sharp_gap | early | <1k bets | 152-99 | 60.6 | 4.9 | 1.1 | 0.08 |
| follow_move+money_moving | early | <1k bets | 81-58 | 58.3 | 7.5 | 18.1 | 0.54 |
| money_level+money_moving | early | <1k bets | 96-63 | 60.4 | 3.8 | 0.3 | 0.08 |
| money_moving+sharp_gap | early | <1k bets | 102-85 | 54.5 | 6.8 | 16.8 | 0.39 |
| consensus_gap+money_moving | early | <1k bets | 26-27 | 49.1 | -2.1 | -4.0 | 0.6 |
| follow_move+money_delta | early | <1k bets | 6-7 | 46.2 | 8.0 | 29.3 | 1.32 |
| money_delta+money_level | early | <1k bets | 5-5 | 50.0 | 8.8 | 45.7 | 1.46 |
| money_delta+money_moving | early | <1k bets | 12-13 | 48.0 | 10.3 | 30.0 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 11-11 | 50.0 | 13.0 | 39.0 | 1.21 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.0 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 66-82 | 44.6 | 7.7 | 19.3 | 0.42 |
| money_moving+rlm_quiet | early | <1k bets | 24-27 | 47.1 | 8.8 | 46.6 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 32-31 | 50.8 | 13.8 | 48.2 | 0.2 |
| follow_move+rlm_ratio | early | <1k bets | 42-39 | 51.9 | 14.4 | 41.7 | 0.55 |
| rlm_quiet+rlm_ratio | early | <1k bets | 28-24 | 53.8 | 17.9 | 64.8 | 0.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 42-39 | 51.9 | 14.4 | 41.7 | 0.55 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.2 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-16 | 42.9 | -6.1 | -14.4 | 0.48 |
| consensus_gap+pin_value | early | <1k bets | 28-37 | 43.1 | -4.5 | -19.4 | 0.26 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.0 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.2 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-7 | 36.4 | -13.4 | -36.5 | 0.22 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 11.0 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.4 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.9 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.0 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 1.9 | 1.8 | 0.91 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.0 | -6.5 | 1.52 |
| money_moving+rlm_ratio | early | <1k bets | 21-18 | 53.8 | 16.3 | 73.3 | 1.12 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.4 | -65.2 | 0.37 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.3 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.9 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.4 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-4 | 42.9 | 11.8 | 47.9 | 0.49 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.3 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 10-5 | 66.7 | 3.9 | 11.4 | 0.19 |
| consensus_gap+money_moving | early | pin $1-2k | 3-3 | 50.0 | -6.7 | -3.0 | 0.25 |
| consensus_gap+pin_value | early | pin $1-2k | 11-13 | 45.8 | 1.5 | -15.5 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 5-10 | 33.3 | -1.9 | -2.6 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.5 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 10-9 | 52.6 | -1.9 | 3.8 | -0.72 |
| money_level+money_moving | early | pin $1-2k | 11-10 | 52.4 | -8.0 | -19.5 | 0.21 |
| money_level+pin_value | early | pin $1-2k | 3-6 | 33.3 | -18.5 | -37.9 | 0.63 |
| money_moving+pin_value | early | pin $1-2k | 2-5 | 28.6 | -24.9 | -47.4 | 0.81 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -12.7 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -18.9 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -12.5 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -39.9 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 18-13 | 58.1 | -2.6 | -7.7 | -0.16 |
| money_moving+sharp_gap | early | pin $1-2k | 6-12 | 33.3 | -21.6 | -47.5 | 0.3 |
| pin_value+sharp_gap | early | pin $1-2k | 2-7 | 22.2 | -28.0 | -58.3 | -0.01 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -4.0 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.3 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.2 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.2 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 14-7 | 66.7 | 3.4 | 2.1 | -0.19 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.0 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 5-4 | 55.6 | -3.9 | -20.1 | -0.1 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 6-5 | 54.5 | 0.7 | -7.9 | -0.77 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.9 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -10.9 | 0.1 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.1 | -59.1 | 0.33 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.1 | -100.0 | 1.6 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.4 | -33.3 | 0.09 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -14.0 | -24.2 | 0.34 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -38.9 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.5 | -73.6 | 0.31 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.0 | -38.4 | 0.9 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.3 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.3 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 5.1 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.9 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -27.9 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -27.9 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.3 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.9 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -27.9 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.0 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -27.9 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -27.9 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.9 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 27.9 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 27.9 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 22-10 | 68.8 | 18.8 | 27.7 | 0.63 |
| money_level+sharp_gap | early | pin limit <$1k | 30-23 | 56.6 | 7.9 | 5.6 | 0.35 |
| money_moving+sharp_gap | early | pin limit <$1k | 26-9 | 74.3 | 27.4 | 56.3 | 0.36 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.2 | 23.7 | 0.39 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.1 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-8 | 65.2 | 15.3 | 23.5 | 0.13 |
| consensus_gap+follow_move | early | pin limit <$1k | 9-10 | 47.4 | -5.4 | -14.9 | 0.43 |
| consensus_gap+money_level | early | pin limit <$1k | 8-7 | 53.3 | -2.3 | -9.1 | 0.35 |
| consensus_gap+pin_value | early | pin limit <$1k | 25-29 | 46.3 | -2.6 | -13.0 | 0.3 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 20.7 | 59.1 | 0.83 |
| follow_move+money_level | early | pin limit <$1k | 20-17 | 54.1 | 3.7 | 0.5 | 0.35 |
| follow_move+pin_value | early | pin limit <$1k | 23-17 | 57.5 | 7.8 | 8.8 | -0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 20-13 | 60.6 | 14.1 | 16.7 | 0.24 |
| follow_move+rlm_ratio | early | pin limit <$1k | 11-4 | 73.3 | 32.2 | 47.4 | 0.51 |
| money_level+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 35.4 | 49.7 | 0.61 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 11-4 | 73.3 | 32.2 | 47.4 | 0.51 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.6 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 11-3 | 78.6 | 28.8 | 73.1 | 0.69 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.9 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.6 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 18-8 | 69.2 | 21.1 | 31.0 | 0.64 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.4 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.4 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 51.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.6 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-3 | 62.5 | 20.8 | 24.3 | -0.07 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 11.1 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.5 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.8 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-11 | 47.6 | -2.1 | -12.0 | 0.64 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.3 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-7 | 30.0 | -19.9 | -49.6 | 0.34 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -18.2 | -55.3 | 0.54 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 217-337 | 39.2 | -2.2 | -12.5 |  |
| rlm_quiet | close | 3k+ bets | 108-135 | 44.4 | 2.9 | -1.2 |  |
| rlm_quiet | close | <1k bets | 60-77 | 43.8 | 2.0 | 0.8 |  |
| rlm_quiet | close | pin $1-2k | 130-161 | 44.7 | 0.6 | -2.8 |  |
| rlm_quiet | close | pin $2k+ | 113-149 | 43.1 | 5.9 | 7.7 |  |
| rlm_quiet | close | pin limit <$1k | 60-50 | 54.5 | 4.9 | 5.1 |  |
| pin_move | close | 1-3k bets | 454-424 | 51.7 | 2.8 | 0.9 |  |
| pin_move | close | 3k+ bets | 206-238 | 46.4 | -3.7 | -8.8 |  |
| pin_move | close | <1k bets | 93-86 | 52.0 | 2.1 | 8.6 |  |
| pin_move | close | pin $1-2k | 353-335 | 51.3 | 1.6 | 0.7 |  |
| pin_move | close | pin $2k+ | 296-306 | 49.2 | 0.4 | -1.5 |  |
| pin_move | close | pin limit <$1k | 104-110 | 48.6 | -1.4 | -7.1 |  |
| money_delta | close | 1-3k bets | 236-292 | 44.7 | 1.1 | -7.2 |  |
| money_delta | close | 3k+ bets | 125-147 | 46.0 | 2.5 | -0.4 |  |
| money_delta | close | <1k bets | 49-70 | 41.2 | -1.7 | 8.6 |  |
| money_delta | close | pin $1-2k | 145-164 | 46.9 | 1.7 | -0.2 |  |
| money_delta | close | pin $2k+ | 119-161 | 42.5 | 2.5 | -0.0 |  |
| money_delta | close | pin limit <$1k | 57-45 | 55.9 | 6.2 | 7.3 |  |
| pin_rlm | close | 1-3k bets | 116-145 | 44.4 | 3.5 | -3.6 |  |
| pin_rlm | close | 3k+ bets | 54-75 | 41.9 | 1.2 | -3.5 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 2.2 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 87-101 | 46.3 | 2.5 | 2.9 |  |
| pin_rlm | close | pin $2k+ | 70-116 | 37.6 | 2.6 | -4.8 |  |
| pin_rlm | close | pin limit <$1k | 35-31 | 53.0 | 3.5 | 2.1 |  |
| follow_move | close | 1-3k bets | 689-695 | 49.8 | 0.6 | -5.8 |  |
| follow_move | close | 3k+ bets | 316-317 | 49.9 | -0.5 | -5.2 |  |
| follow_move | close | <1k bets | 183-161 | 53.2 | 2.9 | 0.2 |  |
| follow_move | close | pin $1-2k | 392-377 | 51.0 | 1.3 | -1.8 |  |
| follow_move | close | pin $2k+ | 371-335 | 52.5 | 2.5 | 2.0 |  |
| follow_move | close | pin limit <$1k | 136-127 | 51.7 | 1.6 | -1.4 |  |
| rlm_ratio | close | 1-3k bets | 174-215 | 44.7 | 3.1 | -2.0 |  |
| rlm_ratio | close | 3k+ bets | 67-101 | 39.9 | -1.6 | -12.5 |  |
| rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.1 | 18.1 |  |
| rlm_ratio | close | pin $1-2k | 111-112 | 49.8 | 5.7 | 8.1 |  |
| rlm_ratio | close | pin $2k+ | 67-99 | 40.4 | 4.6 | 0.8 |  |
| rlm_ratio | close | pin limit <$1k | 51-39 | 56.7 | 7.0 | 8.8 |  |
| money_level | close | 1-3k bets | 928-671 | 58.0 | 2.5 | -2.4 |  |
| money_level | close | 3k+ bets | 385-363 | 51.5 | -3.7 | -10.6 |  |
| money_level | close | <1k bets | 226-157 | 59.0 | 2.7 | -4.5 |  |
| money_level | close | pin $1-2k | 459-422 | 52.1 | -1.4 | -8.0 |  |
| money_level | close | pin $2k+ | 451-362 | 55.5 | -2.4 | -7.5 |  |
| money_level | close | pin limit <$1k | 143-155 | 48.0 | -2.3 | -9.2 |  |
| sharp_gap | close | 1-3k bets | 739-776 | 48.8 | 0.7 | -6.0 |  |
| sharp_gap | close | 3k+ bets | 311-413 | 43.0 | -4.5 | -13.4 |  |
| sharp_gap | close | <1k bets | 183-175 | 51.1 | 2.3 | 1.2 |  |
| sharp_gap | close | pin $1-2k | 395-439 | 47.4 | -0.7 | -5.0 |  |
| sharp_gap | close | pin $2k+ | 344-438 | 44.0 | -2.1 | -8.3 |  |
| sharp_gap | close | pin limit <$1k | 147-137 | 51.8 | 1.9 | -1.0 |  |
| money_moving | close | 1-3k bets | 746-774 | 49.1 | 0.9 | -5.6 |  |
| money_moving | close | 3k+ bets | 315-411 | 43.4 | -4.7 | -14.2 |  |
| money_moving | close | <1k bets | 183-173 | 51.4 | 2.6 | 2.2 |  |
| money_moving | close | pin $1-2k | 398-440 | 47.5 | -0.7 | -5.0 |  |
| money_moving | close | pin $2k+ | 354-430 | 45.2 | -1.1 | -6.6 |  |
| money_moving | close | pin limit <$1k | 148-140 | 51.4 | 1.5 | -1.7 |  |
| pin_value | close | 1-3k bets | 333-281 | 54.2 | 5.1 | 6.3 |  |
| pin_value | close | 3k+ bets | 117-151 | 43.7 | -5.8 | -16.5 |  |
| pin_value | close | <1k bets | 68-61 | 52.7 | 3.6 | 8.6 |  |
| pin_value | close | pin $1-2k | 247-235 | 51.2 | 1.9 | -0.5 |  |
| pin_value | close | pin $2k+ | 157-166 | 48.6 | 0.2 | -0.6 |  |
| pin_value | close | pin limit <$1k | 116-93 | 55.5 | 5.5 | 5.3 |  |
| consensus_gap | close | 1-3k bets | 264-202 | 56.7 | 3.3 | -2.5 |  |
| consensus_gap | close | 3k+ bets | 127-110 | 53.6 | -1.7 | -5.5 |  |
| consensus_gap | close | <1k bets | 66-56 | 54.1 | 0.6 | 0.2 |  |
| consensus_gap | close | pin $1-2k | 129-98 | 56.8 | 4.0 | 10.7 |  |
| consensus_gap | close | pin $2k+ | 164-116 | 58.6 | 1.0 | 2.6 |  |
| consensus_gap | close | pin limit <$1k | 32-30 | 51.6 | 2.3 | -1.9 |  |
| follow_move+pin_move | close | 1-3k bets | 330-321 | 50.7 | 1.9 | -1.3 |  |
| money_delta+money_moving | close | 1-3k bets | 177-238 | 42.7 | 0.5 | -9.2 |  |
| money_delta+sharp_gap | close | 1-3k bets | 178-236 | 43.0 | 0.8 | -8.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 726-759 | 48.9 | 0.8 | -5.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 182-88 | 67.4 | 6.5 | 4.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 217-337 | 39.2 | -2.2 | -12.5 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 114-137 | 45.4 | 2.7 | -1.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 76-61 | 55.5 | 4.1 | -3.0 |  |
| follow_move+money_level | close | 1-3k bets | 370-264 | 58.4 | 2.8 | -1.0 |  |
| money_level+money_moving | close | 1-3k bets | 486-387 | 55.7 | 2.8 | -1.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 479-385 | 55.4 | 2.6 | -1.8 |  |
| consensus_gap+money_moving | close | 1-3k bets | 106-97 | 52.2 | 2.1 | -4.3 |  |
| consensus_gap+pin_move | close | 1-3k bets | 67-43 | 60.9 | 10.4 | 19.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 85-72 | 54.1 | 6.2 | 7.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 107-99 | 51.9 | 2.0 | -4.6 |  |
| follow_move+money_moving | close | 1-3k bets | 364-379 | 49.0 | 1.5 | -3.0 |  |
| follow_move+pin_value | close | 1-3k bets | 120-89 | 57.4 | 7.6 | 13.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 366-382 | 48.9 | 1.5 | -3.2 |  |
| money_level+pin_move | close | 1-3k bets | 226-181 | 55.5 | 2.6 | 0.6 |  |
| money_level+pin_value | close | 1-3k bets | 171-128 | 57.2 | 6.9 | 6.8 |  |
| money_moving+pin_move | close | 1-3k bets | 246-235 | 51.1 | 3.9 | 1.6 |  |
| money_moving+pin_value | close | 1-3k bets | 150-134 | 52.8 | 4.4 | 4.7 |  |
| pin_move+pin_value | close | 1-3k bets | 147-123 | 54.4 | 4.6 | 3.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 243-240 | 50.3 | 3.2 | 0.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 152-138 | 52.4 | 3.9 | 3.8 |  |
| follow_move+money_delta | close | 1-3k bets | 127-157 | 44.7 | 1.4 | -8.2 |  |
| money_delta+pin_move | close | 1-3k bets | 86-91 | 48.6 | 5.0 | -3.9 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 67-112 | 37.4 | -3.0 | -19.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 174-215 | 44.7 | 3.1 | -2.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 122-179 | 40.5 | 0.2 | -6.6 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 172-209 | 45.1 | 3.4 | -0.9 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 100-158 | 38.8 | -0.7 | -8.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 121-183 | 39.8 | -0.7 | -8.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 174-215 | 44.7 | 3.1 | -2.0 |  |
| money_delta+money_level | close | 1-3k bets | 60-52 | 53.6 | 6.2 | 4.6 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 13-31 | 29.5 | -7.6 | -39.0 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 16-20 | 44.4 | 6.7 | -9.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 86-119 | 42.0 | 1.1 | -11.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 13-18 | 41.9 | 2.9 | -9.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 33-21 | 61.1 | 14.7 | 18.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 116-140 | 45.3 | 4.2 | -1.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 116-145 | 44.4 | 3.5 | -3.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 57-43 | 57.0 | 10.5 | 10.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 20-25 | 44.4 | 5.3 | -1.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 98-105 | 48.3 | 6.7 | 6.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 58-81 | 41.7 | 2.1 | -16.1 |  |
| pin_move+pin_rlm | close | 1-3k bets | 113-116 | 49.3 | 6.9 | 5.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 103-99 | 51.0 | 7.9 | 9.3 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 57-82 | 41.0 | 1.5 | -2.5 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 98-105 | 48.3 | 6.7 | 6.1 |  |
| money_delta+pin_value | close | 1-3k bets | 51-37 | 58.0 | 11.6 | 22.7 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 33-35 | 48.5 | 0.5 | 7.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 32-22 | 59.3 | 11.1 | 13.1 |  |
| pin_rlm+pin_value | close | 1-3k bets | 29-30 | 49.2 | 3.4 | -4.6 |  |
| money_level+money_moving | close | 3k+ bets | 179-218 | 45.1 | -7.7 | -17.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 173-217 | 44.4 | -7.8 | -18.1 |  |
| money_moving+sharp_gap | close | 3k+ bets | 303-401 | 43.0 | -4.6 | -14.0 |  |
| follow_move+money_delta | close | 3k+ bets | 49-78 | 38.6 | -4.0 | -14.6 |  |
| follow_move+money_level | close | 3k+ bets | 163-152 | 51.7 | -4.5 | -12.2 |  |
| follow_move+money_moving | close | 3k+ bets | 155-203 | 43.3 | -5.3 | -15.9 |  |
| follow_move+pin_move | close | 3k+ bets | 168-171 | 49.6 | -0.7 | -3.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 46-55 | 45.5 | 4.4 | 2.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 67-101 | 39.9 | -1.6 | -12.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 152-203 | 42.8 | -5.1 | -15.1 |  |
| money_delta+money_level | close | 3k+ bets | 26-42 | 38.2 | -7.3 | -24.1 |  |
| money_delta+money_moving | close | 3k+ bets | 95-119 | 44.4 | 1.8 | -0.7 |  |
| money_delta+pin_move | close | 3k+ bets | 35-51 | 40.7 | -4.2 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 30-36 | 45.5 | 5.3 | 12.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 33-47 | 41.2 | 0.9 | -3.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 94-117 | 44.5 | 2.1 | -0.2 |  |
| money_level+pin_move | close | 3k+ bets | 97-110 | 46.9 | -7.8 | -17.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -4.2 | -22.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-24 | 35.1 | -10.6 | -32.3 |  |
| money_moving+pin_move | close | 3k+ bets | 102-145 | 41.3 | -7.3 | -16.3 |  |
| money_moving+pin_rlm | close | 3k+ bets | 52-72 | 41.9 | 1.5 | -3.0 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 64-99 | 39.3 | -2.3 | -14.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 50-62 | 44.6 | 2.2 | 1.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 43-54 | 44.3 | 1.8 | -2.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 100-148 | 40.3 | -7.9 | -16.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 46-55 | 45.5 | 4.4 | 2.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 54-75 | 41.9 | 1.2 | -3.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 67-101 | 39.9 | -1.6 | -12.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 86-66 | 56.6 | -4.2 | -9.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 57-63 | 47.5 | -4.8 | -8.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 54-63 | 46.2 | -4.9 | -9.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 108-135 | 44.4 | 2.9 | -1.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 59-70 | 45.7 | 3.7 | 3.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 34-47 | 42.0 | 2.1 | -1.4 |  |
| money_level+pin_value | close | 3k+ bets | 51-79 | 39.2 | -11.3 | -26.3 |  |
| money_moving+pin_value | close | 3k+ bets | 54-81 | 40.0 | -9.1 | -21.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 54-82 | 39.7 | -9.5 | -22.5 |  |
| consensus_gap+follow_move | close | 3k+ bets | 55-39 | 58.5 | -0.1 | -3.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 37-39 | 48.7 | -0.3 | -3.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 60-87 | 40.8 | -0.7 | -10.2 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 62-86 | 41.9 | 0.7 | -7.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 31-41 | 43.1 | 3.7 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 49-72 | 40.5 | 0.7 | -7.5 |  |
| pin_move+pin_value | close | 3k+ bets | 58-74 | 43.9 | -5.7 | -17.0 |  |
| follow_move+pin_value | close | 3k+ bets | 43-51 | 45.7 | -4.0 | -13.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 20-13 | 60.6 | 20.0 | 40.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 42-37 | 53.2 | -2.7 | -7.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 11-12 | 47.8 | 4.0 | -6.7 |  |
| money_delta+pin_value | close | 3k+ bets | 27-32 | 45.8 | -1.9 | -7.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 14-17 | 45.2 | -3.3 | -14.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-10 | 44.4 | 1.2 | -15.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 9-7 | 56.2 | 14.0 | 10.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 15-12 | 55.6 | 7.8 | 5.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 12-12 | 50.0 | 2.7 | -4.9 |  |
| consensus_gap+money_level | close | <1k bets | 49-24 | 67.1 | 4.8 | -2.1 |  |
| consensus_gap+money_moving | close | <1k bets | 27-24 | 52.9 | -0.9 | 4.2 |  |
| consensus_gap+pin_value | close | <1k bets | 16-18 | 47.1 | -1.7 | 11.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-25 | 51.9 | -1.4 | 3.0 |  |
| follow_move+pin_move | close | <1k bets | 68-62 | 52.3 | 2.5 | 13.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 60-77 | 43.8 | 2.0 | 0.8 |  |
| money_level+money_moving | close | <1k bets | 118-86 | 57.8 | 3.8 | -3.1 |  |
| money_level+pin_value | close | <1k bets | 35-34 | 50.7 | 0.5 | -4.5 |  |
| money_level+sharp_gap | close | <1k bets | 120-88 | 57.7 | 3.5 | -3.9 |  |
| money_moving+pin_value | close | <1k bets | 32-26 | 55.2 | 6.0 | 17.0 |  |
| money_moving+sharp_gap | close | <1k bets | 178-171 | 51.0 | 2.4 | 2.2 |  |
| pin_move+rlm_quiet | close | <1k bets | 26-22 | 54.2 | 10.1 | 47.2 |  |
| pin_value+sharp_gap | close | <1k bets | 31-26 | 54.4 | 5.2 | 15.7 |  |
| follow_move+money_moving | close | <1k bets | 92-72 | 56.1 | 7.5 | 13.1 |  |
| follow_move+sharp_gap | close | <1k bets | 90-72 | 55.6 | 6.8 | 12.2 |  |
| money_level+pin_move | close | <1k bets | 49-43 | 53.3 | -0.2 | -3.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-34 | 51.4 | 10.0 | 29.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-33 | 51.5 | 9.9 | 30.5 |  |
| follow_move+money_delta | close | <1k bets | 25-38 | 39.7 | -4.0 | -0.9 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.7 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 24-13 | 64.9 | 14.9 | 23.5 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.1 | 18.1 |  |
| money_delta+money_moving | close | <1k bets | 36-57 | 38.7 | -2.6 | 12.0 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.3 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.2 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.6 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-26 | 39.5 | -1.2 | 10.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-28 | 39.1 | -2.4 | 6.9 |  |
| money_delta+sharp_gap | close | <1k bets | 36-57 | 38.7 | -2.6 | 12.0 |  |
| money_moving+pin_move | close | <1k bets | 46-45 | 50.5 | 2.7 | 17.8 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 2.2 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.1 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.4 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 28-27 | 50.9 | 0.4 | -3.6 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 5.0 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 46-45 | 50.5 | 2.7 | 17.8 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 12.9 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 14.2 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.7 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 2.2 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.4 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.6 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-31 | 50.0 | 9.3 | 30.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-44 | 48.2 | 6.1 | 18.1 |  |
| consensus_gap+follow_move | close | <1k bets | 20-7 | 74.1 | 13.2 | 15.0 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -4.0 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 95-51 | 65.1 | 7.4 | 4.9 |  |
| money_delta+money_level | close | <1k bets | 6-12 | 33.3 | -12.0 | -32.7 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.4 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.5 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.4 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.8 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.8 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 106-129 | 45.1 | 1.3 | -0.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 106-128 | 45.3 | 1.4 | -0.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 388-429 | 47.5 | -0.6 | -4.5 |  |
| consensus_gap+follow_move | close | pin $1-2k | 50-26 | 65.8 | 11.5 | 14.5 |  |
| consensus_gap+money_level | close | pin $1-2k | 83-55 | 60.1 | 3.4 | -0.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 52-47 | 52.5 | 3.2 | 16.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 49-35 | 58.3 | 6.5 | 11.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 62-60 | 50.8 | 2.1 | 5.9 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 52-47 | 52.5 | 3.2 | 17.2 |  |
| follow_move+money_level | close | pin $1-2k | 202-159 | 56.0 | 2.3 | -0.7 |  |
| follow_move+money_moving | close | pin $1-2k | 217-213 | 50.5 | 2.4 | 0.9 |  |
| follow_move+pin_move | close | pin $1-2k | 259-260 | 49.9 | 0.4 | -1.3 |  |
| follow_move+pin_value | close | pin $1-2k | 93-82 | 53.1 | 3.3 | 0.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 219-214 | 50.6 | 2.5 | 1.2 |  |
| money_level+money_moving | close | pin $1-2k | 232-241 | 49.0 | -2.2 | -9.8 |  |
| money_level+pin_move | close | pin $1-2k | 172-158 | 52.1 | -0.3 | -4.8 |  |
| money_level+pin_value | close | pin $1-2k | 129-114 | 53.1 | 2.9 | -0.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 228-240 | 48.7 | -2.4 | -10.1 |  |
| money_moving+pin_move | close | pin $1-2k | 182-186 | 49.5 | 0.9 | 0.5 |  |
| money_moving+pin_value | close | pin $1-2k | 109-104 | 51.2 | 2.2 | 2.6 |  |
| pin_move+pin_value | close | pin $1-2k | 112-105 | 51.6 | 1.6 | -2.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 183-192 | 48.8 | 0.6 | -0.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 109-103 | 51.4 | 2.4 | 3.1 |  |
| follow_move+money_delta | close | pin $1-2k | 80-96 | 45.5 | 0.3 | -6.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 130-161 | 44.7 | 0.6 | -2.8 |  |
| money_delta+pin_move | close | pin $1-2k | 66-67 | 49.6 | 4.1 | 2.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 44-66 | 40.0 | -2.9 | -13.7 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 89-103 | 46.4 | 1.2 | 3.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 78-83 | 48.4 | 4.0 | 9.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 111-112 | 49.8 | 5.7 | 8.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 87-88 | 49.7 | 4.8 | 10.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 81-79 | 50.6 | 5.3 | 13.2 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 49-63 | 43.8 | 0.5 | 6.5 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 78-83 | 48.4 | 4.0 | 9.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 87-101 | 46.3 | 2.5 | 2.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 67-80 | 45.6 | 2.8 | 6.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 82-93 | 46.9 | 3.1 | 5.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 111-112 | 49.8 | 5.7 | 8.1 |  |
| money_delta+money_level | close | pin $1-2k | 35-37 | 48.6 | 1.4 | -6.1 |  |
| money_delta+pin_rlm | close | pin $1-2k | 48-55 | 46.6 | 4.0 | -0.7 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 55-64 | 46.2 | 3.1 | -2.0 |  |
| money_level+pin_rlm | close | pin $1-2k | 20-19 | 51.3 | 5.7 | 0.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 31-24 | 56.4 | 9.9 | 9.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 85-96 | 47.0 | 2.8 | 4.6 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 109-108 | 50.2 | 5.9 | 9.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 82-93 | 46.9 | 3.3 | 5.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 9-9 | 50.0 | 8.0 | -2.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 26-34 | 43.3 | -5.4 | -16.6 |  |
| money_delta+pin_value | close | pin $1-2k | 40-30 | 57.1 | 9.4 | 22.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-8 | 66.7 | 24.9 | 100.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.8 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 24-19 | 55.8 | 7.7 | 8.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 23-18 | 56.1 | 7.6 | 7.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-6 | 57.1 | 14.6 | 18.1 |  |
| follow_move+pin_move | close | pin $2k+ | 236-219 | 51.9 | 2.8 | 3.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 111-66 | 62.7 | -2.2 | -4.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 113-149 | 43.1 | 5.9 | 7.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 83-100 | 45.4 | 7.2 | 10.1 |  |
| money_level+money_moving | close | pin $2k+ | 232-231 | 50.1 | -3.0 | -8.7 |  |
| money_level+sharp_gap | close | pin $2k+ | 226-235 | 49.0 | -3.9 | -9.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 342-427 | 44.5 | -1.6 | -7.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 52-46 | 53.1 | 5.7 | 7.7 |  |
| follow_move+money_level | close | pin $2k+ | 191-137 | 58.2 | -1.1 | -4.9 |  |
| follow_move+money_moving | close | pin $2k+ | 166-194 | 46.1 | 0.0 | -4.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 159-194 | 45.0 | -0.7 | -5.3 |  |
| money_level+pin_move | close | pin $2k+ | 144-116 | 55.4 | -1.1 | -4.1 |  |
| money_moving+pin_move | close | pin $2k+ | 148-175 | 45.8 | -0.1 | -3.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 145-178 | 44.9 | -0.9 | -5.0 |  |
| money_delta+money_level | close | pin $2k+ | 30-29 | 50.8 | 5.8 | 3.1 |  |
| money_delta+money_moving | close | pin $2k+ | 91-136 | 40.1 | 2.1 | -0.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 91-135 | 40.3 | 2.2 | -0.2 |  |
| consensus_gap+money_moving | close | pin $2k+ | 59-70 | 45.7 | -6.1 | -11.0 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 57-71 | 44.5 | -6.8 | -11.4 |  |
| money_level+pin_value | close | pin $2k+ | 62-71 | 46.6 | -4.0 | -13.2 |  |
| money_moving+pin_value | close | pin $2k+ | 71-89 | 44.4 | -3.1 | -9.1 |  |
| pin_value+sharp_gap | close | pin $2k+ | 71-93 | 43.3 | -4.5 | -11.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-19 | 34.5 | -3.9 | -28.4 |  |
| money_level+pin_rlm | close | pin $2k+ | 20-16 | 55.6 | 10.9 | 7.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 70-113 | 38.3 | 3.5 | -3.2 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 70-116 | 37.6 | 2.6 | -4.8 |  |
| follow_move+money_delta | close | pin $2k+ | 53-75 | 41.4 | 2.3 | -3.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 67-99 | 40.4 | 4.6 | 0.8 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-55 | 37.5 | 2.0 | -4.0 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 67-98 | 40.6 | 5.0 | 1.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 67-99 | 40.4 | 4.6 | 0.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 22-23 | 48.9 | 4.9 | -4.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 58-32 | 64.4 | 3.3 | 5.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 54-38 | 58.7 | 3.3 | 6.5 |  |
| follow_move+pin_value | close | pin $2k+ | 45-39 | 53.6 | 4.4 | 12.3 |  |
| pin_move+pin_value | close | pin $2k+ | 69-73 | 48.6 | -0.8 | -8.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 58-75 | 43.6 | 8.7 | 11.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 58-75 | 43.6 | 8.7 | 11.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-14 | 48.1 | 1.9 | 26.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 55-86 | 39.0 | 4.7 | 2.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 54-85 | 38.8 | 4.3 | 1.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 31-54 | 36.5 | 1.0 | -5.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 41-71 | 36.6 | 4.4 | 3.3 |  |
| money_delta+pin_move | close | pin $2k+ | 47-73 | 39.2 | -1.4 | -6.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 34-65 | 34.3 | 0.0 | -9.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 63-81 | 43.8 | 7.2 | 8.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 57-66 | 46.3 | 9.2 | 12.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 39-60 | 39.4 | 6.9 | 11.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 14-19 | 42.4 | 4.3 | 3.5 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-10 | 44.4 | 4.5 | -4.7 |  |
| money_delta+pin_value | close | pin $2k+ | 28-36 | 43.8 | -0.8 | 2.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 15.8 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-10 | 50.0 | 5.1 | -5.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-18 | 43.8 | 0.9 | -17.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 15-9 | 62.5 | 13.4 | 18.8 |  |
| consensus_gap+money_level | close | pin limit <$1k | 15-19 | 44.1 | -6.0 | -17.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 17-23 | 42.5 | -6.4 | -18.9 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 25-23 | 52.1 | 2.5 | -1.3 |  |
| follow_move+money_level | close | pin limit <$1k | 67-70 | 48.9 | -1.5 | -7.5 |  |
| follow_move+money_moving | close | pin limit <$1k | 84-78 | 51.9 | 1.9 | -0.6 |  |
| follow_move+pin_value | close | pin limit <$1k | 49-33 | 59.8 | 9.4 | 13.6 |  |
| money_level+money_moving | close | pin limit <$1k | 68-73 | 48.2 | -2.0 | -8.3 |  |
| money_level+pin_value | close | pin limit <$1k | 66-57 | 53.7 | 3.4 | 1.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 56-49 | 53.3 | 3.3 | 1.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 71-78 | 47.7 | -2.3 | -8.8 |  |
| money_level+pin_move | close | pin limit <$1k | 56-63 | 47.1 | -3.2 | -10.6 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 143-133 | 51.8 | 1.9 | -0.8 |  |
| pin_move+pin_value | close | pin limit <$1k | 52-47 | 52.5 | 2.3 | -0.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 60-50 | 54.5 | 4.9 | 5.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 64-67 | 48.9 | -1.1 | -6.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-4 | 63.6 | 15.7 | 22.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 15-15 | 50.0 | 0.7 | -4.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 4-3 | 57.1 | 10.3 | 11.0 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 6-3 | 66.7 | 19.2 | 28.8 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 5-3 | 62.5 | 15.3 | 21.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 17-24 | 41.5 | -7.5 | -20.8 |  |
| follow_move+money_delta | close | pin limit <$1k | 26-26 | 50.0 | 0.5 | -3.8 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 26-25 | 51.0 | 1.5 | -2.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 51-39 | 56.7 | 7.0 | 8.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 86-78 | 52.4 | 2.5 | 0.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 44-39 | 53.0 | 3.4 | 1.9 |  |
| money_delta+pin_move | close | pin limit <$1k | 17-23 | 42.5 | -6.8 | -18.2 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 14-17 | 45.2 | -4.0 | -12.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 19-10 | 65.5 | 16.4 | 26.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 22-22 | 50.0 | 0.6 | -3.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 44-39 | 53.0 | 3.4 | 1.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 35-31 | 53.0 | 3.5 | 2.1 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 39-26 | 60.0 | 10.5 | 15.5 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 49-38 | 56.3 | 6.7 | 8.2 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 35-31 | 53.0 | 3.5 | 2.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 27-26 | 50.9 | 1.5 | -1.7 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 26-27 | 49.1 | -0.4 | -5.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 61-66 | 48.0 | -1.9 | -8.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 15-13 | 53.6 | 4.5 | 3.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 26-25 | 51.0 | 1.5 | -2.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 35-31 | 53.0 | 3.5 | 2.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 35-23 | 60.3 | 10.9 | 16.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 39-27 | 59.1 | 9.6 | 13.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 51-39 | 56.7 | 7.0 | 8.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 21-7 | 75.0 | 25.1 | 43.2 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 18-8 | 69.2 | 19.4 | 32.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 16-8 | 66.7 | 16.8 | 27.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 57-51 | 52.8 | 2.8 | 0.4 |  |
| money_level+sharp_gap | close | pin limit <$1k | 66-72 | 47.8 | -2.4 | -9.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 11-8 | 57.9 | 8.0 | 10.9 |  |
| money_delta+money_level | close | pin limit <$1k | 4-15 | 21.1 | -28.8 | -59.4 |  |
| money_level+pin_rlm | close | pin limit <$1k | 7-9 | 43.8 | -6.1 | -16.2 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 11-13 | 45.8 | -4.1 | -12.3 |  |
| rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -24.1 | -50.0 | -0.25 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 38-53 | 41.8 | 3.9 | 18.4 | 0.56 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 6.4 | -2.2 | -0.09 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.6 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.2 | -4.5 | 0.25 |
| pin_move | early | 1-3k bets | 1-3 | 25.0 | -30.3 | -53.8 | 0.68 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.2 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 16-26 | 38.1 | -12.3 | -24.8 | 0.27 |
| pin_move | early | pin $1-2k | 7-16 | 30.4 | -22.0 | -38.0 | 0.55 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 10-17 | 37.0 | -13.0 | -29.0 | 0.41 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 5-6 | 45.5 | 10.9 | 51.5 | 2.67 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.4 | -100.0 | 0.25 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| follow_move | early | 1-3k bets | 11-4 | 73.3 | 19.7 | 20.6 | 0.68 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 10.2 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 727-645 | 53.0 | 3.1 | 0.6 | 0.1 |
| follow_move | early | pin $1-2k | 28-26 | 51.9 | 6.1 | 5.3 | -0.56 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 15.4 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 40-32 | 55.6 | 7.1 | 7.7 | 0.08 |
| rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 18-25 | 41.9 | 4.2 | 44.1 | 0.57 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 19.3 | 13.0 | 0.77 |
| money_level | early | 1-3k bets | 12-3 | 80.0 | 23.1 | 33.0 | 1.05 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.7 | -41.4 | -0.75 |
| money_level | early | <1k bets | 128-91 | 58.4 | 0.6 | -4.8 | -0.17 |
| money_level | early | pin $1-2k | 9-9 | 50.0 | -8.1 | -10.3 | -0.06 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 15-10 | 60.0 | 12.5 | 12.9 | 0.78 |
| sharp_gap | early | 1-3k bets | 8-7 | 53.3 | 4.8 | -4.6 | -0.19 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.3 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 102-94 | 52.0 | 3.4 | 11.3 | 0.16 |
| sharp_gap | early | pin $1-2k | 5-13 | 27.8 | -25.9 | -51.7 | -0.02 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.6 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 11-10 | 52.4 | 7.4 | 1.3 | 0.33 |
| money_moving | early | 1-3k bets | 7-4 | 63.6 | 9.6 | 5.4 | 0.55 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.5 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 83-66 | 55.7 | 7.1 | 21.5 | 0.44 |
| money_moving | early | pin $1-2k | 4-7 | 36.4 | -13.8 | -28.3 | 0.42 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.6 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.1 | 40.2 | 0.63 |
| pin_value | early | 1-3k bets | 2-3 | 40.0 | -10.0 | -25.7 | -0.4 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 36-42 | 46.2 | -3.9 | -12.9 | 0.13 |
| pin_value | early | pin $1-2k | 10-19 | 34.5 | -15.6 | -35.6 | 0.33 |
| pin_value | early | pin limit <$1k | 29-28 | 50.9 | 0.9 | -3.7 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 3-3 | 50.0 | 3.9 | -14.0 | 0.8 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 372-350 | 51.5 | -1.2 | -7.2 | 0.45 |
| consensus_gap | early | pin $1-2k | 18-12 | 60.0 | 5.5 | 9.5 | 0.17 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 19-15 | 55.9 | 1.6 | -3.7 | 0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -24.1 | -50.0 | -0.25 |
| money_level+money_moving | early | 1-3k bets | 7-2 | 77.8 | 20.5 | 28.9 | 0.76 |
| money_level+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 19.0 | 30.1 | 0.61 |
| money_moving+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 9.6 | 7.2 | 0.38 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 0.9 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 2-1 | 66.7 | 17.2 | 23.9 | 0.0 |
| follow_move+sharp_gap | early | 1-3k bets | 6-2 | 75.0 | 23.0 | 31.1 | 0.5 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.7 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -30.3 | -53.8 | 0.68 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | -0.1 | -7.1 | 0.25 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 1-2 | 33.3 | -8.9 | -38.4 | -0.23 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 24.3 | 23.9 | -0.9 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 32.1 | 41.8 | 1.31 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 43.5 | 72.0 | 1.83 |
| consensus_gap+money_level | early | 1-3k bets | 3-0 | 100.0 | 43.5 | 72.0 | 1.83 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.0 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 2-0 | 100.0 | 50.9 | 85.9 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 4-0 | 100.0 | 39.9 | 45.7 | 1.02 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.7 | -38.4 | 0.9 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.9 | 0.33 |
| money_moving+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.7 | -38.4 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -7.7 | 0.5 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.2 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.2 | -100.0 | 1.7 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -4.9 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.2 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.1 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.3 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.8 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 11.6 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.8 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 53-28 | 65.4 | 7.0 | -0.4 | 0.35 |
| follow_move+sharp_gap | early | <1k bets | 46-40 | 53.5 | 6.2 | 23.7 | 0.57 |
| money_level+sharp_gap | early | <1k bets | 71-51 | 58.2 | 3.5 | 0.3 | -0.03 |
| follow_move+money_moving | early | <1k bets | 39-33 | 54.2 | 6.2 | 28.6 | 0.73 |
| money_level+money_moving | early | <1k bets | 45-27 | 62.5 | 8.4 | 10.3 | 0.44 |
| consensus_gap+money_level | early | <1k bets | 38-24 | 61.3 | -2.8 | -7.5 | -0.25 |
| follow_move+rlm_quiet | early | <1k bets | 38-53 | 41.8 | 3.9 | 18.4 | 0.56 |
| follow_move+rlm_ratio | early | <1k bets | 18-25 | 41.9 | 4.2 | 44.1 | 0.57 |
| rlm_quiet+rlm_ratio | early | <1k bets | 13-16 | 44.8 | 8.8 | 77.3 | 0.19 |
| rlm_quiet+sharp_gap | early | <1k bets | 15-20 | 42.9 | 5.0 | 57.9 | 0.42 |
| rlm_ratio+sharp_gap | early | <1k bets | 18-25 | 41.9 | 4.2 | 44.1 | 0.57 |
| consensus_gap+follow_move | early | <1k bets | 62-41 | 60.2 | 4.1 | 10.5 | 1.08 |
| money_moving+rlm_quiet | early | <1k bets | 15-18 | 45.5 | 5.8 | 60.0 | 0.7 |
| money_moving+rlm_ratio | early | <1k bets | 12-12 | 50.0 | 14.1 | 95.2 | 1.63 |
| money_moving+sharp_gap | early | <1k bets | 54-43 | 55.7 | 9.6 | 37.0 | 0.56 |
| consensus_gap+money_moving | early | <1k bets | 16-8 | 66.7 | 12.3 | 44.7 | 1.01 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.3 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 5-9 | 35.7 | -5.3 | -24.5 | 1.36 |
| follow_move+pin_move | early | <1k bets | 7-13 | 35.0 | -12.8 | -24.6 | 0.5 |
| follow_move+money_delta | early | <1k bets | 3-3 | 50.0 | 14.2 | 42.6 | 2.47 |
| money_delta+money_level | early | <1k bets | 2-3 | 40.0 | 2.8 | 62.2 | 1.56 |
| money_delta+money_moving | early | <1k bets | 5-6 | 45.5 | 10.9 | 51.5 | 2.67 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.2 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 5-6 | 45.5 | 10.9 | 51.5 | 2.67 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.1 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 15-14 | 51.7 | 3.0 | -3.1 | 0.09 |
| money_level+pin_move | early | <1k bets | 2-5 | 28.6 | -18.2 | -45.0 | 0.29 |
| money_level+pin_value | early | <1k bets | 4-3 | 57.1 | 4.0 | 9.1 | 0.96 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -14.0 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 12.9 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.7 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.4 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 0-6 | 0.0 | -39.5 | -100.0 | 0.58 |
| money_delta+rlm_quiet | early | <1k bets | 2-2 | 50.0 | 21.2 | 66.3 | 2.95 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.6 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-2 | 33.3 | -16.6 | -34.9 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.8 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.8 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.2 | -59.1 | 0.33 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 6.4 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -15.1 | -25.8 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.3 | -53.8 | 0.68 |
| money_level+sharp_gap | early | pin $1-2k | 5-9 | 35.7 | -21.9 | -37.9 | -0.06 |
| money_moving+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.8 | -53.8 | 0.93 |
| money_moving+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -27.9 | -50.2 | 0.57 |
| pin_value+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -37.2 | -69.2 | 0.62 |
| consensus_gap+pin_value | early | pin $1-2k | 6-3 | 66.7 | 18.2 | 23.2 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 3-3 | 50.0 | -10.0 | -9.2 | -0.48 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -36.6 | -69.2 | -0.47 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.2 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -71.2 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.5 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.5 | -33.3 | 0.09 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.7 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 23.1 | 47.4 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 21.9 | 38.8 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-1 | 66.7 | 17.3 | 32.9 | -0.77 |
| follow_move+money_moving | early | pin $1-2k | 1-2 | 33.3 | -16.0 | -38.4 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -13.9 | -24.2 | 0.34 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-1 | 75.0 | 15.4 | 33.7 | 0.23 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.7 | -73.6 | 0.31 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.7 | -38.4 | 0.9 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.2 | -100.0 | 1.7 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.6 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 23.7 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 23.7 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.6 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.8 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.6 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.8 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 5-8 | 38.5 | -9.9 | -26.2 | 0.77 |
| follow_move+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 14.3 | 22.8 | -0.64 |
| consensus_gap+money_level | early | pin limit <$1k | 5-0 | 100.0 | 45.7 | 76.6 | 0.24 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.5 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 11-11 | 50.0 | 1.2 | -5.7 | 0.11 |
| follow_move+money_moving | early | pin limit <$1k | 9-5 | 64.3 | 17.3 | 20.4 | 0.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.2 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 7-6 | 53.8 | 10.4 | 5.2 | 0.72 |
| money_level+pin_move | early | pin limit <$1k | 1-5 | 16.7 | -29.9 | -68.2 | 0.5 |
| money_level+pin_value | early | pin limit <$1k | 6-2 | 75.0 | 24.9 | 42.2 | 0.5 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 22.0 | 29.9 | 0.37 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.3 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 3-1 | 75.0 | 19.7 | 25.3 | 0.05 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 44.8 | 75.1 | 1.05 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 9-6 | 60.0 | 14.2 | 12.1 | 0.91 |
| follow_move+rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 19.3 | 13.0 | 0.77 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 9-3 | 75.0 | 28.5 | 40.2 | 0.88 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 19.3 | 13.0 | 0.77 |
| money_level+sharp_gap | early | pin limit <$1k | 10-7 | 58.8 | 13.8 | 13.9 | 0.79 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.1 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 15.9 | 3.2 | 0.35 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-2 | 60.0 | 9.9 | 13.0 | 0.6 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 19.3 | 13.0 | 0.77 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-4 | 0.0 | -44.8 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-2 | 33.3 | -16.6 | -34.9 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -28.8 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.8 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 0.0 |
