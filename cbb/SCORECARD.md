# CBB scorecard

Generated 2026-12-05 18:26 UTC. 1308 graded games (52 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 624 on or after it (forward).**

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
sample ran **46.7% favourites** (n=1307) and **50.7% overs** (n=1308) and **70.9% moneyline favourites** (n=1165).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=624 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 32-41 | 43.8 | 38.0 | 5.8 | +20.36 | 27.9 | 0.98 | 50.7 | no edge shown yet |
| pin_move | both | 9-20 | 31.0 | 51.2 | -20.1 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 563-527 | 51.7 | 49.3 | 2.3 | -11.34 | -1.0 | 0.11 | 39.3 | no edge shown yet |
| rlm_ratio | both | 14-17 | 45.2 | 40.6 | 4.6 | +20.23 | 65.3 | 0.52 | 54.8 | no edge shown yet |
| money_level | both | 94-72 | 56.6 | 58.1 | -1.5 | -16.17 | -9.7 | -0.51 | 33.1 | no edge shown yet |
| sharp_gap | both | 76-71 | 51.7 | 50.3 | 1.4 | +12.7 | 8.6 | 0.12 | 43.5 | no edge shown yet |
| money_moving | both | 65-50 | 56.5 | 48.9 | 7.7 | +24.31 | 21.1 | 0.46 | 47.8 | no edge shown yet |
| pin_value | both | 26-26 | 50.0 | 50.2 | -0.2 | -2.89 | -5.6 | 0.09 | 38.5 | no edge shown yet |
| consensus_gap | both | 277-264 | 51.2 | 52.1 | -0.9 | -38.79 | -7.2 | 0.49 | 47.9 | no edge shown yet |
| follow_move+money_level | both | 36-20 | 64.3 | 58.0 | 6.3 | -1.62 | -2.9 | -0.06 | 33.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 34-28 | 54.8 | 48.1 | 6.7 | +21.87 | 35.3 | 0.52 | 45.2 | no edge shown yet |
| money_level+sharp_gap | both | 52-41 | 55.9 | 56.2 | -0.3 | -7.44 | -8.0 | -0.34 | 36.6 | no edge shown yet |
| follow_move+money_moving | both | 29-22 | 56.9 | 47.2 | 9.6 | +24.25 | 47.6 | 0.61 | 45.1 | no edge shown yet |
| money_level+money_moving | both | 34-19 | 64.2 | 55.6 | 8.6 | +3.96 | 7.5 | 0.18 | 41.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 29-20 | 59.2 | 61.6 | -2.4 | -5.02 | -10.2 | -0.68 | 28.6 | no edge shown yet |
| follow_move+rlm_quiet | both | 32-41 | 43.8 | 38.0 | 5.8 | +20.36 | 27.9 | 0.98 | 50.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 14-17 | 45.2 | 40.6 | 4.6 | +20.23 | 65.3 | 0.52 | 54.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-11 | 52.2 | 39.0 | 13.2 | +24.11 | 104.8 | 0.6 | 52.2 | keep collecting (23/30) |
| rlm_quiet+sharp_gap | both | 13-14 | 48.1 | 39.7 | 8.4 | +22.01 | 81.5 | 0.9 | 51.9 | keep collecting (27/30) |
| rlm_ratio+sharp_gap | both | 14-17 | 45.2 | 40.6 | 4.6 | +20.23 | 65.3 | 0.52 | 54.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 39-29 | 57.4 | 54.6 | 2.7 | +5.52 | 8.1 | 1.4 | 60.3 | no edge shown yet |
| money_moving+rlm_quiet | both | 13-13 | 50.0 | 38.8 | 11.2 | +22.94 | 88.2 | 0.98 | 50.0 | keep collecting (26/30) |
| money_moving+rlm_ratio | both | 11-7 | 61.1 | 39.5 | 21.6 | +26.27 | 145.9 | 1.46 | 66.7 | keep collecting (18/30) |
| money_moving+sharp_gap | both | 42-32 | 56.8 | 47.6 | 9.1 | +26.39 | 35.7 | 0.56 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | both | 13-7 | 65.0 | 52.5 | 12.5 | +9.95 | 49.7 | 1.27 | 60.0 | keep collecting (20/30) |
| consensus_gap+sharp_gap | both | 19-19 | 50.0 | 55.0 | -5.0 | +0.85 | 2.2 | -0.29 | 36.8 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 45.3 | -20.3 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.5 | -14.2 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 38.2 | 21.8 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.9 | -14.9 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 38.2 | 21.8 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 6-7 | 46.2 | 50.1 | -4.0 | -1.5 | -11.6 | -0.69 | 23.1 | keep collecting (13/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 55.7 | -5.7 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 11-3 | 78.6 | 49.6 | 29.0 | +6.74 | 48.1 | -0.07 | 35.7 | keep collecting (14/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 47.4 | -14.0 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.6 | 3.5 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 50.4 | -23.8 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.2 | 13.4 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.4 | -21.1 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.9 | 60.1 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.0 | -45.0 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 31.6 | 35.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 2-1 | 66.7 | 31.6 | 35.1 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 19-28 | 40.4 | 32.3 | 8.1 | +21.45 | 45.6 | 1.12 | 46.8 | DROP: below break-even |
| rlm_quiet | total | 13-13 | 50.0 | 48.2 | 1.8 | -1.09 | -4.2 | 0.73 | 57.7 | keep collecting (26/30) |
| pin_move | moneyline | 1-4 | 20.0 | 61.1 | -41.1 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 47.8 | -35.3 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.8 | -6.0 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 31.6 | 1.8 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 48.2 | 18.4 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 211-179 | 54.1 | 47.7 | 6.4 | +12.43 | 3.2 | -0.02 | 39.7 | no edge shown yet |
| follow_move | spread | 152-144 | 51.4 | 50.9 | 0.5 | -2.59 | -0.9 | 0.04 | 31.4 | no edge shown yet |
| follow_move | total | 200-204 | 49.5 | 49.8 | -0.3 | -21.19 | -5.2 | 0.28 | 44.6 | no edge shown yet |
| rlm_ratio | moneyline | 8-11 | 42.1 | 35.4 | 6.7 | +20.78 | 109.4 | 0.11 | 42.1 | keep collecting (19/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 48.2 | 6.3 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 52-37 | 58.4 | 63.9 | -5.5 | -19.31 | -21.7 | -0.69 | 32.6 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 41-34 | 54.7 | 51.4 | 3.2 | +3.19 | 4.3 | -0.37 | 33.3 | no edge shown yet |
| sharp_gap | moneyline | 37-40 | 48.1 | 50.2 | -2.2 | +8.32 | 10.8 | -0.14 | 45.5 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 54.5 | -54.5 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 39-29 | 57.4 | 50.2 | 7.2 | +6.38 | 9.4 | 0.34 | 39.7 | no edge shown yet |
| money_moving | moneyline | 30-27 | 52.6 | 47.7 | 4.9 | +15.4 | 27.0 | 0.63 | 54.4 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 54.5 | -54.5 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 35-21 | 62.5 | 49.8 | 12.7 | +10.9 | 19.5 | 0.2 | 39.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-2 | 0.0 | 68.4 | -68.4 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 12-14 | 46.2 | 48.6 | -2.5 | -3.59 | -13.8 | 0.15 | 30.8 | keep collecting (26/30) |
| pin_value | total | 14-10 | 58.3 | 50.4 | 7.9 | +2.7 | 11.3 | -0.12 | 41.7 | keep collecting (24/30) |
| consensus_gap | moneyline | 129-133 | 49.2 | 54.9 | -5.7 | -39.04 | -14.9 | 0.49 | 49.2 | no edge shown yet |
| consensus_gap | spread | 58-50 | 53.7 | 48.5 | 5.2 | +0.23 | 0.2 | 0.31 | 42.6 | no edge shown yet |
| consensus_gap | total | 90-81 | 52.6 | 50.1 | 2.6 | +0.02 | 0.0 | 0.6 | 49.1 | no edge shown yet |
| consensus_gap+money_level | moneyline | 23-15 | 60.5 | 64.6 | -4.0 | -5.39 | -14.2 | -0.79 | 31.6 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 19-28 | 40.4 | 32.3 | 8.1 | +21.45 | 45.6 | 1.12 | 46.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-11 | 42.1 | 35.4 | 6.7 | +20.78 | 109.4 | 0.11 | 42.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-14 | 53.3 | 46.3 | 7.0 | +19.5 | 65.0 | 0.22 | 36.7 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-8 | 46.7 | 34.0 | 12.6 | +22.56 | 150.4 | 0.59 | 46.7 | keep collecting (15/30) |
| rlm_quiet+sharp_gap | moneyline | 7-9 | 43.8 | 33.9 | 9.9 | +21.56 | 134.8 | 0.89 | 50.0 | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 8-11 | 42.1 | 35.4 | 6.7 | +20.78 | 109.4 | 0.11 | 42.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 24-14 | 63.2 | 58.7 | 4.4 | +7.0 | 18.4 | 1.25 | 52.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-5 | 61.5 | 54.3 | 7.3 | +7.4 | 56.9 | 1.65 | 61.5 | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 14-12 | 53.8 | 57.1 | -3.2 | +3.38 | 13.0 | -0.46 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | moneyline | 15-9 | 62.5 | 60.8 | 1.7 | -3.27 | -13.6 | 0.44 | 45.8 | keep collecting (24/30) |
| money_level+sharp_gap | moneyline | 26-22 | 54.2 | 60.8 | -6.6 | -11.96 | -24.9 | -0.72 | 35.4 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 17-19 | 47.2 | 44.9 | 2.3 | +16.67 | 46.3 | 0.77 | 61.1 | no edge shown yet |
| follow_move+money_level | moneyline | 21-8 | 72.4 | 64.6 | 7.8 | -3.29 | -11.3 | -0.49 | 20.7 | keep collecting (29/30) |
| follow_move+money_moving | moneyline | 16-11 | 59.3 | 45.2 | 14.0 | +23.39 | 86.6 | 0.49 | 40.7 | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 8-9 | 47.1 | 33.7 | 13.3 | +22.35 | 131.5 | 1.26 | 52.9 | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 7-5 | 58.3 | 34.6 | 23.7 | +24.63 | 205.2 | 1.27 | 58.3 | keep collecting (12/30) |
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
| follow_move+money_moving | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 54.5 | -54.5 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 47.3 | -47.3 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-1 | 83.3 | 48.5 | 34.8 | +3.24 | 54.0 | -0.17 | 16.7 | keep collecting (6/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 48.5 | -15.2 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 1-2 | 33.3 | 51.5 | -18.2 | -1.09 | -36.4 | 2.33 | 100.0 | keep collecting (3/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 45.5 | 54.5 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 54.5 | -54.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 14-11 | 56.0 | 50.9 | 5.1 | +1.73 | 6.9 | 0.28 | 48.0 | keep collecting (25/30) |
| follow_move+sharp_gap | total | 18-13 | 58.1 | 49.7 | 8.3 | +3.37 | 10.9 | 0.68 | 51.6 | no edge shown yet |
| money_level+sharp_gap | total | 26-18 | 59.1 | 51.2 | 7.9 | +5.52 | 12.5 | -0.05 | 36.4 | no edge shown yet |
| follow_move+money_moving | total | 13-10 | 56.5 | 49.3 | 7.2 | +1.86 | 8.1 | 0.57 | 47.8 | keep collecting (23/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 51.1 | 16.7 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 13-13 | 50.0 | 48.2 | 1.8 | -1.09 | -4.2 | 0.73 | 57.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 48.2 | 6.3 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 48.2 | 14.3 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 48.2 | 6.3 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 48.2 | 6.3 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 5-4 | 55.6 | 48.2 | 7.3 | +0.59 | 6.5 | 0.44 | 44.4 | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 48.2 | 31.8 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 3-5 | 37.5 | 49.1 | -11.6 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 14-13 | 51.9 | 49.2 | 2.7 | -0.39 | -1.4 | 1.52 | 66.7 | keep collecting (27/30) |
| consensus_gap+money_level | total | 6-5 | 54.5 | 51.4 | 3.1 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-7 | 41.7 | 50.6 | -8.9 | -2.53 | -21.1 | 0.08 | 33.3 | keep collecting (12/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 48.2 | 1.8 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 48.2 | 1.8 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 48.2 | 18.4 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 48.2 | 1.8 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 48.2 | 18.4 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 1-2 | 33.3 | 48.2 | -14.9 | -1.09 | -36.4 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_value | total | 5-4 | 55.6 | 50.2 | 5.4 | +0.59 | 6.5 | -0.78 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 6-2 | 75.0 | 50.4 | 24.6 | +3.5 | 43.7 | 0.0 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 51.8 | -26.8 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 51.2 | 15.5 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.2 | -5.8 | -1.28 | -14.2 | 0.78 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.2 | 22.2 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 4-0 | 100.0 | 49.1 | 50.9 | +3.64 | 91.0 | 0.5 | 75.0 | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.9 | -0.9 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 48.2 | 1.8 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 273-385 | 41.5 | 42.4 | -0.9 | -51.22 | -7.8 |  |  | DROP: below break-even |
| pin_move | both | 505-495 | 50.5 | 49.3 | 1.2 | +0.61 | 0.1 |  |  | no edge shown yet |
| money_delta | both | 250-323 | 43.6 | 43.3 | 0.4 | -37.56 | -6.6 |  |  | DROP: below break-even |
| pin_rlm | both | 132-167 | 44.1 | 41.3 | 2.8 | -3.07 | -1.0 |  |  | DROP: below break-even |
| follow_move | both | 750-784 | 48.9 | 49.3 | -0.4 | -95.89 | -6.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 191-257 | 42.6 | 41.9 | 0.7 | -27.3 | -6.1 |  |  | DROP: below break-even |
| money_level | both | 971-752 | 56.4 | 55.0 | 1.3 | -70.54 | -4.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 778-862 | 47.4 | 47.7 | -0.3 | -114.61 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 790-853 | 48.1 | 47.9 | 0.2 | -98.41 | -6.0 |  |  | DROP: below break-even |
| pin_value | both | 335-324 | 50.8 | 49.6 | 1.2 | -7.23 | -1.1 |  |  | no edge shown yet |
| consensus_gap | both | 285-242 | 54.1 | 53.6 | 0.5 | -29.63 | -5.6 |  |  | no edge shown yet |
| follow_move+pin_move | both | 368-381 | 49.1 | 49.1 | 0.1 | -20.55 | -2.7 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 191-259 | 42.4 | 41.9 | 0.5 | -28.64 | -6.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 191-258 | 42.5 | 41.9 | 0.7 | -27.64 | -6.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 767-840 | 47.7 | 47.7 | 0.0 | -98.68 | -6.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 196-118 | 62.4 | 59.6 | 2.8 | -3.37 | -1.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 273-385 | 41.5 | 42.4 | -0.9 | -51.22 | -7.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 145-178 | 44.9 | 43.3 | 1.6 | +1.42 | 0.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 95-68 | 58.3 | 53.9 | 4.4 | +2.46 | 1.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 364-286 | 56.0 | 55.4 | 0.6 | -30.86 | -4.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 504-437 | 53.6 | 52.2 | 1.3 | -35.72 | -3.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 493-438 | 53.0 | 52.2 | 0.8 | -43.37 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 107-114 | 48.4 | 50.5 | -2.1 | -20.68 | -9.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 78-57 | 57.8 | 52.2 | 5.6 | +14.06 | 10.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 91-85 | 51.7 | 48.9 | 2.8 | +4.23 | 2.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 107-118 | 47.6 | 50.2 | -2.7 | -24.54 | -10.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 401-447 | 47.3 | 47.4 | -0.1 | -50.71 | -6.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 122-102 | 54.5 | 50.4 | 4.0 | +16.4 | 7.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 398-450 | 46.9 | 47.3 | -0.4 | -53.41 | -6.3 |  |  | DROP: below break-even |
| money_level+pin_move | both | 235-203 | 53.7 | 53.5 | 0.1 | -15.08 | -3.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 166-158 | 51.2 | 50.6 | 0.6 | -14.04 | -4.3 |  |  | no edge shown yet |
| money_moving+pin_move | both | 268-278 | 49.1 | 47.5 | 1.6 | -1.21 | -0.2 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 151-154 | 49.5 | 49.1 | 0.4 | -11.32 | -3.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 153-143 | 51.7 | 50.3 | 1.4 | -7.19 | -2.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 263-285 | 48.0 | 47.3 | 0.7 | -11.33 | -2.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 150-159 | 48.5 | 49.2 | -0.7 | -17.23 | -5.6 |  |  | no edge shown yet |
| follow_move+money_delta | both | 134-192 | 41.1 | 43.3 | -2.2 | -46.14 | -14.2 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 88-115 | 43.3 | 43.9 | -0.5 | -20.38 | -10.0 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 81-136 | 37.3 | 41.0 | -3.7 | -40.17 | -18.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 191-257 | 42.6 | 41.9 | 0.7 | -27.3 | -6.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 154-220 | 41.2 | 41.3 | -0.2 | -25.92 | -6.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 189-250 | 43.1 | 42.0 | 1.1 | -22.93 | -5.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 124-191 | 39.4 | 40.2 | -0.9 | -25.18 | -8.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 154-222 | 41.0 | 41.4 | -0.4 | -27.83 | -7.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 191-257 | 42.6 | 41.9 | 0.7 | -27.3 | -6.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 60-59 | 50.4 | 46.3 | 4.1 | +0.73 | 0.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-30 | 41.2 | 41.6 | -0.4 | -9.13 | -17.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 19-18 | 51.4 | 41.4 | 10.0 | +1.23 | 3.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 91-140 | 39.4 | 40.9 | -1.5 | -34.5 | -14.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 15-18 | 45.5 | 42.2 | 3.3 | -2.13 | -6.5 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 27-32 | 45.8 | 46.0 | -0.2 | -6.33 | -10.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 132-160 | 45.2 | 41.4 | 3.8 | +3.93 | 1.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 132-167 | 44.1 | 41.3 | 2.8 | -3.07 | -1.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 49-53 | 48.0 | 46.4 | 1.7 | -6.63 | -6.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 26-27 | 49.1 | 40.9 | 8.1 | +7.38 | 13.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 111-137 | 44.8 | 41.4 | 3.3 | +1.13 | 0.5 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 66-97 | 40.5 | 40.5 | -0.0 | -21.51 | -13.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 127-137 | 48.1 | 42.5 | 5.6 | +20.43 | 7.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 112-127 | 46.9 | 42.6 | 4.3 | +10.03 | 4.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 74-106 | 41.1 | 39.9 | 1.2 | -3.38 | -1.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 111-137 | 44.8 | 41.4 | 3.3 | +1.13 | 0.5 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 51-39 | 56.7 | 47.5 | 9.2 | +16.38 | 18.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 38-39 | 49.4 | 48.7 | 0.7 | +5.58 | 7.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 30-22 | 57.7 | 48.4 | 9.2 | +5.4 | 10.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 34-26 | 56.7 | 47.7 | 9.0 | +5.08 | 8.5 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 83-186 | 30.9 | 32.1 | -1.3 | -28.28 | -10.5 |  |  | DROP: below break-even |
| rlm_quiet | spread | 58-54 | 51.8 | 52.3 | -0.5 | -0.03 | -0.0 |  |  | no edge shown yet |
| rlm_quiet | total | 132-145 | 47.7 | 48.4 | -0.7 | -22.91 | -8.3 |  |  | DROP: below break-even |
| pin_move | moneyline | 137-134 | 50.6 | 46.5 | 4.0 | +26.3 | 9.7 |  |  | no edge shown yet |
| pin_move | spread | 184-174 | 51.4 | 51.0 | 0.4 | -6.58 | -1.8 |  |  | no edge shown yet |
| pin_move | total | 184-187 | 49.6 | 49.7 | -0.1 | -19.11 | -5.1 |  |  | no edge shown yet |
| money_delta | moneyline | 69-147 | 31.9 | 33.1 | -1.2 | -27.12 | -12.6 |  |  | DROP: below break-even |
| money_delta | spread | 65-76 | 46.1 | 50.8 | -4.7 | -16.89 | -12.0 |  |  | no edge shown yet |
| money_delta | total | 116-100 | 53.7 | 48.5 | 5.2 | +6.45 | 3.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 43-97 | 30.7 | 32.6 | -1.9 | -14.56 | -10.4 |  |  | DROP: below break-even |
| pin_rlm | spread | 21-13 | 61.8 | 50.8 | 11.0 | +6.02 | 17.7 |  |  | no edge shown yet |
| pin_rlm | total | 68-57 | 54.4 | 48.5 | 5.9 | +5.48 | 4.4 |  |  | no edge shown yet |
| follow_move | moneyline | 252-286 | 46.8 | 47.7 | -0.8 | -53.77 | -10.0 |  |  | DROP: below break-even |
| follow_move | spread | 223-219 | 50.5 | 51.0 | -0.6 | -14.69 | -3.3 |  |  | no edge shown yet |
| follow_move | total | 275-279 | 49.6 | 49.5 | 0.1 | -27.43 | -5.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 56-135 | 29.3 | 32.3 | -3.0 | -28.87 | -15.1 |  |  | DROP: below break-even |
| rlm_ratio | spread | 27-24 | 52.9 | 50.8 | 2.1 | +0.38 | 0.7 |  |  | no edge shown yet |
| rlm_ratio | total | 108-98 | 52.4 | 48.6 | 3.8 | +1.2 | 0.6 |  |  | no edge shown yet |
| money_level | moneyline | 386-193 | 66.7 | 64.6 | 2.1 | -37.54 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 275-248 | 52.6 | 49.0 | 3.6 | -0.84 | -0.2 |  |  | no edge shown yet |
| money_level | total | 310-311 | 49.9 | 51.2 | -1.3 | -32.15 | -5.2 |  |  | no edge shown yet |
| sharp_gap | moneyline | 221-314 | 41.3 | 43.8 | -2.5 | -70.9 | -13.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 258-259 | 49.9 | 49.4 | 0.5 | -26.9 | -5.2 |  |  | no edge shown yet |
| sharp_gap | total | 299-289 | 50.9 | 49.8 | 1.0 | -16.81 | -2.9 |  |  | no edge shown yet |
| money_moving | moneyline | 228-304 | 42.9 | 44.2 | -1.3 | -58.18 | -10.9 |  |  | DROP: below break-even |
| money_moving | spread | 258-259 | 49.9 | 49.4 | 0.5 | -26.9 | -5.2 |  |  | no edge shown yet |
| money_moving | total | 304-290 | 51.2 | 49.8 | 1.4 | -13.33 | -2.2 |  |  | no edge shown yet |
| pin_value | moneyline | 15-30 | 33.3 | 41.4 | -8.1 | +3.99 | 8.9 |  |  | DROP: below break-even |
| pin_value | spread | 147-140 | 51.2 | 50.0 | 1.2 | -12.66 | -4.4 |  |  | no edge shown yet |
| pin_value | total | 173-154 | 52.9 | 50.3 | 2.6 | +1.44 | 0.4 |  |  | no edge shown yet |
| consensus_gap | moneyline | 149-130 | 53.4 | 56.8 | -3.4 | -37.09 | -13.3 |  |  | no edge shown yet |
| consensus_gap | spread | 58-51 | 53.2 | 49.3 | 3.9 | -1.06 | -1.0 |  |  | no edge shown yet |
| consensus_gap | total | 78-61 | 56.1 | 50.5 | 5.6 | +8.52 | 6.1 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 122-59 | 67.4 | 66.4 | 1.0 | -8.97 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 108-115 | 48.4 | 46.1 | 2.3 | +7.6 | 3.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 83-186 | 30.9 | 32.1 | -1.3 | -28.28 | -10.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 47-73 | 39.2 | 32.2 | 7.0 | +15.65 | 13.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 47-42 | 52.8 | 56.8 | -4.0 | -13.95 | -15.7 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 147-84 | 63.6 | 64.1 | -0.5 | -25.64 | -11.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 214-298 | 41.8 | 43.7 | -1.9 | -57.3 | -11.2 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 115-171 | 40.2 | 42.5 | -2.3 | -35.48 | -12.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 111-173 | 39.1 | 42.2 | -3.1 | -38.08 | -13.4 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 142-95 | 59.9 | 59.4 | 0.5 | -19.23 | -8.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 136-98 | 58.1 | 59.1 | -1.0 | -24.45 | -10.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 56-135 | 29.3 | 32.3 | -3.0 | -28.87 | -15.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 48-118 | 28.9 | 31.8 | -2.9 | -21.56 | -13.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 55-131 | 29.6 | 32.4 | -2.8 | -26.59 | -14.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 43-112 | 27.7 | 31.6 | -3.8 | -20.84 | -13.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 48-118 | 28.9 | 31.8 | -2.9 | -21.42 | -12.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 56-135 | 29.3 | 32.3 | -3.0 | -28.87 | -15.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 45-61 | 42.5 | 51.4 | -8.9 | -22.35 | -21.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 5-20 | 20.0 | 33.0 | -13.0 | -13.52 | -54.1 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | moneyline | 4-13 | 23.5 | 31.6 | -8.0 | -7.12 | -41.9 |  |  | keep collecting (17/30) |
| consensus_gap+sharp_gap | moneyline | 45-64 | 41.3 | 50.8 | -9.6 | -25.21 | -23.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-11 | 31.2 | 33.9 | -2.6 | -4.02 | -25.1 |  |  | keep collecting (16/30) |
| money_level+pin_rlm | moneyline | 7-12 | 36.8 | 39.3 | -2.5 | -4.61 | -24.3 |  |  | keep collecting (19/30) |
| money_moving+pin_rlm | moneyline | 43-92 | 31.9 | 32.7 | -0.8 | -9.56 | -7.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 43-97 | 30.7 | 32.6 | -1.9 | -14.56 | -10.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-13 | 35.0 | 40.8 | -5.8 | +2.47 | 12.3 |  |  | keep collecting (20/30) |
| money_level+rlm_ratio | moneyline | 9-18 | 33.3 | 37.0 | -3.7 | -7.86 | -29.1 |  |  | keep collecting (27/30) |
| consensus_gap+pin_move | moneyline | 35-19 | 64.8 | 54.8 | 10.0 | +14.19 | 26.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 66-41 | 61.7 | 62.9 | -1.2 | -5.32 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 9-19 | 32.1 | 32.9 | -0.7 | +0.23 | 0.8 |  |  | keep collecting (28/30) |
| follow_move+money_delta | moneyline | 38-92 | 29.2 | 33.8 | -4.6 | -34.19 | -26.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 36-76 | 32.1 | 32.5 | -0.4 | -6.75 | -6.0 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 64-137 | 31.8 | 32.8 | -1.0 | -22.61 | -11.2 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 23-47 | 32.9 | 33.1 | -0.3 | -11.74 | -16.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 23-63 | 26.7 | 32.8 | -6.1 | -27.0 | -31.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 28-76 | 26.9 | 31.9 | -5.0 | -29.18 | -28.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 30-85 | 26.1 | 32.8 | -6.8 | -35.51 | -30.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 64-137 | 31.8 | 32.8 | -1.0 | -22.61 | -11.2 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 60-79 | 43.2 | 40.6 | 2.6 | +9.38 | 6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 38-67 | 36.2 | 32.6 | 3.6 | +8.94 | 8.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 32-61 | 34.4 | 32.8 | 1.7 | +2.82 | 3.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 58-84 | 40.8 | 40.1 | 0.7 | +3.99 | 2.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 28-64 | 30.4 | 31.6 | -1.1 | -3.68 | -4.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 36-76 | 32.1 | 32.5 | -0.4 | -6.75 | -6.0 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +9.32 | 116.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | moneyline | 2-2 | 50.0 | 31.6 | 18.4 | +9.98 | 249.5 |  |  | keep collecting (4/30) |
| money_delta+money_level | moneyline | 16-16 | 50.0 | 38.5 | 11.5 | +3.83 | 12.0 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 6-8 | 42.9 | 57.9 | -15.0 | -4.36 | -31.2 |  |  | keep collecting (14/30) |
| pin_move+pin_value | moneyline | 6-9 | 40.0 | 46.3 | -6.3 | -3.39 | -22.6 |  |  | keep collecting (15/30) |
| money_delta+pin_value | moneyline | 3-8 | 27.3 | 31.6 | -4.3 | +4.28 | 38.9 |  |  | keep collecting (11/30) |
| money_moving+pin_value | moneyline | 5-13 | 27.8 | 37.7 | -9.9 | +0.73 | 4.1 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | moneyline | 5-15 | 25.0 | 40.8 | -15.8 | -1.27 | -6.3 |  |  | keep collecting (20/30) |
| pin_rlm+pin_value | moneyline | 1-5 | 16.7 | 31.6 | -14.9 | -3.62 | -60.3 |  |  | keep collecting (6/30) |
| pin_value+rlm_ratio | moneyline | 1-1 | 50.0 | 31.6 | 18.4 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| follow_move+pin_move | spread | 122-121 | 50.2 | 51.2 | -1.0 | -9.35 | -3.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 258-259 | 49.9 | 49.4 | 0.5 | -26.9 | -5.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 58-54 | 51.8 | 52.3 | -0.5 | -0.03 | -0.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 202-189 | 51.7 | 48.9 | 2.7 | -7.66 | -2.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 202-189 | 51.7 | 48.9 | 2.7 | -7.66 | -2.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 33-36 | 47.8 | 52.7 | -4.8 | -5.24 | -7.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 41-40 | 50.6 | 49.6 | 1.0 | -4.59 | -5.7 |  |  | no edge shown yet |
| follow_move+money_level | spread | 99-83 | 54.4 | 50.3 | 4.1 | +7.08 | 3.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 105-101 | 51.0 | 50.6 | 0.4 | -5.59 | -2.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 105-101 | 51.0 | 50.6 | 0.4 | -5.59 | -2.7 |  |  | no edge shown yet |
| money_level+pin_move | spread | 88-73 | 54.7 | 50.1 | 4.6 | +6.24 | 3.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 93-87 | 51.7 | 50.3 | 1.4 | -3.44 | -1.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 93-87 | 51.7 | 50.3 | 1.4 | -3.44 | -1.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 23-18 | 56.1 | 49.2 | 6.9 | +2.73 | 6.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 42-49 | 46.2 | 50.2 | -4.1 | -11.06 | -12.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 42-49 | 46.2 | 50.2 | -4.1 | -11.06 | -12.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 26-26 | 50.0 | 48.4 | 1.6 | -3.67 | -7.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 22-25 | 46.8 | 48.9 | -2.1 | -6.08 | -12.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 22-25 | 46.8 | 48.9 | -2.1 | -6.08 | -12.9 |  |  | no edge shown yet |
| money_level+pin_value | spread | 70-66 | 51.5 | 48.9 | 2.5 | -5.74 | -4.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 65-73 | 47.1 | 49.4 | -2.3 | -16.93 | -12.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 65-73 | 47.1 | 49.4 | -2.3 | -16.93 | -12.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 30-35 | 46.2 | 51.9 | -5.7 | -7.58 | -11.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 27-24 | 52.9 | 50.8 | 2.1 | +0.38 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 9-10 | 47.4 | 50.7 | -3.3 | -1.82 | -9.6 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | spread | 27-24 | 52.9 | 50.8 | 2.1 | +0.38 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 27-24 | 52.9 | 50.8 | 2.1 | +0.38 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 49-35 | 58.3 | 51.3 | 7.1 | +7.93 | 9.4 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 70-60 | 53.8 | 51.2 | 2.6 | +0.87 | 0.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 19-20 | 48.7 | 50.8 | -2.1 | -3.51 | -9.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-9 | 65.4 | 50.7 | 14.7 | +5.76 | 22.1 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 4-2 | 66.7 | 54.5 | 12.2 | +1.51 | 25.2 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | spread | 9-9 | 50.0 | 53.5 | -3.5 | -1.07 | -5.9 |  |  | keep collecting (18/30) |
| money_delta+rlm_quiet | spread | 13-19 | 40.6 | 52.5 | -11.9 | -6.9 | -21.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 18-20 | 47.4 | 51.7 | -4.3 | -3.55 | -9.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.5 | 1.8 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 18-20 | 47.4 | 51.7 | -4.3 | -3.55 | -9.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 5-5 | 50.0 | 51.8 | -1.8 | -0.62 | -6.2 |  |  | keep collecting (10/30) |
| money_delta+pin_move | spread | 22-26 | 45.8 | 51.5 | -5.7 | -6.13 | -12.8 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 19-15 | 55.9 | 51.1 | 4.8 | +1.81 | 5.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 21-13 | 61.8 | 50.8 | 11.0 | +6.02 | 17.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 21-13 | 61.8 | 50.8 | 11.0 | +6.02 | 17.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 11-4 | 73.3 | 52.1 | 21.2 | +5.71 | 38.1 |  |  | keep collecting (15/30) |
| pin_rlm+sharp_gap | spread | 21-13 | 61.8 | 50.8 | 11.0 | +6.02 | 17.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 52.7 | 27.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 16-13 | 55.2 | 50.5 | 4.7 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| pin_move+rlm_ratio | spread | 19-12 | 61.3 | 50.1 | 11.1 | +5.18 | 16.7 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 8-2 | 80.0 | 50.9 | 29.1 | +5.03 | 50.3 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | spread | 15-9 | 62.5 | 50.0 | 12.5 | +4.71 | 19.6 |  |  | keep collecting (24/30) |
| money_delta+pin_rlm | spread | 11-7 | 61.1 | 51.5 | 9.6 | +3.05 | 17.0 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 50.5 | 16.2 | +2.48 | 27.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 15-9 | 62.5 | 50.0 | 12.5 | +4.71 | 19.6 |  |  | keep collecting (24/30) |
| money_level+pin_rlm | spread | 9-8 | 52.9 | 49.7 | 3.2 | +0.19 | 1.1 |  |  | keep collecting (17/30) |
| consensus_gap+pin_rlm | spread | 4-3 | 57.1 | 51.9 | 5.2 | +0.47 | 6.7 |  |  | keep collecting (7/30) |
| money_delta+money_moving | total | 85-73 | 53.8 | 48.6 | 5.2 | +5.04 | 3.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 85-72 | 54.1 | 48.6 | 5.5 | +6.04 | 3.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 295-283 | 51.0 | 49.8 | 1.2 | -14.48 | -2.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 132-145 | 47.7 | 48.4 | -0.7 | -22.91 | -8.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 31-17 | 64.6 | 50.1 | 14.5 | +10.65 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | total | 48-33 | 59.3 | 51.6 | 7.6 | +9.27 | 11.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 40-28 | 58.8 | 50.2 | 8.6 | +7.76 | 11.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 24-18 | 57.1 | 50.3 | 6.9 | +3.38 | 8.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 43-32 | 57.3 | 50.4 | 7.0 | +6.35 | 8.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 40-29 | 58.0 | 50.2 | 7.8 | +6.76 | 9.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 118-119 | 49.8 | 50.8 | -1.1 | -12.29 | -5.2 |  |  | no edge shown yet |
| follow_move+money_moving | total | 181-175 | 50.8 | 49.5 | 1.3 | -9.64 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 138-145 | 48.8 | 49.5 | -0.8 | -18.8 | -6.6 |  |  | no edge shown yet |
| follow_move+pin_value | total | 69-63 | 52.3 | 49.9 | 2.4 | -0.85 | -0.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 182-176 | 50.8 | 49.5 | 1.3 | -9.74 | -2.7 |  |  | no edge shown yet |
| money_level+money_moving | total | 160-153 | 51.1 | 51.0 | 0.2 | -8.83 | -2.8 |  |  | no edge shown yet |
| money_level+pin_move | total | 81-89 | 47.6 | 50.9 | -3.3 | -16.0 | -9.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 90-84 | 51.7 | 51.4 | 0.4 | -3.94 | -2.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 155-151 | 50.7 | 51.0 | -0.3 | -11.26 | -3.7 |  |  | no edge shown yet |
| money_moving+pin_move | total | 115-112 | 50.7 | 49.5 | 1.1 | -7.15 | -3.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 81-68 | 54.4 | 50.2 | 4.2 | +4.88 | 3.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 77-74 | 51.0 | 49.9 | 1.1 | -4.66 | -3.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 112-114 | 49.6 | 49.5 | 0.0 | -11.88 | -5.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 80-71 | 53.0 | 50.1 | 2.9 | +0.97 | 0.6 |  |  | no edge shown yet |
| follow_move+money_delta | total | 66-65 | 50.4 | 48.5 | 1.9 | -4.36 | -3.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 43-42 | 50.6 | 48.4 | 2.2 | -2.5 | -2.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 40-41 | 49.4 | 48.2 | 1.1 | -4.09 | -5.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 65-69 | 48.5 | 48.4 | 0.1 | -8.99 | -6.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 108-98 | 52.4 | 48.6 | 3.8 | +1.2 | 0.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 52-45 | 53.6 | 48.5 | 5.2 | +2.84 | 2.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 88-82 | 51.8 | 48.4 | 3.4 | -0.81 | -0.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 107-95 | 53.0 | 48.6 | 4.4 | +3.29 | 1.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 73-72 | 50.3 | 48.4 | 2.0 | -4.57 | -3.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 88-84 | 51.2 | 48.4 | 2.8 | -2.85 | -1.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 108-98 | 52.4 | 48.6 | 3.8 | +1.2 | 0.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 12-3 | 80.0 | 48.7 | 31.3 | +7.78 | 51.9 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_quiet | total | 12-8 | 60.0 | 48.4 | 11.6 | +2.88 | 14.4 |  |  | keep collecting (20/30) |
| consensus_gap+rlm_ratio | total | 11-4 | 73.3 | 48.7 | 24.6 | +5.91 | 39.4 |  |  | keep collecting (15/30) |
| money_delta+pin_value | total | 29-16 | 64.4 | 48.6 | 15.8 | +10.29 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 27-28 | 49.1 | 48.4 | 0.7 | -3.34 | -6.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 21-19 | 52.5 | 48.7 | 3.8 | -0.01 | -0.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 60-52 | 53.6 | 48.5 | 5.1 | +3.17 | 2.8 |  |  | no edge shown yet |
| money_delta+money_level | total | 21-25 | 45.7 | 49.1 | -3.4 | -5.83 | -12.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 32-27 | 54.2 | 48.3 | 5.9 | +2.44 | 4.1 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 11-12 | 47.8 | 48.7 | -0.9 | -1.91 | -8.3 |  |  | keep collecting (23/30) |
| money_level+rlm_ratio | total | 24-22 | 52.2 | 49.2 | 2.9 | -0.26 | -0.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 68-55 | 55.3 | 48.5 | 6.8 | +7.48 | 6.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 68-57 | 54.4 | 48.5 | 5.9 | +5.48 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 61-54 | 53.0 | 48.5 | 4.5 | +2.04 | 1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 60-52 | 53.6 | 48.5 | 5.1 | +3.17 | 2.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 68-57 | 54.4 | 48.5 | 5.9 | +5.48 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 40-39 | 50.6 | 48.4 | 2.2 | -2.17 | -2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-4 | 60.0 | 48.6 | 11.4 | +1.42 | 14.2 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | total | 22-17 | 56.4 | 48.4 | 8.0 | +2.98 | 7.6 |  |  | no edge shown yet |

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
| rlm_quiet | both | 62-77 | 44.6 | 37.0 | 7.6 | +30.94 | 22.3 | 0.6 | 47.5 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.6 | -18.0 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 40.1 | 13.7 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 1037-929 | 52.7 | 50.5 | 2.2 | -55.82 | -2.8 | 0.15 | 40.5 | no edge shown yet |
| rlm_ratio | both | 43-34 | 55.8 | 39.6 | 16.2 | +40.77 | 52.9 | 0.46 | 53.2 | no edge shown yet |
| money_level | both | 263-181 | 59.2 | 58.4 | 0.9 | -27.5 | -6.2 | -0.27 | 36.9 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 219-191 | 53.4 | 49.1 | 4.3 | +31.79 | 7.8 | 0.23 | 43.4 | no edge shown yet |
| money_moving | both | 167-130 | 56.2 | 50.2 | 6.0 | +25.5 | 8.6 | 0.2 | 44.1 | no edge shown yet |
| pin_value | both | 76-75 | 50.3 | 49.1 | 1.3 | -7.49 | -5.0 | 0.09 | 37.7 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.0 | -32.0 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 496-554 | 47.2 | 50.0 | -2.8 | -100.26 | -9.5 | 0.44 | 46.5 | DROP: below break-even |
| consensus_gap+money_level | both | 61-48 | 56.0 | 62.4 | -6.4 | -14.72 | -13.5 | -0.12 | 39.4 | no edge shown yet |
| consensus_gap+money_moving | both | 30-30 | 50.0 | 49.0 | 1.0 | +3.53 | 5.9 | 0.59 | 48.3 | no edge shown yet |
| consensus_gap+pin_value | both | 31-31 | 50.0 | 47.4 | 2.6 | -3.97 | -6.4 | 0.28 | 45.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 62-77 | 44.6 | 37.0 | 7.6 | +30.94 | 22.3 | 0.6 | 47.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 43-34 | 55.8 | 39.6 | 16.2 | +40.77 | 52.9 | 0.46 | 53.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 109-65 | 62.6 | 49.2 | 13.4 | +47.18 | 27.1 | 0.43 | 47.1 | !! CHECK: follow_move+sharp_gap early both all sits +13.4 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 98-58 | 62.8 | 56.8 | 6.0 | +4.1 | 2.6 | -0.05 | 44.9 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.4 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.7 | 11.2 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 28-21 | 57.1 | 37.4 | 19.7 | +38.35 | 78.3 | 0.25 | 51.0 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 31-27 | 53.4 | 37.9 | 15.6 | +35.08 | 60.5 | 0.37 | 50.0 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 43-34 | 55.8 | 39.6 | 16.2 | +40.77 | 52.9 | 0.46 | 53.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 149-101 | 59.6 | 55.6 | 4.0 | -3.27 | -1.3 | -0.04 | 40.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 102-79 | 56.4 | 48.2 | 8.2 | +32.4 | 17.9 | 0.34 | 47.0 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.2 | 1.3 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.8 | 12.2 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.0 | 13.3 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 71-70 | 50.4 | 53.1 | -2.7 | -9.5 | -6.7 | 1.05 | 57.4 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 6-8 | 42.9 | 36.1 | 6.7 | +6.81 | 48.7 | 1.03 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 26-25 | 51.0 | 49.1 | 1.9 | -2.09 | -4.1 | -0.26 | 27.5 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 43.0 | -26.4 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 45-64 | 41.3 | 49.2 | -7.9 | -9.45 | -8.7 | 0.47 | 45.0 | DROP: below break-even |
| follow_move+money_level | both | 127-64 | 66.5 | 59.0 | 7.5 | -0.38 | -0.2 | -0.01 | 40.8 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 43.0 | 7.0 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.5 | 14.5 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 82-50 | 62.1 | 50.5 | 11.6 | +35.05 | 26.6 | 0.42 | 49.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.4 | 50.6 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 39.9 | 21.6 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.5 | 22.6 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 24-23 | 51.1 | 37.6 | 13.4 | +27.81 | 59.2 | 0.67 | 46.8 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-14 | 62.2 | 40.3 | 21.9 | +33.93 | 91.7 | 0.81 | 56.8 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.2 | 20.8 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.3 | -25.3 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.1 | -4.1 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.4 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 50.0 | -10.0 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.5 | -14.5 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.5 | -14.5 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.3 | -51.3 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.9 | -13.5 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 29.1 | 20.9 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 29.1 | 20.9 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.7 | 25.8 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.1 | -29.1 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.3 | 0.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 35-52 | 40.2 | 29.6 | 10.7 | +31.34 | 36.0 | 0.58 | 46.0 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 24-23 | 51.1 | 49.4 | 1.6 | -1.05 | -2.2 | 0.79 | 55.3 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.2 | -24.2 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.7 | -33.4 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 49.9 | -4.9 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.1 | 4.2 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.5 | 25.5 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.5 | -17.5 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 406-305 | 57.1 | 51.4 | 5.7 | -11.65 | -1.6 | 0.08 | 42.6 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 280-284 | 49.6 | 50.1 | -0.5 | -24.79 | -4.4 | 0.03 | 32.8 | no edge shown yet |
| follow_move | total | 351-340 | 50.8 | 50.0 | 0.8 | -19.37 | -2.8 | 0.31 | 44.6 | no edge shown yet |
| rlm_ratio | moneyline | 21-21 | 50.0 | 31.1 | 18.9 | +33.49 | 79.7 | 0.3 | 52.4 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.2 | -2.2 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.4 | 16.1 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 148-76 | 66.1 | 66.4 | -0.4 | -26.81 | -12.0 | -0.42 | 39.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.9 | 1.1 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 97-87 | 52.7 | 50.4 | 2.3 | +1.06 | 0.6 | -0.32 | 31.0 | no edge shown yet |
| sharp_gap | moneyline | 98-101 | 49.2 | 48.2 | 1.0 | +11.92 | 6.0 | 0.14 | 48.2 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.7 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 101-74 | 57.7 | 49.9 | 7.8 | +17.87 | 10.2 | 0.21 | 38.3 | no edge shown yet |
| money_moving | moneyline | 74-68 | 52.1 | 50.6 | 1.5 | +3.01 | 2.1 | 0.17 | 50.0 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.1 | 22.9 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 75-55 | 57.7 | 50.0 | 7.7 | +13.32 | 10.2 | 0.18 | 36.9 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.6 | -21.6 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 37-34 | 52.1 | 49.1 | 3.0 | -1.6 | -2.3 | 0.21 | 35.2 | no edge shown yet |
| pin_value | total | 37-33 | 52.9 | 50.1 | 2.8 | +0.42 | 0.6 | -0.06 | 37.1 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.3 | -19.9 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 218-297 | 42.3 | 50.5 | -8.2 | -89.63 | -17.4 | 0.32 | 45.8 | DROP: below break-even |
| consensus_gap | spread | 122-111 | 52.4 | 48.8 | 3.5 | -4.86 | -2.1 | 0.33 | 41.2 | no edge shown yet |
| consensus_gap | total | 156-146 | 51.7 | 50.1 | 1.6 | -5.76 | -1.9 | 0.73 | 51.7 | no edge shown yet |
| money_level+sharp_gap | moneyline | 72-41 | 63.7 | 62.4 | 1.3 | -13.05 | -11.6 | -0.28 | 46.0 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 35-36 | 49.3 | 56.8 | -7.5 | -7.69 | -10.8 | 0.76 | 53.5 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 34.3 | -9.3 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 3-6 | 33.3 | 29.1 | 4.2 | +6.12 | 68.0 | 1.16 | 88.9 | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 43.0 | -9.7 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 35-52 | 40.2 | 29.6 | 10.7 | +31.34 | 36.0 | 0.58 | 46.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 45-22 | 67.2 | 65.9 | 1.3 | -8.18 | -12.2 | -0.27 | 49.3 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 29.1 | -29.1 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 29-48 | 37.7 | 49.2 | -11.5 | -7.65 | -9.9 | 0.45 | 46.8 | DROP: below break-even |
| follow_move+money_level | moneyline | 79-24 | 76.7 | 66.8 | 9.9 | -4.03 | -3.9 | -0.33 | 38.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 44-23 | 65.7 | 51.6 | 14.1 | +27.31 | 40.8 | 0.25 | 49.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 46-34 | 57.5 | 67.2 | -9.7 | -13.94 | -17.4 | -0.33 | 40.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 52-31 | 62.7 | 48.7 | 13.9 | +29.31 | 35.3 | 0.23 | 48.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 39-44 | 47.0 | 46.2 | 0.8 | +10.13 | 12.2 | 0.35 | 56.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-26 | 38.1 | 49.0 | -10.9 | -4.86 | -11.6 | 0.68 | 52.4 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-21 | 50.0 | 31.1 | 18.9 | +33.49 | 79.7 | 0.3 | 52.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-15 | 51.6 | 30.4 | 21.2 | +33.4 | 107.7 | 0.17 | 48.4 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-19 | 45.7 | 30.3 | 15.4 | +29.4 | 84.0 | 0.19 | 48.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-21 | 50.0 | 31.1 | 18.9 | +33.49 | 79.7 | 0.3 | 52.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 29.1 | 10.9 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-16 | 44.8 | 30.5 | 14.3 | +24.84 | 85.7 | 0.92 | 51.7 | keep collecting (29/30) |
| money_moving+rlm_ratio | moneyline | 11-8 | 57.9 | 31.3 | 26.6 | +28.85 | 151.8 | 0.9 | 57.9 | keep collecting (19/30) |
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
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.7 | -1.3 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.7 | 36.6 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 48.3 | 15.7 | +4.67 | 18.7 | 0.32 | 40.0 | keep collecting (25/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.2 | -2.2 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.7 | 10.2 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.4 | 14.1 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.6 | -5.7 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.2 | -2.2 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 49.0 | 4.8 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.3 | 17.3 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 10-13 | 43.5 | 48.2 | -4.7 | -4.3 | -18.7 | 1.04 | 52.2 | keep collecting (23/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.7 | 15.8 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.2 | 6.3 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 48.7 | 7.8 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.7 | 53.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.7 | 53.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.7 | 53.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.8 | 27.2 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.7 | 53.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.7 | 53.3 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.3 | -3.3 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.1 | 15.6 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 48.2 | -37.1 | -7.09 | -78.8 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 0-3 | 0.0 | 48.9 | -48.9 | -3.0 | -100.0 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_move | spread | 2-4 | 33.3 | 47.8 | -14.5 | -2.15 | -35.8 | 0.0 | 16.7 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.7 | 53.3 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 24-23 | 51.1 | 49.4 | 1.6 | -1.05 | -2.2 | 0.79 | 55.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-30 | 58.9 | 50.3 | 8.6 | +9.16 | 12.5 | -0.12 | 35.6 | no edge shown yet |
| money_level+sharp_gap | total | 63-48 | 56.8 | 50.3 | 6.5 | +9.16 | 8.3 | -0.07 | 34.2 | no edge shown yet |
| money_moving+sharp_gap | total | 53-30 | 63.9 | 49.9 | 13.9 | +18.23 | 22.0 | 0.24 | 36.1 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.7 | 19.5 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 36-30 | 54.5 | 50.3 | 4.2 | +2.67 | 4.1 | 0.2 | 42.4 | no edge shown yet |
| follow_move+pin_value | total | 12-13 | 48.0 | 50.1 | -2.1 | -2.17 | -8.7 | -0.48 | 28.0 | keep collecting (25/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.4 | 16.1 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 47-27 | 63.5 | 49.9 | 13.6 | +15.78 | 21.3 | 0.54 | 47.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.4 | 5.1 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.7 | 25.3 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.4 | 16.1 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 29-24 | 54.7 | 49.9 | 4.9 | +2.52 | 4.7 | 0.57 | 49.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.5 | 5.1 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.2 | -5.3 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.11 | -13.0 | 0.0 | 29.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.5 | 17.2 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 26-21 | 55.3 | 49.8 | 5.5 | +2.49 | 5.3 | 1.49 | 66.0 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.2 | 49.8 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.5 | 0.5 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.6 | 23.2 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.8 | 50.2 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.6 | 28.2 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 9-7 | 56.2 | 49.4 | 6.9 | +1.22 | 7.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.4 | 19.4 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.4 | 17.3 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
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
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.3 | -16.0 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.3 | 0.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 455-641 | 41.5 | 42.1 | -0.6 | -85.13 | -7.8 |  |  | DROP: below break-even |
| pin_move | both | 1001-995 | 50.2 | 49.5 | 0.6 | -32.88 | -1.6 |  |  | DROP: below break-even |
| money_delta | both | 566-745 | 43.2 | 43.8 | -0.6 | -94.73 | -7.2 |  |  | DROP: below break-even |
| pin_rlm | both | 272-328 | 45.3 | 41.7 | 3.6 | +24.22 | 4.0 |  |  | DROP: below break-even |
| follow_move | both | 1606-1547 | 50.9 | 50.4 | 0.5 | -185.49 | -5.9 |  |  | DROP: below break-even |
| rlm_ratio | both | 391-482 | 44.8 | 43.0 | 1.8 | -26.15 | -3.0 |  |  | DROP: below break-even |
| money_level | both | 2053-1556 | 56.9 | 55.2 | 1.7 | -137.38 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1623-1837 | 46.9 | 47.5 | -0.6 | -233.2 | -6.7 |  |  | DROP: below break-even |
| money_moving | both | 1636-1828 | 47.2 | 47.8 | -0.5 | -224.61 | -6.5 |  |  | DROP: below break-even |
| pin_value | both | 690-684 | 50.2 | 48.7 | 1.5 | -3.46 | -0.3 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 51.1 | 15.6 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 615-690 | 47.1 | 50.1 | -3.0 | -117.23 | -9.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 222-195 | 53.2 | 52.3 | 0.9 | -12.77 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 254-355 | 41.7 | 47.0 | -5.3 | -52.48 | -8.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 159-142 | 52.8 | 51.5 | 1.3 | +15.17 | 5.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 38-58 | 39.6 | 39.4 | 0.2 | +6.9 | 7.2 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 226-232 | 49.3 | 47.0 | 2.3 | +9.58 | 2.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 44-61 | 41.9 | 40.7 | 1.2 | -0.43 | -0.4 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 253-363 | 41.1 | 46.6 | -5.5 | -57.33 | -9.3 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 858-933 | 47.9 | 48.3 | -0.3 | -117.03 | -6.5 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 725-737 | 49.6 | 49.5 | 0.1 | -53.29 | -3.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 219-251 | 46.6 | 42.6 | 4.0 | +5.7 | 1.2 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 247-223 | 52.6 | 49.5 | 3.0 | +6.75 | 1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 391-482 | 44.8 | 43.0 | 1.8 | -26.15 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 860-933 | 48.0 | 48.1 | -0.2 | -109.62 | -6.1 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 567-609 | 48.2 | 48.0 | 0.2 | -29.2 | -2.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 266-317 | 45.6 | 41.7 | 3.9 | +29.25 | 5.0 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 308-340 | 47.5 | 48.1 | -0.5 | -26.44 | -4.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 381-468 | 44.9 | 43.1 | 1.8 | -22.69 | -2.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1578-1777 | 47.0 | 47.6 | -0.5 | -208.9 | -6.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 256-271 | 48.6 | 43.3 | 5.3 | +41.93 | 8.0 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 310-300 | 50.8 | 49.6 | 1.2 | -13.19 | -2.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 228-240 | 48.7 | 44.0 | 4.7 | +22.29 | 4.8 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 569-617 | 48.0 | 47.9 | 0.1 | -34.07 | -2.9 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 74-68 | 52.1 | 46.8 | 5.4 | +16.66 | 11.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 219-251 | 46.6 | 42.6 | 4.0 | +5.7 | 1.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 272-328 | 45.3 | 41.7 | 3.6 | +24.22 | 4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 68-55 | 55.3 | 48.7 | 6.6 | +7.14 | 5.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 309-346 | 47.2 | 48.1 | -0.9 | -31.55 | -4.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 391-482 | 44.8 | 43.0 | 1.8 | -26.15 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 285-368 | 43.6 | 44.5 | -0.8 | -68.6 | -10.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1100-968 | 53.2 | 52.2 | 1.0 | -82.03 | -4.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1080-960 | 52.9 | 52.0 | 0.9 | -82.22 | -4.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 928-687 | 57.5 | 55.8 | 1.7 | -75.45 | -4.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 144-134 | 51.8 | 47.5 | 4.3 | +4.05 | 1.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 398-283 | 58.4 | 58.7 | -0.3 | -26.96 | -4.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 528-472 | 52.8 | 53.2 | -0.4 | -43.85 | -4.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 340-317 | 51.8 | 50.0 | 1.7 | -21.77 | -3.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-77 | 34.2 | 39.0 | -4.8 | -18.2 | -15.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 455-641 | 41.5 | 42.1 | -0.6 | -85.13 | -7.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 252-371 | 40.4 | 41.4 | -1.0 | -48.56 | -7.8 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 417-589 | 41.5 | 42.2 | -0.8 | -76.81 | -7.6 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 67-136 | 33.0 | 38.6 | -5.6 | -23.3 | -11.5 |  |  | DROP: below break-even |
| money_delta+money_level | both | 177-170 | 51.0 | 46.7 | 4.3 | +12.32 | 3.6 |  |  | no edge shown yet |
| money_delta+pin_value | both | 119-111 | 51.7 | 47.3 | 4.4 | +9.81 | 4.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 414-583 | 41.5 | 42.2 | -0.7 | -73.98 | -7.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 203-313 | 39.3 | 40.1 | -0.8 | -36.81 | -7.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 244-366 | 40.0 | 41.3 | -1.3 | -49.56 | -8.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 130-223 | 36.8 | 41.4 | -4.6 | -70.96 | -20.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 233-286 | 44.9 | 43.4 | 1.5 | -4.83 | -0.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 116-170 | 40.6 | 40.0 | 0.6 | -13.86 | -4.8 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.1 | 15.6 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 206-254 | 44.8 | 45.2 | -0.5 | -30.31 | -6.6 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 90-76 | 54.2 | 46.4 | 7.8 | +11.91 | 7.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 148-192 | 43.5 | 41.3 | 2.2 | -10.08 | -3.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 201-256 | 44.0 | 42.6 | 1.3 | -34.59 | -7.6 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 62-75 | 45.3 | 48.2 | -2.9 | -8.0 | -5.8 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 135-296 | 31.3 | 29.8 | 1.5 | -35.74 | -8.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 103-98 | 51.2 | 51.4 | -0.1 | -2.35 | -1.2 |  |  | no edge shown yet |
| rlm_quiet | total | 217-247 | 46.8 | 49.5 | -2.7 | -47.04 | -10.1 |  |  | DROP: below break-even |
| pin_move | moneyline | 240-237 | 50.3 | 47.5 | 2.8 | +31.29 | 6.6 |  |  | no edge shown yet |
| pin_move | spread | 378-382 | 49.7 | 50.5 | -0.7 | -37.73 | -5.0 |  |  | no edge shown yet |
| pin_move | total | 383-376 | 50.5 | 49.9 | 0.6 | -26.45 | -3.5 |  |  | no edge shown yet |
| money_delta | moneyline | 118-312 | 27.4 | 30.7 | -3.2 | -71.04 | -16.5 |  |  | DROP: below break-even |
| money_delta | spread | 187-201 | 48.2 | 51.0 | -2.8 | -30.8 | -7.9 |  |  | DROP: below break-even |
| money_delta | total | 261-232 | 52.9 | 49.5 | 3.4 | +7.11 | 1.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 81-171 | 32.1 | 30.4 | 1.7 | +6.41 | 2.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 46-36 | 56.1 | 51.0 | 5.1 | +5.8 | 7.1 |  |  | no edge shown yet |
| pin_rlm | total | 145-121 | 54.5 | 49.5 | 5.0 | +12.0 | 4.5 |  |  | no edge shown yet |
| follow_move | moneyline | 565-491 | 53.5 | 51.5 | 2.0 | -79.62 | -7.5 |  |  | no edge shown yet |
| follow_move | spread | 470-480 | 49.5 | 50.0 | -0.5 | -51.44 | -5.4 |  |  | DROP: below break-even |
| follow_move | total | 571-576 | 49.8 | 49.9 | -0.1 | -54.43 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 93-215 | 30.2 | 30.7 | -0.5 | -31.65 | -10.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 68-67 | 50.4 | 50.4 | 0.0 | -5.39 | -4.0 |  |  | no edge shown yet |
| rlm_ratio | total | 230-200 | 53.5 | 49.5 | 4.0 | +10.89 | 2.5 |  |  | no edge shown yet |
| money_level | moneyline | 802-350 | 69.6 | 66.8 | 2.9 | -60.33 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 590-574 | 50.7 | 49.1 | 1.6 | -42.69 | -3.7 |  |  | no edge shown yet |
| money_level | total | 661-632 | 51.1 | 50.3 | 0.8 | -34.36 | -2.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 422-640 | 39.7 | 42.7 | -3.0 | -125.06 | -11.8 |  |  | DROP: below break-even |
| sharp_gap | spread | 581-569 | 50.5 | 49.5 | 1.0 | -45.46 | -4.0 |  |  | no edge shown yet |
| sharp_gap | total | 620-628 | 49.7 | 49.9 | -0.2 | -62.69 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 437-620 | 41.3 | 43.4 | -2.1 | -103.29 | -9.8 |  |  | DROP: below break-even |
| money_moving | spread | 578-572 | 50.3 | 49.5 | 0.8 | -51.33 | -4.5 |  |  | no edge shown yet |
| money_moving | total | 621-636 | 49.4 | 49.9 | -0.5 | -70.0 | -5.6 |  |  | DROP: below break-even |
| pin_value | moneyline | 33-84 | 28.2 | 35.5 | -7.3 | +14.86 | 12.7 |  |  | DROP: below break-even |
| pin_value | spread | 306-288 | 51.5 | 49.7 | 1.8 | -21.94 | -3.7 |  |  | no edge shown yet |
| pin_value | total | 351-312 | 52.9 | 50.1 | 2.8 | +3.61 | 0.5 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.3 | 46.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 289-402 | 41.8 | 50.4 | -8.6 | -114.43 | -16.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 143-126 | 53.2 | 49.1 | 4.0 | -3.59 | -1.3 |  |  | no edge shown yet |
| consensus_gap | total | 183-162 | 53.0 | 50.3 | 2.8 | +0.79 | 0.2 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 287-178 | 61.7 | 61.2 | 0.5 | -25.93 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 272-179 | 60.3 | 60.8 | -0.5 | -30.77 | -6.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 401-600 | 40.1 | 42.6 | -2.6 | -98.69 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 99-109 | 47.6 | 55.0 | -7.4 | -34.38 | -16.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-56 | 17.6 | 30.9 | -13.3 | -22.16 | -32.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 135-296 | 31.3 | 29.8 | 1.5 | -35.74 | -8.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 217-124 | 63.6 | 67.8 | -4.2 | -25.74 | -7.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 100-214 | 31.8 | 44.5 | -12.7 | -46.1 | -14.7 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -12.7 pts from its base (44.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 392-163 | 70.6 | 67.4 | 3.3 | -37.39 | -6.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 216-280 | 43.5 | 44.4 | -0.9 | -48.13 | -9.7 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 110-285 | 27.8 | 30.4 | -2.5 | -52.5 | -13.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 108-284 | 27.6 | 30.4 | -2.8 | -53.69 | -13.7 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 98-222 | 30.6 | 43.7 | -13.1 | -51.84 | -16.2 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.1 pts from its base (43.7%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 209-281 | 42.7 | 43.9 | -1.2 | -50.16 | -10.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 71-185 | 27.7 | 29.6 | -1.9 | -27.48 | -10.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 72-186 | 27.9 | 29.6 | -1.7 | -28.88 | -11.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 63-55 | 53.4 | 53.9 | -0.5 | +18.12 | 15.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-40 | 27.3 | 31.4 | -4.1 | +4.63 | 8.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-43 | 15.7 | 30.7 | -15.1 | -14.16 | -27.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | moneyline | 191-183 | 51.1 | 47.9 | 3.2 | +12.95 | 3.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 60-116 | 34.1 | 30.8 | 3.3 | -5.28 | -3.0 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 93-215 | 30.2 | 30.7 | -0.5 | -31.65 | -10.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 106-143 | 42.6 | 41.0 | 1.6 | +18.07 | 7.3 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 80-164 | 32.8 | 30.5 | 2.3 | +12.01 | 4.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 91-207 | 30.5 | 30.8 | -0.2 | -26.77 | -9.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 65-114 | 36.3 | 30.5 | 5.8 | +24.12 | 13.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 70-106 | 39.8 | 30.0 | 9.7 | +24.52 | 13.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 53-92 | 36.6 | 31.1 | 5.4 | +10.09 | 7.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 104-149 | 41.1 | 40.5 | 0.6 | +11.5 | 4.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 42-97 | 30.2 | 29.7 | 0.5 | -8.87 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 60-116 | 34.1 | 30.8 | 3.3 | -5.28 | -3.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 81-171 | 32.1 | 30.4 | 1.7 | +6.41 | 2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 66-177 | 27.2 | 29.4 | -2.3 | -26.76 | -11.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 93-215 | 30.2 | 30.7 | -0.5 | -31.65 | -10.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 20-100 | 16.7 | 30.5 | -13.8 | -28.39 | -23.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 20-58 | 25.6 | 33.9 | -8.3 | +3.85 | 4.9 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 39-82 | 32.2 | 31.5 | 0.7 | -10.91 | -9.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 45-107 | 29.6 | 30.7 | -1.1 | -19.37 | -12.7 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 5-26 | 16.1 | 29.1 | -13.0 | -6.9 | -22.3 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 15-46 | 24.6 | 33.2 | -8.6 | +9.17 | 15.0 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-18 | 40.0 | 40.2 | -0.2 | +3.88 | 12.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 6-16 | 27.3 | 29.1 | -1.8 | +7.45 | 33.9 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | moneyline | 15-50 | 23.1 | 34.2 | -11.2 | +5.17 | 8.0 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 61-139 | 30.5 | 32.0 | -1.5 | -44.28 | -22.1 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 30-39 | 43.5 | 34.6 | 8.9 | +9.94 | 14.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 51-123 | 29.3 | 31.3 | -2.0 | -38.51 | -22.1 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 133-83 | 61.6 | 64.9 | -3.3 | -12.09 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 18-21 | 46.2 | 35.5 | 10.6 | +1.16 | 3.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 22-29 | 43.1 | 37.3 | 5.8 | -1.76 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 43-111 | 27.9 | 30.2 | -2.3 | -39.14 | -25.4 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-10 | 52.4 | 60.9 | -8.6 | -3.68 | -17.5 |  |  | keep collecting (21/30) |
| follow_move+pin_value | moneyline | 6-11 | 35.3 | 41.4 | -6.1 | +4.52 | 26.6 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 29.1 | -1.8 | +5.5 | 50.0 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 2-4 | 33.3 | 29.1 | 4.2 | -1.1 | -18.3 |  |  | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 51-36 | 58.6 | 48.7 | 9.9 | +7.66 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 69-67 | 50.7 | 48.8 | 1.9 | -8.05 | -5.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 43-48 | 47.3 | 49.6 | -2.4 | -11.07 | -12.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 7-6 | 53.8 | 50.8 | 3.1 | -0.02 | -0.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | spread | 101-85 | 54.3 | 49.2 | 5.1 | +1.36 | 0.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.8 | 10.8 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 68-67 | 50.4 | 49.0 | 1.4 | -8.95 | -6.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 262-261 | 50.1 | 49.5 | 0.6 | -23.7 | -4.5 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 245-258 | 48.7 | 50.4 | -1.6 | -34.3 | -6.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 34-28 | 54.8 | 50.6 | 4.2 | +3.06 | 4.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 105-86 | 55.0 | 49.6 | 5.4 | +5.7 | 3.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 68-67 | 50.4 | 50.4 | 0.0 | -5.39 | -4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 263-260 | 50.3 | 49.6 | 0.7 | -21.57 | -4.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 209-213 | 49.5 | 50.0 | -0.4 | -24.27 | -5.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 44-36 | 55.0 | 51.0 | 4.0 | +3.98 | 5.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 144-153 | 48.5 | 49.2 | -0.7 | -28.76 | -9.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 66-66 | 50.0 | 50.3 | -0.3 | -6.32 | -4.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 573-564 | 50.4 | 49.5 | 0.9 | -47.83 | -4.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 46-36 | 56.1 | 51.0 | 5.1 | +5.8 | 7.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 142-140 | 50.4 | 50.2 | 0.2 | -15.67 | -5.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 41-38 | 51.9 | 50.5 | 1.4 | -0.76 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 212-213 | 49.9 | 50.0 | -0.1 | -21.54 | -5.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 18-14 | 56.2 | 51.2 | 5.0 | +1.83 | 5.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 34-28 | 54.8 | 50.6 | 4.2 | +3.06 | 4.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 46-36 | 56.1 | 51.0 | 5.1 | +5.8 | 7.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-10 | 60.0 | 49.9 | 10.1 | +3.02 | 12.1 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | spread | 144-153 | 48.5 | 49.3 | -0.8 | -28.83 | -9.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 68-67 | 50.4 | 50.4 | 0.0 | -5.39 | -4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 251-247 | 50.4 | 49.2 | 1.2 | -19.61 | -3.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 37-41 | 47.4 | 50.0 | -2.6 | -7.65 | -9.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 450-432 | 51.0 | 49.1 | 1.9 | -27.22 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 82-72 | 53.2 | 48.5 | 4.8 | -1.79 | -1.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 449-433 | 50.9 | 49.1 | 1.8 | -29.13 | -3.3 |  |  | no edge shown yet |
| money_level+pin_move | spread | 194-199 | 49.4 | 49.7 | -0.3 | -24.08 | -6.1 |  |  | no edge shown yet |
| money_level+pin_value | spread | 155-153 | 50.3 | 48.9 | 1.4 | -19.38 | -6.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 19-19 | 50.0 | 50.9 | -0.9 | -2.72 | -7.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 68-82 | 45.3 | 50.8 | -5.4 | -20.2 | -13.5 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 63-58 | 52.1 | 49.9 | 2.2 | -1.23 | -1.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 110-123 | 47.2 | 50.5 | -3.3 | -23.7 | -10.2 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 51-42 | 54.8 | 50.7 | 4.1 | +2.69 | 2.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 109-121 | 47.4 | 50.5 | -3.1 | -22.68 | -9.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 103-98 | 51.2 | 51.4 | -0.1 | -2.35 | -1.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-11 | 66.7 | 51.1 | 15.6 | +9.02 | 27.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 39-30 | 56.5 | 51.3 | 5.2 | +5.67 | 8.2 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 23-19 | 54.8 | 50.3 | 4.5 | +1.77 | 4.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 58-71 | 45.0 | 51.2 | -6.3 | -18.22 | -14.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 25-36 | 41.0 | 50.2 | -9.2 | -13.6 | -22.3 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.3 | 46.7 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 24-23 | 51.1 | 51.0 | 0.0 | -1.25 | -2.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 27-36 | 42.9 | 51.7 | -8.8 | -10.97 | -17.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 38-30 | 55.9 | 51.2 | 4.6 | +4.72 | 6.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 59-57 | 50.9 | 51.8 | -0.9 | -2.09 | -1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-5 | 70.6 | 51.3 | 19.2 | +6.04 | 35.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_quiet | spread | 6-5 | 54.5 | 52.1 | 2.5 | +0.18 | 1.6 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 13-13 | 50.0 | 51.3 | -1.3 | -1.58 | -6.1 |  |  | keep collecting (26/30) |
| follow_move+money_delta | total | 156-147 | 51.5 | 49.5 | 1.9 | -4.12 | -1.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 364-357 | 50.5 | 50.2 | 0.3 | -26.96 | -3.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 358-349 | 50.6 | 50.2 | 0.5 | -24.24 | -3.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 604-613 | 49.6 | 49.9 | -0.3 | -62.38 | -5.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 99-87 | 53.2 | 50.6 | 2.7 | +0.57 | 0.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 53-39 | 57.6 | 50.2 | 7.4 | +8.12 | 8.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 105-89 | 54.1 | 50.3 | 3.8 | +4.37 | 2.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 380-392 | 49.2 | 49.8 | -0.6 | -45.2 | -5.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 388-392 | 49.7 | 49.8 | -0.1 | -37.9 | -4.9 |  |  | no edge shown yet |
| money_level+pin_move | total | 201-190 | 51.4 | 50.1 | 1.3 | -7.68 | -2.0 |  |  | no edge shown yet |
| money_level+pin_value | total | 174-154 | 53.0 | 50.4 | 2.6 | +1.29 | 0.4 |  |  | no edge shown yet |
| pin_move+pin_value | total | 156-142 | 52.3 | 50.0 | 2.4 | -1.4 | -0.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 217-247 | 46.8 | 49.5 | -2.7 | -47.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 252-253 | 49.9 | 49.8 | 0.1 | -22.99 | -4.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 141-155 | 47.6 | 49.5 | -1.8 | -25.35 | -8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 197-181 | 52.1 | 49.6 | 2.6 | -0.61 | -0.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 285-277 | 50.7 | 50.2 | 0.5 | -18.45 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 136-126 | 51.9 | 50.0 | 1.9 | -3.47 | -1.3 |  |  | no edge shown yet |
| money_moving+pin_value | total | 149-141 | 51.4 | 50.0 | 1.3 | -6.85 | -2.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 150-143 | 51.2 | 50.0 | 1.2 | -7.89 | -2.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 85-74 | 53.5 | 50.2 | 3.2 | +1.67 | 1.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 87-74 | 54.0 | 50.2 | 3.8 | +3.46 | 2.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 72-50 | 59.0 | 50.3 | 8.7 | +13.95 | 11.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 28-17 | 62.2 | 49.9 | 12.3 | +7.81 | 17.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 22-16 | 57.9 | 49.6 | 8.3 | +3.78 | 10.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 60-76 | 44.1 | 49.4 | -5.3 | -20.85 | -15.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 197-178 | 52.5 | 49.5 | 3.0 | +2.39 | 0.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 135-151 | 47.2 | 49.5 | -2.2 | -26.8 | -9.4 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 84-73 | 53.5 | 49.7 | 3.8 | +3.61 | 2.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 109-101 | 51.9 | 49.5 | 2.4 | -1.18 | -0.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 253-255 | 49.8 | 49.8 | 0.0 | -24.03 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 289-296 | 49.4 | 49.8 | -0.4 | -31.94 | -5.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 46-54 | 46.0 | 49.5 | -3.5 | -11.92 | -11.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-12 | 57.1 | 49.9 | 7.3 | +2.29 | 8.2 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_ratio | total | 28-13 | 68.3 | 49.9 | 18.3 | +11.96 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 125-107 | 53.9 | 49.5 | 4.4 | +7.92 | 3.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 230-200 | 53.5 | 49.5 | 4.0 | +10.89 | 2.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 49-36 | 57.6 | 49.5 | 8.1 | +8.99 | 10.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 85-64 | 57.0 | 49.7 | 7.3 | +13.46 | 9.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 142-117 | 54.8 | 49.5 | 5.3 | +13.27 | 5.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 224-195 | 53.5 | 49.5 | 3.9 | +10.4 | 2.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 145-121 | 54.5 | 49.5 | 5.0 | +12.0 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 134-110 | 54.9 | 49.5 | 5.4 | +12.96 | 5.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 50-38 | 56.8 | 49.5 | 7.3 | +7.38 | 8.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 125-107 | 53.9 | 49.5 | 4.4 | +7.92 | 3.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 145-121 | 54.5 | 49.5 | 5.0 | +12.0 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 51-41 | 55.4 | 49.6 | 5.8 | +5.22 | 5.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 230-200 | 53.5 | 49.5 | 4.0 | +10.89 | 2.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 79-62 | 56.0 | 49.4 | 6.6 | +10.54 | 7.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 125-97 | 56.3 | 49.5 | 6.8 | +17.51 | 7.9 |  |  | no edge shown yet |
| money_delta+pin_value | total | 63-43 | 59.4 | 49.6 | 9.8 | +14.02 | 13.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 104-123 | 45.8 | 49.5 | -3.7 | -27.26 | -12.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 62-68 | 47.7 | 49.4 | -1.7 | -11.03 | -8.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 115-125 | 47.9 | 49.4 | -1.5 | -19.07 | -7.9 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 266-389 | 40.6 | -1.4 | -8.0 |  |
| rlm_quiet | close | 3k+ bets | 127-166 | 43.3 | 1.1 | -6.3 |  |
| rlm_quiet | close | <1k bets | 62-86 | 41.9 | -0.4 | -9.7 |  |
| rlm_quiet | close | pin $1-2k | 140-198 | 41.4 | -2.5 | -9.2 |  |
| rlm_quiet | close | pin $2k+ | 139-176 | 44.1 | 5.9 | 2.4 |  |
| rlm_quiet | close | pin limit <$1k | 74-75 | 49.7 | 0.4 | -4.5 |  |
| pin_move | close | 1-3k bets | 612-595 | 50.7 | 1.4 | -0.4 |  |
| pin_move | close | 3k+ bets | 257-276 | 48.2 | -1.5 | -5.9 |  |
| pin_move | close | <1k bets | 132-121 | 52.2 | 2.0 | 2.7 |  |
| pin_move | close | pin $1-2k | 463-447 | 50.9 | 1.1 | 0.4 |  |
| pin_move | close | pin $2k+ | 381-392 | 49.3 | 0.1 | -3.6 |  |
| pin_move | close | pin limit <$1k | 157-156 | 50.2 | 0.5 | -2.7 |  |
| money_delta | close | 1-3k bets | 344-444 | 43.7 | -0.4 | -7.6 |  |
| money_delta | close | 3k+ bets | 160-196 | 44.9 | 1.4 | -0.8 |  |
| money_delta | close | <1k bets | 62-105 | 37.1 | -5.5 | -19.4 |  |
| money_delta | close | pin $1-2k | 207-219 | 48.6 | 3.0 | 1.3 |  |
| money_delta | close | pin $2k+ | 156-220 | 41.5 | 0.5 | -9.6 |  |
| money_delta | close | pin limit <$1k | 81-86 | 48.5 | -0.7 | -4.4 |  |
| pin_rlm | close | 1-3k bets | 163-196 | 45.4 | 3.8 | 5.5 |  |
| pin_rlm | close | 3k+ bets | 72-93 | 43.6 | 1.9 | -3.6 |  |
| pin_rlm | close | <1k bets | 37-39 | 48.7 | 6.8 | 13.8 |  |
| pin_rlm | close | pin $1-2k | 123-135 | 47.7 | 3.8 | 8.0 |  |
| pin_rlm | close | pin $2k+ | 87-141 | 38.2 | 2.5 | -4.5 |  |
| pin_rlm | close | pin limit <$1k | 62-52 | 54.4 | 5.6 | 12.1 |  |
| follow_move | close | 1-3k bets | 984-942 | 51.1 | 0.9 | -5.1 |  |
| follow_move | close | 3k+ bets | 388-387 | 50.1 | -0.4 | -6.4 |  |
| follow_move | close | <1k bets | 234-215 | 52.1 | 0.8 | -7.8 |  |
| follow_move | close | pin $1-2k | 512-539 | 48.7 | -1.4 | -7.4 |  |
| follow_move | close | pin $2k+ | 459-424 | 52.0 | 1.7 | -3.0 |  |
| follow_move | close | pin limit <$1k | 195-192 | 50.4 | 0.5 | -3.9 |  |
| rlm_ratio | close | 1-3k bets | 239-311 | 43.5 | 0.5 | -4.8 |  |
| rlm_ratio | close | 3k+ bets | 97-114 | 46.0 | 2.9 | -2.3 |  |
| rlm_ratio | close | <1k bets | 55-57 | 49.1 | 6.0 | 4.8 |  |
| rlm_ratio | close | pin $1-2k | 148-155 | 48.8 | 3.7 | 4.3 |  |
| rlm_ratio | close | pin $2k+ | 82-124 | 39.8 | 2.8 | -8.9 |  |
| rlm_ratio | close | pin limit <$1k | 76-64 | 54.3 | 5.2 | 4.6 |  |
| money_level | close | 1-3k bets | 1271-923 | 57.9 | 2.7 | -2.1 |  |
| money_level | close | 3k+ bets | 489-423 | 53.6 | -1.2 | -6.7 |  |
| money_level | close | <1k bets | 293-206 | 58.7 | 3.0 | -5.4 |  |
| money_level | close | pin $1-2k | 610-555 | 52.4 | -1.3 | -7.1 |  |
| money_level | close | pin $2k+ | 580-450 | 56.3 | -0.7 | -6.4 |  |
| money_level | close | pin limit <$1k | 225-212 | 51.5 | 1.1 | -2.3 |  |
| sharp_gap | close | 1-3k bets | 972-1127 | 46.3 | -1.2 | -8.1 |  |
| sharp_gap | close | 3k+ bets | 417-467 | 47.2 | -0.3 | -3.3 |  |
| sharp_gap | close | <1k bets | 234-239 | 49.5 | 1.6 | -6.1 |  |
| sharp_gap | close | pin $1-2k | 532-589 | 47.5 | -0.8 | -5.2 |  |
| sharp_gap | close | pin $2k+ | 461-530 | 46.5 | 0.2 | -4.5 |  |
| sharp_gap | close | pin limit <$1k | 203-216 | 48.4 | -1.1 | -5.1 |  |
| money_moving | close | 1-3k bets | 986-1120 | 46.8 | -1.0 | -7.7 |  |
| money_moving | close | 3k+ bets | 420-466 | 47.4 | -0.4 | -3.7 |  |
| money_moving | close | <1k bets | 230-238 | 49.1 | 1.6 | -5.4 |  |
| money_moving | close | pin $1-2k | 532-591 | 47.4 | -1.1 | -5.5 |  |
| money_moving | close | pin $2k+ | 467-524 | 47.1 | 0.7 | -3.8 |  |
| money_moving | close | pin limit <$1k | 203-222 | 47.8 | -1.8 | -6.5 |  |
| pin_value | close | 1-3k bets | 441-417 | 51.4 | 2.7 | 3.0 |  |
| pin_value | close | 3k+ bets | 151-180 | 45.6 | -3.5 | -12.1 |  |
| pin_value | close | <1k bets | 96-86 | 52.7 | 4.6 | 5.2 |  |
| pin_value | close | pin $1-2k | 322-338 | 48.8 | -0.0 | -3.0 |  |
| pin_value | close | pin $2k+ | 201-221 | 47.6 | 0.0 | -3.1 |  |
| pin_value | close | pin limit <$1k | 167-125 | 57.2 | 7.2 | 10.0 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.7 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.7 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 370-404 | 47.8 | -2.2 | -8.0 |  |
| consensus_gap | close | 3k+ bets | 159-174 | 47.7 | -4.1 | -4.6 |  |
| consensus_gap | close | <1k bets | 85-110 | 43.6 | -4.1 | -19.9 |  |
| consensus_gap | close | pin $1-2k | 186-182 | 50.5 | -0.2 | 1.4 |  |
| consensus_gap | close | pin $2k+ | 190-187 | 50.4 | -3.2 | -4.9 |  |
| consensus_gap | close | pin limit <$1k | 72-62 | 53.7 | 3.6 | 4.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 137-117 | 53.9 | 2.5 | 0.2 |  |
| consensus_gap+money_level | close | 1-3k bets | 245-154 | 61.4 | 2.4 | 2.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 154-209 | 42.4 | -4.3 | -8.4 |  |
| consensus_gap+pin_move | close | 1-3k bets | 97-80 | 54.8 | 4.0 | 11.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 142-145 | 49.5 | 2.4 | 2.3 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 152-214 | 41.5 | -4.7 | -9.7 |  |
| follow_move+money_level | close | 1-3k bets | 593-424 | 58.3 | 2.9 | -2.6 |  |
| follow_move+money_moving | close | 1-3k bets | 536-585 | 47.8 | -0.4 | -6.5 |  |
| follow_move+pin_move | close | 1-3k bets | 437-446 | 49.5 | 0.3 | -4.1 |  |
| follow_move+pin_value | close | 1-3k bets | 153-134 | 53.3 | 3.9 | 4.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 537-586 | 47.8 | -0.3 | -6.1 |  |
| money_level+money_moving | close | 1-3k bets | 686-592 | 53.7 | 1.5 | -2.9 |  |
| money_level+pin_move | close | 1-3k bets | 342-285 | 54.5 | 1.9 | -0.7 |  |
| money_level+pin_value | close | 1-3k bets | 224-186 | 54.6 | 4.7 | 2.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 667-586 | 53.2 | 1.3 | -3.1 |  |
| money_moving+pin_move | close | 1-3k bets | 355-363 | 49.4 | 1.4 | -0.5 |  |
| money_moving+pin_value | close | 1-3k bets | 196-209 | 48.4 | 0.3 | -2.7 |  |
| money_moving+sharp_gap | close | 1-3k bets | 944-1085 | 46.5 | -1.1 | -7.5 |  |
| pin_move+pin_value | close | 1-3k bets | 192-176 | 52.2 | 2.5 | 0.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 359-369 | 49.3 | 1.4 | -0.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 197-215 | 47.8 | -0.2 | -3.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 266-389 | 40.6 | -1.4 | -8.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 140-235 | 37.3 | -3.7 | -11.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 38-79 | 32.5 | -6.1 | -15.1 |  |
| follow_move+money_delta | close | 1-3k bets | 176-225 | 43.9 | -0.9 | -10.5 |  |
| money_delta+money_level | close | 1-3k bets | 113-102 | 52.6 | 5.2 | 7.2 |  |
| money_delta+money_moving | close | 1-3k bets | 248-360 | 40.8 | -1.6 | -10.5 |  |
| money_delta+pin_value | close | 1-3k bets | 75-65 | 53.6 | 6.3 | 9.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 247-357 | 40.9 | -1.5 | -10.2 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 126-145 | 46.5 | 1.2 | -3.6 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 25-37 | 40.3 | 1.2 | 11.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 60-46 | 56.6 | 9.7 | 9.7 |  |
| pin_move+pin_rlm | close | 1-3k bets | 153-161 | 48.7 | 5.6 | 7.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 48-40 | 54.5 | 8.0 | 20.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 163-196 | 45.4 | 3.8 | 5.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 88-115 | 43.3 | 2.1 | -3.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 158-188 | 45.7 | 3.9 | 6.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 31-42 | 42.5 | 1.8 | 4.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 239-311 | 43.5 | 0.5 | -4.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 123-170 | 42.0 | -0.9 | -12.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 97-88 | 52.4 | 4.6 | 1.7 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 232-300 | 43.6 | 0.5 | -4.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 134-143 | 48.4 | 4.6 | 3.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 44-36 | 55.0 | 6.9 | 5.5 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 239-311 | 43.5 | 0.5 | -4.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-48 | 31.4 | -5.9 | -14.3 |  |
| follow_move+pin_rlm | close | 1-3k bets | 126-153 | 45.2 | 2.7 | -2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 134-231 | 36.7 | -4.2 | -12.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 131-171 | 43.4 | 0.1 | -4.7 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 61-106 | 36.5 | -2.9 | -12.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 126-153 | 45.2 | 2.7 | -2.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 113-203 | 35.8 | -3.9 | -11.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 76-139 | 35.3 | -6.3 | -23.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 34-41 | 45.3 | -1.8 | 0.7 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.7 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 61-55 | 52.6 | -1.0 | -3.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 67-95 | 41.4 | -7.0 | -2.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 49-45 | 52.1 | -0.7 | -1.6 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-14 | 39.1 | -3.2 | -9.0 |  |
| consensus_gap+pin_value | close | 3k+ bets | 56-60 | 48.3 | 0.4 | -3.7 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 2.8 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 67-96 | 41.1 | -6.9 | -1.0 |  |
| follow_move+money_moving | close | 3k+ bets | 208-237 | 46.7 | -1.5 | -8.8 |  |
| follow_move+pin_move | close | 3k+ bets | 198-206 | 49.0 | -0.8 | -4.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 63-71 | 47.0 | 4.3 | 1.6 |  |
| follow_move+pin_value | close | 3k+ bets | 62-65 | 48.8 | -1.2 | -8.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 97-114 | 46.0 | 2.9 | -2.3 |  |
| follow_move+sharp_gap | close | 3k+ bets | 207-236 | 46.7 | -1.1 | -7.6 |  |
| money_moving+pin_move | close | 3k+ bets | 141-173 | 44.9 | -3.2 | -9.7 |  |
| money_moving+pin_rlm | close | 3k+ bets | 71-90 | 44.1 | 2.5 | -2.5 |  |
| money_moving+pin_value | close | 3k+ bets | 75-96 | 43.9 | -4.7 | -13.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 94-111 | 45.9 | 2.8 | -2.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 408-454 | 47.3 | -0.2 | -3.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 68-79 | 46.3 | 3.0 | 2.0 |  |
| pin_move+pin_value | close | 3k+ bets | 73-84 | 46.5 | -3.1 | -12.3 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 64-70 | 47.8 | 3.6 | 1.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 139-174 | 44.4 | -3.4 | -9.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-23 | 41.0 | -6.8 | -22.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 63-71 | 47.0 | 4.3 | 1.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 72-93 | 43.6 | 1.9 | -3.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-16 | 51.5 | 1.5 | -2.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 75-97 | 43.6 | -5.1 | -14.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 97-114 | 46.0 | 2.9 | -2.3 |  |
| follow_move+money_delta | close | 3k+ bets | 77-99 | 43.8 | -0.4 | -9.4 |  |
| money_level+money_moving | close | 3k+ bets | 260-250 | 51.0 | -1.1 | -5.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 254-247 | 50.7 | -1.2 | -5.3 |  |
| follow_move+money_level | close | 3k+ bets | 204-174 | 54.0 | -2.0 | -8.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 29-25 | 53.7 | 6.4 | 9.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 101-91 | 52.6 | -5.9 | -11.9 |  |
| money_level+pin_move | close | 3k+ bets | 117-123 | 48.8 | -5.6 | -12.6 |  |
| money_level+pin_value | close | 3k+ bets | 74-92 | 44.6 | -5.9 | -17.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.3 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 127-166 | 43.3 | 1.1 | -6.3 |  |
| money_delta+money_moving | close | 3k+ bets | 124-150 | 45.3 | 2.6 | 3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 57-79 | 41.9 | 1.2 | -7.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 72-100 | 41.9 | -0.1 | -10.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 69-99 | 41.1 | -0.9 | -11.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 21-32 | 39.6 | -0.7 | 12.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 37-59 | 38.5 | -2.8 | -16.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 122-147 | 45.4 | 2.7 | 3.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 73-89 | 45.1 | 2.0 | -2.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 36-51 | 41.4 | 0.9 | -7.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-26 | 42.2 | -7.4 | -19.7 |  |
| money_delta+money_level | close | 3k+ bets | 49-43 | 53.3 | 6.8 | 7.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 18-17 | 51.4 | 5.7 | 9.0 |  |
| money_delta+pin_value | close | 3k+ bets | 32-36 | 47.1 | -0.6 | -11.1 |  |
| money_delta+pin_move | close | 3k+ bets | 62-78 | 44.3 | -1.2 | -6.4 |  |
| money_delta+pin_rlm | close | 3k+ bets | 44-50 | 46.8 | 4.8 | 3.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 53-53 | 50.0 | 7.6 | 6.1 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.7 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 154-122 | 55.8 | 3.4 | -4.5 |  |
| money_level+sharp_gap | close | <1k bets | 159-123 | 56.4 | 3.6 | -4.5 |  |
| money_moving+sharp_gap | close | <1k bets | 226-234 | 49.1 | 1.6 | -5.6 |  |
| consensus_gap+money_level | close | <1k bets | 52-38 | 57.8 | -0.6 | -13.8 |  |
| consensus_gap+money_moving | close | <1k bets | 33-51 | 39.3 | -5.9 | -22.2 |  |
| consensus_gap+pin_move | close | <1k bets | 13-17 | 43.3 | -8.1 | -11.2 |  |
| consensus_gap+pin_value | close | <1k bets | 27-27 | 50.0 | 4.8 | 11.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 34-53 | 39.1 | -6.0 | -23.3 |  |
| money_level+pin_move | close | <1k bets | 69-61 | 53.1 | -0.1 | -4.9 |  |
| money_level+pin_value | close | <1k bets | 42-38 | 52.5 | 2.7 | -1.7 |  |
| money_moving+pin_move | close | <1k bets | 71-70 | 50.4 | 2.8 | 5.9 |  |
| money_moving+pin_value | close | <1k bets | 37-34 | 52.1 | 5.2 | 11.9 |  |
| pin_move+pin_value | close | <1k bets | 45-39 | 53.6 | 4.5 | 5.5 |  |
| pin_move+sharp_gap | close | <1k bets | 71-71 | 50.0 | 2.1 | 2.9 |  |
| pin_value+sharp_gap | close | <1k bets | 37-33 | 52.9 | 5.7 | 13.5 |  |
| follow_move+money_delta | close | <1k bets | 32-44 | 42.1 | -1.6 | -13.2 |  |
| follow_move+money_moving | close | <1k bets | 114-108 | 51.4 | 3.1 | -0.8 |  |
| follow_move+pin_move | close | <1k bets | 90-82 | 52.3 | 1.9 | 2.8 |  |
| follow_move+sharp_gap | close | <1k bets | 116-108 | 51.8 | 2.9 | -2.2 |  |
| money_delta+money_moving | close | <1k bets | 45-79 | 36.3 | -4.0 | -17.6 |  |
| money_delta+pin_move | close | <1k bets | 18-31 | 36.7 | -7.6 | -23.6 |  |
| money_delta+sharp_gap | close | <1k bets | 45-79 | 36.3 | -4.0 | -17.6 |  |
| follow_move+rlm_quiet | close | <1k bets | 62-86 | 41.9 | -0.4 | -9.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 55-57 | 49.1 | 6.0 | 4.8 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-25 | 40.5 | -0.2 | -11.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-33 | 43.1 | 1.3 | -9.1 |  |
| money_moving+rlm_quiet | close | <1k bets | 41-36 | 53.2 | 11.5 | 20.2 |  |
| money_moving+rlm_ratio | close | <1k bets | 55-57 | 49.1 | 6.0 | 4.8 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 33-31 | 51.6 | 10.7 | 16.8 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 40-36 | 52.6 | 10.5 | 16.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 55-57 | 49.1 | 6.0 | 4.8 |  |
| follow_move+money_level | close | <1k bets | 131-86 | 60.4 | 2.9 | -5.9 |  |
| consensus_gap+money_delta | close | <1k bets | 8-25 | 24.2 | -11.5 | -37.2 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 1.9 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 16-27 | 37.2 | -2.6 | -15.9 |  |
| money_moving+pin_rlm | close | <1k bets | 37-39 | 48.7 | 6.8 | 13.8 |  |
| pin_rlm+sharp_gap | close | <1k bets | 37-39 | 48.7 | 6.8 | 13.8 |  |
| money_delta+pin_value | close | <1k bets | 12-10 | 54.5 | 8.1 | 19.7 |  |
| consensus_gap+follow_move | close | <1k bets | 24-23 | 51.1 | -2.7 | -18.5 |  |
| follow_move+pin_rlm | close | <1k bets | 30-27 | 52.6 | 9.3 | 19.0 |  |
| follow_move+pin_value | close | <1k bets | 32-23 | 58.2 | 9.1 | 10.5 |  |
| pin_move+pin_rlm | close | <1k bets | 35-31 | 53.0 | 9.2 | 21.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 29-26 | 52.7 | 7.5 | 23.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 7.9 | 18.3 |  |
| pin_rlm+pin_value | close | <1k bets | 10-5 | 66.7 | 21.7 | 49.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 19-13 | 59.4 | 18.1 | 44.4 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 9.3 | 19.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 9-8 | 52.9 | 3.5 | 1.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 7-3 | 70.0 | 21.2 | 33.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -7.1 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-25 | 37.5 | -6.5 | -25.0 |  |
| money_level+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 0.2 | -10.3 |  |
| money_level+pin_rlm | close | <1k bets | 12-13 | 48.0 | 2.7 | -6.0 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-7 | 22.2 | -15.6 | -58.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 73-60 | 54.9 | 2.1 | 1.9 |  |
| consensus_gap+money_moving | close | pin $1-2k | 78-92 | 45.9 | -2.7 | -0.8 |  |
| consensus_gap+pin_move | close | pin $1-2k | 74-63 | 54.0 | 2.0 | 10.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-20 | 48.7 | 6.2 | 30.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 102-106 | 49.0 | 1.9 | 0.5 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 21-16 | 56.8 | 11.4 | 20.1 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 76-90 | 45.8 | -2.1 | 0.1 |  |
| follow_move+money_moving | close | pin $1-2k | 302-334 | 47.5 | -1.2 | -5.7 |  |
| follow_move+pin_move | close | pin $1-2k | 323-342 | 48.6 | -1.2 | -4.5 |  |
| follow_move+pin_rlm | close | pin $1-2k | 104-109 | 48.8 | 3.7 | 6.9 |  |
| follow_move+pin_value | close | pin $1-2k | 115-119 | 49.1 | -0.5 | -7.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 148-155 | 48.8 | 3.7 | 4.3 |  |
| follow_move+sharp_gap | close | pin $1-2k | 306-333 | 47.9 | -0.8 | -5.1 |  |
| money_moving+pin_move | close | pin $1-2k | 268-283 | 48.6 | -0.1 | -0.9 |  |
| money_moving+pin_rlm | close | pin $1-2k | 120-128 | 48.4 | 4.2 | 9.8 |  |
| money_moving+pin_value | close | pin $1-2k | 132-161 | 45.1 | -3.2 | -10.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 146-148 | 49.7 | 4.2 | 6.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 516-572 | 47.4 | -0.9 | -5.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 120-120 | 50.0 | 5.0 | 11.9 |  |
| pin_move+pin_value | close | pin $1-2k | 138-155 | 47.1 | -2.7 | -10.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 114-109 | 51.1 | 5.1 | 10.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 270-288 | 48.4 | -0.1 | -1.5 |  |
| pin_rlm+pin_value | close | pin $1-2k | 31-37 | 45.6 | -2.7 | -8.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 104-109 | 48.8 | 3.7 | 6.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 123-135 | 47.7 | 3.8 | 8.0 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 34-32 | 51.5 | 2.6 | -1.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 132-158 | 45.5 | -2.6 | -9.3 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 148-155 | 48.8 | 3.7 | 4.3 |  |
| follow_move+money_level | close | pin $1-2k | 299-269 | 52.6 | -1.2 | -7.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 60-50 | 54.5 | 6.7 | 6.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 347-352 | 49.6 | -1.7 | -8.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-16 | 40.7 | -1.7 | -6.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 140-198 | 41.4 | -2.5 | -9.2 |  |
| money_level+money_moving | close | pin $1-2k | 350-355 | 49.6 | -1.8 | -8.2 |  |
| consensus_gap+money_level | close | pin $1-2k | 113-90 | 55.7 | -1.0 | -4.2 |  |
| money_level+pin_value | close | pin $1-2k | 152-150 | 50.3 | 0.4 | -6.2 |  |
| money_level+pin_move | close | pin $1-2k | 242-228 | 51.5 | -1.0 | -5.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 84-107 | 44.0 | 0.3 | 1.1 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 100-122 | 45.0 | -0.1 | 0.9 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 51-71 | 41.8 | -1.7 | 1.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 68-91 | 42.8 | -0.2 | 0.8 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 85-108 | 44.0 | 0.3 | 0.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 42-37 | 53.2 | 6.8 | 4.7 |  |
| follow_move+money_delta | close | pin $1-2k | 110-124 | 47.0 | 1.3 | -4.8 |  |
| money_delta+money_moving | close | pin $1-2k | 145-170 | 46.0 | 2.0 | -0.7 |  |
| money_delta+pin_move | close | pin $1-2k | 103-107 | 49.0 | 2.6 | 1.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 69-81 | 46.0 | 2.9 | 0.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 80-88 | 47.6 | 3.1 | -1.7 |  |
| money_delta+sharp_gap | close | pin $1-2k | 145-168 | 46.3 | 2.3 | -0.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.7 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 64-57 | 52.9 | 5.1 | 3.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 25-29 | 46.3 | 4.8 | 19.6 |  |
| money_delta+pin_value | close | pin $1-2k | 61-56 | 52.1 | 4.3 | 6.9 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 43-74 | 36.8 | -6.5 | -21.2 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 26-45 | 36.6 | -12.2 | -29.2 |  |
| consensus_gap+follow_move | close | pin $2k+ | 62-53 | 53.9 | -1.5 | -9.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-37 | 28.8 | -7.9 | -42.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 128-97 | 56.9 | -5.6 | -11.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 71-106 | 40.1 | -7.7 | -10.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 60-60 | 50.0 | -1.7 | -5.7 |  |
| consensus_gap+pin_value | close | pin $2k+ | 70-79 | 47.0 | 1.9 | 2.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-18 | 21.7 | -14.1 | -52.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 72-110 | 39.6 | -8.4 | -10.8 |  |
| follow_move+money_delta | close | pin $2k+ | 64-97 | 39.8 | -0.6 | -15.8 |  |
| follow_move+money_level | close | pin $2k+ | 250-175 | 58.8 | 0.3 | -4.8 |  |
| follow_move+money_moving | close | pin $2k+ | 217-239 | 47.6 | 1.1 | -6.6 |  |
| follow_move+pin_move | close | pin $2k+ | 295-284 | 50.9 | 1.7 | -1.7 |  |
| follow_move+pin_value | close | pin $2k+ | 69-57 | 54.8 | 5.7 | 11.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 82-124 | 39.8 | 2.8 | -8.9 |  |
| follow_move+sharp_gap | close | pin $2k+ | 214-240 | 47.1 | 0.7 | -7.0 |  |
| money_delta+money_level | close | pin $2k+ | 43-38 | 53.1 | 8.9 | 8.9 |  |
| money_delta+money_moving | close | pin $2k+ | 117-173 | 40.3 | 1.5 | -9.0 |  |
| money_delta+pin_move | close | pin $2k+ | 63-100 | 38.7 | -3.0 | -16.9 |  |
| money_delta+pin_value | close | pin $2k+ | 31-42 | 42.5 | -2.9 | -19.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 40-67 | 37.4 | 0.7 | -17.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 115-172 | 40.1 | 1.2 | -9.5 |  |
| money_level+money_moving | close | pin $2k+ | 309-277 | 52.7 | 0.2 | -4.2 |  |
| money_level+pin_move | close | pin $2k+ | 196-160 | 55.1 | -0.5 | -4.1 |  |
| money_level+pin_value | close | pin $2k+ | 100-100 | 50.0 | 0.0 | -7.4 |  |
| money_level+rlm_ratio | close | pin $2k+ | 24-27 | 47.1 | 2.2 | -3.1 |  |
| money_level+sharp_gap | close | pin $2k+ | 305-280 | 52.1 | -0.3 | -4.7 |  |
| money_moving+pin_move | close | pin $2k+ | 198-221 | 47.3 | 0.9 | -3.8 |  |
| money_moving+pin_value | close | pin $2k+ | 103-120 | 46.2 | -0.7 | -3.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 82-122 | 40.2 | 3.2 | -8.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 456-519 | 46.8 | 0.5 | -4.0 |  |
| pin_move+pin_value | close | pin $2k+ | 98-90 | 52.1 | 3.0 | -0.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 65-88 | 42.5 | 4.5 | -1.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 197-224 | 46.8 | 0.5 | -4.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-10 | 54.5 | 7.9 | 5.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 103-124 | 45.4 | -1.7 | -5.0 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 82-124 | 39.8 | 2.8 | -8.9 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 11-33 | 25.0 | -9.4 | -26.7 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -3.2 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 66-100 | 39.8 | 3.8 | -7.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 139-176 | 44.1 | 5.9 | 2.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 87-139 | 38.5 | 2.9 | -3.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 67-102 | 39.6 | 3.8 | -7.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 75-99 | 43.1 | 5.9 | 2.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 97-121 | 44.5 | 4.9 | 1.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 43-77 | 35.8 | 2.7 | -11.7 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 66-100 | 39.8 | 3.8 | -7.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 87-141 | 38.2 | 2.5 | -4.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 51-87 | 37.0 | 3.6 | -10.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 66-103 | 39.1 | 3.1 | -9.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 46-82 | 35.9 | 0.3 | -12.9 |  |
| money_level+pin_rlm | close | pin $2k+ | 23-20 | 53.5 | 10.1 | 9.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 17-21 | 44.7 | 2.9 | 11.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 39-64 | 37.9 | 0.4 | -18.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-15 | 50.0 | 4.8 | 28.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 46-56 | 45.1 | -4.1 | -13.4 |  |
| money_level+money_moving | close | pin limit <$1k | 121-127 | 48.8 | -1.1 | -6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 116-121 | 48.9 | -1.0 | -6.4 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 191-204 | 48.4 | -1.1 | -5.2 |  |
| consensus_gap+money_level | close | pin limit <$1k | 39-34 | 53.4 | 2.6 | -0.8 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 25-19 | 56.8 | 7.7 | 17.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 54-47 | 53.5 | 3.8 | 5.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 121-131 | 48.0 | -1.5 | -7.9 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 125-130 | 49.0 | -0.5 | -6.0 |  |
| money_level+pin_move | close | pin limit <$1k | 90-84 | 51.7 | 1.7 | -1.4 |  |
| money_level+pin_value | close | pin limit <$1k | 88-67 | 56.8 | 6.4 | 7.4 |  |
| pin_move+pin_value | close | pin limit <$1k | 74-55 | 57.4 | 7.4 | 12.5 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 29-16 | 64.4 | 14.8 | 19.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 33-31 | 51.6 | 2.6 | 4.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 35-33 | 51.5 | 2.4 | 3.9 |  |
| follow_move+money_level | close | pin limit <$1k | 99-98 | 50.3 | -0.0 | -4.7 |  |
| follow_move+pin_move | close | pin limit <$1k | 107-111 | 49.1 | -0.5 | -6.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 63-47 | 57.3 | 7.4 | 8.7 |  |
| money_moving+pin_move | close | pin limit <$1k | 101-105 | 49.0 | -0.4 | -4.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 73-59 | 55.3 | 5.6 | 8.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 102-105 | 49.3 | -0.2 | -3.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 74-64 | 53.6 | 3.9 | 5.0 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 74-75 | 49.7 | 0.4 | -4.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 48-47 | 50.5 | 1.4 | -2.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 65-71 | 47.8 | -1.4 | -5.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 11-9 | 55.0 | 7.4 | 26.3 |  |
| money_delta+money_level | close | pin limit <$1k | 28-31 | 47.5 | -2.1 | -9.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 27-13 | 67.5 | 18.2 | 39.4 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 64-69 | 48.1 | -1.0 | -4.5 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 40-47 | 46.0 | -2.9 | -6.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.8 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 33-29 | 53.2 | 4.7 | 9.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 59-50 | 54.1 | 5.4 | 12.0 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 61-52 | 54.0 | 5.0 | 7.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-10 | 72.2 | 23.2 | 50.2 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 62-52 | 54.4 | 5.6 | 12.1 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.8 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 21-15 | 58.3 | 8.8 | 11.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 18-23 | 43.9 | -4.6 | -15.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 36-43 | 45.6 | -3.5 | -12.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 49-42 | 53.8 | 4.8 | 3.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 76-64 | 54.3 | 5.2 | 4.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-37 | 50.7 | 1.7 | -2.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 42-46 | 47.7 | -1.3 | -8.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 71-61 | 53.8 | 4.7 | 3.7 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 49-43 | 53.3 | 4.2 | 2.4 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 22-22 | 50.0 | 1.4 | -3.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 49-42 | 53.8 | 4.8 | 3.5 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 41-37 | 52.6 | 3.6 | 1.0 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 76-64 | 54.3 | 5.2 | 4.6 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 7.3 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-24 | 54.7 | 5.6 | 6.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 22-13 | 62.9 | 13.3 | 20.3 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.8 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.7 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.9 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 59-68 | 46.5 | 9.9 | 26.2 | 0.66 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.5 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.5 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.3 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.3 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.3 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.1 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.9 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.5 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -43.0 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.7 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 872-766 | 53.2 | 2.7 | -2.0 | 0.16 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 63-63 | 50.0 | 0.4 | -4.9 | -0.14 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 37-30 | 55.2 | 16.4 | 52.4 | 0.56 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.6 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.7 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.3 | 59.7 | 0.33 |
| money_level | early | <1k bets | 232-161 | 59.0 | 0.2 | -7.1 | -0.31 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.6 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.9 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.1 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.8 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 191-169 | 53.1 | 3.8 | 6.0 | 0.26 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.7 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.4 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.6 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.0 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 142-119 | 54.4 | 4.1 | 4.6 | 0.21 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.7 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.3 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.4 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.3 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 61-64 | 48.8 | -0.5 | -7.7 | 0.11 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.3 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.3 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 56-44 | 56.0 | 6.0 | 6.0 | 0.05 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.3 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.1 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 414-464 | 47.2 | -3.0 | -10.6 | 0.45 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -2.0 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 27-39 | 40.9 | -9.6 | -17.6 | 0.22 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.3 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.0 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.9 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.6 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.3 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.4 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.0 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.9 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.6 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.5 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.6 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.0 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.9 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.8 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.6 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.2 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.7 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.3 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.4 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.2 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.3 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.7 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.5 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.5 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.3 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.3 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.3 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.0 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.3 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.3 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.9 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.7 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 63-62 | 50.4 | -3.1 | -5.8 | 1.17 |
| consensus_gap+money_level | early | <1k bets | 56-41 | 57.7 | -5.6 | -10.8 | -0.16 |
| consensus_gap+sharp_gap | early | <1k bets | 41-57 | 41.8 | -8.4 | -10.5 | 0.5 |
| follow_move+money_level | early | <1k bets | 112-53 | 67.9 | 8.1 | 0.8 | -0.02 |
| follow_move+sharp_gap | early | <1k bets | 97-55 | 63.8 | 14.4 | 28.3 | 0.5 |
| money_level+sharp_gap | early | <1k bets | 130-88 | 59.6 | 3.4 | -2.7 | -0.05 |
| follow_move+money_moving | early | <1k bets | 70-45 | 60.9 | 10.1 | 26.7 | 0.46 |
| money_level+money_moving | early | <1k bets | 82-53 | 60.7 | 3.4 | -2.1 | -0.1 |
| money_moving+sharp_gap | early | <1k bets | 87-72 | 54.7 | 6.3 | 13.9 | 0.36 |
| consensus_gap+money_moving | early | <1k bets | 23-26 | 46.9 | -3.4 | -6.0 | 0.67 |
| follow_move+pin_value | early | <1k bets | 19-18 | 51.4 | 1.5 | -3.3 | -0.25 |
| follow_move+rlm_quiet | early | <1k bets | 59-68 | 46.5 | 9.9 | 26.2 | 0.66 |
| money_moving+rlm_quiet | early | <1k bets | 22-21 | 51.2 | 13.6 | 64.9 | 0.77 |
| rlm_quiet+sharp_gap | early | <1k bets | 29-24 | 54.7 | 16.9 | 60.8 | 0.45 |
| follow_move+rlm_ratio | early | <1k bets | 37-30 | 55.2 | 16.4 | 52.4 | 0.56 |
| rlm_quiet+rlm_ratio | early | <1k bets | 26-18 | 59.1 | 21.8 | 80.6 | 0.33 |
| rlm_ratio+sharp_gap | early | <1k bets | 37-30 | 55.2 | 16.4 | 52.4 | 0.56 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.2 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.8 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 24-26 | 48.0 | 0.3 | -9.9 | 0.27 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -43.9 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.7 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.9 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.4 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -10.0 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 5-6 | 45.5 | 9.0 | 72.6 | 1.1 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.3 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.5 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.5 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.5 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.1 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.7 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.3 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.2 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 1.9 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 20-12 | 62.5 | 22.5 | 103.1 | 0.98 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 8.1 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.5 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.7 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.3 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.5 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.8 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.7 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.1 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.7 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.5 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -39.9 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -1.0 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.5 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 3.0 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.7 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.5 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.7 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -10.1 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -10.1 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -10.8 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.2 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.1 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.3 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.1 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.6 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.4 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.7 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.2 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -4.1 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.1 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.5 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.1 | -1.0 | 0.75 |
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
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.4 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.9 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.6 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.3 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.3 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.3 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.3 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.3 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.2 | -100.0 | 0.65 |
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
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.5 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 27-20 | 57.4 | 7.9 | 7.0 | 0.16 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.8 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.7 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.7 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.1 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.2 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 22-20 | 52.4 | 3.1 | -1.3 | 0.35 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.1 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.8 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 20-17 | 54.1 | 4.6 | 2.2 | -0.27 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.7 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.6 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 46.2 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.3 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.6 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.1 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.0 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.5 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.0 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.0 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.3 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.6 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.2 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.1 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.5 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.1 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.6 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -17.0 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.5 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 20.9 | -3.7 | 0.25 |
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
| rlm_quiet | close | 1-3k bets | 150-221 | 40.4 | -1.8 | -8.0 |  |
| rlm_quiet | close | 3k+ bets | 83-106 | 43.9 | 1.6 | -5.3 |  |
| rlm_quiet | close | <1k bets | 40-58 | 40.8 | -2.3 | -11.6 |  |
| rlm_quiet | close | pin $1-2k | 94-117 | 44.5 | 0.2 | -4.2 |  |
| rlm_quiet | close | pin $2k+ | 86-113 | 43.2 | 3.9 | 4.8 |  |
| rlm_quiet | close | pin limit <$1k | 38-39 | 49.4 | 1.1 | -4.8 |  |
| pin_move | close | 1-3k bets | 304-289 | 51.3 | 2.5 | 1.5 |  |
| pin_move | close | 3k+ bets | 136-150 | 47.6 | -2.4 | -6.3 |  |
| pin_move | close | <1k bets | 65-53 | 55.1 | 5.3 | 11.0 |  |
| pin_move | close | pin $1-2k | 231-218 | 51.4 | 2.1 | 2.1 |  |
| pin_move | close | pin $2k+ | 205-205 | 50.0 | 0.9 | 0.0 |  |
| pin_move | close | pin limit <$1k | 69-72 | 48.9 | -0.7 | -6.4 |  |
| money_delta | close | 1-3k bets | 145-193 | 42.9 | -0.1 | -9.3 |  |
| money_delta | close | 3k+ bets | 81-87 | 48.2 | 4.3 | 2.0 |  |
| money_delta | close | <1k bets | 24-43 | 35.8 | -7.4 | -14.1 |  |
| money_delta | close | pin $1-2k | 95-104 | 47.7 | 2.6 | -1.0 |  |
| money_delta | close | pin $2k+ | 74-108 | 40.7 | 0.0 | -9.5 |  |
| money_delta | close | pin limit <$1k | 31-32 | 49.2 | 1.0 | -5.6 |  |
| pin_rlm | close | 1-3k bets | 76-102 | 42.7 | 1.8 | -6.2 |  |
| pin_rlm | close | 3k+ bets | 40-47 | 46.0 | 4.5 | 2.4 |  |
| pin_rlm | close | <1k bets | 16-18 | 47.1 | 3.8 | 17.3 |  |
| pin_rlm | close | pin $1-2k | 62-69 | 47.3 | 3.6 | 5.2 |  |
| pin_rlm | close | pin $2k+ | 49-75 | 39.5 | 3.1 | -5.0 |  |
| pin_rlm | close | pin limit <$1k | 21-23 | 47.7 | -0.4 | -8.3 |  |
| follow_move | close | 1-3k bets | 438-464 | 48.6 | -0.6 | -5.9 |  |
| follow_move | close | 3k+ bets | 198-210 | 48.5 | -0.9 | -7.5 |  |
| follow_move | close | <1k bets | 114-107 | 51.6 | 1.8 | -4.3 |  |
| follow_move | close | pin $1-2k | 255-256 | 49.9 | 0.6 | -3.3 |  |
| follow_move | close | pin $2k+ | 239-241 | 49.8 | 0.5 | -2.4 |  |
| follow_move | close | pin limit <$1k | 89-88 | 50.3 | 0.6 | -4.2 |  |
| rlm_ratio | close | 1-3k bets | 113-156 | 42.0 | 0.4 | -6.2 |  |
| rlm_ratio | close | 3k+ bets | 49-70 | 41.2 | -0.8 | -13.2 |  |
| rlm_ratio | close | <1k bets | 29-31 | 48.3 | 5.1 | 8.3 |  |
| rlm_ratio | close | pin $1-2k | 78-82 | 48.8 | 4.7 | 5.8 |  |
| rlm_ratio | close | pin $2k+ | 44-71 | 38.3 | 1.7 | -10.0 |  |
| rlm_ratio | close | pin limit <$1k | 32-30 | 51.6 | 3.4 | -0.9 |  |
| money_level | close | 1-3k bets | 578-431 | 57.3 | 2.2 | -2.3 |  |
| money_level | close | 3k+ bets | 245-230 | 51.6 | -3.1 | -10.1 |  |
| money_level | close | <1k bets | 148-88 | 62.7 | 7.2 | 1.4 |  |
| money_level | close | pin $1-2k | 292-278 | 51.2 | -2.3 | -9.5 |  |
| money_level | close | pin $2k+ | 301-234 | 56.3 | -0.2 | -5.7 |  |
| money_level | close | pin limit <$1k | 100-92 | 52.1 | 0.8 | -1.4 |  |
| sharp_gap | close | 1-3k bets | 451-508 | 47.0 | -0.7 | -7.9 |  |
| sharp_gap | close | 3k+ bets | 207-249 | 45.4 | -2.2 | -9.7 |  |
| sharp_gap | close | <1k bets | 120-102 | 54.1 | 6.2 | 3.5 |  |
| sharp_gap | close | pin $1-2k | 257-285 | 47.4 | -0.4 | -5.3 |  |
| sharp_gap | close | pin $2k+ | 238-275 | 46.4 | -0.1 | -6.3 |  |
| sharp_gap | close | pin limit <$1k | 88-94 | 48.4 | -1.2 | -7.6 |  |
| money_moving | close | 1-3k bets | 461-503 | 47.8 | -0.0 | -6.5 |  |
| money_moving | close | 3k+ bets | 211-246 | 46.2 | -1.8 | -9.0 |  |
| money_moving | close | <1k bets | 118-101 | 53.9 | 6.2 | 3.9 |  |
| money_moving | close | pin $1-2k | 261-282 | 48.1 | 0.0 | -4.4 |  |
| money_moving | close | pin $2k+ | 243-271 | 47.3 | 0.8 | -4.9 |  |
| money_moving | close | pin limit <$1k | 92-95 | 49.2 | -0.4 | -6.0 |  |
| pin_value | close | 1-3k bets | 221-187 | 54.2 | 4.5 | 5.9 |  |
| pin_value | close | 3k+ bets | 70-94 | 42.7 | -7.2 | -19.4 |  |
| pin_value | close | <1k bets | 42-42 | 50.0 | 1.2 | -1.2 |  |
| pin_value | close | pin $1-2k | 159-154 | 50.8 | 1.3 | -0.9 |  |
| pin_value | close | pin $2k+ | 102-108 | 48.6 | -0.7 | -4.3 |  |
| pin_value | close | pin limit <$1k | 74-62 | 54.4 | 4.0 | 3.4 |  |
| consensus_gap | close | 1-3k bets | 161-130 | 55.3 | 2.6 | -0.9 |  |
| consensus_gap | close | 3k+ bets | 78-79 | 49.7 | -6.1 | -15.6 |  |
| consensus_gap | close | <1k bets | 45-32 | 58.4 | 5.9 | -3.3 |  |
| consensus_gap | close | pin $1-2k | 78-63 | 55.3 | 2.4 | 5.5 |  |
| consensus_gap | close | pin $2k+ | 107-82 | 56.6 | -0.7 | -3.2 |  |
| consensus_gap | close | pin limit <$1k | 22-19 | 53.7 | 4.3 | 2.0 |  |
| follow_move+pin_move | close | 1-3k bets | 214-222 | 49.1 | 0.5 | -2.9 |  |
| money_delta+money_moving | close | 1-3k bets | 109-159 | 40.7 | -0.8 | -11.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 109-158 | 40.8 | -0.7 | -11.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 445-494 | 47.4 | -0.3 | -6.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 105-60 | 63.6 | 4.2 | 1.5 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 150-221 | 40.4 | -1.8 | -8.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 79-103 | 43.4 | 0.4 | -3.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 49-37 | 57.0 | 5.9 | 3.1 |  |
| follow_move+money_level | close | 1-3k bets | 223-172 | 56.5 | 1.5 | -2.3 |  |
| money_level+money_moving | close | 1-3k bets | 308-260 | 54.2 | 2.0 | -2.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 300-260 | 53.6 | 1.5 | -3.3 |  |
| consensus_gap+money_moving | close | 1-3k bets | 57-60 | 48.7 | -0.5 | -5.4 |  |
| consensus_gap+pin_move | close | 1-3k bets | 44-27 | 62.0 | 11.6 | 24.4 |  |
| consensus_gap+pin_value | close | 1-3k bets | 56-45 | 55.4 | 6.6 | 9.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 57-62 | 47.9 | -1.2 | -7.1 |  |
| follow_move+money_moving | close | 1-3k bets | 234-268 | 46.6 | -0.7 | -6.3 |  |
| follow_move+pin_value | close | 1-3k bets | 79-58 | 57.7 | 7.0 | 16.0 |  |
| follow_move+sharp_gap | close | 1-3k bets | 234-271 | 46.3 | -0.9 | -6.9 |  |
| money_level+pin_move | close | 1-3k bets | 149-112 | 57.1 | 4.2 | 3.6 |  |
| money_level+pin_value | close | 1-3k bets | 113-87 | 56.5 | 5.8 | 5.2 |  |
| money_moving+pin_move | close | 1-3k bets | 163-156 | 51.1 | 4.0 | 2.6 |  |
| money_moving+pin_value | close | 1-3k bets | 96-88 | 52.2 | 3.2 | 1.3 |  |
| pin_move+pin_value | close | 1-3k bets | 93-79 | 54.1 | 3.6 | 2.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 160-162 | 49.7 | 2.8 | -0.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 95-91 | 51.1 | 2.0 | -0.9 |  |
| follow_move+money_delta | close | 1-3k bets | 81-116 | 41.1 | -1.8 | -13.6 |  |
| money_delta+pin_move | close | 1-3k bets | 56-65 | 46.3 | 3.6 | -8.2 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 45-86 | 34.4 | -6.4 | -24.2 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 113-156 | 42.0 | 0.4 | -6.2 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 79-128 | 38.2 | -2.4 | -9.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 112-150 | 42.7 | 1.1 | -4.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 63-115 | 35.4 | -4.2 | -13.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 78-131 | 37.3 | -3.3 | -12.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 113-156 | 42.0 | 0.4 | -6.2 |  |
| money_delta+money_level | close | 1-3k bets | 39-30 | 56.5 | 10.4 | 11.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-18 | 35.7 | -3.1 | -24.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 12-12 | 50.0 | 10.1 | 4.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 57-93 | 38.0 | -2.7 | -17.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 8-10 | 44.4 | 3.8 | -2.0 |  |
| money_level+pin_rlm | close | 1-3k bets | 21-17 | 55.3 | 10.3 | 8.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 76-97 | 43.9 | 2.9 | -3.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 76-102 | 42.7 | 1.8 | -6.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 38-32 | 54.3 | 8.4 | 6.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 13-15 | 46.4 | 7.5 | 11.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 64-81 | 44.1 | 3.2 | -1.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 39-61 | 39.0 | -0.5 | -21.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 74-83 | 47.1 | 5.3 | 3.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 67-75 | 47.2 | 5.1 | 4.3 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 37-64 | 36.6 | -2.8 | -10.7 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 64-81 | 44.1 | 3.2 | -1.4 |  |
| money_delta+pin_value | close | 1-3k bets | 31-20 | 60.8 | 14.4 | 27.1 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 20-21 | 48.8 | 0.8 | 17.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 19-14 | 57.6 | 9.4 | 10.1 |  |
| pin_rlm+pin_value | close | 1-3k bets | 19-16 | 54.3 | 7.4 | 4.4 |  |
| money_level+money_moving | close | 3k+ bets | 118-129 | 47.8 | -4.4 | -11.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 113-129 | 46.7 | -5.2 | -12.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 206-244 | 45.8 | -1.9 | -9.1 |  |
| follow_move+money_delta | close | 3k+ bets | 39-52 | 42.9 | -0.7 | -11.5 |  |
| follow_move+money_level | close | 3k+ bets | 85-84 | 50.3 | -5.6 | -15.6 |  |
| follow_move+money_moving | close | 3k+ bets | 107-131 | 45.0 | -2.7 | -12.9 |  |
| follow_move+pin_move | close | 3k+ bets | 106-116 | 47.7 | -2.0 | -7.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 33-40 | 45.2 | 3.8 | -4.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 49-70 | 41.2 | -0.8 | -13.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 104-131 | 44.3 | -3.0 | -12.6 |  |
| money_delta+money_level | close | 3k+ bets | 18-21 | 46.2 | -0.8 | -7.6 |  |
| money_delta+money_moving | close | 3k+ bets | 64-67 | 48.9 | 5.7 | 5.0 |  |
| money_delta+pin_move | close | 3k+ bets | 27-36 | 42.9 | -2.9 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 23-23 | 50.0 | 7.7 | 14.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 25-29 | 46.3 | 5.4 | -2.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 64-67 | 48.9 | 5.7 | 5.0 |  |
| money_level+pin_move | close | 3k+ bets | 51-62 | 45.1 | -10.4 | -21.7 |  |
| money_level+pin_rlm | close | 3k+ bets | 3-8 | 27.3 | -19.7 | -46.7 |  |
| money_level+rlm_ratio | close | 3k+ bets | 6-13 | 31.6 | -15.7 | -39.2 |  |
| money_moving+pin_move | close | 3k+ bets | 70-90 | 43.8 | -4.6 | -11.2 |  |
| money_moving+pin_rlm | close | 3k+ bets | 40-45 | 47.1 | 5.6 | 4.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 48-69 | 41.0 | -1.0 | -14.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 37-39 | 48.7 | 5.8 | 7.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 31-38 | 44.9 | 2.1 | -6.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 68-91 | 42.8 | -5.3 | -12.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 33-40 | 45.2 | 3.8 | -4.1 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 40-47 | 46.0 | 4.5 | 2.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 49-70 | 41.2 | -0.8 | -13.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 57-47 | 54.8 | -4.8 | -10.7 |  |
| consensus_gap+money_moving | close | 3k+ bets | 34-43 | 44.2 | -8.2 | -20.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 33-44 | 42.9 | -9.0 | -21.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 83-106 | 43.9 | 1.6 | -5.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 47-59 | 44.3 | 1.4 | -3.6 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 27-35 | 43.5 | 2.3 | -7.1 |  |
| money_level+pin_value | close | 3k+ bets | 29-49 | 37.2 | -13.9 | -30.3 |  |
| money_moving+pin_value | close | 3k+ bets | 35-47 | 42.7 | -7.2 | -19.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 35-49 | 41.7 | -8.5 | -21.6 |  |
| consensus_gap+follow_move | close | 3k+ bets | 31-28 | 52.5 | -3.9 | -10.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-27 | 43.8 | -5.9 | -17.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 48-68 | 41.4 | -0.9 | -13.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 49-68 | 41.9 | -0.3 | -12.0 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 25-34 | 42.4 | 2.2 | -8.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 38-55 | 40.9 | 0.1 | -12.1 |  |
| pin_move+pin_value | close | 3k+ bets | 40-44 | 47.6 | -2.6 | -10.0 |  |
| follow_move+pin_value | close | 3k+ bets | 29-32 | 47.5 | -2.9 | -10.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 9-9 | 50.0 | 7.2 | 0.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 27-26 | 50.9 | -3.5 | -9.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 1.3 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 14-17 | 45.2 | -4.5 | -14.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-14 | 46.2 | -3.5 | -12.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-8 | 42.9 | -1.0 | -18.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.2 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-8 | 55.6 | 6.5 | 5.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-6 | 57.1 | 8.0 | 8.9 |  |
| consensus_gap+money_level | close | <1k bets | 34-11 | 75.6 | 15.5 | 11.8 |  |
| consensus_gap+money_moving | close | <1k bets | 16-11 | 59.3 | 8.5 | 4.6 |  |
| consensus_gap+pin_value | close | <1k bets | 13-13 | 50.0 | 2.4 | 7.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-12 | 58.6 | 8.0 | 2.2 |  |
| follow_move+pin_move | close | <1k bets | 48-40 | 54.5 | 4.6 | 12.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 40-58 | 40.8 | -2.3 | -11.6 |  |
| money_level+money_moving | close | <1k bets | 78-45 | 63.4 | 10.9 | 7.9 |  |
| money_level+pin_value | close | <1k bets | 24-21 | 53.3 | 3.9 | 0.2 |  |
| money_level+sharp_gap | close | <1k bets | 80-46 | 63.5 | 10.6 | 7.1 |  |
| money_moving+pin_value | close | <1k bets | 20-18 | 52.6 | 4.9 | 9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 116-99 | 54.0 | 6.4 | 4.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 19-16 | 54.3 | 8.5 | 31.4 |  |
| pin_value+sharp_gap | close | <1k bets | 20-18 | 52.6 | 4.9 | 9.3 |  |
| follow_move+money_moving | close | <1k bets | 60-45 | 57.1 | 9.9 | 13.6 |  |
| follow_move+sharp_gap | close | <1k bets | 60-45 | 57.1 | 9.6 | 13.7 |  |
| money_level+pin_move | close | <1k bets | 35-26 | 57.4 | 5.0 | 4.8 |  |
| money_moving+rlm_quiet | close | <1k bets | 27-24 | 52.9 | 10.7 | 20.2 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 27-23 | 54.0 | 11.6 | 22.6 |  |
| follow_move+money_delta | close | <1k bets | 14-24 | 36.8 | -8.1 | -23.1 |  |
| follow_move+pin_rlm | close | <1k bets | 14-16 | 46.7 | 2.8 | 20.5 |  |
| follow_move+pin_value | close | <1k bets | 14-11 | 56.0 | 6.7 | 6.5 |  |
| follow_move+rlm_ratio | close | <1k bets | 29-31 | 48.3 | 5.1 | 8.3 |  |
| money_delta+money_moving | close | <1k bets | 18-33 | 35.3 | -5.3 | -9.7 |  |
| money_delta+pin_move | close | <1k bets | 5-14 | 26.3 | -18.7 | -36.4 |  |
| money_delta+pin_rlm | close | <1k bets | 4-13 | 23.5 | -17.9 | -39.9 |  |
| money_delta+pin_value | close | <1k bets | 6-2 | 75.0 | 28.7 | 88.1 |  |
| money_delta+rlm_quiet | close | <1k bets | 9-15 | 37.5 | -4.4 | -17.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 9-18 | 33.3 | -8.7 | -26.8 |  |
| money_delta+sharp_gap | close | <1k bets | 18-33 | 35.3 | -5.3 | -9.7 |  |
| money_moving+pin_move | close | <1k bets | 35-29 | 54.7 | 7.3 | 18.0 |  |
| money_moving+pin_rlm | close | <1k bets | 16-18 | 47.1 | 3.8 | 17.3 |  |
| money_moving+rlm_ratio | close | <1k bets | 29-31 | 48.3 | 5.1 | 8.3 |  |
| pin_move+pin_rlm | close | <1k bets | 16-15 | 51.6 | 7.2 | 28.7 |  |
| pin_move+pin_value | close | <1k bets | 20-19 | 51.3 | 1.5 | -3.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 14-14 | 50.0 | 5.3 | 29.1 |  |
| pin_move+sharp_gap | close | <1k bets | 35-29 | 54.7 | 7.3 | 18.0 |  |
| pin_rlm+pin_value | close | <1k bets | 5-2 | 71.4 | 23.6 | 36.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 12-8 | 60.0 | 18.8 | 61.6 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 14-16 | 46.7 | 2.8 | 20.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 16-18 | 47.1 | 3.8 | 17.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 6-4 | 60.0 | 11.1 | 15.3 |  |
| pin_value+rlm_ratio | close | <1k bets | 3-2 | 60.0 | 11.8 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 23-21 | 52.3 | 10.6 | 21.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 29-31 | 48.3 | 5.1 | 8.3 |  |
| consensus_gap+follow_move | close | <1k bets | 15-3 | 83.3 | 24.6 | 34.5 |  |
| consensus_gap+pin_move | close | <1k bets | 7-4 | 63.6 | 10.2 | 15.1 |  |
| follow_move+money_level | close | <1k bets | 56-27 | 67.5 | 10.4 | 9.0 |  |
| money_delta+money_level | close | <1k bets | 3-8 | 27.3 | -17.8 | -41.3 |  |
| money_level+pin_rlm | close | <1k bets | 3-7 | 30.0 | -18.8 | -43.5 |  |
| money_level+rlm_ratio | close | <1k bets | 5-8 | 38.5 | -8.9 | -27.2 |  |
| consensus_gap+money_delta | close | <1k bets | 4-3 | 57.1 | 13.1 | 58.7 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 51.8 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-2 | 50.0 | 10.1 | -5.5 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 54.5 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 68-78 | 46.6 | 3.2 | -0.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 68-78 | 46.6 | 3.2 | -0.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 253-276 | 47.8 | -0.1 | -4.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 32-14 | 69.6 | 15.6 | 23.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 50-34 | 59.5 | 2.7 | -1.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 25-28 | 47.2 | -1.6 | 4.8 |  |
| consensus_gap+pin_move | close | pin $1-2k | 32-20 | 61.5 | 10.0 | 20.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 37-36 | 50.7 | 2.0 | 7.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 25-28 | 47.2 | -1.6 | 5.4 |  |
| follow_move+money_level | close | pin $1-2k | 121-100 | 54.8 | 1.1 | -2.4 |  |
| follow_move+money_moving | close | pin $1-2k | 150-147 | 50.5 | 2.8 | 1.5 |  |
| follow_move+pin_move | close | pin $1-2k | 159-170 | 48.3 | -0.7 | -2.7 |  |
| follow_move+pin_value | close | pin $1-2k | 59-52 | 53.2 | 3.2 | 0.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 151-149 | 50.3 | 2.5 | 1.2 |  |
| money_level+money_moving | close | pin $1-2k | 154-159 | 49.2 | -2.0 | -9.5 |  |
| money_level+pin_move | close | pin $1-2k | 100-95 | 51.3 | -1.2 | -5.6 |  |
| money_level+pin_value | close | pin $1-2k | 78-73 | 51.7 | 1.4 | -4.0 |  |
| money_level+sharp_gap | close | pin $1-2k | 150-160 | 48.4 | -2.6 | -10.6 |  |
| money_moving+pin_move | close | pin $1-2k | 124-120 | 50.8 | 2.7 | 3.8 |  |
| money_moving+pin_value | close | pin $1-2k | 67-64 | 51.1 | 2.6 | 3.4 |  |
| pin_move+pin_value | close | pin $1-2k | 68-68 | 50.0 | -0.1 | -5.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 123-126 | 49.4 | 1.6 | 1.2 |  |
| pin_value+sharp_gap | close | pin $1-2k | 67-64 | 51.1 | 2.6 | 3.4 |  |
| follow_move+money_delta | close | pin $1-2k | 56-67 | 45.5 | 0.3 | -9.6 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 94-117 | 44.5 | 0.2 | -4.2 |  |
| money_delta+pin_move | close | pin $1-2k | 45-44 | 50.6 | 5.5 | 1.1 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 31-49 | 38.8 | -4.8 | -21.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 67-76 | 46.9 | 1.8 | 3.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 55-59 | 48.2 | 4.0 | 9.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 78-82 | 48.8 | 4.7 | 5.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 62-60 | 50.8 | 6.2 | 12.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 57-55 | 50.9 | 6.0 | 14.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 36-45 | 44.4 | 1.3 | 7.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 55-59 | 48.2 | 4.0 | 9.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 62-69 | 47.3 | 3.6 | 5.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 48-59 | 44.9 | 2.0 | 3.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 61-68 | 47.3 | 3.7 | 5.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 78-82 | 48.8 | 4.7 | 5.8 |  |
| money_delta+money_level | close | pin $1-2k | 22-20 | 52.4 | 5.4 | 2.1 |  |
| money_delta+pin_rlm | close | pin $1-2k | 32-39 | 45.1 | 2.6 | -8.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 38-47 | 44.7 | 1.5 | -9.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 13-14 | 48.1 | 2.4 | -4.9 |  |
| money_level+rlm_ratio | close | pin $1-2k | 20-17 | 54.1 | 7.6 | 4.9 |  |
| money_moving+pin_rlm | close | pin $1-2k | 62-64 | 49.2 | 5.2 | 9.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 78-78 | 50.0 | 5.7 | 8.5 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 61-68 | 47.3 | 3.8 | 5.4 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-5 | 61.5 | 18.5 | 20.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 18-23 | 43.9 | -4.3 | -14.9 |  |
| money_delta+pin_value | close | pin $1-2k | 24-14 | 63.2 | 17.0 | 45.1 |  |
| consensus_gap+money_delta | close | pin $1-2k | 9-4 | 69.2 | 28.6 | 106.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 7-2 | 77.8 | 34.0 | 54.8 |  |
| pin_rlm+pin_value | close | pin $1-2k | 16-12 | 57.1 | 9.0 | 10.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 16-11 | 59.3 | 11.5 | 13.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-2 | 75.0 | 28.9 | 50.3 |  |
| follow_move+pin_move | close | pin $2k+ | 162-160 | 50.3 | 1.3 | -1.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 74-51 | 59.2 | -2.9 | -8.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 86-113 | 43.2 | 3.9 | 4.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 62-80 | 43.7 | 3.4 | 2.1 |  |
| money_level+money_moving | close | pin $2k+ | 159-144 | 52.5 | 0.3 | -4.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 155-146 | 51.5 | -0.6 | -5.7 |  |
| money_moving+sharp_gap | close | pin $2k+ | 238-270 | 46.9 | 0.4 | -5.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 36-33 | 52.2 | 3.4 | -2.2 |  |
| follow_move+money_level | close | pin $2k+ | 111-87 | 56.1 | -1.8 | -8.0 |  |
| follow_move+money_moving | close | pin $2k+ | 110-135 | 44.9 | -0.9 | -9.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 106-135 | 44.0 | -1.7 | -10.7 |  |
| money_level+pin_move | close | pin $2k+ | 95-71 | 57.2 | 1.1 | -2.0 |  |
| money_moving+pin_move | close | pin $2k+ | 102-114 | 47.2 | 1.1 | -2.2 |  |
| pin_move+sharp_gap | close | pin $2k+ | 101-116 | 46.5 | 0.5 | -3.2 |  |
| money_delta+money_level | close | pin $2k+ | 19-17 | 52.8 | 8.3 | 9.9 |  |
| money_delta+money_moving | close | pin $2k+ | 61-93 | 39.6 | 0.3 | -9.7 |  |
| money_delta+sharp_gap | close | pin $2k+ | 61-93 | 39.6 | 0.3 | -9.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 40-45 | 47.1 | -5.0 | -12.4 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 39-46 | 45.9 | -6.2 | -13.8 |  |
| money_level+pin_value | close | pin $2k+ | 46-50 | 47.9 | -2.6 | -11.0 |  |
| money_moving+pin_value | close | pin $2k+ | 47-56 | 45.6 | -3.4 | -14.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 47-59 | 44.3 | -5.0 | -17.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 7-13 | 35.0 | -4.9 | -25.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 8-11 | 42.1 | -2.3 | -18.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 49-73 | 40.2 | 3.8 | -3.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 49-75 | 39.5 | 3.1 | -5.0 |  |
| follow_move+money_delta | close | pin $2k+ | 33-59 | 35.9 | -4.0 | -22.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 44-71 | 38.3 | 1.7 | -10.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 21-43 | 32.8 | -3.3 | -26.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 44-70 | 38.6 | 2.1 | -9.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 44-71 | 38.3 | 1.7 | -10.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 10-14 | 41.7 | -2.0 | -16.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 35-25 | 58.3 | -0.1 | -2.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 36-28 | 56.2 | 2.6 | 5.6 |  |
| follow_move+pin_value | close | pin $2k+ | 36-26 | 58.1 | 6.7 | 24.8 |  |
| pin_move+pin_value | close | pin $2k+ | 52-45 | 53.6 | 3.0 | 0.5 |  |
| follow_move+pin_rlm | close | pin $2k+ | 39-58 | 40.2 | 4.6 | -4.9 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 39-58 | 40.2 | 4.6 | -4.9 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 11-8 | 57.9 | 7.9 | 60.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 41-66 | 38.3 | 1.4 | -9.0 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 40-66 | 37.7 | 0.6 | -10.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 23-44 | 34.3 | -3.6 | -24.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 31-54 | 36.5 | 1.9 | -9.4 |  |
| money_delta+pin_move | close | pin $2k+ | 32-54 | 37.2 | -4.1 | -16.8 |  |
| money_delta+pin_rlm | close | pin $2k+ | 25-46 | 35.2 | -1.2 | -16.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 44-54 | 44.9 | 7.6 | 8.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 38-51 | 42.7 | 5.4 | -0.7 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 30-49 | 38.0 | 3.4 | -6.4 |  |
| consensus_gap+money_delta | close | pin $2k+ | 8-11 | 42.1 | -0.2 | -14.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | -0.3 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 13-20 | 39.4 | -8.8 | -25.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-5 | 50.0 | 9.1 | 9.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-3 | 72.7 | 22.7 | 38.1 |  |
| pin_rlm+pin_value | close | pin $2k+ | 11-8 | 57.9 | 11.3 | 9.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-6 | 64.7 | 15.6 | 22.8 |  |
| consensus_gap+money_level | close | pin limit <$1k | 11-9 | 55.0 | 3.4 | 3.6 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 11-14 | 44.0 | -4.6 | -16.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 18-16 | 52.9 | 3.2 | 0.4 |  |
| follow_move+money_level | close | pin limit <$1k | 45-44 | 50.6 | -0.4 | -4.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 56-58 | 49.1 | -0.3 | -5.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 27-24 | 52.9 | 2.6 | 0.6 |  |
| money_level+money_moving | close | pin limit <$1k | 52-51 | 50.5 | -0.3 | -3.9 |  |
| money_level+pin_value | close | pin limit <$1k | 42-35 | 54.5 | 3.2 | 3.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 37-34 | 52.1 | 2.0 | -1.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 47-51 | 48.0 | -1.5 | -8.1 |  |
| money_level+pin_move | close | pin limit <$1k | 40-37 | 51.9 | 1.2 | -1.1 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 87-91 | 48.9 | -0.6 | -6.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 33-30 | 52.4 | 2.1 | -0.3 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 38-39 | 49.4 | 1.1 | -4.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 42-44 | 48.8 | -0.6 | -6.6 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 4-3 | 57.1 | 10.8 | 9.8 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 10-9 | 52.6 | 3.4 | 0.0 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -4.9 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 11.3 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 4.5 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 11-15 | 42.3 | -6.3 | -19.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 15-19 | 44.1 | -3.9 | -15.2 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 17-20 | 45.9 | -2.1 | -11.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 32-30 | 51.6 | 3.4 | -0.9 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 55-57 | 49.1 | -0.3 | -6.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 22-26 | 45.8 | -2.4 | -11.9 |  |
| money_delta+pin_move | close | pin limit <$1k | 11-17 | 39.3 | -8.6 | -24.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 9-12 | 42.9 | -4.6 | -17.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 9-6 | 60.0 | 12.9 | 15.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 13-16 | 44.8 | -3.0 | -13.7 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 22-26 | 45.8 | -2.4 | -11.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 21-23 | 47.7 | -0.4 | -8.3 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 23-21 | 52.3 | 4.3 | 0.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 31-29 | 51.7 | 3.5 | -0.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 21-23 | 47.7 | -0.4 | -8.3 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 16-22 | 42.1 | -6.0 | -18.7 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 17-21 | 44.7 | -3.3 | -14.1 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 39-43 | 47.6 | -1.8 | -9.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 8-12 | 40.0 | -7.6 | -22.8 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 17-20 | 45.9 | -2.1 | -11.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 21-23 | 47.7 | -0.4 | -8.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 20-19 | 51.3 | 3.4 | -1.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 23-21 | 52.3 | 4.3 | 0.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 32-30 | 51.6 | 3.4 | -0.9 |  |
| money_delta+pin_value | close | pin limit <$1k | 14-5 | 73.7 | 24.9 | 40.5 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 9-8 | 52.9 | 4.5 | 1.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 6-8 | 42.9 | -5.6 | -18.2 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 36-36 | 50.0 | -0.1 | -5.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 48-50 | 49.0 | -1.8 | -6.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-6 | 53.8 | 5.6 | 3.1 |  |
| money_delta+money_level | close | pin limit <$1k | 3-12 | 20.0 | -28.5 | -61.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -2.6 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-10 | 44.4 | -4.2 | -14.7 |  |
| rlm_quiet | early | <1k bets | 32-40 | 44.4 | 6.6 | 29.7 | 0.98 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 18.4 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.9 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -16.2 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -31.9 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.8 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 478-443 | 51.9 | 2.5 | 0.1 | 0.13 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 5.8 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 16-24 | 40.0 | -8.4 | -19.6 | -0.18 |
| rlm_ratio | early | <1k bets | 14-17 | 45.2 | 4.6 | 65.3 | 0.52 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 29.5 | 37.6 | -0.43 |
| money_level | early | <1k bets | 92-72 | 56.1 | -2.1 | -11.0 | -0.51 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -23.5 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 11.4 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 75-71 | 51.4 | 1.1 | 8.1 | 0.13 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -37.1 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 14.0 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 64-50 | 56.1 | 7.3 | 20.6 | 0.47 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -55.7 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.3 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 25-25 | 50.0 | -0.3 | -5.5 | 0.08 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -15.9 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 20-14 | 58.8 | 8.1 | 11.3 | -0.02 |
| consensus_gap | early | <1k bets | 239-228 | 51.2 | -0.8 | -6.9 | 0.52 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 10.8 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 9-5 | 64.3 | 12.4 | 21.7 | 0.01 |
| follow_move+money_level | early | <1k bets | 36-20 | 64.3 | 6.3 | -2.9 | -0.06 |
| follow_move+sharp_gap | early | <1k bets | 34-28 | 54.8 | 6.7 | 35.3 | 0.52 |
| money_level+sharp_gap | early | <1k bets | 51-41 | 55.4 | -0.8 | -9.0 | -0.33 |
| follow_move+money_moving | early | <1k bets | 29-22 | 56.9 | 9.6 | 47.6 | 0.61 |
| money_level+money_moving | early | <1k bets | 33-19 | 63.5 | 7.8 | 6.0 | 0.2 |
| consensus_gap+money_level | early | <1k bets | 29-20 | 59.2 | -2.4 | -10.2 | -0.68 |
| follow_move+rlm_quiet | early | <1k bets | 32-40 | 44.4 | 6.6 | 29.7 | 0.98 |
| follow_move+rlm_ratio | early | <1k bets | 14-17 | 45.2 | 4.6 | 65.3 | 0.52 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-11 | 52.2 | 13.2 | 104.8 | 0.6 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-14 | 48.1 | 8.4 | 81.5 | 0.9 |
| rlm_ratio+sharp_gap | early | <1k bets | 14-17 | 45.2 | 4.6 | 65.3 | 0.52 |
| consensus_gap+follow_move | early | <1k bets | 37-29 | 56.1 | 1.6 | 6.5 | 1.47 |
| money_moving+rlm_quiet | early | <1k bets | 13-13 | 50.0 | 11.2 | 88.2 | 0.98 |
| money_moving+rlm_ratio | early | <1k bets | 11-7 | 61.1 | 21.6 | 145.9 | 1.46 |
| money_moving+sharp_gap | early | <1k bets | 41-32 | 56.2 | 8.6 | 35.0 | 0.59 |
| consensus_gap+money_moving | early | <1k bets | 13-7 | 65.0 | 12.5 | 49.7 | 1.27 |
| consensus_gap+sharp_gap | early | <1k bets | 19-19 | 50.0 | -5.0 | 2.2 | -0.29 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -20.3 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -11.1 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 21.8 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.9 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 21.8 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 6-7 | 46.2 | -4.0 | -11.6 | -0.69 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -5.7 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 11-3 | 78.6 | 29.0 | 48.1 | -0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -14.0 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -4.0 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -22.2 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.5 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.9 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.1 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.0 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.1 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.1 | 326.7 | 1.33 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 1.8 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -47.8 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 18.4 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -56.1 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -34.6 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.5 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -55.7 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.5 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 27.2 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -27.5 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -68.4 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 22.8 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.2 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | -1.8 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -1.8 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 68.4 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 54.5 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -31.6 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -68.4 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -13.8 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 6-5 | 54.5 | 4.4 | 4.5 | -0.82 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.4 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 15.2 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 8-2 | 80.0 | 29.6 | 51.6 | 0.1 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 25.1 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.9 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 12.7 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -27.7 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 15.5 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.8 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.0 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -15.1 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -48.2 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 51.8 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 12.2 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 29.5 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.8 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 29.5 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 16.2 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.9 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.1 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.8 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.9 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 29.5 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.0 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 1.8 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -31.6 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -48.2 | -100.0 | 1.0 |
