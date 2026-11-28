# CBB scorecard

Generated 2026-11-28 20:37 UTC. 1042 graded games (62 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 358 on or after it (forward).**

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
sample ran **46.3% favourites** (n=1041) and **50.4% overs** (n=1042) and **70.7% moneyline favourites** (n=917).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=358 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 26-36 | 41.9 | 40.1 | 1.9 | +0.11 | 0.2 | 1.03 | 51.6 | DROP: below break-even |
| pin_move | both | 9-20 | 31.0 | 50.6 | -19.6 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 38.8 | 5.6 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 296-295 | 50.1 | 49.1 | 1.0 | -31.08 | -5.3 | 0.1 | 39.1 | no edge shown yet |
| rlm_ratio | both | 11-17 | 39.3 | 42.7 | -3.5 | -1.77 | -6.3 | 0.61 | 53.6 | keep collecting (28/30) |
| money_level | both | 81-64 | 55.9 | 56.8 | -0.9 | -15.01 | -10.4 | -0.47 | 34.5 | no edge shown yet |
| sharp_gap | both | 62-68 | 47.7 | 50.0 | -2.3 | -12.75 | -9.8 | 0.24 | 45.4 | no edge shown yet |
| money_moving | both | 53-46 | 53.5 | 49.5 | 4.0 | +0.11 | 0.1 | 0.56 | 49.5 | no edge shown yet |
| pin_value | both | 24-24 | 50.0 | 49.4 | 0.6 | -2.63 | -5.5 | 0.21 | 39.6 | no edge shown yet |
| consensus_gap | both | 157-145 | 52.0 | 52.6 | -0.6 | -27.23 | -9.0 | 0.49 | 49.3 | no edge shown yet |
| follow_move+money_level | both | 30-20 | 60.0 | 56.7 | 3.3 | -5.41 | -10.8 | 0.1 | 36.0 | no edge shown yet |
| follow_move+sharp_gap | both | 26-28 | 48.1 | 48.4 | -0.2 | -3.7 | -6.9 | 0.76 | 46.3 | no edge shown yet |
| money_level+sharp_gap | both | 42-38 | 52.5 | 55.2 | -2.7 | -9.93 | -12.4 | -0.25 | 38.8 | no edge shown yet |
| follow_move+money_moving | both | 22-20 | 52.4 | 49.0 | 3.4 | +0.61 | 1.5 | 0.76 | 45.2 | no edge shown yet |
| money_level+money_moving | both | 27-18 | 60.0 | 54.9 | 5.1 | +0.67 | 1.5 | 0.29 | 44.4 | no edge shown yet |
| consensus_gap+money_level | both | 26-19 | 57.8 | 60.2 | -2.4 | -5.32 | -11.8 | -0.63 | 31.1 | no edge shown yet |
| follow_move+rlm_quiet | both | 26-36 | 41.9 | 40.1 | 1.9 | +0.11 | 0.2 | 1.03 | 51.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 11-17 | 39.3 | 42.7 | -3.5 | -1.77 | -6.3 | 0.61 | 53.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 9-11 | 45.0 | 41.3 | 3.7 | +2.1 | 10.5 | 0.74 | 50.0 | keep collecting (20/30) |
| rlm_quiet+sharp_gap | both | 10-14 | 41.7 | 41.9 | -0.2 | +0.01 | 0.1 | 1.05 | 50.0 | keep collecting (24/30) |
| rlm_ratio+sharp_gap | both | 11-17 | 39.3 | 42.7 | -3.5 | -1.77 | -6.3 | 0.61 | 53.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 20-21 | 48.8 | 55.7 | -7.0 | -8.78 | -21.4 | 1.05 | 58.5 | no edge shown yet |
| money_moving+rlm_quiet | both | 9-11 | 45.0 | 41.3 | 3.7 | +1.99 | 9.9 | 1.31 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | both | 8-7 | 53.3 | 42.4 | 10.9 | +4.27 | 28.4 | 1.81 | 66.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 31-31 | 50.0 | 47.8 | 2.2 | +0.15 | 0.2 | 0.76 | 53.2 | no edge shown yet |
| consensus_gap+money_moving | both | 11-7 | 61.1 | 53.2 | 7.9 | -0.12 | -0.7 | 1.31 | 61.1 | keep collecting (18/30) |
| consensus_gap+sharp_gap | both | 16-18 | 47.1 | 54.8 | -7.7 | -8.48 | -25.0 | -0.24 | 38.2 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 46.2 | -21.2 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.6 | -14.2 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 39.7 | 20.3 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 41.2 | -16.2 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 38.8 | 5.6 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 39.7 | 20.3 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 38.8 | 5.6 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 5-5 | 50.0 | 49.2 | 0.8 | -0.41 | -4.1 | -0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 55.7 | -5.7 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 10-3 | 76.9 | 48.7 | 28.2 | +5.9 | 45.4 | -0.15 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 47.3 | -14.0 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.2 | 3.9 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 49.8 | -23.2 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.2 | 13.4 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.3 | -21.0 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.8 | -45.8 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 34.0 | 32.6 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 34.0 | 16.0 | +0.6 | 30.0 | 1.1 | 100.0 | keep collecting (2/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 15-23 | 39.5 | 34.9 | 4.6 | +3.11 | 8.2 | 1.2 | 47.4 | DROP: below break-even |
| rlm_quiet | total | 11-13 | 45.8 | 48.3 | -2.5 | -3.0 | -12.5 | 0.75 | 58.3 | keep collecting (24/30) |
| pin_move | moneyline | 1-4 | 20.0 | 59.6 | -39.6 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 46.6 | -34.1 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.8 | -6.0 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 34.0 | -0.7 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 48.3 | 18.3 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 126-103 | 55.0 | 47.8 | 7.2 | +4.38 | 1.9 | -0.17 | 36.7 | no edge shown yet |
| follow_move | spread | 64-78 | 45.1 | 50.4 | -5.3 | -18.54 | -13.1 | 0.03 | 30.3 | DROP: below break-even |
| follow_move | total | 106-114 | 48.2 | 49.6 | -1.4 | -16.91 | -7.7 | 0.43 | 47.3 | no edge shown yet |
| rlm_ratio | moneyline | 5-11 | 31.2 | 38.0 | -6.8 | -1.22 | -7.6 | 0.19 | 37.5 | keep collecting (16/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 44-32 | 57.9 | 61.8 | -3.9 | -16.6 | -21.8 | -0.6 | 34.2 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 36-31 | 53.7 | 51.3 | 2.4 | +1.64 | 2.5 | -0.4 | 34.3 | no edge shown yet |
| sharp_gap | moneyline | 28-39 | 41.8 | 49.8 | -8.0 | -14.57 | -21.8 | 0.0 | 46.3 | DROP: below break-even |
| sharp_gap | spread | 0-2 | 0.0 | 56.7 | -56.7 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 34-27 | 55.7 | 50.0 | 5.7 | +3.83 | 6.3 | 0.41 | 42.6 | no edge shown yet |
| money_moving | moneyline | 24-23 | 51.1 | 49.0 | 2.1 | -3.3 | -7.0 | 0.81 | 57.4 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 56.7 | -56.7 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 29-21 | 58.0 | 49.7 | 8.3 | +5.4 | 10.8 | 0.22 | 40.0 | no edge shown yet |
| pin_value | moneyline | 0-2 | 0.0 | 66.0 | -66.0 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 11-13 | 45.8 | 47.2 | -1.4 | -3.42 | -14.3 | 0.17 | 29.2 | keep collecting (24/30) |
| pin_value | total | 13-9 | 59.1 | 50.3 | 8.8 | +2.79 | 12.7 | 0.09 | 45.5 | keep collecting (22/30) |
| consensus_gap | moneyline | 77-71 | 52.0 | 56.3 | -4.2 | -24.36 | -16.5 | 0.42 | 50.7 | no edge shown yet |
| consensus_gap | spread | 33-22 | 60.0 | 47.7 | 12.3 | +6.74 | 12.3 | 0.27 | 36.4 | no edge shown yet |
| consensus_gap | total | 47-52 | 47.5 | 49.9 | -2.5 | -9.61 | -9.7 | 0.73 | 54.5 | no edge shown yet |
| consensus_gap+money_level | moneyline | 21-15 | 58.3 | 62.4 | -4.1 | -5.82 | -16.2 | -0.71 | 33.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 15-23 | 39.5 | 34.9 | 4.6 | +3.11 | 8.2 | 1.2 | 47.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 5-11 | 31.2 | 38.0 | -6.8 | -1.22 | -7.6 | 0.19 | 37.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 11-14 | 44.0 | 46.8 | -2.8 | -3.38 | -13.5 | 0.6 | 36.0 | keep collecting (25/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-8 | 33.3 | 36.7 | -3.4 | +0.56 | 4.7 | 0.83 | 41.7 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | moneyline | 4-9 | 30.8 | 36.5 | -5.7 | -0.44 | -3.4 | 1.17 | 46.2 | keep collecting (13/30) |
| rlm_ratio+sharp_gap | moneyline | 5-11 | 31.2 | 38.0 | -6.8 | -1.22 | -7.6 | 0.19 | 37.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 14-8 | 63.6 | 61.6 | 2.0 | -1.23 | -5.6 | 0.69 | 45.5 | keep collecting (22/30) |
| consensus_gap+money_moving | moneyline | 7-5 | 58.3 | 55.3 | 3.0 | -1.8 | -15.0 | 1.63 | 58.3 | keep collecting (12/30) |
| consensus_gap+sharp_gap | moneyline | 12-12 | 50.0 | 56.7 | -6.7 | -6.08 | -25.3 | -0.38 | 37.5 | keep collecting (24/30) |
| money_level+money_moving | moneyline | 12-8 | 60.0 | 59.6 | 0.4 | -2.97 | -14.8 | 0.7 | 50.0 | keep collecting (20/30) |
| money_level+sharp_gap | moneyline | 20-21 | 48.8 | 59.0 | -10.2 | -12.85 | -31.3 | -0.59 | 36.6 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 11-18 | 37.9 | 45.0 | -7.1 | -5.03 | -17.4 | 1.11 | 65.5 | keep collecting (29/30) |
| follow_move+money_level | moneyline | 18-8 | 69.2 | 62.3 | 6.9 | -4.4 | -16.9 | -0.22 | 23.1 | keep collecting (26/30) |
| follow_move+money_moving | moneyline | 13-9 | 59.1 | 48.5 | 10.5 | +3.39 | 15.4 | 0.68 | 40.9 | keep collecting (22/30) |
| money_moving+rlm_quiet | moneyline | 5-7 | 41.7 | 36.7 | 5.0 | +2.35 | 19.6 | 1.93 | 58.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 4-5 | 44.4 | 37.6 | 6.9 | +2.63 | 29.2 | 1.8 | 55.6 | keep collecting (9/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 66.0 | -66.0 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 66.0 | -66.0 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 66.0 | -66.0 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | moneyline | 1-3 | 25.0 | 42.0 | -17.0 | -1.78 | -44.5 | -1.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 34.0 | -0.7 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 34.0 | -0.7 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 34.0 | -34.0 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 34.0 | 32.6 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 34.0 | 32.6 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 34.0 | 32.6 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 34.0 | 16.0 | +0.6 | 30.0 | 1.1 | 100.0 | keep collecting (2/30) |
| follow_move+pin_move | moneyline | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 0-1 | 0.0 | 34.0 | -34.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 66.0 | -66.0 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 66.0 | -66.0 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 56.7 | -56.7 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-2 | 33.3 | 47.8 | -14.4 | -1.09 | -36.4 | -0.33 | 0.0 | keep collecting (3/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 46.0 | -46.0 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 46.0 | 34.0 | +2.41 | 48.1 | -0.4 | 0.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 47.8 | -14.4 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 0-1 | 0.0 | 43.3 | -43.3 | -1.0 | -100.0 | 4.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 43.3 | 56.7 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 11-11 | 50.0 | 50.8 | -0.8 | -0.96 | -4.4 | 0.32 | 50.0 | keep collecting (22/30) |
| follow_move+sharp_gap | total | 15-13 | 53.6 | 49.5 | 4.1 | +0.68 | 2.4 | 0.75 | 53.6 | keep collecting (28/30) |
| money_level+sharp_gap | total | 22-16 | 57.9 | 51.1 | 6.8 | +3.92 | 10.3 | -0.03 | 39.5 | no edge shown yet |
| follow_move+money_moving | total | 9-10 | 47.4 | 49.0 | -1.7 | -1.78 | -9.3 | 0.63 | 47.4 | keep collecting (19/30) |
| money_level+money_moving | total | 15-9 | 62.5 | 51.0 | 11.5 | +4.63 | 19.3 | -0.25 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | total | 11-13 | 45.8 | 48.3 | -2.5 | -3.0 | -12.5 | 0.75 | 58.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 48.3 | 14.2 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 48.3 | 6.2 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 4-4 | 50.0 | 48.3 | 1.7 | -0.36 | -4.5 | 0.38 | 37.5 | keep collecting (8/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 48.3 | 31.7 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 20-11 | 64.5 | 49.8 | 14.7 | +7.18 | 23.2 | 0.29 | 38.7 | no edge shown yet |
| follow_move+pin_move | total | 3-5 | 37.5 | 49.2 | -11.7 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 6-12 | 33.3 | 49.3 | -15.9 | -6.55 | -36.4 | 1.33 | 72.2 | keep collecting (18/30) |
| consensus_gap+money_level | total | 5-4 | 55.6 | 51.3 | 4.3 | +0.51 | 5.6 | -0.33 | 22.2 | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 50.3 | -10.3 | -2.4 | -24.0 | 0.1 | 40.0 | keep collecting (10/30) |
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
| money_level+pin_value | total | 4-2 | 66.7 | 51.1 | 15.5 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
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
| rlm_quiet | both | 162-223 | 42.1 | 43.7 | -1.7 | -31.11 | -8.1 |  |  | DROP: below break-even |
| pin_move | both | 256-284 | 47.4 | 49.7 | -2.3 | -42.71 | -7.9 |  |  | DROP: below break-even |
| money_delta | both | 141-171 | 45.2 | 44.5 | 0.7 | -19.03 | -6.1 |  |  | DROP: below break-even |
| pin_rlm | both | 63-91 | 40.9 | 43.3 | -2.4 | -24.45 | -15.9 |  |  | DROP: below break-even |
| follow_move | both | 424-451 | 48.5 | 49.3 | -0.8 | -63.29 | -7.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 106-155 | 40.6 | 43.4 | -2.8 | -36.32 | -13.9 |  |  | DROP: below break-even |
| money_level | both | 533-428 | 55.5 | 54.2 | 1.2 | -49.56 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 421-489 | 46.3 | 48.1 | -1.9 | -95.08 | -10.4 |  |  | DROP: below break-even |
| money_moving | both | 435-479 | 47.6 | 48.4 | -0.8 | -77.7 | -8.5 |  |  | DROP: below break-even |
| pin_value | both | 190-184 | 50.8 | 49.6 | 1.2 | +0.46 | 0.1 |  |  | no edge shown yet |
| consensus_gap | both | 175-134 | 56.6 | 53.0 | 3.6 | +1.62 | 0.5 |  |  | no edge shown yet |
| follow_move+pin_move | both | 182-226 | 44.6 | 49.4 | -4.8 | -58.86 | -14.4 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 111-137 | 44.8 | 43.4 | 1.3 | -13.33 | -5.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 111-136 | 44.9 | 43.4 | 1.5 | -12.33 | -5.0 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 412-467 | 46.9 | 48.2 | -1.3 | -78.97 | -9.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 117-70 | 62.6 | 57.9 | 4.6 | -0.87 | -0.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 162-223 | 42.1 | 43.7 | -1.7 | -31.11 | -8.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 75-106 | 41.4 | 44.7 | -3.2 | -23.56 | -13.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 55-47 | 53.9 | 51.7 | 2.2 | -4.48 | -4.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 194-158 | 55.1 | 54.6 | 0.5 | -22.1 | -6.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 274-253 | 52.0 | 52.0 | 0.0 | -33.14 | -6.3 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 261-254 | 50.7 | 51.8 | -1.1 | -40.97 | -8.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 62-70 | 47.0 | 50.7 | -3.7 | -14.26 | -10.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 50-33 | 60.2 | 51.3 | 8.9 | +15.42 | 18.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 56-46 | 54.9 | 49.0 | 5.9 | +7.72 | 7.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 62-74 | 45.6 | 50.3 | -4.7 | -18.12 | -13.3 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 227-261 | 46.5 | 48.1 | -1.6 | -48.43 | -9.9 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 66-60 | 52.4 | 50.1 | 2.3 | +8.77 | 7.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 223-265 | 45.7 | 47.9 | -2.2 | -52.14 | -10.7 |  |  | DROP: below break-even |
| money_level+pin_move | both | 113-109 | 50.9 | 53.3 | -2.4 | -20.77 | -9.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 87-87 | 50.0 | 50.2 | -0.2 | -11.18 | -6.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 128-150 | 46.0 | 48.4 | -2.4 | -30.97 | -11.1 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 82-88 | 48.2 | 49.4 | -1.1 | -11.63 | -6.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 79-82 | 49.1 | 50.8 | -1.7 | -11.5 | -7.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 123-157 | 43.9 | 48.1 | -4.2 | -41.09 | -14.7 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 81-93 | 46.6 | 49.5 | -3.0 | -17.54 | -10.1 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 79-109 | 42.0 | 44.5 | -2.4 | -25.23 | -13.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 46-63 | 42.2 | 45.9 | -3.7 | -19.07 | -17.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 51-73 | 41.1 | 42.3 | -1.2 | -15.15 | -12.2 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 106-155 | 40.6 | 43.4 | -2.8 | -36.32 | -13.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 87-127 | 40.7 | 42.9 | -2.3 | -26.39 | -12.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 104-148 | 41.3 | 43.5 | -2.3 | -31.95 | -12.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 66-112 | 37.1 | 41.9 | -4.8 | -31.32 | -17.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 87-130 | 40.1 | 43.0 | -2.9 | -29.29 | -13.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 106-155 | 40.6 | 43.4 | -2.8 | -36.32 | -13.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 37-36 | 50.7 | 47.4 | 3.3 | +1.47 | 2.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 14-21 | 40.0 | 42.0 | -2.0 | -6.18 | -17.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 15-14 | 51.7 | 42.7 | 9.0 | +1.72 | 5.9 |  |  | keep collecting (29/30) |
| money_delta+rlm_ratio | both | 53-82 | 39.3 | 42.6 | -3.3 | -22.75 | -16.8 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 11-9 | 55.0 | 44.7 | 10.3 | +3.4 | 17.0 |  |  | keep collecting (20/30) |
| money_level+pin_rlm | both | 14-22 | 38.9 | 47.3 | -8.4 | -8.56 | -23.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 63-84 | 42.9 | 43.5 | -0.7 | -17.44 | -11.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 63-91 | 40.9 | 43.3 | -2.4 | -24.45 | -15.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 29-33 | 46.8 | 47.3 | -0.5 | -5.86 | -9.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 19-12 | 61.3 | 43.8 | 17.5 | +10.57 | 34.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 54-79 | 40.6 | 43.0 | -2.4 | -21.44 | -16.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 33-49 | 40.2 | 43.6 | -3.4 | -16.5 | -20.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 59-77 | 43.4 | 44.3 | -0.9 | -15.59 | -11.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 54-73 | 42.5 | 44.2 | -1.7 | -16.92 | -13.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 35-58 | 37.6 | 41.7 | -4.1 | -18.76 | -20.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 54-79 | 40.6 | 43.0 | -2.4 | -21.44 | -16.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 30-16 | 65.2 | 49.6 | 15.7 | +15.06 | 32.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 23-24 | 48.9 | 48.8 | 0.2 | +7.03 | 14.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 16-12 | 57.1 | 49.0 | 8.1 | +2.81 | 10.0 |  |  | keep collecting (28/30) |
| pin_rlm+pin_value | both | 17-15 | 53.1 | 49.3 | 3.8 | +0.79 | 2.5 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 53-101 | 34.4 | 34.4 | -0.0 | -10.14 | -6.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 33-34 | 49.3 | 53.5 | -4.2 | -3.22 | -4.8 |  |  | no edge shown yet |
| rlm_quiet | total | 76-88 | 46.3 | 48.5 | -2.1 | -17.75 | -10.8 |  |  | DROP: below break-even |
| pin_move | moneyline | 72-76 | 48.6 | 47.8 | 0.8 | -2.15 | -1.5 |  |  | no edge shown yet |
| pin_move | spread | 86-102 | 45.7 | 51.4 | -5.6 | -24.06 | -12.8 |  |  | DROP: below break-even |
| pin_move | total | 98-106 | 48.0 | 49.6 | -1.6 | -16.5 | -8.1 |  |  | no edge shown yet |
| money_delta | moneyline | 39-74 | 34.5 | 36.0 | -1.5 | -15.62 | -13.8 |  |  | DROP: below break-even |
| money_delta | spread | 33-34 | 49.3 | 50.9 | -1.6 | -3.75 | -5.6 |  |  | no edge shown yet |
| money_delta | total | 69-63 | 52.3 | 48.6 | 3.7 | +0.34 | 0.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 19-47 | 28.8 | 35.5 | -6.7 | -20.6 | -31.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 9-9 | 50.0 | 50.7 | -0.7 | -0.78 | -4.3 |  |  | keep collecting (18/30) |
| pin_rlm | total | 35-35 | 50.0 | 48.7 | 1.3 | -3.06 | -4.4 |  |  | no edge shown yet |
| follow_move | moneyline | 146-161 | 47.6 | 47.8 | -0.2 | -27.77 | -9.0 |  |  | DROP: below break-even |
| follow_move | spread | 118-124 | 48.8 | 50.9 | -2.2 | -16.07 | -6.6 |  |  | no edge shown yet |
| follow_move | total | 160-166 | 49.1 | 49.4 | -0.3 | -19.45 | -6.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 32-75 | 29.9 | 34.9 | -5.0 | -23.82 | -22.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 17-14 | 54.8 | 51.5 | 3.3 | +1.32 | 4.3 |  |  | no edge shown yet |
| rlm_ratio | total | 57-66 | 46.3 | 48.8 | -2.4 | -13.82 | -11.2 |  |  | no edge shown yet |
| money_level | moneyline | 211-120 | 63.7 | 62.5 | 1.2 | -31.16 | -9.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 144-131 | 52.4 | 48.4 | 3.9 | -1.96 | -0.7 |  |  | no edge shown yet |
| money_level | total | 178-177 | 50.1 | 51.1 | -0.9 | -16.45 | -4.6 |  |  | no edge shown yet |
| sharp_gap | moneyline | 123-178 | 40.9 | 45.1 | -4.2 | -54.0 | -17.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 138-137 | 50.2 | 49.3 | 0.8 | -12.69 | -4.6 |  |  | no edge shown yet |
| sharp_gap | total | 160-174 | 47.9 | 49.9 | -2.0 | -28.38 | -8.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 132-167 | 44.1 | 45.9 | -1.7 | -40.1 | -13.4 |  |  | DROP: below break-even |
| money_moving | spread | 138-137 | 50.2 | 49.3 | 0.8 | -12.69 | -4.6 |  |  | no edge shown yet |
| money_moving | total | 165-175 | 48.5 | 49.9 | -1.4 | -24.9 | -7.3 |  |  | no edge shown yet |
| pin_value | moneyline | 9-15 | 37.5 | 44.7 | -7.2 | +9.33 | 38.9 |  |  | keep collecting (24/30) |
| pin_value | spread | 87-78 | 52.7 | 49.6 | 3.1 | -2.49 | -1.5 |  |  | no edge shown yet |
| pin_value | total | 94-91 | 50.8 | 50.2 | 0.6 | -6.39 | -3.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 91-74 | 55.2 | 55.9 | -0.8 | -12.41 | -7.5 |  |  | no edge shown yet |
| consensus_gap | spread | 35-24 | 59.3 | 48.5 | 10.8 | +6.2 | 10.5 |  |  | no edge shown yet |
| consensus_gap | total | 49-36 | 57.6 | 50.5 | 7.2 | +7.83 | 9.2 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 73-35 | 67.6 | 63.9 | 3.7 | -4.27 | -4.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 55-68 | 44.7 | 47.3 | -2.6 | -16.98 | -13.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 53-101 | 34.4 | 34.4 | -0.0 | -10.14 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 23-42 | 35.4 | 34.5 | 0.9 | -7.67 | -11.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 27-27 | 50.0 | 53.5 | -3.5 | -9.4 | -17.4 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 78-50 | 60.9 | 62.2 | -1.3 | -19.24 | -15.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 118-162 | 42.1 | 45.1 | -3.0 | -40.22 | -14.4 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 71-97 | 42.3 | 44.7 | -2.4 | -26.57 | -15.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 66-100 | 39.8 | 44.0 | -4.3 | -30.18 | -18.2 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 82-61 | 57.3 | 58.4 | -1.0 | -13.98 | -9.8 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 74-64 | 53.6 | 57.9 | -4.2 | -19.38 | -14.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 32-75 | 29.9 | 34.9 | -5.0 | -23.82 | -22.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 28-63 | 30.8 | 34.0 | -3.3 | -16.6 | -18.2 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 31-71 | 30.4 | 35.0 | -4.6 | -21.54 | -21.1 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 24-61 | 28.2 | 34.0 | -5.8 | -18.84 | -22.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 28-64 | 30.4 | 34.0 | -3.6 | -17.46 | -19.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 32-75 | 29.9 | 34.9 | -5.0 | -23.82 | -22.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 26-36 | 41.9 | 51.5 | -9.6 | -12.2 | -19.7 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 3-14 | 17.6 | 34.0 | -16.4 | -9.22 | -54.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | moneyline | 4-9 | 30.8 | 34.0 | -3.3 | -3.12 | -24.0 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 26-39 | 40.0 | 50.7 | -10.7 | -15.06 | -23.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-4 | 55.6 | 37.6 | 18.0 | +2.98 | 33.1 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 4-6 | 40.0 | 43.6 | -3.6 | -1.7 | -17.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | moneyline | 19-42 | 31.1 | 35.6 | -4.5 | -15.6 | -25.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 19-47 | 28.8 | 35.5 | -6.7 | -20.6 | -31.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 4-7 | 36.4 | 42.7 | -6.4 | +0.84 | 7.7 |  |  | keep collecting (11/30) |
| money_level+rlm_ratio | moneyline | 5-11 | 31.2 | 40.0 | -8.8 | -5.56 | -34.8 |  |  | keep collecting (16/30) |
| consensus_gap+pin_move | moneyline | 25-13 | 65.8 | 52.5 | 13.3 | +13.29 | 35.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 34-24 | 58.6 | 62.1 | -3.5 | -6.71 | -11.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | moneyline | 7-8 | 46.7 | 36.2 | 10.5 | +3.77 | 25.1 |  |  | keep collecting (15/30) |
| follow_move+money_delta | moneyline | 23-50 | 31.5 | 36.7 | -5.1 | -17.57 | -24.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 15-40 | 27.3 | 35.2 | -7.9 | -18.12 | -32.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 36-69 | 34.3 | 35.6 | -1.3 | -13.96 | -13.3 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 10-20 | 33.3 | 36.2 | -2.8 | -9.04 | -30.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 10-26 | 27.8 | 35.8 | -8.0 | -14.62 | -40.6 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 16-41 | 28.1 | 34.0 | -6.0 | -15.47 | -27.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 17-47 | 26.6 | 35.5 | -9.0 | -20.75 | -32.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 36-69 | 34.3 | 35.6 | -1.3 | -13.96 | -13.3 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 26-39 | 40.0 | 43.4 | -3.4 | -12.19 | -18.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 15-33 | 31.2 | 35.4 | -4.1 | -11.74 | -24.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 12-32 | 27.3 | 35.5 | -8.2 | -14.2 | -32.3 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 24-44 | 35.3 | 42.5 | -7.2 | -17.58 | -25.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 11-34 | 24.4 | 34.0 | -9.6 | -16.72 | -37.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 15-40 | 27.3 | 35.2 | -7.9 | -18.12 | -32.9 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 3-3 | 50.0 | 50.0 | 0.0 | +9.55 | 159.1 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | moneyline | 2-1 | 66.7 | 34.0 | 32.6 | +10.98 | 366.0 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 11-7 | 61.1 | 42.9 | 18.2 | +6.79 | 37.7 |  |  | keep collecting (18/30) |
| money_level+pin_value | moneyline | 2-6 | 25.0 | 62.0 | -37.0 | -4.85 | -60.6 |  |  | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 52.3 | -9.4 | -0.97 | -13.9 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 2-0 | 100.0 | 34.0 | 66.0 | +5.88 | 294.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | moneyline | 3-5 | 37.5 | 42.0 | -4.5 | +1.45 | 18.1 |  |  | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 3-7 | 30.0 | 46.8 | -16.8 | -0.55 | -5.5 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | moneyline | 1-1 | 50.0 | 34.0 | 16.0 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 34.0 | 66.0 | +1.38 | 138.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | spread | 54-73 | 42.5 | 51.2 | -8.7 | -23.76 | -18.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 138-137 | 50.2 | 49.3 | 0.8 | -12.69 | -4.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 33-34 | 49.3 | 53.5 | -4.2 | -3.22 | -4.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 102-96 | 51.5 | 48.4 | 3.1 | -4.49 | -2.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 102-96 | 51.5 | 48.4 | 3.1 | -4.49 | -2.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 18-24 | 42.9 | 53.5 | -10.7 | -7.25 | -17.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 24-18 | 57.1 | 49.0 | 8.1 | +2.85 | 6.8 |  |  | no edge shown yet |
| follow_move+money_level | spread | 48-42 | 53.3 | 49.9 | 3.5 | +1.4 | 1.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 56-56 | 50.0 | 50.7 | -0.7 | -5.14 | -4.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 56-56 | 50.0 | 50.7 | -0.7 | -5.14 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 34-38 | 47.2 | 49.6 | -2.4 | -7.75 | -10.8 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 42-49 | 46.2 | 50.4 | -4.2 | -11.33 | -12.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 42-49 | 46.2 | 50.4 | -4.2 | -11.33 | -12.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 14-11 | 56.0 | 48.7 | 7.3 | +1.62 | 6.5 |  |  | keep collecting (25/30) |
| money_delta+money_moving | spread | 24-26 | 48.0 | 50.3 | -2.3 | -4.18 | -8.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 24-26 | 48.0 | 50.3 | -2.3 | -4.18 | -8.4 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 15-15 | 50.0 | 46.9 | 3.1 | -2.2 | -7.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 11-12 | 47.8 | 49.1 | -1.3 | -2.55 | -11.1 |  |  | keep collecting (23/30) |
| consensus_gap+sharp_gap | spread | 11-12 | 47.8 | 49.1 | -1.3 | -2.55 | -11.1 |  |  | keep collecting (23/30) |
| money_level+pin_value | spread | 37-36 | 50.7 | 47.7 | 3.0 | -4.22 | -5.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 35-40 | 46.7 | 49.2 | -2.5 | -9.67 | -12.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 35-40 | 46.7 | 49.2 | -2.5 | -9.67 | -12.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 15-16 | 48.4 | 51.9 | -3.6 | -2.38 | -7.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 17-14 | 54.8 | 51.5 | 3.3 | +1.32 | 4.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 6-6 | 50.0 | 51.1 | -1.1 | -0.6 | -5.0 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 17-14 | 54.8 | 51.5 | 3.3 | +1.32 | 4.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 17-14 | 54.8 | 51.5 | 3.3 | +1.32 | 4.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 24-21 | 53.3 | 50.7 | 2.6 | +0.02 | 0.0 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 39-34 | 53.4 | 51.7 | 1.7 | +0.09 | 0.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 11-11 | 50.0 | 50.6 | -0.6 | -1.44 | -6.5 |  |  | keep collecting (22/30) |
| consensus_gap+follow_move | spread | 9-6 | 60.0 | 49.6 | 10.4 | +1.81 | 12.1 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_quiet | spread | 2-0 | 100.0 | 56.7 | 43.3 | +1.82 | 90.9 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 5-5 | 50.0 | 54.0 | -4.0 | -0.52 | -5.2 |  |  | keep collecting (10/30) |
| money_delta+rlm_quiet | spread | 9-6 | 60.0 | 53.1 | 6.9 | +2.36 | 15.7 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | spread | 14-11 | 56.0 | 53.5 | 2.5 | +1.86 | 7.4 |  |  | keep collecting (25/30) |
| rlm_quiet+rlm_ratio | spread | 6-4 | 60.0 | 54.0 | 6.0 | +1.47 | 14.7 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | spread | 14-11 | 56.0 | 53.5 | 2.5 | +1.86 | 7.4 |  |  | keep collecting (25/30) |
| consensus_gap+money_delta | spread | 3-2 | 60.0 | 56.7 | 3.3 | +0.63 | 12.7 |  |  | keep collecting (5/30) |
| money_delta+pin_move | spread | 12-15 | 44.4 | 51.7 | -7.3 | -4.15 | -15.4 |  |  | keep collecting (27/30) |
| money_delta+pin_value | spread | 11-6 | 64.7 | 52.8 | 11.9 | +3.8 | 22.3 |  |  | keep collecting (17/30) |
| money_moving+pin_rlm | spread | 9-9 | 50.0 | 50.7 | -0.7 | -0.78 | -4.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 9-9 | 50.0 | 50.7 | -0.7 | -0.78 | -4.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 5-3 | 62.5 | 55.0 | 7.5 | +1.51 | 18.9 |  |  | keep collecting (8/30) |
| pin_rlm+sharp_gap | spread | 9-9 | 50.0 | 50.7 | -0.7 | -0.78 | -4.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 3-1 | 75.0 | 53.4 | 21.6 | +1.59 | 39.7 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | spread | 10-6 | 62.5 | 50.8 | 11.7 | +2.94 | 18.4 |  |  | keep collecting (16/30) |
| pin_move+rlm_ratio | spread | 9-7 | 56.2 | 49.2 | 7.1 | +1.13 | 7.1 |  |  | keep collecting (16/30) |
| pin_value+rlm_ratio | spread | 3-1 | 75.0 | 53.4 | 21.6 | +1.67 | 41.6 |  |  | keep collecting (4/30) |
| follow_move+pin_rlm | spread | 6-6 | 50.0 | 47.8 | 2.2 | -0.47 | -4.0 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | spread | 6-6 | 50.0 | 53.4 | -3.4 | -0.51 | -4.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | spread | 4-1 | 80.0 | 51.3 | 28.7 | +2.71 | 54.1 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | spread | 6-6 | 50.0 | 47.8 | 2.2 | -0.47 | -4.0 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | spread | 2-6 | 25.0 | 48.3 | -23.3 | -4.18 | -52.3 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 2-2 | 50.0 | 53.4 | -3.4 | -0.21 | -5.3 |  |  | keep collecting (4/30) |
| money_delta+money_moving | total | 51-42 | 54.8 | 48.7 | 6.2 | +4.81 | 5.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 51-41 | 55.4 | 48.7 | 6.7 | +5.81 | 6.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 156-168 | 48.1 | 49.9 | -1.7 | -26.05 | -8.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 76-88 | 46.3 | 48.5 | -2.1 | -17.75 | -10.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 19-14 | 57.6 | 49.7 | 7.8 | +3.1 | 9.4 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 29-20 | 59.2 | 51.5 | 7.6 | +5.6 | 11.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 25-22 | 53.2 | 50.2 | 2.9 | +0.48 | 1.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 14-9 | 60.9 | 49.9 | 10.9 | +3.57 | 15.5 |  |  | keep collecting (23/30) |
| consensus_gap+pin_value | total | 28-21 | 57.1 | 50.3 | 6.8 | +4.02 | 8.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 25-23 | 52.1 | 50.2 | 1.9 | -0.52 | -1.1 |  |  | no edge shown yet |
| follow_move+money_level | total | 68-66 | 50.7 | 50.6 | 0.2 | -4.26 | -3.2 |  |  | no edge shown yet |
| follow_move+money_moving | total | 100-108 | 48.1 | 49.5 | -1.4 | -16.73 | -8.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 73-85 | 46.2 | 49.5 | -3.3 | -18.13 | -11.5 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 39-36 | 52.0 | 49.7 | 2.3 | -0.8 | -1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 101-109 | 48.1 | 49.5 | -1.4 | -16.83 | -8.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 90-96 | 48.4 | 50.8 | -2.5 | -14.67 | -7.9 |  |  | no edge shown yet |
| money_level+pin_move | total | 45-47 | 48.9 | 50.6 | -1.7 | -6.31 | -6.9 |  |  | no edge shown yet |
| money_level+pin_value | total | 48-45 | 51.6 | 51.1 | 0.5 | -2.1 | -2.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 85-94 | 47.5 | 50.9 | -3.4 | -17.1 | -9.6 |  |  | no edge shown yet |
| money_moving+pin_move | total | 60-62 | 49.2 | 49.6 | -0.4 | -7.45 | -6.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 44-43 | 50.6 | 50.2 | 0.4 | -3.41 | -3.9 |  |  | no edge shown yet |
| pin_move+pin_value | total | 37-44 | 45.7 | 49.8 | -4.1 | -10.61 | -13.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 57-64 | 47.1 | 49.6 | -2.5 | -12.18 | -10.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 43-46 | 48.3 | 50.1 | -1.8 | -7.32 | -8.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 41-43 | 48.8 | 48.5 | 0.3 | -5.29 | -6.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 24-28 | 46.2 | 48.4 | -2.2 | -5.88 | -11.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 26-26 | 50.0 | 48.3 | 1.7 | -2.04 | -3.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 34-40 | 45.9 | 48.6 | -2.6 | -8.64 | -11.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 57-66 | 46.3 | 48.8 | -2.4 | -13.82 | -11.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 30-29 | 50.8 | 48.6 | 2.3 | -1.4 | -2.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 45-53 | 45.9 | 48.5 | -2.6 | -11.65 | -11.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 56-63 | 47.1 | 48.8 | -1.7 | -11.73 | -9.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 36-47 | 43.4 | 48.5 | -5.2 | -13.95 | -16.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 45-55 | 45.0 | 48.5 | -3.5 | -13.69 | -13.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 57-66 | 46.3 | 48.8 | -2.4 | -13.82 | -11.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 9-2 | 81.8 | 48.3 | 33.5 | +6.16 | 56.0 |  |  | keep collecting (11/30) |
| consensus_gap+rlm_quiet | total | 9-7 | 56.2 | 48.5 | 7.7 | +1.22 | 7.7 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | total | 8-4 | 66.7 | 48.6 | 18.1 | +3.26 | 27.1 |  |  | keep collecting (12/30) |
| money_delta+pin_value | total | 17-10 | 63.0 | 48.7 | 14.3 | +5.38 | 19.9 |  |  | keep collecting (27/30) |
| pin_value+rlm_quiet | total | 16-18 | 47.1 | 48.5 | -1.5 | -3.44 | -10.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 12-11 | 52.2 | 48.9 | 3.3 | -0.24 | -1.0 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | total | 33-33 | 50.0 | 48.7 | 1.3 | -2.84 | -4.3 |  |  | no edge shown yet |
| money_delta+money_level | total | 12-18 | 40.0 | 49.0 | -9.0 | -6.94 | -23.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 17-17 | 50.0 | 48.4 | 1.6 | -1.37 | -4.0 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 8-10 | 44.4 | 48.9 | -4.4 | -2.68 | -14.9 |  |  | keep collecting (18/30) |
| money_level+rlm_ratio | total | 14-16 | 46.7 | 49.3 | -2.7 | -3.24 | -10.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 35-33 | 51.5 | 48.7 | 2.8 | -1.06 | -1.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 35-35 | 50.0 | 48.7 | 1.3 | -3.06 | -4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 33-34 | 49.3 | 48.8 | 0.5 | -3.84 | -5.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 33-33 | 50.0 | 48.7 | 1.3 | -2.84 | -4.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 35-35 | 50.0 | 48.7 | 1.3 | -3.06 | -4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 20-23 | 46.5 | 48.6 | -2.1 | -4.75 | -11.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 4-3 | 57.1 | 48.8 | 8.3 | +0.64 | 9.1 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | total | 11-11 | 50.0 | 48.6 | 1.4 | -1.11 | -5.0 |  |  | keep collecting (22/30) |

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
| rlm_quiet | both | 56-72 | 43.8 | 37.6 | 6.2 | +10.7 | 8.4 | 0.59 | 47.7 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.5 | -18.0 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 40.3 | 13.5 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 770-697 | 52.5 | 50.8 | 1.7 | -75.55 | -5.2 | 0.15 | 40.8 | no edge shown yet |
| rlm_ratio | both | 40-34 | 54.1 | 40.3 | 13.8 | +18.77 | 25.4 | 0.49 | 52.7 | no edge shown yet |
| money_level | both | 250-173 | 59.1 | 58.0 | 1.1 | -26.34 | -6.2 | -0.24 | 37.6 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 205-188 | 52.2 | 49.0 | 3.2 | +6.35 | 1.6 | 0.27 | 44.0 | no edge shown yet |
| money_moving | both | 155-126 | 55.2 | 50.5 | 4.7 | +1.3 | 0.5 | 0.22 | 44.5 | no edge shown yet |
| pin_value | both | 74-73 | 50.3 | 48.9 | 1.4 | -7.23 | -4.9 | 0.13 | 38.1 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.2 | -32.2 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 376-435 | 46.4 | 49.7 | -3.4 | -88.69 | -10.9 | 0.43 | 46.6 | DROP: below break-even |
| consensus_gap+money_level | both | 58-47 | 55.2 | 62.2 | -7.0 | -15.02 | -14.3 | -0.08 | 41.0 | no edge shown yet |
| consensus_gap+money_moving | both | 28-30 | 48.3 | 49.3 | -1.0 | -6.54 | -11.3 | 0.58 | 48.3 | no edge shown yet |
| consensus_gap+pin_value | both | 30-31 | 49.2 | 47.2 | 2.0 | -4.8 | -7.9 | 0.27 | 44.3 | no edge shown yet |
| follow_move+rlm_quiet | both | 56-72 | 43.8 | 37.6 | 6.2 | +10.7 | 8.4 | 0.59 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 40-34 | 54.1 | 40.3 | 13.8 | +18.77 | 25.4 | 0.49 | 52.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 101-65 | 60.8 | 49.3 | 11.5 | +21.61 | 13.0 | 0.5 | 47.6 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 91-57 | 61.5 | 56.7 | 4.8 | +0.8 | 0.5 | -0.03 | 45.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_value | both | 15-12 | 55.6 | 50.3 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.7 | 11.2 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 25-21 | 54.3 | 38.2 | 16.1 | +16.35 | 35.5 | 0.29 | 50.0 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 28-27 | 50.9 | 38.6 | 12.3 | +13.08 | 23.8 | 0.41 | 49.1 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 40-34 | 54.1 | 40.3 | 13.8 | +18.77 | 25.4 | 0.49 | 52.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 139-98 | 58.6 | 55.3 | 3.3 | -5.77 | -2.4 | 0.01 | 41.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 91-78 | 53.8 | 48.2 | 5.7 | +6.15 | 3.6 | 0.4 | 47.9 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.4 | 1.0 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 40.0 | 12.0 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.3 | 13.1 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 52-62 | 45.6 | 53.3 | -7.7 | -23.79 | -20.9 | 0.84 | 56.1 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 5-8 | 38.5 | 36.9 | 1.6 | -2.39 | -18.4 | 0.97 | 76.9 | keep collecting (13/30) |
| follow_move+pin_value | both | 25-23 | 52.1 | 48.8 | 3.3 | -1.0 | -2.1 | -0.15 | 29.2 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 43.1 | -26.4 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 42-63 | 40.0 | 49.1 | -9.1 | -18.78 | -17.9 | 0.52 | 45.7 | DROP: below break-even |
| follow_move+money_level | both | 121-64 | 65.4 | 58.8 | 6.7 | -4.17 | -2.3 | 0.03 | 41.6 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 43.3 | 6.7 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 75-48 | 61.0 | 51.4 | 9.6 | +11.41 | 9.3 | 0.46 | 49.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.2 | 50.8 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 40.1 | 21.5 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.7 | 22.5 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 20-21 | 48.8 | 38.6 | 10.2 | +6.85 | 16.7 | 0.79 | 46.3 | no edge shown yet |
| money_moving+rlm_ratio | both | 20-14 | 58.8 | 41.5 | 17.3 | +11.93 | 35.1 | 0.91 | 55.9 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 5-4 | 55.6 | 40.6 | 15.0 | +1.0 | 11.1 | 0.72 | 66.7 | keep collecting (9/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.1 | -25.1 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.1 | -4.1 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.4 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.8 | -9.8 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.7 | -14.7 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.7 | -14.7 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.7 | -13.4 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.1 | -9.8 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.9 | 25.6 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.6 | 0.4 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 31-47 | 39.7 | 29.9 | 9.9 | +13.0 | 16.7 | 0.56 | 46.2 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 22-23 | 48.9 | 49.7 | -0.8 | -2.96 | -6.6 | 0.8 | 55.6 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.1 | -24.1 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.6 | -33.2 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 50.0 | -5.0 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.3 | 4.0 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.7 | 25.3 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 321-229 | 58.4 | 52.4 | 6.0 | -19.71 | -3.6 | 0.04 | 42.2 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 192-218 | 46.8 | 49.7 | -2.9 | -40.75 | -9.9 | 0.02 | 32.9 | DROP: below break-even |
| follow_move | total | 257-250 | 50.7 | 50.0 | 0.7 | -15.1 | -3.0 | 0.38 | 45.8 | no edge shown yet |
| rlm_ratio | moneyline | 18-21 | 46.2 | 31.5 | 14.7 | +11.49 | 29.5 | 0.34 | 51.3 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 140-71 | 66.4 | 66.2 | 0.2 | -24.1 | -11.4 | -0.37 | 40.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.8 | 1.2 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 92-84 | 52.3 | 50.2 | 2.1 | -0.49 | -0.3 | -0.32 | 31.2 | no edge shown yet |
| sharp_gap | moneyline | 89-100 | 47.1 | 47.9 | -0.8 | -10.98 | -5.8 | 0.21 | 48.7 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.8 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 96-72 | 57.1 | 50.0 | 7.2 | +15.32 | 9.1 | 0.23 | 39.3 | no edge shown yet |
| money_moving | moneyline | 68-64 | 51.5 | 51.3 | 0.3 | -15.69 | -11.9 | 0.2 | 50.8 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.0 | 23.0 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 69-55 | 55.6 | 50.0 | 5.7 | +7.81 | 6.3 | 0.19 | 37.1 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.7 | -21.7 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 36-33 | 52.2 | 48.9 | 3.3 | -1.43 | -2.1 | 0.22 | 34.8 | no edge shown yet |
| pin_value | total | 36-32 | 52.9 | 50.0 | 2.9 | +0.51 | 0.7 | 0.01 | 38.2 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.7 | -20.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 166-235 | 41.4 | 50.1 | -8.7 | -74.96 | -18.7 | 0.25 | 45.4 | DROP: below break-even |
| consensus_gap | spread | 97-83 | 53.9 | 48.6 | 5.2 | +1.66 | 0.9 | 0.32 | 38.9 | no edge shown yet |
| consensus_gap | total | 113-117 | 49.1 | 50.0 | -0.9 | -15.39 | -6.7 | 0.83 | 54.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 66-40 | 62.3 | 62.1 | 0.2 | -13.95 | -13.2 | -0.2 | 47.2 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 25-30 | 45.5 | 57.9 | -12.4 | -15.92 | -28.9 | 0.4 | 50.9 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 34.5 | -9.5 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 2-6 | 25.0 | 29.3 | -4.3 | -3.08 | -38.5 | 1.07 | 87.5 | keep collecting (8/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 43.1 | -9.8 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 31-47 | 39.7 | 29.9 | 9.9 | +13.0 | 16.7 | 0.56 | 46.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 42-21 | 66.7 | 66.1 | 0.6 | -7.88 | -12.5 | -0.24 | 50.8 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 27-48 | 36.0 | 49.2 | -13.2 | -17.11 | -22.8 | 0.5 | 46.7 | DROP: below break-even |
| follow_move+money_level | moneyline | 76-24 | 76.0 | 66.5 | 9.5 | -5.14 | -5.1 | -0.26 | 40.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 41-21 | 66.1 | 53.3 | 12.8 | +7.31 | 11.8 | 0.3 | 50.0 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 44-34 | 56.4 | 67.0 | -10.5 | -14.37 | -18.4 | -0.28 | 41.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 47-31 | 60.3 | 48.9 | 11.3 | +6.43 | 8.2 | 0.36 | 48.7 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 33-43 | 43.4 | 46.2 | -2.8 | -11.57 | -15.2 | 0.44 | 57.9 | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 15-26 | 36.6 | 49.5 | -12.9 | -14.06 | -34.3 | 0.65 | 51.2 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 18-21 | 46.2 | 31.5 | 14.7 | +11.49 | 29.5 | 0.34 | 51.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 13-15 | 46.4 | 30.8 | 15.6 | +11.4 | 40.7 | 0.22 | 46.4 | keep collecting (28/30) |
| rlm_quiet+sharp_gap | moneyline | 13-19 | 40.6 | 30.6 | 10.0 | +7.4 | 23.1 | 0.24 | 46.9 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 18-21 | 46.2 | 31.5 | 14.7 | +11.49 | 29.5 | 0.34 | 51.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 1-3 | 25.0 | 29.3 | -4.3 | -1.68 | -42.0 | 1.12 | 75.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | moneyline | 10-14 | 41.7 | 31.1 | 10.6 | +4.84 | 20.2 | 1.19 | 54.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | moneyline | 8-8 | 50.0 | 31.9 | 18.1 | +6.85 | 42.8 | 1.13 | 56.2 | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 29.3 | 4.0 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 29.3 | 7.0 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-3 | 25.0 | 39.7 | -14.7 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-3 | 25.0 | 39.7 | -14.7 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 37.6 | -17.6 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-1 | 66.7 | 43.1 | 23.6 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 5-6 | 45.5 | 33.1 | 12.4 | +0.09 | 0.8 | 0.65 | 63.6 | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 43.1 | -9.8 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 1-1 | 50.0 | 29.3 | 20.7 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 29.3 | 37.3 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 29.3 | 30.7 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 29.3 | 50.7 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 29.3 | 4.0 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.7 | -70.7 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.3 | -0.8 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.3 | 37.0 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 15-9 | 62.5 | 47.8 | 14.7 | +3.84 | 16.0 | 0.29 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.5 | -2.5 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.5 | 10.3 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.2 | 14.3 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.4 | -5.6 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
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
| consensus_gap+follow_move | spread | 9-12 | 42.9 | 47.4 | -4.5 | -4.2 | -20.0 | 1.0 | 47.6 | keep collecting (21/30) |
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
| follow_move+rlm_quiet | total | 22-23 | 48.9 | 49.7 | -0.8 | -2.96 | -6.6 | 0.8 | 55.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 39-30 | 56.5 | 50.2 | 6.4 | +5.56 | 8.1 | -0.13 | 36.2 | no edge shown yet |
| money_level+sharp_gap | total | 59-46 | 56.2 | 50.1 | 6.1 | +7.56 | 7.2 | -0.07 | 35.2 | no edge shown yet |
| money_moving+sharp_gap | total | 48-30 | 61.5 | 49.9 | 11.6 | +13.68 | 17.5 | 0.27 | 37.2 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.9 | 19.4 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 33-30 | 52.4 | 50.2 | 2.2 | -0.01 | -0.0 | 0.21 | 42.9 | no edge shown yet |
| follow_move+pin_value | total | 11-12 | 47.8 | 50.0 | -2.2 | -2.08 | -9.0 | -0.3 | 30.4 | keep collecting (23/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 44-27 | 62.0 | 49.9 | 12.0 | +13.1 | 18.4 | 0.56 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.7 | 4.9 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.8 | 25.2 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 25-24 | 51.0 | 49.9 | 1.1 | -1.12 | -2.3 | 0.59 | 49.0 | no edge shown yet |
| consensus_gap+money_level | total | 9-7 | 56.2 | 50.2 | 6.0 | +1.03 | 6.5 | -0.38 | 18.8 | keep collecting (16/30) |
| consensus_gap+money_moving | total | 8-3 | 72.7 | 50.0 | 22.8 | +4.2 | 38.2 | 0.18 | 36.4 | keep collecting (11/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.1 | -5.3 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 10-12 | 45.5 | 50.0 | -4.5 | -2.98 | -13.6 | 0.0 | 31.8 | keep collecting (22/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.7 | 16.9 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 18-20 | 47.4 | 49.9 | -2.6 | -3.67 | -9.7 | 1.39 | 68.4 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.7 | 0.3 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.8 | 23.0 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.8 | 28.0 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 8-7 | 53.3 | 49.7 | 3.7 | +0.27 | 1.8 | 0.4 | 40.0 | keep collecting (15/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.7 | 19.1 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.7 | 17.0 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 5-5 | 50.0 | 49.8 | 0.2 | -0.37 | -3.7 | 1.0 | 70.0 | keep collecting (10/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.6 | 30.4 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.4 | -30.4 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 4-6 | 40.0 | 50.1 | -10.1 | -2.28 | -22.8 | 0.7 | 50.0 | keep collecting (10/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.4 | -50.4 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.6 | -16.3 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 344-479 | 41.8 | 42.5 | -0.7 | -65.03 | -7.9 |  |  | DROP: below break-even |
| pin_move | both | 752-784 | 49.0 | 49.8 | -0.8 | -76.21 | -5.0 |  |  | DROP: below break-even |
| money_delta | both | 457-593 | 43.5 | 44.4 | -0.8 | -76.21 | -7.3 |  |  | DROP: below break-even |
| pin_rlm | both | 203-252 | 44.6 | 42.6 | 2.0 | +2.84 | 0.6 |  |  | DROP: below break-even |
| follow_move | both | 1280-1214 | 51.3 | 50.7 | 0.6 | -152.89 | -6.1 |  |  | no edge shown yet |
| rlm_ratio | both | 306-380 | 44.6 | 43.9 | 0.7 | -35.17 | -5.1 |  |  | DROP: below break-even |
| money_level | both | 1615-1232 | 56.7 | 55.0 | 1.8 | -116.4 | -4.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1266-1464 | 46.4 | 47.7 | -1.3 | -213.67 | -7.8 |  |  | DROP: below break-even |
| money_moving | both | 1281-1454 | 46.8 | 47.9 | -1.1 | -203.9 | -7.5 |  |  | DROP: below break-even |
| pin_value | both | 545-544 | 50.0 | 48.5 | 1.5 | +4.22 | 0.4 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 51.2 | 15.4 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 505-582 | 46.5 | 49.3 | -2.8 | -85.98 | -7.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 182-174 | 51.1 | 51.3 | -0.2 | -19.71 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 209-311 | 40.2 | 46.4 | -6.2 | -46.07 | -8.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 131-118 | 52.6 | 51.0 | 1.7 | +16.53 | 6.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 34-49 | 41.0 | 39.6 | 1.3 | +12.43 | 15.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 191-193 | 49.7 | 46.7 | 3.1 | +13.07 | 3.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 40-57 | 41.2 | 40.9 | 0.3 | +0.06 | 0.1 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 208-319 | 39.5 | 45.9 | -6.5 | -50.91 | -9.7 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 684-747 | 47.8 | 48.7 | -0.9 | -114.75 | -8.0 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 539-582 | 48.1 | 49.8 | -1.7 | -91.6 | -8.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 162-193 | 45.6 | 43.7 | 1.9 | -16.87 | -4.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 191-181 | 51.3 | 49.2 | 2.2 | -0.88 | -0.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 306-380 | 44.6 | 43.9 | 0.7 | -35.17 | -5.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 685-748 | 47.8 | 48.5 | -0.7 | -108.35 | -7.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 427-481 | 47.0 | 48.5 | -1.4 | -58.95 | -6.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 197-241 | 45.0 | 42.7 | 2.3 | +7.87 | 1.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 239-274 | 46.6 | 47.9 | -1.3 | -26.75 | -5.2 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 296-366 | 44.7 | 43.9 | 0.8 | -31.72 | -4.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1223-1404 | 46.6 | 47.7 | -1.2 | -189.19 | -7.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 188-211 | 47.1 | 44.3 | 2.9 | +5.91 | 1.5 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 236-239 | 49.7 | 49.5 | 0.1 | -17.5 | -3.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 170-186 | 47.8 | 45.1 | 2.7 | -4.66 | -1.3 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 429-489 | 46.7 | 48.3 | -1.6 | -63.83 | -7.0 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 57-57 | 50.0 | 47.0 | 3.0 | +12.37 | 10.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 162-193 | 45.6 | 43.7 | 1.9 | -16.87 | -4.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 203-252 | 44.6 | 42.6 | 2.0 | +2.84 | 0.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 54-45 | 54.5 | 48.8 | 5.8 | +4.54 | 4.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 240-280 | 46.2 | 48.0 | -1.8 | -31.86 | -6.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 306-380 | 44.6 | 43.9 | 0.7 | -35.17 | -5.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 230-285 | 44.7 | 45.2 | -0.6 | -47.7 | -9.3 |  |  | DROP: below break-even |
| money_level+money_moving | both | 870-784 | 52.6 | 52.1 | 0.5 | -79.45 | -4.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 848-776 | 52.2 | 51.9 | 0.3 | -79.82 | -4.9 |  |  | no edge shown yet |
| follow_move+money_level | both | 758-559 | 57.6 | 55.6 | 1.9 | -66.69 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 124-114 | 52.1 | 48.0 | 4.1 | +4.82 | 2.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 319-235 | 57.6 | 58.0 | -0.4 | -24.45 | -4.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 406-378 | 51.8 | 53.0 | -1.3 | -49.53 | -6.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 261-246 | 51.5 | 49.8 | 1.6 | -18.91 | -3.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 33-68 | 32.7 | 38.6 | -5.9 | -15.25 | -15.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 344-479 | 41.8 | 42.5 | -0.7 | -65.03 | -7.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 185-279 | 39.9 | 42.1 | -2.2 | -50.02 | -10.8 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 337-467 | 41.9 | 42.9 | -1.0 | -61.5 | -7.6 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 60-121 | 33.1 | 38.9 | -5.8 | -20.11 | -11.1 |  |  | DROP: below break-even |
| money_delta+money_level | both | 154-147 | 51.2 | 47.2 | 4.0 | +13.06 | 4.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 98-88 | 52.7 | 47.9 | 4.8 | +8.49 | 4.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 334-461 | 42.0 | 42.9 | -0.9 | -58.67 | -7.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 145-234 | 38.3 | 40.8 | -2.5 | -42.96 | -11.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 177-273 | 39.3 | 41.9 | -2.6 | -50.02 | -11.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 100-160 | 38.5 | 42.1 | -3.7 | -45.93 | -17.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 163-214 | 43.2 | 44.0 | -0.8 | -29.81 | -7.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 77-122 | 38.7 | 40.9 | -2.2 | -29.25 | -14.7 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.2 | 15.4 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 164-202 | 44.8 | 46.4 | -1.6 | -29.0 | -7.9 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 77-66 | 53.8 | 47.0 | 6.8 | +9.68 | 6.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 115-144 | 44.4 | 42.7 | 1.7 | -5.06 | -2.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 163-198 | 45.2 | 43.8 | 1.4 | -22.85 | -6.3 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 47-60 | 43.9 | 48.0 | -4.0 | -6.55 | -6.1 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 105-211 | 33.2 | 30.0 | 3.2 | -17.6 | -5.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 78-78 | 50.0 | 51.5 | -1.5 | -5.55 | -3.6 |  |  | no edge shown yet |
| rlm_quiet | total | 161-190 | 45.9 | 49.7 | -3.9 | -41.88 | -11.9 |  |  | DROP: below break-even |
| pin_move | moneyline | 175-179 | 49.4 | 48.5 | 1.0 | +2.84 | 0.8 |  |  | no edge shown yet |
| pin_move | spread | 280-310 | 47.5 | 50.4 | -3.0 | -55.21 | -9.4 |  |  | DROP: below break-even |
| pin_move | total | 297-295 | 50.2 | 49.9 | 0.3 | -23.84 | -4.0 |  |  | no edge shown yet |
| money_delta | moneyline | 88-239 | 26.9 | 31.1 | -4.2 | -59.55 | -18.2 |  |  | DROP: below break-even |
| money_delta | spread | 155-159 | 49.4 | 51.2 | -1.8 | -17.66 | -5.6 |  |  | no edge shown yet |
| money_delta | total | 214-195 | 52.3 | 49.8 | 2.6 | +1.0 | 0.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 57-121 | 32.0 | 31.0 | 1.1 | +0.37 | 0.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 34-32 | 51.5 | 51.2 | 0.3 | -0.99 | -1.5 |  |  | no edge shown yet |
| pin_rlm | total | 112-99 | 53.1 | 49.7 | 3.3 | +3.46 | 1.6 |  |  | no edge shown yet |
| follow_move | moneyline | 459-366 | 55.6 | 52.5 | 3.2 | -53.62 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 365-385 | 48.7 | 49.7 | -1.0 | -52.82 | -7.0 |  |  | DROP: below break-even |
| follow_move | total | 456-463 | 49.6 | 49.9 | -0.3 | -46.46 | -5.1 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 69-155 | 30.8 | 31.4 | -0.6 | -26.6 | -11.9 |  |  | DROP: below break-even |
| rlm_ratio | spread | 58-57 | 50.4 | 50.4 | 0.0 | -4.44 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | total | 179-168 | 51.6 | 49.8 | 1.8 | -4.13 | -1.2 |  |  | no edge shown yet |
| money_level | moneyline | 627-277 | 69.4 | 66.6 | 2.8 | -53.94 | -6.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 459-457 | 50.1 | 48.9 | 1.2 | -43.8 | -4.8 |  |  | no edge shown yet |
| money_level | total | 529-498 | 51.5 | 50.1 | 1.4 | -18.65 | -1.8 |  |  | no edge shown yet |
| sharp_gap | moneyline | 324-504 | 39.1 | 43.0 | -3.8 | -108.15 | -13.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 461-447 | 50.8 | 49.4 | 1.3 | -31.25 | -3.4 |  |  | no edge shown yet |
| sharp_gap | total | 481-513 | 48.4 | 49.9 | -1.5 | -74.26 | -7.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 341-483 | 41.4 | 43.9 | -2.5 | -85.21 | -10.3 |  |  | DROP: below break-even |
| money_moving | spread | 458-450 | 50.4 | 49.4 | 1.1 | -37.12 | -4.1 |  |  | no edge shown yet |
| money_moving | total | 482-521 | 48.1 | 49.9 | -1.9 | -81.57 | -8.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-69 | 28.1 | 35.4 | -7.2 | +20.21 | 21.0 |  |  | DROP: below break-even |
| pin_value | spread | 246-226 | 52.1 | 49.5 | 2.6 | -11.76 | -2.5 |  |  | no edge shown yet |
| pin_value | total | 272-249 | 52.2 | 50.1 | 2.2 | -4.22 | -0.8 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.7 | 46.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 231-346 | 40.0 | 49.0 | -8.9 | -89.75 | -15.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 120-99 | 54.8 | 48.8 | 6.0 | +3.66 | 1.7 |  |  | no edge shown yet |
| consensus_gap | total | 154-137 | 52.9 | 50.2 | 2.7 | +0.1 | 0.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 227-144 | 61.2 | 61.3 | -0.1 | -20.69 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 210-145 | 59.2 | 60.8 | -1.6 | -25.7 | -7.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 305-464 | 39.7 | 42.9 | -3.3 | -81.61 | -10.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 79-94 | 45.7 | 53.5 | -7.8 | -29.83 | -17.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 10-50 | 16.7 | 30.7 | -14.0 | -17.86 | -29.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 105-211 | 33.2 | 30.0 | 3.2 | -17.6 | -5.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 168-100 | 62.7 | 67.3 | -4.6 | -21.04 | -7.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 81-189 | 30.0 | 43.6 | -13.6 | -35.95 | -13.3 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.6 pts from its base (43.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 323-129 | 71.5 | 67.5 | 4.0 | -30.98 | -6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 172-206 | 45.5 | 46.1 | -0.6 | -39.22 | -10.4 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 82-217 | 27.4 | 30.7 | -3.3 | -43.85 | -14.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 80-216 | 27.0 | 30.7 | -3.7 | -45.04 | -15.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 79-197 | 28.6 | 42.7 | -14.0 | -41.69 | -15.1 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -14.0 pts from its base (42.7%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 164-208 | 44.1 | 45.2 | -1.1 | -42.25 | -11.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 51-130 | 28.2 | 29.8 | -1.6 | -22.51 | -12.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 52-132 | 28.3 | 29.8 | -1.5 | -24.91 | -13.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 53-49 | 52.0 | 52.8 | -0.9 | +17.22 | 16.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-33 | 31.2 | 31.9 | -0.7 | +11.63 | 24.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-39 | 17.0 | 31.1 | -14.1 | -10.16 | -21.6 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 138-136 | 50.4 | 49.1 | 1.3 | -11.63 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 39-80 | 32.8 | 31.4 | 1.4 | -16.66 | -14.0 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 69-155 | 30.8 | 31.4 | -0.6 | -26.6 | -11.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 72-103 | 41.1 | 42.6 | -1.4 | -3.5 | -2.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 56-114 | 32.9 | 31.0 | 1.9 | +5.97 | 3.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 67-147 | 31.3 | 31.5 | -0.2 | -21.72 | -10.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 42-80 | 34.4 | 31.0 | 3.4 | +3.45 | 2.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 46-75 | 38.0 | 30.4 | 7.7 | +1.2 | 1.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 33-63 | 34.4 | 31.9 | 2.5 | -6.92 | -7.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 70-109 | 39.1 | 41.8 | -2.7 | -10.07 | -5.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 25-67 | 27.2 | 30.2 | -3.1 | -21.9 | -23.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 39-80 | 32.8 | 31.4 | 1.4 | -16.66 | -14.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 57-121 | 32.0 | 31.0 | 1.1 | +0.37 | 0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 47-126 | 27.2 | 29.8 | -2.6 | -24.75 | -14.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 69-155 | 30.8 | 31.4 | -0.6 | -26.6 | -11.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 18-89 | 16.8 | 30.9 | -14.1 | -24.85 | -23.2 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 17-52 | 24.6 | 33.5 | -8.9 | +2.23 | 3.2 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 26-55 | 32.1 | 32.4 | -0.3 | -8.2 | -10.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 32-70 | 31.4 | 31.4 | 0.0 | -6.99 | -6.8 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 4-18 | 18.2 | 29.3 | -11.2 | -5.3 | -24.1 |  |  | keep collecting (22/30) |
| money_moving+pin_value | moneyline | 13-38 | 25.5 | 33.4 | -7.9 | +9.89 | 19.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 9-13 | 40.9 | 40.6 | 0.3 | +6.3 | 28.6 |  |  | keep collecting (22/30) |
| pin_rlm+pin_value | moneyline | 6-12 | 33.3 | 29.3 | 4.0 | +11.45 | 63.6 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | moneyline | 13-42 | 23.6 | 34.6 | -11.0 | +5.89 | 10.7 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 46-97 | 32.2 | 32.8 | -0.6 | -27.66 | -19.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 25-30 | 45.5 | 35.3 | 10.1 | +12.9 | 23.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 38-85 | 30.9 | 32.0 | -1.1 | -23.75 | -19.3 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 101-66 | 60.5 | 65.2 | -4.7 | -13.47 | -8.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 15-15 | 50.0 | 36.2 | 13.8 | +4.07 | 13.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 18-22 | 45.0 | 38.6 | 6.4 | +0.53 | 1.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 31-76 | 29.0 | 30.5 | -1.5 | -25.42 | -23.8 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 7-8 | 46.7 | 65.2 | -18.5 | -4.17 | -27.8 |  |  | keep collecting (15/30) |
| follow_move+pin_value | moneyline | 5-10 | 33.3 | 40.4 | -7.0 | +4.75 | 31.7 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | moneyline | 3-7 | 30.0 | 29.3 | 0.7 | +6.5 | 65.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 2-3 | 40.0 | 29.3 | 10.7 | -0.1 | -2.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 43-33 | 56.6 | 48.1 | 8.5 | +3.72 | 4.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 58-54 | 51.8 | 48.6 | 3.2 | -4.52 | -4.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 35-39 | 47.3 | 49.2 | -1.9 | -9.0 | -12.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 5-5 | 50.0 | 50.7 | -0.7 | -0.7 | -7.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | spread | 84-63 | 57.1 | 48.8 | 8.3 | +8.8 | 6.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 7-5 | 58.3 | 50.6 | 7.7 | +0.92 | 7.7 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | spread | 57-54 | 51.4 | 48.8 | 2.5 | -5.41 | -4.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 213-216 | 49.7 | 49.2 | 0.4 | -23.25 | -5.4 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 177-210 | 45.7 | 50.1 | -4.4 | -48.7 | -12.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 25-25 | 50.0 | 50.6 | -0.6 | -2.12 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 80-72 | 52.6 | 49.0 | 3.7 | -2.21 | -1.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 58-57 | 50.4 | 50.4 | 0.0 | -4.44 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 214-215 | 49.9 | 49.3 | 0.6 | -21.11 | -4.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 158-175 | 47.4 | 49.9 | -2.4 | -32.16 | -9.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | spread | 32-32 | 50.0 | 51.2 | -1.2 | -2.82 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 114-120 | 48.7 | 49.0 | -0.3 | -21.5 | -9.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 56-56 | 50.0 | 50.3 | -0.3 | -5.37 | -4.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 453-442 | 50.6 | 49.4 | 1.2 | -33.62 | -3.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 34-32 | 51.5 | 51.2 | 0.3 | -0.99 | -1.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 111-114 | 49.3 | 50.0 | -0.7 | -16.45 | -7.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 31-33 | 48.4 | 50.6 | -2.1 | -4.81 | -7.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 161-175 | 47.9 | 49.9 | -2.0 | -29.43 | -8.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | spread | 12-13 | 48.0 | 51.6 | -3.6 | -2.37 | -9.5 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_ratio | spread | 25-25 | 50.0 | 50.6 | -0.6 | -2.12 | -4.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 34-32 | 51.5 | 51.2 | 0.3 | -0.99 | -1.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 10-9 | 52.6 | 49.8 | 2.8 | -0.35 | -1.8 |  |  | keep collecting (19/30) |
| pin_value+sharp_gap | spread | 114-120 | 48.7 | 49.1 | -0.4 | -21.56 | -9.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 58-57 | 50.4 | 50.4 | 0.0 | -4.44 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 200-206 | 49.3 | 48.8 | 0.5 | -25.29 | -6.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 31-34 | 47.7 | 49.9 | -2.3 | -6.19 | -9.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 350-339 | 50.8 | 48.9 | 1.9 | -24.04 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 71-61 | 53.8 | 48.1 | 5.7 | -0.31 | -0.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 349-340 | 50.7 | 48.9 | 1.8 | -25.96 | -3.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 140-164 | 46.1 | 49.4 | -3.4 | -38.07 | -12.5 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 122-123 | 49.8 | 48.5 | 1.3 | -17.87 | -7.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 17-16 | 51.5 | 51.2 | 0.3 | -1.46 | -4.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 53-63 | 45.7 | 50.6 | -4.9 | -14.99 | -12.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 54-51 | 51.4 | 49.9 | 1.5 | -2.34 | -2.2 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 92-100 | 47.9 | 50.6 | -2.7 | -16.82 | -8.8 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 43-33 | 56.6 | 51.0 | 5.6 | +4.68 | 6.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 91-98 | 48.1 | 50.6 | -2.4 | -15.8 | -8.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 78-78 | 50.0 | 51.5 | -1.5 | -5.55 | -3.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 20-8 | 71.4 | 51.6 | 19.8 | +10.25 | 36.6 |  |  | keep collecting (28/30) |
| rlm_quiet+sharp_gap | spread | 35-21 | 62.5 | 51.7 | 10.8 | +11.08 | 19.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 16-17 | 48.5 | 50.3 | -1.9 | -2.61 | -7.9 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 48-60 | 44.4 | 51.4 | -6.9 | -16.24 | -15.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 22-32 | 40.7 | 50.1 | -9.4 | -12.38 | -22.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.7 | 46.3 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 19-22 | 46.3 | 51.4 | -5.0 | -4.81 | -11.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 23-23 | 50.0 | 51.8 | -1.8 | -1.71 | -3.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 34-21 | 61.8 | 51.7 | 10.1 | +10.13 | 18.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 44-45 | 49.4 | 51.9 | -2.4 | -4.1 | -4.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 10-3 | 76.9 | 52.0 | 24.9 | +6.27 | 48.2 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_quiet | spread | 4-3 | 57.1 | 51.6 | 5.6 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | spread | 9-9 | 50.0 | 50.4 | -0.4 | -1.03 | -5.7 |  |  | keep collecting (18/30) |
| follow_move+money_delta | total | 131-125 | 51.2 | 49.8 | 1.4 | -5.04 | -2.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 294-300 | 49.5 | 50.1 | -0.6 | -32.81 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 288-292 | 49.7 | 50.1 | -0.4 | -30.08 | -5.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 465-498 | 48.3 | 49.9 | -1.6 | -73.96 | -7.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 80-74 | 51.9 | 50.3 | 1.6 | -3.1 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 43-30 | 58.9 | 50.1 | 8.8 | +8.31 | 11.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 90-78 | 53.6 | 50.2 | 3.4 | +2.05 | 1.2 |  |  | no edge shown yet |
| follow_move+money_moving | total | 299-325 | 47.9 | 49.9 | -2.0 | -52.29 | -8.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 307-325 | 48.6 | 49.9 | -1.3 | -44.99 | -7.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 165-148 | 52.7 | 50.0 | 2.7 | +2.01 | 0.6 |  |  | no edge shown yet |
| money_level+pin_value | total | 132-115 | 53.4 | 50.2 | 3.2 | +3.13 | 1.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 116-112 | 50.9 | 50.0 | 0.9 | -7.35 | -3.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 161-190 | 45.9 | 49.7 | -3.9 | -41.88 | -11.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 197-203 | 49.2 | 49.9 | -0.6 | -23.29 | -5.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 98-126 | 43.8 | 49.7 | -6.0 | -36.19 | -16.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 163-150 | 52.1 | 49.8 | 2.3 | -0.84 | -0.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 235-224 | 51.2 | 50.1 | 1.1 | -10.42 | -2.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 106-99 | 51.7 | 50.0 | 1.7 | -3.42 | -1.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 112-116 | 49.1 | 50.0 | -0.9 | -15.14 | -6.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 113-118 | 48.9 | 50.0 | -1.1 | -16.19 | -7.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 70-68 | 50.7 | 50.1 | 0.6 | -5.6 | -4.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 72-68 | 51.4 | 50.1 | 1.3 | -3.82 | -2.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 60-47 | 56.1 | 50.1 | 5.9 | +6.4 | 6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 25-16 | 61.0 | 49.9 | 11.0 | +6.19 | 15.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 19-15 | 55.9 | 49.8 | 6.1 | +2.13 | 6.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 46-61 | 43.0 | 49.7 | -6.7 | -18.8 | -17.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 163-147 | 52.6 | 49.8 | 2.8 | +2.16 | 0.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 92-122 | 43.0 | 49.7 | -6.7 | -37.64 | -17.6 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 75-66 | 53.2 | 49.8 | 3.4 | +2.5 | 1.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 90-87 | 50.8 | 49.7 | 1.1 | -4.56 | -2.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 198-205 | 49.1 | 49.9 | -0.8 | -24.33 | -6.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 224-236 | 48.7 | 49.9 | -1.2 | -31.27 | -6.8 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 35-44 | 44.3 | 49.8 | -5.4 | -12.02 | -15.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.51 | 6.0 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | total | 25-13 | 65.8 | 50.0 | 15.8 | +9.3 | 24.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 98-88 | 52.7 | 49.7 | 3.0 | +1.91 | 1.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 179-168 | 51.6 | 49.8 | 1.8 | -4.13 | -1.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 46-34 | 57.5 | 49.7 | 7.8 | +8.22 | 10.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 75-58 | 56.4 | 49.8 | 6.6 | +10.48 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 109-95 | 53.4 | 49.7 | 3.7 | +4.72 | 2.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 173-163 | 51.5 | 49.8 | 1.7 | -4.62 | -1.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 112-99 | 53.1 | 49.7 | 3.3 | +3.46 | 1.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 106-90 | 54.1 | 49.8 | 4.3 | +7.08 | 3.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 39-32 | 54.9 | 49.8 | 5.2 | +3.29 | 4.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 98-88 | 52.7 | 49.7 | 3.0 | +1.91 | 1.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 112-99 | 53.1 | 49.7 | 3.3 | +3.46 | 1.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 42-33 | 56.0 | 49.8 | 6.2 | +4.99 | 6.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 179-168 | 51.6 | 49.8 | 1.8 | -4.13 | -1.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 64-52 | 55.2 | 49.7 | 5.5 | +6.74 | 5.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 103-81 | 56.0 | 49.7 | 6.2 | +13.28 | 7.2 |  |  | no edge shown yet |
| money_delta+pin_value | total | 51-37 | 58.0 | 49.8 | 8.1 | +9.11 | 10.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 73-94 | 43.7 | 49.8 | -6.0 | -26.91 | -16.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 42-52 | 44.7 | 49.7 | -5.0 | -13.61 | -14.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 78-100 | 43.8 | 49.7 | -5.9 | -28.45 | -16.0 |  |  | DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 207-295 | 41.2 | -1.2 | -6.3 |  |
| rlm_quiet | close | 3k+ bets | 101-132 | 43.3 | 0.7 | -8.4 |  |
| rlm_quiet | close | <1k bets | 36-52 | 40.9 | -1.5 | -15.8 |  |
| rlm_quiet | close | pin $1-2k | 92-149 | 38.2 | -6.0 | -17.6 |  |
| rlm_quiet | close | pin $2k+ | 107-128 | 45.5 | 6.7 | 2.9 |  |
| rlm_quiet | close | pin limit <$1k | 57-58 | 49.6 | 0.1 | -4.8 |  |
| pin_move | close | 1-3k bets | 465-460 | 50.3 | 0.7 | -1.4 |  |
| pin_move | close | 3k+ bets | 196-227 | 46.3 | -3.7 | -11.6 |  |
| pin_move | close | <1k bets | 91-94 | 49.2 | -1.0 | -5.8 |  |
| pin_move | close | pin $1-2k | 338-354 | 48.8 | -1.2 | -4.5 |  |
| pin_move | close | pin $2k+ | 285-309 | 48.0 | -1.6 | -7.8 |  |
| pin_move | close | pin limit <$1k | 129-121 | 51.6 | 2.0 | 0.5 |  |
| money_delta | close | 1-3k bets | 275-351 | 43.9 | -0.8 | -7.3 |  |
| money_delta | close | 3k+ bets | 130-158 | 45.1 | 1.1 | -1.0 |  |
| money_delta | close | <1k bets | 52-84 | 38.2 | -4.9 | -20.4 |  |
| money_delta | close | pin $1-2k | 166-164 | 50.3 | 4.0 | 4.1 |  |
| money_delta | close | pin $2k+ | 124-162 | 43.4 | 1.5 | -8.0 |  |
| money_delta | close | pin limit <$1k | 63-75 | 45.7 | -3.7 | -9.3 |  |
| pin_rlm | close | 1-3k bets | 122-146 | 45.5 | 3.1 | 6.8 |  |
| pin_rlm | close | 3k+ bets | 53-75 | 41.4 | -1.3 | -12.8 |  |
| pin_rlm | close | <1k bets | 28-31 | 47.5 | 4.5 | 1.6 |  |
| pin_rlm | close | pin $1-2k | 86-102 | 45.7 | 1.3 | 2.1 |  |
| pin_rlm | close | pin $2k+ | 64-106 | 37.6 | 0.7 | -8.5 |  |
| pin_rlm | close | pin limit <$1k | 53-44 | 54.6 | 5.7 | 13.9 |  |
| follow_move | close | 1-3k bets | 791-740 | 51.7 | 1.2 | -4.6 |  |
| follow_move | close | 3k+ bets | 318-308 | 50.8 | 0.2 | -6.2 |  |
| follow_move | close | <1k bets | 171-163 | 51.2 | -0.6 | -12.1 |  |
| follow_move | close | pin $1-2k | 385-437 | 46.8 | -3.4 | -12.2 |  |
| follow_move | close | pin $2k+ | 355-320 | 52.6 | 1.9 | -3.3 |  |
| follow_move | close | pin limit <$1k | 157-150 | 51.1 | 1.3 | -2.5 |  |
| rlm_ratio | close | 1-3k bets | 187-246 | 43.2 | -0.7 | -6.4 |  |
| rlm_ratio | close | 3k+ bets | 80-89 | 47.3 | 3.4 | -0.4 |  |
| rlm_ratio | close | <1k bets | 39-45 | 46.4 | 2.6 | -7.9 |  |
| rlm_ratio | close | pin $1-2k | 107-120 | 47.1 | 1.3 | -2.5 |  |
| rlm_ratio | close | pin $2k+ | 63-92 | 40.6 | 2.2 | -11.0 |  |
| rlm_ratio | close | pin limit <$1k | 59-55 | 51.8 | 2.5 | -0.2 |  |
| money_level | close | 1-3k bets | 1005-731 | 57.9 | 2.8 | -2.3 |  |
| money_level | close | 3k+ bets | 396-340 | 53.8 | -0.9 | -6.4 |  |
| money_level | close | <1k bets | 214-157 | 57.7 | 2.5 | -6.5 |  |
| money_level | close | pin $1-2k | 475-424 | 52.8 | -0.6 | -6.2 |  |
| money_level | close | pin $2k+ | 436-357 | 55.0 | -1.6 | -8.7 |  |
| money_level | close | pin limit <$1k | 183-166 | 52.4 | 2.1 | -0.5 |  |
| sharp_gap | close | 1-3k bets | 763-898 | 45.9 | -1.6 | -8.7 |  |
| sharp_gap | close | 3k+ bets | 337-376 | 47.3 | -0.4 | -3.2 |  |
| sharp_gap | close | <1k bets | 166-186 | 47.2 | -0.9 | -11.8 |  |
| sharp_gap | close | pin $1-2k | 410-456 | 47.3 | -1.2 | -6.6 |  |
| sharp_gap | close | pin $2k+ | 351-412 | 46.0 | -0.6 | -5.7 |  |
| sharp_gap | close | pin limit <$1k | 160-174 | 47.9 | -1.6 | -5.6 |  |
| money_moving | close | 1-3k bets | 777-891 | 46.6 | -1.3 | -8.2 |  |
| money_moving | close | 3k+ bets | 340-375 | 47.6 | -0.5 | -3.7 |  |
| money_moving | close | <1k bets | 164-184 | 47.1 | -0.8 | -10.6 |  |
| money_moving | close | pin $1-2k | 411-457 | 47.4 | -1.5 | -6.7 |  |
| money_moving | close | pin $2k+ | 357-406 | 46.8 | 0.1 | -4.7 |  |
| money_moving | close | pin limit <$1k | 160-180 | 47.1 | -2.4 | -7.2 |  |
| pin_value | close | 1-3k bets | 347-336 | 50.8 | 2.3 | 2.9 |  |
| pin_value | close | 3k+ bets | 122-147 | 45.4 | -3.8 | -12.1 |  |
| pin_value | close | <1k bets | 74-60 | 55.2 | 7.8 | 11.8 |  |
| pin_value | close | pin $1-2k | 250-271 | 48.0 | -0.7 | -4.0 |  |
| pin_value | close | pin $2k+ | 160-178 | 47.3 | 0.0 | -1.6 |  |
| pin_value | close | pin limit <$1k | 135-95 | 58.7 | 8.8 | 13.3 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.3 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.3 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 313-351 | 47.1 | -2.4 | -8.0 |  |
| consensus_gap | close | 3k+ bets | 129-142 | 47.6 | -3.1 | -1.5 |  |
| consensus_gap | close | <1k bets | 62-87 | 41.6 | -4.2 | -18.5 |  |
| consensus_gap | close | pin $1-2k | 152-153 | 49.8 | -0.1 | 1.4 |  |
| consensus_gap | close | pin $2k+ | 155-147 | 51.3 | -1.1 | 0.1 |  |
| consensus_gap | close | pin limit <$1k | 62-56 | 52.5 | 2.6 | 2.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 117-106 | 52.5 | 1.4 | -1.5 |  |
| consensus_gap+money_level | close | 1-3k bets | 206-136 | 60.2 | 1.9 | 0.5 |  |
| consensus_gap+money_moving | close | 1-3k bets | 131-188 | 41.1 | -5.4 | -10.1 |  |
| consensus_gap+pin_move | close | 1-3k bets | 82-67 | 55.0 | 4.6 | 14.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 121-129 | 48.4 | 1.7 | -0.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 129-193 | 40.1 | -5.8 | -11.6 |  |
| follow_move+money_level | close | 1-3k bets | 487-344 | 58.6 | 3.3 | -2.7 |  |
| follow_move+money_moving | close | 1-3k bets | 433-468 | 48.1 | -0.6 | -7.0 |  |
| follow_move+pin_move | close | 1-3k bets | 326-347 | 48.4 | -1.0 | -7.2 |  |
| follow_move+pin_value | close | 1-3k bets | 115-107 | 51.8 | 2.8 | 2.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 434-469 | 48.1 | -0.4 | -6.4 |  |
| money_level+money_moving | close | 1-3k bets | 547-479 | 53.3 | 1.2 | -3.4 |  |
| money_level+pin_move | close | 1-3k bets | 265-225 | 54.1 | 1.5 | -1.7 |  |
| money_level+pin_value | close | 1-3k bets | 170-146 | 53.8 | 4.2 | 0.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 528-473 | 52.7 | 0.9 | -3.7 |  |
| money_moving+pin_move | close | 1-3k bets | 269-282 | 48.8 | 0.3 | -2.4 |  |
| money_moving+pin_value | close | 1-3k bets | 150-169 | 47.0 | -0.8 | -5.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 735-856 | 46.2 | -1.5 | -7.9 |  |
| pin_move+pin_value | close | 1-3k bets | 146-140 | 51.0 | 1.4 | -0.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 273-288 | 48.7 | 0.3 | -2.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 151-175 | 46.3 | -1.5 | -6.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 207-295 | 41.2 | -1.2 | -6.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 105-179 | 37.0 | -4.8 | -13.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-71 | 33.0 | -6.0 | -16.8 |  |
| follow_move+money_delta | close | 1-3k bets | 139-173 | 44.6 | -1.3 | -9.8 |  |
| money_delta+money_level | close | 1-3k bets | 98-91 | 51.9 | 4.0 | 6.1 |  |
| money_delta+money_moving | close | 1-3k bets | 202-281 | 41.8 | -1.3 | -8.9 |  |
| money_delta+pin_value | close | 1-3k bets | 59-53 | 52.7 | 4.6 | 4.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 201-278 | 42.0 | -1.2 | -8.5 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 98-113 | 46.4 | -0.3 | -2.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 24-30 | 44.4 | 4.9 | 24.2 |  |
| money_level+pin_rlm | close | 1-3k bets | 50-40 | 55.6 | 7.9 | 7.5 |  |
| pin_move+pin_rlm | close | 1-3k bets | 112-121 | 48.1 | 4.0 | 5.8 |  |
| pin_rlm+pin_value | close | 1-3k bets | 35-32 | 52.2 | 5.6 | 21.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 122-146 | 45.5 | 3.1 | 6.8 |  |
| money_delta+pin_rlm | close | 1-3k bets | 68-82 | 45.3 | 2.5 | 3.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 117-138 | 45.9 | 3.3 | 8.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 30-38 | 44.1 | 2.9 | 9.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 187-246 | 43.2 | -0.7 | -6.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 97-129 | 42.9 | -1.2 | -11.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 81-75 | 51.9 | 3.5 | 0.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 180-235 | 43.4 | -0.6 | -5.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 97-107 | 47.5 | 2.7 | -1.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 33-28 | 54.1 | 6.0 | 4.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 187-246 | 43.2 | -0.7 | -6.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 19-42 | 31.1 | -6.4 | -10.9 |  |
| follow_move+pin_rlm | close | 1-3k bets | 91-116 | 44.0 | 0.5 | -7.8 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 99-175 | 36.1 | -5.5 | -14.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 93-128 | 42.1 | -1.9 | -9.4 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 41-76 | 35.0 | -5.0 | -19.5 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 91-116 | 44.0 | 0.5 | -7.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 83-154 | 35.0 | -5.4 | -14.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 57-99 | 36.5 | -6.2 | -20.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 24-32 | 42.9 | -3.8 | 1.0 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.4 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 50-47 | 51.5 | -0.2 | -4.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 53-82 | 39.3 | -8.3 | -0.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 41-38 | 51.9 | -0.2 | -1.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 7-12 | 36.8 | -6.3 | -9.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 49-48 | 50.5 | 2.6 | 1.4 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 7-12 | 36.8 | -4.9 | -9.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 53-83 | 39.0 | -8.2 | 0.3 |  |
| follow_move+money_moving | close | 3k+ bets | 170-187 | 47.6 | -0.9 | -7.9 |  |
| follow_move+pin_move | close | 3k+ bets | 154-168 | 47.8 | -2.3 | -8.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 49-56 | 46.7 | 2.9 | -0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 52-56 | 48.1 | -1.6 | -9.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 80-89 | 47.3 | 3.4 | -0.4 |  |
| follow_move+sharp_gap | close | 3k+ bets | 169-186 | 47.6 | -0.4 | -6.5 |  |
| money_moving+pin_move | close | 3k+ bets | 108-140 | 43.5 | -4.9 | -15.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 52-72 | 41.9 | -0.7 | -11.6 |  |
| money_moving+pin_value | close | 3k+ bets | 65-82 | 44.2 | -4.6 | -12.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 77-86 | 47.2 | 3.4 | -0.8 |  |
| money_moving+sharp_gap | close | 3k+ bets | 328-363 | 47.5 | -0.3 | -3.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 50-64 | 43.9 | -0.5 | -8.0 |  |
| pin_move+pin_value | close | 3k+ bets | 57-72 | 44.2 | -5.5 | -16.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 51-56 | 47.7 | 2.4 | -0.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 106-141 | 42.9 | -5.2 | -15.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 14-21 | 40.0 | -8.5 | -24.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 49-56 | 46.7 | 2.9 | -0.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 53-75 | 41.4 | -1.3 | -12.8 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 15-15 | 50.0 | -0.3 | -5.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 65-83 | 43.9 | -5.1 | -12.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 80-89 | 47.3 | 3.4 | -0.4 |  |
| follow_move+money_delta | close | 3k+ bets | 65-77 | 45.8 | 1.2 | -5.6 |  |
| money_level+money_moving | close | 3k+ bets | 211-202 | 51.1 | -1.0 | -5.4 |  |
| money_level+sharp_gap | close | 3k+ bets | 205-199 | 50.7 | -1.1 | -4.9 |  |
| follow_move+money_level | close | 3k+ bets | 169-136 | 55.4 | -0.4 | -7.1 |  |
| money_level+rlm_ratio | close | 3k+ bets | 26-19 | 57.8 | 9.8 | 18.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 78-71 | 52.3 | -5.5 | -11.5 |  |
| money_level+pin_move | close | 3k+ bets | 91-102 | 47.2 | -7.1 | -15.6 |  |
| money_level+pin_value | close | 3k+ bets | 64-77 | 45.4 | -5.1 | -15.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 13-20 | 39.4 | -1.3 | -10.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 101-132 | 43.3 | 0.7 | -8.4 |  |
| money_delta+money_moving | close | 3k+ bets | 99-121 | 45.0 | 2.0 | 2.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 44-60 | 42.3 | 0.8 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 58-76 | 43.3 | 0.7 | -8.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 55-75 | 42.3 | -0.3 | -10.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-28 | 39.1 | -1.7 | 17.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 30-44 | 40.5 | -1.1 | -13.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 97-118 | 45.1 | 2.2 | 2.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 55-69 | 44.4 | 0.6 | -6.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 25-38 | 39.7 | -1.9 | -14.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 16-23 | 41.0 | -8.4 | -22.0 |  |
| money_delta+money_level | close | 3k+ bets | 41-33 | 55.4 | 8.3 | 12.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 16-14 | 53.3 | 6.7 | 14.2 |  |
| money_delta+pin_value | close | 3k+ bets | 29-26 | 52.7 | 4.5 | -0.3 |  |
| money_delta+pin_move | close | 3k+ bets | 52-64 | 44.8 | -1.3 | -10.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 34-40 | 45.9 | 2.7 | -4.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 45-41 | 52.3 | 8.9 | 10.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.3 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 112-99 | 53.1 | 0.9 | -8.9 |  |
| money_level+sharp_gap | close | <1k bets | 115-100 | 53.5 | 0.9 | -9.0 |  |
| money_moving+sharp_gap | close | <1k bets | 160-181 | 46.9 | -0.9 | -11.3 |  |
| consensus_gap+money_level | close | <1k bets | 35-28 | 55.6 | -1.1 | -14.4 |  |
| consensus_gap+money_moving | close | <1k bets | 25-41 | 37.9 | -6.0 | -19.1 |  |
| consensus_gap+pin_move | close | <1k bets | 8-13 | 38.1 | -12.5 | -17.2 |  |
| consensus_gap+pin_value | close | <1k bets | 20-16 | 55.6 | 13.0 | 31.0 |  |
| consensus_gap+sharp_gap | close | <1k bets | 26-43 | 37.7 | -6.2 | -20.5 |  |
| money_level+pin_move | close | <1k bets | 50-48 | 51.0 | -1.8 | -8.3 |  |
| money_level+pin_value | close | <1k bets | 27-22 | 55.1 | 5.5 | 2.8 |  |
| money_moving+pin_move | close | <1k bets | 50-56 | 47.2 | -0.6 | -5.2 |  |
| money_moving+pin_value | close | <1k bets | 24-22 | 52.2 | 6.6 | 19.2 |  |
| pin_move+pin_value | close | <1k bets | 33-26 | 55.9 | 7.2 | 11.9 |  |
| pin_move+sharp_gap | close | <1k bets | 50-57 | 46.7 | -1.5 | -9.1 |  |
| pin_value+sharp_gap | close | <1k bets | 24-21 | 53.3 | 7.4 | 21.9 |  |
| follow_move+money_delta | close | <1k bets | 26-35 | 42.6 | -1.2 | -14.7 |  |
| follow_move+money_moving | close | <1k bets | 81-89 | 47.6 | -1.4 | -12.3 |  |
| follow_move+pin_move | close | <1k bets | 59-64 | 48.0 | -2.5 | -10.4 |  |
| follow_move+sharp_gap | close | <1k bets | 82-90 | 47.7 | -1.9 | -14.5 |  |
| money_delta+money_moving | close | <1k bets | 36-65 | 35.6 | -5.5 | -23.0 |  |
| money_delta+pin_move | close | <1k bets | 14-25 | 35.9 | -9.1 | -30.1 |  |
| money_delta+sharp_gap | close | <1k bets | 36-65 | 35.6 | -5.5 | -23.0 |  |
| follow_move+rlm_quiet | close | <1k bets | 36-52 | 40.9 | -1.5 | -15.8 |  |
| follow_move+rlm_ratio | close | <1k bets | 39-45 | 46.4 | 2.6 | -7.9 |  |
| money_delta+rlm_quiet | close | <1k bets | 13-17 | 43.3 | 3.1 | -10.4 |  |
| money_delta+rlm_ratio | close | <1k bets | 21-28 | 42.9 | 0.2 | -13.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 23-23 | 50.0 | 8.0 | 5.8 |  |
| money_moving+rlm_ratio | close | <1k bets | 39-45 | 46.4 | 2.6 | -7.9 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 18-20 | 47.4 | 6.3 | -3.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 22-24 | 47.8 | 5.4 | -3.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 39-45 | 46.4 | 2.6 | -7.9 |  |
| follow_move+money_level | close | <1k bets | 102-76 | 57.3 | 0.6 | -10.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-22 | 24.1 | -11.3 | -35.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 3-7 | 30.0 | -3.5 | 12.2 |  |
| money_delta+pin_rlm | close | <1k bets | 13-22 | 37.1 | -4.1 | -20.4 |  |
| money_moving+pin_rlm | close | <1k bets | 28-31 | 47.5 | 4.5 | 1.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 28-31 | 47.5 | 4.5 | 1.6 |  |
| money_delta+pin_value | close | <1k bets | 10-9 | 52.6 | 6.7 | 18.7 |  |
| consensus_gap+follow_move | close | <1k bets | 15-21 | 41.7 | -9.7 | -33.7 |  |
| follow_move+pin_rlm | close | <1k bets | 22-21 | 51.2 | 6.4 | 0.3 |  |
| follow_move+pin_value | close | <1k bets | 24-17 | 58.5 | 9.5 | 11.4 |  |
| pin_move+pin_rlm | close | <1k bets | 26-26 | 50.0 | 5.2 | 3.1 |  |
| pin_move+rlm_quiet | close | <1k bets | 15-17 | 46.9 | 1.4 | -1.7 |  |
| pin_move+rlm_ratio | close | <1k bets | 22-23 | 48.9 | 3.1 | -5.0 |  |
| pin_rlm+pin_value | close | <1k bets | 8-4 | 66.7 | 22.4 | 55.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 11-8 | 57.9 | 14.6 | 13.4 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 22-21 | 51.2 | 6.4 | 0.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 7-5 | 58.3 | 8.8 | 12.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 6-2 | 75.0 | 26.2 | 43.0 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -7.2 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-23 | 39.5 | -5.0 | -21.1 |  |
| money_level+rlm_ratio | close | <1k bets | 17-20 | 45.9 | 0.1 | -10.6 |  |
| money_level+pin_rlm | close | <1k bets | 11-12 | 47.8 | 2.6 | -5.8 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-6 | 14.3 | -23.3 | -72.7 |  |
| consensus_gap+follow_move | close | pin $1-2k | 57-59 | 49.1 | -2.4 | -6.8 |  |
| consensus_gap+money_moving | close | pin $1-2k | 67-82 | 45.0 | -3.5 | -4.4 |  |
| consensus_gap+pin_move | close | pin $1-2k | 59-56 | 51.3 | -0.0 | 8.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 16-19 | 45.7 | 4.1 | 29.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 87-87 | 50.0 | 3.3 | 1.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 18-16 | 52.9 | 8.1 | 14.1 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 65-80 | 44.8 | -2.8 | -3.4 |  |
| follow_move+money_moving | close | pin $1-2k | 228-274 | 45.4 | -3.8 | -11.7 |  |
| follow_move+pin_move | close | pin $1-2k | 233-276 | 45.8 | -4.1 | -11.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 72-83 | 46.5 | 0.7 | -2.9 |  |
| follow_move+pin_value | close | pin $1-2k | 87-101 | 46.3 | -3.2 | -12.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 107-120 | 47.1 | 1.3 | -2.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 232-274 | 45.8 | -3.3 | -11.1 |  |
| money_moving+pin_move | close | pin $1-2k | 201-227 | 47.0 | -2.2 | -5.9 |  |
| money_moving+pin_rlm | close | pin $1-2k | 83-95 | 46.6 | 1.7 | 4.3 |  |
| money_moving+pin_value | close | pin $1-2k | 100-131 | 43.3 | -4.8 | -14.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 105-113 | 48.2 | 2.0 | -0.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 395-439 | 47.4 | -1.3 | -6.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 83-93 | 47.2 | 1.7 | 3.4 |  |
| pin_move+pin_value | close | pin $1-2k | 102-129 | 44.2 | -5.7 | -15.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 80-86 | 48.2 | 1.5 | -0.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 203-232 | 46.7 | -2.2 | -6.6 |  |
| pin_rlm+pin_value | close | pin $1-2k | 21-31 | 40.4 | -7.9 | -16.9 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 72-83 | 46.5 | 0.7 | -2.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 86-102 | 45.7 | 1.3 | 2.1 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 24-27 | 47.1 | -2.1 | -10.2 |  |
| pin_value+sharp_gap | close | pin $1-2k | 100-128 | 43.9 | -4.2 | -13.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 107-120 | 47.1 | 1.3 | -2.5 |  |
| follow_move+money_level | close | pin $1-2k | 238-230 | 50.9 | -2.8 | -10.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 51-44 | 53.7 | 5.7 | 4.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 280-280 | 50.0 | -1.4 | -7.5 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 7-16 | 30.4 | -11.7 | -23.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 92-149 | 38.2 | -6.0 | -17.6 |  |
| money_level+money_moving | close | pin $1-2k | 284-283 | 50.1 | -1.5 | -7.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 88-73 | 54.7 | -1.6 | -5.1 |  |
| money_level+pin_value | close | pin $1-2k | 115-114 | 50.2 | 0.5 | -6.1 |  |
| money_level+pin_move | close | pin $1-2k | 190-187 | 50.4 | -2.0 | -8.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 50-76 | 39.7 | -4.6 | -11.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 62-90 | 40.8 | -4.8 | -11.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 29-50 | 36.7 | -7.6 | -16.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 40-64 | 38.5 | -5.0 | -12.8 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 51-78 | 39.5 | -4.7 | -12.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 36-32 | 52.9 | 6.4 | 4.1 |  |
| follow_move+money_delta | close | pin $1-2k | 86-91 | 48.6 | 2.1 | -1.8 |  |
| money_delta+money_moving | close | pin $1-2k | 115-127 | 47.5 | 2.7 | 1.6 |  |
| money_delta+pin_move | close | pin $1-2k | 82-85 | 49.1 | 1.7 | 1.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 53-59 | 47.3 | 3.1 | 4.8 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 62-63 | 49.6 | 4.0 | 2.3 |  |
| money_delta+sharp_gap | close | pin $1-2k | 115-125 | 47.9 | 3.1 | 2.4 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.3 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 56-50 | 52.8 | 4.6 | 2.9 |  |
| consensus_gap+money_delta | close | pin $1-2k | 23-27 | 46.0 | 4.1 | 10.6 |  |
| money_delta+pin_value | close | pin $1-2k | 50-49 | 50.5 | 2.2 | -0.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 31-47 | 39.7 | -4.3 | -14.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 17-38 | 30.9 | -18.1 | -39.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 50-42 | 54.3 | 0.7 | -8.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 13-29 | 31.0 | -5.9 | -37.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 104-76 | 57.8 | -3.9 | -10.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 55-86 | 39.0 | -7.9 | -7.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 52-48 | 52.0 | 0.7 | -1.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 58-63 | 47.9 | 3.3 | 7.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-17 | 22.7 | -13.7 | -50.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 56-90 | 38.4 | -8.8 | -7.4 |  |
| follow_move+money_delta | close | pin $2k+ | 49-68 | 41.9 | 0.5 | -12.9 |  |
| follow_move+money_level | close | pin $2k+ | 194-137 | 58.6 | 0.2 | -6.1 |  |
| follow_move+money_moving | close | pin $2k+ | 169-183 | 48.0 | 0.7 | -8.0 |  |
| follow_move+pin_move | close | pin $2k+ | 219-220 | 49.9 | 0.2 | -5.7 |  |
| follow_move+pin_value | close | pin $2k+ | 52-47 | 52.5 | 4.3 | 9.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 63-92 | 40.6 | 2.2 | -11.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 166-184 | 47.4 | 0.2 | -8.5 |  |
| money_delta+money_level | close | pin $2k+ | 37-30 | 55.2 | 10.7 | 13.6 |  |
| money_delta+money_moving | close | pin $2k+ | 92-127 | 42.0 | 2.1 | -8.3 |  |
| money_delta+pin_move | close | pin $2k+ | 48-75 | 39.0 | -4.3 | -21.0 |  |
| money_delta+pin_value | close | pin $2k+ | 28-28 | 50.0 | 3.7 | -4.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 31-47 | 39.7 | 1.2 | -14.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 90-126 | 41.7 | 1.7 | -9.0 |  |
| money_level+money_moving | close | pin $2k+ | 230-220 | 51.1 | -1.2 | -6.7 |  |
| money_level+pin_move | close | pin $2k+ | 141-128 | 52.4 | -3.2 | -8.9 |  |
| money_level+pin_value | close | pin $2k+ | 78-85 | 47.9 | -2.0 | -11.5 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-21 | 47.5 | 1.6 | -2.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 226-223 | 50.3 | -2.0 | -7.4 |  |
| money_moving+pin_move | close | pin $2k+ | 143-170 | 45.7 | -1.3 | -9.5 |  |
| money_moving+pin_value | close | pin $2k+ | 83-99 | 45.6 | -1.2 | -2.0 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 63-90 | 41.2 | 2.7 | -9.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 346-401 | 46.3 | -0.2 | -5.0 |  |
| pin_move+pin_value | close | pin $2k+ | 75-71 | 51.4 | 2.4 | -0.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 48-64 | 42.9 | 3.0 | -6.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 142-173 | 45.1 | -1.9 | -10.2 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-9 | 52.6 | 6.3 | 2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 83-103 | 44.6 | -2.3 | -4.1 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 63-92 | 40.6 | 2.2 | -11.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-26 | 27.8 | -7.6 | -15.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-18 | 30.8 | -1.7 | -32.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 48-74 | 39.3 | 1.8 | -12.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 107-128 | 45.5 | 6.7 | 2.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 64-104 | 38.1 | 1.1 | -7.5 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 52-72 | 41.9 | 5.1 | -7.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 53-74 | 41.7 | 2.8 | -6.4 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 72-91 | 44.2 | 3.6 | -4.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 30-55 | 35.3 | 0.9 | -18.9 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 48-74 | 39.3 | 1.8 | -12.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 64-106 | 37.6 | 0.7 | -8.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 38-62 | 38.0 | 3.6 | -13.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 51-73 | 41.1 | 4.1 | -9.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 34-59 | 36.6 | -0.9 | -15.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 17-16 | 51.5 | 7.0 | 8.5 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-18 | 41.9 | -0.5 | 12.4 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 30-42 | 41.7 | 3.4 | -12.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-11 | 52.2 | 9.1 | 43.2 |  |
| follow_move+money_delta | close | pin limit <$1k | 37-51 | 42.0 | -7.3 | -19.3 |  |
| money_level+money_moving | close | pin limit <$1k | 100-105 | 48.8 | -1.0 | -6.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 95-99 | 49.0 | -0.8 | -6.2 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 148-162 | 47.7 | -1.7 | -5.6 |  |
| consensus_gap+money_level | close | pin limit <$1k | 34-31 | 52.3 | 1.7 | -3.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 20-14 | 58.8 | 10.1 | 24.1 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 46-43 | 51.7 | 2.2 | 2.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 95-106 | 47.3 | -2.2 | -9.2 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 99-105 | 48.5 | -0.9 | -6.8 |  |
| money_level+pin_move | close | pin limit <$1k | 75-63 | 54.3 | 4.5 | 3.7 |  |
| money_level+pin_value | close | pin limit <$1k | 68-47 | 59.1 | 9.1 | 12.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 59-39 | 60.2 | 10.4 | 19.1 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 24-15 | 61.5 | 12.1 | 14.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 29-27 | 51.8 | 3.0 | 6.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 31-29 | 51.7 | 2.7 | 5.2 |  |
| follow_move+money_level | close | pin limit <$1k | 81-74 | 52.3 | 2.1 | -0.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 87-86 | 50.3 | 0.7 | -3.6 |  |
| follow_move+pin_value | close | pin limit <$1k | 52-33 | 61.2 | 11.4 | 16.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 83-84 | 49.7 | 0.2 | -2.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 56-44 | 56.0 | 6.5 | 10.8 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 84-84 | 50.0 | 0.6 | -1.7 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 57-49 | 53.8 | 4.2 | 6.3 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 57-58 | 49.6 | 0.1 | -4.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 35-40 | 46.7 | -2.6 | -10.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 53-61 | 46.5 | -2.8 | -7.0 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 10-8 | 55.6 | 8.1 | 30.0 |  |
| money_delta+money_level | close | pin limit <$1k | 26-27 | 49.1 | -0.6 | -6.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 20-11 | 64.5 | 15.3 | 36.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 52-59 | 46.8 | -2.4 | -6.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 34-42 | 44.7 | -4.3 | -8.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-4 | 66.7 | 20.1 | 63.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 28-26 | 51.9 | 3.2 | 7.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 50-42 | 54.3 | 5.5 | 13.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 52-44 | 54.2 | 5.0 | 8.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 23-8 | 74.2 | 25.0 | 55.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 53-44 | 54.6 | 5.7 | 13.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 18-11 | 62.1 | 12.3 | 18.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 12-22 | 35.3 | -13.4 | -32.2 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 29-33 | 46.8 | -2.5 | -10.0 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 42-36 | 53.8 | 4.6 | 3.6 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 59-55 | 51.8 | 2.5 | -0.2 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 30-34 | 46.9 | -2.2 | -9.9 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 29-39 | 42.6 | -6.6 | -18.0 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 54-52 | 50.9 | 1.8 | -1.7 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 42-36 | 53.8 | 4.6 | 3.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 18-17 | 51.4 | 2.8 | -1.1 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 42-36 | 53.8 | 4.6 | 3.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 29-31 | 48.3 | -0.8 | -7.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 59-55 | 51.8 | 2.5 | -0.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 24-18 | 57.1 | 7.4 | 9.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 26-21 | 55.3 | 6.0 | 7.4 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 20-9 | 69.0 | 19.2 | 32.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.4 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.9 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 53-63 | 45.7 | 8.5 | 11.2 | 0.65 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.8 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.5 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.4 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.2 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.1 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.5 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.1 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.5 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.9 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.6 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.8 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 642-576 | 52.7 | 1.9 | -5.3 | 0.17 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 61-61 | 50.0 | 0.3 | -5.6 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 34-30 | 53.1 | 13.6 | 20.5 | 0.6 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -11.0 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.4 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.7 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.5 | 59.7 | 0.33 |
| money_level | early | <1k bets | 220-153 | 59.0 | 0.5 | -6.9 | -0.28 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.8 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.2 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.8 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 6.9 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.7 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 177-166 | 51.6 | 2.5 | -1.1 | 0.31 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.7 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.3 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.6 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.0 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 130-115 | 53.1 | 2.4 | -5.0 | 0.24 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.6 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.2 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.5 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 59-62 | 48.8 | -0.4 | -7.8 | 0.15 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.2 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 54-42 | 56.2 | 6.4 | 6.5 | 0.1 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.4 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.7 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -10.9 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.2 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 306-358 | 46.1 | -3.8 | -12.8 | 0.41 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -2.0 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 26-38 | 40.6 | -9.4 | -17.9 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.7 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.5 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.5 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.0 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.9 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.5 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.4 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 18.8 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.8 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.4 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.3 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.7 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.7 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.1 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.9 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.7 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.4 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.2 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.8 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 27.9 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.5 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.7 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.7 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.5 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.4 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.4 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.0 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.7 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.7 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.9 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.4 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 44-54 | 44.9 | -9.0 | -21.9 | 0.96 |
| consensus_gap+money_level | early | <1k bets | 53-40 | 57.0 | -6.2 | -11.6 | -0.12 |
| consensus_gap+sharp_gap | early | <1k bets | 38-56 | 40.4 | -9.8 | -20.9 | 0.55 |
| follow_move+money_level | early | <1k bets | 106-53 | 66.7 | 7.1 | -1.5 | 0.03 |
| follow_move+sharp_gap | early | <1k bets | 89-55 | 61.8 | 12.3 | 12.2 | 0.59 |
| money_level+sharp_gap | early | <1k bets | 120-85 | 58.5 | 2.6 | -4.0 | 0.0 |
| follow_move+money_moving | early | <1k bets | 63-43 | 59.4 | 7.7 | 6.7 | 0.5 |
| money_level+money_moving | early | <1k bets | 75-52 | 59.1 | 1.8 | -4.8 | -0.08 |
| money_moving+sharp_gap | early | <1k bets | 76-71 | 51.7 | 3.3 | -2.8 | 0.43 |
| consensus_gap+money_moving | early | <1k bets | 21-26 | 44.7 | -6.0 | -27.6 | 0.66 |
| follow_move+pin_value | early | <1k bets | 18-16 | 52.9 | 3.3 | -0.3 | -0.1 |
| follow_move+rlm_quiet | early | <1k bets | 53-63 | 45.7 | 8.5 | 11.2 | 0.65 |
| money_moving+rlm_quiet | early | <1k bets | 18-19 | 48.6 | 10.1 | 18.8 | 0.91 |
| rlm_quiet+sharp_gap | early | <1k bets | 26-24 | 52.0 | 13.4 | 20.4 | 0.5 |
| follow_move+rlm_ratio | early | <1k bets | 34-30 | 53.1 | 13.6 | 20.5 | 0.6 |
| rlm_quiet+rlm_ratio | early | <1k bets | 23-18 | 56.1 | 17.9 | 32.9 | 0.38 |
| rlm_ratio+sharp_gap | early | <1k bets | 34-30 | 53.1 | 13.6 | 20.5 | 0.6 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.0 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.8 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 23-26 | 46.9 | -0.5 | -11.8 | 0.25 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -44.2 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.4 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.7 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.4 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.8 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 4-6 | 40.0 | 2.6 | -12.2 | 1.03 |
| consensus_gap+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 20.5 | 25.0 | 0.65 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.7 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.7 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.6 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.8 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.7 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.4 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 1.7 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 17-12 | 58.6 | 17.3 | 37.9 | 1.11 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 7.9 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.4 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.8 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.0 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.3 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.6 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.4 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.4 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.2 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -39.6 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -0.9 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.8 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -11.0 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 3.1 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -12.5 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.3 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -10.4 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -10.4 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -11.0 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.5 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.5 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.7 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.5 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.4 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.3 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.7 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.3 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -4.3 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.3 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.7 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.2 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.0 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.4 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | -0.67 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -43.1 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.3 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.2 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.7 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.4 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.7 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.7 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.7 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.7 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.5 | -100.0 | 0.65 |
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
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.4 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.7 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -9.8 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.0 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 21-20 | 51.2 | 2.1 | -3.4 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.1 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.8 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 19-15 | 55.9 | 6.7 | 5.6 | -0.12 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.7 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.4 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 45.9 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.2 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.4 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.2 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.1 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.0 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.2 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.5 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.0 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.0 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.5 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.8 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.1 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.1 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.3 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.4 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.2 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.5 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.9 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.6 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.6 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.4 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 20.7 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.4 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.6 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 91-127 | 41.7 | -2.1 | -4.2 |  |
| rlm_quiet | close | 3k+ bets | 57-72 | 44.2 | 0.6 | -8.6 |  |
| rlm_quiet | close | <1k bets | 14-24 | 36.8 | -7.2 | -28.7 |  |
| rlm_quiet | close | pin $1-2k | 46-68 | 40.4 | -5.0 | -18.0 |  |
| rlm_quiet | close | pin $2k+ | 54-65 | 45.4 | 3.8 | 7.3 |  |
| rlm_quiet | close | pin limit <$1k | 21-22 | 48.8 | 0.5 | -5.8 |  |
| pin_move | close | 1-3k bets | 157-154 | 50.5 | 1.2 | 0.2 |  |
| pin_move | close | 3k+ bets | 75-101 | 42.6 | -8.0 | -20.4 |  |
| pin_move | close | <1k bets | 24-26 | 48.0 | -1.3 | -9.1 |  |
| pin_move | close | pin $1-2k | 106-125 | 45.9 | -3.6 | -10.8 |  |
| pin_move | close | pin $2k+ | 109-122 | 47.2 | -2.9 | -8.0 |  |
| pin_move | close | pin limit <$1k | 41-37 | 52.6 | 3.1 | 0.6 |  |
| money_delta | close | 1-3k bets | 76-100 | 43.2 | -0.9 | -10.0 |  |
| money_delta | close | 3k+ bets | 51-49 | 51.0 | 5.8 | 3.4 |  |
| money_delta | close | <1k bets | 14-22 | 38.9 | -6.1 | -13.4 |  |
| money_delta | close | pin $1-2k | 54-49 | 52.4 | 6.0 | 6.0 |  |
| money_delta | close | pin $2k+ | 42-50 | 45.7 | 2.9 | -4.1 |  |
| money_delta | close | pin limit <$1k | 13-21 | 38.2 | -9.8 | -26.6 |  |
| pin_rlm | close | 1-3k bets | 35-52 | 40.2 | -2.1 | -14.3 |  |
| pin_rlm | close | 3k+ bets | 21-29 | 42.0 | -1.7 | -16.7 |  |
| pin_rlm | close | <1k bets | 7-10 | 41.2 | -6.0 | -21.4 |  |
| pin_rlm | close | pin $1-2k | 25-36 | 41.0 | -3.8 | -16.3 |  |
| pin_rlm | close | pin $2k+ | 26-40 | 39.4 | -0.5 | -16.0 |  |
| pin_rlm | close | pin limit <$1k | 12-15 | 44.4 | -3.7 | -14.7 |  |
| follow_move | close | 1-3k bets | 245-262 | 48.3 | -0.9 | -5.0 |  |
| follow_move | close | 3k+ bets | 128-131 | 49.4 | 0.3 | -7.7 |  |
| follow_move | close | <1k bets | 51-55 | 48.1 | -1.5 | -14.2 |  |
| follow_move | close | pin $1-2k | 128-154 | 45.4 | -3.8 | -14.2 |  |
| follow_move | close | pin $2k+ | 135-137 | 49.6 | 0.1 | -2.7 |  |
| follow_move | close | pin limit <$1k | 51-46 | 52.6 | 2.9 | -0.1 |  |
| rlm_ratio | close | 1-3k bets | 61-91 | 40.1 | -2.9 | -11.7 |  |
| rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -2.0 | -15.0 |  |
| rlm_ratio | close | <1k bets | 13-19 | 40.6 | -4.3 | -22.1 |  |
| rlm_ratio | close | pin $1-2k | 37-47 | 44.0 | -0.9 | -11.2 |  |
| rlm_ratio | close | pin $2k+ | 25-39 | 39.1 | -0.4 | -15.9 |  |
| rlm_ratio | close | pin limit <$1k | 15-21 | 41.7 | -6.6 | -20.0 |  |
| money_level | close | 1-3k bets | 312-239 | 56.6 | 2.2 | -3.4 |  |
| money_level | close | 3k+ bets | 152-147 | 50.8 | -3.0 | -11.3 |  |
| money_level | close | <1k bets | 69-39 | 63.9 | 9.6 | 5.6 |  |
| money_level | close | pin $1-2k | 157-147 | 51.6 | -1.3 | -9.1 |  |
| money_level | close | pin $2k+ | 157-141 | 52.7 | -2.5 | -11.5 |  |
| money_level | close | pin limit <$1k | 58-46 | 55.8 | 4.6 | 5.5 |  |
| sharp_gap | close | 1-3k bets | 242-279 | 46.4 | -1.6 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 127-158 | 44.6 | -3.5 | -13.1 |  |
| sharp_gap | close | <1k bets | 52-49 | 51.5 | 2.8 | -5.0 |  |
| sharp_gap | close | pin $1-2k | 135-152 | 47.0 | -1.4 | -9.4 |  |
| sharp_gap | close | pin $2k+ | 128-157 | 44.9 | -2.3 | -10.6 |  |
| sharp_gap | close | pin limit <$1k | 45-52 | 46.4 | -3.0 | -11.3 |  |
| money_moving | close | 1-3k bets | 252-274 | 47.9 | -0.3 | -7.1 |  |
| money_moving | close | 3k+ bets | 131-155 | 45.8 | -2.7 | -12.0 |  |
| money_moving | close | <1k bets | 52-47 | 52.5 | 3.7 | -3.1 |  |
| money_moving | close | pin $1-2k | 140-148 | 48.6 | -0.2 | -7.3 |  |
| money_moving | close | pin $2k+ | 133-153 | 46.5 | -0.8 | -8.1 |  |
| money_moving | close | pin limit <$1k | 49-53 | 48.0 | -1.4 | -8.2 |  |
| pin_value | close | 1-3k bets | 127-106 | 54.5 | 4.8 | 7.6 |  |
| pin_value | close | 3k+ bets | 41-61 | 40.2 | -10.2 | -23.8 |  |
| pin_value | close | <1k bets | 20-16 | 55.6 | 8.1 | 15.1 |  |
| pin_value | close | pin $1-2k | 87-87 | 50.0 | 0.6 | -2.3 |  |
| pin_value | close | pin $2k+ | 61-65 | 48.4 | -1.1 | -1.1 |  |
| pin_value | close | pin limit <$1k | 42-32 | 56.8 | 6.5 | 7.9 |  |
| consensus_gap | close | 1-3k bets | 104-77 | 57.5 | 5.1 | 3.4 |  |
| consensus_gap | close | 3k+ bets | 48-47 | 50.5 | -4.5 | -13.7 |  |
| consensus_gap | close | <1k bets | 22-9 | 71.0 | 19.7 | 27.8 |  |
| consensus_gap | close | pin $1-2k | 44-34 | 56.4 | 4.6 | 8.9 |  |
| consensus_gap | close | pin $2k+ | 72-42 | 63.2 | 6.9 | 10.9 |  |
| consensus_gap | close | pin limit <$1k | 12-13 | 48.0 | -0.9 | -8.4 |  |
| follow_move+pin_move | close | 1-3k bets | 103-123 | 45.6 | -3.2 | -11.0 |  |
| money_delta+money_moving | close | 1-3k bets | 63-80 | 44.1 | 1.2 | -6.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 63-79 | 44.4 | 1.5 | -6.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 236-265 | 47.1 | -1.0 | -7.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 66-42 | 61.1 | 3.6 | -3.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 91-127 | 41.7 | -2.1 | -4.2 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 41-60 | 40.6 | -3.9 | -12.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 29-26 | 52.7 | 2.9 | -2.1 |  |
| follow_move+money_level | close | 1-3k bets | 117-92 | 56.0 | 1.6 | -2.6 |  |
| money_level+money_moving | close | 1-3k bets | 169-147 | 53.5 | 1.6 | -3.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 161-147 | 52.3 | 0.5 | -5.3 |  |
| consensus_gap+money_moving | close | 1-3k bets | 34-39 | 46.6 | -2.7 | -11.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 29-14 | 67.4 | 18.4 | 43.4 |  |
| consensus_gap+pin_value | close | 1-3k bets | 35-29 | 54.7 | 6.0 | 3.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 34-41 | 45.3 | -3.7 | -13.5 |  |
| follow_move+money_moving | close | 1-3k bets | 131-151 | 46.5 | -1.5 | -7.4 |  |
| follow_move+pin_value | close | 1-3k bets | 41-31 | 56.9 | 6.7 | 21.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 131-154 | 46.0 | -2.0 | -8.6 |  |
| money_level+pin_move | close | 1-3k bets | 72-52 | 58.1 | 5.2 | 4.5 |  |
| money_level+pin_value | close | 1-3k bets | 59-47 | 55.7 | 5.6 | 4.0 |  |
| money_moving+pin_move | close | 1-3k bets | 77-75 | 50.7 | 2.7 | -0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 50-48 | 51.0 | 2.0 | -3.8 |  |
| pin_move+pin_value | close | 1-3k bets | 47-43 | 52.2 | 1.2 | -1.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 74-81 | 47.7 | 0.1 | -6.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 49-51 | 49.0 | -0.1 | -7.6 |  |
| follow_move+money_delta | close | 1-3k bets | 44-64 | 40.7 | -3.5 | -14.4 |  |
| money_delta+pin_move | close | 1-3k bets | 28-33 | 45.9 | 1.2 | -9.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 26-46 | 36.1 | -6.4 | -20.2 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 61-91 | 40.1 | -2.9 | -11.7 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 44-72 | 37.9 | -4.2 | -12.1 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 60-85 | 41.4 | -1.8 | -8.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 33-66 | 33.3 | -7.9 | -19.6 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 43-75 | 36.4 | -5.8 | -15.8 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 61-91 | 40.1 | -2.9 | -11.7 |  |
| money_delta+money_level | close | 1-3k bets | 24-19 | 55.8 | 9.1 | 9.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 7-12 | 36.8 | -3.6 | -18.9 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 11-8 | 57.9 | 15.7 | 21.6 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 31-52 | 37.3 | -4.9 | -18.5 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 7-3 | 70.0 | 27.6 | 58.0 |  |
| money_level+pin_rlm | close | 1-3k bets | 11-11 | 50.0 | 4.5 | -1.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 35-47 | 42.7 | 0.1 | -9.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 35-52 | 40.2 | -2.1 | -14.3 |  |
| money_level+rlm_ratio | close | 1-3k bets | 22-19 | 53.7 | 6.8 | 4.4 |  |
| consensus_gap+money_delta | close | 1-3k bets | 10-7 | 58.8 | 17.6 | 17.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 29-44 | 39.7 | -2.4 | -14.8 |  |
| money_delta+pin_rlm | close | 1-3k bets | 19-28 | 40.4 | -1.4 | -18.9 |  |
| pin_move+pin_rlm | close | 1-3k bets | 33-43 | 43.4 | 0.4 | -7.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 30-39 | 43.5 | 0.2 | -7.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 17-34 | 33.3 | -7.7 | -24.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 29-44 | 39.7 | -2.4 | -14.8 |  |
| money_delta+pin_value | close | 1-3k bets | 15-8 | 65.2 | 17.2 | 25.5 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 10-12 | 45.5 | -2.5 | 33.2 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 8-6 | 57.1 | 8.5 | 11.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 6-8 | 42.9 | -4.9 | -15.1 |  |
| money_level+money_moving | close | 3k+ bets | 69-81 | 46.0 | -5.9 | -14.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 64-81 | 44.1 | -7.4 | -16.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 126-153 | 45.2 | -3.1 | -12.2 |  |
| follow_move+money_delta | close | 3k+ bets | 27-30 | 47.4 | 3.0 | -3.4 |  |
| follow_move+money_level | close | 3k+ bets | 50-46 | 52.1 | -3.0 | -15.0 |  |
| follow_move+money_moving | close | 3k+ bets | 69-81 | 46.0 | -2.1 | -13.2 |  |
| follow_move+pin_move | close | 3k+ bets | 62-78 | 44.3 | -5.9 | -17.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 19-25 | 43.2 | 0.0 | -13.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -2.0 | -15.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 66-81 | 44.9 | -2.6 | -12.8 |  |
| money_delta+money_level | close | 3k+ bets | 10-11 | 47.6 | -1.7 | -1.0 |  |
| money_delta+money_moving | close | 3k+ bets | 39-38 | 50.6 | 6.1 | 3.3 |  |
| money_delta+pin_move | close | 3k+ bets | 17-22 | 43.6 | -3.9 | -16.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 13-13 | 50.0 | 4.2 | -2.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 17-17 | 50.0 | 7.2 | 3.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 39-38 | 50.6 | 6.1 | 3.3 |  |
| money_level+pin_move | close | 3k+ bets | 25-41 | 37.9 | -17.6 | -37.1 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-5 | 16.7 | -35.0 | -67.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -19.7 | -42.3 |  |
| money_moving+pin_move | close | 3k+ bets | 37-57 | 39.4 | -10.0 | -26.2 |  |
| money_moving+pin_rlm | close | 3k+ bets | 21-27 | 43.8 | -0.1 | -13.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 31-44 | 41.3 | -2.3 | -16.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 19-24 | 44.2 | -1.1 | -14.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 18-24 | 42.9 | -1.9 | -16.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 35-58 | 37.6 | -11.3 | -28.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 19-25 | 43.2 | 0.0 | -13.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 21-29 | 42.0 | -1.7 | -16.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 32-45 | 41.6 | -2.0 | -15.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 34-27 | 55.7 | -3.1 | -8.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 20-30 | 40.0 | -12.3 | -27.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 19-31 | 38.0 | -13.6 | -29.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 57-72 | 44.2 | 0.6 | -8.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 29-39 | 42.6 | -1.8 | -13.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 20-20 | 50.0 | 7.8 | 4.3 |  |
| money_level+pin_value | close | 3k+ bets | 19-34 | 35.8 | -15.3 | -32.5 |  |
| money_moving+pin_value | close | 3k+ bets | 25-33 | 43.1 | -7.8 | -18.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-35 | 41.7 | -9.4 | -21.4 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-20 | 50.0 | -3.5 | -15.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 14-15 | 48.3 | -2.8 | -8.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 34-44 | 43.6 | -0.4 | -12.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 35-44 | 44.3 | 0.5 | -10.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | -2.2 | -20.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 25-36 | 41.0 | -1.6 | -15.4 |  |
| pin_move+pin_value | close | 3k+ bets | 24-32 | 42.9 | -7.8 | -18.8 |  |
| follow_move+pin_value | close | 3k+ bets | 19-23 | 45.2 | -4.7 | -14.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-5 | 54.5 | 8.4 | 12.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 19-19 | 50.0 | -3.5 | -12.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 6-8 | 42.9 | -1.2 | -17.9 |  |
| money_delta+pin_value | close | 3k+ bets | 11-7 | 61.1 | 8.5 | 16.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 9-11 | 45.0 | -4.4 | -14.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 4-6 | 40.0 | -6.9 | -24.0 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-6 | 33.3 | -9.9 | -36.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 8-6 | 57.1 | 5.9 | 8.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 6-5 | 54.5 | 4.9 | 3.6 |  |
| consensus_gap+money_level | close | <1k bets | 17-1 | 94.4 | 36.9 | 48.1 |  |
| consensus_gap+money_moving | close | <1k bets | 8-1 | 88.9 | 36.1 | 81.0 |  |
| consensus_gap+pin_value | close | <1k bets | 6-2 | 75.0 | 32.3 | 85.5 |  |
| consensus_gap+sharp_gap | close | <1k bets | 9-2 | 81.8 | 29.5 | 60.9 |  |
| follow_move+pin_move | close | <1k bets | 17-22 | 43.6 | -5.9 | -17.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 14-24 | 36.8 | -7.2 | -28.7 |  |
| money_level+money_moving | close | <1k bets | 36-22 | 62.1 | 9.7 | 5.4 |  |
| money_level+pin_value | close | <1k bets | 9-5 | 64.3 | 16.9 | 20.2 |  |
| money_level+sharp_gap | close | <1k bets | 36-23 | 61.0 | 8.4 | 3.8 |  |
| money_moving+pin_value | close | <1k bets | 7-6 | 53.8 | 8.4 | 30.2 |  |
| money_moving+sharp_gap | close | <1k bets | 50-46 | 52.1 | 3.6 | -2.6 |  |
| pin_move+rlm_quiet | close | <1k bets | 5-7 | 41.7 | -5.5 | -20.4 |  |
| pin_value+sharp_gap | close | <1k bets | 7-6 | 53.8 | 8.4 | 30.2 |  |
| follow_move+money_moving | close | <1k bets | 27-26 | 50.9 | 2.3 | -9.0 |  |
| follow_move+sharp_gap | close | <1k bets | 26-27 | 49.1 | 0.4 | -10.7 |  |
| money_level+pin_move | close | <1k bets | 16-13 | 55.2 | 4.9 | 3.9 |  |
| money_moving+rlm_quiet | close | <1k bets | 9-11 | 45.0 | 1.5 | -12.9 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 9-11 | 45.0 | 1.5 | -12.9 |  |
| follow_move+money_delta | close | <1k bets | 8-15 | 34.8 | -10.7 | -33.7 |  |
| follow_move+pin_rlm | close | <1k bets | 6-10 | 37.5 | -9.6 | -28.4 |  |
| follow_move+pin_value | close | <1k bets | 6-5 | 54.5 | 4.5 | 4.8 |  |
| follow_move+rlm_ratio | close | <1k bets | 13-19 | 40.6 | -4.3 | -22.1 |  |
| money_delta+money_moving | close | <1k bets | 9-19 | 32.1 | -11.1 | -22.7 |  |
| money_delta+pin_move | close | <1k bets | 1-8 | 11.1 | -35.4 | -78.8 |  |
| money_delta+pin_rlm | close | <1k bets | 1-8 | 11.1 | -35.4 | -78.8 |  |
| money_delta+pin_value | close | <1k bets | 4-1 | 80.0 | 34.5 | 125.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 5-7 | 41.7 | -0.2 | -19.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 5-13 | 27.8 | -16.2 | -47.2 |  |
| money_delta+sharp_gap | close | <1k bets | 9-19 | 32.1 | -11.1 | -22.7 |  |
| money_moving+pin_move | close | <1k bets | 14-15 | 48.3 | 0.8 | -8.0 |  |
| money_moving+pin_rlm | close | <1k bets | 7-10 | 41.2 | -6.0 | -21.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 13-19 | 40.6 | -4.3 | -22.1 |  |
| pin_move+pin_rlm | close | <1k bets | 7-10 | 41.2 | -6.0 | -21.4 |  |
| pin_move+pin_value | close | <1k bets | 8-6 | 57.1 | 7.3 | 8.8 |  |
| pin_move+rlm_ratio | close | <1k bets | 6-10 | 37.5 | -9.6 | -28.4 |  |
| pin_move+sharp_gap | close | <1k bets | 14-15 | 48.3 | 0.8 | -8.0 |  |
| pin_rlm+pin_value | close | <1k bets | 3-1 | 75.0 | 26.7 | 44.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 4-3 | 57.1 | 12.4 | 9.1 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 6-10 | 37.5 | -9.6 | -28.4 |  |
| pin_rlm+sharp_gap | close | <1k bets | 7-10 | 41.2 | -6.0 | -21.4 |  |
| pin_value+rlm_quiet | close | <1k bets | 4-1 | 80.0 | 30.0 | 53.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 18.3 | 28.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 8-10 | 44.4 | 1.5 | -14.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 13-19 | 40.6 | -4.3 | -22.1 |  |
| consensus_gap+follow_move | close | <1k bets | 6-1 | 85.7 | 29.3 | 39.7 |  |
| consensus_gap+pin_move | close | <1k bets | 2-0 | 100.0 | 42.9 | 70.5 |  |
| follow_move+money_level | close | <1k bets | 27-17 | 61.4 | 6.8 | 1.8 |  |
| money_delta+money_level | close | <1k bets | 3-6 | 33.3 | -12.7 | -28.2 |  |
| money_level+pin_rlm | close | <1k bets | 2-6 | 25.0 | -24.0 | -52.3 |  |
| money_level+rlm_ratio | close | <1k bets | 4-7 | 36.4 | -10.7 | -31.3 |  |
| consensus_gap+money_delta | close | <1k bets | 3-0 | 100.0 | 50.6 | 208.0 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 51.7 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-1 | 50.0 | 8.8 | -4.5 |  |
| money_delta+money_moving | close | pin $1-2k | 38-35 | 52.1 | 7.1 | 7.4 |  |
| money_delta+sharp_gap | close | pin $1-2k | 38-35 | 52.1 | 7.1 | 7.4 |  |
| money_moving+sharp_gap | close | pin $1-2k | 132-143 | 48.0 | -0.6 | -7.4 |  |
| consensus_gap+follow_move | close | pin $1-2k | 16-13 | 55.2 | 4.4 | 1.9 |  |
| consensus_gap+money_level | close | pin $1-2k | 25-17 | 59.5 | 3.9 | -1.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 14-18 | 43.8 | -5.0 | -8.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 17-13 | 56.7 | 7.2 | 18.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 22-17 | 56.4 | 8.1 | 16.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 14-18 | 43.8 | -5.0 | -7.2 |  |
| follow_move+money_level | close | pin $1-2k | 60-61 | 49.6 | -3.2 | -12.4 |  |
| follow_move+money_moving | close | pin $1-2k | 76-87 | 46.6 | -1.8 | -11.2 |  |
| follow_move+pin_move | close | pin $1-2k | 69-104 | 39.9 | -9.0 | -22.7 |  |
| follow_move+pin_value | close | pin $1-2k | 31-34 | 47.7 | -1.8 | -9.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 77-90 | 46.1 | -2.3 | -12.0 |  |
| money_level+money_moving | close | pin $1-2k | 88-87 | 50.3 | -1.0 | -9.2 |  |
| money_level+pin_move | close | pin $1-2k | 48-54 | 47.1 | -4.8 | -14.6 |  |
| money_level+pin_value | close | pin $1-2k | 41-37 | 52.6 | 3.0 | -1.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 83-88 | 48.5 | -2.4 | -11.3 |  |
| money_moving+pin_move | close | pin $1-2k | 57-64 | 47.1 | -1.8 | -9.5 |  |
| money_moving+pin_value | close | pin $1-2k | 35-34 | 50.7 | 2.2 | 1.0 |  |
| pin_move+pin_value | close | pin $1-2k | 32-42 | 43.2 | -7.3 | -18.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 56-70 | 44.4 | -3.8 | -14.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 35-34 | 50.7 | 2.2 | 1.0 |  |
| follow_move+money_delta | close | pin $1-2k | 32-34 | 48.5 | 2.0 | -5.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 46-68 | 40.4 | -5.0 | -18.0 |  |
| money_delta+pin_move | close | pin $1-2k | 24-22 | 52.2 | 5.8 | 2.1 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 19-22 | 46.3 | 1.2 | -9.7 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 29-44 | 39.7 | -6.2 | -18.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 23-33 | 41.1 | -4.0 | -15.9 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 37-47 | 44.0 | -0.9 | -11.2 |  |
| pin_move+pin_rlm | close | pin $1-2k | 25-33 | 43.1 | -2.2 | -12.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 23-32 | 41.8 | -3.8 | -14.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 14-24 | 36.8 | -7.6 | -22.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 23-33 | 41.1 | -4.0 | -15.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 25-36 | 41.0 | -3.8 | -16.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 20-32 | 38.5 | -5.5 | -20.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 27-38 | 41.5 | -3.2 | -15.6 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 37-47 | 44.0 | -0.9 | -11.2 |  |
| money_delta+money_level | close | pin $1-2k | 14-13 | 51.9 | 4.0 | 1.2 |  |
| money_delta+pin_rlm | close | pin $1-2k | 16-17 | 48.5 | 3.7 | -4.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 20-22 | 47.6 | 2.8 | -6.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 7-9 | 43.8 | -1.9 | -13.7 |  |
| money_level+rlm_ratio | close | pin $1-2k | 11-11 | 50.0 | 3.4 | -3.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 25-31 | 44.6 | -0.9 | -8.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 37-43 | 46.2 | 0.9 | -6.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 27-37 | 42.2 | -2.5 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 4-5 | 44.4 | 1.2 | -9.9 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 9-16 | 36.0 | -12.7 | -29.0 |  |
| money_delta+pin_value | close | pin $1-2k | 13-7 | 65.0 | 18.3 | 43.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 7-2 | 77.8 | 35.4 | 95.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 4-2 | 66.7 | 24.9 | 38.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 6-6 | 50.0 | 1.6 | -0.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 6-6 | 50.0 | 2.0 | -1.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 3-1 | 75.0 | 33.0 | 59.7 |  |
| follow_move+pin_move | close | pin $2k+ | 86-96 | 47.3 | -2.6 | -10.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 50-30 | 62.5 | 2.8 | -2.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 54-65 | 45.4 | 3.8 | 7.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 37-50 | 42.5 | -0.3 | -7.7 |  |
| money_level+money_moving | close | pin $2k+ | 80-87 | 47.9 | -3.7 | -11.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 76-89 | 46.1 | -5.4 | -13.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 128-152 | 45.7 | -1.5 | -9.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 24-17 | 58.5 | 9.2 | 10.2 |  |
| follow_move+money_level | close | pin $2k+ | 55-49 | 52.9 | -4.1 | -15.1 |  |
| follow_move+money_moving | close | pin $2k+ | 62-79 | 44.0 | -3.4 | -15.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 58-79 | 42.3 | -4.8 | -17.4 |  |
| money_level+pin_move | close | pin $2k+ | 40-39 | 50.6 | -6.2 | -16.0 |  |
| money_moving+pin_move | close | pin $2k+ | 47-63 | 42.7 | -4.9 | -16.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 46-65 | 41.4 | -6.2 | -18.5 |  |
| money_delta+money_level | close | pin $2k+ | 13-9 | 59.1 | 13.6 | 24.7 |  |
| money_delta+money_moving | close | pin $2k+ | 36-47 | 43.4 | 1.3 | -8.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 36-47 | 43.4 | 1.3 | -8.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 24-25 | 49.0 | -3.1 | -3.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 23-26 | 46.9 | -5.2 | -6.2 |  |
| money_level+pin_value | close | pin $2k+ | 24-35 | 40.7 | -9.7 | -24.6 |  |
| money_moving+pin_value | close | pin $2k+ | 27-35 | 43.5 | -6.5 | -18.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 27-38 | 41.5 | -8.9 | -22.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 6-6 | 50.0 | 4.5 | 9.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 2-7 | 22.2 | -26.0 | -55.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 26-38 | 40.6 | 0.8 | -13.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 26-40 | 39.4 | -0.5 | -16.0 |  |
| follow_move+money_delta | close | pin $2k+ | 18-30 | 37.5 | -4.2 | -22.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 25-39 | 39.1 | -0.4 | -15.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 12-23 | 34.3 | -5.5 | -28.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 25-38 | 39.7 | 0.3 | -14.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 25-39 | 39.1 | -0.4 | -15.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 5-8 | 38.5 | -7.1 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 23-14 | 62.2 | 6.0 | 5.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-16 | 63.6 | 10.3 | 20.9 |  |
| follow_move+pin_value | close | pin $2k+ | 19-16 | 54.3 | 3.2 | 29.9 |  |
| pin_move+pin_value | close | pin $2k+ | 29-26 | 52.7 | 1.1 | -0.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 21-32 | 39.6 | 1.1 | -14.7 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 21-32 | 39.6 | 1.1 | -14.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 8-4 | 66.7 | 17.7 | 107.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 26-36 | 41.9 | 2.1 | -8.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 25-36 | 41.0 | 0.8 | -11.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 14-22 | 38.9 | -0.9 | -17.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 18-29 | 38.3 | 0.6 | -15.1 |  |
| money_delta+pin_move | close | pin $2k+ | 17-29 | 37.0 | -7.8 | -27.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 13-23 | 36.1 | -5.1 | -27.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 22-29 | 43.1 | 2.2 | -9.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 21-27 | 43.8 | 3.1 | -8.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 17-27 | 38.6 | 0.7 | -16.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 6-3 | 66.7 | 18.5 | 38.7 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 4-5 | 44.4 | 4.7 | 1.4 |  |
| money_delta+pin_value | close | pin $2k+ | 10-6 | 62.5 | 8.8 | 18.7 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-4 | 55.6 | 12.3 | 21.9 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 6-2 | 75.0 | 24.2 | 41.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-5 | 58.3 | 7.4 | 10.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 6-5 | 54.5 | 6.6 | 4.6 |  |
| consensus_gap+money_level | close | pin limit <$1k | 6-6 | 50.0 | -1.4 | -5.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 7-10 | 41.2 | -7.0 | -21.1 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 10-12 | 45.5 | -4.0 | -13.7 |  |
| follow_move+money_level | close | pin limit <$1k | 27-20 | 57.4 | 6.7 | 8.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 30-33 | 47.6 | -1.6 | -8.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 16-10 | 61.5 | 11.2 | 17.3 |  |
| money_level+money_moving | close | pin limit <$1k | 31-29 | 51.7 | 1.1 | -1.6 |  |
| money_level+pin_value | close | pin limit <$1k | 22-15 | 59.5 | 8.2 | 12.9 |  |
| money_moving+pin_value | close | pin limit <$1k | 20-19 | 51.3 | 1.4 | -2.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 27-26 | 50.9 | 1.8 | -2.0 |  |
| money_level+pin_move | close | pin limit <$1k | 25-16 | 61.0 | 10.7 | 16.4 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 44-49 | 47.3 | -2.0 | -9.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 18-14 | 56.2 | 6.3 | 7.4 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 21-22 | 48.8 | 0.5 | -5.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 24-23 | 51.1 | 2.0 | -2.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 3-2 | 60.0 | 14.5 | 16.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 5-4 | 55.6 | 8.1 | 7.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-2 | 50.0 | 5.2 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.9 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 4.1 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 7-11 | 38.9 | -9.3 | -25.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 6-14 | 30.0 | -17.8 | -42.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 10-14 | 41.7 | -6.5 | -19.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 15-21 | 41.7 | -6.6 | -20.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 29-32 | 47.5 | -1.7 | -8.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 10-16 | 38.5 | -9.4 | -26.0 |  |
| money_delta+pin_move | close | pin limit <$1k | 5-12 | 29.4 | -18.1 | -43.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 4-9 | 30.8 | -16.5 | -40.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 3-5 | 37.5 | -9.0 | -27.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 5-13 | 27.8 | -19.9 | -46.4 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 10-16 | 38.5 | -9.4 | -26.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 12-15 | 44.4 | -3.7 | -14.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 10-14 | 41.7 | -6.3 | -19.6 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 14-20 | 41.2 | -7.1 | -20.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 12-15 | 44.4 | -3.7 | -14.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 9-12 | 42.9 | -5.3 | -17.0 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 10-14 | 41.7 | -6.5 | -19.8 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 21-22 | 48.8 | -0.1 | -6.5 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 4-7 | 36.4 | -11.0 | -29.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 10-14 | 41.7 | -6.5 | -19.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 12-15 | 44.4 | -3.7 | -14.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 8-13 | 38.1 | -9.7 | -26.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 10-14 | 41.7 | -6.3 | -19.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 15-21 | 41.7 | -6.6 | -20.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 7-3 | 70.0 | 21.3 | 33.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 6-4 | 60.0 | 11.3 | 14.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 4-4 | 50.0 | 1.3 | -4.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 19-21 | 47.5 | -2.3 | -9.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 27-28 | 49.1 | -1.4 | -6.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 4-4 | 50.0 | 1.7 | -4.6 |  |
| money_delta+money_level | close | pin limit <$1k | 1-8 | 11.1 | -37.2 | -78.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 5-6 | 45.5 | -3.5 | -12.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 5-7 | 41.7 | -7.2 | -20.1 |  |
| rlm_quiet | early | <1k bets | 26-35 | 42.6 | 2.7 | 1.8 | 1.03 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 16.0 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -15.0 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -15.8 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -30.1 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.8 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 5.6 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -34.0 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 248-253 | 49.5 | 0.3 | -6.2 | 0.13 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 4.9 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 14-22 | 38.9 | -9.6 | -23.5 | -0.08 |
| rlm_ratio | early | <1k bets | 11-17 | 39.3 | -3.5 | -6.3 | 0.61 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 27.9 | 37.6 | -0.43 |
| money_level | early | <1k bets | 80-64 | 55.6 | -1.3 | -11.0 | -0.47 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -21.6 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 11.1 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 61-68 | 47.3 | -2.7 | -10.6 | 0.25 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -35.8 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 13.6 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 52-46 | 53.1 | 3.6 | -0.8 | 0.57 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -55.7 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.3 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 23-23 | 50.0 | 0.5 | -5.4 | 0.19 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -14.9 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 18-12 | 60.0 | 9.9 | 13.7 | 0.14 |
| consensus_gap | early | <1k bets | 131-122 | 51.8 | -0.8 | -9.4 | 0.49 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 11.3 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 8-4 | 66.7 | 16.4 | 26.7 | 0.08 |
| follow_move+money_level | early | <1k bets | 30-20 | 60.0 | 3.3 | -10.8 | 0.1 |
| follow_move+sharp_gap | early | <1k bets | 26-28 | 48.1 | -0.2 | -6.9 | 0.76 |
| money_level+sharp_gap | early | <1k bets | 41-38 | 51.9 | -3.3 | -13.7 | -0.24 |
| follow_move+money_moving | early | <1k bets | 22-20 | 52.4 | 3.4 | 1.5 | 0.76 |
| money_level+money_moving | early | <1k bets | 26-18 | 59.1 | 4.1 | -0.5 | 0.32 |
| consensus_gap+money_level | early | <1k bets | 26-19 | 57.8 | -2.4 | -11.8 | -0.63 |
| follow_move+rlm_quiet | early | <1k bets | 26-35 | 42.6 | 2.7 | 1.8 | 1.03 |
| follow_move+rlm_ratio | early | <1k bets | 11-17 | 39.3 | -3.5 | -6.3 | 0.61 |
| rlm_quiet+rlm_ratio | early | <1k bets | 9-11 | 45.0 | 3.7 | 10.5 | 0.74 |
| rlm_quiet+sharp_gap | early | <1k bets | 10-14 | 41.7 | -0.2 | 0.1 | 1.05 |
| rlm_ratio+sharp_gap | early | <1k bets | 11-17 | 39.3 | -3.5 | -6.3 | 0.61 |
| consensus_gap+follow_move | early | <1k bets | 18-21 | 46.2 | -9.5 | -25.7 | 1.14 |
| money_moving+rlm_quiet | early | <1k bets | 9-11 | 45.0 | 3.7 | 9.9 | 1.31 |
| money_moving+rlm_ratio | early | <1k bets | 8-7 | 53.3 | 10.9 | 28.4 | 1.81 |
| money_moving+sharp_gap | early | <1k bets | 30-31 | 49.2 | 1.4 | -1.2 | 0.79 |
| consensus_gap+money_moving | early | <1k bets | 11-7 | 61.1 | 7.9 | -0.7 | 1.31 |
| consensus_gap+sharp_gap | early | <1k bets | 16-18 | 47.1 | -7.7 | -25.0 | -0.24 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -21.2 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -11.1 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 20.3 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -16.2 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 5.6 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 20.3 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 5.6 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 5-5 | 50.0 | 0.8 | -4.1 | -0.3 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -5.7 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 10-3 | 76.9 | 28.2 | 45.4 | -0.15 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -14.0 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.5 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -21.7 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.5 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.9 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.8 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 32.6 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 16.0 | 30.0 | 1.1 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 1.7 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -46.6 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 16.0 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -55.3 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -32.8 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.3 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -55.7 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.3 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 28.4 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -25.1 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -66.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 22.0 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -14.4 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | 0.7 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | 0.7 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 66.0 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 56.7 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -34.0 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -34.0 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -34.0 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -66.0 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -14.1 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 5-3 | 62.5 | 13.5 | 19.9 | -0.38 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.4 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 14.4 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 28.2 | 48.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 24.7 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -15.0 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 11.9 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -28.1 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 15.5 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.7 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 39.7 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -14.6 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -48.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 51.7 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 11.5 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 27.9 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.4 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 27.9 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 15.8 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 58.8 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.8 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 27.9 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.8 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 1.7 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -34.0 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -48.3 | -100.0 | 1.0 |
