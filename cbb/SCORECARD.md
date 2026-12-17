# CBB scorecard

Generated 2026-12-17 22:32 UTC. 1720 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1021 on or after it (forward).**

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
sample ran **47.9% favourites** (n=1717) and **49.9% overs** (n=1720) and **72.3% moneyline favourites** (n=1533).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1021 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-57 | 41.8 | 38.7 | 3.2 | +15.53 | 15.8 | 0.53 | 42.9 | DROP: below break-even |
| pin_move | both | 19-33 | 36.5 | 51.4 | -14.9 | -14.67 | -28.2 | 0.5 | 48.1 | DROP: below break-even |
| money_delta | both | 6-7 | 46.2 | 34.9 | 11.3 | +5.67 | 43.6 | 2.05 | 84.6 | keep collecting (13/30) |
| pin_rlm | both | 1-6 | 14.3 | 43.5 | -29.2 | -5.0 | -71.4 | -0.0 | 42.9 | keep collecting (7/30) |
| follow_move | both | 877-790 | 52.6 | 49.7 | 2.9 | -10.37 | -0.6 | 0.09 | 39.4 | no edge shown yet |
| rlm_ratio | both | 20-26 | 43.5 | 38.3 | 5.2 | +19.84 | 43.1 | 0.55 | 54.3 | no edge shown yet |
| money_level | both | 144-98 | 59.5 | 57.7 | 1.8 | -6.16 | -2.5 | -0.12 | 40.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 112-106 | 51.4 | 48.4 | 3.0 | +18.37 | 8.4 | 0.14 | 43.6 | no edge shown yet |
| money_moving | both | 95-71 | 57.2 | 49.0 | 8.3 | +35.95 | 21.7 | 0.38 | 47.6 | no edge shown yet |
| pin_value | both | 39-47 | 45.3 | 49.9 | -4.6 | -12.44 | -14.5 | 0.11 | 38.4 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 440-411 | 51.7 | 52.9 | -1.2 | -63.08 | -7.4 | 0.45 | 45.8 | no edge shown yet |
| follow_move+money_level | both | 64-31 | 67.4 | 58.3 | 9.1 | +3.33 | 3.5 | 0.41 | 47.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 53-44 | 54.6 | 47.7 | 6.9 | +21.87 | 22.5 | 0.56 | 47.4 | no edge shown yet |
| money_level+sharp_gap | both | 81-58 | 58.3 | 54.3 | 3.9 | +1.54 | 1.1 | 0.01 | 42.4 | no edge shown yet |
| follow_move+money_moving | both | 45-33 | 57.7 | 48.9 | 8.8 | +23.9 | 30.6 | 0.68 | 48.7 | no edge shown yet |
| money_level+money_moving | both | 55-30 | 64.7 | 54.3 | 10.4 | +11.41 | 13.4 | 0.36 | 48.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 41-24 | 63.1 | 63.9 | -0.8 | -2.49 | -3.8 | -0.15 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 41-57 | 41.8 | 38.7 | 3.2 | +15.53 | 15.8 | 0.53 | 42.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 20-26 | 43.5 | 38.3 | 5.2 | +19.84 | 43.1 | 0.55 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-16 | 44.8 | 35.9 | 9.0 | +22.41 | 77.3 | 0.19 | 44.8 | keep collecting (29/30) |
| rlm_quiet+sharp_gap | both | 15-21 | 41.7 | 38.0 | 3.7 | +19.27 | 53.5 | 0.41 | 41.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 20-26 | 43.5 | 38.3 | 5.2 | +19.84 | 43.1 | 0.55 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 70-42 | 62.5 | 56.6 | 5.9 | +14.47 | 12.9 | 1.03 | 55.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 15-18 | 45.5 | 39.5 | 5.9 | +19.8 | 60.0 | 0.7 | 45.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 13-12 | 52.0 | 36.2 | 15.8 | +23.85 | 95.4 | 1.56 | 68.0 | keep collecting (25/30) |
| money_moving+sharp_gap | both | 61-47 | 56.5 | 46.4 | 10.1 | +37.33 | 34.6 | 0.49 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | both | 17-10 | 63.0 | 53.1 | 9.9 | +9.58 | 35.5 | 0.87 | 55.6 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 26-23 | 53.1 | 54.4 | -1.3 | +1.57 | 3.2 | -0.06 | 36.7 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 42.4 | -1.2 | -2.56 | -15.1 | 1.18 | 70.6 | keep collecting (17/30) |
| follow_move+pin_move | both | 10-16 | 38.5 | 48.9 | -10.4 | -5.19 | -20.0 | 0.5 | 42.3 | keep collecting (26/30) |
| follow_move+money_delta | both | 4-3 | 57.1 | 37.3 | 19.8 | +3.56 | 50.8 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+money_level | both | 3-3 | 50.0 | 38.8 | 11.2 | +4.11 | 68.5 | 1.3 | 83.3 | keep collecting (6/30) |
| money_delta+money_moving | both | 6-7 | 46.2 | 34.9 | 11.3 | +5.67 | 43.6 | 2.05 | 84.6 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-3 | 57.1 | 37.3 | 19.8 | +3.56 | 50.8 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+sharp_gap | both | 6-7 | 46.2 | 34.9 | 11.3 | +5.67 | 43.6 | 2.05 | 84.6 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 10-9 | 52.6 | 49.9 | 2.7 | +0.03 | 0.2 | -0.47 | 15.8 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-3 | 66.7 | 56.9 | 9.7 | +2.09 | 23.3 | -0.02 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.6 | 6.3 | +0.82 | 2.7 | 0.08 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-8 | 33.3 | 49.7 | -16.3 | -4.3 | -35.8 | 0.39 | 33.3 | keep collecting (12/30) |
| money_level+pin_value | both | 7-5 | 58.3 | 51.9 | 6.5 | +1.22 | 10.2 | 0.56 | 41.7 | keep collecting (12/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.5 | -17.2 | -8.78 | -36.6 | 0.34 | 41.7 | keep collecting (24/30) |
| money_moving+pin_value | both | 6-3 | 66.7 | 52.6 | 14.1 | +2.4 | 26.6 | 0.63 | 66.7 | keep collecting (9/30) |
| pin_value+sharp_gap | both | 4-7 | 36.4 | 52.2 | -15.9 | -3.5 | -31.9 | 0.61 | 45.5 | keep collecting (11/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 39.2 | 10.8 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 42.8 | 57.2 | +10.98 | 366.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 44.0 | -19.0 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 54.8 | -29.8 | -2.0 | -50.0 | 0.8 | 50.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 44.0 | -19.0 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-6 | 14.3 | 43.5 | -29.2 | -5.0 | -71.4 | -0.0 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 46.3 | -29.6 | -8.15 | -67.9 | 0.52 | 41.7 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.7 | 34.3 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 52.7 | -9.9 | -1.2 | -17.2 | 0.81 | 71.4 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.0 | -60.0 | 0.24 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 34.9 | -1.5 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.0 | 12.0 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 49.2 | -15.9 | -1.0 | -33.3 | -0.33 | 33.3 | keep collecting (3/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 23-40 | 36.5 | 32.6 | 3.9 | +15.94 | 25.3 | 0.58 | 41.3 | DROP: below break-even |
| rlm_quiet | spread | 2-1 | 66.7 | 47.6 | 19.1 | +0.91 | 30.3 | -0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 16-16 | 50.0 | 49.9 | 0.1 | -1.32 | -4.1 | 0.5 | 46.9 | no edge shown yet |
| pin_move | moneyline | 4-8 | 33.3 | 57.2 | -23.8 | -3.38 | -28.2 | 1.15 | 66.7 | keep collecting (12/30) |
| pin_move | spread | 5-10 | 33.3 | 49.2 | -15.9 | -5.47 | -36.5 | 0.27 | 33.3 | keep collecting (15/30) |
| pin_move | total | 10-15 | 40.0 | 50.0 | -10.0 | -5.82 | -23.3 | 0.32 | 48.0 | keep collecting (25/30) |
| money_delta | moneyline | 3-6 | 33.3 | 28.5 | 4.9 | +3.85 | 42.8 | 1.74 | 88.9 | keep collecting (9/30) |
| money_delta | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | total | 2-1 | 66.7 | 49.9 | 16.8 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-6 | 0.0 | 42.8 | -42.8 | -6.0 | -100.0 | -0.0 | 50.0 | keep collecting (6/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 327-277 | 54.1 | 48.9 | 5.2 | -5.17 | -0.9 | -0.01 | 40.6 | no edge shown yet |
| follow_move | spread | 245-221 | 52.6 | 50.3 | 2.2 | +8.08 | 1.7 | 0.03 | 32.4 | no edge shown yet |
| follow_move | total | 305-292 | 51.1 | 50.0 | 1.1 | -13.28 | -2.2 | 0.25 | 43.7 | no edge shown yet |
| rlm_ratio | moneyline | 10-19 | 34.5 | 31.4 | 3.0 | +17.66 | 60.9 | 0.19 | 44.8 | keep collecting (29/30) |
| rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 9-6 | 60.0 | 49.9 | 10.1 | +2.19 | 14.6 | 1.0 | 73.3 | keep collecting (15/30) |
| money_level | moneyline | 83-49 | 62.9 | 64.0 | -1.1 | -12.63 | -9.6 | -0.18 | 40.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 5-6 | 45.5 | 49.3 | -3.9 | -1.39 | -12.7 | 0.82 | 54.5 | keep collecting (11/30) |
| money_level | total | 56-43 | 56.6 | 50.1 | 6.5 | +7.86 | 7.9 | -0.14 | 38.4 | no edge shown yet |
| sharp_gap | moneyline | 57-61 | 48.3 | 47.1 | 1.2 | +13.31 | 11.3 | -0.1 | 42.4 | no edge shown yet |
| sharp_gap | spread | 4-7 | 36.4 | 49.8 | -13.4 | -3.33 | -30.3 | 1.0 | 63.6 | keep collecting (11/30) |
| sharp_gap | total | 51-38 | 57.3 | 50.0 | 7.3 | +8.39 | 9.4 | 0.36 | 42.7 | no edge shown yet |
| money_moving | moneyline | 47-39 | 54.7 | 48.0 | 6.7 | +24.03 | 27.9 | 0.36 | 51.2 | no edge shown yet |
| money_moving | spread | 3-5 | 37.5 | 50.0 | -12.5 | -2.24 | -28.0 | 0.88 | 50.0 | keep collecting (8/30) |
| money_moving | total | 45-27 | 62.5 | 50.0 | 12.5 | +14.17 | 19.7 | 0.35 | 43.1 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-23 | 42.5 | 49.3 | -6.8 | -8.33 | -20.8 | 0.25 | 37.5 | no edge shown yet |
| pin_value | total | 22-21 | 51.2 | 50.1 | 1.1 | -1.1 | -2.6 | -0.21 | 34.9 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 212-206 | 50.7 | 56.2 | -5.5 | -59.34 | -14.2 | 0.45 | 47.4 | no edge shown yet |
| consensus_gap | spread | 98-75 | 56.6 | 49.1 | 7.5 | +9.21 | 5.3 | 0.28 | 39.3 | no edge shown yet |
| consensus_gap | total | 130-130 | 50.0 | 50.0 | -0.0 | -12.95 | -5.0 | 0.54 | 47.7 | no edge shown yet |
| consensus_gap+money_level | moneyline | 33-19 | 63.5 | 67.4 | -3.9 | -4.58 | -8.8 | -0.13 | 40.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 23-40 | 36.5 | 32.6 | 3.9 | +15.94 | 25.3 | 0.58 | 41.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-19 | 34.5 | 31.4 | 3.0 | +17.66 | 60.9 | 0.19 | 44.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 24-22 | 52.2 | 45.3 | 6.9 | +17.37 | 37.8 | 0.27 | 39.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-13 | 38.1 | 30.5 | 7.6 | +20.86 | 99.3 | 0.02 | 38.1 | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 8-14 | 36.4 | 30.4 | 5.9 | +19.86 | 90.3 | 0.26 | 40.9 | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 10-19 | 34.5 | 31.4 | 3.0 | +17.66 | 60.9 | 0.19 | 44.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 44-23 | 65.7 | 61.2 | 4.4 | +10.16 | 15.2 | 0.89 | 50.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 11-7 | 61.1 | 54.8 | 6.3 | +7.18 | 39.9 | 0.97 | 55.6 | keep collecting (18/30) |
| consensus_gap+sharp_gap | moneyline | 18-16 | 52.9 | 56.3 | -3.4 | +1.48 | 4.3 | -0.12 | 41.2 | no edge shown yet |
| money_level+money_moving | moneyline | 28-15 | 65.1 | 58.5 | 6.6 | +1.83 | 4.3 | 0.46 | 51.2 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 42-30 | 58.3 | 58.4 | -0.0 | -5.89 | -8.2 | -0.24 | 38.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 28-28 | 50.0 | 43.1 | 6.9 | +26.26 | 46.9 | 0.54 | 55.4 | no edge shown yet |
| follow_move+money_level | moneyline | 37-14 | 72.5 | 65.6 | 6.9 | -4.3 | -8.4 | 0.22 | 41.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 25-19 | 56.8 | 48.0 | 8.8 | +19.61 | 44.6 | 0.54 | 45.5 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-14 | 36.4 | 34.3 | 2.0 | +17.35 | 78.9 | 0.91 | 50.0 | keep collecting (22/30) |
| money_moving+rlm_ratio | moneyline | 8-10 | 44.4 | 30.9 | 13.6 | +21.21 | 117.8 | 1.56 | 66.7 | keep collecting (18/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 42.8 | -42.8 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 2-6 | 25.0 | 33.9 | -8.9 | -3.2 | -40.0 | 0.63 | 62.5 | keep collecting (8/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 42.8 | -42.8 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 0-6 | 0.0 | 42.8 | -42.8 | -6.0 | -100.0 | -0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-6 | 33.3 | 28.5 | 4.9 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 3-6 | 33.3 | 28.5 | 4.9 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.5 | 4.9 | +3.2 | 106.7 | 1.6 | 100.0 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-1 | 80.0 | 45.7 | 34.3 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 2-3 | 40.0 | 45.7 | -5.7 | +0.43 | 8.7 | 0.58 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.85 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.2 | -39.2 | -4.0 | -100.0 | 0.3 | 50.0 | keep collecting (4/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-4 | 0.0 | 39.2 | -39.2 | -4.0 | -100.0 | 0.3 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 71.5 | -4.9 | +0.55 | 18.4 | 0.93 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 28.5 | 71.5 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-2 | 66.7 | 48.4 | 18.3 | +1.7 | 28.3 | 1.17 | 50.0 | keep collecting (6/30) |
| follow_move+money_moving | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.85 | 28.2 | 1.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 3-2 | 60.0 | 48.6 | 11.4 | +0.76 | 15.1 | 1.6 | 60.0 | keep collecting (5/30) |
| money_level+money_moving | spread | 3-4 | 42.9 | 49.7 | -6.8 | -1.24 | -17.8 | 0.86 | 42.9 | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 4-6 | 40.0 | 49.5 | -9.5 | -2.33 | -23.4 | 1.0 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 3-5 | 37.5 | 50.0 | -12.5 | -2.24 | -28.0 | 0.88 | 50.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 49.5 | -9.5 | -1.24 | -24.9 | -0.4 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 48.8 | -23.8 | -4.32 | -54.0 | 0.5 | 37.5 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 9-5 | 64.3 | 48.3 | 16.0 | +2.58 | 18.5 | 0.21 | 28.6 | keep collecting (14/30) |
| follow_move+pin_move | spread | 3-4 | 42.9 | 49.0 | -6.1 | -1.21 | -17.3 | 0.0 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.68 | 22.7 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-4 | 42.9 | 49.0 | -6.1 | -1.41 | -20.2 | 1.29 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.8 | 26.2 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 47.6 | 19.1 | +0.91 | 30.3 | -0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.15 | -7.7 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+money_level | total | 23-15 | 60.5 | 50.1 | 10.4 | +5.94 | 15.6 | 0.55 | 55.3 | no edge shown yet |
| follow_move+sharp_gap | total | 26-20 | 56.5 | 50.0 | 6.5 | +3.75 | 8.1 | 0.74 | 54.3 | no edge shown yet |
| money_level+sharp_gap | total | 35-22 | 61.4 | 50.1 | 11.3 | +9.76 | 17.1 | 0.14 | 43.9 | no edge shown yet |
| follow_move+money_moving | total | 18-13 | 58.1 | 50.0 | 8.1 | +3.45 | 11.1 | 0.77 | 54.8 | no edge shown yet |
| money_level+money_moving | total | 24-11 | 68.6 | 50.1 | 18.5 | +10.82 | 30.9 | 0.14 | 45.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | total | 16-16 | 50.0 | 49.9 | 0.1 | -1.32 | -4.1 | 0.5 | 46.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-6 | 60.0 | 49.9 | 10.1 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.9 | 12.6 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 49.9 | 0.1 | -0.59 | -4.2 | 0.64 | 42.9 | keep collecting (14/30) |
| rlm_ratio+sharp_gap | total | 9-6 | 60.0 | 49.9 | 10.1 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-4 | 63.6 | 49.9 | 13.8 | +2.45 | 22.3 | 0.27 | 36.4 | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.9 | 30.1 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 30-14 | 68.2 | 50.0 | 18.2 | +13.32 | 30.3 | 0.36 | 43.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-9 | 35.7 | 50.0 | -14.3 | -4.41 | -31.5 | 0.71 | 50.0 | keep collecting (14/30) |
| consensus_gap+follow_move | total | 23-15 | 60.5 | 50.0 | 10.6 | +5.72 | 15.1 | 1.24 | 63.2 | no edge shown yet |
| consensus_gap+money_level | total | 7-5 | 58.3 | 50.1 | 8.2 | +1.25 | 10.4 | -0.25 | 16.7 | keep collecting (12/30) |
| consensus_gap+sharp_gap | total | 7-7 | 50.0 | 50.0 | -0.0 | -0.75 | -5.4 | 0.07 | 28.6 | keep collecting (14/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.9 | 16.8 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.9 | 16.8 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 49.9 | 7.2 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 8-6 | 57.1 | 50.0 | 7.1 | +1.28 | 9.1 | -0.5 | 21.4 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 8-8 | 50.0 | 50.1 | -0.1 | -0.76 | -4.8 | -0.31 | 31.2 | keep collecting (16/30) |
| money_level+pin_move | total | 1-5 | 16.7 | 50.1 | -33.5 | -4.09 | -68.2 | 0.5 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 6-3 | 66.7 | 50.1 | 16.6 | +2.38 | 26.4 | 0.44 | 33.3 | keep collecting (9/30) |
| pin_move+pin_value | total | 6-9 | 40.0 | 50.0 | -10.0 | -3.46 | -23.1 | 0.13 | 40.0 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-3 | 62.5 | 49.9 | 12.6 | +1.55 | 19.4 | 0.75 | 62.5 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.9 | 50.1 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 50.1 | -7.2 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 50.1 | -50.1 | -5.0 | -100.0 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | total | 1-2 | 33.3 | 50.0 | -16.6 | -1.05 | -34.9 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 399-559 | 41.6 | 41.3 | 0.3 | -55.56 | -5.8 |  |  | DROP: below break-even |
| pin_move | both | 793-777 | 50.5 | 49.4 | 1.1 | -9.39 | -0.6 |  |  | no edge shown yet |
| money_delta | both | 429-525 | 45.0 | 43.5 | 1.5 | -23.16 | -2.4 |  |  | DROP: below break-even |
| pin_rlm | both | 201-256 | 44.0 | 40.9 | 3.1 | -1.31 | -0.3 |  |  | DROP: below break-even |
| follow_move | both | 1235-1209 | 50.5 | 49.7 | 0.8 | -99.8 | -4.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 293-370 | 44.2 | 41.7 | 2.5 | -12.68 | -1.9 |  |  | DROP: below break-even |
| money_level | both | 1597-1239 | 56.3 | 55.6 | 0.7 | -146.19 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1284-1415 | 47.6 | 48.0 | -0.5 | -193.16 | -7.2 |  |  | DROP: below break-even |
| money_moving | both | 1295-1409 | 47.9 | 48.3 | -0.4 | -189.5 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 547-510 | 51.8 | 49.2 | 2.6 | +14.8 | 1.4 |  |  | no edge shown yet |
| consensus_gap | both | 465-376 | 55.3 | 53.8 | 1.5 | -27.89 | -3.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 596-573 | 51.0 | 49.4 | 1.6 | +7.08 | 0.6 |  |  | no edge shown yet |
| money_delta+money_moving | both | 324-430 | 43.0 | 42.1 | 0.8 | -25.5 | -3.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 324-426 | 43.2 | 42.1 | 1.1 | -21.46 | -2.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1258-1382 | 47.7 | 48.1 | -0.4 | -183.82 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 323-180 | 64.2 | 61.1 | 3.1 | -3.59 | -0.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 399-559 | 41.6 | 41.3 | 0.3 | -55.56 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 209-232 | 47.4 | 42.7 | 4.7 | +32.67 | 7.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 152-108 | 58.5 | 55.1 | 3.4 | -3.45 | -1.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 655-486 | 57.4 | 56.1 | 1.3 | -39.65 | -3.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 821-725 | 53.1 | 53.1 | 0.0 | -99.3 | -6.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 810-724 | 52.8 | 52.9 | -0.1 | -102.04 | -6.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 195-184 | 51.5 | 51.5 | -0.0 | -14.75 | -3.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 119-88 | 57.5 | 53.2 | 4.3 | +14.91 | 7.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 142-130 | 52.2 | 48.3 | 3.9 | +15.83 | 5.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 193-187 | 50.8 | 50.9 | -0.1 | -16.85 | -4.4 |  |  | no edge shown yet |
| follow_move+money_moving | both | 634-676 | 48.4 | 48.0 | 0.4 | -60.44 | -4.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 198-158 | 55.6 | 49.8 | 5.8 | +28.35 | 8.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 631-679 | 48.2 | 47.8 | 0.4 | -60.88 | -4.6 |  |  | DROP: below break-even |
| money_level+pin_move | both | 394-353 | 52.7 | 53.5 | -0.8 | -38.29 | -5.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 268-252 | 51.5 | 50.3 | 1.3 | -18.37 | -3.5 |  |  | no edge shown yet |
| money_moving+pin_move | both | 416-444 | 48.4 | 47.8 | 0.6 | -15.72 | -1.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 247-250 | 49.7 | 48.7 | 1.0 | -5.62 | -1.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 248-233 | 51.6 | 49.9 | 1.7 | -11.88 | -2.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 411-452 | 47.6 | 47.6 | 0.0 | -25.06 | -2.9 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 248-255 | 49.3 | 48.8 | 0.5 | -9.79 | -1.9 |  |  | no edge shown yet |
| follow_move+money_delta | both | 213-281 | 43.1 | 43.3 | -0.2 | -39.21 | -7.9 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 142-167 | 46.0 | 44.2 | 1.8 | -4.5 | -1.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 123-187 | 39.7 | 40.2 | -0.6 | -29.06 | -9.4 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 293-370 | 44.2 | 41.7 | 2.5 | -12.68 | -1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 224-304 | 42.4 | 40.7 | 1.7 | -12.47 | -2.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 288-362 | 44.3 | 41.7 | 2.6 | -10.43 | -1.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 186-265 | 41.2 | 39.6 | 1.6 | -8.83 | -2.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 224-306 | 42.3 | 40.7 | 1.6 | -13.99 | -2.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 293-370 | 44.2 | 41.7 | 2.5 | -12.68 | -1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 103-114 | 47.5 | 46.8 | 0.7 | -14.27 | -6.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 26-47 | 35.6 | 39.0 | -3.4 | -20.93 | -28.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 27-28 | 49.1 | 39.2 | 9.9 | -0.75 | -1.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 143-201 | 41.6 | 40.9 | 0.6 | -24.25 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 22-28 | 44.0 | 40.6 | 3.4 | -4.93 | -9.9 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 50-47 | 51.5 | 46.0 | 5.5 | -0.09 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 199-248 | 44.5 | 40.9 | 3.6 | +4.44 | 1.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 201-256 | 44.0 | 40.9 | 3.1 | -1.31 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 83-83 | 50.0 | 46.3 | 3.7 | -4.97 | -3.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 47-43 | 52.2 | 39.8 | 12.4 | +25.57 | 28.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 168-188 | 47.2 | 41.4 | 5.8 | +29.15 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 100-141 | 41.5 | 39.9 | 1.6 | -13.93 | -5.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 194-206 | 48.5 | 42.6 | 5.9 | +35.24 | 8.8 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 172-177 | 49.3 | 42.9 | 6.3 | +36.72 | 10.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 108-138 | 43.9 | 39.4 | 4.5 | +22.31 | 9.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 168-188 | 47.2 | 41.4 | 5.8 | +29.15 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 94-74 | 56.0 | 47.0 | 9.0 | +32.26 | 19.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 59-56 | 51.3 | 48.5 | 2.8 | +7.59 | 6.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 50-36 | 58.1 | 48.1 | 10.1 | +9.42 | 11.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 50-46 | 52.1 | 46.7 | 5.4 | +0.18 | 0.2 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 118-289 | 29.0 | 29.2 | -0.2 | -45.46 | -11.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 88-82 | 51.8 | 51.2 | 0.6 | -0.28 | -0.2 |  |  | no edge shown yet |
| rlm_quiet | total | 193-188 | 50.7 | 49.9 | 0.8 | -9.82 | -2.6 |  |  | no edge shown yet |
| pin_move | moneyline | 201-199 | 50.2 | 47.3 | 2.9 | +29.09 | 7.3 |  |  | no edge shown yet |
| pin_move | spread | 294-279 | 51.3 | 50.3 | 1.0 | -10.75 | -1.9 |  |  | no edge shown yet |
| pin_move | total | 298-299 | 49.9 | 50.0 | -0.1 | -27.73 | -4.6 |  |  | no edge shown yet |
| money_delta | moneyline | 100-222 | 31.1 | 30.2 | 0.8 | -20.56 | -6.4 |  |  | DROP: below break-even |
| money_delta | spread | 134-139 | 49.1 | 50.6 | -1.5 | -17.54 | -6.4 |  |  | no edge shown yet |
| money_delta | total | 195-164 | 54.3 | 49.9 | 4.4 | +14.94 | 4.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 59-147 | 28.6 | 29.7 | -1.1 | -22.45 | -10.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 41-26 | 61.2 | 50.5 | 10.7 | +11.15 | 16.6 |  |  | no edge shown yet |
| pin_rlm | total | 101-83 | 54.9 | 49.9 | 5.0 | +9.99 | 5.4 |  |  | no edge shown yet |
| follow_move | moneyline | 424-438 | 49.2 | 48.9 | 0.3 | -71.28 | -8.3 |  |  | DROP: below break-even |
| follow_move | spread | 365-346 | 51.3 | 50.3 | 1.0 | -10.25 | -1.4 |  |  | no edge shown yet |
| follow_move | total | 446-425 | 51.2 | 50.0 | 1.2 | -18.27 | -2.1 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 77-191 | 28.7 | 29.3 | -0.6 | -31.7 | -11.8 |  |  | DROP: below break-even |
| rlm_ratio | spread | 51-42 | 54.8 | 50.6 | 4.2 | +4.51 | 4.8 |  |  | no edge shown yet |
| rlm_ratio | total | 165-137 | 54.6 | 49.9 | 4.8 | +14.51 | 4.8 |  |  | no edge shown yet |
| money_level | moneyline | 645-288 | 69.1 | 67.3 | 1.8 | -51.48 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 460-433 | 51.5 | 49.5 | 2.0 | -18.6 | -2.1 |  |  | no edge shown yet |
| money_level | total | 492-518 | 48.7 | 50.1 | -1.4 | -76.11 | -7.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 364-492 | 42.5 | 44.0 | -1.5 | -104.39 | -12.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 436-444 | 49.5 | 49.8 | -0.2 | -50.95 | -5.8 |  |  | DROP: below break-even |
| sharp_gap | total | 484-479 | 50.3 | 50.0 | 0.3 | -37.81 | -3.9 |  |  | no edge shown yet |
| money_moving | moneyline | 372-483 | 43.5 | 44.7 | -1.2 | -100.47 | -11.8 |  |  | DROP: below break-even |
| money_moving | spread | 438-442 | 49.8 | 49.8 | -0.0 | -47.17 | -5.4 |  |  | DROP: below break-even |
| money_moving | total | 485-484 | 50.1 | 50.0 | 0.1 | -41.85 | -4.3 |  |  | no edge shown yet |
| pin_value | moneyline | 24-53 | 31.2 | 38.0 | -6.8 | +9.36 | 12.2 |  |  | DROP: below break-even |
| pin_value | spread | 242-215 | 53.0 | 50.1 | 2.8 | -4.54 | -1.0 |  |  | no edge shown yet |
| pin_value | total | 281-242 | 53.7 | 50.0 | 3.7 | +9.98 | 1.9 |  |  | no edge shown yet |
| consensus_gap | moneyline | 256-202 | 55.9 | 57.0 | -1.2 | -37.85 | -8.3 |  |  | no edge shown yet |
| consensus_gap | spread | 87-75 | 53.7 | 49.8 | 3.9 | +0.11 | 0.1 |  |  | no edge shown yet |
| consensus_gap | total | 122-99 | 55.2 | 50.0 | 5.2 | +9.85 | 4.5 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 210-84 | 71.4 | 69.2 | 2.3 | -6.27 | -2.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 165-160 | 50.8 | 47.4 | 3.4 | +25.96 | 8.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 118-289 | 29.0 | 29.2 | -0.2 | -45.46 | -11.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 66-95 | 41.0 | 29.3 | 11.7 | +37.48 | 23.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 84-65 | 56.4 | 58.8 | -2.4 | -20.59 | -13.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 271-126 | 68.3 | 67.4 | 0.9 | -28.07 | -7.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 349-470 | 42.6 | 44.0 | -1.4 | -96.06 | -11.7 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 182-252 | 41.9 | 43.8 | -1.8 | -48.87 | -11.3 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 175-250 | 41.2 | 43.1 | -1.9 | -47.94 | -11.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 251-152 | 62.3 | 62.4 | -0.2 | -39.4 | -9.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 242-152 | 61.4 | 61.9 | -0.5 | -41.4 | -10.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 77-191 | 28.7 | 29.3 | -0.6 | -31.7 | -11.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 65-168 | 27.9 | 28.8 | -1.0 | -22.76 | -9.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 75-186 | 28.7 | 29.3 | -0.6 | -29.72 | -11.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 60-158 | 27.5 | 28.5 | -1.0 | -17.84 | -8.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 66-166 | 28.4 | 28.7 | -0.2 | -19.32 | -8.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 77-191 | 28.7 | 29.3 | -0.6 | -31.7 | -11.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 93-100 | 48.2 | 53.0 | -4.8 | -20.83 | -10.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 6-34 | 15.0 | 29.6 | -14.6 | -25.97 | -64.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 6-22 | 21.4 | 28.5 | -7.1 | -13.49 | -48.2 |  |  | keep collecting (28/30) |
| consensus_gap+sharp_gap | moneyline | 91-102 | 47.2 | 51.9 | -4.7 | -21.93 | -11.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 7-17 | 29.2 | 30.3 | -1.1 | -7.3 | -30.4 |  |  | keep collecting (24/30) |
| money_level+pin_rlm | moneyline | 10-18 | 35.7 | 36.2 | -0.5 | -7.58 | -27.1 |  |  | keep collecting (28/30) |
| money_moving+pin_rlm | moneyline | 58-141 | 29.1 | 29.6 | -0.4 | -17.75 | -8.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 59-147 | 28.6 | 29.7 | -1.1 | -22.45 | -10.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-22 | 37.1 | 37.1 | 0.1 | +10.49 | 30.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-26 | 33.3 | 34.0 | -0.7 | -11.69 | -30.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 52-28 | 65.0 | 58.1 | 6.9 | +15.78 | 19.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 104-65 | 61.5 | 65.7 | -4.1 | -11.75 | -7.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 16-31 | 34.0 | 30.3 | 3.7 | +9.86 | 21.0 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 53-129 | 29.1 | 31.3 | -2.2 | -33.94 | -18.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 51-99 | 34.0 | 29.6 | 4.4 | +10.73 | 7.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 90-207 | 30.3 | 29.8 | 0.5 | -16.01 | -5.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 32-64 | 33.3 | 30.7 | 2.6 | -1.73 | -1.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 32-90 | 26.2 | 29.9 | -3.7 | -25.28 | -20.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 41-107 | 27.7 | 29.4 | -1.7 | -24.64 | -16.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 42-114 | 26.9 | 29.9 | -2.9 | -29.97 | -19.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 90-204 | 30.6 | 29.7 | 1.0 | -13.01 | -4.4 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 87-122 | 41.6 | 40.6 | 1.0 | +7.83 | 3.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 52-97 | 34.9 | 29.9 | 5.0 | +14.1 | 9.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 45-78 | 36.6 | 29.9 | 6.7 | +19.34 | 15.7 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 84-126 | 40.0 | 40.0 | 0.0 | +4.27 | 2.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 40-82 | 32.8 | 28.5 | 4.3 | +15.76 | 12.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 51-99 | 34.0 | 29.6 | 4.4 | +10.73 | 7.2 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-12 | 25.0 | 41.9 | -16.9 | +1.32 | 8.2 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 2-8 | 20.0 | 28.5 | -8.5 | +3.98 | 39.8 |  |  | keep collecting (10/30) |
| money_delta+money_level | moneyline | 20-27 | 42.6 | 34.9 | 7.7 | -2.49 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-12 | 36.8 | 60.2 | -23.4 | -7.52 | -39.6 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 7-16 | 30.4 | 43.5 | -13.0 | -8.75 | -38.1 |  |  | keep collecting (23/30) |
| money_delta+pin_value | moneyline | 7-18 | 28.0 | 28.5 | -0.5 | +10.38 | 41.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | moneyline | 12-30 | 28.6 | 35.7 | -7.1 | +6.52 | 15.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 12-32 | 27.3 | 37.3 | -10.0 | +4.52 | 10.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-13 | 13.3 | 28.5 | -15.1 | -9.98 | -66.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 28.5 | -16.0 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 201-182 | 52.5 | 50.4 | 2.0 | +2.47 | 0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 436-442 | 49.7 | 49.8 | -0.1 | -48.95 | -5.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 88-82 | 51.8 | 51.2 | 0.6 | -0.28 | -0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 337-326 | 50.8 | 49.5 | 1.3 | -22.68 | -3.4 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 337-328 | 50.7 | 49.5 | 1.2 | -24.68 | -3.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 50-48 | 51.0 | 51.3 | -0.3 | -1.58 | -1.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 62-55 | 53.0 | 49.9 | 3.1 | -1.37 | -1.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 168-145 | 53.7 | 49.9 | 3.7 | +8.64 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 177-159 | 52.7 | 50.2 | 2.5 | +2.52 | 0.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 177-161 | 52.4 | 50.2 | 2.2 | +0.52 | 0.2 |  |  | no edge shown yet |
| money_level+pin_move | spread | 144-129 | 52.7 | 49.9 | 2.8 | +1.14 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 151-140 | 51.9 | 50.2 | 1.7 | -3.78 | -1.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 151-141 | 51.7 | 50.1 | 1.6 | -4.78 | -1.6 |  |  | no edge shown yet |
| money_delta+money_level | spread | 44-42 | 51.2 | 50.2 | 0.9 | -2.3 | -2.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 86-92 | 48.3 | 50.5 | -2.2 | -14.38 | -8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 85-92 | 48.0 | 50.5 | -2.5 | -15.25 | -8.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 40-34 | 54.1 | 49.3 | 4.8 | +0.4 | 0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 40-39 | 50.6 | 49.7 | 1.0 | -4.5 | -5.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 40-39 | 50.6 | 49.7 | 1.0 | -4.5 | -5.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 110-98 | 52.9 | 49.6 | 3.3 | -3.0 | -1.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 111-109 | 50.5 | 49.9 | 0.6 | -12.78 | -5.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 111-109 | 50.5 | 49.9 | 0.6 | -12.78 | -5.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 56-57 | 49.6 | 50.9 | -1.4 | -5.68 | -5.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 51-42 | 54.8 | 50.6 | 4.2 | +4.51 | 4.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 20-20 | 50.0 | 51.0 | -1.0 | -1.78 | -4.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 51-42 | 54.8 | 50.6 | 4.2 | +4.51 | 4.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 51-42 | 54.8 | 50.6 | 4.2 | +4.51 | 4.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 72-49 | 59.5 | 50.5 | 9.0 | +14.34 | 11.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 108-95 | 53.2 | 50.5 | 2.7 | -0.55 | -0.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 29-27 | 51.8 | 50.3 | 1.5 | -1.71 | -3.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 22-11 | 66.7 | 50.2 | 16.4 | +8.15 | 24.7 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | spread | 5-3 | 62.5 | 52.4 | 10.1 | +1.39 | 17.4 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | spread | 14-15 | 48.3 | 51.7 | -3.5 | -2.59 | -8.9 |  |  | keep collecting (29/30) |
| money_delta+rlm_quiet | spread | 21-27 | 43.8 | 51.0 | -7.2 | -7.66 | -16.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 27-27 | 50.0 | 51.1 | -1.1 | -2.32 | -4.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 13-11 | 54.2 | 51.4 | 2.8 | +0.84 | 3.5 |  |  | keep collecting (24/30) |
| rlm_quiet+sharp_gap | spread | 27-27 | 50.0 | 51.1 | -1.1 | -2.32 | -4.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 10-6 | 62.5 | 50.6 | 11.9 | +2.69 | 16.8 |  |  | keep collecting (16/30) |
| money_delta+pin_move | spread | 43-41 | 51.2 | 50.8 | 0.4 | -2.21 | -2.6 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 39-27 | 59.1 | 50.5 | 8.6 | +7.37 | 11.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 41-26 | 61.2 | 50.5 | 10.7 | +11.15 | 16.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 41-26 | 61.2 | 50.5 | 10.7 | +11.15 | 16.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 16-10 | 61.5 | 50.6 | 11.0 | +4.11 | 15.8 |  |  | keep collecting (26/30) |
| pin_rlm+sharp_gap | spread | 41-26 | 61.2 | 50.5 | 10.7 | +11.15 | 16.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-1 | 83.3 | 51.6 | 31.7 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 31-24 | 56.4 | 50.2 | 6.1 | +4.31 | 7.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 38-23 | 62.3 | 50.5 | 11.8 | +11.52 | 18.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_ratio | spread | 13-6 | 68.4 | 50.6 | 17.8 | +5.47 | 28.8 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 31-18 | 63.3 | 50.5 | 12.7 | +10.25 | 20.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_rlm | spread | 20-12 | 62.5 | 51.0 | 11.5 | +6.16 | 19.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 11-6 | 64.7 | 51.3 | 13.4 | +4.08 | 24.0 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | spread | 31-18 | 63.3 | 50.5 | 12.7 | +10.25 | 20.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 22-12 | 64.7 | 50.1 | 14.6 | +7.95 | 23.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 148-131 | 53.0 | 49.9 | 3.2 | +4.88 | 1.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 149-130 | 53.4 | 49.9 | 3.5 | +6.79 | 2.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 473-470 | 50.2 | 50.0 | 0.2 | -38.81 | -4.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 193-188 | 50.7 | 49.9 | 0.8 | -9.82 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 46-32 | 59.0 | 50.0 | 8.9 | +8.98 | 11.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 73-62 | 54.1 | 50.1 | 3.9 | +2.28 | 1.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 62-45 | 57.9 | 50.0 | 7.9 | +10.58 | 9.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 38-33 | 53.5 | 50.0 | 3.5 | +0.84 | 1.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 67-53 | 55.8 | 50.0 | 5.8 | +6.71 | 5.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 62-46 | 57.4 | 50.0 | 7.4 | +9.58 | 8.9 |  |  | no edge shown yet |
| follow_move+money_level | total | 216-215 | 50.1 | 50.1 | 0.0 | -20.23 | -4.7 |  |  | no edge shown yet |
| follow_move+money_moving | total | 275-265 | 50.9 | 50.0 | 1.0 | -14.09 | -2.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 230-231 | 49.9 | 50.0 | -0.1 | -21.35 | -4.6 |  |  | no edge shown yet |
| follow_move+pin_value | total | 122-97 | 55.7 | 50.0 | 5.7 | +12.69 | 5.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 279-268 | 51.0 | 50.0 | 1.0 | -13.46 | -2.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 233-247 | 48.5 | 50.1 | -1.5 | -37.22 | -7.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 146-159 | 47.9 | 50.1 | -2.2 | -27.68 | -9.1 |  |  | DROP: below break-even |
| money_level+pin_value | total | 151-142 | 51.5 | 50.1 | 1.4 | -7.85 | -2.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 231-244 | 48.6 | 50.1 | -1.4 | -35.96 | -7.6 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 178-182 | 49.4 | 50.0 | -0.5 | -19.76 | -5.5 |  |  | no edge shown yet |
| money_moving+pin_value | total | 124-111 | 52.8 | 50.0 | 2.8 | +0.64 | 0.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 133-122 | 52.2 | 50.0 | 2.1 | -2.58 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 176-185 | 48.8 | 50.0 | -1.2 | -24.54 | -6.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 125-114 | 52.3 | 50.0 | 2.3 | -1.53 | -0.6 |  |  | no edge shown yet |
| follow_move+money_delta | total | 104-95 | 52.3 | 49.9 | 2.4 | +0.41 | 0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 67-62 | 51.9 | 49.9 | 2.1 | -0.55 | -0.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 61-53 | 53.5 | 49.9 | 3.7 | +3.24 | 2.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 93-89 | 51.1 | 49.9 | 1.2 | -3.23 | -1.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 165-137 | 54.6 | 49.9 | 4.8 | +14.51 | 4.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 81-67 | 54.7 | 49.9 | 4.9 | +7.5 | 5.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 132-109 | 54.8 | 49.9 | 4.9 | +12.61 | 5.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 162-134 | 54.7 | 49.9 | 4.9 | +14.78 | 5.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 113-96 | 54.1 | 49.9 | 4.2 | +8.17 | 3.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 131-113 | 53.7 | 49.9 | 3.8 | +7.66 | 3.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 165-137 | 54.6 | 49.9 | 4.8 | +14.51 | 4.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 21-6 | 77.8 | 49.9 | 27.9 | +13.02 | 48.2 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_quiet | total | 15-10 | 60.0 | 49.9 | 10.1 | +3.65 | 14.6 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | total | 16-5 | 76.2 | 49.9 | 26.3 | +9.43 | 44.9 |  |  | keep collecting (21/30) |
| money_delta+pin_value | total | 48-29 | 62.3 | 49.9 | 12.4 | +14.51 | 18.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 43-33 | 56.6 | 49.9 | 6.7 | +6.2 | 8.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 36-23 | 61.0 | 49.9 | 11.1 | +9.57 | 16.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 86-71 | 54.8 | 49.9 | 4.9 | +8.18 | 5.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 39-45 | 46.4 | 49.9 | -3.5 | -9.48 | -11.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 48-39 | 55.2 | 49.9 | 5.3 | +5.19 | 6.0 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 18-17 | 51.4 | 49.9 | 1.6 | -0.45 | -1.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 39-33 | 54.2 | 49.9 | 4.2 | +2.41 | 3.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 100-81 | 55.2 | 49.9 | 5.4 | +11.04 | 6.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 101-83 | 54.9 | 49.9 | 5.0 | +9.99 | 5.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 89-76 | 53.9 | 49.9 | 4.1 | +5.87 | 3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 86-71 | 54.8 | 49.9 | 4.9 | +8.18 | 5.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 101-83 | 54.9 | 49.9 | 5.0 | +9.99 | 5.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 57-50 | 53.3 | 49.9 | 3.4 | +2.48 | 2.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 9-5 | 64.3 | 49.9 | 14.4 | +3.16 | 22.6 |  |  | keep collecting (14/30) |
| pin_rlm+pin_value | total | 32-23 | 58.2 | 49.9 | 8.3 | +6.05 | 11.0 |  |  | no edge shown yet |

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
| rlm_quiet | both | 72-94 | 43.4 | 37.6 | 5.7 | +26.02 | 15.7 | 0.37 | 42.8 | DROP: below break-even |
| pin_move | both | 24-42 | 36.4 | 50.8 | -14.5 | -19.77 | -30.0 | 0.44 | 48.5 | DROP: below break-even |
| money_delta | both | 16-15 | 51.6 | 39.2 | 12.4 | +9.1 | 29.4 | 0.81 | 54.8 | no edge shown yet |
| pin_rlm | both | 2-8 | 20.0 | 38.6 | -18.6 | -6.07 | -60.7 | -0.3 | 50.0 | keep collecting (10/30) |
| follow_move | both | 1358-1205 | 53.0 | 50.6 | 2.4 | -63.63 | -2.5 | 0.12 | 40.3 | no edge shown yet |
| rlm_ratio | both | 50-44 | 53.2 | 38.5 | 14.7 | +40.29 | 42.9 | 0.46 | 52.1 | no edge shown yet |
| money_level | both | 317-210 | 60.2 | 58.3 | 1.9 | -19.15 | -3.6 | -0.1 | 40.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 259-229 | 53.1 | 48.4 | 4.7 | +37.18 | 7.6 | 0.22 | 43.2 | no edge shown yet |
| money_moving | both | 199-154 | 56.4 | 50.1 | 6.2 | +35.08 | 9.9 | 0.21 | 44.8 | no edge shown yet |
| pin_value | both | 90-96 | 48.4 | 49.1 | -0.7 | -16.13 | -8.7 | 0.1 | 37.6 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.1 | -34.4 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 665-704 | 48.6 | 50.8 | -2.3 | -123.53 | -9.0 | 0.42 | 45.6 | DROP: below break-even |
| consensus_gap+money_level | both | 74-52 | 58.7 | 63.8 | -5.0 | -12.1 | -9.6 | 0.09 | 42.1 | no edge shown yet |
| consensus_gap+money_moving | both | 34-33 | 50.7 | 49.4 | 1.3 | +3.15 | 4.7 | 0.5 | 47.8 | no edge shown yet |
| consensus_gap+pin_value | both | 37-42 | 46.8 | 47.4 | -0.6 | -9.88 | -12.5 | 0.26 | 41.8 | no edge shown yet |
| follow_move+rlm_quiet | both | 72-94 | 43.4 | 37.6 | 5.7 | +26.02 | 15.7 | 0.37 | 42.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 50-44 | 53.2 | 38.5 | 14.7 | +40.29 | 42.9 | 0.46 | 52.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 130-83 | 61.0 | 49.0 | 12.1 | +46.11 | 21.6 | 0.45 | 47.4 | !! CHECK: follow_move+sharp_gap early both all sits +12.1 pts from its base (49.0%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 121-71 | 63.0 | 56.3 | 6.8 | +10.47 | 5.5 | 0.09 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 18-14 | 56.2 | 50.5 | 5.8 | +2.03 | 6.3 | 0.46 | 43.8 | no edge shown yet |
| money_moving+pin_value | both | 15-9 | 62.5 | 50.9 | 11.6 | +4.27 | 17.8 | 0.4 | 45.8 | keep collecting (24/30) |
| rlm_quiet+rlm_ratio | both | 30-27 | 52.6 | 36.0 | 16.7 | +36.56 | 64.1 | 0.04 | 45.6 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 34-35 | 49.3 | 37.1 | 12.2 | +32.24 | 46.7 | 0.15 | 43.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 50-44 | 53.2 | 38.5 | 14.7 | +40.29 | 42.9 | 0.46 | 52.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 180-119 | 60.2 | 55.0 | 5.2 | +5.64 | 1.9 | 0.09 | 43.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 123-96 | 56.2 | 47.6 | 8.5 | +42.27 | 19.3 | 0.35 | 47.5 | no edge shown yet |
| money_delta+money_level | both | 6-6 | 50.0 | 42.6 | 7.4 | +4.57 | 38.1 | 1.3 | 75.0 | keep collecting (12/30) |
| money_delta+money_moving | both | 15-15 | 50.0 | 38.8 | 11.2 | +8.19 | 27.3 | 0.83 | 56.7 | no edge shown yet |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 13-13 | 50.0 | 38.0 | 12.0 | +8.45 | 32.5 | 0.96 | 65.4 | keep collecting (26/30) |
| pin_value+sharp_gap | both | 17-15 | 53.1 | 50.0 | 3.1 | +0.16 | 0.5 | 0.09 | 37.5 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 102-84 | 54.8 | 54.6 | 0.2 | -1.54 | -0.8 | 0.92 | 55.4 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.2 | 9.8 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 30-27 | 52.6 | 49.2 | 3.4 | -0.56 | -1.0 | -0.23 | 24.6 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-6 | 25.0 | 44.4 | -19.4 | -4.26 | -53.2 | -0.47 | 25.0 | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 52-69 | 43.0 | 49.1 | -6.1 | -9.73 | -8.0 | 0.48 | 43.8 | DROP: below break-even |
| follow_move+money_level | both | 157-77 | 67.1 | 59.3 | 7.8 | +2.91 | 1.2 | 0.18 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 18-17 | 51.4 | 41.9 | 9.5 | +1.87 | 5.3 | 1.2 | 65.7 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.3 | 20.4 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 99-63 | 61.1 | 51.0 | 10.1 | +32.73 | 20.2 | 0.48 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.1 | 34.9 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 9-7 | 56.2 | 40.0 | 16.2 | +6.51 | 40.7 | 1.07 | 62.5 | keep collecting (16/30) |
| money_delta+rlm_quiet | both | 4-4 | 50.0 | 33.0 | 17.0 | +4.18 | 52.3 | 0.42 | 50.0 | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 26-29 | 47.3 | 38.2 | 9.1 | +23.67 | 43.0 | 0.52 | 43.6 | no edge shown yet |
| money_moving+rlm_ratio | both | 25-20 | 55.6 | 38.1 | 17.4 | +30.51 | 67.8 | 0.94 | 57.8 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 7-4 | 63.6 | 39.9 | 23.7 | +11.07 | 100.6 | 0.75 | 63.6 | keep collecting (11/30) |
| pin_move+pin_value | both | 9-20 | 31.0 | 50.3 | -19.3 | -11.87 | -40.9 | 0.32 | 37.9 | keep collecting (29/30) |
| follow_move+pin_move | both | 15-19 | 44.1 | 49.6 | -5.5 | -4.29 | -12.6 | 0.48 | 47.1 | no edge shown yet |
| consensus_gap+pin_move | both | 6-8 | 42.9 | 52.7 | -9.9 | -2.91 | -20.8 | 0.08 | 42.9 | keep collecting (14/30) |
| money_level+pin_move | both | 6-10 | 37.5 | 51.1 | -13.6 | -5.17 | -32.3 | 0.32 | 37.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-4 | 33.3 | 38.5 | -5.2 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 2-4 | 33.3 | 38.5 | -5.2 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 2-8 | 20.0 | 38.6 | -18.6 | -6.07 | -60.7 | -0.3 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.8 | -50.8 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 4-11 | 26.7 | 46.8 | -20.2 | -8.02 | -53.5 | 0.4 | 40.0 | keep collecting (15/30) |
| money_level+pin_rlm | both | 2-3 | 40.0 | 49.6 | -9.6 | -1.07 | -21.5 | 0.74 | 60.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 2-4 | 33.3 | 38.5 | -5.2 | -2.07 | -34.6 | 0.28 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 32.8 | 17.2 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-4 | 60.0 | 36.5 | 23.5 | +6.9 | 69.0 | 1.74 | 80.0 | keep collecting (10/30) |
| money_moving+pin_rlm | both | 1-3 | 25.0 | 43.9 | -18.9 | -2.0 | -50.0 | 0.07 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 52.9 | -10.0 | -1.2 | -17.2 | 0.81 | 71.4 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 37.8 | 12.2 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 39-65 | 37.5 | 30.3 | 7.2 | +24.83 | 23.9 | 0.33 | 42.3 | DROP: below break-even |
| rlm_quiet | spread | 5-3 | 62.5 | 48.9 | 13.6 | +1.56 | 19.5 | -0.62 | 12.5 | keep collecting (8/30) |
| rlm_quiet | total | 28-26 | 51.9 | 50.1 | 1.8 | -0.37 | -0.7 | 0.61 | 48.1 | no edge shown yet |
| pin_move | moneyline | 6-11 | 35.3 | 53.9 | -18.6 | -5.25 | -30.9 | 0.82 | 64.7 | keep collecting (17/30) |
| pin_move | spread | 6-14 | 30.0 | 49.4 | -19.4 | -8.56 | -42.8 | 0.3 | 35.0 | keep collecting (20/30) |
| pin_move | total | 12-17 | 41.4 | 50.0 | -8.6 | -5.96 | -20.6 | 0.31 | 48.3 | keep collecting (29/30) |
| money_delta | moneyline | 5-10 | 33.3 | 27.7 | 5.6 | +4.19 | 27.9 | 0.47 | 66.7 | keep collecting (15/30) |
| money_delta | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| money_delta | total | 9-4 | 69.2 | 50.1 | 19.2 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-8 | 11.1 | 37.6 | -26.5 | -7.07 | -78.6 | -0.33 | 55.6 | keep collecting (9/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 525-405 | 56.5 | 51.6 | 4.9 | -30.79 | -3.3 | 0.06 | 42.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 376-365 | 50.7 | 50.1 | 0.7 | -15.3 | -2.1 | 0.02 | 33.1 | no edge shown yet |
| follow_move | total | 457-435 | 51.2 | 50.0 | 1.2 | -17.55 | -2.0 | 0.28 | 44.1 | no edge shown yet |
| rlm_ratio | moneyline | 23-30 | 43.4 | 29.4 | 14.0 | +29.37 | 55.4 | 0.29 | 50.9 | no edge shown yet |
| rlm_ratio | spread | 4-3 | 57.1 | 50.9 | 6.2 | +0.84 | 12.0 | 0.29 | 14.3 | keep collecting (7/30) |
| rlm_ratio | total | 23-11 | 67.6 | 50.1 | 17.6 | +10.08 | 29.7 | 0.76 | 61.8 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-88 | 67.4 | 66.3 | 1.1 | -19.7 | -7.3 | -0.2 | 42.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 23-23 | 50.0 | 49.4 | 0.6 | -2.17 | -4.7 | 0.89 | 52.2 | no edge shown yet |
| money_level | total | 112-99 | 53.1 | 49.9 | 3.2 | +2.73 | 1.3 | -0.19 | 34.1 | no edge shown yet |
| sharp_gap | moneyline | 119-124 | 49.0 | 46.8 | 2.2 | +14.93 | 6.1 | 0.1 | 45.7 | no edge shown yet |
| sharp_gap | spread | 25-21 | 54.3 | 49.8 | 4.5 | +1.58 | 3.4 | 0.76 | 45.7 | no edge shown yet |
| sharp_gap | total | 115-84 | 57.8 | 50.0 | 7.8 | +20.67 | 10.4 | 0.24 | 39.7 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 92-81 | 53.2 | 50.4 | 2.8 | +10.66 | 6.2 | 0.1 | 48.6 | no edge shown yet |
| money_moving | spread | 22-10 | 68.8 | 49.5 | 19.3 | +9.84 | 30.8 | 0.5 | 46.9 | PROMOTE: beats break-even and its own base rate |
| money_moving | total | 85-63 | 57.4 | 50.0 | 7.4 | +14.58 | 9.8 | 0.28 | 39.9 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 39.9 | -21.7 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 42-43 | 49.4 | 49.4 | -0.0 | -6.35 | -7.5 | 0.25 | 37.6 | no edge shown yet |
| pin_value | total | 46-44 | 51.1 | 50.0 | 1.1 | -2.48 | -2.8 | -0.11 | 34.4 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.1 | -18.8 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 303-373 | 44.8 | 52.0 | -7.2 | -112.41 | -16.6 | 0.34 | 45.4 | DROP: below break-even |
| consensus_gap | spread | 164-136 | 54.7 | 49.2 | 5.5 | +5.87 | 2.0 | 0.32 | 40.3 | no edge shown yet |
| consensus_gap | total | 198-195 | 50.4 | 50.0 | 0.4 | -17.0 | -4.3 | 0.65 | 49.9 | no edge shown yet |
| money_level+sharp_gap | moneyline | 89-49 | 64.5 | 61.0 | 3.5 | -6.96 | -5.0 | -0.11 | 45.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 55-45 | 55.0 | 58.9 | -3.9 | -4.53 | -4.5 | 0.67 | 52.0 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 32.7 | -10.5 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 35.8 | 9.6 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.6 | -9.2 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 39-65 | 37.5 | 30.3 | 7.2 | +24.83 | 23.9 | 0.33 | 42.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 59-28 | 67.8 | 64.1 | 3.7 | -3.05 | -3.5 | -0.1 | 50.6 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-53 | 38.4 | 49.0 | -10.6 | -10.55 | -12.3 | 0.47 | 46.5 | DROP: below break-even |
| follow_move+money_level | moneyline | 97-30 | 76.4 | 67.4 | 9.0 | -4.71 | -3.7 | -0.05 | 44.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 54-32 | 62.8 | 52.1 | 10.7 | +22.55 | 26.2 | 0.31 | 48.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 57-38 | 60.0 | 68.5 | -8.5 | -13.04 | -13.7 | -0.02 | 44.2 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 61-40 | 60.4 | 48.0 | 12.4 | +26.2 | 25.9 | 0.24 | 46.5 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 51-54 | 48.6 | 45.1 | 3.5 | +18.75 | 17.9 | 0.3 | 53.3 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 19-28 | 40.4 | 49.5 | -9.1 | -5.08 | -10.8 | 0.52 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 23-30 | 43.4 | 29.4 | 14.0 | +29.37 | 55.4 | 0.29 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 17-21 | 44.7 | 28.9 | 15.8 | +30.7 | 80.8 | -0.1 | 42.1 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 17-25 | 40.5 | 28.8 | 11.7 | +26.7 | 63.6 | -0.06 | 42.9 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 23-30 | 43.4 | 29.4 | 14.0 | +29.37 | 55.4 | 0.29 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 27.7 | 12.3 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-22 | 37.1 | 31.5 | 5.6 | +18.84 | 53.8 | 0.71 | 48.6 | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 12-14 | 46.2 | 29.4 | 16.7 | +24.43 | 94.0 | 1.13 | 61.5 | keep collecting (26/30) |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 27.7 | 5.6 | +4.19 | 27.9 | 0.47 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 27.7 | 8.0 | +5.19 | 37.1 | 0.5 | 71.4 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 2-4 | 33.3 | 57.4 | -24.1 | -2.45 | -40.8 | 0.52 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +0.56 | 7.1 | 0.41 | 62.5 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-3 | 40.0 | 54.5 | -14.5 | -1.87 | -37.4 | 0.42 | 60.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.6 | -16.6 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 36.6 | -16.6 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-8 | 11.1 | 37.6 | -26.5 | -7.07 | -78.6 | -0.33 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-4 | 33.3 | 42.6 | -9.2 | -2.87 | -47.8 | 0.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | moneyline | 6-9 | 40.0 | 30.7 | 9.3 | -1.33 | -8.9 | 1.27 | 73.3 | keep collecting (15/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.6 | -16.6 | -3.07 | -61.5 | 0.34 | 60.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.7 | 5.6 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.7 | 29.4 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.7 | 22.3 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.7 | 38.9 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 42.6 | -42.6 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 27.7 | 22.3 | +4.84 | 121.0 | 2.15 | 100.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-6 | 50.0 | 47.9 | 2.1 | -0.84 | -7.0 | 1.58 | 66.7 | keep collecting (12/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 47.9 | 37.8 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 20-13 | 60.6 | 48.6 | 12.0 | +4.02 | 12.2 | 0.36 | 39.4 | no edge shown yet |
| follow_move+rlm_quiet | spread | 5-3 | 62.5 | 48.9 | 13.6 | +1.56 | 19.5 | -0.62 | 12.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-3 | 57.1 | 50.9 | 6.2 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-8 | 61.9 | 48.9 | 13.0 | +3.84 | 18.3 | 0.86 | 42.9 | keep collecting (21/30) |
| money_level+money_moving | spread | 14-9 | 60.9 | 49.2 | 11.7 | +3.78 | 16.4 | 0.96 | 60.9 | keep collecting (23/30) |
| money_level+pin_value | spread | 4-5 | 44.4 | 49.3 | -4.8 | -1.58 | -17.5 | 0.67 | 66.7 | keep collecting (9/30) |
| money_moving+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.25 | 2.8 | 0.56 | 55.6 | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 4-3 | 57.1 | 50.9 | 6.2 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.83 | 27.8 | 0.33 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 19-17 | 52.8 | 49.4 | 3.4 | +0.19 | 0.5 | 1.03 | 50.0 | no edge shown yet |
| money_moving+sharp_gap | spread | 14-8 | 63.6 | 49.6 | 14.0 | +4.7 | 21.4 | 0.73 | 50.0 | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.41 | -6.9 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 12-16 | 42.9 | 48.6 | -5.8 | -5.62 | -20.1 | 1.0 | 50.0 | keep collecting (28/30) |
| consensus_gap+sharp_gap | spread | 6-3 | 66.7 | 47.9 | 18.8 | +2.16 | 24.0 | 1.89 | 66.7 | keep collecting (9/30) |
| follow_move+money_level | spread | 15-11 | 57.7 | 48.7 | 9.0 | +2.74 | 10.5 | 0.81 | 46.2 | keep collecting (26/30) |
| follow_move+pin_value | spread | 14-10 | 58.3 | 49.1 | 9.2 | +2.21 | 9.2 | 0.12 | 25.0 | keep collecting (24/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 47.9 | 52.1 | +1.83 | 91.6 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_moving | spread | 11-3 | 78.6 | 48.5 | 30.1 | +7.07 | 50.5 | 0.64 | 42.9 | keep collecting (14/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.9 | 52.1 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-2 | 60.0 | 51.3 | 8.7 | +0.93 | 18.6 | 1.0 | 20.0 | keep collecting (5/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-9 | 25.0 | 48.9 | -23.9 | -6.41 | -53.4 | 0.42 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.32 | -26.4 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 4-6 | 40.0 | 48.7 | -8.7 | -2.3 | -23.0 | 0.1 | 20.0 | keep collecting (10/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.9 | 26.1 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 28-26 | 51.9 | 50.1 | 1.8 | -0.37 | -0.7 | 0.61 | 48.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 48-34 | 58.5 | 49.9 | 8.6 | +9.74 | 11.9 | 0.06 | 41.5 | no edge shown yet |
| money_level+sharp_gap | total | 72-53 | 57.6 | 50.0 | 7.6 | +12.41 | 9.9 | 0.03 | 38.4 | no edge shown yet |
| money_moving+sharp_gap | total | 58-34 | 63.0 | 50.0 | 13.0 | +18.82 | 20.5 | 0.33 | 40.2 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 14-8 | 63.6 | 50.0 | 13.6 | +4.61 | 20.9 | 0.32 | 31.8 | keep collecting (22/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.0 | 21.4 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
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
| follow_move+money_delta | total | 3-4 | 42.9 | 50.0 | -7.2 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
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
| rlm_quiet | both | 588-824 | 41.6 | 41.5 | 0.1 | -88.81 | -6.3 |  |  | DROP: below break-even |
| pin_move | both | 1294-1294 | 50.0 | 49.6 | 0.4 | -54.48 | -2.1 |  |  | DROP: below break-even |
| money_delta | both | 751-957 | 44.0 | 43.7 | 0.3 | -82.61 | -4.8 |  |  | DROP: below break-even |
| pin_rlm | both | 342-423 | 44.7 | 41.3 | 3.4 | +21.81 | 2.9 |  |  | DROP: below break-even |
| follow_move | both | 2107-1985 | 51.5 | 50.6 | 0.9 | -189.33 | -4.6 |  |  | no edge shown yet |
| rlm_ratio | both | 496-598 | 45.3 | 42.7 | 2.6 | -8.58 | -0.8 |  |  | DROP: below break-even |
| money_level | both | 2698-2063 | 56.7 | 55.5 | 1.1 | -221.36 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 2147-2409 | 47.1 | 47.8 | -0.7 | -313.46 | -6.9 |  |  | DROP: below break-even |
| money_moving | both | 2158-2404 | 47.3 | 48.1 | -0.8 | -319.32 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 909-876 | 50.9 | 48.7 | 2.3 | +18.76 | 1.1 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 799-832 | 49.0 | 50.7 | -1.7 | -120.44 | -7.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 281-235 | 54.5 | 53.2 | 1.3 | -16.9 | -3.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 345-429 | 44.6 | 47.9 | -3.3 | -47.94 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 203-176 | 53.6 | 52.0 | 1.5 | +15.63 | 4.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 45-70 | 39.1 | 38.6 | 0.5 | +2.11 | 1.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 280-278 | 50.2 | 47.0 | 3.2 | +22.79 | 4.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 52-71 | 42.3 | 39.6 | 2.7 | -2.41 | -2.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 342-436 | 44.0 | 47.4 | -3.4 | -51.03 | -6.6 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1102-1170 | 48.5 | 48.6 | -0.1 | -123.77 | -5.4 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 957-937 | 50.5 | 49.7 | 0.8 | -29.09 | -1.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 277-305 | 47.6 | 42.5 | 5.1 | +32.56 | 5.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 325-280 | 53.7 | 49.4 | 4.3 | +19.48 | 3.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 496-598 | 45.3 | 42.7 | 2.6 | -8.58 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1104-1170 | 48.5 | 48.4 | 0.2 | -114.1 | -5.0 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 719-786 | 47.8 | 48.1 | -0.3 | -50.25 | -3.3 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 334-411 | 44.8 | 41.3 | 3.5 | +25.59 | 3.4 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 407-437 | 48.2 | 48.1 | 0.1 | -19.13 | -2.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 483-583 | 45.3 | 42.8 | 2.5 | -7.25 | -0.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 2085-2337 | 47.2 | 47.9 | -0.7 | -296.61 | -6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 324-345 | 48.4 | 43.2 | 5.3 | +53.57 | 8.0 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 408-394 | 50.9 | 49.5 | 1.4 | -19.27 | -2.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 289-293 | 49.7 | 44.0 | 5.6 | +47.82 | 8.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 721-794 | 47.6 | 48.0 | -0.4 | -53.35 | -3.5 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 90-88 | 50.6 | 46.3 | 4.3 | +11.76 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 277-305 | 47.6 | 42.5 | 5.1 | +32.56 | 5.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 342-423 | 44.7 | 41.3 | 3.4 | +21.81 | 2.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 88-69 | 56.1 | 48.4 | 7.7 | +11.15 | 7.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 410-443 | 48.1 | 48.2 | -0.1 | -22.5 | -2.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 496-598 | 45.3 | 42.7 | 2.6 | -8.58 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 366-462 | 44.2 | 44.3 | -0.1 | -62.57 | -7.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1425-1266 | 53.0 | 52.8 | 0.2 | -150.71 | -5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1406-1256 | 52.8 | 52.6 | 0.2 | -145.09 | -5.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 1226-891 | 57.9 | 56.3 | 1.7 | -85.88 | -4.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 178-165 | 51.9 | 47.4 | 4.5 | +4.71 | 1.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 529-350 | 60.2 | 59.8 | 0.4 | -29.16 | -3.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 689-630 | 52.2 | 53.3 | -1.1 | -73.35 | -5.6 |  |  | no edge shown yet |
| money_level+pin_value | both | 446-414 | 51.9 | 50.0 | 1.8 | -25.64 | -3.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 45-94 | 32.4 | 37.8 | -5.4 | -30.0 | -21.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 588-824 | 41.6 | 41.5 | 0.1 | -88.81 | -6.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 327-460 | 41.6 | 41.1 | 0.5 | -31.91 | -4.1 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 555-770 | 41.9 | 42.3 | -0.4 | -76.87 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 89-155 | 36.5 | 38.0 | -1.6 | -7.2 | -2.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 221-229 | 49.1 | 46.9 | 2.3 | -5.8 | -1.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 164-147 | 52.7 | 47.0 | 5.7 | +26.51 | 8.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 552-761 | 42.0 | 42.3 | -0.2 | -71.0 | -5.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 268-389 | 40.8 | 39.8 | 1.0 | -16.52 | -2.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 319-456 | 41.2 | 41.0 | 0.1 | -34.31 | -4.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 173-277 | 38.4 | 40.9 | -2.5 | -59.65 | -13.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 299-345 | 46.4 | 43.1 | 3.3 | +24.21 | 3.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 151-204 | 42.5 | 39.7 | 2.8 | +11.67 | 3.3 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 261-312 | 45.5 | 45.2 | 0.4 | -19.52 | -3.4 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 113-93 | 54.9 | 46.3 | 8.5 | +16.16 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 182-241 | 43.0 | 40.8 | 2.2 | -7.5 | -1.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 254-320 | 44.3 | 42.5 | 1.8 | -24.15 | -4.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 83-93 | 47.2 | 48.1 | -1.0 | -6.99 | -4.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 172-399 | 30.1 | 28.5 | 1.6 | -47.88 | -8.4 |  |  | DROP: below break-even |
| rlm_quiet | spread | 135-129 | 51.1 | 50.9 | 0.2 | -3.75 | -1.4 |  |  | no edge shown yet |
| rlm_quiet | total | 281-296 | 48.7 | 50.1 | -1.4 | -37.18 | -6.4 |  |  | DROP: below break-even |
| pin_move | moneyline | 305-305 | 50.0 | 47.8 | 2.2 | +32.92 | 5.4 |  |  | no edge shown yet |
| pin_move | spread | 489-495 | 49.7 | 50.2 | -0.6 | -49.06 | -5.0 |  |  | DROP: below break-even |
| pin_move | total | 500-494 | 50.3 | 50.0 | 0.3 | -38.34 | -3.9 |  |  | no edge shown yet |
| money_delta | moneyline | 150-391 | 27.7 | 29.4 | -1.6 | -65.28 | -12.1 |  |  | DROP: below break-even |
| money_delta | spread | 259-267 | 49.2 | 50.6 | -1.4 | -31.75 | -6.0 |  |  | no edge shown yet |
| money_delta | total | 342-299 | 53.4 | 50.1 | 3.3 | +14.42 | 2.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 98-224 | 30.4 | 29.1 | 1.3 | -2.64 | -0.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 66-50 | 56.9 | 50.7 | 6.2 | +9.94 | 8.6 |  |  | no edge shown yet |
| pin_rlm | total | 178-149 | 54.4 | 50.1 | 4.3 | +14.52 | 4.4 |  |  | no edge shown yet |
| follow_move | moneyline | 745-643 | 53.7 | 51.6 | 2.0 | -91.4 | -6.6 |  |  | no edge shown yet |
| follow_move | spread | 615-612 | 50.1 | 50.0 | 0.1 | -49.2 | -4.0 |  |  | DROP: below break-even |
| follow_move | total | 747-730 | 50.6 | 50.0 | 0.6 | -48.72 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 116-271 | 30.0 | 29.2 | 0.8 | -29.44 | -7.6 |  |  | DROP: below break-even |
| rlm_ratio | spread | 93-86 | 52.0 | 50.4 | 1.6 | -1.34 | -0.8 |  |  | no edge shown yet |
| rlm_ratio | total | 287-241 | 54.4 | 50.1 | 4.3 | +22.2 | 4.2 |  |  | no edge shown yet |
| money_level | moneyline | 1068-448 | 70.4 | 68.0 | 2.4 | -76.25 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 780-768 | 50.4 | 49.5 | 0.9 | -65.04 | -4.2 |  |  | DROP: below break-even |
| money_level | total | 850-847 | 50.1 | 49.9 | 0.1 | -80.07 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 570-823 | 40.9 | 43.1 | -2.2 | -158.04 | -11.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 765-762 | 50.1 | 49.7 | 0.4 | -72.09 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | total | 812-824 | 49.6 | 50.0 | -0.4 | -83.33 | -5.1 |  |  | DROP: below break-even |
| money_moving | moneyline | 586-804 | 42.2 | 43.9 | -1.8 | -145.08 | -10.4 |  |  | DROP: below break-even |
| money_moving | spread | 764-763 | 50.0 | 49.7 | 0.3 | -74.18 | -4.9 |  |  | DROP: below break-even |
| money_moving | total | 808-837 | 49.1 | 50.0 | -0.9 | -100.06 | -6.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 42-108 | 28.0 | 34.6 | -6.6 | +19.23 | 12.8 |  |  | DROP: below break-even |
| pin_value | spread | 405-365 | 52.6 | 49.9 | 2.7 | -12.27 | -1.6 |  |  | no edge shown yet |
| pin_value | total | 462-403 | 53.4 | 50.0 | 3.4 | +11.8 | 1.4 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 397-481 | 45.2 | 51.5 | -6.3 | -121.79 | -13.9 |  |  | DROP: below break-even |
| consensus_gap | spread | 173-150 | 53.6 | 49.5 | 4.0 | -1.59 | -0.5 |  |  | no edge shown yet |
| consensus_gap | total | 229-201 | 53.3 | 50.0 | 3.3 | +2.94 | 0.7 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 399-236 | 62.8 | 62.7 | 0.1 | -46.64 | -7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 381-234 | 62.0 | 62.2 | -0.3 | -48.26 | -7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 541-777 | 41.0 | 43.1 | -2.1 | -136.95 | -10.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 136-132 | 50.7 | 56.5 | -5.7 | -41.02 | -15.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-70 | 15.7 | 29.3 | -13.7 | -34.61 | -41.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 172-399 | 30.1 | 28.5 | 1.6 | -47.88 | -8.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 306-152 | 66.8 | 69.2 | -2.4 | -25.64 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 148-257 | 36.5 | 46.3 | -9.8 | -48.58 | -12.0 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 521-205 | 71.8 | 68.7 | 3.0 | -39.27 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 288-361 | 44.4 | 45.2 | -0.8 | -56.03 | -8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 137-359 | 27.6 | 29.0 | -1.4 | -46.7 | -9.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 135-355 | 27.6 | 28.9 | -1.4 | -44.89 | -9.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 144-264 | 35.3 | 45.2 | -9.9 | -52.56 | -12.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 278-358 | 43.7 | 44.4 | -0.7 | -54.51 | -8.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 90-235 | 27.7 | 28.3 | -0.6 | -23.64 | -7.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 92-234 | 28.2 | 28.1 | 0.1 | -21.74 | -6.7 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 80-66 | 54.8 | 55.5 | -0.7 | +17.71 | 12.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-48 | 26.2 | 29.8 | -3.6 | -0.65 | -1.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 10-52 | 16.1 | 29.2 | -13.0 | -20.53 | -33.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 249-228 | 52.2 | 48.6 | 3.6 | +33.15 | 6.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 76-139 | 35.3 | 29.4 | 6.0 | +14.03 | 6.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 116-271 | 30.0 | 29.2 | 0.8 | -29.44 | -7.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 134-188 | 41.6 | 41.0 | 0.6 | +16.36 | 5.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 96-216 | 30.8 | 29.0 | 1.8 | +2.66 | 0.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 113-262 | 30.1 | 29.3 | 0.9 | -24.86 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 80-146 | 35.4 | 29.3 | 6.1 | +29.12 | 12.9 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 90-128 | 41.3 | 28.7 | 12.5 | +48.19 | 22.1 |  |  | !! CHECK: pin_move+rlm_quiet close moneyline all sits +12.5 pts from its base (28.7%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 67-109 | 38.1 | 29.7 | 8.3 | +28.45 | 16.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 131-193 | 40.4 | 40.4 | 0.1 | +11.62 | 3.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 55-115 | 32.4 | 28.2 | 4.1 | +12.41 | 7.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 76-139 | 35.3 | 29.4 | 6.0 | +14.03 | 6.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 98-224 | 30.4 | 29.1 | 1.3 | -2.64 | -0.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 85-223 | 27.6 | 28.0 | -0.4 | -18.72 | -6.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 116-271 | 30.0 | 29.2 | 0.8 | -29.44 | -7.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 27-115 | 19.0 | 29.3 | -10.3 | -21.75 | -15.3 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-67 | 28.0 | 33.0 | -5.0 | +11.87 | 12.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 48-101 | 32.2 | 30.4 | 1.8 | -2.89 | -1.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 54-137 | 28.3 | 29.4 | -1.1 | -20.65 | -10.8 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-36 | 20.0 | 27.7 | -7.7 | -0.8 | -1.8 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 22-63 | 25.9 | 33.0 | -7.1 | +14.96 | 17.6 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-26 | 33.3 | 39.1 | -5.8 | -2.48 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-24 | 22.6 | 27.7 | -5.1 | +1.09 | 3.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 22-67 | 24.7 | 33.7 | -9.0 | +10.96 | 12.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 77-176 | 30.4 | 30.9 | -0.5 | -40.83 | -16.1 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 34-51 | 40.0 | 33.0 | 7.0 | +2.61 | 3.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 64-152 | 29.6 | 29.8 | -0.2 | -29.77 | -13.8 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 171-108 | 61.3 | 66.0 | -4.8 | -19.52 | -7.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-28 | 42.9 | 34.1 | 8.8 | -2.81 | -5.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-37 | 41.3 | 35.5 | 5.8 | -5.59 | -8.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 57-142 | 28.6 | 29.1 | -0.4 | -31.4 | -15.8 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-14 | 46.2 | 62.0 | -15.8 | -6.83 | -26.3 |  |  | keep collecting (26/30) |
| follow_move+pin_value | moneyline | 6-19 | 24.0 | 38.4 | -14.4 | -3.48 | -13.9 |  |  | keep collecting (25/30) |
| pin_value+rlm_quiet | moneyline | 3-14 | 17.6 | 27.7 | -10.1 | -0.5 | -2.9 |  |  | keep collecting (17/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 27.7 | -11.1 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 56-38 | 59.6 | 49.2 | 10.4 | +10.06 | 10.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 88-81 | 52.1 | 49.4 | 2.7 | -5.63 | -3.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 54-55 | 49.5 | 49.7 | -0.2 | -8.43 | -7.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 123-100 | 55.2 | 49.6 | 5.6 | +5.41 | 2.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-5 | 64.3 | 50.6 | 13.7 | +2.65 | 18.9 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 87-81 | 51.8 | 49.4 | 2.3 | -6.53 | -3.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 337-322 | 51.1 | 49.8 | 1.4 | -15.78 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 324-323 | 50.1 | 50.2 | -0.1 | -26.48 | -4.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 50-38 | 56.8 | 50.6 | 6.2 | +7.6 | 8.6 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 128-100 | 56.1 | 49.8 | 6.3 | +12.11 | 5.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 93-86 | 52.0 | 50.4 | 1.6 | -1.34 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 338-323 | 51.1 | 49.8 | 1.4 | -15.65 | -2.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 268-271 | 49.7 | 50.0 | -0.3 | -28.78 | -5.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 64-50 | 56.1 | 50.6 | 5.5 | +8.11 | 7.1 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 191-189 | 50.3 | 49.6 | 0.6 | -23.78 | -6.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 91-85 | 51.7 | 50.3 | 1.4 | -2.28 | -1.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 757-755 | 50.1 | 49.7 | 0.3 | -72.46 | -4.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 66-50 | 56.9 | 50.7 | 6.2 | +9.94 | 8.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 181-176 | 50.7 | 50.1 | 0.6 | -17.25 | -4.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 60-50 | 54.5 | 50.5 | 4.0 | +4.57 | 4.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 271-272 | 49.9 | 50.0 | -0.1 | -27.05 | -5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 23-20 | 53.5 | 50.5 | 2.9 | +0.23 | 0.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 50-38 | 56.8 | 50.6 | 6.2 | +7.6 | 8.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 66-50 | 56.9 | 50.7 | 6.2 | +9.94 | 8.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-14 | 58.8 | 50.1 | 8.7 | +3.46 | 10.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 191-189 | 50.3 | 49.7 | 0.6 | -23.84 | -6.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 93-86 | 52.0 | 50.4 | 1.6 | -1.34 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 321-311 | 50.8 | 49.5 | 1.3 | -19.09 | -3.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 52-52 | 50.0 | 50.0 | -0.0 | -4.82 | -4.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 588-577 | 50.5 | 49.5 | 1.0 | -47.58 | -4.1 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 97-81 | 54.5 | 49.1 | 5.4 | +2.12 | 1.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 587-576 | 50.5 | 49.5 | 1.0 | -47.49 | -4.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 251-259 | 49.2 | 49.8 | -0.6 | -32.35 | -6.3 |  |  | no edge shown yet |
| money_level+pin_value | spread | 197-186 | 51.4 | 49.4 | 2.1 | -15.92 | -4.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 24-20 | 54.5 | 50.5 | 4.1 | +0.6 | 1.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 94-106 | 47.0 | 50.6 | -3.6 | -20.3 | -10.1 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 85-83 | 50.6 | 50.1 | 0.5 | -6.38 | -3.8 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 156-169 | 48.0 | 50.5 | -2.5 | -28.23 | -8.7 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 72-54 | 57.1 | 50.5 | 6.7 | +9.16 | 7.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 154-167 | 48.0 | 50.4 | -2.5 | -28.08 | -8.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 135-129 | 51.1 | 50.9 | 0.2 | -3.75 | -1.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 28-16 | 63.6 | 51.1 | 12.6 | +9.53 | 21.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 50-39 | 56.2 | 50.9 | 5.2 | +6.75 | 7.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 36-23 | 61.0 | 50.3 | 10.8 | +9.52 | 16.1 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 79-88 | 47.3 | 50.8 | -3.5 | -16.3 | -9.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 36-47 | 43.4 | 50.4 | -7.1 | -14.55 | -17.5 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 33-29 | 53.2 | 50.8 | 2.4 | +0.86 | 1.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 35-46 | 43.2 | 50.9 | -7.7 | -13.73 | -16.9 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 49-39 | 55.7 | 50.9 | 4.8 | +5.8 | 6.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 76-71 | 51.7 | 51.1 | 0.6 | -0.43 | -0.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 17-9 | 65.4 | 51.3 | 14.1 | +6.64 | 25.5 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 7-6 | 53.8 | 51.5 | 2.4 | +0.05 | 0.4 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | spread | 18-19 | 48.6 | 51.0 | -2.3 | -3.11 | -8.4 |  |  | no edge shown yet |
| follow_move+money_delta | total | 195-180 | 52.0 | 50.1 | 1.9 | -1.44 | -0.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 439-454 | 49.2 | 50.0 | -0.8 | -56.58 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 437-445 | 49.5 | 50.0 | -0.4 | -49.25 | -5.6 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 787-805 | 49.4 | 50.0 | -0.6 | -87.21 | -5.5 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 126-117 | 51.9 | 49.9 | 1.9 | -5.64 | -2.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 69-55 | 55.6 | 50.0 | 5.7 | +6.36 | 5.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 131-111 | 54.1 | 50.0 | 4.2 | +5.52 | 2.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 477-487 | 49.5 | 50.0 | -0.5 | -51.96 | -5.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 488-489 | 49.9 | 50.0 | -0.1 | -43.93 | -4.5 |  |  | DROP: below break-even |
| money_level+pin_move | total | 267-263 | 50.4 | 50.0 | 0.4 | -21.49 | -4.1 |  |  | no edge shown yet |
| money_level+pin_value | total | 237-214 | 52.5 | 49.9 | 2.6 | -2.88 | -0.6 |  |  | no edge shown yet |
| pin_move+pin_value | total | 214-192 | 52.7 | 50.0 | 2.7 | +0.47 | 0.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 281-296 | 48.7 | 50.1 | -1.4 | -37.18 | -6.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 317-327 | 49.2 | 50.0 | -0.8 | -37.83 | -5.9 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 185-187 | 49.7 | 50.1 | -0.4 | -16.93 | -4.6 |  |  | no edge shown yet |
| money_delta+money_moving | total | 262-242 | 52.0 | 50.1 | 1.9 | -1.94 | -0.4 |  |  | no edge shown yet |
| follow_move+money_level | total | 384-375 | 50.6 | 50.0 | 0.6 | -27.51 | -3.6 |  |  | no edge shown yet |
| follow_move+pin_value | total | 191-161 | 54.3 | 50.0 | 4.3 | +10.85 | 3.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 194-185 | 51.2 | 50.0 | 1.2 | -10.31 | -2.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 197-187 | 51.3 | 50.0 | 1.3 | -9.62 | -2.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 109-91 | 54.5 | 50.0 | 4.5 | +6.27 | 3.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 111-91 | 55.0 | 50.0 | 5.0 | +8.06 | 4.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 89-65 | 57.8 | 50.0 | 7.8 | +14.06 | 9.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 38-20 | 65.5 | 50.0 | 15.5 | +13.96 | 24.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 25-18 | 58.1 | 50.1 | 8.1 | +4.55 | 10.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 81-89 | 47.6 | 50.1 | -2.5 | -14.53 | -8.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 263-239 | 52.4 | 50.1 | 2.3 | +1.97 | 0.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 180-182 | 49.7 | 50.1 | -0.4 | -16.47 | -4.5 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 102-95 | 51.8 | 50.0 | 1.7 | -2.04 | -1.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 134-123 | 52.1 | 50.1 | 2.1 | -0.33 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 319-329 | 49.2 | 50.0 | -0.8 | -37.92 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 384-386 | 49.9 | 50.0 | -0.1 | -35.76 | -4.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 62-60 | 50.8 | 50.1 | 0.7 | -3.38 | -2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 19-13 | 59.4 | 50.0 | 9.3 | +4.03 | 12.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 33-14 | 70.2 | 50.0 | 20.2 | +15.47 | 32.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 151-128 | 54.1 | 50.1 | 4.0 | +10.94 | 3.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 287-241 | 54.4 | 50.1 | 4.3 | +22.2 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 56-42 | 57.1 | 50.1 | 7.1 | +9.45 | 9.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 100-76 | 56.8 | 50.1 | 6.8 | +15.12 | 8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 174-145 | 54.5 | 50.1 | 4.5 | +14.83 | 4.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 279-236 | 54.2 | 50.1 | 4.1 | +19.89 | 3.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 178-149 | 54.4 | 50.1 | 4.3 | +14.52 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 162-134 | 54.7 | 50.1 | 4.6 | +14.79 | 5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 60-44 | 57.7 | 50.1 | 7.6 | +10.44 | 10.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 151-128 | 54.1 | 50.1 | 4.0 | +10.94 | 3.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 178-149 | 54.4 | 50.1 | 4.3 | +14.52 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 66-45 | 59.5 | 50.1 | 9.4 | +14.8 | 13.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 287-241 | 54.4 | 50.1 | 4.3 | +22.2 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 95-75 | 55.9 | 50.1 | 5.8 | +12.3 | 7.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 154-121 | 56.0 | 50.1 | 5.9 | +20.18 | 7.3 |  |  | no edge shown yet |
| money_delta+pin_value | total | 83-57 | 59.3 | 50.1 | 9.2 | +18.15 | 13.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 133-146 | 47.7 | 50.1 | -2.4 | -23.55 | -8.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 79-80 | 49.7 | 50.1 | -0.4 | -7.38 | -4.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 155-150 | 50.8 | 50.1 | 0.7 | -7.33 | -2.4 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 348-518 | 40.2 | -1.2 | -9.1 |  |
| rlm_quiet | close | 3k+ bets | 156-199 | 43.9 | 2.3 | -2.1 |  |
| rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.2 | -1.1 |  |
| rlm_quiet | close | pin $1-2k | 179-248 | 41.9 | -1.9 | -7.8 |  |
| rlm_quiet | close | pin $2k+ | 172-216 | 44.3 | 7.2 | 5.9 |  |
| rlm_quiet | close | pin limit <$1k | 101-88 | 53.4 | 3.6 | 2.7 |  |
| pin_move | close | 1-3k bets | 795-759 | 51.2 | 1.9 | -0.4 |  |
| pin_move | close | 3k+ bets | 337-374 | 47.4 | -2.6 | -7.4 |  |
| pin_move | close | <1k bets | 162-158 | 50.6 | 0.5 | 2.2 |  |
| pin_move | close | pin $1-2k | 602-590 | 50.5 | 0.5 | -1.0 |  |
| pin_move | close | pin $2k+ | 489-507 | 49.1 | 0.1 | -3.5 |  |
| pin_move | close | pin limit <$1k | 203-197 | 50.7 | 0.9 | -1.9 |  |
| money_delta | close | 1-3k bets | 455-564 | 44.7 | 0.6 | -6.3 |  |
| money_delta | close | 3k+ bets | 208-260 | 44.4 | 1.2 | -1.1 |  |
| money_delta | close | <1k bets | 88-133 | 39.8 | -2.9 | -5.8 |  |
| money_delta | close | pin $1-2k | 270-289 | 48.3 | 2.8 | 1.7 |  |
| money_delta | close | pin $2k+ | 204-284 | 41.8 | 1.5 | -5.6 |  |
| money_delta | close | pin limit <$1k | 111-99 | 52.9 | 3.1 | 3.5 |  |
| pin_rlm | close | 1-3k bets | 212-247 | 46.2 | 4.7 | 5.0 |  |
| pin_rlm | close | 3k+ bets | 86-125 | 40.8 | -0.4 | -7.8 |  |
| pin_rlm | close | <1k bets | 44-51 | 46.3 | 5.0 | 16.3 |  |
| pin_rlm | close | pin $1-2k | 152-175 | 46.5 | 2.6 | 4.6 |  |
| pin_rlm | close | pin $2k+ | 111-188 | 37.1 | 2.3 | -5.0 |  |
| pin_rlm | close | pin limit <$1k | 79-60 | 56.8 | 7.4 | 15.5 |  |
| follow_move | close | 1-3k bets | 1281-1206 | 51.5 | 1.3 | -4.5 |  |
| follow_move | close | 3k+ bets | 518-504 | 50.7 | -0.3 | -4.8 |  |
| follow_move | close | <1k bets | 308-272 | 53.1 | 1.6 | -4.5 |  |
| follow_move | close | pin $1-2k | 666-679 | 49.5 | -0.8 | -6.1 |  |
| follow_move | close | pin $2k+ | 611-526 | 53.7 | 2.9 | 0.7 |  |
| follow_move | close | pin limit <$1k | 254-234 | 52.0 | 2.0 | -0.7 |  |
| rlm_ratio | close | 1-3k bets | 313-380 | 45.2 | 2.3 | -2.1 |  |
| rlm_ratio | close | 3k+ bets | 116-148 | 43.9 | 1.4 | -3.8 |  |
| rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.5 | 11.5 |  |
| rlm_ratio | close | pin $1-2k | 184-192 | 48.9 | 4.0 | 4.7 |  |
| rlm_ratio | close | pin $2k+ | 109-154 | 41.4 | 5.0 | -1.0 |  |
| rlm_ratio | close | pin limit <$1k | 98-73 | 57.3 | 7.6 | 10.3 |  |
| money_level | close | 1-3k bets | 1678-1208 | 58.1 | 2.6 | -2.4 |  |
| money_level | close | 3k+ bets | 644-567 | 53.2 | -2.0 | -7.7 |  |
| money_level | close | <1k bets | 376-283 | 57.1 | 0.9 | -8.1 |  |
| money_level | close | pin $1-2k | 804-721 | 52.7 | -0.9 | -6.6 |  |
| money_level | close | pin $2k+ | 753-595 | 55.9 | -1.9 | -7.3 |  |
| money_level | close | pin limit <$1k | 276-283 | 49.4 | -0.8 | -6.4 |  |
| sharp_gap | close | 1-3k bets | 1313-1441 | 47.7 | -0.2 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 533-644 | 45.3 | -2.1 | -7.1 |  |
| sharp_gap | close | <1k bets | 301-320 | 48.5 | -0.0 | -6.2 |  |
| sharp_gap | close | pin $1-2k | 693-766 | 47.5 | -0.8 | -5.1 |  |
| sharp_gap | close | pin $2k+ | 581-718 | 44.7 | -1.3 | -7.0 |  |
| sharp_gap | close | pin limit <$1k | 273-262 | 51.0 | 1.2 | -0.6 |  |
| money_moving | close | 1-3k bets | 1323-1438 | 47.9 | -0.2 | -6.8 |  |
| money_moving | close | 3k+ bets | 536-644 | 45.4 | -2.5 | -8.1 |  |
| money_moving | close | <1k bets | 299-318 | 48.5 | 0.1 | -5.1 |  |
| money_moving | close | pin $1-2k | 692-772 | 47.3 | -1.2 | -5.6 |  |
| money_moving | close | pin $2k+ | 592-708 | 45.5 | -0.7 | -5.9 |  |
| money_moving | close | pin limit <$1k | 268-272 | 49.6 | -0.2 | -3.3 |  |
| pin_value | close | 1-3k bets | 577-527 | 52.3 | 3.7 | 4.1 |  |
| pin_value | close | 3k+ bets | 205-241 | 46.0 | -3.2 | -11.3 |  |
| pin_value | close | <1k bets | 125-107 | 53.9 | 5.6 | 9.6 |  |
| pin_value | close | pin $1-2k | 431-431 | 50.0 | 1.1 | -1.5 |  |
| pin_value | close | pin $2k+ | 261-285 | 47.8 | 0.3 | -1.4 |  |
| pin_value | close | pin limit <$1k | 217-160 | 57.6 | 7.7 | 10.4 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 481-488 | 49.6 | -0.9 | -8.1 |  |
| consensus_gap | close | 3k+ bets | 211-207 | 50.5 | -1.7 | -0.9 |  |
| consensus_gap | close | <1k bets | 106-134 | 44.2 | -4.6 | -15.0 |  |
| consensus_gap | close | pin $1-2k | 243-221 | 52.4 | 1.5 | 5.0 |  |
| consensus_gap | close | pin $2k+ | 249-225 | 52.5 | -1.8 | -1.6 |  |
| consensus_gap | close | pin limit <$1k | 83-73 | 53.2 | 3.3 | 2.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 165-142 | 53.7 | 2.2 | -2.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 329-186 | 63.9 | 4.0 | 3.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 209-250 | 45.5 | -1.9 | -7.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 122-99 | 55.2 | 4.6 | 10.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 175-174 | 50.1 | 3.4 | 3.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 208-255 | 44.9 | -2.1 | -8.2 |  |
| follow_move+money_level | close | 1-3k bets | 764-531 | 59.0 | 3.2 | -1.8 |  |
| follow_move+money_moving | close | 1-3k bets | 692-716 | 49.1 | 0.8 | -4.4 |  |
| follow_move+pin_move | close | 1-3k bets | 579-559 | 50.9 | 1.6 | -1.9 |  |
| follow_move+pin_value | close | 1-3k bets | 204-169 | 54.7 | 5.4 | 6.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 695-717 | 49.2 | 1.0 | -3.9 |  |
| money_level+money_moving | close | 1-3k bets | 900-748 | 54.6 | 1.9 | -2.5 |  |
| money_level+pin_move | close | 1-3k bets | 437-371 | 54.1 | 1.3 | -1.7 |  |
| money_level+pin_value | close | 1-3k bets | 292-236 | 55.3 | 5.4 | 3.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 883-740 | 54.4 | 1.9 | -2.4 |  |
| money_moving+pin_move | close | 1-3k bets | 459-460 | 49.9 | 2.0 | -0.2 |  |
| money_moving+pin_value | close | 1-3k bets | 259-260 | 49.9 | 1.9 | 0.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1276-1395 | 47.8 | -0.1 | -6.4 |  |
| pin_move+pin_value | close | 1-3k bets | 259-229 | 53.1 | 3.6 | 2.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 463-464 | 49.9 | 2.1 | -0.1 |  |
| pin_value+sharp_gap | close | 1-3k bets | 263-267 | 49.6 | 1.7 | -0.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 348-518 | 40.2 | -1.2 | -9.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 191-293 | 39.5 | -1.4 | -8.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 46-93 | 33.1 | -4.9 | -17.7 |  |
| follow_move+money_delta | close | 1-3k bets | 233-276 | 45.8 | 0.9 | -7.5 |  |
| money_delta+money_level | close | 1-3k bets | 145-133 | 52.2 | 4.4 | 5.1 |  |
| money_delta+money_moving | close | 1-3k bets | 334-460 | 42.1 | -0.5 | -9.0 |  |
| money_delta+pin_value | close | 1-3k bets | 100-83 | 54.6 | 7.6 | 12.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 334-456 | 42.3 | -0.3 | -8.6 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 167-179 | 48.3 | 2.9 | -1.4 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 30-47 | 39.0 | 0.8 | 3.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 75-54 | 58.1 | 10.8 | 12.5 |  |
| pin_move+pin_rlm | close | 1-3k bets | 201-201 | 50.0 | 6.8 | 8.6 |  |
| pin_rlm+pin_value | close | 1-3k bets | 58-54 | 51.8 | 5.8 | 12.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 212-247 | 46.2 | 4.7 | 5.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 111-141 | 44.0 | 2.9 | -3.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 207-239 | 46.4 | 4.9 | 5.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 35-50 | 41.2 | 1.9 | -1.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 313-380 | 45.2 | 2.3 | -2.1 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 158-203 | 43.8 | 0.8 | -9.4 |  |
| money_level+rlm_ratio | close | 1-3k bets | 121-105 | 53.5 | 5.4 | 3.7 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 305-369 | 45.3 | 2.3 | -1.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 179-172 | 51.0 | 6.9 | 7.6 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 58-44 | 56.9 | 8.7 | 8.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 313-380 | 45.2 | 2.3 | -2.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 25-62 | 28.7 | -7.6 | -24.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 167-182 | 47.9 | 5.2 | 2.8 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 185-289 | 39.0 | -1.7 | -9.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 176-210 | 45.6 | 2.5 | -1.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 87-126 | 40.8 | 1.4 | -4.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 167-182 | 47.9 | 5.2 | 2.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 158-250 | 38.7 | -0.9 | -7.3 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 102-169 | 37.6 | -3.6 | -19.7 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 49-56 | 46.7 | -0.6 | -0.8 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 87-66 | 56.9 | 1.2 | 0.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 92-115 | 44.4 | -4.6 | 1.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 66-56 | 54.1 | -0.1 | -0.6 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-16 | 40.7 | -1.3 | -8.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 74-72 | 50.7 | 2.8 | 2.0 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 13-13 | 50.0 | 8.3 | 12.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 90-115 | 43.9 | -4.3 | 3.0 |  |
| follow_move+money_moving | close | 3k+ bets | 261-314 | 45.4 | -3.4 | -11.0 |  |
| follow_move+pin_move | close | 3k+ bets | 268-268 | 50.0 | -0.2 | -2.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 76-88 | 46.3 | 4.0 | 3.5 |  |
| follow_move+pin_value | close | 3k+ bets | 79-85 | 48.2 | -1.6 | -9.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 116-148 | 43.9 | 1.4 | -3.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 260-313 | 45.4 | -2.8 | -9.7 |  |
| money_moving+pin_move | close | 3k+ bets | 177-234 | 43.1 | -5.4 | -13.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 83-121 | 40.7 | -0.2 | -7.7 |  |
| money_moving+pin_value | close | 3k+ bets | 98-133 | 42.4 | -6.1 | -15.6 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 111-144 | 43.5 | 1.0 | -4.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 517-624 | 45.3 | -2.3 | -7.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 81-105 | 43.5 | 0.6 | -2.3 |  |
| pin_move+pin_value | close | 3k+ bets | 95-117 | 44.8 | -4.8 | -15.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 76-88 | 46.3 | 2.7 | 1.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 175-237 | 42.5 | -5.7 | -13.7 |  |
| pin_rlm+pin_value | close | 3k+ bets | 21-28 | 42.9 | -4.3 | -18.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 76-88 | 46.3 | 4.0 | 3.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 86-125 | 40.8 | -0.4 | -7.8 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 21-22 | 48.8 | 0.3 | -7.2 |  |
| pin_value+sharp_gap | close | 3k+ bets | 98-133 | 42.4 | -6.2 | -15.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 116-148 | 43.9 | 1.4 | -3.8 |  |
| follow_move+money_delta | close | 3k+ bets | 90-127 | 41.5 | -2.1 | -10.0 |  |
| money_level+money_moving | close | 3k+ bets | 329-345 | 48.8 | -3.7 | -10.5 |  |
| money_level+sharp_gap | close | 3k+ bets | 322-341 | 48.6 | -3.5 | -9.9 |  |
| follow_move+money_level | close | 3k+ bets | 289-246 | 54.0 | -2.3 | -8.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-37 | 49.3 | 2.9 | -0.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 132-112 | 54.1 | -5.4 | -10.7 |  |
| money_level+pin_move | close | 3k+ bets | 169-175 | 49.1 | -5.2 | -12.0 |  |
| money_level+pin_value | close | 3k+ bets | 101-124 | 44.9 | -5.5 | -16.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 18-24 | 42.9 | 1.7 | -6.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 156-199 | 43.9 | 2.3 | -2.1 |  |
| money_delta+money_moving | close | 3k+ bets | 158-206 | 43.4 | 1.1 | 0.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 69-98 | 41.3 | 1.2 | -4.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 87-120 | 42.0 | 0.7 | -5.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 83-120 | 40.9 | -0.7 | -8.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 32-36 | 47.1 | 7.5 | 29.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 46-72 | 39.0 | -1.6 | -8.4 |  |
| money_delta+sharp_gap | close | 3k+ bets | 155-201 | 43.5 | 1.4 | 1.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 87-102 | 46.0 | 3.4 | 3.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 42-60 | 41.2 | 1.1 | -1.7 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 21-29 | 42.0 | -7.0 | -20.1 |  |
| money_delta+money_level | close | 3k+ bets | 58-65 | 47.2 | 1.4 | -5.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-24 | 51.0 | 6.6 | 5.4 |  |
| money_delta+pin_value | close | 3k+ bets | 46-51 | 47.4 | 0.4 | -6.6 |  |
| money_delta+pin_move | close | 3k+ bets | 72-94 | 43.4 | -1.8 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 51-65 | 44.0 | 3.3 | 2.6 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 62-73 | 45.9 | 4.1 | 4.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 196-169 | 53.7 | 0.3 | -9.4 |  |
| money_level+sharp_gap | close | <1k bets | 201-171 | 54.0 | 0.4 | -9.6 |  |
| money_moving+sharp_gap | close | <1k bets | 292-314 | 48.2 | -0.1 | -5.6 |  |
| consensus_gap+money_level | close | <1k bets | 68-51 | 57.1 | -2.9 | -15.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-64 | 40.7 | -6.9 | -16.4 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.6 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-32 | 48.4 | 2.6 | 13.2 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-66 | 40.0 | -7.3 | -17.6 |  |
| money_level+pin_move | close | <1k bets | 83-81 | 50.6 | -3.1 | -9.3 |  |
| money_level+pin_value | close | <1k bets | 53-53 | 50.0 | -0.1 | -6.2 |  |
| money_moving+pin_move | close | <1k bets | 83-89 | 48.3 | 0.4 | 6.3 |  |
| money_moving+pin_value | close | <1k bets | 50-43 | 53.8 | 5.9 | 15.8 |  |
| pin_move+pin_value | close | <1k bets | 54-47 | 53.5 | 3.9 | 4.7 |  |
| pin_move+sharp_gap | close | <1k bets | 83-90 | 48.0 | -0.2 | 3.8 |  |
| pin_value+sharp_gap | close | <1k bets | 49-42 | 53.8 | 5.8 | 16.2 |  |
| follow_move+money_delta | close | <1k bets | 43-59 | 42.2 | -1.1 | -2.7 |  |
| follow_move+money_moving | close | <1k bets | 149-137 | 52.1 | 2.9 | 1.5 |  |
| follow_move+pin_move | close | <1k bets | 110-107 | 50.7 | 0.3 | 3.9 |  |
| follow_move+sharp_gap | close | <1k bets | 149-137 | 52.1 | 2.5 | -0.2 |  |
| money_delta+money_moving | close | <1k bets | 63-104 | 37.7 | -3.2 | -4.0 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.1 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 63-104 | 37.7 | -3.2 | -4.0 |  |
| follow_move+rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.2 | -1.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.5 | 11.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-36 | 41.0 | 0.7 | 5.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-44 | 43.6 | 2.0 | 5.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-47 | 52.0 | 10.6 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.5 | 11.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-41 | 50.0 | 9.7 | 24.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-47 | 51.0 | 9.4 | 22.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-70 | 48.9 | 6.5 | 11.5 |  |
| follow_move+money_level | close | <1k bets | 173-111 | 60.9 | 2.8 | -4.9 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -5.7 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.8 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.4 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 44-51 | 46.3 | 5.0 | 16.3 |  |
| pin_rlm+sharp_gap | close | <1k bets | 44-51 | 46.3 | 5.0 | 16.3 |  |
| money_delta+pin_value | close | <1k bets | 18-13 | 58.1 | 11.4 | 33.2 |  |
| consensus_gap+follow_move | close | <1k bets | 29-27 | 51.8 | -3.8 | -19.4 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.7 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 42-25 | 62.7 | 13.2 | 19.1 |  |
| pin_move+pin_rlm | close | <1k bets | 42-39 | 51.9 | 8.2 | 28.5 |  |
| pin_move+rlm_quiet | close | <1k bets | 36-33 | 52.2 | 7.8 | 34.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.4 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 11-6 | 64.7 | 18.8 | 43.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.9 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.7 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 11.9 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.3 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-31 | 36.7 | -7.7 | -27.3 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.4 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.6 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.5 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.5 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 92-72 | 56.1 | 2.9 | 2.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 109-112 | 49.3 | 0.6 | 6.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 93-79 | 54.1 | 2.0 | 8.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-24 | 46.7 | 5.1 | 23.4 |  |
| consensus_gap+pin_value | close | pin $1-2k | 132-132 | 50.0 | 2.7 | 1.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.2 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 107-110 | 49.3 | 1.1 | 7.8 |  |
| follow_move+money_moving | close | pin $1-2k | 381-413 | 48.0 | -0.8 | -5.1 |  |
| follow_move+pin_move | close | pin $1-2k | 434-448 | 49.2 | -0.7 | -3.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 129-139 | 48.1 | 3.1 | 5.6 |  |
| follow_move+pin_value | close | pin $1-2k | 156-153 | 50.5 | 0.8 | -4.6 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 184-192 | 48.9 | 4.0 | 4.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 386-411 | 48.4 | -0.4 | -4.3 |  |
| money_moving+pin_move | close | pin $1-2k | 338-365 | 48.1 | -0.8 | -2.5 |  |
| money_moving+pin_rlm | close | pin $1-2k | 147-168 | 46.7 | 2.5 | 5.3 |  |
| money_moving+pin_value | close | pin $1-2k | 185-208 | 47.1 | -1.5 | -6.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 180-185 | 49.3 | 4.1 | 5.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 674-748 | 47.4 | -1.0 | -5.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 149-155 | 49.0 | 3.9 | 9.3 |  |
| pin_move+pin_value | close | pin $1-2k | 191-201 | 48.7 | -1.1 | -6.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 141-139 | 50.4 | 4.3 | 9.0 |  |
| pin_move+sharp_gap | close | pin $1-2k | 342-370 | 48.0 | -0.6 | -2.6 |  |
| pin_rlm+pin_value | close | pin $1-2k | 39-45 | 46.4 | -1.9 | -7.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 129-139 | 48.1 | 3.1 | 5.6 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 152-175 | 46.5 | 2.6 | 4.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 42-39 | 51.9 | 2.7 | -1.4 |  |
| pin_value+sharp_gap | close | pin $1-2k | 185-204 | 47.6 | -1.0 | -5.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 184-192 | 48.9 | 4.0 | 4.7 |  |
| follow_move+money_level | close | pin $1-2k | 392-338 | 53.7 | -0.2 | -5.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 72-61 | 54.1 | 6.5 | 5.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 440-445 | 49.7 | -1.6 | -8.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 12-20 | 37.5 | -4.4 | -15.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 179-248 | 41.9 | -1.9 | -7.8 |  |
| money_level+money_moving | close | pin $1-2k | 443-450 | 49.6 | -1.8 | -8.4 |  |
| consensus_gap+money_level | close | pin $1-2k | 150-113 | 57.0 | 0.4 | -2.6 |  |
| money_level+pin_value | close | pin $1-2k | 213-198 | 51.8 | 1.9 | -3.2 |  |
| money_level+pin_move | close | pin $1-2k | 324-307 | 51.3 | -1.1 | -6.2 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 107-136 | 44.0 | 0.4 | 1.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 125-153 | 45.0 | -0.3 | 0.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 66-91 | 42.0 | -1.5 | 1.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 89-115 | 43.6 | 0.8 | 2.5 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 108-137 | 44.1 | 0.4 | 0.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 51-46 | 52.6 | 6.4 | 3.1 |  |
| follow_move+money_delta | close | pin $1-2k | 140-159 | 46.8 | 1.2 | -3.8 |  |
| money_delta+money_moving | close | pin $1-2k | 195-231 | 45.8 | 1.7 | -0.3 |  |
| money_delta+pin_move | close | pin $1-2k | 132-135 | 49.4 | 2.9 | 3.1 |  |
| money_delta+pin_rlm | close | pin $1-2k | 88-100 | 46.8 | 3.7 | 3.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 99-109 | 47.6 | 3.4 | 0.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 195-228 | 46.1 | 1.9 | 0.4 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 84-79 | 51.5 | 3.8 | 0.3 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-34 | 49.3 | 7.9 | 30.9 |  |
| money_delta+pin_value | close | pin $1-2k | 83-74 | 52.9 | 4.6 | 6.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 57-93 | 38.0 | -4.6 | -15.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 34-57 | 37.4 | -11.6 | -28.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 86-60 | 58.9 | 1.2 | -2.8 |  |
| consensus_gap+money_delta | close | pin $2k+ | 21-47 | 30.9 | -4.3 | -29.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 167-114 | 59.4 | -4.9 | -8.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 90-133 | 40.4 | -7.8 | -10.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 79-72 | 52.3 | -0.7 | -3.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 86-92 | 48.3 | 3.5 | 7.0 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.8 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 90-137 | 39.6 | -8.3 | -10.8 |  |
| follow_move+money_delta | close | pin $2k+ | 85-116 | 42.3 | 2.1 | -5.5 |  |
| follow_move+money_level | close | pin $2k+ | 341-228 | 59.9 | 0.4 | -3.2 |  |
| follow_move+money_moving | close | pin $2k+ | 280-304 | 47.9 | 1.2 | -3.6 |  |
| follow_move+pin_move | close | pin $2k+ | 383-350 | 52.3 | 2.9 | 2.1 |  |
| follow_move+pin_value | close | pin $2k+ | 79-71 | 52.7 | 4.3 | 5.8 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 109-154 | 41.4 | 5.0 | -1.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 274-305 | 47.3 | 0.8 | -4.1 |  |
| money_delta+money_level | close | pin $2k+ | 56-52 | 51.9 | 7.2 | 4.9 |  |
| money_delta+money_moving | close | pin $2k+ | 149-227 | 39.6 | 1.6 | -5.8 |  |
| money_delta+pin_move | close | pin $2k+ | 79-124 | 38.9 | -2.3 | -12.4 |  |
| money_delta+pin_value | close | pin $2k+ | 46-58 | 44.2 | 0.4 | -4.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 52-81 | 39.1 | 2.7 | -5.4 |  |
| money_delta+sharp_gap | close | pin $2k+ | 147-225 | 39.5 | 1.4 | -5.9 |  |
| money_level+money_moving | close | pin $2k+ | 392-376 | 51.0 | -2.0 | -7.2 |  |
| money_level+pin_move | close | pin $2k+ | 254-212 | 54.5 | -1.4 | -5.0 |  |
| money_level+pin_value | close | pin $2k+ | 118-125 | 48.6 | -1.7 | -9.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 37-36 | 50.7 | 5.8 | 2.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 386-381 | 50.3 | -2.6 | -7.9 |  |
| money_moving+pin_move | close | pin $2k+ | 250-292 | 46.1 | -0.1 | -5.2 |  |
| money_moving+pin_value | close | pin $2k+ | 127-155 | 45.0 | -1.5 | -3.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 109-152 | 41.8 | 5.3 | -0.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 574-701 | 45.0 | -1.0 | -6.3 |  |
| pin_move+pin_value | close | pin $2k+ | 118-121 | 49.4 | 0.6 | -5.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 87-105 | 45.3 | 7.5 | 8.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 247-296 | 45.5 | -0.7 | -5.9 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 14-17 | 45.2 | 1.3 | -12.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 127-160 | 44.3 | -2.4 | -4.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 109-154 | 41.4 | 5.0 | -1.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-41 | 25.5 | -8.4 | -30.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-23 | 34.3 | -0.1 | -26.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 88-119 | 42.5 | 7.0 | 4.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 172-216 | 44.3 | 7.2 | 5.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 111-185 | 37.5 | 2.9 | -4.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 84-125 | 40.2 | 5.8 | 0.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 97-130 | 42.7 | 6.1 | 4.0 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 123-144 | 46.1 | 7.6 | 8.7 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 54-90 | 37.5 | 5.5 | 2.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 88-119 | 42.5 | 7.0 | 4.5 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 111-188 | 37.1 | 2.3 | -5.0 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 64-106 | 37.6 | 5.5 | -0.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 83-125 | 39.9 | 5.3 | -0.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 55-107 | 34.0 | -0.5 | -12.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 36-26 | 58.1 | 14.4 | 16.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 20-31 | 39.2 | -1.0 | -5.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 48-77 | 38.4 | 2.0 | -7.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 17-21 | 44.7 | 1.1 | 11.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 60-63 | 48.8 | -1.0 | -6.3 |  |
| money_level+money_moving | close | pin limit <$1k | 142-153 | 48.1 | -1.8 | -8.1 |  |
| money_level+sharp_gap | close | pin limit <$1k | 140-146 | 49.0 | -1.0 | -6.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 256-249 | 50.7 | 0.9 | -1.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 44-44 | 50.0 | -0.3 | -7.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 31-25 | 55.4 | 6.3 | 12.5 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 62-54 | 53.4 | 4.0 | 4.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 157-153 | 50.6 | 0.8 | -2.9 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 164-152 | 51.9 | 2.0 | -0.5 |  |
| money_level+pin_move | close | pin limit <$1k | 111-111 | 50.0 | -0.0 | -4.8 |  |
| money_level+pin_value | close | pin limit <$1k | 115-91 | 55.8 | 5.9 | 5.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 99-72 | 57.9 | 7.9 | 12.5 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 34-19 | 64.2 | 14.5 | 19.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 40-40 | 50.0 | 1.0 | 0.4 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 42-42 | 50.0 | 0.9 | 0.0 |  |
| follow_move+money_level | close | pin limit <$1k | 127-125 | 50.4 | 0.2 | -4.4 |  |
| follow_move+pin_move | close | pin limit <$1k | 140-139 | 50.2 | 0.3 | -4.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 90-56 | 61.6 | 11.6 | 17.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 131-129 | 50.4 | 0.5 | -1.9 |  |
| money_moving+pin_value | close | pin limit <$1k | 95-74 | 56.2 | 6.4 | 9.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 132-128 | 50.8 | 0.9 | -1.2 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 98-79 | 55.4 | 5.5 | 7.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 101-88 | 53.4 | 3.6 | 2.7 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 67-53 | 55.8 | 6.1 | 7.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 90-84 | 51.7 | 2.0 | 1.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-10 | 58.3 | 10.2 | 29.5 |  |
| money_delta+money_level | close | pin limit <$1k | 31-34 | 47.7 | -2.3 | -8.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 35-15 | 70.0 | 20.4 | 42.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 89-82 | 52.0 | 2.3 | 2.4 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 50-53 | 48.5 | -1.0 | -2.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 10-5 | 66.7 | 19.6 | 56.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 39-34 | 53.4 | 4.2 | 8.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 76-58 | 56.7 | 7.3 | 15.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 78-60 | 56.5 | 6.9 | 11.7 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 31-12 | 72.1 | 22.5 | 48.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 79-60 | 56.8 | 7.4 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 10-4 | 71.4 | 22.9 | 36.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 32-15 | 68.1 | 18.0 | 30.3 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 29-27 | 51.8 | 2.4 | -0.3 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 51-48 | 51.5 | 1.8 | -0.9 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 60-47 | 56.1 | 6.4 | 7.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 98-73 | 57.3 | 7.6 | 10.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 49-43 | 53.3 | 3.6 | 2.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 61-52 | 54.0 | 4.2 | 3.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 92-70 | 56.8 | 7.1 | 9.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 61-49 | 55.5 | 5.8 | 6.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 31-23 | 57.4 | 8.1 | 10.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 60-47 | 56.1 | 6.4 | 7.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 58-41 | 58.6 | 8.9 | 12.5 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 98-73 | 57.3 | 7.6 | 10.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 26-21 | 55.3 | 5.2 | 6.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 33-27 | 55.0 | 5.3 | 6.4 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 32-13 | 71.1 | 21.0 | 36.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 10-6 | 62.5 | 13.9 | 19.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.9 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 4-9 | 30.8 | -10.1 | -9.9 | -0.09 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.5 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 66-82 | 44.6 | 7.8 | 19.3 | 0.42 |
| rlm_quiet | early | pin $1-2k | 5-10 | 33.3 | -1.8 | -2.6 | -0.43 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 1-4 | 20.0 | -34.4 | -63.1 | 0.34 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.0 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 21-34 | 38.2 | -11.7 | -26.4 | 0.28 |
| pin_move | early | pin $1-2k | 7-19 | 26.9 | -23.7 | -45.1 | 0.52 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.9 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 15-23 | 39.5 | -11.0 | -26.1 | 0.36 |
| money_delta | early | 1-3k bets | 2-2 | 50.0 | 5.6 | -7.4 | -0.43 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 13-13 | 50.0 | 12.0 | 32.3 | 1.03 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.4 | 88.6 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.8 | -72.5 | -0.29 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 33-24 | 57.9 | 6.9 | 4.7 | 0.18 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.3 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1135-986 | 53.5 | 2.9 | -1.5 | 0.13 |
| follow_move | early | pin $1-2k | 55-44 | 55.6 | 6.2 | 6.0 | -0.44 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.4 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 87-72 | 54.7 | 5.3 | 3.9 | -0.03 |
| rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 26.0 | 75.0 | -0.12 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 42-39 | 51.9 | 14.5 | 41.7 | 0.55 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.5 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 11-4 | 73.3 | 32.2 | 47.4 | 0.51 |
| money_level | early | 1-3k bets | 38-23 | 62.3 | 6.5 | 3.0 | 0.3 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.3 | -7.7 | -0.39 |
| money_level | early | <1k bets | 272-183 | 59.8 | 1.0 | -4.9 | -0.15 |
| money_level | early | pin $1-2k | 30-17 | 63.8 | 1.7 | 0.4 | -0.01 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.6 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 39-36 | 52.0 | 0.9 | -3.3 | 0.41 |
| sharp_gap | early | 1-3k bets | 33-28 | 54.1 | 6.8 | 14.3 | -0.03 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.4 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 222-195 | 53.2 | 4.7 | 7.6 | 0.26 |
| sharp_gap | early | pin $1-2k | 21-24 | 46.7 | -6.5 | -14.8 | -0.23 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -5.9 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 40-28 | 58.8 | 11.4 | 19.7 | 0.19 |
| money_moving | early | 1-3k bets | 29-15 | 65.9 | 15.4 | 25.8 | 0.26 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.3 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 163-138 | 54.2 | 4.0 | 6.2 | 0.24 |
| money_moving | early | pin $1-2k | 12-16 | 42.9 | -11.9 | -32.6 | 0.29 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.5 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 38-14 | 73.1 | 24.0 | 47.5 | 0.5 |
| pin_value | early | 1-3k bets | 15-13 | 53.6 | 4.8 | 0.6 | -0.11 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.1 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 73-81 | 47.4 | -1.8 | -10.4 | 0.13 |
| pin_value | early | pin $1-2k | 23-38 | 37.7 | -10.2 | -29.3 | 0.22 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 66-58 | 53.2 | 3.5 | 0.7 | 0.04 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.3 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 12-19 | 38.7 | -8.4 | -19.9 | 0.19 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.1 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 555-593 | 48.3 | -2.6 | -9.9 | 0.42 |
| consensus_gap | early | pin $1-2k | 30-33 | 47.6 | -2.3 | -11.4 | 0.37 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.1 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 37-49 | 43.0 | -8.8 | -18.5 | 0.28 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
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
| consensus_gap+follow_move | early | 1-3k bets | 8-6 | 57.1 | 8.4 | -2.7 | 0.7 |
| consensus_gap+pin_value | early | 1-3k bets | 8-5 | 61.5 | 14.6 | 14.3 | 0.23 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.1 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 9-8 | 52.9 | 5.1 | -1.0 | -0.24 |
| follow_move+rlm_quiet | early | 1-3k bets | 4-9 | 30.8 | -10.1 | -9.9 | -0.09 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -18.8 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 7-7 | 50.0 | -7.1 | -20.9 | 0.51 |
| consensus_gap+sharp_gap | early | 1-3k bets | 6-8 | 42.9 | 3.0 | 11.4 | -0.01 |
| follow_move+money_level | early | 1-3k bets | 24-12 | 66.7 | 11.0 | 6.8 | 0.39 |
| follow_move+sharp_gap | early | 1-3k bets | 18-11 | 62.1 | 13.2 | 26.2 | 0.11 |
| follow_move+rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 26.0 | 75.0 | -0.12 |
| money_level+rlm_ratio | early | 1-3k bets | 5-1 | 83.3 | 32.3 | 60.3 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 7-3 | 70.0 | 26.0 | 75.0 | -0.12 |
| follow_move+money_moving | early | 1-3k bets | 16-5 | 76.2 | 24.6 | 29.2 | 0.34 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.8 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 7-6 | 53.8 | 11.3 | 34.3 | 0.06 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.7 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.5 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.7 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | 3.4 | 57.6 | -0.24 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.2 | -6.5 | 0.65 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.1 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.6 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -30.5 | -53.8 | 0.68 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.7 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.7 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.1 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.1 | -38.4 | 0.9 |
| money_moving+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.1 | -38.4 | 0.9 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.3 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.3 | -100.0 | 1.7 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.5 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -24.9 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.8 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.1 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.1 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 24.8 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.0 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 39.9 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.0 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -27.7 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 88-75 | 54.0 | -0.7 | -1.0 | 1.0 |
| consensus_gap+money_level | early | <1k bets | 66-45 | 59.5 | -5.3 | -9.0 | 0.03 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 131-63 | 67.5 | 7.5 | 0.5 | 0.16 |
| follow_move+sharp_gap | early | <1k bets | 111-69 | 61.7 | 12.7 | 22.5 | 0.52 |
| money_level+sharp_gap | early | <1k bets | 152-99 | 60.6 | 4.9 | 1.1 | 0.08 |
| follow_move+money_moving | early | <1k bets | 81-58 | 58.3 | 7.5 | 18.1 | 0.54 |
| money_level+money_moving | early | <1k bets | 96-63 | 60.4 | 3.8 | 0.3 | 0.08 |
| money_moving+sharp_gap | early | <1k bets | 102-85 | 54.5 | 6.9 | 16.8 | 0.39 |
| consensus_gap+money_moving | early | <1k bets | 26-27 | 49.1 | -2.1 | -4.0 | 0.6 |
| follow_move+money_delta | early | <1k bets | 6-7 | 46.2 | 8.1 | 29.3 | 1.32 |
| money_delta+money_level | early | <1k bets | 5-5 | 50.0 | 8.9 | 45.7 | 1.46 |
| money_delta+money_moving | early | <1k bets | 12-13 | 48.0 | 10.4 | 30.0 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 11-11 | 50.0 | 13.1 | 39.0 | 1.21 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.0 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 66-82 | 44.6 | 7.8 | 19.3 | 0.42 |
| money_moving+rlm_quiet | early | <1k bets | 24-27 | 47.1 | 8.9 | 46.6 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 32-31 | 50.8 | 13.9 | 48.2 | 0.2 |
| follow_move+rlm_ratio | early | <1k bets | 42-39 | 51.9 | 14.5 | 41.7 | 0.55 |
| rlm_quiet+rlm_ratio | early | <1k bets | 28-24 | 53.8 | 18.0 | 64.8 | 0.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 42-39 | 51.9 | 14.5 | 41.7 | 0.55 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.1 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-16 | 42.9 | -6.1 | -14.4 | 0.48 |
| consensus_gap+pin_value | early | <1k bets | 28-37 | 43.1 | -4.5 | -19.4 | 0.26 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.0 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.2 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-7 | 36.4 | -13.4 | -36.5 | 0.22 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.7 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 11.1 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.5 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.6 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.7 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.7 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.6 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.8 | -72.5 | -0.29 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.0 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 1.9 | 1.8 | 0.91 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.8 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.1 | -6.5 | 1.52 |
| money_moving+rlm_ratio | early | <1k bets | 21-18 | 53.8 | 16.4 | 73.3 | 1.12 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.3 | -65.2 | 0.37 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.2 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.7 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.6 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-4 | 42.9 | 11.9 | 47.9 | 0.49 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.4 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.7 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 10-5 | 66.7 | 3.9 | 11.4 | 0.19 |
| consensus_gap+money_moving | early | pin $1-2k | 3-3 | 50.0 | -6.7 | -3.0 | 0.25 |
| consensus_gap+pin_value | early | pin $1-2k | 11-13 | 45.8 | 1.6 | -15.5 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 5-10 | 33.3 | -1.8 | -2.6 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.5 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 10-9 | 52.6 | -1.9 | 3.8 | -0.72 |
| money_level+money_moving | early | pin $1-2k | 11-10 | 52.4 | -8.0 | -19.5 | 0.21 |
| money_level+pin_value | early | pin $1-2k | 3-6 | 33.3 | -18.4 | -37.9 | 0.63 |
| money_moving+pin_value | early | pin $1-2k | 2-5 | 28.6 | -24.9 | -47.4 | 0.81 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -12.6 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -18.8 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -12.5 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -39.9 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 18-13 | 58.1 | -2.7 | -7.7 | -0.16 |
| money_moving+sharp_gap | early | pin $1-2k | 6-12 | 33.3 | -21.6 | -47.5 | 0.3 |
| pin_value+sharp_gap | early | pin $1-2k | 2-7 | 22.2 | -28.0 | -58.3 | -0.01 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -4.0 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.4 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.1 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.1 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 14-7 | 66.7 | 3.4 | 2.1 | -0.19 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.2 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 5-4 | 55.6 | -3.9 | -20.1 | -0.1 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 6-5 | 54.5 | 0.7 | -7.9 | -0.77 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.7 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 3-3 | 50.0 | 0.7 | -10.9 | 0.1 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.0 | -59.1 | 0.33 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.3 | -100.0 | 1.6 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.3 | -33.3 | 0.09 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -14.0 | -24.2 | 0.34 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -38.8 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.5 | -73.6 | 0.31 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -38.4 | 0.9 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.1 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.2 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 5.0 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.7 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -27.7 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -27.7 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.4 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.7 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -27.7 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.1 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -27.7 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -27.7 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.9 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 22-10 | 68.8 | 18.8 | 27.7 | 0.63 |
| money_level+sharp_gap | early | pin limit <$1k | 30-23 | 56.6 | 7.9 | 5.6 | 0.35 |
| money_moving+sharp_gap | early | pin limit <$1k | 26-9 | 74.3 | 27.5 | 56.3 | 0.36 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.2 | 23.7 | 0.39 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.1 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-8 | 65.2 | 15.3 | 23.5 | 0.13 |
| consensus_gap+follow_move | early | pin limit <$1k | 9-10 | 47.4 | -5.3 | -14.9 | 0.43 |
| consensus_gap+money_level | early | pin limit <$1k | 8-7 | 53.3 | -2.3 | -9.1 | 0.35 |
| consensus_gap+pin_value | early | pin limit <$1k | 25-29 | 46.3 | -2.6 | -13.0 | 0.3 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 20.7 | 59.1 | 0.83 |
| follow_move+money_level | early | pin limit <$1k | 20-17 | 54.1 | 3.7 | 0.5 | 0.35 |
| follow_move+pin_value | early | pin limit <$1k | 23-17 | 57.5 | 7.9 | 8.8 | -0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 20-13 | 60.6 | 14.2 | 16.7 | 0.24 |
| follow_move+rlm_ratio | early | pin limit <$1k | 11-4 | 73.3 | 32.2 | 47.4 | 0.51 |
| money_level+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 35.5 | 49.7 | 0.61 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 11-4 | 73.3 | 32.2 | 47.4 | 0.51 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 11-3 | 78.6 | 28.9 | 73.1 | 0.69 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.0 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 18-8 | 69.2 | 21.2 | 31.0 | 0.64 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.7 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-3 | 62.5 | 20.8 | 24.3 | -0.07 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 11.2 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.5 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.8 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-11 | 47.6 | -2.1 | -12.0 | 0.64 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.3 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-7 | 30.0 | -19.9 | -49.6 | 0.34 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -18.2 | -55.3 | 0.54 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 22.3 | -3.7 | 0.25 |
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
| rlm_quiet | close | 1-3k bets | 229-345 | 39.9 | -1.3 | -9.7 |  |
| rlm_quiet | close | 3k+ bets | 110-137 | 44.5 | 3.2 | -0.5 |  |
| rlm_quiet | close | <1k bets | 60-77 | 43.8 | 2.1 | 0.8 |  |
| rlm_quiet | close | pin $1-2k | 132-163 | 44.7 | 0.8 | -2.7 |  |
| rlm_quiet | close | pin $2k+ | 117-151 | 43.7 | 6.6 | 9.0 |  |
| rlm_quiet | close | pin limit <$1k | 64-51 | 55.7 | 6.0 | 7.2 |  |
| pin_move | close | 1-3k bets | 483-443 | 52.2 | 3.2 | 1.5 |  |
| pin_move | close | 3k+ bets | 215-245 | 46.7 | -3.4 | -8.1 |  |
| pin_move | close | <1k bets | 95-86 | 52.5 | 2.6 | 9.5 |  |
| pin_move | close | pin $1-2k | 367-352 | 51.0 | 1.3 | 0.1 |  |
| pin_move | close | pin $2k+ | 312-313 | 49.9 | 1.0 | -0.3 |  |
| pin_move | close | pin limit <$1k | 114-112 | 50.4 | 0.5 | -3.6 |  |
| money_delta | close | 1-3k bets | 253-304 | 45.4 | 1.8 | -5.4 |  |
| money_delta | close | 3k+ bets | 127-150 | 45.8 | 2.4 | -0.8 |  |
| money_delta | close | <1k bets | 49-71 | 40.8 | -2.1 | 7.7 |  |
| money_delta | close | pin $1-2k | 154-171 | 47.4 | 2.2 | 0.5 |  |
| money_delta | close | pin $2k+ | 121-167 | 42.0 | 2.2 | -1.5 |  |
| money_delta | close | pin limit <$1k | 61-45 | 57.5 | 7.9 | 10.5 |  |
| pin_rlm | close | 1-3k bets | 124-150 | 45.3 | 4.3 | -2.4 |  |
| pin_rlm | close | 3k+ bets | 54-77 | 41.2 | 0.8 | -5.0 |  |
| pin_rlm | close | <1k bets | 23-29 | 44.2 | 2.7 | 22.8 |  |
| pin_rlm | close | pin $1-2k | 91-107 | 46.0 | 2.2 | 1.7 |  |
| pin_rlm | close | pin $2k+ | 72-118 | 37.9 | 3.1 | -4.6 |  |
| pin_rlm | close | pin limit <$1k | 38-31 | 55.1 | 5.5 | 6.0 |  |
| follow_move | close | 1-3k bets | 726-721 | 50.2 | 1.0 | -4.5 |  |
| follow_move | close | 3k+ bets | 325-324 | 50.1 | -0.4 | -4.9 |  |
| follow_move | close | <1k bets | 184-161 | 53.3 | 3.0 | 0.2 |  |
| follow_move | close | pin $1-2k | 404-390 | 50.9 | 1.2 | -2.3 |  |
| follow_move | close | pin $2k+ | 387-340 | 53.2 | 3.1 | 3.0 |  |
| follow_move | close | pin limit <$1k | 146-129 | 53.1 | 3.0 | 1.3 |  |
| rlm_ratio | close | 1-3k bets | 185-224 | 45.2 | 3.6 | -1.5 |  |
| rlm_ratio | close | 3k+ bets | 67-102 | 39.6 | -1.8 | -13.0 |  |
| rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.2 | 18.1 |  |
| rlm_ratio | close | pin $1-2k | 114-117 | 49.4 | 5.4 | 6.9 |  |
| rlm_ratio | close | pin $2k+ | 69-100 | 40.8 | 5.3 | 1.5 |  |
| rlm_ratio | close | pin limit <$1k | 54-39 | 58.1 | 8.4 | 11.5 |  |
| money_level | close | 1-3k bets | 973-705 | 58.0 | 2.4 | -2.6 |  |
| money_level | close | 3k+ bets | 397-371 | 51.7 | -3.6 | -10.3 |  |
| money_level | close | <1k bets | 227-159 | 58.8 | 2.4 | -4.9 |  |
| money_level | close | pin $1-2k | 479-438 | 52.2 | -1.2 | -7.8 |  |
| money_level | close | pin $2k+ | 468-373 | 55.6 | -2.3 | -7.3 |  |
| money_level | close | pin limit <$1k | 149-161 | 48.1 | -2.2 | -9.0 |  |
| sharp_gap | close | 1-3k bets | 781-811 | 49.1 | 0.9 | -5.8 |  |
| sharp_gap | close | 3k+ bets | 319-424 | 42.9 | -4.5 | -13.7 |  |
| sharp_gap | close | <1k bets | 184-177 | 51.0 | 2.2 | 0.9 |  |
| sharp_gap | close | pin $1-2k | 412-457 | 47.4 | -0.6 | -5.0 |  |
| sharp_gap | close | pin $2k+ | 354-455 | 43.8 | -2.2 | -9.1 |  |
| sharp_gap | close | pin limit <$1k | 154-140 | 52.4 | 2.5 | 0.2 |  |
| money_moving | close | 1-3k bets | 788-809 | 49.3 | 1.1 | -5.4 |  |
| money_moving | close | 3k+ bets | 323-422 | 43.4 | -4.7 | -14.4 |  |
| money_moving | close | <1k bets | 184-175 | 51.3 | 2.5 | 1.9 |  |
| money_moving | close | pin $1-2k | 415-458 | 47.5 | -0.6 | -5.1 |  |
| money_moving | close | pin $2k+ | 364-447 | 44.9 | -1.3 | -7.5 |  |
| money_moving | close | pin limit <$1k | 155-143 | 52.0 | 2.1 | -0.5 |  |
| pin_value | close | 1-3k bets | 355-292 | 54.9 | 5.8 | 7.2 |  |
| pin_value | close | 3k+ bets | 121-155 | 43.8 | -5.7 | -16.1 |  |
| pin_value | close | <1k bets | 69-62 | 52.7 | 3.6 | 8.4 |  |
| pin_value | close | pin $1-2k | 264-243 | 52.1 | 2.8 | 0.9 |  |
| pin_value | close | pin $2k+ | 160-171 | 48.3 | -0.1 | -1.3 |  |
| pin_value | close | pin limit <$1k | 123-96 | 56.2 | 6.1 | 6.6 |  |
| consensus_gap | close | 1-3k bets | 269-208 | 56.4 | 3.2 | -3.3 |  |
| consensus_gap | close | 3k+ bets | 129-110 | 54.0 | -1.5 | -4.8 |  |
| consensus_gap | close | <1k bets | 66-56 | 54.1 | 0.6 | 0.2 |  |
| consensus_gap | close | pin $1-2k | 132-100 | 56.9 | 4.2 | 10.8 |  |
| consensus_gap | close | pin $2k+ | 165-116 | 58.7 | 1.0 | 2.9 |  |
| consensus_gap | close | pin limit <$1k | 32-30 | 51.6 | 2.3 | -1.9 |  |
| follow_move+pin_move | close | 1-3k bets | 353-333 | 51.5 | 2.6 | 0.0 |  |
| money_delta+money_moving | close | 1-3k bets | 192-250 | 43.4 | 1.3 | -7.2 |  |
| money_delta+sharp_gap | close | 1-3k bets | 193-248 | 43.8 | 1.6 | -6.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 768-794 | 49.2 | 1.0 | -5.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 187-89 | 67.8 | 6.8 | 4.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 229-345 | 39.9 | -1.3 | -9.7 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 122-140 | 46.6 | 3.8 | 0.6 |  |
| consensus_gap+follow_move | close | 1-3k bets | 76-62 | 55.1 | 3.8 | -3.7 |  |
| follow_move+money_level | close | 1-3k bets | 390-277 | 58.5 | 3.0 | -0.8 |  |
| money_level+money_moving | close | 1-3k bets | 517-411 | 55.7 | 2.8 | -1.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 510-409 | 55.5 | 2.6 | -2.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 110-97 | 53.1 | 2.7 | -3.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 67-43 | 60.9 | 10.4 | 19.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 87-73 | 54.4 | 6.5 | 8.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 111-99 | 52.9 | 2.7 | -4.1 |  |
| follow_move+money_moving | close | 1-3k bets | 385-395 | 49.4 | 1.8 | -2.7 |  |
| follow_move+pin_value | close | 1-3k bets | 129-92 | 58.4 | 8.5 | 14.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 387-398 | 49.3 | 1.8 | -2.9 |  |
| money_level+pin_move | close | 1-3k bets | 243-194 | 55.6 | 2.7 | 0.7 |  |
| money_level+pin_value | close | 1-3k bets | 180-135 | 57.1 | 7.0 | 6.7 |  |
| money_moving+pin_move | close | 1-3k bets | 264-247 | 51.7 | 4.4 | 2.4 |  |
| money_moving+pin_value | close | 1-3k bets | 157-138 | 53.2 | 4.8 | 5.3 |  |
| pin_move+pin_value | close | 1-3k bets | 158-128 | 55.2 | 5.4 | 4.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 261-252 | 50.9 | 3.8 | 0.9 |  |
| pin_value+sharp_gap | close | 1-3k bets | 159-142 | 52.8 | 4.3 | 4.4 |  |
| follow_move+money_delta | close | 1-3k bets | 137-164 | 45.5 | 2.1 | -6.9 |  |
| money_delta+pin_move | close | 1-3k bets | 96-95 | 50.3 | 6.5 | -0.9 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 71-114 | 38.4 | -1.9 | -17.9 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 185-224 | 45.2 | 3.6 | -1.5 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 128-183 | 41.2 | 0.9 | -5.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 183-218 | 45.6 | 3.9 | -0.5 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 106-162 | 39.6 | 0.2 | -7.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 127-187 | 40.4 | 0.1 | -7.6 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 185-224 | 45.2 | 3.6 | -1.5 |  |
| money_delta+money_level | close | 1-3k bets | 70-58 | 54.7 | 7.1 | 7.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 13-32 | 28.9 | -7.9 | -40.4 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 16-20 | 44.4 | 6.9 | -9.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 92-125 | 42.4 | 1.4 | -10.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 13-18 | 41.9 | 3.1 | -9.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 36-24 | 60.0 | 13.5 | 16.7 |  |
| money_moving+pin_rlm | close | 1-3k bets | 124-145 | 46.1 | 5.0 | -0.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 124-150 | 45.3 | 4.3 | -2.4 |  |
| money_level+rlm_ratio | close | 1-3k bets | 62-48 | 56.4 | 9.7 | 9.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 20-25 | 44.4 | 5.5 | -1.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 104-110 | 48.6 | 7.1 | 6.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 62-84 | 42.5 | 2.7 | -14.7 |  |
| pin_move+pin_rlm | close | 1-3k bets | 121-121 | 50.0 | 7.6 | 6.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 111-104 | 51.6 | 8.5 | 10.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 62-84 | 42.5 | 3.0 | -0.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 104-110 | 48.6 | 7.1 | 6.2 |  |
| money_delta+pin_value | close | 1-3k bets | 55-37 | 59.8 | 13.3 | 25.5 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 35-35 | 50.0 | 1.9 | 9.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 33-22 | 60.0 | 11.8 | 14.5 |  |
| pin_rlm+pin_value | close | 1-3k bets | 29-30 | 49.2 | 3.4 | -4.6 |  |
| money_level+money_moving | close | 3k+ bets | 186-224 | 45.4 | -7.4 | -17.4 |  |
| money_level+sharp_gap | close | 3k+ bets | 180-223 | 44.7 | -7.5 | -17.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 311-412 | 43.0 | -4.6 | -14.3 |  |
| follow_move+money_delta | close | 3k+ bets | 51-79 | 39.2 | -3.5 | -13.6 |  |
| follow_move+money_level | close | 3k+ bets | 169-155 | 52.2 | -4.3 | -11.9 |  |
| follow_move+money_moving | close | 3k+ bets | 157-206 | 43.3 | -5.3 | -16.0 |  |
| follow_move+pin_move | close | 3k+ bets | 175-175 | 50.0 | -0.3 | -2.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 46-55 | 45.5 | 4.6 | 2.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 67-102 | 39.6 | -1.8 | -13.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 154-206 | 42.8 | -5.1 | -15.2 |  |
| money_delta+money_level | close | 3k+ bets | 27-43 | 38.6 | -7.1 | -23.5 |  |
| money_delta+money_moving | close | 3k+ bets | 96-122 | 44.0 | 1.6 | -1.7 |  |
| money_delta+pin_move | close | 3k+ bets | 37-51 | 42.0 | -3.0 | -3.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 30-37 | 44.8 | 4.9 | 10.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 33-48 | 40.7 | 0.3 | -5.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 95-120 | 44.2 | 1.9 | -1.2 |  |
| money_level+pin_move | close | 3k+ bets | 102-113 | 47.4 | -7.4 | -16.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -4.1 | -22.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-25 | 34.2 | -11.6 | -34.1 |  |
| money_moving+pin_move | close | 3k+ bets | 105-149 | 41.3 | -7.4 | -16.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 52-74 | 41.3 | 1.0 | -4.6 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 64-100 | 39.0 | -2.5 | -14.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 50-63 | 44.2 | 1.9 | 0.7 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 43-54 | 44.3 | 1.9 | -2.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 103-152 | 40.4 | -8.0 | -17.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 46-55 | 45.5 | 4.6 | 2.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 54-77 | 41.2 | 0.8 | -5.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 67-102 | 39.6 | -1.8 | -13.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 87-66 | 56.9 | -4.2 | -8.6 |  |
| consensus_gap+money_moving | close | 3k+ bets | 58-63 | 47.9 | -4.4 | -7.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 55-63 | 46.6 | -4.5 | -8.3 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 110-137 | 44.5 | 3.2 | -0.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 61-70 | 46.6 | 4.6 | 6.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 35-47 | 42.7 | 2.8 | -0.3 |  |
| money_level+pin_value | close | 3k+ bets | 53-81 | 39.6 | -11.0 | -25.7 |  |
| money_moving+pin_value | close | 3k+ bets | 57-84 | 40.4 | -8.8 | -21.2 |  |
| pin_value+sharp_gap | close | 3k+ bets | 57-85 | 40.1 | -9.2 | -21.8 |  |
| consensus_gap+follow_move | close | 3k+ bets | 56-39 | 58.9 | 0.0 | -2.5 |  |
| consensus_gap+pin_value | close | 3k+ bets | 38-39 | 49.4 | 0.3 | -2.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 60-87 | 40.8 | -0.6 | -10.2 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 62-86 | 41.9 | 0.8 | -7.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 31-41 | 43.1 | 3.8 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 49-72 | 40.5 | 0.8 | -7.5 |  |
| pin_move+pin_value | close | 3k+ bets | 61-77 | 44.2 | -5.5 | -16.5 |  |
| follow_move+pin_value | close | 3k+ bets | 45-52 | 46.4 | -3.3 | -12.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 20-13 | 60.6 | 20.1 | 40.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 43-37 | 53.8 | -2.4 | -6.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 11-12 | 47.8 | 4.0 | -6.7 |  |
| money_delta+pin_value | close | 3k+ bets | 28-32 | 46.7 | -1.1 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 14-17 | 45.2 | -3.4 | -14.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-10 | 44.4 | 1.3 | -15.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 9-7 | 56.2 | 14.1 | 10.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 15-13 | 53.6 | 5.8 | 1.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 12-12 | 50.0 | 2.8 | -4.9 |  |
| consensus_gap+money_level | close | <1k bets | 49-24 | 67.1 | 4.7 | -2.1 |  |
| consensus_gap+money_moving | close | <1k bets | 27-24 | 52.9 | -0.9 | 4.2 |  |
| consensus_gap+pin_value | close | <1k bets | 16-18 | 47.1 | -1.6 | 11.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-25 | 51.9 | -1.4 | 3.0 |  |
| follow_move+pin_move | close | <1k bets | 68-62 | 52.3 | 2.5 | 13.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 60-77 | 43.8 | 2.1 | 0.8 |  |
| money_level+money_moving | close | <1k bets | 118-87 | 57.6 | 3.5 | -3.6 |  |
| money_level+pin_value | close | <1k bets | 35-35 | 50.0 | -0.1 | -5.8 |  |
| money_level+sharp_gap | close | <1k bets | 120-89 | 57.4 | 3.2 | -4.4 |  |
| money_moving+pin_value | close | <1k bets | 33-27 | 55.0 | 5.9 | 16.3 |  |
| money_moving+sharp_gap | close | <1k bets | 179-173 | 50.9 | 2.3 | 1.9 |  |
| pin_move+rlm_quiet | close | <1k bets | 26-22 | 54.2 | 10.1 | 47.2 |  |
| pin_value+sharp_gap | close | <1k bets | 32-27 | 54.2 | 5.1 | 15.0 |  |
| follow_move+money_moving | close | <1k bets | 92-72 | 56.1 | 7.5 | 13.1 |  |
| follow_move+sharp_gap | close | <1k bets | 90-72 | 55.6 | 6.8 | 12.2 |  |
| money_level+pin_move | close | <1k bets | 49-43 | 53.3 | -0.2 | -3.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-34 | 51.4 | 10.1 | 29.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-33 | 51.5 | 10.1 | 30.5 |  |
| follow_move+money_delta | close | <1k bets | 25-38 | 39.7 | -3.9 | -0.9 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.8 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 24-13 | 64.9 | 14.9 | 23.5 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.2 | 18.1 |  |
| money_delta+money_moving | close | <1k bets | 36-58 | 38.3 | -3.0 | 10.8 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.2 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.1 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-5 | 68.8 | 22.1 | 75.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-26 | 39.5 | -1.1 | 10.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-28 | 39.1 | -2.3 | 6.9 |  |
| money_delta+sharp_gap | close | <1k bets | 36-58 | 38.3 | -3.0 | 10.8 |  |
| money_moving+pin_move | close | <1k bets | 47-45 | 51.1 | 3.3 | 18.6 |  |
| money_moving+pin_rlm | close | <1k bets | 23-29 | 44.2 | 2.7 | 22.8 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.2 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 23-22 | 51.1 | 7.5 | 41.9 |  |
| pin_move+pin_value | close | <1k bets | 29-27 | 51.8 | 1.3 | -1.9 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 5.1 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 47-45 | 51.1 | 3.3 | 18.6 |  |
| pin_rlm+pin_value | close | <1k bets | 6-3 | 66.7 | 17.1 | 27.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 14.3 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.8 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 23-29 | 44.2 | 2.7 | 22.8 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.4 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.6 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-31 | 50.0 | 9.4 | 30.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-44 | 48.2 | 6.2 | 18.1 |  |
| consensus_gap+follow_move | close | <1k bets | 20-7 | 74.1 | 13.0 | 15.0 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -3.9 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 96-51 | 65.3 | 7.4 | 4.9 |  |
| money_delta+money_level | close | <1k bets | 6-13 | 31.6 | -13.9 | -36.3 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.2 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.3 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.5 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.9 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 3.0 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.4 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 115-136 | 45.8 | 2.0 | 0.3 |  |
| money_delta+sharp_gap | close | pin $1-2k | 115-135 | 46.0 | 2.1 | 0.7 |  |
| money_moving+sharp_gap | close | pin $1-2k | 405-447 | 47.5 | -0.5 | -4.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 50-26 | 65.8 | 11.5 | 14.5 |  |
| consensus_gap+money_level | close | pin $1-2k | 85-56 | 60.3 | 3.6 | 0.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 54-47 | 53.5 | 4.2 | 18.3 |  |
| consensus_gap+pin_move | close | pin $1-2k | 49-35 | 58.3 | 6.5 | 11.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 65-61 | 51.6 | 2.9 | 7.0 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 54-47 | 53.5 | 4.2 | 18.6 |  |
| follow_move+money_level | close | pin $1-2k | 211-167 | 55.8 | 2.2 | -1.3 |  |
| follow_move+money_moving | close | pin $1-2k | 226-223 | 50.3 | 2.3 | 0.3 |  |
| follow_move+pin_move | close | pin $1-2k | 268-271 | 49.7 | 0.2 | -1.7 |  |
| follow_move+pin_value | close | pin $1-2k | 99-85 | 53.8 | 3.9 | 1.9 |  |
| follow_move+sharp_gap | close | pin $1-2k | 228-224 | 50.4 | 2.4 | 0.6 |  |
| money_level+money_moving | close | pin $1-2k | 244-252 | 49.2 | -1.9 | -9.4 |  |
| money_level+pin_move | close | pin $1-2k | 181-170 | 51.6 | -0.8 | -5.8 |  |
| money_level+pin_value | close | pin $1-2k | 137-120 | 53.3 | 3.2 | -0.5 |  |
| money_level+sharp_gap | close | pin $1-2k | 240-251 | 48.9 | -2.1 | -9.7 |  |
| money_moving+pin_move | close | pin $1-2k | 192-198 | 49.2 | 0.7 | -0.3 |  |
| money_moving+pin_value | close | pin $1-2k | 118-110 | 51.8 | 2.7 | 3.3 |  |
| pin_move+pin_value | close | pin $1-2k | 119-110 | 52.0 | 1.9 | -1.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 193-204 | 48.6 | 0.4 | -1.3 |  |
| pin_value+sharp_gap | close | pin $1-2k | 118-109 | 52.0 | 3.0 | 3.8 |  |
| follow_move+money_delta | close | pin $1-2k | 85-100 | 45.9 | 0.8 | -5.8 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 132-163 | 44.7 | 0.8 | -2.7 |  |
| money_delta+pin_move | close | pin $1-2k | 73-70 | 51.0 | 5.3 | 5.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 45-67 | 40.2 | -2.4 | -13.4 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 91-104 | 46.7 | 1.6 | 3.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 80-87 | 47.9 | 3.6 | 7.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 114-117 | 49.4 | 5.4 | 6.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 91-93 | 49.5 | 4.6 | 9.4 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 84-83 | 50.3 | 5.0 | 12.0 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 51-64 | 44.3 | 1.2 | 7.2 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 80-87 | 47.9 | 3.6 | 7.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 91-107 | 46.0 | 2.2 | 1.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 69-82 | 45.7 | 3.1 | 5.8 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 84-95 | 46.9 | 3.4 | 5.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 114-117 | 49.4 | 5.4 | 6.9 |  |
| money_delta+money_level | close | pin $1-2k | 42-41 | 50.6 | 3.2 | -1.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 51-57 | 47.2 | 4.6 | 0.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 57-67 | 46.0 | 3.0 | -2.7 |  |
| money_level+pin_rlm | close | pin $1-2k | 22-22 | 50.0 | 4.4 | -2.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 32-27 | 54.2 | 8.0 | 5.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 89-102 | 46.6 | 2.5 | 3.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 112-113 | 49.8 | 5.6 | 7.9 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 84-95 | 46.9 | 3.5 | 5.2 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 9-9 | 50.0 | 8.0 | -2.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 26-34 | 43.3 | -5.4 | -16.6 |  |
| money_delta+pin_value | close | pin $1-2k | 44-31 | 58.7 | 10.8 | 23.9 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-8 | 66.7 | 25.1 | 100.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.8 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 24-20 | 54.5 | 6.4 | 6.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 24-18 | 57.1 | 8.6 | 9.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-6 | 57.1 | 14.7 | 18.1 |  |
| follow_move+pin_move | close | pin $2k+ | 249-223 | 52.8 | 3.6 | 4.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 112-66 | 62.9 | -2.3 | -3.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 117-151 | 43.7 | 6.6 | 9.0 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 87-101 | 46.3 | 8.2 | 12.4 |  |
| money_level+money_moving | close | pin $2k+ | 240-239 | 50.1 | -3.0 | -8.7 |  |
| money_level+sharp_gap | close | pin $2k+ | 234-243 | 49.1 | -3.9 | -9.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 352-444 | 44.2 | -1.8 | -8.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 52-46 | 53.1 | 5.7 | 7.7 |  |
| follow_move+money_level | close | pin $2k+ | 201-139 | 59.1 | -0.5 | -3.7 |  |
| follow_move+money_moving | close | pin $2k+ | 170-197 | 46.3 | 0.3 | -4.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 163-197 | 45.3 | -0.4 | -5.0 |  |
| money_level+pin_move | close | pin $2k+ | 153-120 | 56.0 | -0.6 | -3.3 |  |
| money_moving+pin_move | close | pin $2k+ | 153-179 | 46.1 | 0.1 | -3.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 150-182 | 45.2 | -0.7 | -4.9 |  |
| money_delta+money_level | close | pin $2k+ | 31-30 | 50.8 | 5.6 | 2.8 |  |
| money_delta+money_moving | close | pin $2k+ | 92-142 | 39.3 | 1.5 | -2.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 92-141 | 39.5 | 1.7 | -2.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 59-70 | 45.7 | -6.2 | -11.0 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 57-71 | 44.5 | -6.9 | -11.4 |  |
| money_level+pin_value | close | pin $2k+ | 63-74 | 46.0 | -4.6 | -14.4 |  |
| money_moving+pin_value | close | pin $2k+ | 71-91 | 43.8 | -3.7 | -10.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 71-95 | 42.8 | -5.1 | -12.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-19 | 34.5 | -3.7 | -28.4 |  |
| money_level+pin_rlm | close | pin $2k+ | 21-16 | 56.8 | 11.9 | 9.6 |  |
| money_moving+pin_rlm | close | pin $2k+ | 72-115 | 38.5 | 4.0 | -3.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 72-118 | 37.9 | 3.1 | -4.6 |  |
| follow_move+money_delta | close | pin $2k+ | 54-76 | 41.5 | 2.5 | -3.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 69-100 | 40.8 | 5.3 | 1.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-56 | 37.1 | 1.9 | -5.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 69-99 | 41.1 | 5.6 | 2.1 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 69-100 | 40.8 | 5.3 | 1.5 |  |
| money_level+rlm_ratio | close | pin $2k+ | 23-23 | 50.0 | 5.9 | -1.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 59-32 | 64.8 | 3.4 | 5.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 55-38 | 59.1 | 3.4 | 7.1 |  |
| follow_move+pin_value | close | pin $2k+ | 46-40 | 53.5 | 4.3 | 11.9 |  |
| pin_move+pin_value | close | pin $2k+ | 72-76 | 48.6 | -0.8 | -8.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 60-76 | 44.1 | 9.4 | 11.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 60-76 | 44.1 | 9.4 | 11.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-14 | 48.1 | 1.7 | 26.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 56-87 | 39.2 | 5.1 | 2.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 55-86 | 39.0 | 4.7 | 1.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 32-55 | 36.8 | 1.3 | -5.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 42-72 | 36.8 | 5.0 | 3.4 |  |
| money_delta+pin_move | close | pin $2k+ | 48-74 | 39.3 | -1.1 | -6.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 34-67 | 33.7 | -0.4 | -10.9 |  |
| pin_move+pin_rlm | close | pin $2k+ | 65-82 | 44.2 | 7.9 | 9.4 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 59-67 | 46.8 | 9.9 | 13.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 40-61 | 39.6 | 7.5 | 11.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 14-19 | 42.4 | 4.5 | 3.5 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-10 | 44.4 | 4.6 | -4.7 |  |
| money_delta+pin_value | close | pin $2k+ | 28-36 | 43.8 | -0.8 | 2.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 15.9 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-10 | 50.0 | 5.2 | -5.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-18 | 43.8 | 1.0 | -17.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 15-9 | 62.5 | 13.4 | 18.8 |  |
| consensus_gap+money_level | close | pin limit <$1k | 15-19 | 44.1 | -5.9 | -17.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 17-23 | 42.5 | -6.4 | -18.9 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 25-23 | 52.1 | 2.6 | -1.3 |  |
| follow_move+money_level | close | pin limit <$1k | 72-71 | 50.3 | -0.0 | -4.7 |  |
| follow_move+money_moving | close | pin limit <$1k | 90-79 | 53.3 | 3.3 | 2.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 53-33 | 61.6 | 11.3 | 17.1 |  |
| money_level+money_moving | close | pin limit <$1k | 72-76 | 48.6 | -1.5 | -7.4 |  |
| money_level+pin_value | close | pin limit <$1k | 68-58 | 54.0 | 3.7 | 2.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 58-49 | 54.2 | 4.2 | 3.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 79-79 | 50.0 | 0.0 | -4.3 |  |
| money_level+pin_move | close | pin limit <$1k | 60-63 | 48.8 | -1.5 | -7.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 150-136 | 52.4 | 2.6 | 0.4 |  |
| pin_move+pin_value | close | pin limit <$1k | 57-47 | 54.8 | 4.6 | 4.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 64-51 | 55.7 | 6.0 | 7.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 71-67 | 51.4 | 1.5 | -1.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-4 | 63.6 | 15.7 | 22.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 15-15 | 50.0 | 0.8 | -4.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 4-3 | 57.1 | 10.3 | 11.0 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 6-3 | 66.7 | 19.2 | 28.8 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 5-3 | 62.5 | 15.3 | 21.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 17-24 | 41.5 | -7.4 | -20.8 |  |
| follow_move+money_delta | close | pin limit <$1k | 29-26 | 52.7 | 3.2 | 1.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 28-25 | 52.8 | 3.4 | 1.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 54-39 | 58.1 | 8.4 | 11.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 92-79 | 53.8 | 3.8 | 3.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 47-39 | 54.7 | 5.0 | 5.1 |  |
| money_delta+pin_move | close | pin limit <$1k | 21-23 | 47.7 | -1.7 | -8.2 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 15-17 | 46.9 | -2.3 | -9.4 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 20-10 | 66.7 | 17.5 | 28.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 24-22 | 52.2 | 2.8 | 0.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 47-39 | 54.7 | 5.0 | 5.1 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 38-31 | 55.1 | 5.5 | 6.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 41-26 | 61.2 | 11.7 | 17.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 52-38 | 57.8 | 8.1 | 11.0 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 38-31 | 55.1 | 5.5 | 6.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 31-27 | 53.4 | 3.9 | 3.0 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 29-27 | 51.8 | 2.3 | -0.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 68-66 | 50.7 | 0.8 | -2.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 17-13 | 56.7 | 7.5 | 9.1 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 28-25 | 52.8 | 3.4 | 1.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 38-31 | 55.1 | 5.5 | 6.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 37-23 | 61.7 | 12.2 | 18.6 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 41-27 | 60.3 | 10.7 | 16.0 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 54-39 | 58.1 | 8.4 | 11.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 22-7 | 75.9 | 26.0 | 44.7 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 20-8 | 71.4 | 21.6 | 36.7 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 16-8 | 66.7 | 16.8 | 27.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 59-51 | 53.6 | 3.6 | 2.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 70-75 | 48.3 | -1.9 | -8.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 12-8 | 60.0 | 10.1 | 14.9 |  |
| money_delta+money_level | close | pin limit <$1k | 6-15 | 28.6 | -21.3 | -44.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 7-9 | 43.8 | -6.1 | -16.2 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 12-13 | 48.0 | -1.9 | -8.0 |  |
| rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -23.9 | -50.0 | -0.25 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 38-53 | 41.8 | 4.1 | 18.4 | 0.56 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 6.7 | -2.2 | -0.09 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.6 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.1 | -4.5 | 0.25 |
| pin_move | early | 1-3k bets | 1-3 | 25.0 | -30.4 | -53.8 | 0.68 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.2 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 16-26 | 38.1 | -12.3 | -24.8 | 0.27 |
| pin_move | early | pin $1-2k | 7-16 | 30.4 | -22.0 | -38.0 | 0.55 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 10-17 | 37.0 | -13.0 | -29.0 | 0.41 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 5-6 | 45.5 | 11.1 | 51.5 | 2.67 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.2 | -100.0 | 0.25 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| follow_move | early | 1-3k bets | 11-4 | 73.3 | 19.8 | 20.6 | 0.68 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 10.2 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 736-651 | 53.1 | 3.2 | 0.7 | 0.09 |
| follow_move | early | pin $1-2k | 28-26 | 51.9 | 6.1 | 5.3 | -0.56 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 15.4 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 40-32 | 55.6 | 7.2 | 7.7 | 0.08 |
| rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 18-25 | 41.9 | 4.4 | 44.1 | 0.57 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 19.5 | 13.0 | 0.77 |
| money_level | early | 1-3k bets | 12-3 | 80.0 | 23.0 | 33.0 | 1.05 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.7 | -41.4 | -0.75 |
| money_level | early | <1k bets | 128-91 | 58.4 | 0.5 | -4.8 | -0.17 |
| money_level | early | pin $1-2k | 9-9 | 50.0 | -8.2 | -10.3 | -0.06 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 15-10 | 60.0 | 12.5 | 12.9 | 0.78 |
| sharp_gap | early | 1-3k bets | 8-7 | 53.3 | 4.9 | -4.6 | -0.19 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.2 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 102-94 | 52.0 | 3.5 | 11.3 | 0.16 |
| sharp_gap | early | pin $1-2k | 5-13 | 27.8 | -26.0 | -51.7 | -0.02 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.8 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 11-10 | 52.4 | 7.5 | 1.3 | 0.33 |
| money_moving | early | 1-3k bets | 7-4 | 63.6 | 9.5 | 5.4 | 0.55 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.5 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 83-66 | 55.7 | 7.2 | 21.5 | 0.44 |
| money_moving | early | pin $1-2k | 4-7 | 36.4 | -13.8 | -28.3 | 0.42 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.8 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.1 | 40.2 | 0.63 |
| pin_value | early | 1-3k bets | 2-3 | 40.0 | -10.0 | -25.7 | -0.4 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 36-42 | 46.2 | -3.8 | -12.9 | 0.13 |
| pin_value | early | pin $1-2k | 10-19 | 34.5 | -15.4 | -35.6 | 0.33 |
| pin_value | early | pin limit <$1k | 29-28 | 50.9 | 0.9 | -3.7 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 3-3 | 50.0 | 4.0 | -14.0 | 0.8 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 375-355 | 51.4 | -1.4 | -7.4 | 0.46 |
| consensus_gap | early | pin $1-2k | 18-12 | 60.0 | 5.5 | 9.5 | 0.17 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 19-15 | 55.9 | 1.6 | -3.7 | 0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -23.9 | -50.0 | -0.25 |
| money_level+money_moving | early | 1-3k bets | 7-2 | 77.8 | 20.4 | 28.9 | 0.76 |
| money_level+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 19.0 | 30.1 | 0.61 |
| money_moving+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 9.5 | 7.2 | 0.38 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.1 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 2-1 | 66.7 | 17.4 | 23.9 | 0.0 |
| follow_move+sharp_gap | early | 1-3k bets | 6-2 | 75.0 | 23.1 | 31.1 | 0.5 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.7 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -30.4 | -53.8 | 0.68 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | -0.1 | -7.1 | 0.25 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.4 | -0.23 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 24.6 | 23.9 | -0.9 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 32.1 | 41.8 | 1.31 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 43.6 | 72.0 | 1.83 |
| consensus_gap+money_level | early | 1-3k bets | 3-0 | 100.0 | 43.6 | 72.0 | 1.83 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 2-0 | 100.0 | 51.1 | 85.9 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 4-0 | 100.0 | 39.8 | 45.7 | 1.02 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.8 | -38.4 | 0.9 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.9 | 0.33 |
| money_moving+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.8 | -38.4 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -7.7 | 0.5 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -4.9 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.2 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.0 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.5 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.8 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 12.0 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.1 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.5 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 53-28 | 65.4 | 6.9 | -0.4 | 0.35 |
| follow_move+sharp_gap | early | <1k bets | 46-40 | 53.5 | 6.2 | 23.7 | 0.57 |
| money_level+sharp_gap | early | <1k bets | 71-51 | 58.2 | 3.4 | 0.3 | -0.03 |
| follow_move+money_moving | early | <1k bets | 39-33 | 54.2 | 6.2 | 28.6 | 0.73 |
| money_level+money_moving | early | <1k bets | 45-27 | 62.5 | 8.3 | 10.3 | 0.44 |
| consensus_gap+money_level | early | <1k bets | 38-24 | 61.3 | -3.0 | -7.5 | -0.25 |
| follow_move+rlm_quiet | early | <1k bets | 38-53 | 41.8 | 4.1 | 18.4 | 0.56 |
| follow_move+rlm_ratio | early | <1k bets | 18-25 | 41.9 | 4.4 | 44.1 | 0.57 |
| rlm_quiet+rlm_ratio | early | <1k bets | 13-16 | 44.8 | 9.0 | 77.3 | 0.19 |
| rlm_quiet+sharp_gap | early | <1k bets | 15-20 | 42.9 | 5.2 | 57.9 | 0.42 |
| rlm_ratio+sharp_gap | early | <1k bets | 18-25 | 41.9 | 4.4 | 44.1 | 0.57 |
| consensus_gap+follow_move | early | <1k bets | 62-41 | 60.2 | 4.0 | 10.5 | 1.08 |
| money_moving+rlm_quiet | early | <1k bets | 15-18 | 45.5 | 5.9 | 60.0 | 0.7 |
| money_moving+rlm_ratio | early | <1k bets | 12-12 | 50.0 | 14.3 | 95.2 | 1.63 |
| money_moving+sharp_gap | early | <1k bets | 54-43 | 55.7 | 9.7 | 37.0 | 0.56 |
| consensus_gap+money_moving | early | <1k bets | 16-8 | 66.7 | 12.2 | 44.7 | 1.01 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.4 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 5-9 | 35.7 | -5.2 | -24.5 | 1.36 |
| follow_move+pin_move | early | <1k bets | 7-13 | 35.0 | -12.7 | -24.6 | 0.5 |
| follow_move+money_delta | early | <1k bets | 3-3 | 50.0 | 14.4 | 42.6 | 2.47 |
| money_delta+money_level | early | <1k bets | 2-3 | 40.0 | 3.0 | 62.2 | 1.56 |
| money_delta+money_moving | early | <1k bets | 5-6 | 45.5 | 11.1 | 51.5 | 2.67 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.4 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 5-6 | 45.5 | 11.1 | 51.5 | 2.67 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.0 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 15-14 | 51.7 | 3.2 | -3.1 | 0.09 |
| money_level+pin_move | early | <1k bets | 2-5 | 28.6 | -18.1 | -45.0 | 0.29 |
| money_level+pin_value | early | <1k bets | 4-3 | 57.1 | 4.0 | 9.1 | 0.96 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.9 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 12.8 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.8 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.8 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.8 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.8 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.2 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 0-6 | 0.0 | -39.3 | -100.0 | 0.58 |
| money_delta+rlm_quiet | early | <1k bets | 2-2 | 50.0 | 21.5 | 66.3 | 2.95 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.8 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-2 | 33.3 | -16.6 | -34.9 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.5 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.0 | -59.1 | 0.33 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 6.7 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -15.2 | -25.8 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.4 | -53.8 | 0.68 |
| money_level+sharp_gap | early | pin $1-2k | 5-9 | 35.7 | -22.0 | -37.9 | -0.06 |
| money_moving+pin_value | early | pin $1-2k | 1-3 | 25.0 | -31.0 | -53.8 | 0.93 |
| money_moving+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -28.0 | -50.2 | 0.57 |
| pin_value+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -37.4 | -69.2 | 0.62 |
| consensus_gap+pin_value | early | pin $1-2k | 6-3 | 66.7 | 18.5 | 23.2 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 3-3 | 50.0 | -10.0 | -9.2 | -0.48 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -36.6 | -69.2 | -0.47 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.5 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -71.5 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.5 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.4 | -33.3 | 0.09 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.6 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 23.0 | 47.4 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 21.9 | 38.8 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-1 | 66.7 | 17.5 | 32.9 | -0.77 |
| follow_move+money_moving | early | pin $1-2k | 1-2 | 33.3 | -15.9 | -38.4 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -13.9 | -24.2 | 0.34 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-1 | 75.0 | 15.4 | 33.7 | 0.23 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.3 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.7 | -73.6 | 0.31 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.3 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.8 | -38.4 | 0.9 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.6 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 23.8 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 23.8 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.8 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 5-8 | 38.5 | -9.9 | -26.2 | 0.77 |
| follow_move+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 14.3 | 22.8 | -0.64 |
| consensus_gap+money_level | early | pin limit <$1k | 5-0 | 100.0 | 45.6 | 76.6 | 0.24 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.6 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 11-11 | 50.0 | 1.3 | -5.7 | 0.11 |
| follow_move+money_moving | early | pin limit <$1k | 9-5 | 64.3 | 17.4 | 20.4 | 0.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.1 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 7-6 | 53.8 | 10.5 | 5.2 | 0.72 |
| money_level+pin_move | early | pin limit <$1k | 1-5 | 16.7 | -29.9 | -68.2 | 0.5 |
| money_level+pin_value | early | pin limit <$1k | 6-2 | 75.0 | 24.9 | 42.2 | 0.5 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 22.0 | 29.9 | 0.37 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.3 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 3-1 | 75.0 | 19.6 | 25.3 | 0.05 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 44.7 | 75.1 | 1.05 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 9-6 | 60.0 | 14.3 | 12.1 | 0.91 |
| follow_move+rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 19.5 | 13.0 | 0.77 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 9-3 | 75.0 | 28.5 | 40.2 | 0.88 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 19.5 | 13.0 | 0.77 |
| money_level+sharp_gap | early | pin limit <$1k | 10-7 | 58.8 | 13.8 | 13.9 | 0.79 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.1 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 16.2 | 3.2 | 0.35 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-2 | 60.0 | 9.9 | 13.0 | 0.6 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 19.5 | 13.0 | 0.77 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-4 | 0.0 | -44.7 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-2 | 33.3 | -16.6 | -34.9 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 0.0 |
