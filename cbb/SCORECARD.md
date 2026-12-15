# CBB scorecard

Generated 2026-12-15 23:53 UTC. 1641 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 942 on or after it (forward).**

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
sample ran **47.7% favourites** (n=1638) and **49.8% overs** (n=1641) and **71.8% moneyline favourites** (n=1473).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=942 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-57 | 41.8 | 39.2 | 2.6 | +15.53 | 15.8 | 0.53 | 42.9 | DROP: below break-even |
| pin_move | both | 19-33 | 36.5 | 51.3 | -14.8 | -14.67 | -28.2 | 0.5 | 48.1 | DROP: below break-even |
| money_delta | both | 6-7 | 46.2 | 35.5 | 10.6 | +5.67 | 43.6 | 2.05 | 84.6 | keep collecting (13/30) |
| pin_rlm | both | 1-6 | 14.3 | 43.7 | -29.4 | -5.0 | -71.4 | -0.0 | 42.9 | keep collecting (7/30) |
| follow_move | both | 840-761 | 52.5 | 49.8 | 2.7 | -14.09 | -0.9 | 0.1 | 39.4 | no edge shown yet |
| rlm_ratio | both | 20-26 | 43.5 | 38.8 | 4.7 | +19.84 | 43.1 | 0.55 | 54.3 | no edge shown yet |
| money_level | both | 144-98 | 59.5 | 57.3 | 2.2 | -6.16 | -2.5 | -0.12 | 40.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 112-106 | 51.4 | 48.5 | 2.9 | +18.37 | 8.4 | 0.14 | 43.6 | no edge shown yet |
| money_moving | both | 95-71 | 57.2 | 49.0 | 8.2 | +35.95 | 21.7 | 0.38 | 47.6 | no edge shown yet |
| pin_value | both | 39-47 | 45.3 | 49.9 | -4.5 | -12.44 | -14.5 | 0.11 | 38.4 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 426-393 | 52.0 | 52.6 | -0.6 | -53.6 | -6.5 | 0.43 | 45.7 | no edge shown yet |
| follow_move+money_level | both | 64-31 | 67.4 | 57.9 | 9.5 | +3.33 | 3.5 | 0.41 | 47.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 53-44 | 54.6 | 47.8 | 6.8 | +21.87 | 22.5 | 0.56 | 47.4 | no edge shown yet |
| money_level+sharp_gap | both | 81-58 | 58.3 | 54.1 | 4.2 | +1.54 | 1.1 | 0.01 | 42.4 | no edge shown yet |
| follow_move+money_moving | both | 45-33 | 57.7 | 48.9 | 8.8 | +23.9 | 30.6 | 0.68 | 48.7 | no edge shown yet |
| money_level+money_moving | both | 55-30 | 64.7 | 54.1 | 10.6 | +11.41 | 13.4 | 0.36 | 48.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 41-24 | 63.1 | 63.3 | -0.2 | -2.49 | -3.8 | -0.15 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 41-57 | 41.8 | 39.2 | 2.6 | +15.53 | 15.8 | 0.53 | 42.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 20-26 | 43.5 | 38.8 | 4.7 | +19.84 | 43.1 | 0.55 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-16 | 44.8 | 36.5 | 8.3 | +22.41 | 77.3 | 0.19 | 44.8 | keep collecting (29/30) |
| rlm_quiet+sharp_gap | both | 15-21 | 41.7 | 38.6 | 3.1 | +19.27 | 53.5 | 0.41 | 41.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 20-26 | 43.5 | 38.8 | 4.7 | +19.84 | 43.1 | 0.55 | 54.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 69-41 | 62.7 | 56.3 | 6.4 | +14.91 | 13.6 | 1.05 | 55.5 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 15-18 | 45.5 | 40.0 | 5.4 | +19.8 | 60.0 | 0.7 | 45.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 13-12 | 52.0 | 36.8 | 15.2 | +23.85 | 95.4 | 1.56 | 68.0 | keep collecting (25/30) |
| money_moving+sharp_gap | both | 61-47 | 56.5 | 46.6 | 9.9 | +37.33 | 34.6 | 0.49 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | both | 17-10 | 63.0 | 52.9 | 10.0 | +9.58 | 35.5 | 0.87 | 55.6 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 26-23 | 53.1 | 54.1 | -1.1 | +1.57 | 3.2 | -0.06 | 36.7 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 42.7 | -1.6 | -2.56 | -15.1 | 1.18 | 70.6 | keep collecting (17/30) |
| follow_move+pin_move | both | 10-16 | 38.5 | 48.9 | -10.4 | -5.19 | -20.0 | 0.5 | 42.3 | keep collecting (26/30) |
| follow_move+money_delta | both | 4-3 | 57.1 | 37.8 | 19.3 | +3.56 | 50.8 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+money_level | both | 3-3 | 50.0 | 39.2 | 10.8 | +4.11 | 68.5 | 1.3 | 83.3 | keep collecting (6/30) |
| money_delta+money_moving | both | 6-7 | 46.2 | 35.5 | 10.6 | +5.67 | 43.6 | 2.05 | 84.6 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-3 | 57.1 | 37.8 | 19.3 | +3.56 | 50.8 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+sharp_gap | both | 6-7 | 46.2 | 35.5 | 10.6 | +5.67 | 43.6 | 2.05 | 84.6 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 10-9 | 52.6 | 49.9 | 2.8 | +0.03 | 0.2 | -0.47 | 15.8 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-3 | 66.7 | 56.6 | 10.1 | +2.09 | 23.3 | -0.02 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.4 | 6.4 | +0.82 | 2.7 | 0.08 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-8 | 33.3 | 49.5 | -16.2 | -4.3 | -35.8 | 0.39 | 33.3 | keep collecting (12/30) |
| money_level+pin_value | both | 7-5 | 58.3 | 51.7 | 6.6 | +1.22 | 10.2 | 0.56 | 41.7 | keep collecting (12/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.4 | -17.1 | -8.78 | -36.6 | 0.34 | 41.7 | keep collecting (24/30) |
| money_moving+pin_value | both | 6-3 | 66.7 | 52.6 | 14.1 | +2.4 | 26.6 | 0.63 | 66.7 | keep collecting (9/30) |
| pin_value+sharp_gap | both | 4-7 | 36.4 | 52.1 | -15.8 | -3.5 | -31.9 | 0.61 | 45.5 | keep collecting (11/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 39.7 | 10.3 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 43.1 | 56.9 | +10.98 | 366.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 44.2 | -19.2 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 54.5 | -29.5 | -2.0 | -50.0 | 0.8 | 50.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 44.2 | -19.2 | -2.0 | -50.0 | -0.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-6 | 14.3 | 43.7 | -29.4 | -5.0 | -71.4 | -0.0 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 46.3 | -29.7 | -8.15 | -67.9 | 0.52 | 41.7 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 2-2 | 50.0 | 29.4 | 20.6 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.9 | 34.1 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 52.5 | -9.7 | -1.2 | -17.2 | 0.81 | 71.4 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 1-4 | 20.0 | 41.2 | -21.2 | -3.0 | -60.0 | 0.24 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 35.3 | -2.0 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.3 | 11.7 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 49.1 | -15.7 | -1.0 | -33.3 | -0.33 | 33.3 | keep collecting (3/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 23-40 | 36.5 | 33.3 | 3.2 | +15.94 | 25.3 | 0.58 | 41.3 | DROP: below break-even |
| rlm_quiet | spread | 2-1 | 66.7 | 47.2 | 19.4 | +0.91 | 30.3 | -0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 16-16 | 50.0 | 50.0 | 0.0 | -1.32 | -4.1 | 0.5 | 46.9 | no edge shown yet |
| pin_move | moneyline | 4-8 | 33.3 | 56.9 | -23.5 | -3.38 | -28.2 | 1.15 | 66.7 | keep collecting (12/30) |
| pin_move | spread | 5-10 | 33.3 | 49.1 | -15.7 | -5.47 | -36.5 | 0.27 | 33.3 | keep collecting (15/30) |
| pin_move | total | 10-15 | 40.0 | 50.0 | -10.0 | -5.82 | -23.3 | 0.32 | 48.0 | keep collecting (25/30) |
| money_delta | moneyline | 3-6 | 33.3 | 29.4 | 3.9 | +3.85 | 42.8 | 1.74 | 88.9 | keep collecting (9/30) |
| money_delta | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-6 | 0.0 | 43.1 | -43.1 | -6.0 | -100.0 | -0.0 | 50.0 | keep collecting (6/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 320-268 | 54.4 | 49.1 | 5.3 | -0.84 | -0.1 | -0.01 | 40.5 | no edge shown yet |
| follow_move | spread | 228-213 | 51.7 | 50.4 | 1.3 | -0.06 | -0.0 | 0.03 | 32.7 | no edge shown yet |
| follow_move | total | 292-280 | 51.0 | 50.0 | 1.0 | -13.19 | -2.3 | 0.27 | 43.5 | no edge shown yet |
| rlm_ratio | moneyline | 10-19 | 34.5 | 32.2 | 2.2 | +17.66 | 60.9 | 0.19 | 44.8 | keep collecting (29/30) |
| rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.19 | 14.6 | 1.0 | 73.3 | keep collecting (15/30) |
| money_level | moneyline | 83-49 | 62.9 | 63.4 | -0.5 | -12.63 | -9.6 | -0.18 | 40.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 5-6 | 45.5 | 49.2 | -3.8 | -1.39 | -12.7 | 0.82 | 54.5 | keep collecting (11/30) |
| money_level | total | 56-43 | 56.6 | 50.0 | 6.6 | +7.86 | 7.9 | -0.14 | 38.4 | no edge shown yet |
| sharp_gap | moneyline | 57-61 | 48.3 | 47.2 | 1.1 | +13.31 | 11.3 | -0.1 | 42.4 | no edge shown yet |
| sharp_gap | spread | 4-7 | 36.4 | 49.7 | -13.4 | -3.33 | -30.3 | 1.0 | 63.6 | keep collecting (11/30) |
| sharp_gap | total | 51-38 | 57.3 | 50.0 | 7.3 | +8.39 | 9.4 | 0.36 | 42.7 | no edge shown yet |
| money_moving | moneyline | 47-39 | 54.7 | 48.1 | 6.6 | +24.03 | 27.9 | 0.36 | 51.2 | no edge shown yet |
| money_moving | spread | 3-5 | 37.5 | 50.0 | -12.5 | -2.24 | -28.0 | 0.88 | 50.0 | keep collecting (8/30) |
| money_moving | total | 45-27 | 62.5 | 50.0 | 12.5 | +14.17 | 19.7 | 0.35 | 43.1 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.9 | -56.9 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-23 | 42.5 | 49.2 | -6.7 | -8.33 | -20.8 | 0.25 | 37.5 | no edge shown yet |
| pin_value | total | 22-21 | 51.2 | 50.0 | 1.2 | -1.1 | -2.6 | -0.21 | 34.9 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 205-201 | 50.5 | 55.6 | -5.1 | -56.67 | -14.0 | 0.43 | 46.8 | no edge shown yet |
| consensus_gap | spread | 96-68 | 58.5 | 49.1 | 9.4 | +14.53 | 8.9 | 0.29 | 39.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap | total | 125-124 | 50.2 | 50.0 | 0.2 | -11.46 | -4.6 | 0.51 | 47.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 33-19 | 63.5 | 66.6 | -3.2 | -4.58 | -8.8 | -0.13 | 40.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 23-40 | 36.5 | 33.3 | 3.2 | +15.94 | 25.3 | 0.58 | 41.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-19 | 34.5 | 32.2 | 2.2 | +17.66 | 60.9 | 0.19 | 44.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 24-22 | 52.2 | 45.5 | 6.7 | +17.37 | 37.8 | 0.27 | 39.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-13 | 38.1 | 31.4 | 6.7 | +20.86 | 99.3 | 0.02 | 38.1 | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 8-14 | 36.4 | 31.3 | 5.1 | +19.86 | 90.3 | 0.26 | 40.9 | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 10-19 | 34.5 | 32.2 | 2.2 | +17.66 | 60.9 | 0.19 | 44.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 43-23 | 65.2 | 60.6 | 4.5 | +9.6 | 14.5 | 0.89 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 11-7 | 61.1 | 54.6 | 6.5 | +7.18 | 39.9 | 0.97 | 55.6 | keep collecting (18/30) |
| consensus_gap+sharp_gap | moneyline | 18-16 | 52.9 | 56.1 | -3.1 | +1.48 | 4.3 | -0.12 | 41.2 | no edge shown yet |
| money_level+money_moving | moneyline | 28-15 | 65.1 | 58.1 | 7.0 | +1.83 | 4.3 | 0.46 | 51.2 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 42-30 | 58.3 | 58.0 | 0.3 | -5.89 | -8.2 | -0.24 | 38.9 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 28-28 | 50.0 | 43.4 | 6.6 | +26.26 | 46.9 | 0.54 | 55.4 | no edge shown yet |
| follow_move+money_level | moneyline | 37-14 | 72.5 | 64.9 | 7.6 | -4.3 | -8.4 | 0.22 | 41.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 25-19 | 56.8 | 48.1 | 8.7 | +19.61 | 44.6 | 0.54 | 45.5 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-14 | 36.4 | 35.0 | 1.3 | +17.35 | 78.9 | 0.91 | 50.0 | keep collecting (22/30) |
| money_moving+rlm_ratio | moneyline | 8-10 | 44.4 | 31.7 | 12.8 | +21.21 | 117.8 | 1.56 | 66.7 | keep collecting (18/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 56.9 | -56.9 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 2-6 | 25.0 | 34.5 | -9.5 | -3.2 | -40.0 | 0.63 | 62.5 | keep collecting (8/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 0-6 | 0.0 | 43.1 | -43.1 | -6.0 | -100.0 | -0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-6 | 33.3 | 29.4 | 3.9 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 3-6 | 33.3 | 29.4 | 3.9 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 29.4 | 3.9 | +3.2 | 106.7 | 1.6 | 100.0 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 29.4 | 20.6 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 29.4 | 20.6 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 29.4 | 20.6 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-1 | 80.0 | 45.9 | 34.1 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 2-3 | 40.0 | 45.9 | -5.9 | +0.43 | 8.7 | 0.58 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.85 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.7 | -39.7 | -4.0 | -100.0 | 0.3 | 50.0 | keep collecting (4/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-4 | 0.0 | 39.7 | -39.7 | -4.0 | -100.0 | 0.3 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 70.6 | -3.9 | +0.55 | 18.4 | 0.93 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 29.4 | 70.6 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-2 | 66.7 | 48.2 | 18.5 | +1.7 | 28.3 | 1.17 | 50.0 | keep collecting (6/30) |
| follow_move+money_moving | spread | 2-1 | 66.7 | 49.1 | 17.6 | +0.85 | 28.2 | 1.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 3-2 | 60.0 | 48.3 | 11.7 | +0.76 | 15.1 | 1.6 | 60.0 | keep collecting (5/30) |
| money_level+money_moving | spread | 3-4 | 42.9 | 49.6 | -6.7 | -1.24 | -17.8 | 0.86 | 42.9 | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 4-6 | 40.0 | 49.4 | -9.4 | -2.33 | -23.4 | 1.0 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 3-5 | 37.5 | 50.0 | -12.5 | -2.24 | -28.0 | 0.88 | 50.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 49.4 | -9.4 | -1.24 | -24.9 | -0.4 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 48.6 | -23.6 | -4.32 | -54.0 | 0.5 | 37.5 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 9-5 | 64.3 | 48.0 | 16.3 | +2.58 | 18.5 | 0.21 | 28.6 | keep collecting (14/30) |
| follow_move+pin_move | spread | 3-4 | 42.9 | 48.8 | -6.0 | -1.21 | -17.3 | 0.0 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 49.1 | 17.6 | +0.68 | 22.7 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-4 | 42.9 | 48.8 | -6.0 | -1.41 | -20.2 | 1.29 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.6 | 26.4 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 50.9 | -17.6 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 1-2 | 33.3 | 50.9 | -17.6 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 47.2 | 19.4 | +0.91 | 30.3 | -0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-0 | 100.0 | 47.2 | 52.8 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 47.2 | 52.8 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-0 | 100.0 | 47.2 | 52.8 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.15 | -7.7 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 49.1 | 17.6 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.1 | 17.6 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.2 | 52.8 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+money_level | total | 23-15 | 60.5 | 50.0 | 10.5 | +5.94 | 15.6 | 0.55 | 55.3 | no edge shown yet |
| follow_move+sharp_gap | total | 26-20 | 56.5 | 50.0 | 6.5 | +3.75 | 8.1 | 0.74 | 54.3 | no edge shown yet |
| money_level+sharp_gap | total | 35-22 | 61.4 | 50.0 | 11.4 | +9.76 | 17.1 | 0.14 | 43.9 | no edge shown yet |
| follow_move+money_moving | total | 18-13 | 58.1 | 50.0 | 8.1 | +3.45 | 11.1 | 0.77 | 54.8 | no edge shown yet |
| money_level+money_moving | total | 24-11 | 68.6 | 50.0 | 18.6 | +10.82 | 30.9 | 0.14 | 45.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | total | 16-16 | 50.0 | 50.0 | 0.0 | -1.32 | -4.1 | 0.5 | 46.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 50.0 | 12.5 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 50.0 | 0.0 | -0.59 | -4.2 | 0.64 | 42.9 | keep collecting (14/30) |
| rlm_ratio+sharp_gap | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.19 | 14.6 | 1.0 | 73.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.45 | 22.3 | 0.27 | 36.4 | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 30-14 | 68.2 | 50.0 | 18.2 | +13.32 | 30.3 | 0.36 | 43.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-9 | 35.7 | 50.0 | -14.3 | -4.41 | -31.5 | 0.71 | 50.0 | keep collecting (14/30) |
| consensus_gap+follow_move | total | 23-14 | 62.2 | 50.0 | 12.2 | +6.72 | 18.2 | 1.3 | 64.9 | no edge shown yet |
| consensus_gap+money_level | total | 7-5 | 58.3 | 50.0 | 8.3 | +1.25 | 10.4 | -0.25 | 16.7 | keep collecting (12/30) |
| consensus_gap+sharp_gap | total | 7-7 | 50.0 | 50.0 | 0.0 | -0.75 | -5.4 | 0.07 | 28.6 | keep collecting (14/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 8-6 | 57.1 | 50.0 | 7.1 | +1.28 | 9.1 | -0.5 | 21.4 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 8-8 | 50.0 | 50.0 | 0.0 | -0.76 | -4.8 | -0.31 | 31.2 | keep collecting (16/30) |
| money_level+pin_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.09 | -68.2 | 0.5 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 6-3 | 66.7 | 50.0 | 16.7 | +2.38 | 26.4 | 0.44 | 33.3 | keep collecting (9/30) |
| pin_move+pin_value | total | 6-9 | 40.0 | 50.0 | -10.0 | -3.46 | -23.1 | 0.13 | 40.0 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-3 | 62.5 | 50.0 | 12.5 | +1.55 | 19.4 | 0.75 | 62.5 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 50.0 | 50.0 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 50.0 | -7.1 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 50.0 | -50.0 | -5.0 | -100.0 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | total | 1-2 | 33.3 | 50.0 | -16.7 | -1.05 | -34.9 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 374-533 | 41.2 | 41.8 | -0.5 | -65.49 | -7.2 |  |  | DROP: below break-even |
| pin_move | both | 726-730 | 49.9 | 49.4 | 0.5 | -20.69 | -1.4 |  |  | DROP: below break-even |
| money_delta | both | 400-483 | 45.3 | 43.7 | 1.6 | -14.77 | -1.7 |  |  | DROP: below break-even |
| pin_rlm | both | 186-240 | 43.7 | 41.2 | 2.5 | +0.54 | 0.1 |  |  | DROP: below break-even |
| follow_move | both | 1136-1140 | 49.9 | 49.6 | 0.3 | -118.7 | -5.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 272-351 | 43.7 | 41.8 | 1.8 | -13.99 | -2.2 |  |  | DROP: below break-even |
| money_level | both | 1473-1153 | 56.1 | 55.3 | 0.8 | -139.74 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1187-1313 | 47.5 | 48.0 | -0.5 | -170.48 | -6.8 |  |  | DROP: below break-even |
| money_moving | both | 1198-1307 | 47.8 | 48.2 | -0.4 | -166.82 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 504-480 | 51.2 | 49.2 | 2.0 | +6.89 | 0.7 |  |  | no edge shown yet |
| consensus_gap | both | 432-354 | 55.0 | 53.9 | 1.1 | -27.74 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | both | 543-541 | 50.1 | 49.4 | 0.7 | -7.53 | -0.7 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 300-391 | 43.4 | 42.3 | 1.1 | -15.64 | -2.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 300-387 | 43.7 | 42.3 | 1.4 | -11.6 | -1.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1161-1280 | 47.6 | 48.0 | -0.5 | -161.14 | -6.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 301-173 | 63.5 | 60.6 | 2.9 | -5.82 | -1.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 374-533 | 41.2 | 41.8 | -0.5 | -65.49 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 192-225 | 46.0 | 42.9 | 3.1 | +21.86 | 5.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 139-101 | 57.9 | 55.1 | 2.8 | -6.01 | -2.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 595-455 | 56.7 | 55.8 | 0.9 | -48.51 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 755-672 | 52.9 | 52.8 | 0.1 | -90.35 | -6.3 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 744-671 | 52.6 | 52.6 | -0.0 | -93.09 | -6.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 179-176 | 50.4 | 51.4 | -0.9 | -17.87 | -5.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 111-84 | 56.9 | 52.9 | 4.0 | +13.18 | 6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 131-126 | 51.0 | 48.3 | 2.7 | +10.17 | 4.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 177-179 | 49.7 | 50.8 | -1.1 | -19.97 | -5.6 |  |  | no edge shown yet |
| follow_move+money_moving | both | 589-641 | 47.9 | 47.9 | -0.0 | -63.02 | -5.1 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 178-147 | 54.8 | 49.9 | 4.9 | +21.49 | 6.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 586-644 | 47.6 | 47.7 | -0.1 | -63.45 | -5.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 358-329 | 52.1 | 53.4 | -1.3 | -42.06 | -6.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 250-236 | 51.4 | 50.2 | 1.3 | -18.19 | -3.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 383-413 | 48.1 | 47.7 | 0.4 | -13.1 | -1.6 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 230-236 | 49.4 | 48.7 | 0.7 | -6.67 | -1.4 |  |  | no edge shown yet |
| pin_move+pin_value | both | 222-219 | 50.3 | 49.9 | 0.4 | -20.91 | -4.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 378-421 | 47.3 | 47.6 | -0.3 | -22.44 | -2.8 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 231-241 | 48.9 | 48.8 | 0.2 | -10.84 | -2.3 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 194-266 | 42.2 | 43.3 | -1.2 | -42.32 | -9.2 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 127-158 | 44.6 | 44.2 | 0.3 | -9.23 | -3.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 115-183 | 38.6 | 40.7 | -2.1 | -33.11 | -11.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 272-351 | 43.7 | 41.8 | 1.8 | -13.99 | -2.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 212-295 | 41.8 | 41.1 | 0.7 | -15.43 | -3.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 267-343 | 43.8 | 41.9 | 1.9 | -11.74 | -1.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 174-257 | 40.4 | 40.0 | 0.3 | -12.8 | -3.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 212-297 | 41.7 | 41.1 | 0.5 | -16.95 | -3.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 272-351 | 43.7 | 41.8 | 1.8 | -13.99 | -2.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 88-96 | 47.8 | 46.6 | 1.2 | -10.74 | -5.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 22-43 | 33.8 | 39.8 | -6.0 | -21.18 | -32.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 24-27 | 47.1 | 39.7 | 7.4 | -3.08 | -6.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 132-190 | 41.0 | 41.1 | -0.1 | -24.12 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 20-26 | 43.5 | 41.1 | 2.4 | -4.71 | -10.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 46-43 | 51.7 | 46.2 | 5.5 | +0.23 | 0.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 184-232 | 44.2 | 41.2 | 3.0 | +6.29 | 1.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 186-240 | 43.7 | 41.2 | 2.5 | +0.54 | 0.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 76-74 | 50.7 | 46.1 | 4.5 | -2.41 | -1.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 45-40 | 52.9 | 40.9 | 12.0 | +23.92 | 28.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 157-179 | 46.7 | 41.6 | 5.1 | +27.69 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 94-134 | 41.2 | 40.4 | 0.9 | -12.55 | -5.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 179-193 | 48.1 | 42.7 | 5.4 | +34.09 | 9.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 158-167 | 48.6 | 43.1 | 5.5 | +33.49 | 10.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 100-134 | 42.7 | 39.7 | 3.0 | +18.67 | 8.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 157-179 | 46.7 | 41.6 | 5.1 | +27.69 | 8.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 87-69 | 55.8 | 46.8 | 8.9 | +31.05 | 19.9 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 52-53 | 49.5 | 48.7 | 0.8 | +4.34 | 4.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 45-35 | 56.2 | 47.9 | 8.3 | +5.95 | 7.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 45-45 | 50.0 | 46.7 | 3.3 | -3.3 | -3.7 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 113-273 | 29.3 | 30.1 | -0.9 | -47.13 | -12.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 79-78 | 50.3 | 51.2 | -0.9 | -4.5 | -2.9 |  |  | no edge shown yet |
| rlm_quiet | total | 182-182 | 50.0 | 50.0 | 0.0 | -13.86 | -3.8 |  |  | no edge shown yet |
| pin_move | moneyline | 188-192 | 49.5 | 47.1 | 2.4 | +26.67 | 7.0 |  |  | no edge shown yet |
| pin_move | spread | 267-260 | 50.7 | 50.5 | 0.2 | -16.22 | -3.1 |  |  | no edge shown yet |
| pin_move | total | 271-278 | 49.4 | 50.0 | -0.6 | -31.14 | -5.7 |  |  | no edge shown yet |
| money_delta | moneyline | 95-209 | 31.2 | 31.2 | 0.1 | -19.41 | -6.4 |  |  | DROP: below break-even |
| money_delta | spread | 119-121 | 49.6 | 50.5 | -0.9 | -13.14 | -5.5 |  |  | no edge shown yet |
| money_delta | total | 186-153 | 54.9 | 50.0 | 4.9 | +17.78 | 5.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 57-139 | 29.1 | 30.7 | -1.6 | -16.67 | -8.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 35-25 | 58.3 | 50.4 | 8.0 | +6.71 | 11.2 |  |  | no edge shown yet |
| pin_rlm | total | 94-76 | 55.3 | 50.0 | 5.3 | +10.51 | 6.2 |  |  | no edge shown yet |
| follow_move | moneyline | 393-417 | 48.5 | 48.7 | -0.2 | -75.98 | -9.4 |  |  | DROP: below break-even |
| follow_move | spread | 335-324 | 50.8 | 50.4 | 0.5 | -15.94 | -2.4 |  |  | no edge shown yet |
| follow_move | total | 408-399 | 50.6 | 50.0 | 0.6 | -26.78 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 74-185 | 28.6 | 30.2 | -1.6 | -29.47 | -11.4 |  |  | DROP: below break-even |
| rlm_ratio | spread | 44-37 | 54.3 | 50.4 | 3.9 | +3.12 | 3.9 |  |  | no edge shown yet |
| rlm_ratio | total | 154-129 | 54.4 | 50.0 | 4.4 | +12.36 | 4.4 |  |  | no edge shown yet |
| money_level | moneyline | 596-278 | 68.2 | 66.5 | 1.7 | -53.47 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 421-394 | 51.7 | 49.4 | 2.2 | -14.92 | -1.8 |  |  | no edge shown yet |
| money_level | total | 456-481 | 48.7 | 50.0 | -1.3 | -71.36 | -7.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 335-466 | 41.8 | 44.0 | -2.2 | -95.68 | -11.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 403-404 | 49.9 | 49.7 | 0.2 | -40.87 | -5.1 |  |  | no edge shown yet |
| sharp_gap | total | 449-443 | 50.3 | 50.0 | 0.3 | -33.92 | -3.8 |  |  | no edge shown yet |
| money_moving | moneyline | 343-457 | 42.9 | 44.7 | -1.9 | -91.76 | -11.5 |  |  | DROP: below break-even |
| money_moving | spread | 405-402 | 50.2 | 49.7 | 0.5 | -37.1 | -4.6 |  |  | no edge shown yet |
| money_moving | total | 450-448 | 50.1 | 50.0 | 0.1 | -37.96 | -4.2 |  |  | no edge shown yet |
| pin_value | moneyline | 24-50 | 32.4 | 38.9 | -6.4 | +12.36 | 16.7 |  |  | DROP: below break-even |
| pin_value | spread | 227-202 | 52.9 | 50.1 | 2.8 | -4.54 | -1.1 |  |  | no edge shown yet |
| pin_value | total | 253-228 | 52.6 | 50.0 | 2.6 | -0.93 | -0.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 239-188 | 56.0 | 57.2 | -1.2 | -31.61 | -7.4 |  |  | no edge shown yet |
| consensus_gap | spread | 82-74 | 52.6 | 49.8 | 2.8 | -3.21 | -2.1 |  |  | no edge shown yet |
| consensus_gap | total | 111-92 | 54.7 | 50.0 | 4.7 | +7.09 | 3.5 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 195-82 | 70.4 | 68.4 | 2.0 | -7.38 | -2.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 154-155 | 49.8 | 47.1 | 2.7 | +22.45 | 7.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 113-273 | 29.3 | 30.1 | -0.9 | -47.13 | -12.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 63-93 | 40.4 | 30.2 | 10.2 | +34.36 | 22.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 77-60 | 56.2 | 58.9 | -2.7 | -19.77 | -14.4 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 247-123 | 66.8 | 66.5 | 0.3 | -32.2 | -8.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 320-444 | 41.9 | 44.0 | -2.1 | -87.35 | -11.4 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 171-245 | 41.1 | 43.8 | -2.7 | -48.35 | -11.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 164-243 | 40.3 | 43.1 | -2.8 | -47.42 | -11.7 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 227-147 | 60.7 | 61.7 | -1.0 | -40.41 | -10.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 218-147 | 59.7 | 61.1 | -1.4 | -42.42 | -11.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 74-185 | 28.6 | 30.2 | -1.6 | -29.47 | -11.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 62-163 | 27.6 | 29.8 | -2.2 | -21.53 | -9.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 72-180 | 28.6 | 30.2 | -1.6 | -27.49 | -10.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 57-153 | 27.1 | 29.4 | -2.3 | -16.61 | -7.9 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 63-161 | 28.1 | 29.6 | -1.5 | -18.09 | -8.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 74-185 | 28.6 | 30.2 | -1.6 | -29.47 | -11.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 83-94 | 46.9 | 52.9 | -6.0 | -20.61 | -11.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-30 | 14.3 | 30.6 | -16.3 | -23.52 | -67.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 5-21 | 19.2 | 29.4 | -10.2 | -14.04 | -54.0 |  |  | keep collecting (26/30) |
| consensus_gap+sharp_gap | moneyline | 81-96 | 45.8 | 51.7 | -6.0 | -21.71 | -12.3 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-15 | 31.8 | 31.3 | 0.5 | -5.3 | -24.1 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | moneyline | 10-16 | 38.5 | 37.3 | 1.1 | -5.58 | -21.5 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | moneyline | 56-133 | 29.6 | 30.5 | -0.9 | -11.97 | -6.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 57-139 | 29.1 | 30.7 | -1.6 | -16.67 | -8.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-22 | 37.1 | 37.6 | -0.5 | +10.49 | 30.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-25 | 34.2 | 34.8 | -0.6 | -10.69 | -28.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 49-26 | 65.3 | 57.4 | 7.9 | +16.52 | 22.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 94-63 | 59.9 | 64.8 | -5.0 | -14.05 | -8.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 14-28 | 33.3 | 31.4 | 2.0 | +8.21 | 19.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 51-126 | 28.8 | 32.2 | -3.4 | -33.57 | -19.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 49-96 | 33.8 | 30.5 | 3.3 | +11.51 | 7.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 85-194 | 30.5 | 30.7 | -0.3 | -14.86 | -5.3 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 31-61 | 33.7 | 31.6 | 2.1 | +0.19 | 0.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 31-85 | 26.7 | 30.8 | -4.1 | -21.36 | -18.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 39-104 | 27.3 | 30.3 | -3.0 | -24.27 | -17.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 40-111 | 26.5 | 30.8 | -4.3 | -29.6 | -19.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 85-191 | 30.8 | 30.6 | 0.2 | -11.86 | -4.3 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 81-116 | 41.1 | 40.7 | 0.4 | +9.97 | 5.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 50-92 | 35.2 | 30.8 | 4.4 | +16.88 | 11.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 43-75 | 36.4 | 30.8 | 5.6 | +20.11 | 17.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 78-120 | 39.4 | 40.0 | -0.6 | +6.4 | 3.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 38-80 | 32.2 | 29.4 | 2.8 | +15.54 | 13.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 49-96 | 33.8 | 30.5 | 3.3 | +11.51 | 7.9 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-11 | 26.7 | 43.1 | -16.5 | +2.32 | 15.4 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | moneyline | 2-7 | 22.2 | 29.4 | -7.2 | +4.98 | 55.3 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 19-25 | 43.2 | 36.0 | 7.2 | -2.21 | -5.0 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-12 | 36.8 | 59.8 | -22.9 | -7.52 | -39.6 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 7-16 | 30.4 | 43.7 | -13.3 | -8.75 | -38.1 |  |  | keep collecting (23/30) |
| money_delta+pin_value | moneyline | 7-18 | 28.0 | 29.4 | -1.4 | +10.38 | 41.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | moneyline | 12-30 | 28.6 | 36.3 | -7.7 | +6.52 | 15.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 12-32 | 27.3 | 37.8 | -10.6 | +4.52 | 10.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-13 | 13.3 | 29.4 | -16.1 | -9.98 | -66.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 29.4 | -16.9 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 182-172 | 51.4 | 50.5 | 0.9 | -4.85 | -1.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 403-402 | 50.1 | 49.7 | 0.4 | -38.87 | -4.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 79-78 | 50.3 | 51.2 | -0.9 | -4.5 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 310-295 | 51.2 | 49.4 | 1.8 | -16.18 | -2.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 310-297 | 51.1 | 49.4 | 1.7 | -18.18 | -3.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 44-47 | 48.4 | 51.4 | -3.1 | -6.0 | -6.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 59-55 | 51.8 | 49.9 | 1.9 | -3.95 | -3.5 |  |  | no edge shown yet |
| follow_move+money_level | spread | 155-134 | 53.6 | 49.9 | 3.7 | +7.66 | 2.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 164-146 | 52.9 | 50.2 | 2.7 | +3.54 | 1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 164-148 | 52.6 | 50.2 | 2.4 | +1.54 | 0.5 |  |  | no edge shown yet |
| money_level+pin_move | spread | 131-117 | 52.8 | 49.9 | 2.9 | +1.32 | 0.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 141-129 | 52.2 | 50.1 | 2.1 | -1.85 | -0.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 141-130 | 52.0 | 50.1 | 1.9 | -2.85 | -1.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 35-32 | 52.2 | 49.9 | 2.4 | -0.51 | -0.8 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 74-77 | 49.0 | 50.4 | -1.4 | -10.28 | -6.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 73-77 | 48.7 | 50.4 | -1.7 | -11.15 | -7.4 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 39-34 | 53.4 | 49.2 | 4.2 | -0.47 | -0.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 38-39 | 49.4 | 49.6 | -0.3 | -6.24 | -8.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 38-39 | 49.4 | 49.6 | -0.3 | -6.24 | -8.1 |  |  | no edge shown yet |
| money_level+pin_value | spread | 105-91 | 53.6 | 49.5 | 4.1 | -0.37 | -0.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 104-101 | 50.7 | 49.8 | 0.9 | -10.92 | -5.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 104-101 | 50.7 | 49.8 | 0.9 | -10.92 | -5.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 46-51 | 47.4 | 50.9 | -3.5 | -8.77 | -9.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 44-37 | 54.3 | 50.4 | 3.9 | +3.12 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 15-16 | 48.4 | 50.8 | -2.4 | -2.32 | -7.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 44-37 | 54.3 | 50.4 | 3.9 | +3.12 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 44-37 | 54.3 | 50.4 | 3.9 | +3.12 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 67-44 | 60.4 | 50.5 | 9.8 | +14.86 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 99-88 | 52.9 | 50.6 | 2.3 | -1.43 | -0.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 27-27 | 50.0 | 50.3 | -0.3 | -3.49 | -6.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 20-11 | 64.5 | 50.3 | 14.2 | +6.37 | 20.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 4-3 | 57.1 | 52.8 | 4.4 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | spread | 12-13 | 48.0 | 51.9 | -3.9 | -2.34 | -9.4 |  |  | keep collecting (25/30) |
| money_delta+rlm_quiet | spread | 17-26 | 39.5 | 51.0 | -11.4 | -10.22 | -23.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 25-26 | 49.0 | 51.1 | -2.1 | -3.07 | -6.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 11-11 | 50.0 | 51.5 | -1.5 | -0.91 | -4.1 |  |  | keep collecting (22/30) |
| rlm_quiet+sharp_gap | spread | 25-26 | 49.0 | 51.1 | -2.1 | -3.07 | -6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 10-6 | 62.5 | 50.7 | 11.8 | +2.69 | 16.8 |  |  | keep collecting (16/30) |
| money_delta+pin_move | spread | 35-39 | 47.3 | 50.7 | -3.4 | -7.42 | -10.0 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 35-23 | 60.3 | 50.4 | 10.0 | +7.81 | 13.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 35-25 | 58.3 | 50.4 | 8.0 | +6.71 | 11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 35-25 | 58.3 | 50.4 | 8.0 | +6.71 | 11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 13-10 | 56.5 | 50.4 | 6.2 | +1.45 | 6.3 |  |  | keep collecting (23/30) |
| pin_rlm+sharp_gap | spread | 35-25 | 58.3 | 50.4 | 8.0 | +6.71 | 11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 51.7 | 28.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 27-20 | 57.4 | 49.9 | 7.5 | +4.62 | 9.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 32-21 | 60.4 | 50.3 | 10.1 | +8.08 | 15.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 9-5 | 64.3 | 50.0 | 14.3 | +2.9 | 20.7 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | spread | 27-17 | 61.4 | 50.4 | 11.0 | +7.63 | 17.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 16-12 | 57.1 | 51.0 | 6.2 | +2.57 | 9.2 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | spread | 9-6 | 60.0 | 51.3 | 8.7 | +2.33 | 15.5 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | spread | 27-17 | 61.4 | 50.4 | 11.0 | +7.63 | 17.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 18-12 | 60.0 | 49.8 | 10.2 | +4.26 | 14.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 5-6 | 45.5 | 50.3 | -4.8 | -1.66 | -15.1 |  |  | keep collecting (11/30) |
| money_delta+money_moving | total | 141-120 | 54.0 | 50.0 | 4.0 | +9.5 | 3.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 142-119 | 54.4 | 50.0 | 4.4 | +11.41 | 4.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 438-434 | 50.2 | 50.0 | 0.2 | -34.92 | -4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 182-182 | 50.0 | 50.0 | 0.0 | -13.86 | -3.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 42-30 | 58.3 | 50.0 | 8.3 | +7.39 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 67-57 | 54.0 | 50.0 | 4.0 | +2.02 | 1.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 58-43 | 57.4 | 50.0 | 7.4 | +8.98 | 8.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 35-31 | 53.0 | 50.0 | 3.0 | +0.15 | 0.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 59-49 | 54.6 | 50.0 | 4.6 | +3.64 | 3.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 58-44 | 56.9 | 50.0 | 6.9 | +7.98 | 7.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 193-198 | 49.4 | 50.0 | -0.6 | -23.97 | -6.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 254-250 | 50.4 | 50.0 | 0.4 | -18.2 | -3.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 207-214 | 49.2 | 50.0 | -0.8 | -25.13 | -6.0 |  |  | no edge shown yet |
| follow_move+pin_value | total | 107-92 | 53.8 | 50.0 | 3.8 | +4.31 | 2.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 258-253 | 50.5 | 50.0 | 0.5 | -17.57 | -3.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 218-230 | 48.7 | 50.0 | -1.3 | -33.75 | -7.5 |  |  | DROP: below break-even |
| money_level+pin_move | total | 133-149 | 47.2 | 50.0 | -2.8 | -29.33 | -10.4 |  |  | DROP: below break-even |
| money_level+pin_value | total | 138-133 | 50.9 | 50.0 | 0.9 | -10.3 | -3.8 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 216-227 | 48.8 | 50.0 | -1.2 | -32.5 | -7.3 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 161-168 | 48.9 | 50.0 | -1.1 | -21.21 | -6.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 114-105 | 52.1 | 50.0 | 2.1 | -2.28 | -1.0 |  |  | no edge shown yet |
| pin_move+pin_value | total | 116-115 | 50.2 | 50.0 | 0.2 | -10.72 | -4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 159-171 | 48.2 | 50.0 | -1.8 | -25.99 | -7.9 |  |  | DROP: below break-even |
| pin_value+sharp_gap | total | 115-108 | 51.6 | 50.0 | 1.6 | -4.45 | -2.0 |  |  | no edge shown yet |
| follow_move+money_delta | total | 97-89 | 52.2 | 50.0 | 2.2 | +0.02 | 0.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 61-58 | 51.3 | 50.0 | 1.3 | -2.01 | -1.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 59-53 | 52.7 | 50.0 | 2.7 | +1.39 | 1.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 85-85 | 50.0 | 50.0 | 0.0 | -6.5 | -3.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 154-129 | 54.4 | 50.0 | 4.4 | +12.36 | 4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 77-63 | 55.0 | 50.0 | 5.0 | +7.8 | 5.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 125-106 | 54.1 | 50.0 | 4.1 | +9.17 | 4.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 151-126 | 54.5 | 50.0 | 4.5 | +12.63 | 4.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 106-93 | 53.3 | 50.0 | 3.3 | +4.72 | 2.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 124-110 | 53.0 | 50.0 | 3.0 | +4.21 | 1.8 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 154-129 | 54.4 | 50.0 | 4.4 | +12.36 | 4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 21-6 | 77.8 | 50.0 | 27.8 | +13.02 | 48.2 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_quiet | total | 13-10 | 56.5 | 50.0 | 6.5 | +1.83 | 8.0 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | total | 15-5 | 75.0 | 50.0 | 25.0 | +8.52 | 42.6 |  |  | keep collecting (20/30) |
| money_delta+pin_value | total | 45-28 | 61.6 | 50.0 | 11.6 | +12.86 | 17.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 38-33 | 53.5 | 50.0 | 3.5 | +1.7 | 2.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 35-23 | 60.3 | 50.0 | 10.3 | +8.66 | 14.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 81-66 | 55.1 | 50.0 | 5.1 | +8.56 | 5.8 |  |  | no edge shown yet |
| money_delta+money_level | total | 34-39 | 46.6 | 50.0 | -3.4 | -8.01 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 47-37 | 56.0 | 50.0 | 6.0 | +6.25 | 7.4 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 18-15 | 54.5 | 50.0 | 4.5 | +1.55 | 4.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 36-29 | 55.4 | 50.0 | 5.4 | +3.65 | 5.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 93-74 | 55.7 | 50.0 | 5.7 | +11.55 | 6.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 94-76 | 55.3 | 50.0 | 5.3 | +10.51 | 6.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 83-71 | 53.9 | 50.0 | 3.9 | +5.3 | 3.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 81-66 | 55.1 | 50.0 | 5.1 | +8.56 | 5.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 94-76 | 55.3 | 50.0 | 5.3 | +10.51 | 6.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 53-48 | 52.5 | 50.0 | 2.5 | +0.8 | 0.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 8-5 | 61.5 | 50.0 | 11.5 | +2.25 | 17.3 |  |  | keep collecting (13/30) |
| pin_rlm+pin_value | total | 30-22 | 57.7 | 50.0 | 7.7 | +5.23 | 10.1 |  |  | no edge shown yet |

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
| rlm_quiet | both | 72-94 | 43.4 | 37.9 | 5.4 | +26.02 | 15.7 | 0.37 | 42.8 | DROP: below break-even |
| pin_move | both | 24-42 | 36.4 | 50.8 | -14.4 | -19.77 | -30.0 | 0.44 | 48.5 | DROP: below break-even |
| money_delta | both | 16-15 | 51.6 | 39.4 | 12.2 | +9.1 | 29.4 | 0.81 | 54.8 | no edge shown yet |
| pin_rlm | both | 2-8 | 20.0 | 38.9 | -18.9 | -6.07 | -60.7 | -0.3 | 50.0 | keep collecting (10/30) |
| follow_move | both | 1321-1176 | 52.9 | 50.6 | 2.3 | -67.35 | -2.7 | 0.13 | 40.3 | no edge shown yet |
| rlm_ratio | both | 50-44 | 53.2 | 38.8 | 14.4 | +40.29 | 42.9 | 0.46 | 52.1 | no edge shown yet |
| money_level | both | 317-210 | 60.2 | 58.1 | 2.1 | -19.15 | -3.6 | -0.1 | 40.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 259-229 | 53.1 | 48.4 | 4.6 | +37.18 | 7.6 | 0.22 | 43.2 | no edge shown yet |
| money_moving | both | 199-154 | 56.4 | 50.1 | 6.2 | +35.08 | 9.9 | 0.21 | 44.8 | no edge shown yet |
| pin_value | both | 90-96 | 48.4 | 49.1 | -0.7 | -16.13 | -8.7 | 0.1 | 37.6 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.2 | -34.5 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 651-686 | 48.7 | 50.7 | -2.0 | -114.05 | -8.5 | 0.41 | 45.5 | DROP: below break-even |
| consensus_gap+money_level | both | 74-52 | 58.7 | 63.4 | -4.7 | -12.1 | -9.6 | 0.09 | 42.1 | no edge shown yet |
| consensus_gap+money_moving | both | 34-33 | 50.7 | 49.4 | 1.3 | +3.15 | 4.7 | 0.5 | 47.8 | no edge shown yet |
| consensus_gap+pin_value | both | 37-42 | 46.8 | 47.4 | -0.6 | -9.88 | -12.5 | 0.26 | 41.8 | no edge shown yet |
| follow_move+rlm_quiet | both | 72-94 | 43.4 | 37.9 | 5.4 | +26.02 | 15.7 | 0.37 | 42.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 50-44 | 53.2 | 38.8 | 14.4 | +40.29 | 42.9 | 0.46 | 52.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 130-83 | 61.0 | 49.0 | 12.1 | +46.11 | 21.6 | 0.45 | 47.4 | !! CHECK: follow_move+sharp_gap early both all sits +12.1 pts from its base (49.0%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 121-71 | 63.0 | 56.1 | 6.9 | +10.47 | 5.5 | 0.09 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 18-14 | 56.2 | 50.4 | 5.8 | +2.03 | 6.3 | 0.46 | 43.8 | no edge shown yet |
| money_moving+pin_value | both | 15-9 | 62.5 | 50.9 | 11.6 | +4.27 | 17.8 | 0.4 | 45.8 | keep collecting (24/30) |
| rlm_quiet+rlm_ratio | both | 30-27 | 52.6 | 36.3 | 16.3 | +36.56 | 64.1 | 0.04 | 45.6 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 34-35 | 49.3 | 37.5 | 11.8 | +32.24 | 46.7 | 0.15 | 43.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 50-44 | 53.2 | 38.8 | 14.4 | +40.29 | 42.9 | 0.46 | 52.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 180-119 | 60.2 | 54.8 | 5.4 | +5.64 | 1.9 | 0.09 | 43.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 123-96 | 56.2 | 47.7 | 8.5 | +42.27 | 19.3 | 0.35 | 47.5 | no edge shown yet |
| money_delta+money_level | both | 6-6 | 50.0 | 42.8 | 7.2 | +4.57 | 38.1 | 1.3 | 75.0 | keep collecting (12/30) |
| money_delta+money_moving | both | 15-15 | 50.0 | 39.1 | 10.9 | +8.19 | 27.3 | 0.83 | 56.7 | no edge shown yet |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 13-13 | 50.0 | 38.3 | 11.7 | +8.45 | 32.5 | 0.96 | 65.4 | keep collecting (26/30) |
| pin_value+sharp_gap | both | 17-15 | 53.1 | 50.0 | 3.1 | +0.16 | 0.5 | 0.09 | 37.5 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 101-83 | 54.9 | 54.4 | 0.5 | -1.11 | -0.6 | 0.93 | 55.4 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.4 | 9.6 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 30-27 | 52.6 | 49.2 | 3.4 | -0.56 | -1.0 | -0.23 | 24.6 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-6 | 25.0 | 44.6 | -19.6 | -4.26 | -53.2 | -0.47 | 25.0 | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 52-69 | 43.0 | 49.1 | -6.1 | -9.73 | -8.0 | 0.48 | 43.8 | DROP: below break-even |
| follow_move+money_level | both | 157-77 | 67.1 | 59.0 | 8.1 | +2.91 | 1.2 | 0.18 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 18-17 | 51.4 | 42.2 | 9.3 | +1.87 | 5.3 | 1.2 | 65.7 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.4 | 20.3 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 99-63 | 61.1 | 50.9 | 10.2 | +32.73 | 20.2 | 0.48 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.1 | 34.9 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 9-7 | 56.2 | 40.2 | 16.0 | +6.51 | 40.7 | 1.07 | 62.5 | keep collecting (16/30) |
| money_delta+rlm_quiet | both | 4-4 | 50.0 | 33.4 | 16.6 | +4.18 | 52.3 | 0.42 | 50.0 | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 26-29 | 47.3 | 38.5 | 8.8 | +23.67 | 43.0 | 0.52 | 43.6 | no edge shown yet |
| money_moving+rlm_ratio | both | 25-20 | 55.6 | 38.4 | 17.1 | +30.51 | 67.8 | 0.94 | 57.8 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 7-4 | 63.6 | 40.2 | 23.4 | +11.07 | 100.6 | 0.75 | 63.6 | keep collecting (11/30) |
| pin_move+pin_value | both | 9-20 | 31.0 | 50.2 | -19.2 | -11.87 | -40.9 | 0.32 | 37.9 | keep collecting (29/30) |
| follow_move+pin_move | both | 15-19 | 44.1 | 49.6 | -5.5 | -4.29 | -12.6 | 0.48 | 47.1 | no edge shown yet |
| consensus_gap+pin_move | both | 6-8 | 42.9 | 52.6 | -9.7 | -2.91 | -20.8 | 0.08 | 42.9 | keep collecting (14/30) |
| money_level+pin_move | both | 6-10 | 37.5 | 51.0 | -13.5 | -5.17 | -32.3 | 0.32 | 37.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-4 | 33.3 | 38.7 | -5.4 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 2-4 | 33.3 | 38.7 | -5.4 | -2.07 | -34.6 | -1.18 | 33.3 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 2-8 | 20.0 | 38.9 | -18.9 | -6.07 | -60.7 | -0.3 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.9 | -50.9 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.2 | -50.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 4-11 | 26.7 | 46.9 | -20.2 | -8.02 | -53.5 | 0.4 | 40.0 | keep collecting (15/30) |
| money_level+pin_rlm | both | 2-3 | 40.0 | 49.5 | -9.5 | -1.07 | -21.5 | 0.74 | 60.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 2-4 | 33.3 | 38.7 | -5.4 | -2.07 | -34.6 | 0.28 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 33.1 | 16.9 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-4 | 60.0 | 36.8 | 23.2 | +6.9 | 69.0 | 1.74 | 80.0 | keep collecting (10/30) |
| money_moving+pin_rlm | both | 1-3 | 25.0 | 44.0 | -19.0 | -2.0 | -50.0 | 0.07 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 52.8 | -10.0 | -1.2 | -17.2 | 0.81 | 71.4 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.12 | -52.9 | -0.35 | 50.0 | keep collecting (4/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.0 | 12.0 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 39-65 | 37.5 | 30.8 | 6.7 | +24.83 | 23.9 | 0.33 | 42.3 | DROP: below break-even |
| rlm_quiet | spread | 5-3 | 62.5 | 48.8 | 13.7 | +1.56 | 19.5 | -0.62 | 12.5 | keep collecting (8/30) |
| rlm_quiet | total | 28-26 | 51.9 | 50.2 | 1.7 | -0.37 | -0.7 | 0.61 | 48.1 | no edge shown yet |
| pin_move | moneyline | 6-11 | 35.3 | 53.8 | -18.5 | -5.25 | -30.9 | 0.82 | 64.7 | keep collecting (17/30) |
| pin_move | spread | 6-14 | 30.0 | 49.3 | -19.3 | -8.56 | -42.8 | 0.3 | 35.0 | keep collecting (20/30) |
| pin_move | total | 12-17 | 41.4 | 50.0 | -8.6 | -5.96 | -20.6 | 0.31 | 48.3 | keep collecting (29/30) |
| money_delta | moneyline | 5-10 | 33.3 | 28.2 | 5.1 | +4.19 | 27.9 | 0.47 | 66.7 | keep collecting (15/30) |
| money_delta | spread | 2-1 | 66.7 | 49.2 | 17.4 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| money_delta | total | 9-4 | 69.2 | 50.1 | 19.1 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-8 | 11.1 | 37.9 | -26.8 | -7.07 | -78.6 | -0.33 | 55.6 | keep collecting (9/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 518-396 | 56.7 | 51.7 | 5.0 | -26.46 | -2.9 | 0.06 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 359-357 | 50.1 | 50.1 | 0.1 | -23.44 | -3.3 | 0.02 | 33.2 | no edge shown yet |
| follow_move | total | 444-423 | 51.2 | 50.0 | 1.2 | -17.46 | -2.0 | 0.29 | 43.9 | no edge shown yet |
| rlm_ratio | moneyline | 23-30 | 43.4 | 29.9 | 13.5 | +29.37 | 55.4 | 0.29 | 50.9 | no edge shown yet |
| rlm_ratio | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.84 | 12.0 | 0.29 | 14.3 | keep collecting (7/30) |
| rlm_ratio | total | 23-11 | 67.6 | 50.2 | 17.5 | +10.08 | 29.7 | 0.76 | 61.8 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-88 | 67.4 | 66.0 | 1.5 | -19.7 | -7.3 | -0.2 | 42.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 23-23 | 50.0 | 49.3 | 0.7 | -2.17 | -4.7 | 0.89 | 52.2 | no edge shown yet |
| money_level | total | 112-99 | 53.1 | 49.9 | 3.2 | +2.73 | 1.3 | -0.19 | 34.1 | no edge shown yet |
| sharp_gap | moneyline | 119-124 | 49.0 | 46.9 | 2.1 | +14.93 | 6.1 | 0.1 | 45.7 | no edge shown yet |
| sharp_gap | spread | 25-21 | 54.3 | 49.8 | 4.5 | +1.58 | 3.4 | 0.76 | 45.7 | no edge shown yet |
| sharp_gap | total | 115-84 | 57.8 | 50.0 | 7.8 | +20.67 | 10.4 | 0.24 | 39.7 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 92-81 | 53.2 | 50.4 | 2.8 | +10.66 | 6.2 | 0.1 | 48.6 | no edge shown yet |
| money_moving | spread | 22-10 | 68.8 | 49.4 | 19.3 | +9.84 | 30.8 | 0.5 | 46.9 | PROMOTE: beats break-even and its own base rate |
| money_moving | total | 85-63 | 57.4 | 50.0 | 7.4 | +14.58 | 9.8 | 0.28 | 39.9 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.1 | -21.9 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 42-43 | 49.4 | 49.4 | 0.0 | -6.35 | -7.5 | 0.25 | 37.6 | no edge shown yet |
| pin_value | total | 46-44 | 51.1 | 50.0 | 1.1 | -2.48 | -2.8 | -0.11 | 34.4 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.3 | -19.0 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 296-368 | 44.6 | 51.7 | -7.1 | -109.74 | -16.5 | 0.32 | 45.0 | DROP: below break-even |
| consensus_gap | spread | 162-129 | 55.7 | 49.2 | 6.5 | +11.19 | 3.8 | 0.33 | 40.5 | no edge shown yet |
| consensus_gap | total | 193-189 | 50.5 | 50.0 | 0.5 | -15.51 | -4.1 | 0.63 | 50.0 | no edge shown yet |
| money_level+sharp_gap | moneyline | 89-49 | 64.5 | 60.7 | 3.8 | -6.96 | -5.0 | -0.11 | 45.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 54-45 | 54.5 | 58.6 | -4.0 | -5.09 | -5.1 | 0.66 | 51.5 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.1 | -10.9 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 36.2 | 9.3 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 39-65 | 37.5 | 30.8 | 6.7 | +24.83 | 23.9 | 0.33 | 42.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 59-28 | 67.8 | 63.8 | 4.1 | -3.05 | -3.5 | -0.1 | 50.6 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-53 | 38.4 | 49.0 | -10.6 | -10.55 | -12.3 | 0.47 | 46.5 | DROP: below break-even |
| follow_move+money_level | moneyline | 97-30 | 76.4 | 67.0 | 9.4 | -4.71 | -3.7 | -0.05 | 44.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 54-32 | 62.8 | 52.0 | 10.8 | +22.55 | 26.2 | 0.31 | 48.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 57-38 | 60.0 | 68.1 | -8.1 | -13.04 | -13.7 | -0.02 | 44.2 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 61-40 | 60.4 | 48.1 | 12.3 | +26.2 | 25.9 | 0.24 | 46.5 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 51-54 | 48.6 | 45.2 | 3.3 | +18.75 | 17.9 | 0.3 | 53.3 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 19-28 | 40.4 | 49.5 | -9.1 | -5.08 | -10.8 | 0.52 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 23-30 | 43.4 | 29.9 | 13.5 | +29.37 | 55.4 | 0.29 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 17-21 | 44.7 | 29.4 | 15.3 | +30.7 | 80.8 | -0.1 | 42.1 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 17-25 | 40.5 | 29.3 | 11.2 | +26.7 | 63.6 | -0.06 | 42.9 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 23-30 | 43.4 | 29.9 | 13.5 | +29.37 | 55.4 | 0.29 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.2 | 11.8 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-22 | 37.1 | 32.0 | 5.2 | +18.84 | 53.8 | 0.71 | 48.6 | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 12-14 | 46.2 | 29.9 | 16.2 | +24.43 | 94.0 | 1.13 | 61.5 | keep collecting (26/30) |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 28.2 | 5.1 | +4.19 | 27.9 | 0.47 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 28.2 | 7.5 | +5.19 | 37.1 | 0.5 | 71.4 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 2-4 | 33.3 | 57.3 | -23.9 | -2.45 | -40.8 | 0.52 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +0.56 | 7.1 | 0.41 | 62.5 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-3 | 40.0 | 54.4 | -14.4 | -1.87 | -37.4 | 0.42 | 60.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-8 | 11.1 | 37.9 | -26.8 | -7.07 | -78.6 | -0.33 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-4 | 33.3 | 42.7 | -9.4 | -2.87 | -47.8 | 0.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | moneyline | 6-9 | 40.0 | 31.1 | 8.9 | -1.33 | -8.9 | 1.27 | 73.3 | keep collecting (15/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | 0.34 | 60.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 28.2 | 28.9 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 28.2 | 21.8 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 28.2 | 38.4 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 42.7 | -42.7 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 28.2 | 21.8 | +4.84 | 121.0 | 2.15 | 100.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-6 | 50.0 | 47.7 | 2.3 | -0.84 | -7.0 | 1.58 | 66.7 | keep collecting (12/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 47.7 | 38.0 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 20-13 | 60.6 | 48.5 | 12.1 | +4.02 | 12.2 | 0.36 | 39.4 | no edge shown yet |
| follow_move+rlm_quiet | spread | 5-3 | 62.5 | 48.8 | 13.7 | +1.56 | 19.5 | -0.62 | 12.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-8 | 61.9 | 48.8 | 13.1 | +3.84 | 18.3 | 0.86 | 42.9 | keep collecting (21/30) |
| money_level+money_moving | spread | 14-9 | 60.9 | 49.1 | 11.8 | +3.78 | 16.4 | 0.96 | 60.9 | keep collecting (23/30) |
| money_level+pin_value | spread | 4-5 | 44.4 | 49.2 | -4.8 | -1.58 | -17.5 | 0.67 | 66.7 | keep collecting (9/30) |
| money_moving+pin_value | spread | 5-4 | 55.6 | 49.7 | 5.8 | +0.25 | 2.8 | 0.56 | 55.6 | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.84 | 12.0 | 0.29 | 14.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 2-1 | 66.7 | 49.2 | 17.4 | +0.83 | 27.8 | 0.33 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 19-17 | 52.8 | 49.4 | 3.4 | +0.19 | 0.5 | 1.03 | 50.0 | no edge shown yet |
| money_moving+sharp_gap | spread | 14-8 | 63.6 | 49.6 | 14.1 | +4.7 | 21.4 | 0.73 | 50.0 | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.41 | -6.9 | 0.67 | 66.7 | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 12-16 | 42.9 | 48.5 | -5.7 | -5.62 | -20.1 | 1.0 | 50.0 | keep collecting (28/30) |
| consensus_gap+sharp_gap | spread | 6-3 | 66.7 | 47.7 | 19.0 | +2.16 | 24.0 | 1.89 | 66.7 | keep collecting (9/30) |
| follow_move+money_level | spread | 15-11 | 57.7 | 48.6 | 9.1 | +2.74 | 10.5 | 0.81 | 46.2 | keep collecting (26/30) |
| follow_move+pin_value | spread | 14-10 | 58.3 | 49.0 | 9.3 | +2.21 | 9.2 | 0.12 | 25.0 | keep collecting (24/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 47.7 | 52.3 | +1.83 | 91.6 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_moving | spread | 11-3 | 78.6 | 48.3 | 30.2 | +7.07 | 50.5 | 0.64 | 42.9 | keep collecting (14/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.7 | 52.3 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-2 | 60.0 | 51.4 | 8.6 | +0.93 | 18.6 | 1.0 | 20.0 | keep collecting (5/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-9 | 25.0 | 48.8 | -23.8 | -6.41 | -53.4 | 0.42 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 2-3 | 40.0 | 48.6 | -8.6 | -1.32 | -26.4 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.3 | -23.0 | 0.1 | 20.0 | keep collecting (10/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.8 | 26.2 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 49.2 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.2 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 28-26 | 51.9 | 50.2 | 1.7 | -0.37 | -0.7 | 0.61 | 48.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 48-34 | 58.5 | 49.9 | 8.6 | +9.74 | 11.9 | 0.06 | 41.5 | no edge shown yet |
| money_level+sharp_gap | total | 72-53 | 57.6 | 49.9 | 7.7 | +12.41 | 9.9 | 0.03 | 38.4 | no edge shown yet |
| money_moving+sharp_gap | total | 58-34 | 63.0 | 50.0 | 13.0 | +18.82 | 20.5 | 0.33 | 40.2 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 14-8 | 63.6 | 50.0 | 13.7 | +4.61 | 20.9 | 0.32 | 31.8 | keep collecting (22/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.1 | 21.3 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 14-10 | 58.3 | 50.0 | 8.4 | +2.57 | 10.7 | 0.08 | 29.2 | keep collecting (24/30) |
| follow_move+money_level | total | 45-36 | 55.6 | 49.9 | 5.7 | +4.88 | 6.0 | 0.36 | 46.9 | no edge shown yet |
| follow_move+pin_value | total | 15-15 | 50.0 | 50.0 | 0.0 | -1.48 | -4.9 | -0.4 | 23.3 | no edge shown yet |
| follow_move+rlm_ratio | total | 23-11 | 67.6 | 50.2 | 17.5 | +10.08 | 29.7 | 0.76 | 61.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 56-35 | 61.5 | 50.0 | 11.5 | +16.07 | 17.7 | 0.59 | 49.5 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 9-6 | 60.0 | 50.1 | 9.9 | +2.27 | 15.1 | 1.2 | 73.3 | keep collecting (15/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.6 | 51.9 | -0.2 | 40.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 23-11 | 67.6 | 50.2 | 17.5 | +10.08 | 29.7 | 0.76 | 61.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 34-28 | 54.8 | 50.0 | 4.8 | +3.1 | 5.0 | 0.69 | 53.2 | no edge shown yet |
| consensus_gap+money_level | total | 11-8 | 57.9 | 49.9 | 8.0 | +1.77 | 9.3 | -0.32 | 15.8 | keep collecting (19/30) |
| consensus_gap+money_moving | total | 9-4 | 69.2 | 50.0 | 19.2 | +4.07 | 31.3 | 0.31 | 38.5 | keep collecting (13/30) |
| consensus_gap+pin_value | total | 15-22 | 40.5 | 49.9 | -9.4 | -8.6 | -23.2 | 0.14 | 40.5 | no edge shown yet |
| consensus_gap+sharp_gap | total | 13-13 | 50.0 | 50.0 | 0.0 | -1.33 | -5.1 | 0.0 | 26.9 | keep collecting (26/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 50.2 | 16.5 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 35-22 | 61.4 | 50.0 | 11.4 | +9.6 | 16.8 | 1.35 | 64.9 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 50.1 | -7.2 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 50.1 | 16.6 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 50.1 | 19.9 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.2 | 10.9 | +3.09 | 17.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_value+rlm_quiet | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 0.0 | 25.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 50.2 | 20.4 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 16-9 | 64.0 | 50.2 | 13.8 | +5.63 | 22.5 | 0.64 | 48.0 | keep collecting (25/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.1 | -0.1 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.55 | -15.9 | 0.75 | 56.2 | keep collecting (16/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.2 | -50.2 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.2 | -50.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.2 | -0.2 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 5-1 | 83.3 | 50.1 | 33.2 | +3.55 | 59.2 | 0.33 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | total | 1-6 | 14.3 | 49.8 | -35.5 | -5.09 | -72.7 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 6-10 | 37.5 | 49.9 | -12.4 | -4.46 | -27.9 | 0.12 | 37.5 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-6 | 0.0 | 49.8 | -49.8 | -6.0 | -100.0 | 0.67 | 33.3 | keep collecting (6/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.2 | -50.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 50.2 | -16.9 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 49.9 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-2 | 33.3 | 50.1 | -16.7 | -1.05 | -34.9 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 563-798 | 41.4 | 41.8 | -0.4 | -98.74 | -7.3 |  |  | DROP: below break-even |
| pin_move | both | 1227-1247 | 49.6 | 49.6 | 0.0 | -65.78 | -2.7 |  |  | DROP: below break-even |
| money_delta | both | 722-915 | 44.1 | 43.8 | 0.3 | -74.23 | -4.5 |  |  | DROP: below break-even |
| pin_rlm | both | 327-407 | 44.6 | 41.5 | 3.0 | +23.67 | 3.2 |  |  | DROP: below break-even |
| follow_move | both | 2008-1916 | 51.2 | 50.5 | 0.7 | -208.22 | -5.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 475-579 | 45.1 | 42.9 | 2.2 | -9.89 | -0.9 |  |  | DROP: below break-even |
| money_level | both | 2574-1977 | 56.6 | 55.4 | 1.2 | -214.92 | -4.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 2050-2307 | 47.1 | 47.8 | -0.7 | -290.78 | -6.7 |  |  | DROP: below break-even |
| money_moving | both | 2061-2302 | 47.2 | 48.0 | -0.8 | -296.64 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 866-846 | 50.6 | 48.7 | 1.9 | +10.85 | 0.6 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 766-810 | 48.6 | 50.7 | -2.1 | -120.29 | -7.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 268-228 | 54.0 | 53.1 | 0.9 | -19.46 | -3.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 329-421 | 43.9 | 47.8 | -4.0 | -51.06 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 195-172 | 53.1 | 51.8 | 1.3 | +13.9 | 3.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 43-68 | 38.7 | 38.9 | -0.1 | +2.32 | 2.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 269-274 | 49.5 | 46.9 | 2.6 | +17.13 | 3.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 49-70 | 41.2 | 39.8 | 1.3 | -4.75 | -4.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 326-428 | 43.2 | 47.3 | -4.0 | -54.15 | -7.2 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1057-1135 | 48.2 | 48.5 | -0.3 | -126.34 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 904-905 | 50.0 | 49.7 | 0.3 | -43.7 | -2.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 266-296 | 47.3 | 42.6 | 4.7 | +31.1 | 5.5 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 305-269 | 53.1 | 49.4 | 3.7 | +12.62 | 2.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 475-579 | 45.1 | 42.9 | 2.2 | -9.89 | -0.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1059-1135 | 48.3 | 48.3 | -0.1 | -116.67 | -5.3 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 686-755 | 47.6 | 48.1 | -0.5 | -47.63 | -3.3 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 319-395 | 44.7 | 41.5 | 3.2 | +27.45 | 3.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 390-423 | 48.0 | 48.1 | -0.1 | -20.18 | -2.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 462-564 | 45.0 | 42.9 | 2.1 | -8.55 | -0.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1988-2235 | 47.1 | 47.8 | -0.8 | -273.94 | -6.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 309-332 | 48.2 | 43.3 | 4.9 | +52.43 | 8.2 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 382-380 | 50.1 | 49.5 | 0.6 | -28.3 | -3.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 275-283 | 49.3 | 44.1 | 5.2 | +44.58 | 8.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 688-763 | 47.4 | 47.9 | -0.5 | -50.73 | -3.5 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 85-87 | 49.4 | 46.3 | 3.1 | +8.29 | 4.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 266-296 | 47.3 | 42.6 | 4.7 | +31.1 | 5.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 327-407 | 44.6 | 41.5 | 3.0 | +23.67 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 83-68 | 55.0 | 48.3 | 6.7 | +7.68 | 5.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 393-429 | 47.8 | 48.1 | -0.3 | -23.55 | -2.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 475-579 | 45.1 | 42.9 | 2.2 | -9.89 | -0.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 347-447 | 43.7 | 44.4 | -0.7 | -65.68 | -8.3 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1359-1213 | 52.8 | 52.6 | 0.2 | -141.76 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1340-1203 | 52.7 | 52.4 | 0.3 | -136.14 | -5.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 1166-860 | 57.6 | 56.1 | 1.5 | -94.74 | -4.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 171-156 | 52.3 | 47.4 | 4.9 | +7.27 | 2.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 507-343 | 59.6 | 59.4 | 0.2 | -31.4 | -3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 653-606 | 51.9 | 53.2 | -1.3 | -77.12 | -6.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 428-398 | 51.8 | 50.0 | 1.8 | -25.45 | -3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 41-90 | 31.3 | 38.2 | -6.9 | -30.25 | -23.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 563-798 | 41.4 | 41.8 | -0.4 | -98.74 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 315-451 | 41.1 | 41.3 | -0.2 | -34.87 | -4.6 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 531-731 | 42.1 | 42.4 | -0.3 | -67.01 | -5.3 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 87-152 | 36.4 | 38.5 | -2.1 | -8.85 | -3.7 |  |  | DROP: below break-even |
| money_delta+money_level | both | 206-211 | 49.4 | 46.8 | 2.6 | -2.27 | -0.5 |  |  | no edge shown yet |
| money_delta+pin_value | both | 157-142 | 52.5 | 47.0 | 5.6 | +25.3 | 8.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 528-722 | 42.2 | 42.4 | -0.1 | -61.14 | -4.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 256-381 | 40.2 | 40.0 | 0.1 | -20.48 | -3.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 307-447 | 40.7 | 41.3 | -0.6 | -37.27 | -4.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 165-273 | 37.7 | 41.2 | -3.5 | -63.7 | -14.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 282-338 | 45.5 | 43.2 | 2.3 | +13.4 | 2.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 143-200 | 41.7 | 39.9 | 1.8 | +8.03 | 2.3 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 246-303 | 44.8 | 45.3 | -0.4 | -24.25 | -4.4 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 109-89 | 55.1 | 46.5 | 8.6 | +16.47 | 8.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 176-234 | 42.9 | 41.1 | 1.8 | -6.12 | -1.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 243-309 | 44.0 | 42.6 | 1.4 | -24.02 | -4.4 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 76-90 | 45.8 | 48.2 | -2.4 | -10.24 | -6.2 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.2 | 49.8 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 167-383 | 30.4 | 29.0 | 1.3 | -49.55 | -9.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 126-125 | 50.2 | 50.9 | -0.7 | -7.97 | -3.2 |  |  | no edge shown yet |
| rlm_quiet | total | 270-290 | 48.2 | 50.2 | -1.9 | -41.22 | -7.4 |  |  | DROP: below break-even |
| pin_move | moneyline | 292-298 | 49.5 | 47.6 | 1.9 | +30.5 | 5.2 |  |  | no edge shown yet |
| pin_move | spread | 462-476 | 49.3 | 50.3 | -1.0 | -54.54 | -5.8 |  |  | DROP: below break-even |
| pin_move | total | 473-473 | 50.0 | 50.0 | -0.0 | -41.75 | -4.4 |  |  | no edge shown yet |
| money_delta | moneyline | 145-378 | 27.7 | 29.9 | -2.2 | -64.13 | -12.3 |  |  | DROP: below break-even |
| money_delta | spread | 244-249 | 49.5 | 50.6 | -1.1 | -27.36 | -5.5 |  |  | no edge shown yet |
| money_delta | total | 333-288 | 53.6 | 50.1 | 3.5 | +17.26 | 2.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 96-216 | 30.8 | 29.6 | 1.1 | +3.14 | 1.0 |  |  | DROP: below break-even |
| pin_rlm | spread | 60-49 | 55.0 | 50.6 | 4.4 | +5.5 | 5.0 |  |  | no edge shown yet |
| pin_rlm | total | 171-142 | 54.6 | 50.2 | 4.5 | +15.03 | 4.8 |  |  | no edge shown yet |
| follow_move | moneyline | 714-622 | 53.4 | 51.5 | 1.9 | -96.11 | -7.2 |  |  | no edge shown yet |
| follow_move | spread | 585-590 | 49.8 | 50.0 | -0.2 | -54.88 | -4.7 |  |  | DROP: below break-even |
| follow_move | total | 709-704 | 50.2 | 50.0 | 0.2 | -57.23 | -4.1 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 113-265 | 29.9 | 29.7 | 0.2 | -27.21 | -7.2 |  |  | DROP: below break-even |
| rlm_ratio | spread | 86-81 | 51.5 | 50.3 | 1.2 | -2.73 | -1.6 |  |  | no edge shown yet |
| rlm_ratio | total | 276-233 | 54.2 | 50.2 | 4.1 | +20.05 | 3.9 |  |  | no edge shown yet |
| money_level | moneyline | 1019-438 | 69.9 | 67.5 | 2.4 | -78.23 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 741-729 | 50.4 | 49.4 | 1.0 | -61.37 | -4.2 |  |  | DROP: below break-even |
| money_level | total | 814-810 | 50.1 | 49.9 | 0.2 | -75.32 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 541-797 | 40.4 | 43.1 | -2.6 | -149.33 | -11.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 732-722 | 50.3 | 49.7 | 0.7 | -62.01 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | total | 777-788 | 49.6 | 50.0 | -0.4 | -79.44 | -5.1 |  |  | DROP: below break-even |
| money_moving | moneyline | 557-778 | 41.7 | 43.9 | -2.2 | -136.37 | -10.2 |  |  | DROP: below break-even |
| money_moving | spread | 731-723 | 50.3 | 49.7 | 0.6 | -64.1 | -4.4 |  |  | DROP: below break-even |
| money_moving | total | 773-801 | 49.1 | 50.0 | -0.9 | -96.17 | -6.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 42-105 | 28.6 | 35.1 | -6.5 | +22.23 | 15.1 |  |  | DROP: below break-even |
| pin_value | spread | 390-352 | 52.6 | 49.9 | 2.7 | -12.27 | -1.7 |  |  | no edge shown yet |
| pin_value | total | 434-389 | 52.7 | 50.0 | 2.8 | +0.89 | 0.1 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.3 | 47.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 380-467 | 44.9 | 51.5 | -6.6 | -115.55 | -13.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 168-149 | 53.0 | 49.5 | 3.5 | -4.91 | -1.5 |  |  | no edge shown yet |
| consensus_gap | total | 218-194 | 52.9 | 49.9 | 3.0 | +0.17 | 0.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 375-231 | 61.9 | 62.3 | -0.4 | -47.66 | -7.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 357-229 | 60.9 | 61.7 | -0.8 | -49.27 | -8.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 512-751 | 40.5 | 43.1 | -2.5 | -128.23 | -10.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 129-127 | 50.4 | 56.5 | -6.1 | -40.19 | -15.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-66 | 15.4 | 29.9 | -14.5 | -32.16 | -41.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 167-383 | 30.4 | 29.0 | 1.3 | -49.55 | -9.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 291-150 | 66.0 | 68.7 | -2.7 | -26.75 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 138-251 | 35.5 | 46.1 | -10.7 | -48.36 | -12.4 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 497-202 | 71.1 | 68.2 | 2.9 | -43.41 | -6.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 277-354 | 43.9 | 45.1 | -1.2 | -55.51 | -8.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 132-346 | 27.6 | 29.5 | -1.9 | -45.55 | -9.5 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 130-342 | 27.5 | 29.4 | -1.9 | -43.74 | -9.3 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 134-258 | 34.2 | 45.0 | -10.8 | -52.33 | -13.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 267-351 | 43.2 | 44.4 | -1.2 | -53.99 | -8.7 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 87-230 | 27.4 | 28.8 | -1.3 | -22.41 | -7.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 89-229 | 28.0 | 28.7 | -0.7 | -20.51 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 77-64 | 54.6 | 55.1 | -0.5 | +18.45 | 13.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-46 | 27.0 | 30.3 | -3.3 | +1.35 | 2.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-51 | 15.0 | 29.7 | -14.7 | -21.08 | -35.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 238-223 | 51.6 | 48.3 | 3.3 | +29.64 | 6.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 74-136 | 35.2 | 29.9 | 5.3 | +14.81 | 7.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 113-265 | 29.9 | 29.7 | 0.2 | -27.21 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 128-182 | 41.3 | 41.0 | 0.3 | +18.5 | 6.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 94-208 | 31.1 | 29.5 | 1.6 | +8.44 | 2.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 110-256 | 30.1 | 29.8 | 0.3 | -22.63 | -6.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 78-141 | 35.6 | 29.8 | 5.8 | +31.9 | 14.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 87-126 | 40.8 | 29.3 | 11.6 | +45.07 | 21.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 65-106 | 38.0 | 30.3 | 7.7 | +29.23 | 17.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 125-187 | 40.1 | 40.4 | -0.3 | +13.75 | 4.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 53-113 | 31.9 | 28.8 | 3.2 | +12.19 | 7.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 74-136 | 35.2 | 29.9 | 5.3 | +14.81 | 7.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 96-216 | 30.8 | 29.6 | 1.1 | +3.14 | 1.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 82-218 | 27.3 | 28.5 | -1.2 | -17.49 | -5.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 113-265 | 29.9 | 29.7 | 0.2 | -27.21 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 25-112 | 18.2 | 29.8 | -11.6 | -23.4 | -17.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-67 | 28.0 | 33.4 | -5.4 | +11.87 | 12.8 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 47-98 | 32.4 | 30.9 | 1.5 | -0.97 | -0.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 53-132 | 28.6 | 29.9 | -1.2 | -16.73 | -9.0 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-36 | 20.0 | 28.2 | -8.2 | -0.8 | -1.8 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 22-63 | 25.9 | 33.4 | -7.5 | +14.96 | 17.6 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-26 | 33.3 | 39.4 | -6.1 | -2.48 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-24 | 22.6 | 28.2 | -5.7 | +1.09 | 3.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 22-67 | 24.7 | 34.1 | -9.4 | +10.96 | 12.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 75-173 | 30.2 | 31.4 | -1.2 | -40.46 | -16.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 33-49 | 40.2 | 33.5 | 6.7 | +2.89 | 3.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 62-149 | 29.4 | 30.3 | -0.9 | -29.4 | -13.9 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 161-106 | 60.3 | 65.6 | -5.3 | -21.81 | -8.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-26 | 44.7 | 34.7 | 10.0 | -0.81 | -1.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-36 | 41.9 | 36.0 | 6.0 | -4.59 | -7.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 55-139 | 28.4 | 29.6 | -1.2 | -31.03 | -16.0 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-14 | 46.2 | 61.7 | -15.6 | -6.83 | -26.3 |  |  | keep collecting (26/30) |
| follow_move+pin_value | moneyline | 6-18 | 25.0 | 39.1 | -14.1 | -2.48 | -10.3 |  |  | keep collecting (24/30) |
| pin_value+rlm_quiet | moneyline | 3-13 | 18.8 | 28.2 | -9.5 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 28.2 | -11.6 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 54-38 | 58.7 | 49.1 | 9.6 | +8.27 | 9.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 86-81 | 51.5 | 49.3 | 2.2 | -7.38 | -4.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 52-55 | 48.6 | 49.7 | -1.1 | -10.22 | -9.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-9 | 47.1 | 50.1 | -3.1 | -2.15 | -12.7 |  |  | keep collecting (17/30) |
| consensus_gap+pin_value | spread | 120-100 | 54.5 | 49.5 | 5.0 | +2.83 | 1.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.5 | 11.0 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 85-81 | 51.2 | 49.4 | 1.8 | -8.28 | -5.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 324-309 | 51.2 | 49.7 | 1.5 | -14.76 | -2.3 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 305-313 | 49.4 | 50.2 | -0.9 | -33.8 | -5.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 46-37 | 55.4 | 50.5 | 4.9 | +4.98 | 6.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 123-95 | 56.4 | 49.7 | 6.7 | +12.63 | 5.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 86-81 | 51.5 | 50.3 | 1.2 | -2.73 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 325-310 | 51.2 | 49.7 | 1.5 | -14.63 | -2.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 258-260 | 49.8 | 50.0 | -0.2 | -26.85 | -5.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 58-49 | 54.2 | 50.6 | 3.6 | +3.67 | 3.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 184-181 | 50.4 | 49.6 | 0.8 | -21.92 | -6.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 84-80 | 51.2 | 50.3 | 1.0 | -3.66 | -2.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 724-715 | 50.3 | 49.7 | 0.6 | -62.38 | -4.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 60-49 | 55.0 | 50.6 | 4.4 | +5.5 | 5.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 172-169 | 50.4 | 50.1 | 0.3 | -18.14 | -5.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 54-48 | 52.9 | 50.4 | 2.5 | +1.14 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 261-261 | 50.0 | 50.0 | 0.0 | -25.12 | -4.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 20-20 | 50.0 | 50.5 | -0.5 | -2.43 | -6.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 46-37 | 55.4 | 50.5 | 4.9 | +4.98 | 6.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 60-49 | 55.0 | 50.6 | 4.4 | +5.5 | 5.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 16-13 | 55.2 | 49.8 | 5.4 | +0.89 | 3.1 |  |  | keep collecting (29/30) |
| pin_value+sharp_gap | spread | 184-181 | 50.4 | 49.6 | 0.8 | -21.98 | -6.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 86-81 | 51.5 | 50.3 | 1.2 | -2.73 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 308-300 | 50.7 | 49.5 | 1.2 | -20.07 | -3.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 48-48 | 50.0 | 49.9 | 0.1 | -4.51 | -4.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 561-546 | 50.7 | 49.4 | 1.3 | -41.08 | -3.7 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 96-81 | 54.2 | 49.0 | 5.2 | +1.25 | 0.7 |  |  | no edge shown yet |
| money_level+money_moving | spread | 560-545 | 50.7 | 49.4 | 1.3 | -41.0 | -3.7 |  |  | no edge shown yet |
| money_level+pin_move | spread | 238-247 | 49.1 | 49.8 | -0.7 | -32.17 | -6.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 192-179 | 51.8 | 49.3 | 2.4 | -13.29 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 24-20 | 54.5 | 50.5 | 4.0 | +0.6 | 1.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 84-100 | 45.7 | 50.5 | -4.9 | -23.39 | -12.7 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 76-73 | 51.0 | 50.0 | 1.0 | -4.59 | -3.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 144-154 | 48.3 | 50.4 | -2.1 | -24.14 | -8.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 68-50 | 57.6 | 50.4 | 7.2 | +9.6 | 8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 142-152 | 48.3 | 50.4 | -2.1 | -23.99 | -8.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 126-125 | 50.2 | 50.9 | -0.7 | -7.97 | -3.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 26-16 | 61.9 | 51.1 | 10.8 | +7.78 | 18.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 48-38 | 55.8 | 51.0 | 4.8 | +6.0 | 7.0 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 32-23 | 58.2 | 50.1 | 8.1 | +5.83 | 10.6 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 71-86 | 45.2 | 50.8 | -5.5 | -21.5 | -13.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 31-43 | 41.9 | 50.3 | -8.4 | -15.1 | -20.4 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.3 | 47.7 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 29-29 | 50.0 | 50.8 | -0.8 | -2.74 | -4.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 31-45 | 40.8 | 50.9 | -10.1 | -16.29 | -21.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 47-38 | 55.3 | 51.0 | 4.3 | +5.05 | 5.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 70-70 | 50.0 | 51.2 | -1.2 | -4.85 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 15-9 | 62.5 | 51.4 | 11.1 | +4.89 | 20.4 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_quiet | spread | 6-6 | 50.0 | 51.5 | -1.5 | -0.82 | -6.9 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 16-17 | 48.5 | 50.9 | -2.4 | -2.86 | -8.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 188-174 | 51.9 | 50.1 | 1.8 | -1.83 | -0.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 424-437 | 49.2 | 49.9 | -0.7 | -53.11 | -6.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 422-428 | 49.6 | 49.9 | -0.3 | -45.79 | -5.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 752-769 | 49.4 | 50.0 | -0.6 | -83.32 | -5.5 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 120-112 | 51.7 | 49.8 | 1.9 | -5.9 | -2.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 66-53 | 55.5 | 49.9 | 5.5 | +5.67 | 4.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 123-107 | 53.5 | 49.9 | 3.6 | +2.44 | 1.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 456-472 | 49.1 | 50.0 | -0.9 | -56.07 | -6.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 467-474 | 49.6 | 50.0 | -0.4 | -48.04 | -5.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 254-253 | 50.1 | 49.9 | 0.2 | -23.14 | -4.6 |  |  | no edge shown yet |
| money_level+pin_value | total | 224-205 | 52.2 | 49.9 | 2.4 | -5.33 | -1.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 197-185 | 51.6 | 50.0 | 1.6 | -7.68 | -2.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 270-290 | 48.2 | 50.2 | -1.9 | -41.22 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 300-313 | 48.9 | 50.1 | -1.1 | -39.27 | -6.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 178-184 | 49.2 | 50.2 | -1.0 | -20.37 | -5.6 |  |  | no edge shown yet |
| money_delta+money_moving | total | 255-231 | 52.5 | 50.1 | 2.3 | +2.67 | 0.5 |  |  | no edge shown yet |
| follow_move+money_level | total | 361-358 | 50.2 | 49.9 | 0.3 | -31.26 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 176-156 | 53.0 | 50.0 | 3.0 | +2.46 | 0.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 184-179 | 50.7 | 50.0 | 0.7 | -13.23 | -3.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 187-181 | 50.8 | 50.0 | 0.8 | -12.54 | -3.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 105-89 | 54.1 | 49.9 | 4.2 | +4.68 | 2.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 107-89 | 54.6 | 49.9 | 4.6 | +6.46 | 3.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 85-63 | 57.4 | 49.9 | 7.5 | +12.47 | 8.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 38-20 | 65.5 | 50.1 | 15.5 | +13.96 | 24.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 23-18 | 56.1 | 50.1 | 6.0 | +2.73 | 6.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 79-89 | 47.0 | 50.2 | -3.2 | -16.38 | -9.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 256-228 | 52.9 | 50.1 | 2.7 | +6.58 | 1.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 173-179 | 49.1 | 50.2 | -1.0 | -19.91 | -5.7 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 97-89 | 52.2 | 50.1 | 2.1 | -0.57 | -0.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 128-119 | 51.8 | 50.2 | 1.7 | -1.78 | -0.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 302-315 | 48.9 | 50.1 | -1.1 | -39.36 | -6.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 361-369 | 49.5 | 50.0 | -0.6 | -39.55 | -5.4 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 57-60 | 48.7 | 50.2 | -1.4 | -7.88 | -6.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 18-13 | 58.1 | 50.1 | 8.0 | +3.12 | 10.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 32-14 | 69.6 | 50.0 | 19.5 | +14.56 | 31.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 146-123 | 54.3 | 50.2 | 4.1 | +11.31 | 4.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 276-233 | 54.2 | 50.2 | 4.1 | +20.05 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 56-40 | 58.3 | 50.2 | 8.2 | +11.45 | 11.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 97-72 | 57.4 | 50.1 | 7.3 | +16.37 | 9.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 167-138 | 54.8 | 50.2 | 4.6 | +15.34 | 5.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 268-228 | 54.0 | 50.2 | 3.9 | +17.74 | 3.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 171-142 | 54.6 | 50.2 | 4.5 | +15.03 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 156-129 | 54.7 | 50.2 | 4.6 | +14.22 | 5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 58-43 | 57.4 | 50.1 | 7.3 | +9.63 | 9.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 146-123 | 54.3 | 50.2 | 4.1 | +11.31 | 4.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 171-142 | 54.6 | 50.2 | 4.5 | +15.03 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 65-45 | 59.1 | 50.1 | 9.0 | +13.89 | 12.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 276-233 | 54.2 | 50.2 | 4.1 | +20.05 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 94-73 | 56.3 | 50.2 | 6.1 | +13.35 | 8.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 150-117 | 56.2 | 50.2 | 6.0 | +20.48 | 7.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 80-56 | 58.8 | 50.1 | 8.7 | +16.5 | 12.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 125-142 | 46.8 | 50.2 | -3.3 | -26.82 | -10.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 75-78 | 49.0 | 50.2 | -1.2 | -9.05 | -5.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 148-147 | 50.2 | 50.2 | -0.0 | -10.77 | -3.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.2 | 49.8 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 328-495 | 39.9 | -1.8 | -10.3 |  |
| rlm_quiet | close | 3k+ bets | 151-196 | 43.5 | 1.5 | -3.4 |  |
| rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.0 | -1.1 |  |
| rlm_quiet | close | pin $1-2k | 172-241 | 41.6 | -2.3 | -7.9 |  |
| rlm_quiet | close | pin $2k+ | 163-213 | 43.4 | 6.0 | 4.0 |  |
| rlm_quiet | close | pin limit <$1k | 96-85 | 53.0 | 3.1 | 2.0 |  |
| pin_move | close | 1-3k bets | 748-728 | 50.7 | 1.4 | -1.1 |  |
| pin_move | close | 3k+ bets | 319-358 | 47.1 | -2.8 | -7.7 |  |
| pin_move | close | <1k bets | 160-158 | 50.3 | 0.2 | 1.6 |  |
| pin_move | close | pin $1-2k | 573-564 | 50.4 | 0.4 | -1.0 |  |
| pin_move | close | pin $2k+ | 464-492 | 48.5 | -0.4 | -4.3 |  |
| pin_move | close | pin limit <$1k | 190-191 | 49.9 | -0.0 | -3.5 |  |
| money_delta | close | 1-3k bets | 431-535 | 44.6 | 0.5 | -6.4 |  |
| money_delta | close | 3k+ bets | 203-249 | 44.9 | 1.3 | -0.4 |  |
| money_delta | close | <1k bets | 88-131 | 40.2 | -2.7 | -4.9 |  |
| money_delta | close | pin $1-2k | 258-271 | 48.8 | 3.2 | 3.0 |  |
| money_delta | close | pin $2k+ | 197-274 | 41.8 | 1.2 | -5.6 |  |
| money_delta | close | pin limit <$1k | 107-98 | 52.2 | 2.3 | 2.3 |  |
| pin_rlm | close | 1-3k bets | 199-238 | 45.5 | 4.0 | 4.5 |  |
| pin_rlm | close | 3k+ bets | 85-119 | 41.7 | 0.3 | -5.6 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 146-165 | 46.9 | 2.9 | 6.3 |  |
| pin_rlm | close | pin $2k+ | 108-184 | 37.0 | 1.8 | -4.8 |  |
| pin_rlm | close | pin limit <$1k | 73-58 | 55.7 | 6.2 | 13.8 |  |
| follow_move | close | 1-3k bets | 1210-1153 | 51.2 | 1.0 | -5.3 |  |
| follow_move | close | 3k+ bets | 491-488 | 50.2 | -0.6 | -5.6 |  |
| follow_move | close | <1k bets | 307-272 | 53.0 | 1.6 | -4.5 |  |
| follow_move | close | pin $1-2k | 638-655 | 49.3 | -0.9 | -6.2 |  |
| follow_move | close | pin $2k+ | 578-515 | 52.9 | 2.2 | -0.8 |  |
| follow_move | close | pin limit <$1k | 242-228 | 51.5 | 1.4 | -1.8 |  |
| rlm_ratio | close | 1-3k bets | 295-364 | 44.8 | 1.8 | -2.3 |  |
| rlm_ratio | close | 3k+ bets | 113-145 | 43.8 | 1.2 | -4.0 |  |
| rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.3 | 11.5 |  |
| rlm_ratio | close | pin $1-2k | 177-184 | 49.0 | 3.9 | 5.3 |  |
| rlm_ratio | close | pin $2k+ | 104-152 | 40.6 | 4.0 | -2.4 |  |
| rlm_ratio | close | pin limit <$1k | 93-72 | 56.4 | 6.6 | 8.5 |  |
| money_level | close | 1-3k bets | 1582-1149 | 57.9 | 2.5 | -2.6 |  |
| money_level | close | 3k+ bets | 618-543 | 53.2 | -1.8 | -7.5 |  |
| money_level | close | <1k bets | 374-280 | 57.2 | 1.2 | -7.8 |  |
| money_level | close | pin $1-2k | 767-691 | 52.6 | -1.0 | -6.8 |  |
| money_level | close | pin $2k+ | 723-572 | 55.8 | -1.7 | -7.4 |  |
| money_level | close | pin limit <$1k | 265-272 | 49.3 | -0.8 | -6.4 |  |
| sharp_gap | close | 1-3k bets | 1236-1372 | 47.4 | -0.3 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 515-614 | 45.6 | -1.9 | -6.3 |  |
| sharp_gap | close | <1k bets | 299-317 | 48.5 | -0.0 | -6.0 |  |
| sharp_gap | close | pin $1-2k | 666-730 | 47.7 | -0.6 | -4.4 |  |
| sharp_gap | close | pin $2k+ | 561-688 | 44.9 | -1.2 | -6.5 |  |
| sharp_gap | close | pin limit <$1k | 260-255 | 50.5 | 0.7 | -1.6 |  |
| money_moving | close | 1-3k bets | 1246-1369 | 47.6 | -0.3 | -6.8 |  |
| money_moving | close | 3k+ bets | 518-614 | 45.8 | -2.3 | -7.4 |  |
| money_moving | close | <1k bets | 297-315 | 48.5 | 0.1 | -5.0 |  |
| money_moving | close | pin $1-2k | 665-736 | 47.5 | -1.0 | -5.0 |  |
| money_moving | close | pin $2k+ | 572-678 | 45.8 | -0.5 | -5.4 |  |
| money_moving | close | pin limit <$1k | 255-265 | 49.0 | -0.8 | -4.4 |  |
| pin_value | close | 1-3k bets | 543-506 | 51.8 | 3.2 | 3.5 |  |
| pin_value | close | 3k+ bets | 197-233 | 45.8 | -3.3 | -11.5 |  |
| pin_value | close | <1k bets | 124-106 | 53.9 | 5.6 | 9.7 |  |
| pin_value | close | pin $1-2k | 404-416 | 49.3 | 0.4 | -2.6 |  |
| pin_value | close | pin $2k+ | 256-274 | 48.3 | 0.8 | -0.2 |  |
| pin_value | close | pin limit <$1k | 206-156 | 56.9 | 7.1 | 9.2 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.7 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.7 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 461-469 | 49.6 | -1.0 | -7.4 |  |
| consensus_gap | close | 3k+ bets | 198-204 | 49.3 | -2.9 | -3.3 |  |
| consensus_gap | close | <1k bets | 106-134 | 44.2 | -4.6 | -15.0 |  |
| consensus_gap | close | pin $1-2k | 234-214 | 52.2 | 1.4 | 5.2 |  |
| consensus_gap | close | pin $2k+ | 241-223 | 51.9 | -2.3 | -3.1 |  |
| consensus_gap | close | pin limit <$1k | 80-73 | 52.3 | 2.5 | 1.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 161-137 | 54.0 | 2.4 | -1.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 314-182 | 63.3 | 3.8 | 3.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 198-244 | 44.8 | -2.4 | -7.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 119-97 | 55.1 | 4.5 | 10.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 169-171 | 49.7 | 3.0 | 2.5 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 197-249 | 44.2 | -2.6 | -8.0 |  |
| follow_move+money_level | close | 1-3k bets | 721-510 | 58.6 | 2.9 | -2.6 |  |
| follow_move+money_moving | close | 1-3k bets | 655-690 | 48.7 | 0.4 | -4.9 |  |
| follow_move+pin_move | close | 1-3k bets | 542-537 | 50.2 | 0.9 | -3.0 |  |
| follow_move+pin_value | close | 1-3k bets | 188-161 | 53.9 | 4.6 | 4.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 658-691 | 48.8 | 0.6 | -4.4 |  |
| money_level+money_moving | close | 1-3k bets | 845-711 | 54.3 | 1.8 | -2.6 |  |
| money_level+pin_move | close | 1-3k bets | 412-354 | 53.8 | 1.0 | -2.3 |  |
| money_level+pin_value | close | 1-3k bets | 278-225 | 55.3 | 5.4 | 3.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 828-703 | 54.1 | 1.8 | -2.5 |  |
| money_moving+pin_move | close | 1-3k bets | 433-440 | 49.6 | 1.6 | -0.6 |  |
| money_moving+pin_value | close | 1-3k bets | 248-251 | 49.7 | 1.8 | 0.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1199-1326 | 47.5 | -0.3 | -6.4 |  |
| pin_move+pin_value | close | 1-3k bets | 239-220 | 52.1 | 2.6 | 0.2 |  |
| pin_move+sharp_gap | close | 1-3k bets | 437-444 | 49.6 | 1.8 | -0.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 252-258 | 49.4 | 1.5 | -0.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 328-495 | 39.9 | -1.8 | -10.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 182-285 | 39.0 | -2.1 | -9.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 46-91 | 33.6 | -4.9 | -16.5 |  |
| follow_move+money_delta | close | 1-3k bets | 217-263 | 45.2 | 0.4 | -8.3 |  |
| money_delta+money_level | close | 1-3k bets | 131-121 | 52.0 | 4.4 | 5.0 |  |
| money_delta+money_moving | close | 1-3k bets | 313-434 | 41.9 | -0.7 | -9.3 |  |
| money_delta+pin_value | close | 1-3k bets | 94-79 | 54.3 | 7.4 | 12.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 313-430 | 42.1 | -0.5 | -8.8 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 154-170 | 47.5 | 2.1 | -2.4 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 29-46 | 38.7 | 0.3 | 3.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 71-51 | 58.2 | 10.8 | 12.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 188-192 | 49.5 | 6.1 | 8.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 55-54 | 50.5 | 4.5 | 10.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 199-238 | 45.5 | 4.0 | 4.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 105-136 | 43.6 | 2.3 | -4.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 194-230 | 45.8 | 4.1 | 5.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 34-49 | 41.0 | 1.4 | -1.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 295-364 | 44.8 | 1.8 | -2.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 148-194 | 43.3 | 0.3 | -10.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 114-98 | 53.8 | 5.7 | 4.2 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 287-353 | 44.8 | 1.8 | -1.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 166-163 | 50.5 | 6.3 | 7.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 54-43 | 55.7 | 7.7 | 6.6 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 295-364 | 44.8 | 1.8 | -2.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 23-58 | 28.4 | -8.4 | -23.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 157-174 | 47.4 | 4.7 | 2.5 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 176-281 | 38.5 | -2.4 | -9.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 162-204 | 44.3 | 1.1 | -3.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 80-123 | 39.4 | -0.3 | -6.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 157-174 | 47.4 | 4.7 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 149-243 | 38.0 | -1.8 | -8.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 96-165 | 36.8 | -4.7 | -21.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 43-53 | 44.8 | -2.6 | -3.4 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 78-64 | 54.9 | -0.4 | -3.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 87-113 | 43.5 | -5.7 | -0.6 |  |
| consensus_gap+pin_move | close | 3k+ bets | 61-54 | 53.0 | -0.8 | -2.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -2.5 | -8.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 69-71 | 49.3 | 1.5 | -0.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 11-13 | 45.8 | 3.8 | 3.1 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 85-113 | 42.9 | -5.5 | 0.5 |  |
| follow_move+money_moving | close | 3k+ bets | 253-305 | 45.3 | -3.4 | -11.1 |  |
| follow_move+pin_move | close | 3k+ bets | 252-258 | 49.4 | -0.6 | -3.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 75-87 | 46.3 | 3.9 | 3.6 |  |
| follow_move+pin_value | close | 3k+ bets | 75-82 | 47.8 | -2.0 | -9.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 113-145 | 43.8 | 1.2 | -4.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 252-304 | 45.3 | -2.8 | -9.7 |  |
| money_moving+pin_move | close | 3k+ bets | 171-223 | 43.4 | -4.9 | -12.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 82-115 | 41.6 | 0.5 | -5.4 |  |
| money_moving+pin_value | close | 3k+ bets | 93-129 | 41.9 | -6.6 | -16.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 108-141 | 43.4 | 0.7 | -4.9 |  |
| money_moving+sharp_gap | close | 3k+ bets | 499-594 | 45.7 | -2.0 | -6.8 |  |
| pin_move+pin_rlm | close | 3k+ bets | 80-101 | 44.2 | 1.2 | -0.6 |  |
| pin_move+pin_value | close | 3k+ bets | 90-112 | 44.6 | -5.0 | -16.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 75-87 | 46.3 | 2.5 | 1.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 169-226 | 42.8 | -5.2 | -12.6 |  |
| pin_rlm+pin_value | close | 3k+ bets | 20-27 | 42.6 | -4.6 | -19.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 75-87 | 46.3 | 3.9 | 3.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 85-119 | 41.7 | 0.3 | -5.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 20-22 | 47.6 | -1.0 | -9.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 93-129 | 41.9 | -6.7 | -16.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 113-145 | 43.8 | 1.2 | -4.0 |  |
| follow_move+money_delta | close | 3k+ bets | 87-125 | 41.0 | -2.7 | -10.8 |  |
| money_level+money_moving | close | 3k+ bets | 318-330 | 49.1 | -3.4 | -9.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 311-326 | 48.8 | -3.2 | -9.4 |  |
| follow_move+money_level | close | 3k+ bets | 273-236 | 53.6 | -2.4 | -8.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-35 | 50.7 | 4.3 | 1.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 125-109 | 53.4 | -5.8 | -11.7 |  |
| money_level+pin_move | close | 3k+ bets | 158-168 | 48.5 | -5.5 | -12.7 |  |
| money_level+pin_value | close | 3k+ bets | 97-120 | 44.7 | -5.6 | -16.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-24 | 40.0 | -1.5 | -12.5 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 151-196 | 43.5 | 1.5 | -3.4 |  |
| money_delta+money_moving | close | 3k+ bets | 155-195 | 44.3 | 1.6 | 2.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 66-97 | 40.5 | 0.2 | -5.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 84-119 | 41.4 | -0.2 | -7.2 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 80-119 | 40.2 | -1.6 | -9.7 |  |
| consensus_gap+money_delta | close | 3k+ bets | 30-35 | 46.2 | 5.8 | 25.1 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 44-72 | 37.9 | -2.9 | -10.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 152-190 | 44.4 | 1.9 | 2.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 84-101 | 45.4 | 2.7 | 1.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 41-59 | 41.0 | 0.9 | -1.6 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 20-29 | 40.8 | -8.2 | -22.3 |  |
| money_delta+money_level | close | 3k+ bets | 57-60 | 48.7 | 2.7 | -2.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-23 | 52.1 | 7.1 | 7.6 |  |
| money_delta+pin_value | close | 3k+ bets | 45-51 | 46.9 | -0.3 | -7.6 |  |
| money_delta+pin_move | close | 3k+ bets | 70-94 | 42.7 | -2.6 | -6.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 51-63 | 44.7 | 3.5 | 4.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 61-71 | 46.2 | 4.1 | 4.7 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.7 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 196-168 | 53.8 | 0.5 | -9.1 |  |
| money_level+sharp_gap | close | <1k bets | 201-170 | 54.2 | 0.6 | -9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 290-311 | 48.3 | -0.1 | -5.5 |  |
| consensus_gap+money_level | close | <1k bets | 68-51 | 57.1 | -2.6 | -15.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-64 | 40.7 | -6.9 | -16.4 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.5 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-32 | 48.4 | 2.5 | 13.2 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-66 | 40.0 | -7.3 | -17.6 |  |
| money_level+pin_move | close | <1k bets | 83-81 | 50.6 | -3.0 | -9.3 |  |
| money_level+pin_value | close | <1k bets | 53-52 | 50.5 | 0.4 | -5.3 |  |
| money_moving+pin_move | close | <1k bets | 82-89 | 48.0 | 0.1 | 5.8 |  |
| money_moving+pin_value | close | <1k bets | 49-42 | 53.8 | 6.0 | 16.2 |  |
| pin_move+pin_value | close | <1k bets | 53-47 | 53.0 | 3.5 | 3.9 |  |
| pin_move+sharp_gap | close | <1k bets | 82-90 | 47.7 | -0.5 | 3.3 |  |
| pin_value+sharp_gap | close | <1k bets | 48-41 | 53.9 | 5.9 | 16.7 |  |
| follow_move+money_delta | close | <1k bets | 43-59 | 42.2 | -1.3 | -2.7 |  |
| follow_move+money_moving | close | <1k bets | 149-137 | 52.1 | 2.9 | 1.5 |  |
| follow_move+pin_move | close | <1k bets | 110-107 | 50.7 | 0.3 | 3.9 |  |
| follow_move+sharp_gap | close | <1k bets | 149-137 | 52.1 | 2.5 | -0.2 |  |
| money_delta+money_moving | close | <1k bets | 63-102 | 38.2 | -2.8 | -2.9 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.3 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 63-102 | 38.2 | -2.8 | -2.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.0 | -1.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.3 | 11.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-36 | 41.0 | 0.5 | 5.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-44 | 43.6 | 1.7 | 5.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-47 | 52.0 | 10.4 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.3 | 11.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-41 | 50.0 | 9.4 | 24.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-47 | 51.0 | 9.1 | 22.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-70 | 48.9 | 6.3 | 11.5 |  |
| follow_move+money_level | close | <1k bets | 172-111 | 60.8 | 3.0 | -4.9 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -6.0 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.4 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.7 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.3 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-27 | 51.8 | -3.6 | -19.4 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 42-25 | 62.7 | 13.2 | 19.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.5 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 36-33 | 52.2 | 7.6 | 34.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.3 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.7 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.6 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 11.9 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.2 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-30 | 37.5 | -7.1 | -25.8 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.3 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.5 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.8 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.8 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 89-71 | 55.6 | 2.6 | 1.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 104-110 | 48.6 | -0.1 | 6.3 |  |
| consensus_gap+pin_move | close | pin $1-2k | 90-77 | 53.9 | 1.9 | 8.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-23 | 47.7 | 5.6 | 26.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 126-128 | 49.6 | 2.3 | 1.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 102-108 | 48.6 | 0.5 | 7.1 |  |
| follow_move+money_moving | close | pin $1-2k | 365-396 | 48.0 | -0.9 | -4.8 |  |
| follow_move+pin_move | close | pin $1-2k | 413-429 | 49.0 | -0.9 | -3.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 125-132 | 48.6 | 3.4 | 7.0 |  |
| follow_move+pin_value | close | pin $1-2k | 143-146 | 49.5 | -0.2 | -6.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 177-184 | 49.0 | 3.9 | 5.3 |  |
| follow_move+sharp_gap | close | pin $1-2k | 370-394 | 48.4 | -0.4 | -4.0 |  |
| money_moving+pin_move | close | pin $1-2k | 323-346 | 48.3 | -0.6 | -1.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 141-158 | 47.2 | 2.7 | 7.1 |  |
| money_moving+pin_value | close | pin $1-2k | 172-199 | 46.4 | -2.1 | -7.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 173-177 | 49.4 | 4.0 | 6.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 647-712 | 47.6 | -0.8 | -4.4 |  |
| pin_move+pin_rlm | close | pin $1-2k | 143-147 | 49.3 | 4.1 | 10.6 |  |
| pin_move+pin_value | close | pin $1-2k | 175-193 | 47.6 | -2.2 | -9.1 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 136-132 | 50.7 | 4.5 | 10.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 327-351 | 48.2 | -0.4 | -1.9 |  |
| pin_rlm+pin_value | close | pin $1-2k | 37-44 | 45.7 | -2.6 | -8.3 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 125-132 | 48.6 | 3.4 | 7.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 146-165 | 46.9 | 2.9 | 6.3 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 39-39 | 50.0 | 0.9 | -4.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 172-195 | 46.9 | -1.5 | -6.8 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 177-184 | 49.0 | 3.9 | 5.3 |  |
| follow_move+money_level | close | pin $1-2k | 373-326 | 53.4 | -0.5 | -6.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 70-58 | 54.7 | 7.0 | 6.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 423-426 | 49.8 | -1.5 | -7.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-20 | 35.5 | -6.4 | -18.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 172-241 | 41.6 | -2.3 | -7.9 |  |
| money_level+money_moving | close | pin $1-2k | 426-431 | 49.7 | -1.7 | -8.2 |  |
| consensus_gap+money_level | close | pin $1-2k | 144-109 | 56.9 | 0.3 | -2.7 |  |
| money_level+pin_value | close | pin $1-2k | 200-188 | 51.5 | 1.6 | -3.7 |  |
| money_level+pin_move | close | pin $1-2k | 305-291 | 51.2 | -1.3 | -6.6 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 102-131 | 43.8 | -0.1 | 1.1 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 120-150 | 44.4 | -1.0 | 0.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 63-88 | 41.7 | -2.0 | 2.0 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 84-111 | 43.1 | 0.0 | 2.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 103-132 | 43.8 | -0.1 | 0.6 |  |
| money_level+pin_rlm | close | pin $1-2k | 48-42 | 53.3 | 6.9 | 4.7 |  |
| follow_move+money_delta | close | pin $1-2k | 133-151 | 46.8 | 1.1 | -3.4 |  |
| money_delta+money_moving | close | pin $1-2k | 184-213 | 46.3 | 2.2 | 1.5 |  |
| money_delta+pin_move | close | pin $1-2k | 123-129 | 48.8 | 2.2 | 2.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 83-96 | 46.4 | 3.1 | 2.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 95-105 | 47.5 | 3.1 | 0.7 |  |
| money_delta+sharp_gap | close | pin $1-2k | 184-210 | 46.7 | 2.5 | 2.3 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.7 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 76-70 | 52.1 | 4.4 | 1.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-33 | 50.0 | 8.3 | 32.9 |  |
| money_delta+pin_value | close | pin $1-2k | 77-71 | 52.0 | 3.9 | 5.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 55-90 | 37.9 | -5.0 | -15.4 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 31-55 | 36.0 | -13.1 | -30.5 |  |
| consensus_gap+follow_move | close | pin $2k+ | 80-59 | 57.6 | 0.1 | -5.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 19-46 | 29.2 | -6.6 | -36.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 164-113 | 59.2 | -4.6 | -8.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 87-131 | 39.9 | -8.4 | -12.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 75-70 | 51.7 | -1.1 | -4.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 84-92 | 47.7 | 2.9 | 6.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-20 | 23.1 | -11.3 | -49.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 87-135 | 39.2 | -9.0 | -12.6 |  |
| follow_move+money_delta | close | pin $2k+ | 80-114 | 41.2 | 1.0 | -7.3 |  |
| follow_move+money_level | close | pin $2k+ | 322-222 | 59.2 | 0.0 | -4.3 |  |
| follow_move+money_moving | close | pin $2k+ | 269-297 | 47.5 | 0.9 | -4.2 |  |
| follow_move+pin_move | close | pin $2k+ | 361-341 | 51.4 | 2.2 | 0.8 |  |
| follow_move+pin_value | close | pin $2k+ | 77-67 | 53.5 | 5.1 | 7.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 104-152 | 40.6 | 4.0 | -2.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 263-298 | 46.9 | 0.5 | -4.8 |  |
| money_delta+money_level | close | pin $2k+ | 53-50 | 51.5 | 6.9 | 4.4 |  |
| money_delta+money_moving | close | pin $2k+ | 144-218 | 39.8 | 1.3 | -5.6 |  |
| money_delta+pin_move | close | pin $2k+ | 77-121 | 38.9 | -2.5 | -12.1 |  |
| money_delta+pin_value | close | pin $2k+ | 46-56 | 45.1 | 1.2 | -2.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 50-79 | 38.8 | 2.1 | -5.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 142-216 | 39.7 | 1.2 | -5.7 |  |
| money_level+money_moving | close | pin $2k+ | 377-360 | 51.2 | -1.7 | -7.0 |  |
| money_level+pin_move | close | pin $2k+ | 241-205 | 54.0 | -1.6 | -5.5 |  |
| money_level+pin_value | close | pin $2k+ | 117-120 | 49.4 | -0.8 | -8.4 |  |
| money_level+rlm_ratio | close | pin $2k+ | 35-35 | 50.0 | 5.2 | 1.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 371-365 | 50.4 | -2.3 | -7.7 |  |
| money_moving+pin_move | close | pin $2k+ | 242-282 | 46.2 | -0.0 | -4.6 |  |
| money_moving+pin_value | close | pin $2k+ | 126-150 | 45.7 | -0.8 | -1.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 104-150 | 40.9 | 4.3 | -1.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 554-671 | 45.2 | -0.9 | -5.8 |  |
| pin_move+pin_value | close | pin $2k+ | 114-115 | 49.8 | 1.0 | -4.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 83-103 | 44.6 | 6.7 | 7.3 |  |
| pin_move+sharp_gap | close | pin $2k+ | 239-286 | 45.5 | -0.7 | -5.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 13-16 | 44.8 | 1.4 | -13.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 126-155 | 44.8 | -1.8 | -3.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 104-152 | 40.6 | 4.0 | -2.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-40 | 24.5 | -9.5 | -31.7 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-23 | 30.3 | -4.1 | -35.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 85-118 | 41.9 | 6.1 | 3.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 163-213 | 43.4 | 6.0 | 4.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 108-181 | 37.4 | 2.4 | -3.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 81-124 | 39.5 | 4.7 | -1.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 94-127 | 42.5 | 5.5 | 4.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 116-142 | 45.0 | 6.4 | 6.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 52-89 | 36.9 | 4.5 | 1.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 85-118 | 41.9 | 6.1 | 3.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 108-184 | 37.0 | 1.8 | -4.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 61-105 | 36.7 | 4.2 | -1.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 80-124 | 39.2 | 4.3 | -1.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 55-104 | 34.6 | -0.3 | -10.6 |  |
| money_level+pin_rlm | close | pin $2k+ | 35-26 | 57.4 | 13.7 | 15.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 19-31 | 38.0 | -2.3 | -7.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 45-76 | 37.2 | 0.5 | -9.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-20 | 44.4 | 1.0 | 12.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 57-63 | 47.5 | -2.3 | -8.7 |  |
| money_level+money_moving | close | pin limit <$1k | 138-150 | 47.9 | -2.0 | -8.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 136-143 | 48.7 | -1.2 | -6.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 243-242 | 50.1 | 0.3 | -2.2 |  |
| consensus_gap+money_level | close | pin limit <$1k | 43-44 | 49.4 | -0.8 | -8.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 30-25 | 54.5 | 5.5 | 11.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 59-54 | 52.2 | 2.8 | 2.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 149-151 | 49.7 | -0.2 | -4.7 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 156-150 | 51.0 | 1.1 | -2.3 |  |
| money_level+pin_move | close | pin limit <$1k | 107-110 | 49.3 | -0.7 | -6.1 |  |
| money_level+pin_value | close | pin limit <$1k | 111-90 | 55.2 | 5.3 | 4.4 |  |
| pin_move+pin_value | close | pin limit <$1k | 93-72 | 56.4 | 6.4 | 9.7 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 33-19 | 63.5 | 13.8 | 18.3 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 39-40 | 49.4 | 0.4 | -0.8 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 41-42 | 49.4 | 0.3 | -1.1 |  |
| follow_move+money_level | close | pin limit <$1k | 122-123 | 49.8 | -0.4 | -5.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 130-135 | 49.1 | -0.9 | -6.1 |  |
| follow_move+pin_value | close | pin limit <$1k | 85-56 | 60.3 | 10.3 | 14.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 121-127 | 48.8 | -1.1 | -4.9 |  |
| money_moving+pin_value | close | pin limit <$1k | 92-74 | 55.4 | 5.7 | 8.0 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 122-126 | 49.2 | -0.7 | -4.1 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 95-79 | 54.6 | 4.8 | 6.3 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 96-85 | 53.0 | 3.1 | 2.0 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 64-53 | 54.7 | 4.9 | 5.1 |  |
| money_delta+money_moving | close | pin limit <$1k | 87-83 | 51.2 | 1.4 | 0.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-10 | 58.3 | 10.2 | 29.5 |  |
| money_delta+money_level | close | pin limit <$1k | 29-34 | 46.0 | -4.1 | -11.7 |  |
| money_delta+pin_value | close | pin limit <$1k | 34-15 | 69.4 | 19.7 | 41.2 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 86-81 | 51.5 | 1.7 | 1.4 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 46-53 | 46.5 | -3.1 | -6.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 9-5 | 64.3 | 17.4 | 54.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 38-34 | 52.8 | 3.5 | 7.6 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 70-56 | 55.6 | 6.1 | 13.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 72-58 | 55.4 | 5.7 | 9.7 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 29-12 | 70.7 | 21.1 | 46.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 73-58 | 55.7 | 6.2 | 13.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 9-4 | 69.2 | 20.8 | 32.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 29-15 | 65.9 | 15.8 | 26.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 28-27 | 50.9 | 1.4 | -2.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 46-46 | 50.0 | 0.3 | -3.8 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 56-46 | 54.9 | 5.1 | 5.6 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 93-72 | 56.4 | 6.6 | 8.5 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 47-43 | 52.2 | 2.5 | 0.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 58-52 | 52.7 | 2.9 | 1.4 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 87-69 | 55.8 | 6.0 | 7.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 56-48 | 53.8 | 4.1 | 3.5 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 28-23 | 54.9 | 5.5 | 5.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 56-46 | 54.9 | 5.1 | 5.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 55-41 | 57.3 | 7.5 | 10.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 93-72 | 56.4 | 6.6 | 8.5 |  |
| money_level+pin_rlm | close | pin limit <$1k | 26-21 | 55.3 | 5.2 | 6.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 32-27 | 54.2 | 4.5 | 4.9 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 31-13 | 70.5 | 20.3 | 34.8 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 9-6 | 60.0 | 11.4 | 15.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.8 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 4-9 | 30.8 | -10.2 | -9.9 | -0.09 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.4 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 66-82 | 44.6 | 7.5 | 19.3 | 0.42 |
| rlm_quiet | early | pin $1-2k | 5-10 | 33.3 | -2.1 | -2.6 | -0.43 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -15.9 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 1-4 | 20.0 | -34.3 | -63.1 | 0.34 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.3 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 21-34 | 38.2 | -11.6 | -26.4 | 0.28 |
| pin_move | early | pin $1-2k | 7-19 | 26.9 | -23.6 | -45.1 | 0.52 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.3 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 15-23 | 39.5 | -11.0 | -26.1 | 0.36 |
| money_delta | early | 1-3k bets | 2-2 | 50.0 | 5.5 | -7.4 | -0.43 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 13-13 | 50.0 | 11.7 | 32.3 | 1.03 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.4 | 88.6 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -20.2 | -72.5 | -0.29 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.7 | -100.0 | -0.13 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 33-24 | 57.9 | 7.0 | 4.7 | 0.18 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.1 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1116-975 | 53.4 | 2.7 | -1.8 | 0.13 |
| follow_move | early | pin $1-2k | 55-44 | 55.6 | 6.2 | 6.0 | -0.44 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.2 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 87-72 | 54.7 | 5.4 | 3.9 | -0.03 |
| rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 25.8 | 75.0 | -0.12 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 42-39 | 51.9 | 14.1 | 41.7 | 0.55 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 11-4 | 73.3 | 32.0 | 47.4 | 0.51 |
| money_level | early | 1-3k bets | 38-23 | 62.3 | 6.6 | 3.0 | 0.3 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.4 | -7.7 | -0.39 |
| money_level | early | <1k bets | 272-183 | 59.8 | 1.2 | -4.9 | -0.15 |
| money_level | early | pin $1-2k | 30-17 | 63.8 | 2.0 | 0.4 | -0.01 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.7 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 39-36 | 52.0 | 0.9 | -3.3 | 0.41 |
| sharp_gap | early | 1-3k bets | 33-28 | 54.1 | 6.7 | 14.3 | -0.03 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.5 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 222-195 | 53.2 | 4.7 | 7.6 | 0.26 |
| sharp_gap | early | pin $1-2k | 21-24 | 46.7 | -6.4 | -14.8 | -0.23 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -6.2 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 40-28 | 58.8 | 11.4 | 19.7 | 0.19 |
| money_moving | early | 1-3k bets | 29-15 | 65.9 | 15.4 | 25.8 | 0.26 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.3 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 163-138 | 54.2 | 4.0 | 6.2 | 0.24 |
| money_moving | early | pin $1-2k | 12-16 | 42.9 | -11.7 | -32.6 | 0.29 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.3 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 38-14 | 73.1 | 24.0 | 47.5 | 0.5 |
| pin_value | early | 1-3k bets | 15-13 | 53.6 | 4.8 | 0.6 | -0.11 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.3 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 73-81 | 47.4 | -1.8 | -10.4 | 0.13 |
| pin_value | early | pin $1-2k | 23-38 | 37.7 | -10.2 | -29.3 | 0.22 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 66-58 | 53.2 | 3.5 | 0.7 | 0.04 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.5 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 12-19 | 38.7 | -8.4 | -19.9 | 0.19 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.0 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 548-582 | 48.5 | -2.3 | -9.5 | 0.42 |
| consensus_gap | early | pin $1-2k | 30-33 | 47.6 | -2.3 | -11.4 | 0.37 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.0 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 37-49 | 43.0 | -8.8 | -18.5 | 0.28 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.3 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-2 | 50.0 | 5.5 | -7.4 | -0.43 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -10.1 | -37.7 | -0.57 |
| money_level+money_moving | early | 1-3k bets | 20-7 | 74.1 | 18.4 | 25.4 | 0.44 |
| money_level+pin_value | early | 1-3k bets | 8-6 | 57.1 | 7.4 | 7.5 | 0.07 |
| money_level+sharp_gap | early | 1-3k bets | 24-16 | 60.0 | 8.2 | 10.0 | 0.23 |
| money_moving+pin_value | early | 1-3k bets | 8-5 | 61.5 | 11.8 | 15.2 | 0.0 |
| money_moving+sharp_gap | early | 1-3k bets | 18-10 | 64.3 | 16.3 | 32.2 | 0.3 |
| pin_value+sharp_gap | early | 1-3k bets | 10-6 | 62.5 | 12.5 | 17.7 | -0.12 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 8-6 | 57.1 | 8.5 | -2.7 | 0.7 |
| consensus_gap+pin_value | early | 1-3k bets | 8-5 | 61.5 | 14.7 | 14.3 | 0.23 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.4 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 9-8 | 52.9 | 5.2 | -1.0 | -0.24 |
| follow_move+rlm_quiet | early | 1-3k bets | 4-9 | 30.8 | -10.2 | -9.9 | -0.09 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -18.9 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 7-7 | 50.0 | -6.8 | -20.9 | 0.51 |
| consensus_gap+sharp_gap | early | 1-3k bets | 6-8 | 42.9 | 2.8 | 11.4 | -0.01 |
| follow_move+money_level | early | 1-3k bets | 24-12 | 66.7 | 11.2 | 6.8 | 0.39 |
| follow_move+sharp_gap | early | 1-3k bets | 18-11 | 62.1 | 13.2 | 26.2 | 0.11 |
| follow_move+rlm_ratio | early | 1-3k bets | 7-3 | 70.0 | 25.8 | 75.0 | -0.12 |
| money_level+rlm_ratio | early | 1-3k bets | 5-1 | 83.3 | 32.1 | 60.3 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 7-3 | 70.0 | 25.8 | 75.0 | -0.12 |
| follow_move+money_moving | early | 1-3k bets | 16-5 | 76.2 | 24.7 | 29.2 | 0.34 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.8 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 7-6 | 53.8 | 11.2 | 34.3 | 0.06 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.3 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.2 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.4 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | 3.1 | 57.6 | -0.24 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.0 | -6.5 | 0.65 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.3 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.6 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -30.4 | -53.8 | 0.68 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.2 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.2 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.3 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.9 | -38.4 | 0.9 |
| money_moving+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.9 | -38.4 | 0.9 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.8 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.8 | -100.0 | 1.7 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.4 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -24.9 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.9 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.3 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.3 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.3 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.6 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.1 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 24.6 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -4.8 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.3 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.3 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.3 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.3 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.3 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.2 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.2 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.2 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.2 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.2 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 87-74 | 54.0 | -0.4 | -0.8 | 1.01 |
| consensus_gap+money_level | early | <1k bets | 66-45 | 59.5 | -4.9 | -9.0 | 0.03 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 131-63 | 67.5 | 7.8 | 0.5 | 0.16 |
| follow_move+sharp_gap | early | <1k bets | 111-69 | 61.7 | 12.7 | 22.5 | 0.52 |
| money_level+sharp_gap | early | <1k bets | 152-99 | 60.6 | 5.1 | 1.1 | 0.08 |
| follow_move+money_moving | early | <1k bets | 81-58 | 58.3 | 7.5 | 18.1 | 0.54 |
| money_level+money_moving | early | <1k bets | 96-63 | 60.4 | 4.0 | 0.3 | 0.08 |
| money_moving+sharp_gap | early | <1k bets | 102-85 | 54.5 | 6.8 | 16.8 | 0.39 |
| consensus_gap+money_moving | early | <1k bets | 26-27 | 49.1 | -2.1 | -4.0 | 0.6 |
| follow_move+money_delta | early | <1k bets | 6-7 | 46.2 | 7.8 | 29.3 | 1.32 |
| money_delta+money_level | early | <1k bets | 5-5 | 50.0 | 8.7 | 45.7 | 1.46 |
| money_delta+money_moving | early | <1k bets | 12-13 | 48.0 | 10.1 | 30.0 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 11-11 | 50.0 | 12.8 | 39.0 | 1.21 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 66-82 | 44.6 | 7.5 | 19.3 | 0.42 |
| money_moving+rlm_quiet | early | <1k bets | 24-27 | 47.1 | 8.6 | 46.6 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 32-31 | 50.8 | 13.5 | 48.2 | 0.2 |
| follow_move+rlm_ratio | early | <1k bets | 42-39 | 51.9 | 14.1 | 41.7 | 0.55 |
| rlm_quiet+rlm_ratio | early | <1k bets | 28-24 | 53.8 | 17.6 | 64.8 | 0.08 |
| rlm_ratio+sharp_gap | early | <1k bets | 42-39 | 51.9 | 14.1 | 41.7 | 0.55 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.1 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-16 | 42.9 | -6.1 | -14.4 | 0.48 |
| consensus_gap+pin_value | early | <1k bets | 28-37 | 43.1 | -4.5 | -19.4 | 0.26 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.2 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.1 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-7 | 36.4 | -13.3 | -36.5 | 0.22 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.8 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.2 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.9 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.9 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -20.2 | -72.5 | -0.29 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.8 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.0 | 1.8 | 0.91 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.9 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.2 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.5 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 4.8 | -6.5 | 1.52 |
| money_moving+rlm_ratio | early | <1k bets | 21-18 | 53.8 | 16.1 | 73.3 | 1.12 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.4 | -65.2 | 0.37 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.4 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -3.2 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.1 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-4 | 42.9 | 11.5 | 47.9 | 0.49 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.0 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.8 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 10-5 | 66.7 | 4.2 | 11.4 | 0.19 |
| consensus_gap+money_moving | early | pin $1-2k | 3-3 | 50.0 | -6.5 | -3.0 | 0.25 |
| consensus_gap+pin_value | early | pin $1-2k | 11-13 | 45.8 | 1.6 | -15.5 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 5-10 | 33.3 | -2.1 | -2.6 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 10-9 | 52.6 | -1.8 | 3.8 | -0.72 |
| money_level+money_moving | early | pin $1-2k | 11-10 | 52.4 | -7.8 | -19.5 | 0.21 |
| money_level+pin_value | early | pin $1-2k | 3-6 | 33.3 | -18.3 | -37.9 | 0.63 |
| money_moving+pin_value | early | pin $1-2k | 2-5 | 28.6 | -24.9 | -47.4 | 0.81 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.1 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -19.2 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -40.3 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.3 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 18-13 | 58.1 | -2.4 | -7.7 | -0.16 |
| money_moving+sharp_gap | early | pin $1-2k | 6-12 | 33.3 | -21.5 | -47.5 | 0.3 |
| pin_value+sharp_gap | early | pin $1-2k | 2-7 | 22.2 | -28.0 | -58.3 | -0.01 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -3.9 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.1 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.1 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.4 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 14-7 | 66.7 | 3.8 | 2.1 | -0.19 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.0 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 5-4 | 55.6 | -3.6 | -20.1 | -0.1 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 6-5 | 54.5 | 0.8 | -7.9 | -0.77 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.7 | -100.0 | -0.13 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 3-3 | 50.0 | 0.8 | -10.9 | 0.1 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.0 | -59.1 | 0.33 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.8 | -100.0 | 1.6 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.3 | -33.3 | 0.09 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -13.8 | -24.2 | 0.34 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.0 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.5 | -73.6 | 0.31 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.9 | -38.4 | 0.9 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.4 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.4 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 4.9 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.4 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -28.2 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -15.9 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.1 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 23.9 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.3 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.2 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.2 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 22-10 | 68.8 | 18.8 | 27.7 | 0.63 |
| money_level+sharp_gap | early | pin limit <$1k | 30-23 | 56.6 | 7.9 | 5.6 | 0.35 |
| money_moving+sharp_gap | early | pin limit <$1k | 26-9 | 74.3 | 27.4 | 56.3 | 0.36 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.8 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.2 | 23.7 | 0.39 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.1 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-8 | 65.2 | 15.3 | 23.5 | 0.13 |
| consensus_gap+follow_move | early | pin limit <$1k | 9-10 | 47.4 | -5.2 | -14.9 | 0.43 |
| consensus_gap+money_level | early | pin limit <$1k | 8-7 | 53.3 | -2.1 | -9.1 | 0.35 |
| consensus_gap+pin_value | early | pin limit <$1k | 25-29 | 46.3 | -2.5 | -13.0 | 0.3 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 20.7 | 59.1 | 0.83 |
| follow_move+money_level | early | pin limit <$1k | 20-17 | 54.1 | 3.7 | 0.5 | 0.35 |
| follow_move+pin_value | early | pin limit <$1k | 23-17 | 57.5 | 7.9 | 8.8 | -0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 20-13 | 60.6 | 14.1 | 16.7 | 0.24 |
| follow_move+rlm_ratio | early | pin limit <$1k | 11-4 | 73.3 | 32.0 | 47.4 | 0.51 |
| money_level+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 35.2 | 49.7 | 0.61 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 11-4 | 73.3 | 32.0 | 47.4 | 0.51 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 11-3 | 78.6 | 28.9 | 73.1 | 0.69 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.1 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 18-8 | 69.2 | 21.1 | 31.0 | 0.64 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.3 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.6 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-3 | 62.5 | 20.6 | 24.3 | -0.07 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 11.0 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.7 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-11 | 47.6 | -2.1 | -12.0 | 0.64 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.2 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-7 | 30.0 | -19.9 | -49.6 | 0.34 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.2 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.2 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -18.2 | -55.3 | 0.54 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 49.8 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.8 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.2 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 209-322 | 39.4 | -2.3 | -11.5 |  |
| rlm_quiet | close | 3k+ bets | 105-134 | 43.9 | 2.1 | -2.2 |  |
| rlm_quiet | close | <1k bets | 60-77 | 43.8 | 1.7 | 0.8 |  |
| rlm_quiet | close | pin $1-2k | 125-156 | 44.5 | 0.1 | -2.7 |  |
| rlm_quiet | close | pin $2k+ | 108-148 | 42.2 | 4.8 | 6.3 |  |
| rlm_quiet | close | pin limit <$1k | 59-48 | 55.1 | 5.3 | 6.3 |  |
| pin_move | close | 1-3k bets | 436-412 | 51.4 | 2.4 | 0.5 |  |
| pin_move | close | 3k+ bets | 197-229 | 46.2 | -3.8 | -8.6 |  |
| pin_move | close | <1k bets | 93-86 | 52.0 | 2.1 | 8.6 |  |
| pin_move | close | pin $1-2k | 338-326 | 50.9 | 1.2 | 0.2 |  |
| pin_move | close | pin $2k+ | 287-298 | 49.1 | 0.3 | -1.3 |  |
| pin_move | close | pin limit <$1k | 101-106 | 48.8 | -1.2 | -6.8 |  |
| money_delta | close | 1-3k bets | 229-275 | 45.4 | 1.8 | -5.4 |  |
| money_delta | close | 3k+ bets | 122-139 | 46.7 | 2.8 | 0.5 |  |
| money_delta | close | <1k bets | 49-69 | 41.5 | -1.6 | 9.5 |  |
| money_delta | close | pin $1-2k | 142-153 | 48.1 | 2.8 | 2.7 |  |
| money_delta | close | pin $2k+ | 114-157 | 42.1 | 1.8 | -1.3 |  |
| money_delta | close | pin limit <$1k | 57-44 | 56.4 | 6.6 | 8.4 |  |
| pin_rlm | close | 1-3k bets | 111-141 | 44.0 | 2.9 | -4.0 |  |
| pin_rlm | close | 3k+ bets | 53-71 | 42.7 | 1.9 | -1.1 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 85-97 | 46.7 | 2.6 | 4.3 |  |
| pin_rlm | close | pin $2k+ | 69-114 | 37.7 | 2.3 | -4.3 |  |
| pin_rlm | close | pin limit <$1k | 32-29 | 52.5 | 2.8 | 1.0 |  |
| follow_move | close | 1-3k bets | 655-668 | 49.5 | 0.3 | -6.0 |  |
| follow_move | close | 3k+ bets | 298-308 | 49.2 | -1.0 | -6.2 |  |
| follow_move | close | <1k bets | 183-161 | 53.2 | 2.9 | 0.2 |  |
| follow_move | close | pin $1-2k | 376-366 | 50.7 | 1.0 | -2.2 |  |
| follow_move | close | pin $2k+ | 354-329 | 51.8 | 2.0 | 0.9 |  |
| follow_move | close | pin limit <$1k | 134-123 | 52.1 | 2.1 | -0.6 |  |
| rlm_ratio | close | 1-3k bets | 167-208 | 44.5 | 2.8 | -1.9 |  |
| rlm_ratio | close | 3k+ bets | 64-99 | 39.3 | -2.4 | -13.7 |  |
| rlm_ratio | close | <1k bets | 41-44 | 48.2 | 5.8 | 18.1 |  |
| rlm_ratio | close | pin $1-2k | 107-109 | 49.5 | 5.3 | 8.0 |  |
| rlm_ratio | close | pin $2k+ | 64-98 | 39.5 | 3.6 | -0.6 |  |
| rlm_ratio | close | pin limit <$1k | 49-38 | 56.3 | 6.6 | 8.1 |  |
| money_level | close | 1-3k bets | 877-646 | 57.6 | 2.3 | -3.0 |  |
| money_level | close | 3k+ bets | 371-347 | 51.7 | -3.3 | -10.2 |  |
| money_level | close | <1k bets | 225-156 | 59.1 | 3.0 | -4.4 |  |
| money_level | close | pin $1-2k | 442-408 | 52.0 | -1.3 | -8.2 |  |
| money_level | close | pin $2k+ | 438-350 | 55.6 | -2.0 | -7.4 |  |
| money_level | close | pin limit <$1k | 138-150 | 47.9 | -2.3 | -9.3 |  |
| sharp_gap | close | 1-3k bets | 704-742 | 48.7 | 0.7 | -5.7 |  |
| sharp_gap | close | 3k+ bets | 301-394 | 43.3 | -4.3 | -12.9 |  |
| sharp_gap | close | <1k bets | 182-174 | 51.1 | 2.3 | 1.3 |  |
| sharp_gap | close | pin $1-2k | 385-421 | 47.8 | -0.3 | -3.9 |  |
| sharp_gap | close | pin $2k+ | 334-425 | 44.0 | -2.1 | -8.4 |  |
| sharp_gap | close | pin limit <$1k | 141-133 | 51.5 | 1.6 | -1.6 |  |
| money_moving | close | 1-3k bets | 711-740 | 49.0 | 0.9 | -5.3 |  |
| money_moving | close | 3k+ bets | 305-392 | 43.8 | -4.5 | -13.7 |  |
| money_moving | close | <1k bets | 182-172 | 51.4 | 2.6 | 2.3 |  |
| money_moving | close | pin $1-2k | 388-422 | 47.9 | -0.3 | -4.0 |  |
| money_moving | close | pin $2k+ | 344-417 | 45.2 | -1.1 | -6.6 |  |
| money_moving | close | pin limit <$1k | 142-136 | 51.1 | 1.2 | -2.3 |  |
| pin_value | close | 1-3k bets | 321-271 | 54.2 | 5.1 | 6.4 |  |
| pin_value | close | 3k+ bets | 113-147 | 43.5 | -6.2 | -16.8 |  |
| pin_value | close | <1k bets | 68-61 | 52.7 | 3.7 | 8.6 |  |
| pin_value | close | pin $1-2k | 237-228 | 51.0 | 1.6 | -0.9 |  |
| pin_value | close | pin $2k+ | 155-160 | 49.2 | 0.6 | 0.8 |  |
| pin_value | close | pin limit <$1k | 112-92 | 54.9 | 4.9 | 4.2 |  |
| consensus_gap | close | 1-3k bets | 249-189 | 56.8 | 3.5 | -1.4 |  |
| consensus_gap | close | 3k+ bets | 116-107 | 52.0 | -3.4 | -9.4 |  |
| consensus_gap | close | <1k bets | 66-56 | 54.1 | 0.8 | 0.2 |  |
| consensus_gap | close | pin $1-2k | 123-93 | 56.9 | 4.2 | 11.7 |  |
| consensus_gap | close | pin $2k+ | 157-114 | 57.9 | 0.3 | 0.5 |  |
| consensus_gap | close | pin limit <$1k | 29-30 | 49.2 | -0.1 | -6.5 |  |
| follow_move+pin_move | close | 1-3k bets | 316-311 | 50.4 | 1.5 | -1.7 |  |
| money_delta+money_moving | close | 1-3k bets | 171-224 | 43.3 | 1.2 | -7.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 172-222 | 43.7 | 1.5 | -6.8 |  |
| money_moving+sharp_gap | close | 1-3k bets | 691-725 | 48.8 | 0.8 | -5.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 172-85 | 66.9 | 6.6 | 4.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 209-322 | 39.4 | -2.3 | -11.5 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 108-134 | 44.6 | 1.7 | -2.3 |  |
| consensus_gap+follow_move | close | 1-3k bets | 72-57 | 55.8 | 4.2 | -2.2 |  |
| follow_move+money_level | close | 1-3k bets | 347-256 | 57.5 | 2.2 | -2.4 |  |
| money_level+money_moving | close | 1-3k bets | 462-374 | 55.3 | 2.7 | -1.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 455-372 | 55.0 | 2.5 | -2.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 99-91 | 52.1 | 2.2 | -2.9 |  |
| consensus_gap+pin_move | close | 1-3k bets | 64-41 | 61.0 | 10.5 | 19.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 81-70 | 53.6 | 5.8 | 7.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 100-93 | 51.8 | 2.1 | -3.3 |  |
| follow_move+money_moving | close | 1-3k bets | 348-369 | 48.5 | 1.1 | -3.5 |  |
| follow_move+pin_value | close | 1-3k bets | 113-84 | 57.4 | 7.5 | 13.3 |  |
| follow_move+sharp_gap | close | 1-3k bets | 350-372 | 48.5 | 1.1 | -3.8 |  |
| money_level+pin_move | close | 1-3k bets | 218-177 | 55.2 | 2.3 | -0.1 |  |
| money_level+pin_value | close | 1-3k bets | 166-124 | 57.2 | 7.2 | 6.8 |  |
| money_moving+pin_move | close | 1-3k bets | 238-227 | 51.2 | 3.9 | 2.0 |  |
| money_moving+pin_value | close | 1-3k bets | 146-129 | 53.1 | 4.8 | 5.4 |  |
| pin_move+pin_value | close | 1-3k bets | 138-119 | 53.7 | 3.8 | 1.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 235-232 | 50.3 | 3.2 | 0.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 148-133 | 52.7 | 4.2 | 4.5 |  |
| follow_move+money_delta | close | 1-3k bets | 121-151 | 44.5 | 1.1 | -8.3 |  |
| money_delta+pin_move | close | 1-3k bets | 83-86 | 49.1 | 5.4 | -2.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 65-110 | 37.1 | -3.5 | -19.9 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 167-208 | 44.5 | 2.8 | -1.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 119-175 | 40.5 | -0.2 | -6.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 165-202 | 45.0 | 3.1 | -0.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 97-155 | 38.5 | -1.3 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 118-179 | 39.7 | -1.1 | -8.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 167-208 | 44.5 | 2.8 | -1.9 |  |
| money_delta+money_level | close | 1-3k bets | 56-46 | 54.9 | 7.9 | 7.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 11-28 | 28.2 | -9.4 | -41.0 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 15-19 | 44.1 | 6.1 | -9.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 82-116 | 41.4 | 0.4 | -11.9 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 12-17 | 41.4 | 2.0 | -9.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 32-21 | 60.4 | 13.9 | 17.6 |  |
| money_moving+pin_rlm | close | 1-3k bets | 111-136 | 44.9 | 3.7 | -2.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 111-141 | 44.0 | 2.9 | -4.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 55-41 | 57.3 | 10.8 | 11.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 20-23 | 46.5 | 6.6 | 2.9 |  |
| follow_move+pin_rlm | close | 1-3k bets | 94-102 | 48.0 | 6.3 | 6.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 56-79 | 41.5 | 1.5 | -16.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 108-112 | 49.1 | 6.5 | 5.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 98-95 | 50.8 | 7.6 | 9.5 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 55-81 | 40.4 | 0.6 | -3.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 94-102 | 48.0 | 6.3 | 6.0 |  |
| money_delta+pin_value | close | 1-3k bets | 49-33 | 59.8 | 13.7 | 27.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 29-32 | 47.5 | -0.8 | 7.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 29-21 | 58.0 | 10.0 | 10.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 26-30 | 46.4 | 0.7 | -9.7 |  |
| money_level+money_moving | close | 3k+ bets | 175-209 | 45.6 | -7.1 | -17.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 169-208 | 44.8 | -7.3 | -17.1 |  |
| money_moving+sharp_gap | close | 3k+ bets | 293-382 | 43.4 | -4.4 | -13.5 |  |
| follow_move+money_delta | close | 3k+ bets | 48-77 | 38.4 | -4.6 | -15.3 |  |
| follow_move+money_level | close | 3k+ bets | 153-145 | 51.3 | -4.5 | -12.8 |  |
| follow_move+money_moving | close | 3k+ bets | 149-197 | 43.1 | -5.5 | -16.2 |  |
| follow_move+pin_move | close | 3k+ bets | 159-165 | 49.1 | -1.0 | -3.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 45-54 | 45.5 | 4.3 | 2.7 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 64-99 | 39.3 | -2.4 | -13.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 146-197 | 42.6 | -5.3 | -15.4 |  |
| money_delta+money_level | close | 3k+ bets | 26-38 | 40.6 | -5.5 | -19.3 |  |
| money_delta+money_moving | close | 3k+ bets | 93-111 | 45.6 | 2.5 | 0.9 |  |
| money_delta+pin_move | close | 3k+ bets | 35-51 | 40.7 | -4.6 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 30-35 | 46.2 | 5.4 | 14.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 32-46 | 41.0 | 0.3 | -4.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 92-109 | 45.8 | 2.8 | 1.5 |  |
| money_level+pin_move | close | 3k+ bets | 91-106 | 46.2 | -8.2 | -18.1 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-14 | 41.7 | -3.4 | -19.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-23 | 36.1 | -9.7 | -30.5 |  |
| money_moving+pin_move | close | 3k+ bets | 99-138 | 41.8 | -6.8 | -14.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 51-68 | 42.9 | 2.2 | -0.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 61-97 | 38.6 | -3.1 | -15.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 49-59 | 45.4 | 2.8 | 3.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 42-53 | 44.2 | 1.6 | -2.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 97-141 | 40.8 | -7.5 | -15.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 45-54 | 45.5 | 4.3 | 2.7 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 53-71 | 42.7 | 1.9 | -1.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 64-99 | 39.3 | -2.4 | -13.7 |  |
| consensus_gap+money_level | close | 3k+ bets | 80-63 | 55.9 | -4.7 | -10.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 53-61 | 46.5 | -6.3 | -12.7 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 50-61 | 45.0 | -6.5 | -13.6 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 105-134 | 43.9 | 2.1 | -2.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 58-69 | 45.7 | 3.4 | 3.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 33-47 | 41.2 | 0.9 | -3.4 |  |
| money_level+pin_value | close | 3k+ bets | 49-77 | 38.9 | -11.7 | -26.9 |  |
| money_moving+pin_value | close | 3k+ bets | 52-80 | 39.4 | -9.8 | -23.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 52-81 | 39.1 | -10.3 | -23.6 |  |
| consensus_gap+follow_move | close | 3k+ bets | 47-37 | 56.0 | -2.8 | -8.5 |  |
| consensus_gap+pin_value | close | 3k+ bets | 33-38 | 46.5 | -2.6 | -7.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 57-86 | 39.9 | -1.9 | -12.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 59-85 | 41.0 | -0.5 | -9.3 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 3.5 | 3.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 46-71 | 39.3 | -0.7 | -9.7 |  |
| pin_move+pin_value | close | 3k+ bets | 56-72 | 43.8 | -6.1 | -17.3 |  |
| follow_move+pin_value | close | 3k+ bets | 41-49 | 45.6 | -4.2 | -13.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-12 | 60.0 | 17.8 | 32.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 38-35 | 52.1 | -3.6 | -9.1 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-12 | 42.9 | -1.7 | -18.9 |  |
| money_delta+pin_value | close | 3k+ bets | 27-32 | 45.8 | -2.2 | -7.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 13-17 | 43.3 | -5.3 | -17.8 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 7-9 | 43.8 | -0.2 | -17.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 7-7 | 50.0 | 7.2 | -5.3 |  |
| pin_rlm+pin_value | close | 3k+ bets | 14-12 | 53.8 | 6.1 | 2.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 11-12 | 47.8 | 0.6 | -8.9 |  |
| consensus_gap+money_level | close | <1k bets | 49-24 | 67.1 | 5.3 | -2.1 |  |
| consensus_gap+money_moving | close | <1k bets | 27-24 | 52.9 | -0.6 | 4.2 |  |
| consensus_gap+pin_value | close | <1k bets | 16-18 | 47.1 | -1.5 | 11.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-25 | 51.9 | -1.2 | 3.0 |  |
| follow_move+pin_move | close | <1k bets | 68-62 | 52.3 | 2.5 | 13.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 60-77 | 43.8 | 1.7 | 0.8 |  |
| money_level+money_moving | close | <1k bets | 118-86 | 57.8 | 4.0 | -3.1 |  |
| money_level+pin_value | close | <1k bets | 35-34 | 50.7 | 0.8 | -4.5 |  |
| money_level+sharp_gap | close | <1k bets | 120-88 | 57.7 | 3.8 | -3.9 |  |
| money_moving+pin_value | close | <1k bets | 32-26 | 55.2 | 6.1 | 17.0 |  |
| money_moving+sharp_gap | close | <1k bets | 177-170 | 51.0 | 2.4 | 2.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 26-22 | 54.2 | 9.7 | 47.2 |  |
| pin_value+sharp_gap | close | <1k bets | 31-26 | 54.4 | 5.3 | 15.7 |  |
| follow_move+money_moving | close | <1k bets | 92-72 | 56.1 | 7.4 | 13.1 |  |
| follow_move+sharp_gap | close | <1k bets | 90-72 | 55.6 | 6.8 | 12.2 |  |
| money_level+pin_move | close | <1k bets | 49-43 | 53.3 | 0.1 | -3.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-34 | 51.4 | 9.6 | 29.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-33 | 51.5 | 9.6 | 30.5 |  |
| follow_move+money_delta | close | <1k bets | 25-38 | 39.7 | -4.2 | -0.9 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.4 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 24-13 | 64.9 | 14.9 | 23.5 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 5.8 | 18.1 |  |
| money_delta+money_moving | close | <1k bets | 36-56 | 39.1 | -2.4 | 13.2 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.5 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.5 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.6 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-26 | 39.5 | -1.6 | 10.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-28 | 39.1 | -2.7 | 6.9 |  |
| money_delta+sharp_gap | close | <1k bets | 36-56 | 39.1 | -2.4 | 13.2 |  |
| money_moving+pin_move | close | <1k bets | 46-45 | 50.5 | 2.7 | 17.8 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 5.8 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.2 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 28-27 | 50.9 | 0.5 | -3.6 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 4.8 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 46-45 | 50.5 | 2.7 | 17.8 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 12.8 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 13.8 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.4 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.2 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.4 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-31 | 50.0 | 8.9 | 30.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-44 | 48.2 | 5.8 | 18.1 |  |
| consensus_gap+follow_move | close | <1k bets | 20-7 | 74.1 | 13.5 | 15.0 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -3.5 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 95-51 | 65.1 | 7.6 | 4.9 |  |
| money_delta+money_level | close | <1k bets | 6-12 | 33.3 | -12.2 | -32.7 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.3 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.5 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.1 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.5 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.4 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.8 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 104-118 | 46.8 | 3.1 | 3.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 104-117 | 47.1 | 3.2 | 4.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 378-411 | 47.9 | -0.2 | -3.5 |  |
| consensus_gap+follow_move | close | pin $1-2k | 47-25 | 65.3 | 11.2 | 13.7 |  |
| consensus_gap+money_level | close | pin $1-2k | 79-52 | 60.3 | 3.7 | 0.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 49-45 | 52.1 | 2.9 | 17.6 |  |
| consensus_gap+pin_move | close | pin $1-2k | 46-33 | 58.2 | 6.6 | 12.1 |  |
| consensus_gap+pin_value | close | pin $1-2k | 59-57 | 50.9 | 2.3 | 6.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 49-45 | 52.1 | 2.9 | 17.9 |  |
| follow_move+money_level | close | pin $1-2k | 192-155 | 55.3 | 1.8 | -2.0 |  |
| follow_move+money_moving | close | pin $1-2k | 210-206 | 50.5 | 2.5 | 1.2 |  |
| follow_move+pin_move | close | pin $1-2k | 247-252 | 49.5 | -0.0 | -1.8 |  |
| follow_move+pin_value | close | pin $1-2k | 86-78 | 52.4 | 2.5 | -0.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 212-207 | 50.6 | 2.5 | 1.5 |  |
| money_level+money_moving | close | pin $1-2k | 227-233 | 49.3 | -1.7 | -9.2 |  |
| money_level+pin_move | close | pin $1-2k | 162-154 | 51.3 | -1.1 | -6.5 |  |
| money_level+pin_value | close | pin $1-2k | 124-110 | 53.0 | 3.0 | -1.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 223-232 | 49.0 | -1.9 | -9.5 |  |
| money_moving+pin_move | close | pin $1-2k | 177-179 | 49.7 | 1.2 | 1.3 |  |
| money_moving+pin_value | close | pin $1-2k | 105-101 | 51.0 | 2.1 | 2.5 |  |
| pin_move+pin_value | close | pin $1-2k | 103-102 | 50.2 | 0.2 | -4.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 178-185 | 49.0 | 0.8 | 0.2 |  |
| pin_value+sharp_gap | close | pin $1-2k | 105-100 | 51.2 | 2.4 | 2.9 |  |
| follow_move+money_delta | close | pin $1-2k | 78-92 | 45.9 | 0.6 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 125-156 | 44.5 | 0.1 | -2.7 |  |
| money_delta+pin_move | close | pin $1-2k | 64-64 | 50.0 | 4.3 | 3.9 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 43-64 | 40.2 | -3.0 | -13.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 86-101 | 46.0 | 0.6 | 3.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 76-80 | 48.7 | 4.1 | 10.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 107-109 | 49.5 | 5.3 | 8.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 85-85 | 50.0 | 4.9 | 11.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 79-76 | 51.0 | 5.4 | 14.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 48-61 | 44.0 | 0.5 | 7.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 76-80 | 48.7 | 4.1 | 10.1 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 85-97 | 46.7 | 2.6 | 4.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 64-78 | 45.1 | 2.0 | 5.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 79-90 | 46.7 | 2.8 | 5.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 107-109 | 49.5 | 5.3 | 8.0 |  |
| money_delta+money_level | close | pin $1-2k | 34-32 | 51.5 | 4.3 | -0.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 46-53 | 46.5 | 3.5 | -0.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 53-63 | 45.7 | 2.3 | -2.7 |  |
| money_level+pin_rlm | close | pin $1-2k | 19-18 | 51.4 | 5.4 | 0.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 30-24 | 55.6 | 9.1 | 7.6 |  |
| money_moving+pin_rlm | close | pin $1-2k | 83-92 | 47.4 | 3.0 | 6.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 105-105 | 50.0 | 5.5 | 9.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 79-90 | 46.7 | 3.0 | 5.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-9 | 47.1 | 5.1 | -7.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 23-32 | 41.8 | -7.3 | -19.3 |  |
| money_delta+pin_value | close | pin $1-2k | 38-28 | 57.6 | 10.1 | 23.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-7 | 69.6 | 27.1 | 108.8 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.4 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 22-19 | 53.7 | 5.5 | 4.8 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 21-18 | 53.8 | 5.4 | 3.2 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-5 | 61.5 | 17.7 | 27.2 |  |
| follow_move+pin_move | close | pin $2k+ | 227-214 | 51.5 | 2.5 | 3.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 109-65 | 62.6 | -1.8 | -4.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 108-148 | 42.2 | 4.8 | 6.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 80-99 | 44.7 | 6.3 | 9.4 |  |
| money_level+money_moving | close | pin $2k+ | 225-223 | 50.2 | -2.7 | -8.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 219-227 | 49.1 | -3.6 | -9.7 |  |
| money_moving+sharp_gap | close | pin $2k+ | 332-414 | 44.5 | -1.6 | -7.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 50-46 | 52.1 | 4.7 | 6.1 |  |
| follow_move+money_level | close | pin $2k+ | 182-133 | 57.8 | -1.2 | -5.7 |  |
| follow_move+money_moving | close | pin $2k+ | 159-190 | 45.6 | -0.4 | -5.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 152-190 | 44.4 | -1.2 | -6.2 |  |
| money_level+pin_move | close | pin $2k+ | 140-113 | 55.3 | -0.8 | -3.9 |  |
| money_moving+pin_move | close | pin $2k+ | 145-169 | 46.2 | 0.2 | -2.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 142-172 | 45.2 | -0.7 | -3.9 |  |
| money_delta+money_level | close | pin $2k+ | 28-28 | 50.0 | 5.1 | 1.7 |  |
| money_delta+money_moving | close | pin $2k+ | 87-133 | 39.5 | 1.1 | -2.3 |  |
| money_delta+sharp_gap | close | pin $2k+ | 87-132 | 39.7 | 1.3 | -1.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 56-68 | 45.2 | -7.0 | -14.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 54-69 | 43.9 | -7.8 | -14.8 |  |
| money_level+pin_value | close | pin $2k+ | 62-69 | 47.3 | -3.3 | -11.9 |  |
| money_moving+pin_value | close | pin $2k+ | 70-86 | 44.9 | -2.7 | -7.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 70-90 | 43.8 | -4.1 | -10.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-18 | 33.3 | -5.2 | -30.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 20-16 | 55.6 | 10.7 | 7.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 69-111 | 38.3 | 3.2 | -2.7 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 69-114 | 37.7 | 2.3 | -4.3 |  |
| follow_move+money_delta | close | pin $2k+ | 49-74 | 39.8 | 0.6 | -6.2 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 64-98 | 39.5 | 3.6 | -0.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 31-54 | 36.5 | 0.9 | -5.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 64-97 | 39.8 | 4.0 | 0.0 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 64-98 | 39.5 | 3.6 | -0.6 |  |
| money_level+rlm_ratio | close | pin $2k+ | 21-22 | 48.8 | 5.0 | -3.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 53-31 | 63.1 | 2.0 | 1.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 51-36 | 58.6 | 3.2 | 6.8 |  |
| follow_move+pin_value | close | pin $2k+ | 44-36 | 55.0 | 5.7 | 15.5 |  |
| pin_move+pin_value | close | pin $2k+ | 68-70 | 49.3 | -0.3 | -7.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 57-75 | 43.2 | 8.0 | 10.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 57-75 | 43.2 | 8.0 | 10.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-13 | 48.0 | 1.6 | 29.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 53-86 | 38.1 | 3.4 | 0.4 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 52-85 | 38.0 | 3.0 | -0.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 29-54 | 34.9 | -1.0 | -8.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 39-71 | 35.5 | 2.9 | 1.2 |  |
| money_delta+pin_move | close | pin $2k+ | 46-71 | 39.3 | -1.5 | -5.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 34-64 | 34.7 | -0.2 | -8.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 62-79 | 44.0 | 7.0 | 9.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 55-65 | 45.8 | 8.7 | 12.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 38-60 | 38.8 | 6.0 | 10.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 12-18 | 40.0 | 0.5 | -8.3 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-10 | 37.5 | -2.9 | -20.4 |  |
| money_delta+pin_value | close | pin $2k+ | 28-34 | 45.2 | 0.5 | 5.4 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-7 | 46.2 | 8.6 | 0.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 9-9 | 50.0 | 5.7 | -5.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-18 | 41.9 | -0.8 | -20.7 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 14-9 | 60.9 | 11.8 | 15.7 |  |
| consensus_gap+money_level | close | pin limit <$1k | 14-19 | 42.4 | -7.5 | -20.1 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 16-23 | 41.0 | -7.8 | -21.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 22-23 | 48.9 | -0.6 | -7.2 |  |
| follow_move+money_level | close | pin limit <$1k | 67-69 | 49.3 | -1.0 | -6.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 82-77 | 51.6 | 1.6 | -1.2 |  |
| follow_move+pin_value | close | pin limit <$1k | 48-33 | 59.3 | 9.0 | 12.6 |  |
| money_level+money_moving | close | pin limit <$1k | 68-73 | 48.2 | -1.9 | -8.3 |  |
| money_level+pin_value | close | pin limit <$1k | 64-57 | 52.9 | 2.7 | 0.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 55-49 | 52.9 | 2.9 | 0.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 69-75 | 47.9 | -2.1 | -8.3 |  |
| money_level+pin_move | close | pin limit <$1k | 56-62 | 47.5 | -2.7 | -9.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 137-129 | 51.5 | 1.6 | -1.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 51-47 | 52.0 | 1.8 | -1.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 59-48 | 55.1 | 5.3 | 6.3 |  |
| money_moving+pin_move | close | pin limit <$1k | 61-65 | 48.4 | -1.5 | -7.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-4 | 63.6 | 15.5 | 22.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 14-15 | 48.3 | -0.9 | -8.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 3-3 | 50.0 | 3.4 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 5-3 | 62.5 | 15.1 | 21.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 4-3 | 57.1 | 10.1 | 11.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 16-24 | 40.0 | -8.9 | -23.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 26-26 | 50.0 | 0.4 | -3.8 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 24-24 | 50.0 | 0.4 | -3.9 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 49-38 | 56.3 | 6.6 | 8.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 84-77 | 52.2 | 2.2 | -0.1 |  |
| money_delta+money_moving | close | pin limit <$1k | 44-38 | 53.7 | 3.9 | 3.1 |  |
| money_delta+pin_move | close | pin limit <$1k | 17-23 | 42.5 | -7.0 | -18.2 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 14-17 | 45.2 | -4.2 | -12.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 19-10 | 65.5 | 16.2 | 26.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 22-22 | 50.0 | 0.5 | -3.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 44-38 | 53.7 | 3.9 | 3.1 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 32-29 | 52.5 | 2.8 | 1.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 38-26 | 59.4 | 9.7 | 14.4 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 47-37 | 56.0 | 6.2 | 7.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 32-29 | 52.5 | 2.8 | 1.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 26-25 | 51.0 | 1.4 | -1.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 24-26 | 48.0 | -1.6 | -7.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 58-64 | 47.5 | -2.4 | -9.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 14-13 | 51.9 | 2.6 | 0.1 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 24-24 | 50.0 | 0.4 | -3.9 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 32-29 | 52.5 | 2.8 | 1.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 34-23 | 59.6 | 10.0 | 14.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 38-27 | 58.5 | 8.8 | 12.5 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 49-38 | 56.3 | 6.6 | 8.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 21-7 | 75.0 | 25.0 | 43.2 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 17-8 | 68.0 | 18.0 | 30.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 15-8 | 65.2 | 15.2 | 24.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 56-51 | 52.3 | 2.4 | -0.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 66-72 | 47.8 | -2.3 | -9.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 10-8 | 55.6 | 5.6 | 6.5 |  |
| money_delta+money_level | close | pin limit <$1k | 4-15 | 21.1 | -28.9 | -59.4 |  |
| money_level+pin_rlm | close | pin limit <$1k | 7-9 | 43.8 | -6.2 | -16.2 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 11-13 | 45.8 | -4.2 | -12.3 |  |
| rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -23.6 | -50.0 | -0.25 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 41.1 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 38-53 | 41.8 | 3.5 | 18.4 | 0.56 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 6.2 | -2.2 | -0.09 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -8.9 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.0 | -4.5 | 0.25 |
| pin_move | early | 1-3k bets | 1-3 | 25.0 | -30.2 | -53.8 | 0.68 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.7 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 16-26 | 38.1 | -12.2 | -24.8 | 0.27 |
| pin_move | early | pin $1-2k | 7-16 | 30.4 | -21.8 | -38.0 | 0.55 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 41.1 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 10-17 | 37.0 | -13.0 | -29.0 | 0.41 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 5-6 | 45.5 | 10.4 | 51.5 | 2.67 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.7 | -100.0 | 0.25 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| follow_move | early | 1-3k bets | 11-4 | 73.3 | 20.1 | 20.6 | 0.68 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 10.7 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 717-640 | 52.8 | 3.0 | 0.3 | 0.09 |
| follow_move | early | pin $1-2k | 28-26 | 51.9 | 5.9 | 5.3 | -0.56 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 16.1 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 40-32 | 55.6 | 7.1 | 7.7 | 0.08 |
| rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 18-25 | 41.9 | 3.8 | 44.1 | 0.57 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 18.9 | 13.0 | 0.77 |
| money_level | early | 1-3k bets | 12-3 | 80.0 | 23.3 | 33.0 | 1.05 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.7 | -41.4 | -0.75 |
| money_level | early | <1k bets | 128-91 | 58.4 | 0.9 | -4.8 | -0.17 |
| money_level | early | pin $1-2k | 9-9 | 50.0 | -7.9 | -10.3 | -0.06 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 15-10 | 60.0 | 12.5 | 12.9 | 0.78 |
| sharp_gap | early | 1-3k bets | 8-7 | 53.3 | 4.9 | -4.6 | -0.19 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.5 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 102-94 | 52.0 | 3.4 | 11.3 | 0.16 |
| sharp_gap | early | pin $1-2k | 5-13 | 27.8 | -25.8 | -51.7 | -0.02 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.3 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 11-10 | 52.4 | 7.3 | 1.3 | 0.33 |
| money_moving | early | 1-3k bets | 7-4 | 63.6 | 9.6 | 5.4 | 0.55 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.6 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 83-66 | 55.7 | 7.1 | 21.5 | 0.44 |
| money_moving | early | pin $1-2k | 4-7 | 36.4 | -13.9 | -28.3 | 0.42 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.3 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.0 | 40.2 | 0.63 |
| pin_value | early | 1-3k bets | 2-3 | 40.0 | -10.0 | -25.7 | -0.4 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 36-42 | 46.2 | -3.7 | -12.9 | 0.13 |
| pin_value | early | pin $1-2k | 10-19 | 34.5 | -15.3 | -35.6 | 0.33 |
| pin_value | early | pin limit <$1k | 29-28 | 50.9 | 1.0 | -3.7 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 3-3 | 50.0 | 3.9 | -14.0 | 0.8 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 368-344 | 51.7 | -0.8 | -6.7 | 0.45 |
| consensus_gap | early | pin $1-2k | 18-12 | 60.0 | 5.8 | 9.5 | 0.17 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 19-15 | 55.9 | 1.8 | -3.7 | 0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -23.6 | -50.0 | -0.25 |
| money_level+money_moving | early | 1-3k bets | 7-2 | 77.8 | 20.6 | 28.9 | 0.76 |
| money_level+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 19.2 | 30.1 | 0.61 |
| money_moving+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 9.6 | 7.2 | 0.38 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.4 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 2-1 | 66.7 | 17.6 | 23.9 | 0.0 |
| follow_move+sharp_gap | early | 1-3k bets | 6-2 | 75.0 | 23.5 | 31.1 | 0.5 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.7 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -30.2 | -53.8 | 0.68 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 0.0 | -7.1 | 0.25 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 1-2 | 33.3 | -8.9 | -38.4 | -0.23 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 24.5 | 23.9 | -0.9 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 32.6 | 41.8 | 1.31 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 44.1 | 72.0 | 1.83 |
| consensus_gap+money_level | early | 1-3k bets | 3-0 | 100.0 | 44.1 | 72.0 | 1.83 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.8 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 2-0 | 100.0 | 51.4 | 85.9 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 4-0 | 100.0 | 40.4 | 45.7 | 1.02 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.5 | -38.4 | 0.9 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.9 | 0.33 |
| money_moving+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.5 | -38.4 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -7.7 | 0.5 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -70.6 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -70.6 | -100.0 | 1.7 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -4.5 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 41.1 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.7 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -15.7 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.6 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.9 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 11.7 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.4 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 41.1 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -29.4 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 53-28 | 65.4 | 7.3 | -0.4 | 0.35 |
| follow_move+sharp_gap | early | <1k bets | 46-40 | 53.5 | 6.1 | 23.7 | 0.57 |
| money_level+sharp_gap | early | <1k bets | 71-51 | 58.2 | 3.7 | 0.3 | -0.03 |
| follow_move+money_moving | early | <1k bets | 39-33 | 54.2 | 6.1 | 28.6 | 0.73 |
| money_level+money_moving | early | <1k bets | 45-27 | 62.5 | 8.5 | 10.3 | 0.44 |
| consensus_gap+money_level | early | <1k bets | 38-24 | 61.3 | -2.3 | -7.5 | -0.25 |
| follow_move+rlm_quiet | early | <1k bets | 38-53 | 41.8 | 3.5 | 18.4 | 0.56 |
| follow_move+rlm_ratio | early | <1k bets | 18-25 | 41.9 | 3.8 | 44.1 | 0.57 |
| rlm_quiet+rlm_ratio | early | <1k bets | 13-16 | 44.8 | 8.3 | 77.3 | 0.19 |
| rlm_quiet+sharp_gap | early | <1k bets | 15-20 | 42.9 | 4.6 | 57.9 | 0.42 |
| rlm_ratio+sharp_gap | early | <1k bets | 18-25 | 41.9 | 3.8 | 44.1 | 0.57 |
| consensus_gap+follow_move | early | <1k bets | 61-40 | 60.4 | 4.5 | 11.1 | 1.1 |
| money_moving+rlm_quiet | early | <1k bets | 15-18 | 45.5 | 5.4 | 60.0 | 0.7 |
| money_moving+rlm_ratio | early | <1k bets | 12-12 | 50.0 | 13.6 | 95.2 | 1.63 |
| money_moving+sharp_gap | early | <1k bets | 54-43 | 55.7 | 9.5 | 37.0 | 0.56 |
| consensus_gap+money_moving | early | <1k bets | 16-8 | 66.7 | 12.4 | 44.7 | 1.01 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.2 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 5-9 | 35.7 | -5.7 | -24.5 | 1.36 |
| follow_move+pin_move | early | <1k bets | 7-13 | 35.0 | -12.8 | -24.6 | 0.5 |
| follow_move+money_delta | early | <1k bets | 3-3 | 50.0 | 13.7 | 42.6 | 2.47 |
| money_delta+money_level | early | <1k bets | 2-3 | 40.0 | 2.4 | 62.2 | 1.56 |
| money_delta+money_moving | early | <1k bets | 5-6 | 45.5 | 10.4 | 51.5 | 2.67 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 13.7 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 5-6 | 45.5 | 10.4 | 51.5 | 2.67 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.3 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 15-14 | 51.7 | 3.3 | -3.1 | 0.09 |
| money_level+pin_move | early | <1k bets | 2-5 | 28.6 | -18.1 | -45.0 | 0.29 |
| money_level+pin_value | early | <1k bets | 4-3 | 57.1 | 4.2 | 9.1 | 0.96 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.8 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 12.8 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.3 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.7 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 0-6 | 0.0 | -39.7 | -100.0 | 0.58 |
| money_delta+rlm_quiet | early | <1k bets | 2-2 | 50.0 | 20.6 | 66.3 | 2.95 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.3 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -29.4 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -29.4 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -26.9 | -59.1 | 0.33 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 6.2 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -15.1 | -25.8 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.2 | -53.8 | 0.68 |
| money_level+sharp_gap | early | pin $1-2k | 5-9 | 35.7 | -21.6 | -37.9 | -0.06 |
| money_moving+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.8 | -53.8 | 0.93 |
| money_moving+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -27.9 | -50.2 | 0.57 |
| pin_value+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -37.2 | -69.2 | 0.62 |
| consensus_gap+pin_value | early | pin $1-2k | 6-3 | 66.7 | 18.8 | 23.2 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 3-3 | 50.0 | -9.4 | -9.2 | -0.48 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -36.3 | -69.2 | -0.47 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -70.6 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -70.6 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.7 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.4 | -33.3 | 0.09 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.4 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 23.5 | 47.4 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 22.3 | 38.8 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-1 | 66.7 | 17.6 | 32.9 | -0.77 |
| follow_move+money_moving | early | pin $1-2k | 1-2 | 33.3 | -15.7 | -38.4 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -13.6 | -24.2 | 0.34 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-1 | 75.0 | 16.1 | 33.7 | 0.23 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.7 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.8 | -73.6 | 0.31 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.7 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.5 | -38.4 | 0.9 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.6 | -100.0 | 1.7 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -8.9 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 23.5 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 23.5 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.3 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.4 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 41.1 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.7 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 41.1 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.8 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 29.4 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 5-8 | 38.5 | -10.0 | -26.2 | 0.77 |
| follow_move+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 14.3 | 22.8 | -0.64 |
| consensus_gap+money_level | early | pin limit <$1k | 5-0 | 100.0 | 45.9 | 76.6 | 0.24 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.7 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 11-11 | 50.0 | 1.3 | -5.7 | 0.11 |
| follow_move+money_moving | early | pin limit <$1k | 9-5 | 64.3 | 17.2 | 20.4 | 0.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.0 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 7-6 | 53.8 | 10.2 | 5.2 | 0.72 |
| money_level+pin_move | early | pin limit <$1k | 1-5 | 16.7 | -29.9 | -68.2 | 0.5 |
| money_level+pin_value | early | pin limit <$1k | 6-2 | 75.0 | 25.0 | 42.2 | 0.5 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 21.8 | 29.9 | 0.37 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.2 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 3-1 | 75.0 | 19.8 | 25.3 | 0.05 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 44.8 | 75.1 | 1.05 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 9-6 | 60.0 | 14.1 | 12.1 | 0.91 |
| follow_move+rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 18.9 | 13.0 | 0.77 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 9-3 | 75.0 | 28.4 | 40.2 | 0.88 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-3 | 57.1 | 18.9 | 13.0 | 0.77 |
| money_level+sharp_gap | early | pin limit <$1k | 10-7 | 58.8 | 13.7 | 13.9 | 0.79 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.0 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 15.5 | 3.2 | 0.35 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-2 | 60.0 | 10.0 | 13.0 | 0.6 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 18.9 | 13.0 | 0.77 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-4 | 0.0 | -44.8 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-2 | 33.3 | -16.7 | -34.9 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 0.0 |
