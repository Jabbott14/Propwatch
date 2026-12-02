# CBB scorecard

Generated 2026-12-02 03:39 UTC. 1185 graded games (53 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 501 on or after it (forward).**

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
sample ran **46.5% favourites** (n=1184) and **50.9% overs** (n=1185) and **71.5% moneyline favourites** (n=1051).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=501 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-40 | 43.7 | 37.5 | 6.1 | +20.02 | 28.2 | 0.94 | 50.7 | no edge shown yet |
| pin_move | both | 9-20 | 31.0 | 51.1 | -20.0 | -12.09 | -41.7 | 0.6 | 48.3 | keep collecting (29/30) |
| money_delta | both | 4-5 | 44.4 | 36.4 | 8.0 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | both | 437-422 | 50.9 | 49.0 | 1.9 | -12.82 | -1.5 | 0.11 | 39.5 | no edge shown yet |
| rlm_ratio | both | 14-17 | 45.2 | 40.1 | 5.1 | +20.23 | 65.3 | 0.52 | 54.8 | no edge shown yet |
| money_level | both | 93-69 | 57.4 | 58.7 | -1.3 | -13.51 | -8.3 | -0.51 | 32.7 | no edge shown yet |
| sharp_gap | both | 74-70 | 51.4 | 50.3 | 1.1 | +12.41 | 8.6 | 0.12 | 43.8 | no edge shown yet |
| money_moving | both | 63-49 | 56.2 | 48.8 | 7.5 | +24.02 | 21.4 | 0.47 | 48.2 | no edge shown yet |
| pin_value | both | 24-24 | 50.0 | 49.9 | 0.1 | -2.63 | -5.5 | 0.21 | 39.6 | no edge shown yet |
| consensus_gap | both | 230-205 | 52.9 | 52.5 | 0.4 | -21.04 | -4.8 | 0.49 | 49.0 | no edge shown yet |
| follow_move+money_level | both | 36-20 | 64.3 | 58.4 | 5.9 | -1.62 | -2.9 | -0.06 | 33.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 34-28 | 54.8 | 48.0 | 6.8 | +21.87 | 35.3 | 0.52 | 45.2 | no edge shown yet |
| money_level+sharp_gap | both | 51-40 | 56.0 | 56.8 | -0.7 | -6.78 | -7.4 | -0.36 | 36.3 | no edge shown yet |
| follow_move+money_moving | both | 29-22 | 56.9 | 47.0 | 9.8 | +24.25 | 47.6 | 0.61 | 45.1 | no edge shown yet |
| money_level+money_moving | both | 33-18 | 64.7 | 56.2 | 8.5 | +4.63 | 9.1 | 0.17 | 41.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 29-20 | 59.2 | 62.1 | -3.0 | -5.02 | -10.2 | -0.68 | 28.6 | no edge shown yet |
| follow_move+rlm_quiet | both | 31-40 | 43.7 | 37.5 | 6.1 | +20.02 | 28.2 | 0.94 | 50.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 14-17 | 45.2 | 40.1 | 5.1 | +20.23 | 65.3 | 0.52 | 54.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-11 | 52.2 | 38.3 | 13.8 | +24.11 | 104.8 | 0.6 | 52.2 | keep collecting (23/30) |
| rlm_quiet+sharp_gap | both | 13-14 | 48.1 | 39.1 | 9.1 | +22.01 | 81.5 | 0.9 | 51.9 | keep collecting (27/30) |
| rlm_ratio+sharp_gap | both | 14-17 | 45.2 | 40.1 | 5.1 | +20.23 | 65.3 | 0.52 | 54.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 32-28 | 53.3 | 54.3 | -1.0 | +1.88 | 3.1 | 1.21 | 58.3 | no edge shown yet |
| money_moving+rlm_quiet | both | 13-13 | 50.0 | 38.1 | 11.9 | +22.94 | 88.2 | 0.98 | 50.0 | keep collecting (26/30) |
| money_moving+rlm_ratio | both | 11-7 | 61.1 | 39.0 | 22.1 | +26.27 | 145.9 | 1.46 | 66.7 | keep collecting (18/30) |
| money_moving+sharp_gap | both | 40-31 | 56.3 | 47.5 | 8.8 | +26.1 | 36.8 | 0.59 | 50.7 | no edge shown yet |
| consensus_gap+money_moving | both | 13-7 | 65.0 | 52.5 | 12.5 | +9.95 | 49.7 | 1.27 | 60.0 | keep collecting (20/30) |
| consensus_gap+sharp_gap | both | 19-19 | 50.0 | 55.3 | -5.3 | +0.85 | 2.2 | -0.29 | 36.8 | no edge shown yet |
| money_level+rlm_ratio | both | 2-6 | 25.0 | 45.0 | -20.0 | -3.87 | -48.4 | 0.28 | 62.5 | keep collecting (8/30) |
| follow_move+pin_move | both | 4-8 | 33.3 | 47.1 | -13.8 | -4.29 | -35.7 | 0.58 | 41.7 | keep collecting (12/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 37.6 | 22.4 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.2 | -14.2 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.4 | 8.0 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 37.6 | 22.4 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.4 | 8.0 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 5-5 | 50.0 | 49.2 | 0.8 | -0.41 | -4.1 | -0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 2-2 | 50.0 | 56.1 | -6.1 | -0.14 | -3.5 | 0.47 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | both | 10-3 | 76.9 | 49.2 | 27.8 | +5.9 | 45.4 | -0.15 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 47.6 | -14.3 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 54.2 | 3.0 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 4-11 | 26.7 | 50.4 | -23.7 | -7.28 | -48.5 | 0.81 | 53.3 | keep collecting (15/30) |
| money_moving+pin_value | both | 4-2 | 66.7 | 53.2 | 13.4 | +1.64 | 27.3 | 0.78 | 83.3 | keep collecting (6/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.9 | -21.6 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.2 | 60.8 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-3 | 0.0 | 45.3 | -45.3 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 2-1 | 66.7 | 30.9 | 35.7 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 47.5 | 2.5 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 47.5 | -47.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 18-27 | 40.0 | 31.8 | 8.2 | +21.11 | 46.9 | 1.06 | 46.7 | DROP: below break-even |
| rlm_quiet | total | 13-13 | 50.0 | 47.5 | 2.5 | -1.09 | -4.2 | 0.73 | 57.7 | keep collecting (26/30) |
| pin_move | moneyline | 1-4 | 20.0 | 61.4 | -41.4 | -3.48 | -69.7 | 1.08 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-7 | 12.5 | 47.4 | -34.9 | -6.06 | -75.7 | 0.12 | 25.0 | keep collecting (8/30) |
| pin_move | total | 7-9 | 43.8 | 49.7 | -5.9 | -2.55 | -15.9 | 0.69 | 56.2 | keep collecting (16/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.9 | 2.4 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 47.5 | 19.2 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| follow_move | moneyline | 165-148 | 52.7 | 47.0 | 5.7 | +10.74 | 3.4 | -0.08 | 38.3 | no edge shown yet |
| follow_move | spread | 108-112 | 49.1 | 51.0 | -1.9 | -11.77 | -5.3 | 0.05 | 31.8 | no edge shown yet |
| follow_move | total | 164-162 | 50.3 | 49.5 | 0.8 | -11.79 | -3.6 | 0.35 | 45.7 | no edge shown yet |
| rlm_ratio | moneyline | 8-11 | 42.1 | 34.9 | 7.2 | +20.78 | 109.4 | 0.11 | 42.1 | keep collecting (19/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 6-5 | 54.5 | 47.5 | 7.0 | +0.45 | 4.1 | 0.82 | 72.7 | keep collecting (11/30) |
| money_level | moneyline | 51-35 | 59.3 | 64.6 | -5.3 | -17.65 | -20.5 | -0.67 | 32.6 | no edge shown yet |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 41-33 | 55.4 | 52.0 | 3.4 | +4.19 | 5.7 | -0.39 | 32.4 | no edge shown yet |
| sharp_gap | moneyline | 36-39 | 48.0 | 50.3 | -2.3 | +8.99 | 12.0 | -0.16 | 45.3 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 55.3 | -55.3 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 38-29 | 56.7 | 50.3 | 6.5 | +5.42 | 8.1 | 0.36 | 40.3 | no edge shown yet |
| money_moving | moneyline | 29-26 | 52.7 | 47.6 | 5.2 | +16.07 | 29.2 | 0.63 | 54.5 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 55.3 | -55.3 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 34-21 | 61.8 | 49.8 | 12.0 | +9.95 | 18.1 | 0.22 | 40.0 | no edge shown yet |
| pin_value | moneyline | 0-2 | 0.0 | 69.1 | -69.1 | -2.0 | -100.0 | 1.95 | 100.0 | keep collecting (2/30) |
| pin_value | spread | 11-13 | 45.8 | 47.8 | -2.0 | -3.42 | -14.3 | 0.17 | 29.2 | keep collecting (24/30) |
| pin_value | total | 13-9 | 59.1 | 50.5 | 8.6 | +2.79 | 12.7 | 0.09 | 45.5 | keep collecting (22/30) |
| consensus_gap | moneyline | 111-102 | 52.1 | 55.8 | -3.7 | -23.79 | -11.2 | 0.48 | 50.7 | no edge shown yet |
| consensus_gap | spread | 47-34 | 58.0 | 48.1 | 9.9 | +6.86 | 8.5 | 0.33 | 42.0 | no edge shown yet |
| consensus_gap | total | 72-69 | 51.1 | 50.1 | 1.0 | -4.11 | -2.9 | 0.61 | 50.4 | no edge shown yet |
| consensus_gap+money_level | moneyline | 23-15 | 60.5 | 65.1 | -4.5 | -5.39 | -14.2 | -0.79 | 31.6 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 18-27 | 40.0 | 31.8 | 8.2 | +21.11 | 46.9 | 1.06 | 46.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-11 | 42.1 | 34.9 | 7.2 | +20.78 | 109.4 | 0.11 | 42.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-14 | 53.3 | 46.2 | 7.1 | +19.5 | 65.0 | 0.22 | 36.7 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-8 | 46.7 | 33.5 | 13.2 | +22.56 | 150.4 | 0.59 | 46.7 | keep collecting (15/30) |
| rlm_quiet+sharp_gap | moneyline | 7-9 | 43.8 | 33.3 | 10.4 | +21.56 | 134.8 | 0.89 | 50.0 | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 8-11 | 42.1 | 34.9 | 7.2 | +20.78 | 109.4 | 0.11 | 42.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 21-14 | 60.0 | 58.2 | 1.8 | +5.92 | 16.9 | 1.1 | 51.4 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-5 | 61.5 | 54.4 | 7.1 | +7.4 | 56.9 | 1.65 | 61.5 | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 14-12 | 53.8 | 57.3 | -3.5 | +3.38 | 13.0 | -0.46 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | moneyline | 14-8 | 63.6 | 62.1 | 1.5 | -2.61 | -11.8 | 0.44 | 45.5 | keep collecting (22/30) |
| money_level+sharp_gap | moneyline | 25-21 | 54.3 | 61.6 | -7.3 | -11.29 | -24.6 | -0.77 | 34.8 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 16-18 | 47.1 | 44.4 | 2.7 | +17.33 | 51.0 | 0.79 | 61.8 | no edge shown yet |
| follow_move+money_level | moneyline | 21-8 | 72.4 | 65.1 | 7.3 | -3.29 | -11.3 | -0.49 | 20.7 | keep collecting (29/30) |
| follow_move+money_moving | moneyline | 16-11 | 59.3 | 45.1 | 14.2 | +23.39 | 86.6 | 0.49 | 40.7 | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 8-9 | 47.1 | 33.2 | 13.9 | +22.35 | 131.5 | 1.26 | 52.9 | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 7-5 | 58.3 | 34.1 | 24.2 | +24.63 | 205.2 | 1.27 | 58.3 | keep collecting (12/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | moneyline | 1-3 | 25.0 | 40.5 | -15.5 | -1.78 | -44.5 | -1.7 | 25.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.9 | 2.4 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.9 | 2.4 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +9.8 | 326.7 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 0.9 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 30.9 | 69.1 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 55.3 | -55.3 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-2 | 33.3 | 48.2 | -14.9 | -1.09 | -36.4 | -0.33 | 0.0 | keep collecting (3/30) |
| pin_move+pin_value | spread | 0-5 | 0.0 | 46.8 | -46.8 | -5.0 | -100.0 | 0.6 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 46.8 | 33.2 | +2.41 | 48.1 | -0.4 | 0.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 48.2 | -14.9 | -1.06 | -35.2 | -0.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 2.5 | 100.0 | keep collecting (2/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 44.7 | 55.3 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 14-11 | 56.0 | 51.3 | 4.7 | +1.73 | 6.9 | 0.28 | 48.0 | keep collecting (25/30) |
| follow_move+sharp_gap | total | 18-13 | 58.1 | 49.6 | 8.5 | +3.37 | 10.9 | 0.68 | 51.6 | no edge shown yet |
| money_level+sharp_gap | total | 26-18 | 59.1 | 51.7 | 7.4 | +5.52 | 12.5 | -0.05 | 36.4 | no edge shown yet |
| follow_move+money_moving | total | 13-10 | 56.5 | 49.0 | 7.5 | +1.86 | 8.1 | 0.57 | 47.8 | keep collecting (23/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 51.6 | 16.3 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 13-13 | 50.0 | 47.5 | 2.5 | -1.09 | -4.2 | 0.73 | 57.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-5 | 54.5 | 47.5 | 7.0 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 47.5 | 15.0 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 47.5 | 7.0 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 6-5 | 54.5 | 47.5 | 7.0 | +0.45 | 4.1 | 0.82 | 72.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 5-4 | 55.6 | 47.5 | 8.1 | +0.59 | 6.5 | 0.44 | 44.4 | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 47.5 | 32.5 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 24-11 | 68.6 | 50.1 | 18.5 | +10.78 | 30.8 | 0.26 | 37.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 3-5 | 37.5 | 48.8 | -11.3 | -2.23 | -27.9 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+follow_move | total | 10-13 | 43.5 | 48.8 | -5.3 | -3.95 | -17.2 | 1.26 | 65.2 | keep collecting (23/30) |
| consensus_gap+money_level | total | 6-5 | 54.5 | 52.0 | 2.5 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-7 | 41.7 | 50.8 | -9.2 | -2.53 | -21.1 | 0.08 | 33.3 | keep collecting (12/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 47.5 | 2.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 47.5 | 2.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 47.5 | 19.2 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 47.5 | 2.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 47.5 | 19.2 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 1-2 | 33.3 | 47.5 | -14.2 | -1.09 | -36.4 | 1.33 | 100.0 | keep collecting (3/30) |
| follow_move+pin_value | total | 4-3 | 57.1 | 49.6 | 7.5 | +0.68 | 9.7 | -0.29 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_move | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 6-2 | 75.0 | 50.6 | 24.4 | +3.5 | 43.7 | 0.0 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 52.5 | -27.5 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 51.7 | 15.0 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.3 | -5.8 | -1.28 | -14.2 | 0.78 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 48.9 | 22.5 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 4-0 | 100.0 | 48.8 | 51.2 | +3.64 | 91.0 | 0.5 | 75.0 | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 51.2 | -1.2 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 52.5 | -52.5 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 47.5 | 2.5 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 47.5 | -47.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 227-327 | 41.0 | 42.1 | -1.1 | -51.72 | -9.3 |  |  | DROP: below break-even |
| pin_move | both | 403-399 | 50.2 | 49.3 | 0.9 | -9.53 | -1.2 |  |  | no edge shown yet |
| money_delta | both | 185-255 | 42.0 | 43.0 | -0.9 | -49.59 | -11.3 |  |  | DROP: below break-even |
| pin_rlm | both | 99-135 | 42.3 | 41.2 | 1.1 | -16.07 | -6.9 |  |  | DROP: below break-even |
| follow_move | both | 596-640 | 48.2 | 49.0 | -0.7 | -90.09 | -7.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 152-216 | 41.3 | 41.5 | -0.2 | -35.69 | -9.7 |  |  | DROP: below break-even |
| money_level | both | 772-594 | 56.5 | 55.3 | 1.2 | -52.34 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 614-686 | 47.2 | 47.7 | -0.4 | -103.55 | -8.0 |  |  | DROP: below break-even |
| money_moving | both | 627-677 | 48.1 | 47.9 | 0.2 | -87.35 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 271-258 | 51.2 | 49.6 | 1.6 | +2.11 | 0.4 |  |  | no edge shown yet |
| consensus_gap | both | 241-188 | 56.2 | 53.7 | 2.5 | -5.89 | -1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 294-312 | 48.5 | 49.1 | -0.5 | -27.52 | -4.5 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 146-203 | 41.8 | 41.6 | 0.2 | -34.04 | -9.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 146-202 | 42.0 | 41.6 | 0.4 | -33.04 | -9.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 604-664 | 47.6 | 47.7 | -0.1 | -87.61 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 166-92 | 64.3 | 59.7 | 4.6 | +3.97 | 1.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 227-327 | 41.0 | 42.1 | -1.1 | -51.72 | -9.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 119-150 | 44.2 | 43.1 | 1.1 | -5.6 | -2.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 80-55 | 59.3 | 52.9 | 6.4 | +5.08 | 3.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | both | 277-218 | 56.0 | 55.7 | 0.3 | -23.75 | -4.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 403-350 | 53.5 | 52.4 | 1.1 | -29.63 | -3.9 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 391-351 | 52.7 | 52.3 | 0.4 | -37.28 | -5.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 92-95 | 49.2 | 50.6 | -1.4 | -13.31 | -7.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 68-44 | 60.7 | 51.8 | 8.9 | +19.15 | 17.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 77-73 | 51.3 | 48.9 | 2.4 | +3.91 | 2.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 92-99 | 48.2 | 50.3 | -2.1 | -17.17 | -9.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 322-365 | 46.9 | 47.2 | -0.4 | -50.71 | -7.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 97-78 | 55.4 | 50.1 | 5.3 | +18.03 | 10.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 318-368 | 46.4 | 47.1 | -0.7 | -53.42 | -7.8 |  |  | DROP: below break-even |
| money_level+pin_move | both | 185-155 | 54.4 | 53.9 | 0.5 | -8.35 | -2.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 136-126 | 51.9 | 50.6 | 1.3 | -8.37 | -3.2 |  |  | no edge shown yet |
| money_moving+pin_move | both | 209-221 | 48.6 | 47.6 | 1.0 | -11.84 | -2.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 124-123 | 50.2 | 48.9 | 1.3 | -4.07 | -1.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 124-112 | 52.5 | 50.4 | 2.2 | -1.85 | -0.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 204-228 | 47.2 | 47.4 | -0.2 | -21.95 | -5.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 123-128 | 49.0 | 49.1 | -0.1 | -9.98 | -4.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 105-161 | 39.5 | 42.9 | -3.4 | -49.74 | -18.7 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 68-98 | 41.0 | 43.6 | -2.6 | -30.38 | -18.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 69-113 | 37.9 | 40.7 | -2.8 | -35.18 | -19.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 152-216 | 41.3 | 41.5 | -0.2 | -35.69 | -9.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 127-184 | 40.8 | 41.0 | -0.1 | -27.57 | -8.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 150-209 | 41.8 | 41.6 | 0.2 | -31.32 | -8.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 100-160 | 38.5 | 39.8 | -1.4 | -28.96 | -11.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 127-186 | 40.6 | 41.0 | -0.4 | -29.47 | -9.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 152-216 | 41.3 | 41.5 | -0.2 | -35.69 | -9.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 43-50 | 46.2 | 46.3 | -0.1 | -6.63 | -7.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-26 | 42.2 | 40.9 | 1.4 | -6.87 | -15.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 17-16 | 51.5 | 41.0 | 10.5 | +1.48 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 74-118 | 38.5 | 40.5 | -1.9 | -35.77 | -18.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 14-13 | 51.9 | 43.0 | 8.9 | +1.99 | 7.4 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | both | 20-30 | 40.0 | 45.9 | -5.9 | -10.76 | -21.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 99-128 | 43.6 | 41.4 | 2.3 | -9.07 | -4.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 99-135 | 42.3 | 41.2 | 1.1 | -16.07 | -6.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 37-44 | 45.7 | 46.2 | -0.6 | -9.24 | -11.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 23-20 | 53.5 | 41.2 | 12.3 | +11.58 | 26.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 86-115 | 42.8 | 41.1 | 1.7 | -8.66 | -4.3 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 50-79 | 38.8 | 40.5 | -1.7 | -27.29 | -21.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 95-113 | 45.7 | 42.3 | 3.4 | +0.79 | 0.4 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 87-103 | 45.8 | 42.3 | 3.5 | +2.73 | 1.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 58-87 | 40.0 | 39.5 | 0.5 | -7.62 | -5.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 86-115 | 42.8 | 41.1 | 1.7 | -8.66 | -4.3 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 38-27 | 58.5 | 47.3 | 11.2 | +16.69 | 25.7 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 33-32 | 50.8 | 48.1 | 2.6 | +8.05 | 12.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 23-18 | 56.1 | 48.2 | 7.9 | +3.11 | 7.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 26-22 | 54.2 | 48.0 | 6.1 | +1.91 | 4.0 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 68-156 | 30.4 | 31.6 | -1.2 | -28.09 | -12.5 |  |  | DROP: below break-even |
| rlm_quiet | spread | 50-45 | 52.6 | 53.0 | -0.3 | +1.58 | 1.7 |  |  | no edge shown yet |
| rlm_quiet | total | 109-126 | 46.4 | 47.7 | -1.3 | -25.21 | -10.7 |  |  | DROP: below break-even |
| pin_move | moneyline | 110-112 | 49.5 | 46.9 | 2.6 | +10.48 | 4.7 |  |  | no edge shown yet |
| pin_move | spread | 144-140 | 50.7 | 51.2 | -0.5 | -8.97 | -3.2 |  |  | no edge shown yet |
| pin_move | total | 149-147 | 50.3 | 49.4 | 0.9 | -11.04 | -3.7 |  |  | no edge shown yet |
| money_delta | moneyline | 49-116 | 29.7 | 33.0 | -3.3 | -35.29 | -21.4 |  |  | DROP: below break-even |
| money_delta | spread | 41-51 | 44.6 | 51.1 | -6.6 | -13.61 | -14.8 |  |  | DROP: below break-even |
| money_delta | total | 95-88 | 51.9 | 47.9 | 4.1 | -0.69 | -0.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 29-77 | 27.4 | 32.4 | -5.0 | -22.13 | -20.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 15-11 | 57.7 | 50.8 | 6.9 | +2.62 | 10.1 |  |  | keep collecting (26/30) |
| pin_rlm | total | 55-47 | 53.9 | 47.9 | 6.0 | +3.44 | 3.4 |  |  | no edge shown yet |
| follow_move | moneyline | 198-236 | 45.6 | 47.1 | -1.5 | -50.33 | -11.6 |  |  | DROP: below break-even |
| follow_move | spread | 176-175 | 50.1 | 51.0 | -0.9 | -14.01 | -4.0 |  |  | no edge shown yet |
| follow_move | total | 222-229 | 49.2 | 49.2 | 0.1 | -25.76 | -5.7 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 42-114 | 26.9 | 31.9 | -5.0 | -34.36 | -22.0 |  |  | DROP: below break-even |
| rlm_ratio | spread | 23-19 | 54.8 | 51.0 | 3.8 | +1.76 | 4.2 |  |  | no edge shown yet |
| rlm_ratio | total | 87-83 | 51.2 | 48.0 | 3.2 | -3.09 | -1.8 |  |  | no edge shown yet |
| money_level | moneyline | 309-156 | 66.5 | 65.1 | 1.4 | -30.27 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 210-193 | 52.1 | 48.6 | 3.5 | -4.75 | -1.2 |  |  | no edge shown yet |
| money_level | total | 253-245 | 50.8 | 51.7 | -0.9 | -17.32 | -3.5 |  |  | no edge shown yet |
| sharp_gap | moneyline | 168-258 | 39.4 | 44.0 | -4.6 | -79.19 | -18.6 |  |  | DROP: below break-even |
| sharp_gap | spread | 203-197 | 50.7 | 49.1 | 1.7 | -14.42 | -3.6 |  |  | no edge shown yet |
| sharp_gap | total | 243-231 | 51.3 | 49.8 | 1.5 | -9.94 | -2.1 |  |  | no edge shown yet |
| money_moving | moneyline | 176-248 | 41.5 | 44.6 | -3.1 | -66.46 | -15.7 |  |  | DROP: below break-even |
| money_moving | spread | 203-197 | 50.7 | 49.1 | 1.7 | -14.42 | -3.6 |  |  | no edge shown yet |
| money_moving | total | 248-232 | 51.7 | 49.8 | 1.9 | -6.47 | -1.3 |  |  | no edge shown yet |
| pin_value | moneyline | 15-23 | 39.5 | 43.0 | -3.5 | +10.99 | 28.9 |  |  | DROP: below break-even |
| pin_value | spread | 121-111 | 52.2 | 49.8 | 2.4 | -6.28 | -2.7 |  |  | no edge shown yet |
| pin_value | total | 135-124 | 52.1 | 50.4 | 1.7 | -2.59 | -1.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 127-99 | 56.2 | 57.1 | -0.9 | -16.95 | -7.5 |  |  | no edge shown yet |
| consensus_gap | spread | 52-43 | 54.7 | 49.1 | 5.7 | +1.7 | 1.8 |  |  | no edge shown yet |
| consensus_gap | total | 62-46 | 57.4 | 50.7 | 6.7 | +9.36 | 8.7 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 104-44 | 70.3 | 66.8 | 3.5 | -2.1 | -1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 87-97 | 47.3 | 46.5 | 0.8 | -1.79 | -1.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 68-156 | 30.4 | 31.6 | -1.2 | -28.09 | -12.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 37-61 | 37.8 | 31.7 | 6.1 | +7.48 | 7.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 39-33 | 54.2 | 55.3 | -1.1 | -9.13 | -12.7 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 111-66 | 62.7 | 64.8 | -2.1 | -22.18 | -12.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 162-242 | 40.1 | 44.0 | -3.9 | -65.58 | -16.2 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 90-145 | 38.3 | 42.6 | -4.3 | -42.11 | -17.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 85-147 | 36.6 | 42.1 | -5.5 | -44.72 | -19.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 113-82 | 57.9 | 60.1 | -2.1 | -22.24 | -11.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 106-85 | 55.5 | 59.7 | -4.2 | -27.46 | -14.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 42-114 | 26.9 | 31.9 | -5.0 | -34.36 | -22.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 37-99 | 27.2 | 31.2 | -4.0 | -25.35 | -18.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 41-110 | 27.2 | 31.9 | -4.8 | -32.08 | -21.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 33-93 | 26.2 | 30.9 | -4.7 | -23.59 | -18.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 37-99 | 27.2 | 31.2 | -4.0 | -25.21 | -18.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 42-114 | 26.9 | 31.9 | -5.0 | -34.36 | -22.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 38-48 | 44.2 | 51.8 | -7.6 | -13.96 | -16.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 5-18 | 21.7 | 32.6 | -10.8 | -11.52 | -50.1 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 30.9 | -4.3 | -5.12 | -34.1 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 38-51 | 42.7 | 51.1 | -8.4 | -16.82 | -18.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-7 | 41.7 | 34.1 | 7.6 | -0.02 | -0.2 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 5-11 | 31.2 | 40.5 | -9.2 | -5.48 | -34.2 |  |  | keep collecting (16/30) |
| money_moving+pin_rlm | moneyline | 29-72 | 28.7 | 32.4 | -3.7 | -17.13 | -17.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 29-77 | 27.4 | 32.4 | -5.0 | -22.13 | -20.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-10 | 41.2 | 42.1 | -1.0 | +5.47 | 32.2 |  |  | keep collecting (17/30) |
| money_level+rlm_ratio | moneyline | 6-16 | 27.3 | 37.9 | -10.6 | -9.34 | -42.5 |  |  | keep collecting (22/30) |
| consensus_gap+pin_move | moneyline | 31-15 | 67.4 | 54.1 | 13.2 | +15.6 | 33.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 55-34 | 61.8 | 63.5 | -1.7 | -4.32 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 8-14 | 36.4 | 32.7 | 3.7 | +4.17 | 18.9 |  |  | keep collecting (22/30) |
| follow_move+money_delta | moneyline | 29-78 | 27.1 | 33.8 | -6.7 | -36.53 | -34.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 25-64 | 28.1 | 32.2 | -4.1 | -13.65 | -15.3 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 46-108 | 29.9 | 32.7 | -2.8 | -30.62 | -19.9 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 16-41 | 28.1 | 32.9 | -4.9 | -21.0 | -36.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 16-50 | 24.2 | 32.7 | -8.4 | -29.58 | -44.8 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 21-64 | 24.7 | 31.4 | -6.7 | -30.65 | -36.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 23-72 | 24.2 | 32.5 | -8.3 | -36.71 | -38.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 46-108 | 29.9 | 32.7 | -2.8 | -30.62 | -19.9 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 44-65 | 40.4 | 41.4 | -1.1 | -5.33 | -4.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 25-55 | 31.2 | 32.3 | -1.1 | -5.27 | -6.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 22-50 | 30.6 | 32.5 | -2.0 | -3.73 | -5.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 42-70 | 37.5 | 40.8 | -3.3 | -10.72 | -9.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 20-53 | 27.4 | 30.9 | -3.5 | -8.47 | -11.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 25-64 | 28.1 | 32.2 | -4.1 | -13.65 | -15.3 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-3 | 57.1 | 52.7 | 4.4 | +10.32 | 147.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +10.98 | 366.0 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 13-12 | 52.0 | 40.1 | 11.9 | +4.11 | 16.5 |  |  | keep collecting (25/30) |
| money_level+pin_value | moneyline | 6-8 | 42.9 | 58.2 | -15.3 | -4.36 | -31.2 |  |  | keep collecting (14/30) |
| pin_move+pin_value | moneyline | 6-6 | 50.0 | 50.0 | 0.0 | -0.39 | -3.3 |  |  | keep collecting (12/30) |
| money_delta+pin_value | moneyline | 3-5 | 37.5 | 30.9 | 6.6 | +7.28 | 91.0 |  |  | keep collecting (8/30) |
| money_moving+pin_value | moneyline | 5-10 | 33.3 | 38.6 | -5.2 | +3.73 | 24.9 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | moneyline | 5-12 | 29.4 | 42.1 | -12.7 | +1.73 | 10.2 |  |  | keep collecting (17/30) |
| pin_rlm+pin_value | moneyline | 1-2 | 33.3 | 30.9 | 2.4 | -0.62 | -20.7 |  |  | keep collecting (3/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 30.9 | 69.1 | +1.38 | 138.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | spread | 96-98 | 49.5 | 51.3 | -1.8 | -10.3 | -5.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 203-197 | 50.7 | 49.1 | 1.7 | -14.42 | -3.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 50-45 | 52.6 | 53.0 | -0.3 | +1.58 | 1.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 156-145 | 51.8 | 48.4 | 3.4 | -5.19 | -1.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 156-145 | 51.8 | 48.4 | 3.4 | -5.19 | -1.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 29-31 | 48.3 | 53.2 | -4.8 | -3.95 | -6.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 35-35 | 50.0 | 49.2 | 0.8 | -4.83 | -6.9 |  |  | no edge shown yet |
| follow_move+money_level | spread | 74-61 | 54.8 | 50.0 | 4.8 | +6.07 | 4.5 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 84-76 | 52.5 | 50.5 | 2.0 | +0.2 | 0.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 84-76 | 52.5 | 50.5 | 2.0 | +0.2 | 0.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 63-55 | 53.4 | 49.9 | 3.5 | +1.48 | 1.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 71-68 | 51.1 | 50.3 | 0.8 | -4.16 | -3.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 71-68 | 51.1 | 50.3 | 0.8 | -4.16 | -3.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 15-15 | 50.0 | 48.9 | 1.1 | -1.53 | -5.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 29-34 | 46.0 | 50.3 | -4.2 | -7.76 | -12.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 29-34 | 46.0 | 50.3 | -4.2 | -7.76 | -12.3 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 23-24 | 48.9 | 47.6 | 1.3 | -4.34 | -9.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 19-22 | 46.3 | 48.3 | -2.0 | -5.67 | -13.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 19-22 | 46.3 | 48.3 | -2.0 | -5.67 | -13.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 57-55 | 50.9 | 48.3 | 2.6 | -6.09 | -5.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 53-58 | 47.7 | 49.0 | -1.3 | -12.24 | -11.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 53-58 | 47.7 | 49.0 | -1.3 | -12.24 | -11.0 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 19-26 | 42.2 | 52.2 | -10.0 | -8.73 | -19.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 23-19 | 54.8 | 51.0 | 3.8 | +1.76 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 7-8 | 46.7 | 51.1 | -4.4 | -1.69 | -11.3 |  |  | keep collecting (15/30) |
| money_moving+rlm_ratio | spread | 23-19 | 54.8 | 51.0 | 3.8 | +1.76 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 23-19 | 54.8 | 51.0 | 3.8 | +1.76 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 38-26 | 59.4 | 50.7 | 8.7 | +7.1 | 11.1 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 57-45 | 55.9 | 51.1 | 4.7 | +4.55 | 4.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 17-17 | 50.0 | 50.3 | -0.3 | -2.34 | -6.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 15-8 | 65.2 | 50.2 | 15.0 | +4.92 | 21.4 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_quiet | spread | 4-1 | 80.0 | 55.3 | 24.7 | +2.51 | 50.2 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | spread | 7-6 | 53.8 | 53.7 | 0.2 | +0.18 | 1.4 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | spread | 11-14 | 44.0 | 53.2 | -9.2 | -3.75 | -15.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 18-16 | 52.9 | 52.2 | 0.8 | +0.45 | 1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-6 | 57.1 | 52.3 | 4.9 | +1.24 | 8.9 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | spread | 18-16 | 52.9 | 52.2 | 0.8 | +0.45 | 1.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 5-4 | 55.6 | 52.9 | 2.6 | +0.38 | 4.2 |  |  | keep collecting (9/30) |
| money_delta+pin_move | spread | 15-20 | 42.9 | 52.3 | -9.4 | -6.43 | -18.4 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 13-8 | 61.9 | 52.3 | 9.6 | +3.48 | 16.6 |  |  | keep collecting (21/30) |
| money_moving+pin_rlm | spread | 15-11 | 57.7 | 50.8 | 6.9 | +2.62 | 10.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 15-11 | 57.7 | 50.8 | 6.9 | +2.62 | 10.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 7-4 | 63.6 | 53.4 | 10.3 | +2.19 | 19.9 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 15-11 | 57.7 | 50.8 | 6.9 | +2.62 | 10.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 53.2 | 26.8 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 13-9 | 59.1 | 50.5 | 8.6 | +2.7 | 12.3 |  |  | keep collecting (22/30) |
| pin_move+rlm_ratio | spread | 15-8 | 65.2 | 49.8 | 15.4 | +5.57 | 24.2 |  |  | keep collecting (23/30) |
| pin_value+rlm_ratio | spread | 5-1 | 83.3 | 51.8 | 31.6 | +3.38 | 56.4 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | spread | 11-7 | 61.1 | 49.4 | 11.7 | +3.1 | 17.2 |  |  | keep collecting (18/30) |
| money_delta+pin_rlm | spread | 7-6 | 53.8 | 52.8 | 1.0 | +0.4 | 3.1 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 6-2 | 75.0 | 51.3 | 23.7 | +3.48 | 43.5 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | spread | 11-7 | 61.1 | 49.4 | 11.7 | +3.1 | 17.2 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | spread | 5-7 | 41.7 | 49.1 | -7.5 | -2.46 | -20.5 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | spread | 4-3 | 57.1 | 52.3 | 4.9 | +0.47 | 6.7 |  |  | keep collecting (7/30) |
| money_delta+money_moving | total | 71-61 | 53.8 | 48.0 | 5.8 | +4.34 | 3.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 71-60 | 54.2 | 48.0 | 6.2 | +5.34 | 4.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 239-225 | 51.5 | 49.8 | 1.8 | -7.61 | -1.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 109-126 | 46.4 | 47.7 | -1.3 | -25.21 | -10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 26-14 | 65.0 | 50.0 | 15.0 | +9.29 | 23.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | total | 39-24 | 61.9 | 52.3 | 9.6 | +10.4 | 16.5 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | total | 35-25 | 58.3 | 50.4 | 7.9 | +6.32 | 10.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 20-12 | 62.5 | 50.0 | 12.5 | +5.89 | 18.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 35-28 | 55.6 | 50.4 | 5.2 | +3.27 | 5.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 35-26 | 57.4 | 50.4 | 7.0 | +5.32 | 8.7 |  |  | no edge shown yet |
| follow_move+money_level | total | 92-91 | 50.3 | 51.0 | -0.7 | -7.64 | -4.2 |  |  | no edge shown yet |
| follow_move+money_moving | total | 148-144 | 50.7 | 49.2 | 1.5 | -8.8 | -3.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 111-117 | 48.7 | 49.2 | -0.5 | -15.43 | -6.8 |  |  | no edge shown yet |
| follow_move+pin_value | total | 55-49 | 52.9 | 49.6 | 3.3 | +0.61 | 0.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 149-145 | 50.7 | 49.2 | 1.5 | -8.9 | -3.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 134-123 | 52.1 | 51.3 | 0.8 | -2.2 | -0.9 |  |  | no edge shown yet |
| money_level+pin_move | total | 67-66 | 50.4 | 51.1 | -0.7 | -5.51 | -4.1 |  |  | no edge shown yet |
| money_level+pin_value | total | 73-63 | 53.7 | 51.8 | 1.9 | +2.08 | 1.5 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 129-121 | 51.6 | 51.3 | 0.3 | -4.63 | -1.9 |  |  | no edge shown yet |
| money_moving+pin_move | total | 94-88 | 51.6 | 49.3 | 2.3 | -2.34 | -1.3 |  |  | no edge shown yet |
| money_moving+pin_value | total | 66-55 | 54.5 | 50.1 | 4.4 | +4.44 | 3.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 61-61 | 50.0 | 49.8 | 0.2 | -6.0 | -4.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 91-90 | 50.3 | 49.3 | 1.0 | -7.07 | -3.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 65-58 | 52.8 | 50.1 | 2.7 | +0.53 | 0.4 |  |  | no edge shown yet |
| follow_move+money_delta | total | 57-57 | 50.0 | 47.8 | 2.2 | -4.48 | -3.9 |  |  | no edge shown yet |
| money_delta+pin_move | total | 37-37 | 50.0 | 47.7 | 2.3 | -2.94 | -4.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 37-35 | 51.4 | 47.5 | 3.9 | -0.78 | -1.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 53-58 | 47.7 | 47.8 | -0.0 | -9.12 | -8.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 87-83 | 51.2 | 48.0 | 3.2 | -3.09 | -1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 44-38 | 53.7 | 47.7 | 5.9 | +2.63 | 3.2 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 72-69 | 51.1 | 47.7 | 3.3 | -2.67 | -1.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 86-80 | 51.8 | 48.0 | 3.8 | -1.0 | -0.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 59-61 | 49.2 | 47.7 | 1.5 | -6.61 | -5.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 72-71 | 50.3 | 47.7 | 2.6 | -4.71 | -3.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 87-83 | 51.2 | 48.0 | 3.2 | -3.09 | -1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 10-2 | 83.3 | 47.9 | 35.4 | +7.03 | 58.6 |  |  | keep collecting (12/30) |
| consensus_gap+rlm_quiet | total | 10-7 | 58.8 | 47.8 | 11.0 | +2.13 | 12.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | total | 9-4 | 69.2 | 47.9 | 21.3 | +4.17 | 32.0 |  |  | keep collecting (13/30) |
| money_delta+pin_value | total | 22-14 | 61.1 | 48.1 | 13.1 | +5.93 | 16.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 24-25 | 49.0 | 47.7 | 1.3 | -3.11 | -6.3 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 17-17 | 50.0 | 48.1 | 1.9 | -1.65 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 50-44 | 53.2 | 47.9 | 5.3 | +1.89 | 2.0 |  |  | no edge shown yet |
| money_delta+money_level | total | 15-23 | 39.5 | 48.4 | -9.0 | -9.21 | -24.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | total | 27-23 | 54.0 | 47.6 | 6.4 | +1.89 | 3.8 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 10-12 | 45.5 | 48.2 | -2.7 | -2.82 | -12.8 |  |  | keep collecting (22/30) |
| money_level+rlm_ratio | total | 18-19 | 48.6 | 48.7 | -0.1 | -2.6 | -7.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 55-45 | 55.0 | 47.9 | 7.1 | +5.44 | 5.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 55-47 | 53.9 | 47.9 | 6.0 | +3.44 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 50-45 | 52.6 | 48.0 | 4.7 | +0.89 | 0.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 50-44 | 53.2 | 47.9 | 5.3 | +1.89 | 2.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 55-47 | 53.9 | 47.9 | 6.0 | +3.44 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 32-32 | 50.0 | 47.8 | 2.2 | -2.63 | -4.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 5-3 | 62.5 | 48.1 | 14.4 | +1.54 | 19.3 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | total | 18-16 | 52.9 | 47.8 | 5.1 | +0.34 | 1.0 |  |  | no edge shown yet |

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
| rlm_quiet | both | 61-76 | 44.5 | 36.7 | 7.8 | +30.6 | 22.3 | 0.57 | 47.4 | DROP: below break-even |
| pin_move | both | 14-29 | 32.6 | 50.6 | -18.0 | -17.19 | -40.0 | 0.48 | 48.8 | INVERT candidate: wrong well beyond its base rate |
| money_delta | both | 14-12 | 53.8 | 39.8 | 14.0 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-4 | 20.0 | 37.1 | -17.1 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | both | 911-824 | 52.5 | 50.5 | 2.0 | -57.3 | -3.3 | 0.15 | 40.7 | no edge shown yet |
| rlm_ratio | both | 43-34 | 55.8 | 39.3 | 16.5 | +40.77 | 52.9 | 0.46 | 53.2 | no edge shown yet |
| money_level | both | 262-178 | 59.5 | 58.7 | 0.9 | -24.84 | -5.6 | -0.26 | 36.8 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 217-190 | 53.3 | 49.1 | 4.3 | +31.5 | 7.7 | 0.23 | 43.5 | no edge shown yet |
| money_moving | both | 165-129 | 56.1 | 50.2 | 5.9 | +25.21 | 8.6 | 0.21 | 44.2 | no edge shown yet |
| pin_value | both | 74-73 | 50.3 | 49.0 | 1.4 | -7.23 | -4.9 | 0.13 | 38.1 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 52.1 | -32.1 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 449-495 | 47.6 | 49.9 | -2.4 | -82.5 | -8.7 | 0.44 | 46.8 | DROP: below break-even |
| consensus_gap+money_level | both | 61-48 | 56.0 | 62.7 | -6.8 | -14.72 | -13.5 | -0.12 | 39.4 | no edge shown yet |
| consensus_gap+money_moving | both | 30-30 | 50.0 | 48.9 | 1.1 | +3.53 | 5.9 | 0.59 | 48.3 | no edge shown yet |
| consensus_gap+pin_value | both | 30-31 | 49.2 | 47.2 | 2.0 | -4.8 | -7.9 | 0.27 | 44.3 | no edge shown yet |
| follow_move+rlm_quiet | both | 61-76 | 44.5 | 36.7 | 7.8 | +30.6 | 22.3 | 0.57 | 47.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 43-34 | 55.8 | 39.3 | 16.5 | +40.77 | 52.9 | 0.46 | 53.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 109-65 | 62.6 | 49.2 | 13.5 | +47.18 | 27.1 | 0.43 | 47.1 | !! CHECK: follow_move+sharp_gap early both all sits +13.5 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 97-57 | 63.0 | 57.1 | 5.9 | +4.76 | 3.1 | -0.06 | 44.8 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.4 | 5.2 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 13-8 | 61.9 | 50.6 | 11.3 | +3.52 | 16.7 | 0.41 | 47.6 | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 28-21 | 57.1 | 37.0 | 20.1 | +38.35 | 78.3 | 0.25 | 51.0 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 31-27 | 53.4 | 37.5 | 15.9 | +35.08 | 60.5 | 0.37 | 50.0 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 43-34 | 55.8 | 39.3 | 16.5 | +40.77 | 52.9 | 0.46 | 53.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 148-100 | 59.7 | 55.8 | 3.8 | -2.61 | -1.1 | -0.04 | 40.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 100-78 | 56.2 | 48.1 | 8.1 | +32.11 | 18.0 | 0.35 | 47.2 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 42.9 | 1.5 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.5 | 12.5 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.8 | 30.2 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 38.7 | 13.7 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.9 | -50.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 64-69 | 48.1 | 52.8 | -4.7 | -13.13 | -9.9 | 0.94 | 56.4 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 6-8 | 42.9 | 35.7 | 7.2 | +6.81 | 48.7 | 1.03 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 25-23 | 52.1 | 48.9 | 3.2 | -1.0 | -2.1 | -0.15 | 29.2 | no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 42.8 | -26.2 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 45-64 | 41.3 | 49.2 | -7.9 | -9.45 | -8.7 | 0.47 | 45.0 | DROP: below break-even |
| follow_move+money_level | both | 127-64 | 66.5 | 59.2 | 7.2 | -0.38 | -0.2 | -0.01 | 40.8 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 13-13 | 50.0 | 42.8 | 7.2 | +0.56 | 2.1 | 0.93 | 61.5 | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.4 | 14.6 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 82-50 | 62.1 | 50.5 | 11.6 | +35.05 | 26.6 | 0.42 | 49.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.4 | 50.6 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 39.6 | 22.0 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.1 | 23.1 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 24-23 | 51.1 | 37.3 | 13.8 | +27.81 | 59.2 | 0.67 | 46.8 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-14 | 62.2 | 40.0 | 22.2 | +33.93 | 91.7 | 0.81 | 56.8 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 38.8 | 21.2 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 5-15 | 25.0 | 50.3 | -25.3 | -10.37 | -51.8 | 0.66 | 45.0 | keep collecting (20/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 49.0 | -4.0 | -3.39 | -16.9 | 0.52 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 2-7 | 22.2 | 49.6 | -27.4 | -5.14 | -57.1 | 0.36 | 55.6 | keep collecting (9/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 50.1 | -10.1 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 37.1 | -17.1 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.3 | -51.3 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-4 | 33.3 | 46.9 | -13.5 | -2.87 | -47.8 | 0.47 | 33.3 | keep collecting (6/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.8 | -9.5 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 28.5 | 21.5 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 1-1 | 50.0 | 28.5 | 21.5 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.3 | 26.2 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.1 | 0.9 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-1 | 0.0 | 49.1 | -49.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 34-51 | 40.0 | 29.0 | 11.0 | +31.0 | 36.5 | 0.54 | 45.9 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 24-23 | 51.1 | 49.3 | 1.8 | -1.05 | -2.2 | 0.79 | 55.3 | no edge shown yet |
| pin_move | moneyline | 3-7 | 30.0 | 54.3 | -24.3 | -5.36 | -53.5 | 0.55 | 60.0 | keep collecting (10/30) |
| pin_move | spread | 2-11 | 15.4 | 48.7 | -33.3 | -9.15 | -70.4 | 0.23 | 30.8 | keep collecting (13/30) |
| pin_move | total | 9-11 | 45.0 | 49.9 | -4.9 | -2.69 | -13.5 | 0.6 | 55.0 | keep collecting (20/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.5 | 4.8 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.4 | 25.6 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 37.1 | -17.1 | -3.07 | -61.5 | -0.3 | 60.0 | keep collecting (5/30) |
| follow_move | moneyline | 360-274 | 56.8 | 51.6 | 5.2 | -13.35 | -2.1 | 0.05 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 236-252 | 48.4 | 50.0 | -1.7 | -33.97 | -7.0 | 0.03 | 33.2 | DROP: below break-even |
| follow_move | total | 315-298 | 51.4 | 49.9 | 1.5 | -9.97 | -1.6 | 0.35 | 45.2 | no edge shown yet |
| rlm_ratio | moneyline | 21-21 | 50.0 | 30.6 | 19.4 | +33.49 | 79.7 | 0.3 | 52.4 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.3 | -2.3 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 19-10 | 65.5 | 49.2 | 16.3 | +7.44 | 25.7 | 0.72 | 62.1 | keep collecting (29/30) |
| money_level | moneyline | 147-74 | 66.5 | 67.0 | -0.5 | -25.15 | -11.4 | -0.41 | 39.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.8 | 1.2 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 97-86 | 53.0 | 50.5 | 2.5 | +2.06 | 1.1 | -0.32 | 30.6 | no edge shown yet |
| sharp_gap | moneyline | 97-100 | 49.2 | 48.1 | 1.1 | +12.58 | 6.4 | 0.14 | 48.2 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.7 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 100-74 | 57.5 | 49.9 | 7.5 | +16.92 | 9.7 | 0.22 | 38.5 | no edge shown yet |
| money_moving | moneyline | 73-67 | 52.1 | 50.6 | 1.5 | +3.67 | 2.6 | 0.16 | 50.0 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.0 | 23.0 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 74-55 | 57.4 | 50.0 | 7.4 | +12.36 | 9.6 | 0.19 | 37.2 | no edge shown yet |
| pin_value | moneyline | 2-8 | 20.0 | 41.4 | -21.4 | -6.31 | -63.1 | 0.33 | 60.0 | keep collecting (10/30) |
| pin_value | spread | 36-33 | 52.2 | 48.9 | 3.2 | -1.43 | -2.1 | 0.22 | 34.8 | no edge shown yet |
| pin_value | total | 36-32 | 52.9 | 50.1 | 2.9 | +0.51 | 0.7 | 0.01 | 38.2 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.5 | -20.1 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 200-266 | 42.9 | 50.4 | -7.4 | -74.38 | -16.0 | 0.3 | 46.1 | DROP: below break-even |
| consensus_gap | spread | 111-95 | 53.9 | 48.7 | 5.2 | +1.78 | 0.9 | 0.34 | 40.8 | no edge shown yet |
| consensus_gap | total | 138-134 | 50.7 | 50.1 | 0.7 | -9.89 | -3.6 | 0.75 | 52.6 | no edge shown yet |
| money_level+sharp_gap | moneyline | 71-40 | 64.0 | 63.0 | 1.0 | -12.39 | -11.2 | -0.29 | 45.9 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 32-36 | 47.1 | 56.3 | -9.3 | -8.77 | -12.9 | 0.66 | 52.9 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 33.9 | -8.9 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| consensus_gap+rlm_quiet | moneyline | 3-6 | 33.3 | 28.5 | 4.8 | +6.12 | 68.0 | 1.16 | 88.9 | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.8 | -9.5 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 34-51 | 40.0 | 29.0 | 11.0 | +31.0 | 36.5 | 0.54 | 45.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 44-21 | 67.7 | 66.8 | 0.9 | -7.51 | -11.6 | -0.3 | 49.2 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 29-48 | 37.7 | 49.2 | -11.5 | -7.65 | -9.9 | 0.45 | 46.8 | DROP: below break-even |
| follow_move+money_level | moneyline | 79-24 | 76.7 | 67.3 | 9.4 | -4.03 | -3.9 | -0.33 | 38.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 44-23 | 65.7 | 51.6 | 14.1 | +27.31 | 40.8 | 0.25 | 49.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 46-34 | 57.5 | 67.7 | -10.2 | -13.94 | -17.4 | -0.33 | 40.0 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 52-31 | 62.7 | 48.7 | 13.9 | +29.31 | 35.3 | 0.23 | 48.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 38-43 | 46.9 | 46.0 | 0.9 | +10.79 | 13.3 | 0.35 | 56.8 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-26 | 38.1 | 49.0 | -10.9 | -4.86 | -11.6 | 0.68 | 52.4 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-21 | 50.0 | 30.6 | 19.4 | +33.49 | 79.7 | 0.3 | 52.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-15 | 51.6 | 29.9 | 21.7 | +33.4 | 107.7 | 0.17 | 48.4 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-19 | 45.7 | 29.8 | 15.9 | +29.4 | 84.0 | 0.19 | 48.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-21 | 50.0 | 30.6 | 19.4 | +33.49 | 79.7 | 0.3 | 52.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.5 | 11.5 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-16 | 44.8 | 30.0 | 14.8 | +24.84 | 85.7 | 0.92 | 51.7 | keep collecting (29/30) |
| money_moving+rlm_ratio | moneyline | 11-8 | 57.9 | 30.8 | 27.1 | +28.85 | 151.8 | 0.9 | 57.9 | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.5 | 4.8 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.5 | 7.8 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.3 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-3 | 25.0 | 39.3 | -14.3 | -2.07 | -51.8 | -0.7 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 37.1 | -17.1 | -3.07 | -61.5 | -0.3 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-1 | 66.7 | 42.8 | 23.8 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 5-6 | 45.5 | 32.4 | 13.0 | +0.09 | 0.8 | 0.65 | 63.6 | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.8 | -9.5 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-1 | 50.0 | 28.5 | 21.5 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 1-1 | 50.0 | 28.5 | 21.5 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.5 | 38.1 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.5 | 31.5 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.5 | 51.5 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.5 | 4.8 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.5 | -1.1 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.5 | 36.8 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 15-9 | 62.5 | 48.0 | 14.5 | +3.84 | 16.0 | 0.29 | 37.5 | keep collecting (24/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.3 | 10.7 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.3 | -2.3 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.6 | 10.2 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.3 | 14.2 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.5 | -5.7 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.3 | -2.3 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 48.9 | 4.9 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.3 | 17.4 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 10-12 | 45.5 | 47.8 | -2.3 | -3.3 | -15.0 | 1.0 | 50.0 | keep collecting (22/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.5 | 16.0 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.1 | 6.4 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-9 | 59.1 | 48.4 | 10.7 | +2.36 | 10.7 | 0.18 | 27.3 | keep collecting (22/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.5 | 53.5 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.5 | 53.5 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.5 | 53.5 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.7 | 27.3 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.5 | 53.5 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.5 | 53.5 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.5 | -3.5 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.2 | 15.5 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 48.1 | -37.0 | -7.09 | -78.8 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 0-3 | 0.0 | 48.8 | -48.8 | -3.0 | -100.0 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_move | spread | 2-4 | 33.3 | 47.7 | -14.4 | -2.15 | -35.8 | 0.0 | 16.7 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.5 | 53.5 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 24-23 | 51.1 | 49.3 | 1.8 | -1.05 | -2.2 | 0.79 | 55.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-30 | 58.9 | 50.4 | 8.5 | +9.16 | 12.5 | -0.12 | 35.6 | no edge shown yet |
| money_level+sharp_gap | total | 63-48 | 56.8 | 50.3 | 6.4 | +9.16 | 8.3 | -0.07 | 34.2 | no edge shown yet |
| money_moving+sharp_gap | total | 52-30 | 63.4 | 49.9 | 13.5 | +17.28 | 21.1 | 0.26 | 36.6 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.9 | -50.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 9-4 | 69.2 | 49.7 | 19.6 | +4.11 | 31.6 | 0.23 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 36-30 | 54.5 | 50.4 | 4.1 | +2.67 | 4.1 | 0.2 | 42.4 | no edge shown yet |
| follow_move+pin_value | total | 11-12 | 47.8 | 50.0 | -2.2 | -2.08 | -9.0 | -0.3 | 30.4 | keep collecting (23/30) |
| follow_move+rlm_ratio | total | 19-10 | 65.5 | 49.2 | 16.3 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 47-27 | 63.5 | 49.9 | 13.6 | +15.78 | 21.3 | 0.54 | 47.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 6-5 | 54.5 | 49.3 | 5.3 | +0.54 | 4.9 | 1.09 | 72.7 | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.6 | 25.4 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 19-10 | 65.5 | 49.2 | 16.3 | +7.44 | 25.7 | 0.72 | 62.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 29-24 | 54.7 | 49.8 | 4.9 | +2.52 | 4.7 | 0.57 | 49.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.6 | 5.0 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 13-16 | 44.8 | 50.2 | -5.4 | -4.34 | -14.9 | 0.34 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.11 | -13.0 | 0.0 | 29.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.4 | 17.3 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 22-21 | 51.2 | 49.8 | 1.3 | -1.07 | -2.5 | 1.35 | 65.1 | no edge shown yet |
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
| rlm_quiet | both | 409-583 | 41.2 | 42.0 | -0.7 | -85.63 | -8.6 |  |  | DROP: below break-even |
| pin_move | both | 899-899 | 50.0 | 49.6 | 0.4 | -43.02 | -2.4 |  |  | DROP: below break-even |
| money_delta | both | 501-677 | 42.5 | 43.8 | -1.2 | -106.76 | -9.1 |  |  | DROP: below break-even |
| pin_rlm | both | 239-296 | 44.7 | 41.8 | 2.9 | +11.22 | 2.1 |  |  | DROP: below break-even |
| follow_move | both | 1452-1403 | 50.9 | 50.5 | 0.4 | -179.69 | -6.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 352-441 | 44.4 | 43.0 | 1.4 | -34.54 | -4.4 |  |  | DROP: below break-even |
| money_level | both | 1854-1398 | 57.0 | 55.3 | 1.7 | -119.18 | -3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1459-1661 | 46.8 | 47.5 | -0.8 | -222.14 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 1473-1652 | 47.1 | 47.8 | -0.6 | -213.55 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 626-618 | 50.3 | 48.6 | 1.7 | +5.88 | 0.5 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.2 | 15.5 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 571-636 | 47.3 | 49.8 | -2.5 | -93.49 | -7.7 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 207-182 | 53.2 | 51.8 | 1.4 | -10.14 | -2.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 239-336 | 41.6 | 46.7 | -5.1 | -45.11 | -7.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 149-129 | 53.6 | 51.3 | 2.3 | +20.26 | 7.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 37-53 | 41.1 | 39.3 | 1.8 | +11.02 | 12.2 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 212-220 | 49.1 | 46.9 | 2.2 | +9.26 | 2.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 42-59 | 41.6 | 40.5 | 1.1 | -0.18 | -0.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 238-344 | 40.9 | 46.3 | -5.4 | -49.96 | -8.6 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 779-851 | 47.8 | 48.3 | -0.5 | -117.03 | -7.2 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 651-668 | 49.4 | 49.6 | -0.2 | -60.26 | -4.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 194-229 | 45.9 | 42.7 | 3.2 | -4.09 | -1.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 222-199 | 52.7 | 49.4 | 3.4 | +8.38 | 2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 352-441 | 44.4 | 43.0 | 1.4 | -34.54 | -4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 780-851 | 47.8 | 48.2 | -0.3 | -109.62 | -6.7 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 508-552 | 47.9 | 48.1 | -0.2 | -39.82 | -3.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 233-285 | 45.0 | 41.8 | 3.2 | +16.25 | 3.1 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 281-309 | 47.6 | 47.9 | -0.3 | -19.19 | -3.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 342-427 | 44.5 | 43.1 | 1.4 | -31.08 | -4.0 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1415-1601 | 46.9 | 47.6 | -0.6 | -197.84 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 224-247 | 47.6 | 43.4 | 4.2 | +22.29 | 4.7 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 281-269 | 51.1 | 49.6 | 1.5 | -7.85 | -1.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 203-216 | 48.4 | 44.1 | 4.3 | +14.98 | 3.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 510-560 | 47.7 | 48.0 | -0.3 | -44.69 | -4.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 66-64 | 50.8 | 46.8 | 3.9 | +13.5 | 10.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 194-229 | 45.9 | 42.7 | 3.2 | -4.09 | -1.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 239-296 | 44.7 | 41.8 | 2.9 | +11.22 | 2.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 61-51 | 54.5 | 48.6 | 5.8 | +4.85 | 4.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 282-315 | 47.2 | 48.0 | -0.7 | -24.3 | -4.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 352-441 | 44.4 | 43.0 | 1.4 | -34.54 | -4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 256-337 | 43.2 | 44.5 | -1.3 | -72.21 | -12.2 |  |  | DROP: below break-even |
| money_level+money_moving | both | 999-881 | 53.1 | 52.2 | 0.9 | -75.94 | -4.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 978-873 | 52.8 | 52.1 | 0.8 | -76.14 | -4.1 |  |  | no edge shown yet |
| follow_move+money_level | both | 841-619 | 57.6 | 55.9 | 1.7 | -68.34 | -4.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 132-125 | 51.4 | 47.6 | 3.8 | +1.44 | 0.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 368-257 | 58.9 | 58.7 | 0.2 | -19.62 | -3.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 478-424 | 53.0 | 53.3 | -0.3 | -37.11 | -4.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 310-285 | 52.1 | 50.0 | 2.1 | -16.11 | -2.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 38-73 | 34.2 | 38.5 | -4.2 | -15.95 | -14.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 409-583 | 41.2 | 42.0 | -0.7 | -85.63 | -8.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 225-335 | 40.2 | 41.3 | -1.2 | -50.2 | -9.0 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 372-533 | 41.1 | 42.2 | -1.1 | -82.21 | -9.1 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 64-129 | 33.2 | 38.4 | -5.2 | -19.1 | -9.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 160-161 | 49.8 | 46.8 | 3.0 | +4.96 | 1.5 |  |  | no edge shown yet |
| money_delta+pin_value | both | 106-99 | 51.7 | 47.2 | 4.5 | +10.12 | 4.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 369-527 | 41.2 | 42.2 | -1.0 | -79.38 | -8.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 179-282 | 38.8 | 40.0 | -1.1 | -40.6 | -8.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 217-330 | 39.7 | 41.2 | -1.5 | -51.2 | -9.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 118-200 | 37.1 | 41.4 | -4.3 | -65.97 | -20.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 207-258 | 44.5 | 43.4 | 1.1 | -11.85 | -2.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 100-151 | 39.8 | 39.9 | -0.0 | -18.11 | -7.2 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.2 | 15.5 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 186-237 | 44.0 | 45.3 | -1.3 | -40.31 | -9.5 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 83-74 | 52.9 | 46.5 | 6.4 | +7.49 | 4.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 132-174 | 43.1 | 41.4 | 1.7 | -15.86 | -5.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 184-234 | 44.0 | 42.7 | 1.3 | -35.87 | -8.6 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 57-68 | 45.6 | 48.0 | -2.4 | -5.52 | -4.4 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.1 | 50.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 120-266 | 31.1 | 29.3 | 1.8 | -35.55 | -9.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 95-89 | 51.6 | 51.5 | 0.1 | -0.74 | -0.4 |  |  | no edge shown yet |
| rlm_quiet | total | 194-228 | 46.0 | 49.4 | -3.4 | -49.34 | -11.7 |  |  | DROP: below break-even |
| pin_move | moneyline | 213-215 | 49.8 | 47.9 | 1.9 | +15.47 | 3.6 |  |  | no edge shown yet |
| pin_move | spread | 338-348 | 49.3 | 50.5 | -1.2 | -40.12 | -5.8 |  |  | DROP: below break-even |
| pin_move | total | 348-336 | 50.9 | 49.8 | 1.1 | -18.38 | -2.7 |  |  | no edge shown yet |
| money_delta | moneyline | 98-281 | 25.9 | 30.4 | -4.5 | -79.21 | -20.9 |  |  | DROP: below break-even |
| money_delta | spread | 163-176 | 48.1 | 51.1 | -3.0 | -27.52 | -8.1 |  |  | DROP: below break-even |
| money_delta | total | 240-220 | 52.2 | 49.4 | 2.8 | -0.03 | -0.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 67-151 | 30.7 | 30.1 | 0.6 | -1.16 | -0.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 40-34 | 54.1 | 51.1 | 2.9 | +2.41 | 3.3 |  |  | no edge shown yet |
| pin_rlm | total | 132-111 | 54.3 | 49.3 | 5.0 | +9.97 | 4.1 |  |  | no edge shown yet |
| follow_move | moneyline | 511-441 | 53.7 | 51.7 | 2.0 | -76.17 | -8.0 |  |  | no edge shown yet |
| follow_move | spread | 423-436 | 49.2 | 49.9 | -0.6 | -50.76 | -5.9 |  |  | DROP: below break-even |
| follow_move | total | 518-526 | 49.6 | 49.8 | -0.2 | -52.76 | -5.1 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 79-194 | 28.9 | 30.4 | -1.5 | -37.14 | -13.6 |  |  | DROP: below break-even |
| rlm_ratio | spread | 64-62 | 50.8 | 50.4 | 0.4 | -4.0 | -3.2 |  |  | no edge shown yet |
| rlm_ratio | total | 209-185 | 53.0 | 49.4 | 3.6 | +6.6 | 1.7 |  |  | no edge shown yet |
| money_level | moneyline | 725-313 | 69.8 | 67.2 | 2.6 | -53.05 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 525-519 | 50.3 | 49.0 | 1.3 | -46.6 | -4.5 |  |  | no edge shown yet |
| money_level | total | 604-566 | 51.6 | 50.4 | 1.3 | -19.53 | -1.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 369-584 | 38.7 | 42.7 | -4.0 | -133.34 | -14.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 526-507 | 50.9 | 49.4 | 1.5 | -32.98 | -3.2 |  |  | no edge shown yet |
| sharp_gap | total | 564-570 | 49.7 | 49.8 | -0.1 | -55.82 | -4.9 |  |  | DROP: below break-even |
| money_moving | moneyline | 385-564 | 40.6 | 43.6 | -3.0 | -111.57 | -11.8 |  |  | DROP: below break-even |
| money_moving | spread | 523-510 | 50.6 | 49.4 | 1.3 | -38.85 | -3.8 |  |  | no edge shown yet |
| money_moving | total | 565-578 | 49.4 | 49.9 | -0.4 | -63.13 | -5.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 33-77 | 30.0 | 35.6 | -5.6 | +21.86 | 19.9 |  |  | DROP: below break-even |
| pin_value | spread | 280-259 | 51.9 | 49.6 | 2.4 | -15.56 | -2.9 |  |  | no edge shown yet |
| pin_value | total | 313-282 | 52.6 | 50.1 | 2.5 | -0.43 | -0.1 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.5 | 46.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 267-371 | 41.8 | 49.8 | -7.9 | -94.29 | -14.8 |  |  | DROP: below break-even |
| consensus_gap | spread | 137-118 | 53.7 | 49.0 | 4.7 | -0.83 | -0.3 |  |  | no edge shown yet |
| consensus_gap | total | 167-147 | 53.2 | 50.4 | 2.8 | +1.63 | 0.5 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 258-165 | 61.0 | 61.7 | -0.7 | -28.94 | -6.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 242-166 | 59.3 | 61.3 | -1.9 | -33.78 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 349-544 | 39.1 | 42.7 | -3.6 | -106.97 | -12.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 91-100 | 47.6 | 54.2 | -6.5 | -29.56 | -15.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-54 | 18.2 | 30.5 | -12.3 | -20.16 | -30.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 120-266 | 31.1 | 29.3 | 1.8 | -35.55 | -9.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 199-109 | 64.6 | 68.1 | -3.5 | -18.87 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 93-201 | 31.6 | 44.0 | -12.4 | -37.71 | -12.8 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -12.4 pts from its base (44.0%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+money_level | moneyline | 356-145 | 71.1 | 68.0 | 3.0 | -33.93 | -6.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 191-254 | 42.9 | 44.8 | -1.9 | -54.76 | -12.3 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 92-256 | 26.4 | 30.0 | -3.6 | -60.51 | -17.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 90-255 | 26.1 | 30.0 | -3.9 | -61.7 | -17.9 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 91-209 | 30.3 | 43.1 | -12.8 | -43.45 | -14.5 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -12.8 pts from its base (43.1%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  DROP: below break-even |
| follow_move+sharp_gap | moneyline | 183-255 | 41.8 | 44.1 | -2.3 | -56.79 | -13.0 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 60-166 | 26.5 | 29.1 | -2.6 | -31.27 | -13.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 61-167 | 26.8 | 29.1 | -2.4 | -32.67 | -14.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 59-51 | 53.6 | 53.5 | 0.1 | +19.53 | 17.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 15-36 | 29.4 | 31.1 | -1.7 | +8.63 | 16.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 8-41 | 16.3 | 30.3 | -14.0 | -12.16 | -24.8 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 170-165 | 50.7 | 48.4 | 2.3 | +3.56 | 1.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 49-104 | 32.0 | 30.5 | 1.5 | -12.19 | -8.0 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 79-194 | 28.9 | 30.4 | -1.5 | -37.14 | -13.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 90-129 | 41.1 | 41.7 | -0.6 | +3.36 | 1.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 66-144 | 31.4 | 30.2 | 1.2 | +4.44 | 2.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 77-186 | 29.3 | 30.5 | -1.2 | -32.26 | -12.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 52-102 | 33.8 | 30.2 | 3.6 | +9.91 | 6.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 60-94 | 39.0 | 29.7 | 9.3 | +16.35 | 10.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 43-81 | 34.7 | 31.0 | 3.7 | +3.54 | 2.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 88-135 | 39.5 | 41.1 | -1.6 | -3.21 | -1.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 34-86 | 28.3 | 29.3 | -0.9 | -13.66 | -11.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 49-104 | 32.0 | 30.5 | 1.5 | -12.19 | -8.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 67-151 | 30.7 | 30.1 | 0.6 | -1.16 | -0.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 56-158 | 26.2 | 28.9 | -2.8 | -29.51 | -13.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 79-194 | 28.9 | 30.4 | -1.5 | -37.14 | -13.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 19-95 | 16.7 | 30.0 | -13.4 | -24.45 | -21.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 20-55 | 26.7 | 33.7 | -7.0 | +6.85 | 9.1 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 32-76 | 29.6 | 31.3 | -1.7 | -20.17 | -18.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 38-94 | 28.8 | 30.5 | -1.7 | -21.95 | -16.6 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 5-23 | 17.9 | 28.5 | -10.7 | -3.9 | -13.9 |  |  | keep collecting (28/30) |
| money_moving+pin_value | moneyline | 15-43 | 25.9 | 33.0 | -7.1 | +12.17 | 21.0 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-15 | 44.4 | 41.3 | 3.2 | +6.88 | 25.5 |  |  | keep collecting (27/30) |
| pin_rlm+pin_value | moneyline | 6-13 | 31.6 | 28.5 | 3.0 | +10.45 | 55.0 |  |  | keep collecting (19/30) |
| pin_value+sharp_gap | moneyline | 15-47 | 24.2 | 34.1 | -9.9 | +8.17 | 13.2 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 52-125 | 29.4 | 31.9 | -2.6 | -46.62 | -26.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 27-35 | 43.5 | 34.8 | 8.8 | +10.22 | 16.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 44-110 | 28.6 | 31.1 | -2.5 | -39.71 | -25.8 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 122-76 | 61.6 | 65.4 | -3.8 | -11.09 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 16-20 | 44.4 | 35.7 | 8.7 | +0.29 | 0.8 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 19-27 | 41.3 | 37.9 | 3.4 | -3.25 | -7.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 36-99 | 26.7 | 29.8 | -3.1 | -40.61 | -30.1 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-10 | 52.4 | 61.2 | -8.9 | -3.68 | -17.5 |  |  | keep collecting (21/30) |
| follow_move+pin_value | moneyline | 6-10 | 37.5 | 42.0 | -4.5 | +5.52 | 34.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 3-7 | 30.0 | 28.5 | 1.5 | +6.5 | 65.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 2-3 | 40.0 | 28.5 | 11.5 | -0.1 | -2.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 49-35 | 58.3 | 48.4 | 9.9 | +6.83 | 8.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 66-64 | 50.8 | 48.6 | 2.2 | -7.64 | -5.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 41-45 | 47.7 | 49.4 | -1.7 | -9.9 | -11.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 7-6 | 53.8 | 50.8 | 3.0 | -0.02 | -0.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | spread | 95-80 | 54.3 | 49.0 | 5.3 | +1.12 | 0.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.8 | 10.7 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 65-64 | 50.4 | 48.8 | 1.6 | -8.54 | -6.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 241-236 | 50.5 | 49.4 | 1.2 | -17.91 | -3.8 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 219-235 | 48.2 | 50.3 | -2.0 | -35.24 | -7.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 30-26 | 53.6 | 50.6 | 3.0 | +1.45 | 2.6 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 94-77 | 55.0 | 49.2 | 5.8 | +4.87 | 2.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 64-62 | 50.8 | 50.4 | 0.4 | -4.0 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 242-235 | 50.7 | 49.4 | 1.3 | -15.77 | -3.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 187-194 | 49.1 | 49.9 | -0.8 | -24.99 | -6.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 38-34 | 52.8 | 51.1 | 1.7 | +0.58 | 0.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 132-138 | 48.9 | 49.1 | -0.2 | -24.08 | -8.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 62-61 | 50.4 | 50.3 | 0.1 | -4.93 | -4.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 518-502 | 50.8 | 49.4 | 1.4 | -35.35 | -3.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 40-34 | 54.1 | 51.1 | 2.9 | +2.41 | 3.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 129-125 | 50.8 | 50.0 | 0.8 | -11.99 | -4.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 37-34 | 52.1 | 50.5 | 1.6 | -0.37 | -0.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 190-194 | 49.5 | 49.9 | -0.4 | -22.26 | -5.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 14-14 | 50.0 | 51.5 | -1.5 | -1.69 | -6.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_ratio | spread | 30-26 | 53.6 | 50.6 | 3.0 | +1.45 | 2.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 40-34 | 54.1 | 51.1 | 2.9 | +2.41 | 3.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 12-9 | 57.1 | 49.8 | 7.3 | +1.37 | 6.5 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 132-138 | 48.9 | 49.1 | -0.2 | -24.14 | -8.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 64-62 | 50.8 | 50.4 | 0.4 | -4.0 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 226-225 | 50.1 | 49.0 | 1.1 | -20.62 | -4.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 34-37 | 47.9 | 50.0 | -2.1 | -6.43 | -9.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 404-388 | 51.0 | 48.9 | 2.1 | -24.75 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 79-70 | 53.0 | 48.3 | 4.8 | -2.46 | -1.6 |  |  | no edge shown yet |
| money_level+money_moving | spread | 403-389 | 50.9 | 48.9 | 2.0 | -26.66 | -3.4 |  |  | no edge shown yet |
| money_level+pin_move | spread | 169-181 | 48.3 | 49.6 | -1.3 | -28.84 | -8.2 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 142-142 | 50.0 | 48.7 | 1.3 | -19.73 | -6.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 19-18 | 51.4 | 51.0 | 0.3 | -1.72 | -4.6 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 57-73 | 43.8 | 50.7 | -6.9 | -21.35 | -16.4 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 55-55 | 50.0 | 49.9 | 0.1 | -5.49 | -5.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 97-108 | 47.3 | 50.6 | -3.2 | -20.4 | -10.0 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 45-35 | 56.2 | 51.0 | 5.3 | +4.36 | 5.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 96-106 | 47.5 | 50.5 | -3.0 | -19.38 | -9.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 95-89 | 51.6 | 51.5 | 0.1 | -0.74 | -0.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-10 | 68.8 | 51.3 | 17.5 | +10.02 | 31.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 39-26 | 60.0 | 51.4 | 8.6 | +9.67 | 14.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 19-18 | 51.4 | 50.3 | 1.1 | -0.89 | -2.4 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 51-65 | 44.0 | 51.4 | -7.5 | -18.52 | -16.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 23-34 | 40.4 | 50.2 | -9.8 | -13.47 | -23.6 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.5 | 46.5 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.9 | -9.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 25-31 | 44.6 | 51.9 | -7.2 | -7.82 | -14.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 38-26 | 59.4 | 51.4 | 8.0 | +8.72 | 13.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 55-52 | 51.4 | 51.9 | -0.5 | -0.8 | -0.7 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-4 | 75.0 | 51.7 | 23.3 | +7.04 | 44.0 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_quiet | spread | 6-4 | 60.0 | 52.1 | 7.9 | +1.18 | 11.8 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | spread | 11-10 | 52.4 | 50.8 | 1.6 | -0.34 | -1.6 |  |  | keep collecting (21/30) |
| follow_move+money_delta | total | 147-139 | 51.4 | 49.4 | 2.0 | -4.23 | -1.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 338-327 | 50.8 | 50.2 | 0.6 | -20.33 | -3.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 332-319 | 51.0 | 50.2 | 0.8 | -17.61 | -2.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 548-555 | 49.7 | 49.8 | -0.2 | -55.52 | -5.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 90-78 | 53.6 | 50.7 | 2.9 | +1.7 | 1.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 49-33 | 59.8 | 50.3 | 9.5 | +10.63 | 13.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 97-85 | 53.3 | 50.4 | 2.9 | +1.3 | 0.7 |  |  | no edge shown yet |
| follow_move+money_moving | total | 347-361 | 49.0 | 49.8 | -0.8 | -44.36 | -6.3 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 355-361 | 49.6 | 49.8 | -0.2 | -37.06 | -5.2 |  |  | DROP: below break-even |
| money_level+pin_move | total | 187-167 | 52.8 | 50.1 | 2.7 | +2.81 | 0.8 |  |  | no edge shown yet |
| money_level+pin_value | total | 157-133 | 54.1 | 50.5 | 3.6 | +7.31 | 2.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 140-129 | 52.0 | 50.0 | 2.1 | -2.74 | -1.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 194-228 | 46.0 | 49.4 | -3.4 | -49.34 | -11.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 231-229 | 50.2 | 49.7 | 0.5 | -18.19 | -4.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 125-142 | 46.8 | 49.3 | -2.5 | -27.2 | -10.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 183-169 | 52.0 | 49.4 | 2.6 | -1.3 | -0.4 |  |  | no edge shown yet |
| follow_move+money_level | total | 259-249 | 51.0 | 50.2 | 0.8 | -13.8 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 122-112 | 52.1 | 50.0 | 2.2 | -2.01 | -0.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 134-128 | 51.1 | 50.0 | 1.1 | -7.29 | -2.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 135-130 | 50.9 | 50.0 | 0.9 | -8.34 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 80-71 | 53.0 | 50.3 | 2.7 | +0.24 | 0.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 82-71 | 53.6 | 50.3 | 3.3 | +2.02 | 1.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 67-47 | 58.8 | 50.4 | 8.4 | +12.59 | 11.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 26-16 | 61.9 | 49.9 | 12.0 | +7.06 | 16.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 20-15 | 57.1 | 49.6 | 7.6 | +3.04 | 8.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 57-70 | 44.9 | 49.2 | -4.3 | -17.55 | -13.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 183-166 | 52.4 | 49.4 | 3.0 | +1.7 | 0.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 119-138 | 46.3 | 49.3 | -3.0 | -28.65 | -11.1 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 78-71 | 52.3 | 49.6 | 2.8 | +0.23 | 0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 103-96 | 51.8 | 49.3 | 2.4 | -1.62 | -0.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 232-231 | 50.1 | 49.7 | 0.4 | -19.23 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 262-268 | 49.4 | 49.8 | -0.3 | -28.58 | -5.4 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 43-51 | 45.7 | 49.4 | -3.6 | -11.69 | -12.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 15-11 | 57.7 | 49.9 | 7.8 | +2.42 | 9.3 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | total | 26-13 | 66.7 | 49.9 | 16.7 | +10.21 | 26.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 115-99 | 53.7 | 49.4 | 4.4 | +6.65 | 3.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 209-185 | 53.0 | 49.4 | 3.6 | +6.6 | 1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 48-36 | 57.1 | 49.4 | 7.8 | +8.09 | 9.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 79-61 | 56.4 | 49.6 | 6.8 | +11.12 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 129-107 | 54.7 | 49.3 | 5.3 | +11.23 | 4.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 203-180 | 53.0 | 49.4 | 3.6 | +6.11 | 1.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 132-111 | 54.3 | 49.3 | 5.0 | +9.97 | 4.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 123-101 | 54.9 | 49.4 | 5.5 | +11.81 | 5.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 46-37 | 55.4 | 49.4 | 6.0 | +4.74 | 5.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 115-99 | 53.7 | 49.4 | 4.4 | +6.65 | 3.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 132-111 | 54.3 | 49.3 | 5.0 | +9.97 | 4.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 47-39 | 54.7 | 49.5 | 5.1 | +3.58 | 4.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 209-185 | 53.0 | 49.4 | 3.6 | +6.6 | 1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 74-58 | 56.1 | 49.3 | 6.8 | +10.0 | 7.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 117-90 | 56.5 | 49.4 | 7.2 | +17.31 | 8.4 |  |  | no edge shown yet |
| money_delta+pin_value | total | 56-41 | 57.7 | 49.5 | 8.2 | +9.66 | 10.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 92-112 | 45.1 | 49.4 | -4.3 | -27.39 | -13.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 54-61 | 47.0 | 49.3 | -2.3 | -11.49 | -10.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 101-114 | 47.0 | 49.3 | -2.3 | -21.11 | -9.8 |  |  | DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.1 | 50.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 236-353 | 40.1 | -1.8 | -9.3 |  |
| rlm_quiet | close | 3k+ bets | 114-145 | 44.0 | 1.9 | -5.7 |  |
| rlm_quiet | close | <1k bets | 59-85 | 41.0 | -1.1 | -11.2 |  |
| rlm_quiet | close | pin $1-2k | 123-181 | 40.5 | -3.1 | -10.1 |  |
| rlm_quiet | close | pin $2k+ | 124-154 | 44.6 | 6.3 | 1.7 |  |
| rlm_quiet | close | pin limit <$1k | 69-73 | 48.6 | -0.6 | -6.6 |  |
| pin_move | close | 1-3k bets | 542-531 | 50.5 | 1.2 | -0.8 |  |
| pin_move | close | 3k+ bets | 227-245 | 48.1 | -1.9 | -7.9 |  |
| pin_move | close | <1k bets | 130-120 | 52.0 | 1.9 | 2.4 |  |
| pin_move | close | pin $1-2k | 415-410 | 50.3 | 0.6 | -0.3 |  |
| pin_move | close | pin $2k+ | 334-349 | 48.9 | -0.5 | -6.1 |  |
| pin_move | close | pin limit <$1k | 150-140 | 51.7 | 2.1 | 0.4 |  |
| money_delta | close | 1-3k bets | 304-401 | 43.1 | -1.0 | -8.7 |  |
| money_delta | close | 3k+ bets | 136-172 | 44.2 | 0.5 | -3.6 |  |
| money_delta | close | <1k bets | 61-104 | 37.0 | -5.6 | -20.8 |  |
| money_delta | close | pin $1-2k | 185-203 | 47.7 | 2.1 | -0.1 |  |
| money_delta | close | pin $2k+ | 132-187 | 41.4 | 0.5 | -11.9 |  |
| money_delta | close | pin limit <$1k | 74-83 | 47.1 | -1.9 | -6.9 |  |
| pin_rlm | close | 1-3k bets | 141-177 | 44.3 | 2.7 | 3.7 |  |
| pin_rlm | close | 3k+ bets | 61-80 | 43.3 | 1.2 | -7.8 |  |
| pin_rlm | close | <1k bets | 37-39 | 48.7 | 7.1 | 13.8 |  |
| pin_rlm | close | pin $1-2k | 110-124 | 47.0 | 3.5 | 8.2 |  |
| pin_rlm | close | pin $2k+ | 70-122 | 36.5 | 0.8 | -10.9 |  |
| pin_rlm | close | pin limit <$1k | 59-50 | 54.1 | 5.5 | 11.9 |  |
| follow_move | close | 1-3k bets | 876-858 | 50.5 | 0.2 | -6.4 |  |
| follow_move | close | 3k+ bets | 349-332 | 51.2 | 0.8 | -4.7 |  |
| follow_move | close | <1k bets | 227-210 | 51.9 | 0.8 | -7.7 |  |
| follow_move | close | pin $1-2k | 458-502 | 47.7 | -2.4 | -9.2 |  |
| follow_move | close | pin $2k+ | 407-371 | 52.3 | 1.8 | -3.2 |  |
| follow_move | close | pin limit <$1k | 183-176 | 51.0 | 1.2 | -2.8 |  |
| rlm_ratio | close | 1-3k bets | 210-288 | 42.2 | -0.8 | -8.4 |  |
| rlm_ratio | close | 3k+ bets | 89-96 | 48.1 | 4.8 | 1.9 |  |
| rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.5 | 3.2 |  |
| rlm_ratio | close | pin $1-2k | 134-143 | 48.4 | 3.5 | 4.1 |  |
| rlm_ratio | close | pin $2k+ | 68-108 | 38.6 | 1.5 | -13.8 |  |
| rlm_ratio | close | pin limit <$1k | 70-63 | 52.6 | 3.7 | 1.4 |  |
| money_level | close | 1-3k bets | 1138-824 | 58.0 | 2.7 | -2.0 |  |
| money_level | close | 3k+ bets | 431-370 | 53.8 | -1.1 | -6.4 |  |
| money_level | close | <1k bets | 285-200 | 58.8 | 2.9 | -5.1 |  |
| money_level | close | pin $1-2k | 555-499 | 52.7 | -1.2 | -6.8 |  |
| money_level | close | pin $2k+ | 509-397 | 56.2 | -0.9 | -6.8 |  |
| money_level | close | pin limit <$1k | 213-193 | 52.5 | 2.0 | -0.5 |  |
| sharp_gap | close | 1-3k bets | 864-1014 | 46.0 | -1.5 | -8.7 |  |
| sharp_gap | close | 3k+ bets | 370-407 | 47.6 | 0.2 | -2.7 |  |
| sharp_gap | close | <1k bets | 225-236 | 48.8 | 1.1 | -7.4 |  |
| sharp_gap | close | pin $1-2k | 481-534 | 47.4 | -0.8 | -5.0 |  |
| sharp_gap | close | pin $2k+ | 404-467 | 46.4 | -0.1 | -5.7 |  |
| sharp_gap | close | pin limit <$1k | 188-202 | 48.2 | -1.2 | -5.4 |  |
| money_moving | close | 1-3k bets | 878-1007 | 46.6 | -1.2 | -8.2 |  |
| money_moving | close | 3k+ bets | 373-406 | 47.9 | 0.0 | -3.2 |  |
| money_moving | close | <1k bets | 222-235 | 48.6 | 1.1 | -6.7 |  |
| money_moving | close | pin $1-2k | 481-536 | 47.3 | -1.1 | -5.3 |  |
| money_moving | close | pin $2k+ | 410-461 | 47.1 | 0.5 | -4.8 |  |
| money_moving | close | pin limit <$1k | 188-208 | 47.5 | -2.0 | -6.9 |  |
| pin_value | close | 1-3k bets | 396-371 | 51.6 | 3.0 | 4.1 |  |
| pin_value | close | 3k+ bets | 132-161 | 45.1 | -3.9 | -12.9 |  |
| pin_value | close | <1k bets | 96-85 | 53.0 | 5.0 | 5.7 |  |
| pin_value | close | pin $1-2k | 288-309 | 48.2 | -0.5 | -3.5 |  |
| pin_value | close | pin $2k+ | 183-196 | 48.3 | 0.9 | -1.0 |  |
| pin_value | close | pin limit <$1k | 155-113 | 57.8 | 7.8 | 11.4 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.5 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.5 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 349-370 | 48.5 | -1.3 | -5.8 |  |
| consensus_gap | close | 3k+ bets | 139-158 | 46.8 | -4.5 | -4.7 |  |
| consensus_gap | close | <1k bets | 82-106 | 43.6 | -3.7 | -19.4 |  |
| consensus_gap | close | pin $1-2k | 174-174 | 50.0 | -0.5 | 1.0 |  |
| consensus_gap | close | pin $2k+ | 176-166 | 51.5 | -1.5 | -1.6 |  |
| consensus_gap | close | pin limit <$1k | 68-59 | 53.5 | 3.4 | 3.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 132-110 | 54.5 | 3.2 | 1.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 231-141 | 62.1 | 3.2 | 3.4 |  |
| consensus_gap+money_moving | close | 1-3k bets | 147-197 | 42.7 | -4.0 | -6.8 |  |
| consensus_gap+pin_move | close | 1-3k bets | 93-71 | 56.7 | 5.9 | 15.9 |  |
| consensus_gap+pin_value | close | 1-3k bets | 134-136 | 49.6 | 2.6 | 3.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 145-202 | 41.8 | -4.4 | -8.1 |  |
| follow_move+money_level | close | 1-3k bets | 531-386 | 57.9 | 2.3 | -3.6 |  |
| follow_move+money_moving | close | 1-3k bets | 481-540 | 47.1 | -1.2 | -8.5 |  |
| follow_move+pin_move | close | 1-3k bets | 383-402 | 48.8 | -0.5 | -5.8 |  |
| follow_move+pin_value | close | 1-3k bets | 134-117 | 53.4 | 4.1 | 4.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 482-541 | 47.1 | -1.1 | -8.0 |  |
| money_level+money_moving | close | 1-3k bets | 618-538 | 53.5 | 1.2 | -3.1 |  |
| money_level+pin_move | close | 1-3k bets | 305-251 | 54.9 | 2.1 | -0.1 |  |
| money_level+pin_value | close | 1-3k bets | 200-163 | 55.1 | 5.2 | 2.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 599-532 | 53.0 | 1.0 | -3.4 |  |
| money_moving+pin_move | close | 1-3k bets | 314-327 | 49.0 | 0.8 | -1.8 |  |
| money_moving+pin_value | close | 1-3k bets | 175-185 | 48.6 | 0.7 | -1.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 836-972 | 46.2 | -1.3 | -7.9 |  |
| pin_move+pin_value | close | 1-3k bets | 173-155 | 52.7 | 3.0 | 2.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 318-333 | 48.8 | 0.8 | -1.9 |  |
| pin_value+sharp_gap | close | 1-3k bets | 176-191 | 48.0 | 0.1 | -2.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 236-353 | 40.1 | -1.8 | -9.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 121-216 | 35.9 | -5.1 | -15.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 38-73 | 34.2 | -4.3 | -10.5 |  |
| follow_move+money_delta | close | 1-3k bets | 155-208 | 42.7 | -2.1 | -13.8 |  |
| money_delta+money_level | close | 1-3k bets | 103-99 | 51.0 | 3.5 | 4.2 |  |
| money_delta+money_moving | close | 1-3k bets | 223-323 | 40.8 | -1.7 | -10.6 |  |
| money_delta+pin_value | close | 1-3k bets | 64-58 | 52.5 | 5.1 | 8.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 222-320 | 41.0 | -1.6 | -10.3 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 112-135 | 45.3 | -0.1 | -5.6 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 25-33 | 43.1 | 3.9 | 18.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 54-45 | 54.5 | 7.5 | 5.8 |  |
| pin_move+pin_rlm | close | 1-3k bets | 131-147 | 47.1 | 3.9 | 4.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 41-36 | 53.2 | 6.4 | 20.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 141-177 | 44.3 | 2.7 | 3.7 |  |
| money_delta+pin_rlm | close | 1-3k bets | 78-103 | 43.1 | 1.6 | -2.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 136-169 | 44.6 | 2.8 | 4.9 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 31-40 | 43.7 | 3.0 | 7.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 210-288 | 42.2 | -0.8 | -8.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 110-156 | 41.4 | -1.6 | -14.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 87-83 | 51.2 | 3.2 | -1.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 203-277 | 42.3 | -0.8 | -7.8 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 115-129 | 47.1 | 3.2 | -0.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 38-32 | 54.3 | 6.3 | 4.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 210-288 | 42.2 | -0.8 | -8.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-45 | 32.8 | -4.2 | -10.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 108-142 | 43.2 | 0.7 | -7.8 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 115-212 | 35.2 | -5.7 | -16.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 113-155 | 42.2 | -1.1 | -8.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 51-97 | 34.5 | -4.9 | -18.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 108-142 | 43.2 | 0.7 | -7.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 97-186 | 34.3 | -5.3 | -16.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 68-125 | 35.2 | -6.4 | -24.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 31-36 | 46.3 | -0.6 | 4.2 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.9 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 54-50 | 51.9 | -0.7 | -4.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 59-88 | 40.1 | -7.5 | -2.2 |  |
| consensus_gap+pin_move | close | 3k+ bets | 44-41 | 51.8 | -0.6 | -1.9 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-13 | 38.1 | -4.3 | -9.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 50-57 | 46.7 | -0.8 | -6.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 8-12 | 40.0 | -1.8 | -4.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 59-89 | 39.9 | -7.4 | -1.0 |  |
| follow_move+money_moving | close | 3k+ bets | 186-200 | 48.2 | -0.1 | -6.1 |  |
| follow_move+pin_move | close | 3k+ bets | 179-182 | 49.6 | -0.4 | -4.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 56-60 | 48.3 | 5.3 | 3.9 |  |
| follow_move+pin_value | close | 3k+ bets | 56-59 | 48.7 | -1.1 | -8.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 89-96 | 48.1 | 4.8 | 1.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 185-199 | 48.2 | 0.4 | -4.8 |  |
| money_moving+pin_move | close | 3k+ bets | 123-152 | 44.7 | -3.5 | -12.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 60-77 | 43.8 | 1.8 | -6.6 |  |
| money_moving+pin_value | close | 3k+ bets | 69-89 | 43.7 | -4.7 | -13.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 86-93 | 48.0 | 4.8 | 1.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 361-394 | 47.8 | 0.3 | -2.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 58-69 | 45.7 | 2.1 | -3.0 |  |
| pin_move+pin_value | close | 3k+ bets | 63-75 | 45.7 | -3.8 | -13.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 58-60 | 49.2 | 4.7 | 4.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 121-153 | 44.2 | -3.7 | -12.3 |  |
| pin_rlm+pin_value | close | 3k+ bets | 15-23 | 39.5 | -8.2 | -25.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 56-60 | 48.3 | 5.3 | 3.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 61-80 | 43.3 | 1.2 | -7.8 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 16-16 | 50.0 | -0.0 | -5.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 69-90 | 43.4 | -5.1 | -14.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 89-96 | 48.1 | 4.8 | 1.9 |  |
| follow_move+money_delta | close | 3k+ bets | 69-85 | 44.8 | 0.6 | -7.9 |  |
| money_level+money_moving | close | 3k+ bets | 232-219 | 51.4 | -0.7 | -4.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 226-216 | 51.1 | -0.7 | -4.5 |  |
| follow_move+money_level | close | 3k+ bets | 182-145 | 55.7 | -0.4 | -6.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 27-21 | 56.2 | 8.4 | 14.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 86-80 | 51.8 | -6.6 | -13.1 |  |
| money_level+pin_move | close | 3k+ bets | 104-109 | 48.8 | -5.7 | -12.8 |  |
| money_level+pin_value | close | 3k+ bets | 68-83 | 45.0 | -5.4 | -16.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 15-21 | 41.7 | -0.0 | -8.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 114-145 | 44.0 | 1.9 | -5.7 |  |
| money_delta+money_moving | close | 3k+ bets | 105-132 | 44.3 | 1.7 | -0.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 51-65 | 44.0 | 3.2 | -3.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 66-83 | 44.3 | 2.4 | -5.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 63-82 | 43.4 | 1.5 | -7.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-31 | 36.7 | -3.4 | 9.8 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 33-50 | 39.8 | -1.7 | -16.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 103-129 | 44.4 | 1.9 | 0.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 65-77 | 45.8 | 2.6 | -2.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 30-41 | 42.3 | 1.8 | -6.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 17-24 | 41.5 | -7.7 | -21.1 |  |
| money_delta+money_level | close | 3k+ bets | 42-38 | 52.5 | 6.0 | 6.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 17-16 | 51.5 | 5.7 | 9.8 |  |
| money_delta+pin_value | close | 3k+ bets | 30-31 | 49.2 | 2.0 | -7.1 |  |
| money_delta+pin_move | close | 3k+ bets | 56-71 | 44.1 | -1.4 | -11.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 38-44 | 46.3 | 3.9 | -4.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 49-45 | 52.1 | 9.3 | 9.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.5 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 149-120 | 55.4 | 2.8 | -5.2 |  |
| money_level+sharp_gap | close | <1k bets | 153-121 | 55.8 | 3.0 | -5.2 |  |
| money_moving+sharp_gap | close | <1k bets | 218-231 | 48.6 | 1.0 | -6.9 |  |
| consensus_gap+money_level | close | <1k bets | 51-36 | 58.6 | 0.3 | -12.0 |  |
| consensus_gap+money_moving | close | <1k bets | 33-51 | 39.3 | -5.8 | -22.2 |  |
| consensus_gap+pin_move | close | <1k bets | 12-17 | 41.4 | -9.4 | -14.5 |  |
| consensus_gap+pin_value | close | <1k bets | 27-27 | 50.0 | 5.0 | 11.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 34-53 | 39.1 | -5.9 | -23.3 |  |
| money_level+pin_move | close | <1k bets | 69-61 | 53.1 | -0.2 | -4.9 |  |
| money_level+pin_value | close | <1k bets | 42-38 | 52.5 | 2.7 | -1.7 |  |
| money_moving+pin_move | close | <1k bets | 71-70 | 50.4 | 2.9 | 5.9 |  |
| money_moving+pin_value | close | <1k bets | 37-34 | 52.1 | 5.3 | 11.9 |  |
| pin_move+pin_value | close | <1k bets | 45-38 | 54.2 | 5.2 | 6.8 |  |
| pin_move+sharp_gap | close | <1k bets | 71-71 | 50.0 | 2.2 | 2.9 |  |
| pin_value+sharp_gap | close | <1k bets | 37-33 | 52.9 | 5.8 | 13.5 |  |
| follow_move+money_delta | close | <1k bets | 32-44 | 42.1 | -1.4 | -13.2 |  |
| follow_move+money_moving | close | <1k bets | 112-108 | 50.9 | 2.7 | -1.7 |  |
| follow_move+pin_move | close | <1k bets | 89-81 | 52.4 | 2.1 | 3.0 |  |
| follow_move+sharp_gap | close | <1k bets | 113-108 | 51.1 | 2.5 | -3.0 |  |
| money_delta+money_moving | close | <1k bets | 44-78 | 36.1 | -4.1 | -19.4 |  |
| money_delta+pin_move | close | <1k bets | 18-31 | 36.7 | -7.4 | -23.6 |  |
| money_delta+sharp_gap | close | <1k bets | 44-78 | 36.1 | -4.1 | -19.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 59-85 | 41.0 | -1.1 | -11.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 53-57 | 48.2 | 5.5 | 3.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-25 | 40.5 | 0.1 | -11.6 |  |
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
| consensus_gap+follow_move | close | <1k bets | 21-22 | 48.8 | -3.9 | -21.9 |  |
| follow_move+pin_rlm | close | <1k bets | 30-27 | 52.6 | 9.5 | 19.0 |  |
| follow_move+pin_value | close | <1k bets | 32-22 | 59.3 | 10.3 | 12.5 |  |
| pin_move+pin_rlm | close | <1k bets | 35-31 | 53.0 | 9.5 | 21.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 29-26 | 52.7 | 7.6 | 23.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 8.1 | 18.3 |  |
| pin_rlm+pin_value | close | <1k bets | 10-5 | 66.7 | 22.0 | 49.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 19-13 | 59.4 | 18.4 | 44.4 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 30-27 | 52.6 | 9.5 | 19.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 9-8 | 52.9 | 3.7 | 1.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 7-3 | 70.0 | 21.4 | 33.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 3-7 | 30.0 | -6.7 | -42.5 |  |
| money_delta+money_level | close | <1k bets | 15-24 | 38.5 | -5.7 | -23.1 |  |
| money_level+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 0.4 | -10.3 |  |
| money_level+pin_rlm | close | <1k bets | 12-13 | 48.0 | 2.9 | -6.0 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-7 | 12.5 | -23.4 | -76.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 66-59 | 52.8 | 0.3 | -1.9 |  |
| consensus_gap+money_moving | close | pin $1-2k | 75-91 | 45.2 | -3.2 | -1.8 |  |
| consensus_gap+pin_move | close | pin $1-2k | 66-59 | 52.8 | 1.1 | 9.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 18-20 | 47.4 | 5.2 | 29.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 97-103 | 48.5 | 1.5 | -0.2 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 20-16 | 55.6 | 10.4 | 18.2 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 73-89 | 45.1 | -2.6 | -0.9 |  |
| follow_move+money_moving | close | pin $1-2k | 272-312 | 46.6 | -2.1 | -7.1 |  |
| follow_move+pin_move | close | pin $1-2k | 288-318 | 47.5 | -2.1 | -6.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 94-100 | 48.5 | 3.8 | 7.2 |  |
| follow_move+pin_value | close | pin $1-2k | 101-110 | 47.9 | -1.7 | -9.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 134-143 | 48.4 | 3.5 | 4.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 276-311 | 47.0 | -1.6 | -6.5 |  |
| money_moving+pin_move | close | pin $1-2k | 243-263 | 48.0 | -0.7 | -1.6 |  |
| money_moving+pin_rlm | close | pin $1-2k | 107-117 | 47.8 | 3.9 | 10.3 |  |
| money_moving+pin_value | close | pin $1-2k | 121-151 | 44.5 | -3.6 | -10.9 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 132-136 | 49.3 | 4.1 | 5.9 |  |
| money_moving+sharp_gap | close | pin $1-2k | 465-517 | 47.4 | -0.9 | -4.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 107-111 | 49.1 | 4.5 | 11.6 |  |
| pin_move+pin_value | close | pin $1-2k | 122-143 | 46.0 | -3.8 | -11.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 103-100 | 50.7 | 5.0 | 10.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 245-268 | 47.8 | -0.6 | -2.2 |  |
| pin_rlm+pin_value | close | pin $1-2k | 27-35 | 43.5 | -4.8 | -11.9 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 94-100 | 48.5 | 3.8 | 7.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 110-124 | 47.0 | 3.5 | 8.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 30-30 | 50.0 | 1.0 | -4.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 121-148 | 45.0 | -3.0 | -10.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 134-143 | 48.4 | 3.5 | 4.1 |  |
| follow_move+money_level | close | pin $1-2k | 272-253 | 51.8 | -2.1 | -8.8 |  |
| money_level+rlm_ratio | close | pin $1-2k | 57-49 | 53.8 | 6.1 | 4.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 320-321 | 49.9 | -1.4 | -7.5 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-16 | 38.5 | -3.5 | -10.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 123-181 | 40.5 | -3.1 | -10.1 |  |
| money_level+money_moving | close | pin $1-2k | 323-324 | 49.9 | -1.6 | -7.7 |  |
| consensus_gap+money_level | close | pin $1-2k | 103-85 | 54.8 | -2.1 | -6.0 |  |
| money_level+pin_value | close | pin $1-2k | 138-135 | 50.5 | 0.6 | -5.9 |  |
| money_level+pin_move | close | pin $1-2k | 221-211 | 51.2 | -1.3 | -6.3 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 72-96 | 42.9 | -0.4 | 0.6 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 88-110 | 44.4 | -0.4 | 1.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 45-63 | 41.7 | -1.2 | 3.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 59-81 | 42.1 | -0.3 | 1.5 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 73-97 | 42.9 | -0.4 | -0.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 40-37 | 51.9 | 5.8 | 2.4 |  |
| follow_move+money_delta | close | pin $1-2k | 100-116 | 46.3 | 0.7 | -6.0 |  |
| money_delta+money_moving | close | pin $1-2k | 132-157 | 45.7 | 1.8 | -1.0 |  |
| money_delta+pin_move | close | pin $1-2k | 94-103 | 47.7 | 1.3 | -0.8 |  |
| money_delta+pin_rlm | close | pin $1-2k | 63-75 | 45.7 | 2.7 | 0.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 75-81 | 48.1 | 3.7 | -0.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 132-155 | 46.0 | 2.1 | -0.3 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.5 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 59-55 | 51.8 | 3.9 | 1.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 24-29 | 45.3 | 4.2 | 18.3 |  |
| money_delta+pin_value | close | pin $1-2k | 52-54 | 49.1 | 1.3 | 1.9 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 40-67 | 37.4 | -5.7 | -19.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 24-41 | 36.9 | -11.9 | -28.5 |  |
| consensus_gap+follow_move | close | pin $2k+ | 58-47 | 55.2 | 0.9 | -6.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-33 | 31.2 | -5.5 | -37.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 119-85 | 58.3 | -3.9 | -9.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 66-96 | 40.7 | -6.6 | -7.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 59-54 | 52.2 | 0.6 | -1.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 65-72 | 47.4 | 2.6 | 4.4 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-18 | 21.7 | -13.7 | -52.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 67-100 | 40.1 | -7.5 | -8.1 |  |
| follow_move+money_delta | close | pin $2k+ | 53-83 | 39.0 | -1.3 | -18.4 |  |
| follow_move+money_level | close | pin $2k+ | 220-150 | 59.5 | 0.6 | -4.4 |  |
| follow_move+money_moving | close | pin $2k+ | 191-210 | 47.6 | 0.7 | -8.3 |  |
| follow_move+pin_move | close | pin $2k+ | 260-250 | 51.0 | 1.4 | -3.3 |  |
| follow_move+pin_value | close | pin $2k+ | 62-49 | 55.9 | 7.2 | 14.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 68-108 | 38.6 | 1.5 | -13.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 188-211 | 47.1 | 0.3 | -8.7 |  |
| money_delta+money_level | close | pin $2k+ | 38-34 | 52.8 | 8.8 | 8.3 |  |
| money_delta+money_moving | close | pin $2k+ | 98-147 | 40.0 | 1.2 | -12.3 |  |
| money_delta+pin_move | close | pin $2k+ | 53-89 | 37.3 | -4.4 | -23.9 |  |
| money_delta+pin_value | close | pin $2k+ | 30-33 | 47.6 | 2.4 | -9.4 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 34-58 | 37.0 | 0.1 | -20.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 96-146 | 39.7 | 0.8 | -13.0 |  |
| money_level+money_moving | close | pin $2k+ | 273-248 | 52.4 | -0.2 | -4.8 |  |
| money_level+pin_move | close | pin $2k+ | 170-141 | 54.7 | -1.4 | -5.3 |  |
| money_level+pin_value | close | pin $2k+ | 90-92 | 49.5 | -0.4 | -8.5 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-23 | 45.2 | -0.1 | -7.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 269-251 | 51.7 | -0.8 | -5.5 |  |
| money_moving+pin_move | close | pin $2k+ | 169-193 | 46.7 | -0.0 | -7.7 |  |
| money_moving+pin_value | close | pin $2k+ | 94-106 | 47.0 | 0.4 | -0.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 68-106 | 39.1 | 2.0 | -12.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 399-456 | 46.7 | 0.2 | -5.1 |  |
| pin_move+pin_value | close | pin $2k+ | 88-77 | 53.3 | 4.5 | 2.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 53-74 | 41.7 | 3.5 | -6.2 |  |
| pin_move+sharp_gap | close | pin $2k+ | 168-196 | 46.2 | -0.6 | -8.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-9 | 52.6 | 6.7 | 2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 94-110 | 46.1 | -0.7 | -2.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 68-108 | 38.6 | 1.5 | -13.8 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 11-29 | 27.5 | -7.1 | -19.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-20 | 33.3 | -1.1 | -29.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 53-87 | 37.9 | 1.8 | -13.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 124-154 | 44.6 | 6.3 | 1.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 70-120 | 36.8 | 1.2 | -10.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 59-89 | 39.9 | 3.9 | -10.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 59-86 | 40.7 | 3.3 | -7.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 85-106 | 44.5 | 4.7 | -1.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 35-66 | 34.7 | 1.5 | -18.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 53-87 | 37.9 | 1.8 | -13.9 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 70-122 | 36.5 | 0.8 | -10.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 43-75 | 36.4 | 3.2 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 58-90 | 39.2 | 3.1 | -12.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 37-71 | 34.3 | -1.5 | -20.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 18-18 | 50.0 | 6.5 | 4.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-19 | 42.4 | 0.7 | 11.2 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 34-54 | 38.6 | 1.2 | -18.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-12 | 52.0 | 8.5 | 39.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 43-55 | 43.9 | -5.1 | -15.8 |  |
| money_level+money_moving | close | pin limit <$1k | 115-119 | 49.1 | -0.8 | -6.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 110-113 | 49.3 | -0.5 | -5.6 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 176-190 | 48.1 | -1.3 | -5.5 |  |
| consensus_gap+money_level | close | pin limit <$1k | 38-32 | 54.3 | 3.4 | 0.8 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 24-16 | 60.0 | 10.9 | 24.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 50-45 | 52.6 | 2.9 | 3.9 |  |
| follow_move+money_moving | close | pin limit <$1k | 113-123 | 47.9 | -1.5 | -8.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 117-122 | 49.0 | -0.4 | -6.1 |  |
| money_level+pin_move | close | pin limit <$1k | 87-72 | 54.7 | 4.7 | 4.4 |  |
| money_level+pin_value | close | pin limit <$1k | 82-58 | 58.6 | 8.1 | 10.9 |  |
| pin_move+pin_value | close | pin limit <$1k | 71-49 | 59.2 | 9.2 | 16.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 29-15 | 65.9 | 16.2 | 22.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 32-29 | 52.5 | 3.5 | 6.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 34-31 | 52.3 | 3.2 | 5.8 |  |
| follow_move+money_level | close | pin limit <$1k | 92-85 | 52.0 | 1.7 | -1.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 103-100 | 50.7 | 1.3 | -2.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 59-40 | 59.6 | 9.8 | 13.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 96-96 | 50.0 | 0.6 | -2.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 66-52 | 55.9 | 6.2 | 10.0 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 97-96 | 50.3 | 0.9 | -1.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 67-57 | 54.0 | 4.3 | 6.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 69-73 | 48.6 | -0.6 | -6.6 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 43-47 | 47.8 | -1.2 | -8.3 |  |
| money_delta+money_moving | close | pin limit <$1k | 60-68 | 46.9 | -2.1 | -6.7 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 11-8 | 57.9 | 10.4 | 33.0 |  |
| money_delta+money_level | close | pin limit <$1k | 27-30 | 47.4 | -2.0 | -9.2 |  |
| money_delta+pin_value | close | pin limit <$1k | 24-12 | 66.7 | 17.5 | 39.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 59-66 | 47.2 | -1.7 | -6.0 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 39-45 | 46.4 | -2.3 | -5.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-4 | 66.7 | 20.2 | 63.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 32-28 | 53.3 | 5.0 | 9.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 56-48 | 53.8 | 5.3 | 11.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 58-50 | 53.7 | 4.9 | 7.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 25-10 | 71.4 | 22.5 | 49.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 59-50 | 54.1 | 5.5 | 11.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 19.0 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 20-15 | 57.1 | 7.7 | 9.3 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 16-23 | 41.0 | -7.3 | -21.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 34-42 | 44.7 | -4.2 | -13.9 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 47-42 | 52.8 | 3.9 | 1.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 70-63 | 52.6 | 3.7 | 1.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 35-37 | 48.6 | -0.1 | -6.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 37-46 | 44.6 | -4.3 | -14.3 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 65-60 | 52.0 | 3.1 | 0.2 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 47-42 | 52.8 | 3.9 | 1.5 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 20-22 | 47.6 | -0.8 | -8.5 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 47-42 | 52.8 | 3.9 | 1.5 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 36-37 | 49.3 | 0.6 | -5.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 70-63 | 52.6 | 3.7 | 1.4 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 7.5 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 28-23 | 54.9 | 5.9 | 6.4 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 21-12 | 63.6 | 14.1 | 21.9 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.9 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.9 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.2 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 58-67 | 46.4 | 10.1 | 26.3 | 0.63 |
| rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.0 | 7.2 | -0.12 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.3 | -19.3 | 0.28 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 14-25 | 35.9 | -14.3 | -33.8 | 0.3 |
| pin_move | early | pin $1-2k | 2-10 | 16.7 | -34.3 | -71.2 | 0.33 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -11.7 | -27.9 | 0.54 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.7 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.9 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 51.0 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.1 | -61.5 | -0.3 |
| pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | -0.67 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.7 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -52.2 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 762-681 | 52.8 | 2.3 | -2.8 | 0.18 |
| follow_move | early | pin $1-2k | 42-32 | 56.8 | 7.3 | 7.1 | -0.35 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 61-61 | 50.0 | 0.3 | -5.6 | -0.1 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.8 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 37-30 | 55.2 | 16.7 | 52.4 | 0.56 |
| rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.7 | 29.7 | -1.02 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.9 | 66.6 | 0.09 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.7 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.3 | 59.7 | 0.33 |
| money_level | early | <1k bets | 231-158 | 59.4 | 0.2 | -6.5 | -0.3 |
| money_level | early | pin $1-2k | 24-13 | 64.9 | 1.3 | -2.9 | -0.05 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.5 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 33-32 | 50.8 | -0.9 | -4.9 | 0.2 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.1 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.7 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 189-168 | 52.9 | 3.7 | 6.0 | 0.26 |
| sharp_gap | early | pin $1-2k | 18-17 | 51.4 | -3.9 | -6.9 | -0.3 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 37-23 | 61.7 | 13.4 | 26.1 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.6 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.2 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 140-118 | 54.3 | 3.9 | 4.6 | 0.21 |
| money_moving | early | pin $1-2k | 8-13 | 38.1 | -18.8 | -47.8 | 0.36 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.5 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 34-11 | 75.6 | 26.3 | 55.0 | 0.32 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.5 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.5 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 59-62 | 48.8 | -0.4 | -7.8 | 0.15 |
| pin_value | early | pin $1-2k | 19-31 | 38.0 | -9.2 | -28.6 | 0.19 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.5 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 54-42 | 56.2 | 6.4 | 6.5 | 0.1 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.4 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -10.9 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.5 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 372-415 | 47.3 | -2.8 | -10.3 | 0.43 |
| consensus_gap | early | pin $1-2k | 22-26 | 45.8 | -1.9 | -13.7 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.5 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 26-38 | 40.6 | -9.5 | -17.9 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.5 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.4 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -2.2 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.9 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.7 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.3 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.5 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.1 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 17.0 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.5 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.6 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.2 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 3.2 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.7 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.7 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -2.9 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.7 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.6 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.8 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.3 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.8 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.5 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.5 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.5 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.9 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.9 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.9 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.5 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.5 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.5 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -52.2 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 52.2 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.5 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.5 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.7 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.9 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 56-61 | 47.9 | -5.3 | -9.3 | 1.05 |
| consensus_gap+money_level | early | <1k bets | 56-41 | 57.7 | -5.9 | -10.8 | -0.16 |
| consensus_gap+sharp_gap | early | <1k bets | 41-57 | 41.8 | -8.4 | -10.5 | 0.5 |
| follow_move+money_level | early | <1k bets | 112-53 | 67.9 | 7.8 | 0.8 | -0.02 |
| follow_move+sharp_gap | early | <1k bets | 97-55 | 63.8 | 14.4 | 28.3 | 0.5 |
| money_level+sharp_gap | early | <1k bets | 129-87 | 59.7 | 3.2 | -2.4 | -0.06 |
| follow_move+money_moving | early | <1k bets | 70-45 | 60.9 | 10.1 | 26.7 | 0.46 |
| money_level+money_moving | early | <1k bets | 81-52 | 60.9 | 3.2 | -1.6 | -0.11 |
| money_moving+sharp_gap | early | <1k bets | 85-71 | 54.5 | 6.1 | 14.0 | 0.37 |
| consensus_gap+money_moving | early | <1k bets | 23-26 | 46.9 | -3.4 | -6.0 | 0.67 |
| follow_move+pin_value | early | <1k bets | 18-16 | 52.9 | 3.2 | -0.3 | -0.1 |
| follow_move+rlm_quiet | early | <1k bets | 58-67 | 46.4 | 10.1 | 26.3 | 0.63 |
| money_moving+rlm_quiet | early | <1k bets | 22-21 | 51.2 | 14.0 | 64.9 | 0.77 |
| rlm_quiet+sharp_gap | early | <1k bets | 29-24 | 54.7 | 17.3 | 60.8 | 0.45 |
| follow_move+rlm_ratio | early | <1k bets | 37-30 | 55.2 | 16.7 | 52.4 | 0.56 |
| rlm_quiet+rlm_ratio | early | <1k bets | 26-18 | 59.1 | 22.2 | 80.6 | 0.33 |
| rlm_ratio+sharp_gap | early | <1k bets | 37-30 | 55.2 | 16.7 | 52.4 | 0.56 |
| pin_move+pin_value | early | <1k bets | 5-14 | 26.3 | -24.2 | -49.3 | 0.59 |
| follow_move+pin_move | early | <1k bets | 9-10 | 47.4 | -1.7 | -12.6 | 0.49 |
| consensus_gap+pin_value | early | <1k bets | 23-26 | 46.9 | -0.6 | -11.8 | 0.25 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -43.7 | -100.0 | -0.6 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 12.0 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 15.3 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 2-7 | 22.2 | -27.4 | -57.1 | 0.36 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -10.1 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 5-6 | 45.5 | 9.4 | 72.6 | 1.1 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.7 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -14.3 | -51.8 | -0.7 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -14.3 | -51.8 | -0.7 |
| pin_rlm+sharp_gap | early | <1k bets | 1-4 | 20.0 | -17.1 | -61.5 | -0.3 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.4 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.3 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.8 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.3 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 4-4 | 50.0 | -3.2 | -4.0 | 1.21 |
| money_level+rlm_ratio | early | <1k bets | 9-12 | 42.9 | 2.2 | -10.4 | 1.15 |
| money_moving+rlm_ratio | early | <1k bets | 20-12 | 62.5 | 22.9 | 103.1 | 0.98 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 8.4 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-4 | 33.3 | -13.5 | -47.8 | 0.47 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.5 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.7 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.0 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.2 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.9 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.9 | -2.4 | 1.0 |
| consensus_gap+money_level | early | pin $1-2k | 7-5 | 58.3 | -6.9 | -9.8 | 0.07 |
| consensus_gap+money_moving | early | pin $1-2k | 1-3 | 25.0 | -40.2 | -54.2 | 0.95 |
| consensus_gap+pin_value | early | pin $1-2k | 8-11 | 42.1 | -0.8 | -22.3 | 0.14 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-7 | 30.0 | -1.0 | 7.2 | -0.12 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-4 | 33.3 | -10.7 | 29.7 | -1.02 |
| follow_move+sharp_gap | early | pin $1-2k | 9-6 | 60.0 | 2.8 | 19.2 | -0.62 |
| money_level+money_moving | early | pin $1-2k | 8-8 | 50.0 | -13.0 | -31.4 | 0.26 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.5 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -9.8 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -9.8 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -10.7 | 29.7 | -1.02 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.0 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -36.9 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.5 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -36.9 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 15-9 | 62.5 | -0.9 | -4.8 | -0.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-10 | 28.6 | -27.6 | -61.0 | 0.36 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.7 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 6-7 | 46.2 | -2.2 | -11.3 | 0.4 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-3 | 25.0 | -3.5 | -35.0 | -0.65 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.5 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.1 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.5 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.6 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-5 | 44.4 | -12.7 | -31.7 | -0.69 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.65 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | -0.67 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | 0.2 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -48.3 | -100.0 | 0.5 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.5 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -15.5 | -35.2 | -0.33 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.5 | 94.3 | -1.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.5 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.5 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.5 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.5 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.5 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.5 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.5 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 6-9 | 40.0 | -5.3 | -19.3 | 0.28 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.5 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 27-20 | 57.4 | 8.0 | 7.0 | 0.16 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.8 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.9 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 11-4 | 73.3 | 23.8 | 39.0 | 0.27 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.1 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.3 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 21-20 | 51.2 | 2.0 | -3.4 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.2 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 15-14 | 51.7 | 0.8 | -2.2 | -0.11 |
| follow_move+pin_value | early | pin limit <$1k | 19-15 | 55.9 | 6.6 | 5.6 | -0.12 |
| follow_move+sharp_gap | early | pin limit <$1k | 17-10 | 63.0 | 15.8 | 21.6 | -0.1 |
| follow_move+rlm_ratio | early | pin limit <$1k | 9-2 | 81.8 | 39.9 | 66.6 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 8-1 | 88.9 | 46.4 | 74.3 | 0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.4 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 9-2 | 81.8 | 39.9 | 66.6 | 0.09 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.2 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.2 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.2 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.2 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 25.6 | 42.6 | 0.25 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.1 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.5 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 4-2 | 66.7 | 17.7 | 26.0 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 37.1 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.3 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.3 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.6 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 5-11 | 31.2 | -19.6 | -39.8 | 0.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -2.0 | -13.7 | 0.67 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-4 | 33.3 | -19.7 | -35.7 | 0.43 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -17.2 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.1 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.5 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.5 | -3.7 | 0.25 |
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
| rlm_quiet | close | 1-3k bets | 120-185 | 39.3 | -2.6 | -10.6 |  |
| rlm_quiet | close | 3k+ bets | 70-85 | 45.2 | 3.1 | -4.0 |  |
| rlm_quiet | close | <1k bets | 37-57 | 39.4 | -3.2 | -14.0 |  |
| rlm_quiet | close | pin $1-2k | 77-100 | 43.5 | -0.2 | -4.9 |  |
| rlm_quiet | close | pin $2k+ | 71-91 | 43.8 | 4.4 | 4.1 |  |
| rlm_quiet | close | pin limit <$1k | 33-37 | 47.1 | -0.5 | -9.1 |  |
| pin_move | close | 1-3k bets | 234-225 | 51.0 | 2.2 | 1.2 |  |
| pin_move | close | 3k+ bets | 106-119 | 47.1 | -3.3 | -10.7 |  |
| pin_move | close | <1k bets | 63-52 | 54.8 | 5.2 | 10.6 |  |
| pin_move | close | pin $1-2k | 183-181 | 50.3 | 1.2 | 1.0 |  |
| pin_move | close | pin $2k+ | 158-162 | 49.4 | -0.2 | -4.3 |  |
| pin_move | close | pin limit <$1k | 62-56 | 52.5 | 3.1 | 0.4 |  |
| money_delta | close | 1-3k bets | 105-150 | 41.2 | -1.3 | -13.0 |  |
| money_delta | close | 3k+ bets | 57-63 | 47.5 | 3.6 | -4.2 |  |
| money_delta | close | <1k bets | 23-42 | 35.4 | -7.8 | -17.5 |  |
| money_delta | close | pin $1-2k | 73-88 | 45.3 | 0.6 | -4.8 |  |
| money_delta | close | pin $2k+ | 50-75 | 40.0 | -0.1 | -15.2 |  |
| money_delta | close | pin limit <$1k | 24-29 | 45.3 | -2.1 | -13.1 |  |
| pin_rlm | close | 1-3k bets | 54-83 | 39.4 | -1.2 | -13.8 |  |
| pin_rlm | close | 3k+ bets | 29-34 | 46.0 | 4.4 | -4.8 |  |
| pin_rlm | close | <1k bets | 16-18 | 47.1 | 4.3 | 17.3 |  |
| pin_rlm | close | pin $1-2k | 49-58 | 45.8 | 2.9 | 5.0 |  |
| pin_rlm | close | pin $2k+ | 32-56 | 36.4 | 0.0 | -19.3 |  |
| pin_rlm | close | pin limit <$1k | 18-21 | 46.2 | -1.3 | -11.5 |  |
| follow_move | close | 1-3k bets | 330-380 | 46.5 | -2.4 | -9.3 |  |
| follow_move | close | 3k+ bets | 159-155 | 50.6 | 1.6 | -4.0 |  |
| follow_move | close | <1k bets | 107-102 | 51.2 | 1.9 | -3.9 |  |
| follow_move | close | pin $1-2k | 201-219 | 47.9 | -1.1 | -6.6 |  |
| follow_move | close | pin $2k+ | 187-188 | 49.9 | 0.5 | -2.8 |  |
| follow_move | close | pin limit <$1k | 77-72 | 51.7 | 2.3 | -1.6 |  |
| rlm_ratio | close | 1-3k bets | 84-133 | 38.7 | -2.4 | -14.5 |  |
| rlm_ratio | close | 3k+ bets | 41-52 | 44.1 | 2.2 | -7.8 |  |
| rlm_ratio | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| rlm_ratio | close | pin $1-2k | 64-70 | 47.8 | 4.5 | 5.8 |  |
| rlm_ratio | close | pin $2k+ | 30-55 | 35.3 | -1.0 | -20.5 |  |
| rlm_ratio | close | pin limit <$1k | 26-29 | 47.3 | -0.3 | -9.3 |  |
| money_level | close | 1-3k bets | 445-332 | 57.3 | 1.9 | -2.2 |  |
| money_level | close | 3k+ bets | 187-177 | 51.4 | -3.5 | -10.5 |  |
| money_level | close | <1k bets | 140-82 | 63.1 | 7.2 | 2.5 |  |
| money_level | close | pin $1-2k | 237-222 | 51.6 | -2.3 | -9.3 |  |
| money_level | close | pin $2k+ | 230-181 | 56.0 | -0.6 | -6.5 |  |
| money_level | close | pin limit <$1k | 88-73 | 54.7 | 2.9 | 3.4 |  |
| sharp_gap | close | 1-3k bets | 343-395 | 46.5 | -1.2 | -9.1 |  |
| sharp_gap | close | 3k+ bets | 160-189 | 45.8 | -1.6 | -10.2 |  |
| sharp_gap | close | <1k bets | 111-99 | 52.9 | 5.2 | 1.2 |  |
| sharp_gap | close | pin $1-2k | 206-230 | 47.2 | -0.3 | -4.8 |  |
| sharp_gap | close | pin $2k+ | 181-212 | 46.1 | -0.6 | -9.3 |  |
| sharp_gap | close | pin limit <$1k | 73-80 | 47.7 | -1.7 | -8.9 |  |
| money_moving | close | 1-3k bets | 353-390 | 47.5 | -0.4 | -7.4 |  |
| money_moving | close | 3k+ bets | 164-186 | 46.9 | -1.1 | -9.4 |  |
| money_moving | close | <1k bets | 110-98 | 52.9 | 5.3 | 1.5 |  |
| money_moving | close | pin $1-2k | 210-227 | 48.1 | 0.3 | -3.7 |  |
| money_moving | close | pin $2k+ | 186-208 | 47.2 | 0.5 | -7.4 |  |
| money_moving | close | pin limit <$1k | 77-81 | 48.7 | -0.7 | -6.9 |  |
| pin_value | close | 1-3k bets | 176-141 | 55.5 | 5.7 | 9.5 |  |
| pin_value | close | 3k+ bets | 51-75 | 40.5 | -9.3 | -23.5 |  |
| pin_value | close | <1k bets | 42-41 | 50.6 | 2.1 | 0.0 |  |
| pin_value | close | pin $1-2k | 125-125 | 50.0 | 0.6 | -1.6 |  |
| pin_value | close | pin $2k+ | 84-83 | 50.3 | 1.1 | 0.2 |  |
| pin_value | close | pin limit <$1k | 62-50 | 55.4 | 4.8 | 5.2 |  |
| consensus_gap | close | 1-3k bets | 140-96 | 59.3 | 6.3 | 7.4 |  |
| consensus_gap | close | 3k+ bets | 58-63 | 47.9 | -8.0 | -19.0 |  |
| consensus_gap | close | <1k bets | 42-28 | 60.0 | 7.6 | -0.3 |  |
| consensus_gap | close | pin $1-2k | 66-55 | 54.5 | 1.8 | 5.1 |  |
| consensus_gap | close | pin $2k+ | 93-61 | 60.4 | 3.3 | 4.4 |  |
| consensus_gap | close | pin limit <$1k | 18-16 | 52.9 | 3.6 | 0.6 |  |
| follow_move+pin_move | close | 1-3k bets | 160-178 | 47.3 | -1.0 | -6.6 |  |
| money_delta+money_moving | close | 1-3k bets | 84-122 | 40.8 | -0.5 | -11.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 84-121 | 41.0 | -0.3 | -11.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 337-381 | 46.9 | -0.8 | -7.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 91-47 | 65.9 | 6.5 | 4.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 120-185 | 39.3 | -2.6 | -10.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 61-87 | 41.2 | -1.4 | -8.7 |  |
| consensus_gap+follow_move | close | 1-3k bets | 44-30 | 59.5 | 9.0 | 8.3 |  |
| follow_move+money_level | close | 1-3k bets | 161-134 | 54.6 | -0.6 | -5.2 |  |
| money_level+money_moving | close | 1-3k bets | 240-206 | 53.8 | 1.4 | -2.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 232-206 | 53.0 | 0.7 | -4.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 50-48 | 51.0 | 1.3 | 1.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 40-18 | 69.0 | 18.7 | 40.4 |  |
| consensus_gap+pin_value | close | 1-3k bets | 48-36 | 57.1 | 7.9 | 13.8 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 50-50 | 50.0 | 0.5 | -1.1 |  |
| follow_move+money_moving | close | 1-3k bets | 179-223 | 44.5 | -2.7 | -11.2 |  |
| follow_move+pin_value | close | 1-3k bets | 60-41 | 59.4 | 8.9 | 21.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 179-226 | 44.2 | -3.0 | -12.0 |  |
| money_level+pin_move | close | 1-3k bets | 112-78 | 58.9 | 5.6 | 7.0 |  |
| money_level+pin_value | close | 1-3k bets | 89-64 | 58.2 | 7.3 | 8.0 |  |
| money_moving+pin_move | close | 1-3k bets | 122-120 | 50.4 | 3.2 | 0.1 |  |
| money_moving+pin_value | close | 1-3k bets | 75-64 | 54.0 | 4.9 | 5.6 |  |
| pin_move+pin_value | close | 1-3k bets | 74-58 | 56.1 | 5.3 | 5.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 119-126 | 48.6 | 1.6 | -3.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 74-67 | 52.5 | 3.3 | 2.8 |  |
| follow_move+money_delta | close | 1-3k bets | 60-99 | 37.7 | -4.6 | -21.9 |  |
| money_delta+pin_move | close | 1-3k bets | 42-55 | 43.3 | 1.0 | -14.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 37-72 | 33.9 | -6.4 | -27.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 84-133 | 38.7 | -2.4 | -14.5 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 60-109 | 35.5 | -4.8 | -17.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 83-127 | 39.5 | -1.7 | -12.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 47-98 | 32.4 | -6.8 | -21.8 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 59-112 | 34.5 | -5.9 | -19.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 84-133 | 38.7 | -2.4 | -14.5 |  |
| money_delta+money_level | close | 1-3k bets | 29-27 | 51.8 | 5.8 | 2.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-15 | 40.0 | 1.5 | -15.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 12-10 | 54.5 | 14.4 | 13.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 44-79 | 35.8 | -4.3 | -24.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 8-6 | 57.1 | 15.5 | 26.0 |  |
| money_level+pin_rlm | close | 1-3k bets | 15-16 | 48.4 | 3.8 | -4.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 54-78 | 40.9 | 0.1 | -10.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 54-83 | 39.4 | -1.2 | -13.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 28-27 | 50.9 | 5.4 | -0.8 |  |
| consensus_gap+money_delta | close | 1-3k bets | 13-9 | 59.1 | 20.1 | 41.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 46-70 | 39.7 | -0.8 | -12.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 29-49 | 37.2 | -2.1 | -25.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 52-69 | 43.0 | 1.4 | -6.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 48-61 | 44.0 | 2.4 | -3.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 27-55 | 32.9 | -6.1 | -21.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 46-70 | 39.7 | -0.8 | -12.2 |  |
| money_delta+pin_value | close | 1-3k bets | 20-13 | 60.6 | 14.4 | 32.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 17-16 | 51.5 | 3.9 | 29.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 13-10 | 56.5 | 8.5 | 8.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 12-12 | 50.0 | 2.4 | -2.8 |  |
| money_level+money_moving | close | 3k+ bets | 90-98 | 47.9 | -4.4 | -11.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 85-98 | 46.4 | -5.4 | -13.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 159-184 | 46.4 | -1.3 | -9.5 |  |
| follow_move+money_delta | close | 3k+ bets | 31-38 | 44.9 | 1.7 | -8.8 |  |
| follow_move+money_level | close | 3k+ bets | 63-55 | 53.4 | -2.8 | -11.6 |  |
| follow_move+money_moving | close | 3k+ bets | 85-94 | 47.5 | 0.1 | -8.5 |  |
| follow_move+pin_move | close | 3k+ bets | 87-92 | 48.6 | -1.4 | -7.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 26-29 | 47.3 | 6.0 | -1.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 41-52 | 44.1 | 2.2 | -7.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 82-94 | 46.6 | -0.2 | -8.1 |  |
| money_delta+money_level | close | 3k+ bets | 11-16 | 40.7 | -6.5 | -16.2 |  |
| money_delta+money_moving | close | 3k+ bets | 45-49 | 47.9 | 5.0 | -3.0 |  |
| money_delta+pin_move | close | 3k+ bets | 21-29 | 42.0 | -3.6 | -18.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 17-17 | 50.0 | 6.9 | -2.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 21-21 | 50.0 | 8.9 | 2.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 45-49 | 47.9 | 5.0 | -3.0 |  |
| money_level+pin_move | close | 3k+ bets | 38-48 | 44.2 | -12.1 | -25.1 |  |
| money_level+pin_rlm | close | 3k+ bets | 2-7 | 22.2 | -25.4 | -56.3 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-9 | 30.8 | -17.8 | -40.4 |  |
| money_moving+pin_move | close | 3k+ bets | 52-69 | 43.0 | -5.6 | -17.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 29-32 | 47.5 | 5.8 | -1.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 40-51 | 44.0 | 2.1 | -8.8 |  |
| pin_move+pin_rlm | close | 3k+ bets | 27-29 | 48.2 | 5.2 | -1.4 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 25-28 | 47.2 | 4.4 | -2.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 50-70 | 41.7 | -6.6 | -18.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 26-29 | 47.3 | 6.0 | -1.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 29-34 | 46.0 | 4.4 | -4.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 41-52 | 44.1 | 2.2 | -7.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 42-36 | 53.8 | -6.2 | -12.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 26-36 | 41.9 | -10.0 | -25.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 25-37 | 40.3 | -11.0 | -26.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 70-85 | 45.2 | 3.1 | -4.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 39-47 | 45.3 | 2.4 | -4.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 23-26 | 46.9 | 5.8 | -2.8 |  |
| money_level+pin_value | close | 3k+ bets | 23-40 | 36.5 | -14.5 | -31.4 |  |
| money_moving+pin_value | close | 3k+ bets | 29-40 | 42.0 | -7.5 | -20.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 29-42 | 40.8 | -9.0 | -23.1 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-23 | 51.1 | -4.1 | -13.9 |  |
| consensus_gap+pin_value | close | 3k+ bets | 15-24 | 38.5 | -10.6 | -26.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 42-51 | 45.2 | 3.1 | -7.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 43-51 | 45.7 | 3.8 | -5.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | 4.4 | -6.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 32-41 | 43.8 | 3.3 | -6.9 |  |
| pin_move+pin_value | close | 3k+ bets | 30-35 | 46.2 | -3.8 | -12.7 |  |
| follow_move+pin_value | close | 3k+ bets | 23-26 | 46.9 | -2.9 | -11.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-8 | 42.9 | -0.3 | -11.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 22-22 | 50.0 | -3.9 | -11.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 8-9 | 47.1 | 2.0 | -10.8 |  |
| money_delta+pin_value | close | 3k+ bets | 12-12 | 50.0 | 0.7 | -5.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 10-12 | 45.5 | -3.4 | -13.8 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | -2.7 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 4-6 | 40.0 | -2.1 | -23.6 |  |
| pin_rlm+pin_value | close | 3k+ bets | 9-8 | 52.9 | 4.0 | 0.3 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 7-6 | 53.8 | 5.0 | 2.3 |  |
| consensus_gap+money_level | close | <1k bets | 33-9 | 78.6 | 18.4 | 17.3 |  |
| consensus_gap+money_moving | close | <1k bets | 16-11 | 59.3 | 8.7 | 4.6 |  |
| consensus_gap+pin_value | close | <1k bets | 13-13 | 50.0 | 2.7 | 7.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-12 | 58.6 | 8.1 | 2.2 |  |
| follow_move+pin_move | close | <1k bets | 47-39 | 54.7 | 5.0 | 12.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 37-57 | 39.4 | -3.2 | -14.0 |  |
| money_level+money_moving | close | <1k bets | 73-43 | 62.9 | 10.1 | 7.0 |  |
| money_level+pin_value | close | <1k bets | 24-21 | 53.3 | 3.9 | 0.2 |  |
| money_level+sharp_gap | close | <1k bets | 74-44 | 62.7 | 9.6 | 6.3 |  |
| money_moving+pin_value | close | <1k bets | 20-18 | 52.6 | 5.3 | 9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 108-96 | 52.9 | 5.5 | 2.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 19-16 | 54.3 | 8.7 | 31.4 |  |
| pin_value+sharp_gap | close | <1k bets | 20-18 | 52.6 | 5.3 | 9.3 |  |
| follow_move+money_moving | close | <1k bets | 58-45 | 56.3 | 9.4 | 12.1 |  |
| follow_move+sharp_gap | close | <1k bets | 57-45 | 55.9 | 8.8 | 12.3 |  |
| money_level+pin_move | close | <1k bets | 35-26 | 57.4 | 4.8 | 4.8 |  |
| money_moving+rlm_quiet | close | <1k bets | 25-24 | 51.0 | 9.7 | 17.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 25-23 | 52.1 | 10.5 | 19.7 |  |
| follow_move+money_delta | close | <1k bets | 14-24 | 36.8 | -7.8 | -23.1 |  |
| follow_move+pin_rlm | close | <1k bets | 14-16 | 46.7 | 3.3 | 20.5 |  |
| follow_move+pin_value | close | <1k bets | 14-10 | 58.3 | 9.5 | 11.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| money_delta+money_moving | close | <1k bets | 17-32 | 34.7 | -5.7 | -14.0 |  |
| money_delta+pin_move | close | <1k bets | 5-14 | 26.3 | -18.4 | -36.4 |  |
| money_delta+pin_rlm | close | <1k bets | 4-13 | 23.5 | -17.3 | -39.9 |  |
| money_delta+pin_value | close | <1k bets | 6-2 | 75.0 | 29.3 | 88.1 |  |
| money_delta+rlm_quiet | close | <1k bets | 9-15 | 37.5 | -4.0 | -17.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 9-18 | 33.3 | -8.0 | -26.8 |  |
| money_delta+sharp_gap | close | <1k bets | 17-32 | 34.7 | -5.7 | -14.0 |  |
| money_moving+pin_move | close | <1k bets | 35-29 | 54.7 | 7.6 | 18.0 |  |
| money_moving+pin_rlm | close | <1k bets | 16-18 | 47.1 | 4.3 | 17.3 |  |
| money_moving+rlm_ratio | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| pin_move+pin_rlm | close | <1k bets | 16-15 | 51.6 | 7.7 | 28.7 |  |
| pin_move+pin_value | close | <1k bets | 20-18 | 52.6 | 3.1 | -0.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 14-14 | 50.0 | 5.8 | 29.1 |  |
| pin_move+sharp_gap | close | <1k bets | 35-29 | 54.7 | 7.6 | 18.0 |  |
| pin_rlm+pin_value | close | <1k bets | 5-2 | 71.4 | 24.3 | 36.4 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 12-8 | 60.0 | 19.3 | 61.6 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 14-16 | 46.7 | 3.3 | 20.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 16-18 | 47.1 | 4.3 | 17.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 6-4 | 60.0 | 11.7 | 15.3 |  |
| pin_value+rlm_ratio | close | <1k bets | 3-2 | 60.0 | 12.5 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 21-21 | 50.0 | 9.3 | 18.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 27-31 | 46.6 | 4.0 | 5.4 |  |
| consensus_gap+follow_move | close | <1k bets | 12-2 | 85.7 | 28.1 | 39.2 |  |
| consensus_gap+pin_move | close | <1k bets | 6-4 | 60.0 | 8.3 | 8.3 |  |
| follow_move+money_level | close | <1k bets | 53-26 | 67.1 | 10.3 | 10.6 |  |
| money_delta+money_level | close | <1k bets | 3-7 | 30.0 | -15.8 | -35.4 |  |
| money_level+pin_rlm | close | <1k bets | 3-7 | 30.0 | -18.4 | -43.5 |  |
| money_level+rlm_ratio | close | <1k bets | 5-8 | 38.5 | -8.5 | -27.2 |  |
| consensus_gap+money_delta | close | <1k bets | 4-3 | 57.1 | 13.4 | 58.7 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 1-0 | 100.0 | 52.5 | 89.3 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 1-2 | 33.3 | -3.1 | -36.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 55.3 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 55-65 | 45.8 | 2.9 | -1.0 |  |
| money_delta+sharp_gap | close | pin $1-2k | 55-65 | 45.8 | 2.9 | -1.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 202-221 | 47.8 | 0.1 | -3.4 |  |
| consensus_gap+follow_move | close | pin $1-2k | 25-13 | 65.8 | 12.4 | 16.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 40-29 | 58.0 | 0.7 | -5.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 22-27 | 44.9 | -3.3 | 1.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 24-16 | 60.0 | 9.6 | 20.9 |  |
| consensus_gap+pin_value | close | pin $1-2k | 32-33 | 49.2 | 0.7 | 6.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 22-27 | 44.9 | -3.3 | 2.5 |  |
| follow_move+money_level | close | pin $1-2k | 94-84 | 52.8 | -1.1 | -6.3 |  |
| follow_move+money_moving | close | pin $1-2k | 120-125 | 49.0 | 1.7 | -0.3 |  |
| follow_move+pin_move | close | pin $1-2k | 124-146 | 45.9 | -2.6 | -6.2 |  |
| follow_move+pin_value | close | pin $1-2k | 45-43 | 51.1 | 1.6 | -3.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 121-127 | 48.8 | 1.4 | -0.7 |  |
| money_level+money_moving | close | pin $1-2k | 127-128 | 49.8 | -1.5 | -8.6 |  |
| money_level+pin_move | close | pin $1-2k | 79-78 | 50.3 | -2.1 | -7.4 |  |
| money_level+pin_value | close | pin $1-2k | 64-58 | 52.5 | 2.3 | -2.8 |  |
| money_level+sharp_gap | close | pin $1-2k | 123-129 | 48.8 | -2.3 | -9.9 |  |
| money_moving+pin_move | close | pin $1-2k | 99-100 | 49.7 | 1.8 | 3.0 |  |
| money_moving+pin_value | close | pin $1-2k | 56-54 | 50.9 | 2.6 | 4.4 |  |
| pin_move+pin_value | close | pin $1-2k | 52-56 | 48.1 | -2.1 | -9.0 |  |
| pin_move+sharp_gap | close | pin $1-2k | 98-106 | 48.0 | 0.6 | -0.2 |  |
| pin_value+sharp_gap | close | pin $1-2k | 56-54 | 50.9 | 2.6 | 4.4 |  |
| follow_move+money_delta | close | pin $1-2k | 46-59 | 43.8 | -0.9 | -12.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 77-100 | 43.5 | -0.2 | -4.9 |  |
| money_delta+pin_move | close | pin $1-2k | 36-40 | 47.4 | 2.7 | -5.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 28-42 | 40.0 | -3.1 | -19.6 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 55-64 | 46.2 | 1.8 | 4.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 45-50 | 47.4 | 4.2 | 10.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 64-70 | 47.8 | 4.5 | 5.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 49-51 | 49.0 | 5.3 | 12.4 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 46-46 | 50.0 | 6.0 | 15.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 30-37 | 44.8 | 2.8 | 12.2 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 45-50 | 47.4 | 4.2 | 10.1 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 49-58 | 45.8 | 2.9 | 5.0 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 39-49 | 44.3 | 2.4 | 5.5 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 49-57 | 46.2 | 3.4 | 5.6 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 64-70 | 47.8 | 4.5 | 5.8 |  |
| money_delta+money_level | close | pin $1-2k | 17-18 | 48.6 | 1.4 | -4.7 |  |
| money_delta+pin_rlm | close | pin $1-2k | 26-33 | 44.1 | 2.2 | -10.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 33-40 | 45.2 | 2.6 | -8.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 11-14 | 44.0 | -1.3 | -12.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 17-16 | 51.5 | 5.6 | 0.4 |  |
| money_moving+pin_rlm | close | pin $1-2k | 49-53 | 48.0 | 4.7 | 10.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 64-66 | 49.2 | 5.8 | 9.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 49-57 | 46.2 | 3.6 | 5.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 7-5 | 58.3 | 16.0 | 15.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 16-19 | 45.7 | -2.3 | -11.2 |  |
| money_delta+pin_value | close | pin $1-2k | 15-12 | 55.6 | 10.4 | 40.9 |  |
| consensus_gap+money_delta | close | pin $1-2k | 8-4 | 66.7 | 27.3 | 108.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 6-2 | 75.0 | 32.1 | 50.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 12-10 | 54.5 | 6.3 | 6.0 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 12-9 | 57.1 | 9.5 | 10.7 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 5-2 | 71.4 | 25.7 | 44.9 |  |
| follow_move+pin_move | close | pin $2k+ | 127-126 | 50.2 | 0.6 | -4.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 65-39 | 62.5 | 1.0 | -2.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 71-91 | 43.8 | 4.4 | 4.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 50-65 | 43.5 | 3.0 | -3.0 |  |
| money_level+money_moving | close | pin $2k+ | 123-115 | 51.7 | -0.5 | -6.1 |  |
| money_level+sharp_gap | close | pin $2k+ | 119-117 | 50.4 | -1.7 | -7.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 181-207 | 46.6 | 0.0 | -8.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 31-26 | 54.4 | 5.5 | 2.0 |  |
| follow_move+money_level | close | pin $2k+ | 81-62 | 56.6 | -1.9 | -8.2 |  |
| follow_move+money_moving | close | pin $2k+ | 84-106 | 44.2 | -2.0 | -14.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 80-106 | 43.0 | -3.0 | -15.6 |  |
| money_level+pin_move | close | pin $2k+ | 69-52 | 57.0 | -0.4 | -4.3 |  |
| money_moving+pin_move | close | pin $2k+ | 73-86 | 45.9 | -0.7 | -10.3 |  |
| pin_move+sharp_gap | close | pin $2k+ | 72-88 | 45.0 | -1.6 | -11.6 |  |
| money_delta+money_level | close | pin $2k+ | 14-13 | 51.9 | 8.1 | 8.5 |  |
| money_delta+money_moving | close | pin $2k+ | 42-67 | 38.5 | -0.5 | -17.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 42-67 | 38.5 | -0.5 | -17.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 35-35 | 50.0 | -2.2 | -6.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 34-36 | 48.6 | -3.6 | -8.2 |  |
| money_level+pin_value | close | pin $2k+ | 36-42 | 46.2 | -4.2 | -14.3 |  |
| money_moving+pin_value | close | pin $2k+ | 38-42 | 47.5 | -1.5 | -11.1 |  |
| pin_value+sharp_gap | close | pin $2k+ | 38-45 | 45.8 | -3.7 | -14.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 7-9 | 43.8 | 2.1 | -6.6 |  |
| money_level+pin_rlm | close | pin $2k+ | 3-9 | 25.0 | -19.8 | -51.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 32-54 | 37.2 | 1.0 | -17.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 32-56 | 36.4 | 0.0 | -19.3 |  |
| follow_move+money_delta | close | pin $2k+ | 22-45 | 32.8 | -6.2 | -30.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 30-55 | 35.3 | -1.0 | -20.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 15-34 | 30.6 | -5.3 | -34.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 30-54 | 35.7 | -0.4 | -19.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 30-55 | 35.3 | -1.0 | -20.5 |  |
| money_level+rlm_ratio | close | pin $2k+ | 5-10 | 33.3 | -10.3 | -35.7 |  |
| consensus_gap+follow_move | close | pin $2k+ | 31-19 | 62.0 | 4.7 | 5.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 35-22 | 61.4 | 7.8 | 15.1 |  |
| follow_move+pin_value | close | pin $2k+ | 29-18 | 61.7 | 10.7 | 36.2 |  |
| pin_move+pin_value | close | pin $2k+ | 42-32 | 56.8 | 6.1 | 6.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 26-45 | 36.6 | 1.5 | -17.0 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 26-45 | 36.6 | 1.5 | -17.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 9-5 | 64.3 | 15.5 | 90.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 33-53 | 38.4 | 1.2 | -13.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 32-53 | 37.6 | 0.2 | -16.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 18-34 | 34.6 | -2.9 | -25.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 23-42 | 35.4 | 1.0 | -17.5 |  |
| money_delta+pin_move | close | pin $2k+ | 22-43 | 33.8 | -7.2 | -31.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 16-35 | 31.4 | -5.2 | -34.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 28-41 | 40.6 | 3.3 | -10.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 26-37 | 41.3 | 4.2 | -8.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 22-38 | 36.7 | 2.2 | -15.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 8-7 | 53.3 | 9.0 | 8.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-7 | 46.2 | 4.1 | -2.1 |  |
| money_delta+pin_value | close | pin $2k+ | 12-11 | 52.2 | 2.8 | -1.4 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 5-5 | 50.0 | 9.5 | 9.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 6-2 | 75.0 | 24.9 | 41.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 8-6 | 57.1 | 9.1 | 7.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-5 | 68.8 | 19.8 | 30.5 |  |
| consensus_gap+money_level | close | pin limit <$1k | 10-7 | 58.8 | 6.6 | 10.9 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 10-12 | 45.5 | -3.0 | -13.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 14-14 | 50.0 | 0.2 | -5.2 |  |
| follow_move+money_level | close | pin limit <$1k | 38-31 | 55.1 | 3.9 | 3.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 48-50 | 49.0 | -0.2 | -6.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 23-17 | 57.5 | 7.3 | 9.3 |  |
| money_level+money_moving | close | pin limit <$1k | 46-43 | 51.7 | 0.6 | -1.7 |  |
| money_level+pin_value | close | pin limit <$1k | 36-26 | 58.1 | 6.2 | 10.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 30-27 | 52.6 | 2.5 | 0.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 43-40 | 51.8 | 2.8 | -0.8 |  |
| money_level+pin_move | close | pin limit <$1k | 37-25 | 59.7 | 8.8 | 13.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 72-77 | 48.3 | -1.1 | -7.7 |  |
| pin_move+pin_value | close | pin limit <$1k | 30-24 | 55.6 | 5.4 | 5.8 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 33-37 | 47.1 | -0.5 | -9.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 37-35 | 51.4 | 2.3 | -1.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 4-2 | 66.7 | 21.1 | 28.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 9-6 | 60.0 | 11.3 | 14.3 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-2 | 50.0 | 6.6 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 12.0 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 5.3 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 10-13 | 43.5 | -5.0 | -17.2 |  |
| follow_move+money_delta | close | pin limit <$1k | 12-18 | 40.0 | -7.3 | -23.2 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 15-20 | 42.9 | -4.6 | -17.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 26-29 | 47.3 | -0.3 | -9.3 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 47-49 | 49.0 | -0.2 | -6.3 |  |
| money_delta+money_moving | close | pin limit <$1k | 17-23 | 42.5 | -4.8 | -18.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 10-15 | 40.0 | -7.0 | -23.2 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 8-11 | 42.1 | -4.5 | -18.9 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 7-6 | 53.8 | 7.6 | 4.2 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 10-16 | 38.5 | -8.6 | -25.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 17-23 | 42.5 | -4.8 | -18.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 18-21 | 46.2 | -1.3 | -11.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 18-21 | 46.2 | -1.2 | -11.0 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 25-28 | 47.2 | -0.4 | -9.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 18-21 | 46.2 | -1.3 | -11.5 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 14-21 | 40.0 | -7.5 | -22.7 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 15-20 | 42.9 | -4.6 | -17.8 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 34-34 | 50.0 | 1.0 | -4.5 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 6-12 | 33.3 | -13.5 | -35.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 15-20 | 42.9 | -4.6 | -17.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 18-21 | 46.2 | -1.3 | -11.5 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 15-19 | 44.1 | -3.0 | -15.0 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 18-21 | 46.2 | -1.2 | -11.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 26-29 | 47.3 | -0.3 | -9.3 |  |
| money_delta+pin_value | close | pin limit <$1k | 11-4 | 73.3 | 25.2 | 39.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 8-8 | 50.0 | 2.2 | -4.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 5-7 | 41.7 | -6.3 | -20.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 29-29 | 50.0 | -0.1 | -5.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 42-42 | 50.0 | -1.0 | -4.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 6-6 | 50.0 | 2.5 | -4.2 |  |
| money_delta+money_level | close | pin limit <$1k | 2-11 | 15.4 | -32.1 | -70.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -2.1 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 7-9 | 43.8 | -4.4 | -16.2 |  |
| rlm_quiet | early | <1k bets | 31-39 | 44.3 | 6.9 | 30.0 | 0.94 |
| rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 19.1 | 23.0 | 1.12 |
| rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.2 | -36.4 | 0.33 |
| pin_move | early | <1k bets | 9-17 | 34.6 | -16.1 | -35.0 | 0.3 |
| pin_move | early | pin $1-2k | 2-7 | 22.2 | -31.8 | -61.6 | 0.36 |
| pin_move | early | pin limit <$1k | 7-13 | 35.0 | -14.8 | -32.8 | 0.71 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 8.0 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 368-358 | 50.7 | 1.6 | -1.0 | 0.16 |
| follow_move | early | pin $1-2k | 15-15 | 50.0 | 6.0 | 3.7 | -0.36 |
| follow_move | early | pin limit <$1k | 14-22 | 38.9 | -9.3 | -23.5 | -0.08 |
| rlm_ratio | early | <1k bets | 14-17 | 45.2 | 5.1 | 65.3 | 0.52 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 30.2 | 37.6 | -0.43 |
| money_level | early | <1k bets | 91-69 | 56.9 | -1.9 | -9.6 | -0.5 |
| money_level | early | pin $1-2k | 3-5 | 37.5 | -23.8 | -38.8 | -0.29 |
| money_level | early | pin limit <$1k | 9-6 | 60.0 | 11.0 | 16.6 | 0.11 |
| sharp_gap | early | <1k bets | 73-70 | 51.0 | 0.7 | 8.1 | 0.13 |
| sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -37.6 | -63.1 | -0.04 |
| sharp_gap | early | pin limit <$1k | 8-5 | 61.5 | 13.9 | 19.9 | 0.13 |
| money_moving | early | <1k bets | 62-49 | 55.9 | 7.1 | 20.9 | 0.49 |
| money_moving | early | pin $1-2k | 0-4 | 0.0 | -56.1 | -100.0 | 1.05 |
| money_moving | early | pin limit <$1k | 11-2 | 84.6 | 35.6 | 62.2 | 0.05 |
| pin_value | early | <1k bets | 23-23 | 50.0 | 0.0 | -5.4 | 0.19 |
| pin_value | early | pin $1-2k | 6-12 | 33.3 | -15.7 | -37.4 | 0.32 |
| pin_value | early | pin limit <$1k | 18-12 | 60.0 | 9.6 | 13.7 | 0.14 |
| consensus_gap | early | <1k bets | 197-179 | 52.4 | 0.0 | -5.3 | 0.51 |
| consensus_gap | early | pin $1-2k | 10-6 | 62.5 | 10.8 | 15.4 | -0.1 |
| consensus_gap | early | pin limit <$1k | 8-4 | 66.7 | 16.3 | 26.7 | 0.08 |
| follow_move+money_level | early | <1k bets | 36-20 | 64.3 | 5.9 | -2.9 | -0.06 |
| follow_move+sharp_gap | early | <1k bets | 34-28 | 54.8 | 6.8 | 35.3 | 0.52 |
| money_level+sharp_gap | early | <1k bets | 50-40 | 55.6 | -1.2 | -8.5 | -0.35 |
| follow_move+money_moving | early | <1k bets | 29-22 | 56.9 | 9.8 | 47.6 | 0.61 |
| money_level+money_moving | early | <1k bets | 32-18 | 64.0 | 7.7 | 7.5 | 0.19 |
| consensus_gap+money_level | early | <1k bets | 29-20 | 59.2 | -3.0 | -10.2 | -0.68 |
| follow_move+rlm_quiet | early | <1k bets | 31-39 | 44.3 | 6.9 | 30.0 | 0.94 |
| follow_move+rlm_ratio | early | <1k bets | 14-17 | 45.2 | 5.1 | 65.3 | 0.52 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-11 | 52.2 | 13.8 | 104.8 | 0.6 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-14 | 48.1 | 9.1 | 81.5 | 0.9 |
| rlm_ratio+sharp_gap | early | <1k bets | 14-17 | 45.2 | 5.1 | 65.3 | 0.52 |
| consensus_gap+follow_move | early | <1k bets | 30-28 | 51.7 | -2.5 | 1.1 | 1.27 |
| money_moving+rlm_quiet | early | <1k bets | 13-13 | 50.0 | 11.9 | 88.2 | 0.98 |
| money_moving+rlm_ratio | early | <1k bets | 11-7 | 61.1 | 22.1 | 145.9 | 1.46 |
| money_moving+sharp_gap | early | <1k bets | 39-31 | 55.7 | 8.3 | 36.0 | 0.61 |
| consensus_gap+money_moving | early | <1k bets | 13-7 | 65.0 | 12.5 | 49.7 | 1.27 |
| consensus_gap+sharp_gap | early | <1k bets | 19-19 | 50.0 | -5.3 | 2.2 | -0.29 |
| money_level+rlm_ratio | early | <1k bets | 2-6 | 25.0 | -20.0 | -48.4 | 0.28 |
| follow_move+pin_move | early | <1k bets | 4-7 | 36.4 | -10.7 | -29.9 | 0.55 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.4 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.2 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 8.0 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.4 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 8.0 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 5-5 | 50.0 | 0.8 | -4.1 | -0.3 |
| consensus_gap+pin_move | early | <1k bets | 2-2 | 50.0 | -6.1 | -3.5 | 0.47 |
| consensus_gap+pin_value | early | <1k bets | 10-3 | 76.9 | 27.8 | 45.4 | -0.15 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -14.3 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -4.4 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 4-10 | 28.6 | -22.2 | -44.8 | 0.73 |
| money_moving+pin_value | early | <1k bets | 3-2 | 60.0 | 6.6 | 15.4 | 1.14 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -35.4 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.8 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+sharp_gap | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_move+sharp_gap | early | <1k bets | 0-3 | 0.0 | -45.3 | -100.0 | 1.0 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.7 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.7 | 326.7 | 1.33 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 2.5 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 0-4 | 0.0 | -47.4 | -100.0 | 0.5 |
| follow_move+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 19.1 | 23.0 | 1.12 |
| money_level+money_moving | early | pin $1-2k | 0-3 | 0.0 | -56.4 | -100.0 | 1.07 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -35.1 | -57.8 | -0.19 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -56.1 | -100.0 | 1.05 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 3-1 | 75.0 | 27.6 | 39.3 | -0.5 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -27.6 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| follow_move+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -69.1 | -100.0 | 0.75 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| consensus_gap+follow_move | early | pin $1-2k | 2-1 | 66.7 | 23.0 | 55.3 | 0.6 |
| follow_move+pin_move | early | pin $1-2k | 1-2 | 33.3 | -14.9 | -35.2 | -0.33 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 2-1 | 66.7 | -2.4 | -1.6 | -1.83 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-1 | 66.7 | -2.4 | -1.6 | -1.83 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 1-0 | 100.0 | 69.1 | 160.0 | 0.3 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 55.3 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 0.9 |
| follow_move+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -13.4 | -35.9 | 0.89 |
| follow_move+pin_value | early | pin limit <$1k | 5-3 | 62.5 | 13.5 | 19.9 | -0.38 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.2 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-1 | 66.7 | 14.9 | 28.7 | 0.33 |
| consensus_gap+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 27.8 | 48.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 5-2 | 71.4 | 25.6 | 41.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -14.2 | -36.4 | 0.33 |
| follow_move+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 13.0 | 14.1 | -0.19 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -28.2 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 15.0 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 2.5 | -4.5 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.2 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 4-7 | 36.4 | -15.1 | -29.8 | 0.93 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -47.5 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 52.5 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 4-3 | 57.1 | 12.2 | 14.1 | -0.33 |
| follow_move+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 30.2 | 37.6 | -0.43 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 52.8 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 30.2 | 37.6 | -0.43 |
| money_level+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 16.0 | 24.3 | 0.25 |
| money_moving+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 51.2 | 91.0 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.8 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 52.5 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -1.2 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 30.2 | 37.6 | -0.43 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -45.3 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 2.5 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -47.5 | -100.0 | 1.0 |
