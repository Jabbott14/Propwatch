# CBB scorecard

Generated 2026-12-06 08:15 UTC. 1418 graded games (38 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 734 on or after it (forward).**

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
sample ran **46.9% favourites** (n=1417) and **50.1% overs** (n=1418) and **71.0% moneyline favourites** (n=1274).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=734 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 36-48 | 42.9 | 39.0 | 3.9 | +17.48 | 20.8 | 0.71 | 45.2 | DROP: below break-even |
| pin_move | both | 16-26 | 38.1 | 51.0 | -12.9 | -10.41 | -24.8 | 0.37 | 45.2 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 671-611 | 52.3 | 49.5 | 2.8 | +1.33 | 0.1 | 0.07 | 38.4 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 40.2 | 3.1 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 108-78 | 58.1 | 57.5 | 0.5 | -13.43 | -7.2 | -0.39 | 34.9 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 84-79 | 51.5 | 49.4 | 2.2 | +13.63 | 8.4 | 0.12 | 43.6 | no edge shown yet |
| money_moving | both | 70-55 | 56.0 | 49.1 | 6.9 | +25.34 | 20.3 | 0.35 | 46.4 | no edge shown yet |
| pin_value | both | 33-33 | 50.0 | 49.7 | 0.3 | -3.71 | -5.6 | 0.14 | 39.4 | no edge shown yet |
| consensus_gap | both | 356-324 | 52.4 | 52.1 | 0.3 | -27.2 | -4.0 | 0.47 | 46.6 | no edge shown yet |
| follow_move+money_level | both | 42-22 | 65.6 | 57.8 | 7.8 | -0.4 | -0.6 | 0.02 | 37.5 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 37-32 | 53.6 | 47.5 | 6.1 | +19.9 | 28.8 | 0.45 | 44.9 | no edge shown yet |
| money_level+sharp_gap | both | 59-44 | 57.3 | 55.0 | 2.3 | -4.91 | -4.8 | -0.24 | 37.9 | no edge shown yet |
| follow_move+money_moving | both | 31-26 | 54.4 | 48.0 | 6.4 | +21.33 | 37.4 | 0.5 | 43.9 | no edge shown yet |
| money_level+money_moving | both | 37-21 | 63.8 | 55.1 | 8.7 | +3.68 | 6.4 | 0.12 | 41.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 36-21 | 63.2 | 62.1 | 1.0 | -2.26 | -4.0 | -0.54 | 29.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 36-48 | 42.9 | 39.0 | 3.9 | +17.48 | 20.8 | 0.71 | 45.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 40.2 | 3.1 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 38.1 | 8.0 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 13-17 | 43.3 | 39.0 | 4.3 | +19.01 | 63.4 | 0.54 | 46.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 40.2 | 3.1 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 54-34 | 61.4 | 54.2 | 7.1 | +14.23 | 16.2 | 1.0 | 54.5 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 14-16 | 46.7 | 41.0 | 5.7 | +20.85 | 69.5 | 0.77 | 46.7 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 38.7 | 16.3 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 45-35 | 56.2 | 47.2 | 9.0 | +28.34 | 35.4 | 0.5 | 48.8 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.3 | 12.0 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 22-21 | 51.2 | 54.9 | -3.8 | +0.57 | 1.3 | -0.26 | 37.2 | no edge shown yet |
| money_level+rlm_ratio | both | 4-7 | 36.4 | 45.0 | -8.6 | -3.01 | -27.4 | 1.05 | 72.7 | keep collecting (11/30) |
| follow_move+pin_move | both | 7-13 | 35.0 | 47.8 | -12.8 | -4.92 | -24.6 | 0.5 | 45.0 | keep collecting (20/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 38.4 | 21.6 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 40.3 | -15.3 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 38.4 | 21.6 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 8-7 | 53.3 | 50.0 | 3.3 | +0.32 | 2.1 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 4-3 | 57.1 | 55.5 | 1.6 | +0.36 | 5.2 | -0.3 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 14-7 | 66.7 | 48.2 | 18.5 | +5.27 | 25.1 | 0.07 | 38.1 | keep collecting (21/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.4 | -13.1 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.0 | 4.2 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-12 | 36.8 | 50.2 | -13.4 | -5.63 | -29.6 | 0.33 | 42.1 | keep collecting (19/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.1 | 18.3 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.0 | -20.7 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 40.3 | 59.7 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 40.7 | -40.7 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 40.5 | 34.5 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.6 | 0.4 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 40.3 | -40.3 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 21-35 | 37.5 | 33.6 | 3.9 | +16.75 | 29.9 | 0.74 | 41.1 | DROP: below break-even |
| rlm_quiet | total | 15-13 | 53.6 | 49.6 | 4.0 | +0.72 | 2.6 | 0.64 | 53.6 | keep collecting (28/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.4 | -23.0 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 48.6 | -23.6 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-11 | 47.6 | 50.0 | -2.4 | -1.82 | -8.7 | 0.29 | 47.6 | keep collecting (21/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.9 | 2.4 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 49.6 | 17.1 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 254-211 | 54.6 | 48.2 | 6.4 | +17.51 | 3.8 | -0.09 | 39.4 | no edge shown yet |
| follow_move | spread | 175-169 | 50.9 | 50.6 | 0.3 | -6.16 | -1.8 | 0.02 | 30.2 | no edge shown yet |
| follow_move | total | 242-231 | 51.2 | 50.0 | 1.2 | -10.02 | -2.1 | 0.25 | 43.3 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 34.2 | 0.5 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 49.6 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 63-41 | 60.6 | 63.2 | -2.6 | -17.29 | -16.6 | -0.5 | 34.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-36 | 55.0 | 50.3 | 4.7 | +3.92 | 4.9 | -0.3 | 35.0 | no edge shown yet |
| sharp_gap | moneyline | 43-47 | 47.8 | 48.7 | -1.0 | +8.39 | 9.3 | -0.17 | 43.3 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 54.1 | -54.1 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 41-30 | 57.7 | 50.0 | 7.7 | +7.24 | 10.2 | 0.42 | 42.3 | no edge shown yet |
| money_moving | moneyline | 34-32 | 51.5 | 48.3 | 3.2 | +15.52 | 23.5 | 0.41 | 51.5 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 54.1 | -54.1 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 36-21 | 63.2 | 49.9 | 13.2 | +11.81 | 20.7 | 0.19 | 38.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.4 | -56.4 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-17 | 46.9 | 48.7 | -1.8 | -4.01 | -12.5 | 0.28 | 37.5 | no edge shown yet |
| pin_value | total | 18-13 | 58.1 | 50.1 | 7.9 | +3.3 | 10.6 | -0.26 | 35.5 | no edge shown yet |
| consensus_gap | moneyline | 166-166 | 50.0 | 54.8 | -4.8 | -37.3 | -11.2 | 0.43 | 46.7 | no edge shown yet |
| consensus_gap | spread | 79-57 | 58.1 | 48.7 | 9.4 | +11.03 | 8.1 | 0.34 | 41.2 | no edge shown yet |
| consensus_gap | total | 111-101 | 52.4 | 50.0 | 2.4 | -0.92 | -0.4 | 0.6 | 50.0 | no edge shown yet |
| consensus_gap+money_level | moneyline | 30-16 | 65.2 | 64.9 | 0.3 | -2.64 | -5.7 | -0.61 | 32.6 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-35 | 37.5 | 33.6 | 3.9 | +16.75 | 29.9 | 0.74 | 41.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-15 | 34.8 | 34.2 | 0.5 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 17-18 | 48.6 | 45.1 | 3.5 | +15.68 | 44.8 | -0.01 | 34.3 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-11 | 38.9 | 33.0 | 5.8 | +19.56 | 108.7 | 0.04 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 7-12 | 36.8 | 32.9 | 3.9 | +18.56 | 97.7 | 0.32 | 42.1 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 8-15 | 34.8 | 34.2 | 0.5 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 31-17 | 64.6 | 57.9 | 6.6 | +10.51 | 21.9 | 0.7 | 43.8 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | moneyline | 10-6 | 62.5 | 54.8 | 7.7 | +7.95 | 49.7 | 1.19 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 17-14 | 54.8 | 56.8 | -1.9 | +3.1 | 10.0 | -0.39 | 38.7 | no edge shown yet |
| money_level+money_moving | moneyline | 18-11 | 62.1 | 59.9 | 2.2 | -3.55 | -12.2 | 0.27 | 44.8 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 31-25 | 55.4 | 58.9 | -3.5 | -11.29 | -20.2 | -0.59 | 35.7 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 20-22 | 47.6 | 44.5 | 3.1 | +18.61 | 44.3 | 0.63 | 57.1 | no edge shown yet |
| follow_move+money_level | moneyline | 24-10 | 70.6 | 64.6 | 6.0 | -4.81 | -14.1 | -0.37 | 26.5 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 17-15 | 53.1 | 46.4 | 6.7 | +19.56 | 61.1 | 0.32 | 40.6 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 36.6 | 3.4 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 33.6 | 16.4 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 38.6 | -18.6 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.9 | 2.4 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.9 | 2.4 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.9 | 35.7 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 40.5 | 34.5 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 40.5 | -15.5 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 1-1 | 50.0 | 69.1 | -19.1 | -0.33 | -16.6 | 0.45 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 30.9 | 69.1 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 54.1 | -54.1 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 1-5 | 16.7 | 47.3 | -30.6 | -4.17 | -69.5 | 0.5 | 33.3 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 7-2 | 77.8 | 47.7 | 30.0 | +3.91 | 43.4 | 0.22 | 33.3 | keep collecting (9/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.2 | -29.2 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.2 | -9.2 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 45.9 | 54.1 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.2 | 10.5 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 20-13 | 60.6 | 49.9 | 10.7 | +5.23 | 15.8 | 0.79 | 54.5 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.2 | 10.6 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 14-10 | 58.3 | 49.8 | 8.5 | +2.77 | 11.6 | 0.54 | 45.8 | keep collecting (24/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.3 | 17.6 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 15-13 | 53.6 | 49.6 | 4.0 | +0.72 | 2.6 | 0.64 | 53.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 49.6 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.6 | 12.9 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 49.6 | 5.0 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 49.6 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 6-4 | 60.0 | 49.6 | 10.4 | +1.5 | 15.0 | 0.4 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.6 | 30.4 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 49.9 | -4.4 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 49.8 | 10.2 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.3 | 4.2 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-7 | 41.7 | 50.1 | -8.5 | -2.53 | -21.1 | 0.08 | 33.3 | keep collecting (12/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.6 | 17.1 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.6 | 17.1 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.6 | 10.4 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.5 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-4 | 63.6 | 50.2 | 13.5 | +2.37 | 21.5 | -0.45 | 36.4 | keep collecting (11/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 50.4 | -25.4 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.3 | 16.4 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-6 | 50.0 | 50.1 | -0.1 | -0.46 | -3.8 | 0.08 | 41.7 | keep collecting (12/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.8 | 21.6 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.8 | 50.2 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.2 | -0.2 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 50.4 | -50.4 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 306-428 | 41.7 | 42.3 | -0.6 | -44.01 | -6.0 |  |  | DROP: below break-even |
| pin_move | both | 576-572 | 50.2 | 49.4 | 0.8 | -1.15 | -0.1 |  |  | DROP: below break-even |
| money_delta | both | 311-370 | 45.7 | 43.7 | 2.0 | -1.55 | -0.2 |  |  | DROP: below break-even |
| pin_rlm | both | 148-192 | 43.5 | 41.5 | 2.1 | -1.43 | -0.4 |  |  | DROP: below break-even |
| follow_move | both | 884-909 | 49.3 | 49.5 | -0.2 | -97.16 | -5.4 |  |  | DROP: below break-even |
| rlm_ratio | both | 216-290 | 42.7 | 42.0 | 0.7 | -19.97 | -3.9 |  |  | DROP: below break-even |
| money_level | both | 1125-905 | 55.4 | 55.0 | 0.5 | -121.4 | -6.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 906-1030 | 46.8 | 47.8 | -1.0 | -143.69 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 919-1021 | 47.4 | 48.0 | -0.6 | -127.64 | -6.6 |  |  | DROP: below break-even |
| pin_value | both | 397-370 | 51.8 | 49.4 | 2.3 | +10.16 | 1.3 |  |  | no edge shown yet |
| consensus_gap | both | 342-276 | 55.3 | 54.0 | 1.4 | -16.71 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 421-437 | 49.1 | 49.2 | -0.2 | -17.04 | -2.0 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 230-301 | 43.3 | 42.3 | 1.0 | -7.88 | -1.5 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 230-300 | 43.4 | 42.3 | 1.1 | -6.88 | -1.3 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 893-1006 | 47.0 | 47.8 | -0.8 | -127.96 | -6.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 234-136 | 63.2 | 60.0 | 3.3 | -3.09 | -0.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 306-428 | 41.7 | 42.3 | -0.6 | -44.01 | -6.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 159-190 | 45.6 | 43.3 | 2.3 | +14.9 | 4.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 112-79 | 58.6 | 54.6 | 4.0 | +0.12 | 0.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 439-352 | 55.5 | 55.4 | 0.1 | -46.48 | -5.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 583-537 | 52.1 | 52.3 | -0.2 | -76.62 | -6.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 572-538 | 51.5 | 52.1 | -0.6 | -83.59 | -7.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 133-134 | 49.8 | 51.0 | -1.1 | -10.43 | -3.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 89-68 | 56.7 | 52.6 | 4.1 | +11.85 | 7.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 105-97 | 52.0 | 48.9 | 3.1 | +9.2 | 4.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 133-138 | 49.1 | 50.6 | -1.5 | -13.3 | -4.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 462-522 | 47.0 | 47.7 | -0.7 | -58.47 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 140-115 | 54.9 | 50.3 | 4.6 | +19.61 | 7.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 457-524 | 46.6 | 47.5 | -1.0 | -61.27 | -6.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 267-250 | 51.6 | 53.4 | -1.7 | -34.92 | -6.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 190-186 | 50.5 | 50.2 | 0.3 | -20.78 | -5.5 |  |  | no edge shown yet |
| money_moving+pin_move | both | 301-326 | 48.0 | 47.8 | 0.2 | -7.75 | -1.2 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 183-176 | 51.0 | 49.1 | 1.9 | +3.44 | 1.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 174-167 | 51.0 | 50.2 | 0.8 | -12.39 | -3.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 296-332 | 47.1 | 47.6 | -0.5 | -16.18 | -2.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 181-180 | 50.1 | 49.2 | 1.0 | -2.37 | -0.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 158-212 | 42.7 | 43.7 | -1.0 | -30.67 | -8.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 103-126 | 45.0 | 44.5 | 0.5 | -5.95 | -2.6 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 93-148 | 38.6 | 41.2 | -2.6 | -27.76 | -11.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 216-290 | 42.7 | 42.0 | 0.7 | -19.97 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 171-243 | 41.3 | 41.5 | -0.2 | -16.38 | -4.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 213-283 | 42.9 | 42.0 | 0.9 | -16.55 | -3.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 137-211 | 39.4 | 40.3 | -0.9 | -16.43 | -4.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 170-245 | 41.0 | 41.5 | -0.5 | -19.19 | -4.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 216-290 | 42.7 | 42.0 | 0.7 | -19.97 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 69-72 | 48.9 | 46.8 | 2.1 | -4.09 | -2.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-34 | 38.2 | 41.6 | -3.4 | -13.13 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 22-21 | 51.2 | 41.3 | 9.9 | +1.09 | 2.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 107-154 | 41.0 | 41.3 | -0.3 | -20.32 | -7.8 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-20 | 45.9 | 42.3 | 3.7 | -2.18 | -5.9 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 35-35 | 50.0 | 46.4 | 3.6 | -1.81 | -2.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 147-185 | 44.3 | 41.5 | 2.7 | +4.62 | 1.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 148-192 | 43.5 | 41.5 | 2.1 | -1.43 | -0.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 59-63 | 48.4 | 46.1 | 2.2 | -6.99 | -5.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 33-31 | 51.6 | 41.2 | 10.3 | +19.0 | 29.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 124-151 | 45.1 | 41.8 | 3.3 | +11.04 | 4.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 76-108 | 41.3 | 40.8 | 0.5 | -11.55 | -6.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 143-154 | 48.1 | 42.9 | 5.3 | +30.07 | 10.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 126-140 | 47.4 | 43.1 | 4.3 | +21.81 | 8.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 80-115 | 41.0 | 40.0 | 1.0 | +4.83 | 2.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 124-151 | 45.1 | 41.8 | 3.3 | +11.04 | 4.0 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 67-44 | 60.4 | 47.6 | 12.8 | +30.68 | 27.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 44-41 | 51.8 | 49.4 | 2.3 | +9.05 | 10.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 34-25 | 57.6 | 49.2 | 8.4 | +6.0 | 10.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 36-31 | 53.7 | 48.0 | 5.7 | +1.85 | 2.8 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 96-214 | 31.0 | 31.4 | -0.4 | -24.5 | -7.9 |  |  | DROP: below break-even |
| rlm_quiet | spread | 63-58 | 52.1 | 51.9 | 0.1 | +0.59 | 0.5 |  |  | no edge shown yet |
| rlm_quiet | total | 147-156 | 48.5 | 49.6 | -1.1 | -20.1 | -6.6 |  |  | no edge shown yet |
| pin_move | moneyline | 153-154 | 49.8 | 46.8 | 3.0 | +30.95 | 10.1 |  |  | no edge shown yet |
| pin_move | spread | 211-199 | 51.5 | 50.7 | 0.7 | -6.56 | -1.6 |  |  | no edge shown yet |
| pin_move | total | 212-219 | 49.2 | 49.9 | -0.7 | -25.54 | -5.9 |  |  | no edge shown yet |
| money_delta | moneyline | 81-165 | 32.9 | 32.6 | 0.3 | -7.01 | -2.8 |  |  | DROP: below break-even |
| money_delta | spread | 81-85 | 48.8 | 50.4 | -1.6 | -11.33 | -6.8 |  |  | no edge shown yet |
| money_delta | total | 149-120 | 55.4 | 49.7 | 5.7 | +16.79 | 6.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 48-112 | 30.0 | 32.1 | -2.1 | -13.11 | -8.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 24-16 | 60.0 | 50.2 | 9.8 | +5.77 | 14.4 |  |  | no edge shown yet |
| pin_rlm | total | 76-64 | 54.3 | 49.6 | 4.6 | +5.91 | 4.2 |  |  | no edge shown yet |
| follow_move | moneyline | 307-332 | 48.0 | 48.1 | -0.1 | -48.86 | -7.6 |  |  | DROP: below break-even |
| follow_move | spread | 258-255 | 50.3 | 50.7 | -0.4 | -17.86 | -3.5 |  |  | no edge shown yet |
| follow_move | total | 319-322 | 49.8 | 49.9 | -0.1 | -30.44 | -4.7 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 64-155 | 29.2 | 31.8 | -2.6 | -24.33 | -11.1 |  |  | DROP: below break-even |
| rlm_ratio | spread | 30-29 | 50.8 | 50.3 | 0.5 | -1.69 | -2.9 |  |  | no edge shown yet |
| rlm_ratio | total | 122-106 | 53.5 | 49.7 | 3.8 | +6.04 | 2.6 |  |  | no edge shown yet |
| money_level | moneyline | 458-229 | 66.7 | 65.1 | 1.6 | -45.39 | -6.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 313-300 | 51.1 | 49.2 | 1.9 | -18.4 | -3.0 |  |  | no edge shown yet |
| money_level | total | 354-376 | 48.5 | 50.3 | -1.8 | -57.61 | -7.9 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 258-377 | 40.6 | 43.8 | -3.2 | -77.48 | -12.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 296-311 | 48.8 | 49.5 | -0.7 | -44.56 | -7.3 |  |  | DROP: below break-even |
| sharp_gap | total | 352-342 | 50.7 | 50.0 | 0.8 | -21.64 | -3.1 |  |  | no edge shown yet |
| money_moving | moneyline | 266-366 | 42.1 | 44.3 | -2.2 | -63.87 | -10.1 |  |  | DROP: below break-even |
| money_moving | spread | 296-311 | 48.8 | 49.5 | -0.7 | -44.56 | -7.3 |  |  | DROP: below break-even |
| money_moving | total | 357-344 | 50.9 | 50.0 | 1.0 | -19.21 | -2.7 |  |  | no edge shown yet |
| pin_value | moneyline | 18-35 | 34.0 | 41.0 | -7.0 | +9.89 | 18.7 |  |  | DROP: below break-even |
| pin_value | spread | 179-155 | 53.6 | 50.1 | 3.5 | +0.44 | 0.1 |  |  | no edge shown yet |
| pin_value | total | 200-180 | 52.6 | 50.1 | 2.6 | -0.17 | -0.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 187-146 | 56.2 | 57.5 | -1.3 | -22.85 | -6.9 |  |  | no edge shown yet |
| consensus_gap | spread | 68-57 | 54.4 | 49.6 | 4.8 | +1.55 | 1.2 |  |  | no edge shown yet |
| consensus_gap | total | 87-73 | 54.4 | 50.1 | 4.3 | +4.59 | 2.9 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 151-68 | 68.9 | 67.0 | 2.0 | -7.53 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 122-130 | 48.4 | 46.5 | 1.9 | +15.92 | 6.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 96-214 | 31.0 | 31.4 | -0.4 | -24.5 | -7.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 53-79 | 40.2 | 31.5 | 8.6 | +27.77 | 21.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 61-46 | 57.0 | 58.0 | -1.0 | -11.94 | -11.2 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 184-101 | 64.6 | 64.7 | -0.1 | -27.14 | -9.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 250-359 | 41.1 | 43.8 | -2.7 | -63.13 | -10.4 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 136-200 | 40.5 | 43.1 | -2.6 | -33.85 | -10.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 130-201 | 39.3 | 42.6 | -3.3 | -36.6 | -11.1 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 168-118 | 58.7 | 60.0 | -1.3 | -30.83 | -10.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 161-121 | 57.1 | 59.6 | -2.5 | -36.31 | -12.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 64-155 | 29.2 | 31.8 | -2.6 | -24.33 | -11.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 54-133 | 28.9 | 31.1 | -2.3 | -14.01 | -7.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 63-151 | 29.4 | 31.8 | -2.4 | -22.05 | -10.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 48-127 | 27.4 | 30.9 | -3.5 | -14.39 | -8.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 54-133 | 28.9 | 31.1 | -2.3 | -13.87 | -7.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 64-155 | 29.2 | 31.8 | -2.6 | -24.33 | -11.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 60-71 | 45.8 | 52.2 | -6.4 | -11.77 | -9.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 5-22 | 18.5 | 32.3 | -13.8 | -15.52 | -57.5 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 5-15 | 25.0 | 30.9 | -5.9 | -8.04 | -40.2 |  |  | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 60-74 | 44.8 | 51.4 | -6.6 | -13.64 | -10.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-11 | 35.3 | 33.2 | 2.1 | -2.94 | -17.3 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | moneyline | 9-13 | 40.9 | 39.6 | 1.3 | -3.66 | -16.6 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | moneyline | 48-107 | 31.0 | 32.2 | -1.2 | -8.11 | -5.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 48-112 | 30.0 | 32.1 | -2.1 | -13.11 | -8.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 9-14 | 39.1 | 40.9 | -1.7 | +7.97 | 34.6 |  |  | keep collecting (23/30) |
| money_level+rlm_ratio | moneyline | 12-22 | 35.3 | 36.5 | -1.2 | -8.77 | -25.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 40-22 | 64.5 | 56.2 | 8.4 | +14.67 | 23.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 73-51 | 58.9 | 63.5 | -4.7 | -10.93 | -8.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | moneyline | 12-22 | 35.3 | 33.2 | 2.1 | +9.27 | 27.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 45-100 | 31.0 | 33.6 | -2.5 | -22.5 | -15.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 41-83 | 33.1 | 32.2 | 0.9 | +2.7 | 2.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 73-155 | 32.0 | 32.3 | -0.2 | -5.41 | -2.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 28-49 | 36.4 | 33.4 | 3.0 | +2.47 | 3.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 27-70 | 27.8 | 32.5 | -4.7 | -18.63 | -19.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 33-82 | 28.7 | 31.3 | -2.6 | -17.21 | -15.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 35-93 | 27.3 | 32.4 | -5.1 | -25.59 | -20.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 73-155 | 32.0 | 32.3 | -0.2 | -5.41 | -2.4 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 68-93 | 42.2 | 41.4 | 0.9 | +14.06 | 8.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 43-74 | 36.8 | 32.2 | 4.5 | +18.39 | 15.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 37-65 | 36.3 | 32.4 | 3.9 | +15.27 | 15.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 65-97 | 40.1 | 40.6 | -0.5 | +9.41 | 5.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 31-70 | 30.7 | 30.9 | -0.2 | +4.82 | 4.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 41-83 | 33.1 | 32.2 | 0.9 | +2.7 | 2.2 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +9.32 | 116.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | moneyline | 2-2 | 50.0 | 30.9 | 19.1 | +9.98 | 249.5 |  |  | keep collecting (4/30) |
| money_delta+money_level | moneyline | 17-19 | 47.2 | 38.3 | 8.9 | +1.7 | 4.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 6-10 | 37.5 | 59.5 | -22.0 | -6.36 | -39.8 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 6-11 | 35.3 | 46.6 | -11.3 | -5.39 | -31.7 |  |  | keep collecting (17/30) |
| money_delta+pin_value | moneyline | 5-9 | 35.7 | 30.9 | 4.8 | +9.98 | 71.3 |  |  | keep collecting (14/30) |
| money_moving+pin_value | moneyline | 8-16 | 33.3 | 38.9 | -5.5 | +8.63 | 36.0 |  |  | keep collecting (24/30) |
| pin_value+sharp_gap | moneyline | 8-18 | 30.8 | 41.2 | -10.4 | +6.63 | 25.5 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | moneyline | 1-6 | 14.3 | 30.9 | -16.6 | -4.62 | -66.0 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | moneyline | 1-1 | 50.0 | 30.9 | 19.1 | +0.38 | 19.0 |  |  | keep collecting (2/30) |
| follow_move+pin_move | spread | 139-138 | 50.2 | 50.9 | -0.7 | -10.27 | -3.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 296-311 | 48.8 | 49.5 | -0.7 | -44.56 | -7.3 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 63-58 | 52.1 | 51.9 | 0.1 | +0.59 | 0.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 231-232 | 49.9 | 49.1 | 0.8 | -24.4 | -5.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 231-232 | 49.9 | 49.1 | 0.8 | -24.4 | -5.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 34-37 | 47.9 | 52.2 | -4.4 | -5.33 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 48-43 | 52.7 | 49.8 | 3.0 | -1.55 | -1.7 |  |  | no edge shown yet |
| follow_move+money_level | spread | 113-101 | 52.8 | 50.2 | 2.6 | +2.28 | 1.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 119-120 | 49.8 | 50.4 | -0.6 | -11.58 | -4.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 119-120 | 49.8 | 50.4 | -0.6 | -11.58 | -4.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 99-88 | 52.9 | 50.1 | 2.9 | +1.31 | 0.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 104-102 | 50.5 | 50.2 | 0.3 | -8.43 | -4.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 104-102 | 50.5 | 50.2 | 0.3 | -8.43 | -4.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 25-22 | 53.2 | 49.6 | 3.6 | +0.58 | 1.2 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 49-55 | 47.1 | 50.2 | -3.0 | -10.62 | -10.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 49-55 | 47.1 | 50.2 | -3.0 | -10.62 | -10.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 30-28 | 51.7 | 48.9 | 2.9 | -2.26 | -3.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 27-28 | 49.1 | 49.3 | -0.2 | -4.76 | -8.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 27-28 | 49.1 | 49.3 | -0.2 | -4.76 | -8.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 80-73 | 52.3 | 49.2 | 3.1 | -3.98 | -2.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 77-81 | 48.7 | 49.5 | -0.8 | -14.38 | -9.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 77-81 | 48.7 | 49.5 | -0.8 | -14.38 | -9.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 35-38 | 47.9 | 51.3 | -3.3 | -5.83 | -8.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 30-29 | 50.8 | 50.3 | 0.5 | -1.69 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 11-11 | 50.0 | 50.7 | -0.7 | -0.86 | -3.9 |  |  | keep collecting (22/30) |
| money_moving+rlm_ratio | spread | 30-29 | 50.8 | 50.3 | 0.5 | -1.69 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 30-29 | 50.8 | 50.3 | 0.5 | -1.69 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 55-37 | 59.8 | 50.9 | 8.9 | +11.29 | 12.3 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 80-68 | 54.1 | 50.9 | 3.1 | +1.72 | 1.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 21-22 | 48.8 | 50.5 | -1.6 | -3.76 | -8.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-9 | 65.4 | 50.6 | 14.8 | +5.76 | 22.1 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 4-2 | 66.7 | 54.1 | 12.6 | +1.51 | 25.2 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | spread | 10-9 | 52.6 | 52.8 | -0.2 | -0.16 | -0.8 |  |  | keep collecting (19/30) |
| money_delta+rlm_quiet | spread | 14-21 | 40.0 | 51.8 | -11.8 | -7.99 | -22.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 19-22 | 46.3 | 51.5 | -5.2 | -4.71 | -11.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.4 | 2.0 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 19-22 | 46.3 | 51.5 | -5.2 | -4.71 | -11.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 7-5 | 58.3 | 51.4 | 7.0 | +1.13 | 9.4 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 27-27 | 50.0 | 51.1 | -1.1 | -2.53 | -4.7 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 27-15 | 64.3 | 50.4 | 13.9 | +8.95 | 21.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_rlm | spread | 24-16 | 60.0 | 50.2 | 9.8 | +5.77 | 14.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 24-16 | 60.0 | 50.2 | 9.8 | +5.77 | 14.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 12-6 | 66.7 | 50.9 | 15.8 | +4.58 | 25.5 |  |  | keep collecting (18/30) |
| pin_rlm+sharp_gap | spread | 24-16 | 60.0 | 50.2 | 9.8 | +5.77 | 14.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 52.5 | 27.5 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 18-17 | 51.4 | 49.9 | 1.5 | -0.56 | -1.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 20-15 | 57.1 | 49.9 | 7.3 | +3.16 | 9.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 8-3 | 72.7 | 50.4 | 22.4 | +4.03 | 36.7 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | spread | 16-11 | 59.3 | 49.8 | 9.4 | +3.69 | 13.7 |  |  | keep collecting (27/30) |
| money_delta+pin_rlm | spread | 12-7 | 63.2 | 51.5 | 11.7 | +4.03 | 21.2 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 50.5 | 16.2 | +2.48 | 27.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 16-11 | 59.3 | 49.8 | 9.4 | +3.69 | 13.7 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | spread | 12-9 | 57.1 | 49.4 | 7.7 | +1.95 | 9.3 |  |  | keep collecting (21/30) |
| consensus_gap+pin_rlm | spread | 5-4 | 55.6 | 50.5 | 5.1 | +0.34 | 3.7 |  |  | keep collecting (9/30) |
| money_delta+money_moving | total | 108-91 | 54.3 | 49.7 | 4.6 | +8.15 | 4.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 108-90 | 54.5 | 49.7 | 4.9 | +9.15 | 4.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 347-336 | 50.8 | 50.0 | 0.9 | -20.26 | -3.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 147-156 | 48.5 | 49.6 | -1.1 | -20.1 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 34-24 | 58.6 | 50.0 | 8.6 | +6.3 | 10.9 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 53-40 | 57.0 | 50.4 | 6.6 | +6.7 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 46-35 | 56.8 | 50.1 | 6.7 | +6.09 | 7.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 28-24 | 53.8 | 50.1 | 3.8 | +0.94 | 1.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 48-40 | 54.5 | 50.1 | 4.5 | +2.78 | 3.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 46-36 | 56.1 | 50.1 | 6.0 | +5.09 | 6.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 142-150 | 48.6 | 50.2 | -1.6 | -21.62 | -7.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 207-202 | 50.6 | 49.9 | 0.7 | -13.04 | -3.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 160-169 | 48.6 | 49.9 | -1.3 | -22.7 | -6.9 |  |  | no edge shown yet |
| follow_move+pin_value | total | 81-74 | 52.3 | 50.0 | 2.3 | -1.0 | -0.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 208-203 | 50.6 | 49.9 | 0.7 | -13.1 | -3.2 |  |  | no edge shown yet |
| money_level+money_moving | total | 184-187 | 49.6 | 50.2 | -0.6 | -21.39 | -5.8 |  |  | no edge shown yet |
| money_level+pin_move | total | 95-111 | 46.1 | 50.2 | -4.1 | -25.3 | -12.3 |  |  | DROP: below break-even |
| money_level+pin_value | total | 104-103 | 50.2 | 50.3 | -0.1 | -10.44 | -5.0 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 180-185 | 49.3 | 50.2 | -0.9 | -22.87 | -6.3 |  |  | no edge shown yet |
| money_moving+pin_move | total | 129-131 | 49.6 | 49.9 | -0.3 | -13.38 | -5.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 98-79 | 55.4 | 50.0 | 5.3 | +9.19 | 5.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 88-88 | 50.0 | 50.0 | 0.0 | -8.72 | -5.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 127-133 | 48.8 | 49.9 | -1.1 | -17.16 | -6.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 96-81 | 54.2 | 50.0 | 4.2 | +5.37 | 3.0 |  |  | no edge shown yet |
| follow_move+money_delta | total | 78-74 | 51.3 | 49.7 | 1.7 | -2.34 | -1.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 48-50 | 49.0 | 49.6 | -0.7 | -5.89 | -6.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 46-45 | 50.5 | 49.6 | 1.0 | -2.56 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 72-74 | 49.3 | 49.6 | -0.3 | -7.54 | -5.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 122-106 | 53.5 | 49.7 | 3.8 | +6.04 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 61-50 | 55.0 | 49.6 | 5.3 | +6.13 | 5.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 98-88 | 52.7 | 49.6 | 3.1 | +2.35 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 120-103 | 53.8 | 49.7 | 4.1 | +7.18 | 3.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 81-77 | 51.3 | 49.6 | 1.6 | -2.28 | -1.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 97-90 | 51.9 | 49.6 | 2.2 | -0.6 | -0.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 122-106 | 53.5 | 49.7 | 3.8 | +6.04 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 14-4 | 77.8 | 49.7 | 28.1 | +8.6 | 47.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.6 | 4.9 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 13-5 | 72.2 | 49.7 | 22.5 | +6.69 | 37.2 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 35-20 | 63.6 | 49.7 | 13.9 | +11.75 | 21.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 32-30 | 51.6 | 49.6 | 2.0 | -0.77 | -1.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 25-21 | 54.3 | 49.7 | 4.6 | +1.59 | 3.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 67-57 | 54.0 | 49.6 | 4.4 | +4.64 | 3.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 27-31 | 46.6 | 49.8 | -3.3 | -6.37 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 37-31 | 54.4 | 49.6 | 4.8 | +3.05 | 4.5 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 14-13 | 51.9 | 49.7 | 2.2 | -0.1 | -0.4 |  |  | keep collecting (27/30) |
| money_level+rlm_ratio | total | 29-24 | 54.7 | 49.8 | 4.9 | +2.33 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 75-62 | 54.7 | 49.6 | 5.1 | +6.96 | 5.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 76-64 | 54.3 | 49.6 | 4.6 | +5.91 | 4.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 69-60 | 53.5 | 49.7 | 3.8 | +3.38 | 2.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 67-57 | 54.0 | 49.6 | 4.4 | +4.64 | 3.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 76-64 | 54.3 | 49.6 | 4.6 | +5.91 | 4.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 43-42 | 50.6 | 49.6 | 1.0 | -2.46 | -2.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.7 | 4.9 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 23-19 | 54.8 | 49.6 | 5.1 | +1.89 | 4.5 |  |  | no edge shown yet |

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
| rlm_quiet | both | 66-84 | 44.0 | 37.6 | 6.4 | +28.07 | 18.7 | 0.48 | 44.7 | DROP: below break-even |
| pin_move | both | 21-35 | 37.5 | 50.5 | -13.0 | -15.51 | -27.7 | 0.33 | 46.4 | DROP: below break-even |
| money_delta | both | 14-12 | 53.8 | 40.3 | 13.6 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1145-1013 | 53.1 | 50.5 | 2.5 | -43.14 | -2.0 | 0.12 | 39.9 | no edge shown yet |
| rlm_ratio | both | 45-38 | 54.2 | 39.5 | 14.7 | +38.63 | 46.5 | 0.44 | 53.0 | no edge shown yet |
| money_level | both | 277-187 | 59.7 | 58.1 | 1.6 | -24.76 | -5.3 | -0.23 | 37.5 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 227-199 | 53.3 | 48.8 | 4.5 | +32.72 | 7.7 | 0.22 | 43.4 | no edge shown yet |
| money_moving | both | 172-135 | 56.0 | 50.3 | 5.8 | +26.53 | 8.6 | 0.17 | 43.6 | no edge shown yet |
| pin_value | both | 83-82 | 50.3 | 49.0 | 1.3 | -8.32 | -5.0 | 0.11 | 38.2 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.9 | -31.9 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 575-614 | 48.4 | 50.2 | -1.9 | -88.66 | -7.5 | 0.43 | 45.9 | DROP: below break-even |
| consensus_gap+money_level | both | 68-49 | 58.1 | 62.7 | -4.5 | -11.97 | -10.2 | -0.1 | 39.3 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-35 | 49.3 | 47.1 | 2.1 | -5.43 | -7.9 | 0.29 | 44.9 | no edge shown yet |
| follow_move+rlm_quiet | both | 66-84 | 44.0 | 37.6 | 6.4 | +28.07 | 18.7 | 0.48 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 45-38 | 54.2 | 39.5 | 14.7 | +38.63 | 46.5 | 0.44 | 53.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 112-69 | 61.9 | 48.9 | 12.9 | +45.21 | 25.0 | 0.4 | 47.0 | !! CHECK: follow_move+sharp_gap early both all sits +12.9 pts from its base (48.9%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 101-60 | 62.7 | 56.7 | 6.1 | +3.82 | 2.4 | -0.07 | 44.7 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.4 | 5.1 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.8 | 12.8 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 28-24 | 53.8 | 37.0 | 16.8 | +35.35 | 68.0 | 0.08 | 48.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 31-30 | 50.8 | 37.6 | 13.3 | +32.08 | 52.6 | 0.22 | 47.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 45-38 | 54.2 | 39.5 | 14.7 | +38.63 | 46.5 | 0.44 | 53.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 156-104 | 60.0 | 55.2 | 4.8 | -0.75 | -0.3 | -0.01 | 41.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | both | 105-82 | 56.1 | 48.0 | 8.1 | +34.35 | 18.4 | 0.33 | 46.5 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.3 | 1.1 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.9 | 12.1 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.1 | 13.3 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 86-75 | 53.4 | 53.0 | 0.4 | -0.79 | -0.5 | 0.88 | 54.7 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.6 | 8.1 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.1 | 3.8 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 44.0 | -15.4 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 48-66 | 42.1 | 49.4 | -7.3 | -9.73 | -8.5 | 0.45 | 44.7 | DROP: below break-even |
| follow_move+money_level | both | 133-66 | 66.8 | 58.9 | 7.9 | +0.84 | 0.4 | 0.01 | 41.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 43.2 | 8.6 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.8 | 14.2 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 84-54 | 60.9 | 50.7 | 10.1 | +32.13 | 23.3 | 0.38 | 48.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.2 | 50.8 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 40.0 | 21.5 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.5 | 22.6 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 25-26 | 49.0 | 39.1 | 9.9 | +25.71 | 50.4 | 0.57 | 45.1 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-16 | 59.0 | 39.8 | 19.2 | +31.93 | 81.9 | 0.88 | 56.4 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.4 | 20.6 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.1 | -16.8 | -8.72 | -36.3 | 0.3 | 37.5 | keep collecting (24/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 48.8 | -5.9 | -4.02 | -14.4 | 0.48 | 50.0 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 4-8 | 33.3 | 51.2 | -17.9 | -4.64 | -38.7 | -0.07 | 41.7 | keep collecting (12/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.7 | -9.7 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 37.4 | -17.4 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 37.4 | -17.4 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.5 | -51.5 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 44.0 | -15.4 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.8 | 25.7 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.9 | 0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.4 | -39.4 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-59 | 38.5 | 30.7 | 7.8 | +26.65 | 27.8 | 0.41 | 42.7 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 26-23 | 53.1 | 49.9 | 3.1 | +0.77 | 1.6 | 0.73 | 53.1 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.0 | -17.3 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.1 | -25.5 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-13 | 48.0 | 50.0 | -2.0 | -1.96 | -7.9 | 0.28 | 48.0 | keep collecting (25/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.0 | 4.4 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 449-337 | 57.1 | 51.4 | 5.7 | -6.58 | -0.8 | 0.03 | 42.1 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 303-309 | 49.5 | 50.1 | -0.6 | -28.37 | -4.6 | 0.02 | 32.0 | no edge shown yet |
| follow_move | total | 393-367 | 51.7 | 50.0 | 1.7 | -8.2 | -1.1 | 0.29 | 43.8 | no edge shown yet |
| rlm_ratio | moneyline | 21-25 | 45.7 | 30.8 | 14.9 | +29.49 | 64.1 | 0.19 | 50.0 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.1 | -2.1 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 21-10 | 67.7 | 49.9 | 17.8 | +9.3 | 30.0 | 0.84 | 64.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 159-80 | 66.5 | 65.9 | 0.6 | -24.8 | -10.4 | -0.36 | 40.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 49.0 | 1.0 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 100-89 | 52.9 | 50.0 | 2.9 | +1.79 | 0.9 | -0.29 | 31.7 | no edge shown yet |
| sharp_gap | moneyline | 104-108 | 49.1 | 47.6 | 1.4 | +11.98 | 5.7 | 0.11 | 47.2 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.7 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 103-75 | 57.9 | 50.0 | 7.9 | +18.73 | 10.5 | 0.25 | 39.3 | no edge shown yet |
| money_moving | moneyline | 78-73 | 51.7 | 50.7 | 1.0 | +3.13 | 2.1 | 0.1 | 49.0 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.1 | 22.9 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 76-55 | 58.0 | 50.0 | 8.0 | +14.22 | 10.9 | 0.18 | 36.6 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.4 | -22.3 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-37 | 51.9 | 49.1 | 2.8 | -2.03 | -2.6 | 0.26 | 37.7 | no edge shown yet |
| pin_value | total | 41-36 | 53.2 | 50.0 | 3.2 | +1.01 | 1.3 | -0.12 | 35.1 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.1 | -19.8 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 255-330 | 43.6 | 51.0 | -7.4 | -87.9 | -15.0 | 0.31 | 44.8 | DROP: below break-even |
| consensus_gap | spread | 143-118 | 54.8 | 48.9 | 5.9 | +5.94 | 2.3 | 0.34 | 40.6 | no edge shown yet |
| consensus_gap | total | 177-166 | 51.6 | 50.0 | 1.6 | -6.7 | -2.0 | 0.72 | 51.9 | no edge shown yet |
| money_level+sharp_gap | moneyline | 77-44 | 63.6 | 61.3 | 2.3 | -12.39 | -10.2 | -0.25 | 45.5 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 42-39 | 51.9 | 56.5 | -4.6 | -4.18 | -5.2 | 0.5 | 48.1 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.6 | -11.4 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 33.2 | 6.8 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 43.0 | -9.7 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-59 | 38.5 | 30.7 | 7.8 | +26.65 | 27.8 | 0.41 | 42.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 48-24 | 66.7 | 65.2 | 1.5 | -8.46 | -11.7 | -0.29 | 48.6 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 32-50 | 39.0 | 49.5 | -10.5 | -7.93 | -9.7 | 0.42 | 46.3 | DROP: below break-even |
| follow_move+money_level | moneyline | 82-26 | 75.9 | 66.8 | 9.2 | -5.55 | -5.1 | -0.3 | 39.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 45-27 | 62.5 | 51.8 | 10.7 | +23.48 | 32.6 | 0.19 | 48.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 53-35 | 60.2 | 67.2 | -7.0 | -11.19 | -12.7 | -0.28 | 39.8 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 53-35 | 60.2 | 48.1 | 12.1 | +25.48 | 29.0 | 0.14 | 46.6 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 42-47 | 47.2 | 46.0 | 1.2 | +12.08 | 13.6 | 0.31 | 55.1 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 18-27 | 40.0 | 49.5 | -9.5 | -4.32 | -9.6 | 0.58 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-25 | 45.7 | 30.8 | 14.9 | +29.49 | 64.1 | 0.19 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-18 | 47.1 | 30.2 | 16.9 | +30.4 | 89.4 | -0.09 | 44.1 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-22 | 42.1 | 30.1 | 12.0 | +26.4 | 69.5 | -0.04 | 44.7 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-25 | 45.7 | 30.8 | 14.9 | +29.49 | 64.1 | 0.19 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 29.0 | 11.0 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-19 | 40.6 | 32.9 | 7.7 | +21.84 | 68.2 | 0.76 | 50.0 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-10 | 52.4 | 31.0 | 21.4 | +26.85 | 127.9 | 1.02 | 57.1 | keep collecting (21/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 29.0 | 4.4 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 29.0 | 7.4 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 1-4 | 20.0 | 54.2 | -34.2 | -3.33 | -66.7 | 0.24 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 47.0 | -4.1 | -0.32 | -4.6 | 0.2 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 37.4 | -17.4 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 37.4 | -17.4 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.5 | 10.5 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 32.5 | 9.2 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 29.0 | 37.7 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 29.0 | 31.0 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 29.0 | 51.0 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 29.0 | 4.4 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.0 | -71.0 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.0 | -71.0 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.0 | -71.0 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.9 | -1.4 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.9 | 36.5 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 18-10 | 64.3 | 48.2 | 16.1 | +5.34 | 19.1 | 0.39 | 42.9 | keep collecting (28/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.1 | -2.1 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.7 | 10.1 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.4 | 14.1 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.7 | -5.8 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.6 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.1 | -2.1 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 49.0 | 4.8 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.4 | 17.3 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 11-14 | 44.0 | 48.1 | -4.1 | -4.46 | -17.8 | 0.96 | 48.0 | keep collecting (25/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.9 | 15.6 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.3 | 6.3 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 48.8 | 7.8 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.9 | 27.1 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.9 | 53.1 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.1 | -3.1 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.0 | 15.6 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 48.1 | -28.1 | -6.26 | -62.6 | 0.4 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 48.4 | -23.4 | -2.17 | -54.2 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+pin_move | spread | 2-6 | 25.0 | 48.4 | -23.4 | -4.15 | -51.8 | 0.12 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 26-23 | 53.1 | 49.9 | 3.1 | +0.77 | 1.6 | 0.73 | 53.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-30 | 58.9 | 50.0 | 8.9 | +9.16 | 12.5 | -0.12 | 35.6 | no edge shown yet |
| money_level+sharp_gap | total | 65-48 | 57.5 | 50.0 | 7.5 | +11.02 | 9.8 | -0.03 | 35.4 | no edge shown yet |
| money_moving+sharp_gap | total | 53-30 | 63.9 | 50.0 | 13.9 | +18.23 | 22.0 | 0.24 | 36.1 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.0 | 21.5 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-30 | 56.5 | 50.0 | 6.5 | +5.41 | 7.8 | 0.23 | 43.5 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.8 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 21-10 | 67.7 | 49.9 | 17.8 | +9.3 | 30.0 | 0.84 | 64.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 49-27 | 64.5 | 50.0 | 14.5 | +17.64 | 23.2 | 0.59 | 48.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 49.9 | 11.6 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 21-10 | 67.7 | 49.9 | 17.8 | +9.3 | 30.0 | 0.84 | 64.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 30-24 | 55.6 | 50.0 | 5.6 | +3.42 | 6.3 | 0.56 | 48.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.0 | 5.5 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-18 | 43.8 | 50.0 | -6.3 | -5.47 | -17.1 | 0.16 | 43.8 | no edge shown yet |
| consensus_gap+sharp_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.11 | -13.0 | 0.0 | 29.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.9 | 16.7 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 50.0 | 10.0 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 50.0 | 0.0 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 50.0 | 22.8 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 50.0 | 27.8 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 10-7 | 58.8 | 49.9 | 8.9 | +2.13 | 12.5 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.0 | -16.6 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.9 | 18.8 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.9 | 16.7 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 50.0 | 3.9 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.9 | 0.1 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.9 | 30.1 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.1 | -30.1 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.0 | -3.9 | -1.46 | -11.2 | 0.08 | 38.5 | keep collecting (13/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.9 | -16.6 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 488-684 | 41.6 | 42.0 | -0.3 | -77.92 | -6.6 |  |  | DROP: below break-even |
| pin_move | both | 1072-1072 | 50.0 | 49.6 | 0.4 | -34.64 | -1.6 |  |  | DROP: below break-even |
| money_delta | both | 627-792 | 44.2 | 43.9 | 0.3 | -58.72 | -4.1 |  |  | DROP: below break-even |
| pin_rlm | both | 288-353 | 44.9 | 41.7 | 3.2 | +25.85 | 4.0 |  |  | DROP: below break-even |
| follow_move | both | 1740-1672 | 51.0 | 50.5 | 0.5 | -186.76 | -5.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 416-515 | 44.7 | 43.0 | 1.7 | -18.82 | -2.0 |  |  | DROP: below break-even |
| money_level | both | 2207-1709 | 56.4 | 55.2 | 1.2 | -188.24 | -4.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1751-2005 | 46.6 | 47.6 | -1.0 | -262.28 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 1765-1996 | 46.9 | 47.9 | -0.9 | -253.84 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 752-730 | 50.7 | 48.7 | 2.0 | +13.93 | 0.9 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.0 | 15.6 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 672-724 | 48.1 | 50.5 | -2.3 | -104.31 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 239-206 | 53.7 | 52.7 | 1.0 | -15.11 | -3.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 280-375 | 42.7 | 47.4 | -4.6 | -42.23 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 170-153 | 52.6 | 51.7 | 0.9 | +12.96 | 4.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-60 | 40.0 | 39.5 | 0.5 | +6.85 | 6.9 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 240-244 | 49.6 | 47.1 | 2.5 | +14.55 | 3.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 47-64 | 42.3 | 40.6 | 1.7 | -0.58 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 279-383 | 42.1 | 46.9 | -4.8 | -46.09 | -7.0 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 919-1008 | 47.7 | 48.4 | -0.7 | -124.79 | -6.5 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 778-793 | 49.5 | 49.6 | -0.1 | -49.79 | -3.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 232-265 | 46.7 | 42.8 | 3.9 | +15.61 | 3.1 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 265-236 | 52.9 | 49.5 | 3.4 | +9.96 | 2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 416-515 | 44.7 | 43.0 | 1.7 | -18.82 | -2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 919-1007 | 47.7 | 48.2 | -0.5 | -117.48 | -6.1 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 600-657 | 47.7 | 48.1 | -0.4 | -35.73 | -2.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 281-342 | 45.1 | 41.8 | 3.3 | +29.94 | 4.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 340-362 | 48.4 | 48.2 | 0.3 | -11.68 | -1.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 405-501 | 44.7 | 43.0 | 1.7 | -16.32 | -1.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1704-1943 | 46.7 | 47.7 | -0.9 | -238.18 | -6.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 272-288 | 48.6 | 43.4 | 5.1 | +51.57 | 9.2 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 331-324 | 50.5 | 49.6 | 0.9 | -18.39 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 242-253 | 48.9 | 44.2 | 4.7 | +34.06 | 6.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 602-664 | 47.6 | 48.0 | -0.4 | -38.92 | -3.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 76-73 | 51.0 | 46.9 | 4.1 | +13.44 | 9.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 232-265 | 46.7 | 42.8 | 3.9 | +15.61 | 3.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 288-353 | 44.9 | 41.7 | 3.2 | +25.85 | 4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 72-58 | 55.4 | 49.0 | 6.4 | +7.73 | 5.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 340-367 | 48.1 | 48.2 | -0.1 | -16.7 | -2.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 416-515 | 44.7 | 43.0 | 1.7 | -18.82 | -2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 309-388 | 44.3 | 44.6 | -0.3 | -53.14 | -7.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1179-1068 | 52.5 | 52.2 | 0.2 | -122.94 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1159-1060 | 52.2 | 52.1 | 0.1 | -122.44 | -5.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 1003-753 | 57.1 | 55.8 | 1.3 | -91.07 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 154-144 | 51.7 | 47.4 | 4.3 | +3.69 | 1.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 436-301 | 59.2 | 59.0 | 0.2 | -26.68 | -3.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 560-519 | 51.9 | 53.1 | -1.2 | -63.68 | -5.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 364-345 | 51.3 | 50.0 | 1.4 | -28.51 | -4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-81 | 33.1 | 39.0 | -6.0 | -22.2 | -18.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 488-684 | 41.6 | 42.0 | -0.3 | -77.92 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 268-394 | 40.5 | 41.4 | -0.9 | -39.92 | -6.0 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 456-631 | 42.0 | 42.4 | -0.5 | -56.06 | -5.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 74-140 | 34.6 | 38.7 | -4.2 | -11.67 | -5.5 |  |  | DROP: below break-even |
| money_delta+money_level | both | 186-183 | 50.4 | 46.9 | 3.5 | +7.5 | 2.0 |  |  | no edge shown yet |
| money_delta+pin_value | both | 135-116 | 53.8 | 47.3 | 6.4 | +24.11 | 9.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 453-625 | 42.0 | 42.4 | -0.4 | -53.23 | -4.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 216-333 | 39.3 | 40.1 | -0.8 | -28.06 | -5.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 261-389 | 40.2 | 41.3 | -1.2 | -40.01 | -6.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 142-235 | 37.7 | 41.5 | -3.8 | -58.55 | -15.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 247-298 | 45.3 | 43.4 | 1.9 | +8.65 | 1.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 122-179 | 40.5 | 40.0 | 0.5 | -5.65 | -1.9 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.0 | 15.6 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 221-265 | 45.5 | 45.5 | -0.0 | -15.88 | -3.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 98-79 | 55.4 | 46.7 | 8.7 | +16.44 | 9.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 158-203 | 43.8 | 41.4 | 2.3 | -0.11 | -0.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 217-270 | 44.6 | 42.8 | 1.8 | -20.42 | -4.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 68-77 | 46.9 | 48.6 | -1.7 | -4.53 | -3.1 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 148-324 | 31.4 | 29.6 | 1.8 | -31.96 | -6.8 |  |  | DROP: below break-even |
| rlm_quiet | spread | 108-102 | 51.4 | 51.3 | 0.2 | -1.74 | -0.8 |  |  | no edge shown yet |
| rlm_quiet | total | 232-258 | 47.3 | 49.9 | -2.6 | -44.23 | -9.0 |  |  | DROP: below break-even |
| pin_move | moneyline | 256-257 | 49.9 | 47.7 | 2.2 | +35.95 | 7.0 |  |  | no edge shown yet |
| pin_move | spread | 405-407 | 49.9 | 50.4 | -0.5 | -37.71 | -4.6 |  |  | no edge shown yet |
| pin_move | total | 411-408 | 50.2 | 50.0 | 0.2 | -32.88 | -4.0 |  |  | no edge shown yet |
| money_delta | moneyline | 130-330 | 28.3 | 30.6 | -2.3 | -50.93 | -11.1 |  |  | DROP: below break-even |
| money_delta | spread | 203-210 | 49.2 | 50.8 | -1.7 | -25.24 | -6.1 |  |  | no edge shown yet |
| money_delta | total | 294-252 | 53.8 | 50.0 | 3.9 | +17.45 | 3.2 |  |  | no edge shown yet |
| pin_rlm | moneyline | 86-186 | 31.6 | 30.4 | 1.3 | +7.86 | 2.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 49-39 | 55.7 | 50.8 | 4.9 | +5.56 | 6.3 |  |  | no edge shown yet |
| pin_rlm | total | 153-128 | 54.4 | 49.9 | 4.5 | +12.43 | 4.4 |  |  | no edge shown yet |
| follow_move | moneyline | 620-537 | 53.6 | 51.4 | 2.2 | -74.71 | -6.5 |  |  | no edge shown yet |
| follow_move | spread | 505-516 | 49.5 | 49.9 | -0.5 | -54.61 | -5.3 |  |  | DROP: below break-even |
| follow_move | total | 615-619 | 49.8 | 50.0 | -0.2 | -57.44 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 101-235 | 30.1 | 30.6 | -0.5 | -27.11 | -8.1 |  |  | DROP: below break-even |
| rlm_ratio | spread | 71-72 | 49.7 | 50.2 | -0.6 | -7.45 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | total | 244-208 | 54.0 | 50.0 | 4.0 | +15.73 | 3.5 |  |  | no edge shown yet |
| money_level | moneyline | 874-386 | 69.4 | 66.9 | 2.5 | -68.17 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 628-626 | 50.1 | 49.2 | 0.9 | -60.25 | -4.8 |  |  | DROP: below break-even |
| money_level | total | 705-697 | 50.3 | 50.0 | 0.3 | -59.82 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 459-703 | 39.5 | 42.8 | -3.3 | -131.63 | -11.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 619-621 | 49.9 | 49.5 | 0.4 | -63.12 | -5.1 |  |  | DROP: below break-even |
| sharp_gap | total | 673-681 | 49.7 | 50.0 | -0.3 | -67.52 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 475-682 | 41.1 | 43.6 | -2.5 | -108.97 | -9.4 |  |  | DROP: below break-even |
| money_moving | spread | 616-624 | 49.7 | 49.5 | 0.2 | -68.99 | -5.6 |  |  | DROP: below break-even |
| money_moving | total | 674-690 | 49.4 | 50.0 | -0.6 | -75.87 | -5.6 |  |  | DROP: below break-even |
| pin_value | moneyline | 36-89 | 28.8 | 35.7 | -6.9 | +20.76 | 16.6 |  |  | DROP: below break-even |
| pin_value | spread | 338-303 | 52.7 | 49.8 | 3.0 | -8.84 | -1.4 |  |  | no edge shown yet |
| pin_value | total | 378-338 | 52.8 | 50.0 | 2.8 | +2.0 | 0.3 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.1 | 46.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 327-418 | 43.9 | 51.2 | -7.3 | -100.19 | -13.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 153-132 | 53.7 | 49.2 | 4.4 | -0.98 | -0.3 |  |  | no edge shown yet |
| consensus_gap | total | 192-174 | 52.5 | 50.0 | 2.4 | -3.14 | -0.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 313-201 | 60.9 | 61.4 | -0.5 | -37.53 | -7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 297-202 | 59.5 | 60.9 | -1.4 | -42.63 | -8.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 437-661 | 39.8 | 42.8 | -3.0 | -104.52 | -9.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 113-113 | 50.0 | 55.8 | -5.8 | -32.37 | -14.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-58 | 17.1 | 30.8 | -13.6 | -24.16 | -34.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 148-324 | 31.4 | 29.6 | 1.8 | -31.96 | -6.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 246-133 | 64.9 | 68.0 | -3.1 | -24.3 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 115-224 | 33.9 | 45.3 | -11.4 | -35.51 | -10.5 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 429-180 | 70.4 | 67.4 | 3.1 | -38.88 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 237-309 | 43.4 | 44.7 | -1.3 | -46.5 | -8.5 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 119-303 | 28.2 | 30.3 | -2.1 | -35.3 | -8.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 117-302 | 27.9 | 30.3 | -2.3 | -36.49 | -8.7 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 113-232 | 32.8 | 44.5 | -11.7 | -40.26 | -11.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 228-309 | 42.5 | 44.0 | -1.5 | -48.67 | -9.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 77-200 | 27.8 | 29.4 | -1.6 | -19.93 | -7.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 78-201 | 28.0 | 29.4 | -1.5 | -21.33 | -7.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 68-58 | 54.0 | 54.7 | -0.7 | +18.6 | 14.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-40 | 28.6 | 31.2 | -2.6 | +5.71 | 10.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-45 | 16.7 | 30.5 | -13.9 | -15.08 | -27.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 205-198 | 50.9 | 48.1 | 2.8 | +21.28 | 5.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 65-123 | 34.6 | 30.8 | 3.8 | +4.17 | 2.2 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 101-235 | 30.1 | 30.6 | -0.5 | -27.11 | -8.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 114-157 | 42.1 | 41.5 | 0.5 | +22.75 | 8.4 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 85-179 | 32.2 | 30.4 | 1.8 | +13.46 | 5.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 99-227 | 30.4 | 30.6 | -0.3 | -22.23 | -6.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 70-121 | 36.6 | 30.5 | 6.1 | +33.57 | 17.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 76-112 | 40.4 | 29.9 | 10.6 | +36.64 | 19.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 58-96 | 37.7 | 31.1 | 6.5 | +22.54 | 14.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 111-162 | 40.7 | 40.8 | -0.2 | +16.92 | 6.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 45-103 | 30.4 | 29.5 | 0.9 | -0.37 | -0.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 65-123 | 34.6 | 30.8 | 3.8 | +4.17 | 2.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 86-186 | 31.6 | 30.4 | 1.3 | +7.86 | 2.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 71-192 | 27.0 | 29.3 | -2.3 | -20.31 | -7.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 101-235 | 30.1 | 30.6 | -0.5 | -27.11 | -8.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 23-103 | 18.3 | 30.6 | -12.4 | -19.34 | -15.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 22-59 | 27.2 | 34.2 | -7.0 | +9.35 | 11.5 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 44-84 | 34.4 | 31.9 | 2.5 | +3.31 | 2.6 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 49-114 | 30.1 | 30.8 | -0.7 | -11.0 | -6.7 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 7-27 | 20.6 | 29.0 | -8.4 | -1.2 | -3.5 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 18-49 | 26.9 | 34.0 | -7.1 | +17.07 | 25.5 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-20 | 37.5 | 40.8 | -3.3 | +1.88 | 5.9 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-17 | 26.1 | 29.0 | -2.9 | +6.45 | 28.0 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | moneyline | 18-53 | 25.4 | 34.9 | -9.5 | +13.07 | 18.4 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 68-147 | 31.6 | 32.1 | -0.5 | -32.59 | -15.2 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 31-42 | 42.5 | 34.7 | 7.7 | +7.81 | 10.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 56-131 | 29.9 | 31.2 | -1.3 | -28.59 | -15.3 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 140-93 | 60.1 | 65.1 | -5.0 | -17.69 | -7.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 20-22 | 47.6 | 36.0 | 11.6 | +2.11 | 5.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 25-33 | 43.1 | 36.9 | 6.2 | -2.67 | -4.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 48-117 | 29.1 | 30.0 | -0.9 | -27.16 | -16.5 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-12 | 47.8 | 61.9 | -14.1 | -5.68 | -24.7 |  |  | keep collecting (23/30) |
| follow_move+pin_value | moneyline | 6-11 | 35.3 | 41.3 | -6.0 | +4.52 | 26.6 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 29.0 | -1.7 | +5.5 | 50.0 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 2-4 | 33.3 | 29.0 | 4.4 | -1.1 | -18.3 |  |  | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 51-36 | 58.6 | 48.7 | 9.9 | +7.66 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 74-70 | 51.4 | 49.0 | 2.4 | -6.73 | -4.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 45-50 | 47.4 | 49.6 | -2.2 | -11.32 | -11.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-7 | 53.3 | 50.2 | 3.1 | -0.15 | -1.0 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 108-88 | 55.1 | 49.3 | 5.8 | +4.4 | 2.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.7 | 10.8 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 73-70 | 51.0 | 49.1 | 1.9 | -7.62 | -5.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 276-280 | 49.6 | 49.5 | 0.1 | -29.68 | -5.3 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 262-275 | 48.8 | 50.3 | -1.5 | -35.22 | -6.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 35-30 | 53.8 | 50.5 | 3.3 | +2.04 | 3.1 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 111-88 | 55.8 | 49.6 | 6.2 | +9.06 | 4.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 71-72 | 49.7 | 50.2 | -0.6 | -7.45 | -5.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 277-279 | 49.8 | 49.6 | 0.2 | -27.55 | -5.0 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 220-228 | 49.1 | 49.9 | -0.8 | -29.26 | -6.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 47-39 | 54.7 | 50.7 | 3.9 | +3.74 | 4.3 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 156-161 | 49.2 | 49.3 | -0.1 | -26.21 | -8.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 69-71 | 49.3 | 50.2 | -0.9 | -8.38 | -6.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 611-616 | 49.8 | 49.5 | 0.3 | -65.49 | -5.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 49-39 | 55.7 | 50.8 | 4.9 | +5.56 | 6.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 152-148 | 50.7 | 50.1 | 0.5 | -14.82 | -4.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 42-41 | 50.6 | 50.4 | 0.2 | -2.78 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 223-228 | 49.4 | 50.0 | -0.5 | -26.53 | -5.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 19-16 | 54.3 | 50.8 | 3.5 | +0.7 | 2.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 35-30 | 53.8 | 50.5 | 3.3 | +2.04 | 3.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 49-39 | 55.7 | 50.8 | 4.9 | +5.56 | 6.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-11 | 57.7 | 49.8 | 7.9 | +2.02 | 7.8 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | spread | 156-161 | 49.2 | 49.4 | -0.1 | -26.27 | -8.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 71-72 | 49.7 | 50.2 | -0.6 | -7.45 | -5.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 265-265 | 50.0 | 49.3 | 0.7 | -24.41 | -4.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 39-45 | 46.4 | 49.9 | -3.4 | -9.69 | -11.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 479-475 | 50.2 | 49.2 | 1.1 | -43.96 | -4.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 86-74 | 53.8 | 48.6 | 5.1 | -0.37 | -0.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 478-476 | 50.1 | 49.1 | 1.0 | -45.88 | -4.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 205-214 | 48.9 | 49.7 | -0.8 | -29.01 | -6.9 |  |  | no edge shown yet |
| money_level+pin_value | spread | 165-160 | 50.8 | 49.0 | 1.8 | -17.62 | -5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 21-19 | 52.5 | 50.8 | 1.7 | -0.96 | -2.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 73-85 | 46.2 | 50.6 | -4.4 | -18.45 | -11.7 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 65-62 | 51.2 | 49.9 | 1.3 | -3.38 | -2.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 117-129 | 47.6 | 50.4 | -2.9 | -23.26 | -9.5 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 59-42 | 58.4 | 50.5 | 7.9 | +9.83 | 9.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 116-127 | 47.7 | 50.4 | -2.7 | -22.24 | -9.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 108-102 | 51.4 | 51.3 | 0.2 | -1.74 | -0.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-11 | 66.7 | 51.0 | 15.6 | +9.02 | 27.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 40-32 | 55.6 | 51.2 | 4.3 | +4.5 | 6.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 26-20 | 56.5 | 50.1 | 6.4 | +3.52 | 7.7 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 63-72 | 46.7 | 51.1 | -4.4 | -14.62 | -10.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 27-37 | 42.2 | 50.2 | -8.0 | -12.64 | -19.7 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.1 | 46.9 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 25-23 | 52.1 | 51.0 | 1.0 | -0.27 | -0.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 28-38 | 42.4 | 51.4 | -9.0 | -12.06 | -18.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 39-32 | 54.9 | 51.2 | 3.7 | +3.55 | 5.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 60-58 | 50.8 | 51.7 | -0.8 | -2.18 | -1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-5 | 70.6 | 51.3 | 19.3 | +6.04 | 35.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_quiet | spread | 6-5 | 54.5 | 52.0 | 2.5 | +0.18 | 1.6 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 14-13 | 51.9 | 51.0 | 0.8 | -0.67 | -2.5 |  |  | keep collecting (27/30) |
| follow_move+money_delta | total | 168-156 | 51.9 | 50.0 | 1.9 | -2.09 | -0.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 388-391 | 49.8 | 50.0 | -0.2 | -39.53 | -5.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 383-383 | 50.0 | 50.0 | -0.0 | -35.85 | -4.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 656-666 | 49.6 | 50.0 | -0.4 | -68.17 | -5.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 104-94 | 52.5 | 50.1 | 2.5 | -2.0 | -1.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 57-45 | 55.9 | 50.0 | 5.9 | +5.68 | 5.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 110-97 | 53.1 | 50.0 | 3.1 | +0.8 | 0.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 406-419 | 49.2 | 50.0 | -0.8 | -48.6 | -5.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 414-419 | 49.7 | 50.0 | -0.3 | -41.26 | -5.0 |  |  | DROP: below break-even |
| money_level+pin_move | total | 215-212 | 50.4 | 50.0 | 0.3 | -16.97 | -4.0 |  |  | no edge shown yet |
| money_level+pin_value | total | 188-173 | 52.1 | 50.0 | 2.0 | -5.21 | -1.4 |  |  | no edge shown yet |
| pin_move+pin_value | total | 167-156 | 51.7 | 50.0 | 1.7 | -5.45 | -1.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 232-258 | 47.3 | 49.9 | -2.6 | -44.23 | -9.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 266-272 | 49.4 | 50.0 | -0.5 | -29.22 | -5.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 150-161 | 48.2 | 49.9 | -1.7 | -23.1 | -7.4 |  |  | no edge shown yet |
| money_delta+money_moving | total | 220-199 | 52.5 | 50.0 | 2.6 | +2.5 | 0.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 309-308 | 50.1 | 50.0 | 0.1 | -27.78 | -4.5 |  |  | no edge shown yet |
| follow_move+pin_value | total | 148-137 | 51.9 | 50.0 | 1.9 | -3.62 | -1.3 |  |  | no edge shown yet |
| money_moving+pin_value | total | 166-152 | 52.2 | 50.0 | 2.2 | -2.54 | -0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 166-153 | 52.0 | 50.0 | 2.0 | -3.5 | -1.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 91-81 | 52.9 | 50.0 | 2.9 | +0.01 | 0.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 93-81 | 53.4 | 50.0 | 3.4 | +1.8 | 1.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 75-57 | 56.8 | 50.0 | 6.8 | +9.6 | 7.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 30-18 | 62.5 | 50.0 | 12.5 | +8.63 | 18.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 50.0 | 5.0 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 66-80 | 45.2 | 49.9 | -4.7 | -19.33 | -13.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 220-196 | 52.9 | 50.0 | 2.9 | +5.5 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 145-157 | 48.0 | 49.9 | -1.9 | -23.64 | -7.8 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 90-79 | 53.3 | 50.0 | 3.3 | +3.07 | 1.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 114-109 | 51.1 | 49.9 | 1.2 | -4.57 | -2.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 268-274 | 49.4 | 50.0 | -0.5 | -29.31 | -5.4 |  |  | no edge shown yet |
| follow_move+pin_move | total | 311-320 | 49.3 | 50.0 | -0.7 | -35.84 | -5.7 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 51-56 | 47.7 | 49.9 | -2.3 | -9.35 | -8.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 50.0 | 5.2 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 30-14 | 68.2 | 50.0 | 18.2 | +12.74 | 28.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 132-112 | 54.1 | 49.9 | 4.2 | +9.4 | 3.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 244-208 | 54.0 | 50.0 | 4.0 | +15.73 | 3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 52-37 | 58.4 | 50.0 | 8.5 | +10.81 | 12.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 90-66 | 57.7 | 50.0 | 7.7 | +16.05 | 10.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 149-124 | 54.6 | 49.9 | 4.6 | +12.74 | 4.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 237-203 | 53.9 | 50.0 | 3.9 | +14.29 | 3.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 153-128 | 54.4 | 49.9 | 4.5 | +12.43 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 142-116 | 55.0 | 49.9 | 5.1 | +14.3 | 5.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 51-40 | 56.0 | 50.0 | 6.1 | +6.29 | 6.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 132-112 | 54.1 | 49.9 | 4.2 | +9.4 | 3.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 153-128 | 54.4 | 49.9 | 4.5 | +12.43 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 55-43 | 56.1 | 50.0 | 6.2 | +6.81 | 7.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 244-208 | 54.0 | 50.0 | 4.0 | +15.73 | 3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 84-66 | 56.0 | 49.9 | 6.1 | +11.16 | 7.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 134-102 | 56.8 | 49.9 | 6.8 | +20.81 | 8.8 |  |  | no edge shown yet |
| money_delta+pin_value | total | 69-47 | 59.5 | 50.0 | 9.5 | +15.48 | 13.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 111-128 | 46.4 | 49.9 | -3.5 | -25.81 | -10.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 65-71 | 47.8 | 49.9 | -2.1 | -11.32 | -8.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 123-130 | 48.6 | 49.9 | -1.3 | -16.77 | -6.6 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 284-415 | 40.6 | -1.2 | -7.8 |  |
| rlm_quiet | close | 3k+ bets | 128-170 | 43.0 | 0.7 | -7.1 |  |
| rlm_quiet | close | <1k bets | 76-99 | 43.4 | 1.6 | -1.3 |  |
| rlm_quiet | close | pin $1-2k | 152-208 | 42.2 | -1.8 | -6.4 |  |
| rlm_quiet | close | pin $2k+ | 143-186 | 43.5 | 5.6 | 2.2 |  |
| rlm_quiet | close | pin limit <$1k | 82-77 | 51.6 | 1.8 | -0.8 |  |
| pin_move | close | 1-3k bets | 653-634 | 50.7 | 1.4 | -0.4 |  |
| pin_move | close | 3k+ bets | 266-289 | 47.9 | -1.9 | -6.6 |  |
| pin_move | close | <1k bets | 153-146 | 51.2 | 0.9 | 3.5 |  |
| pin_move | close | pin $1-2k | 494-481 | 50.7 | 0.8 | 0.4 |  |
| pin_move | close | pin $2k+ | 414-426 | 49.3 | 0.1 | -3.3 |  |
| pin_move | close | pin limit <$1k | 164-165 | 49.8 | 0.1 | -3.3 |  |
| money_delta | close | 1-3k bets | 380-465 | 45.0 | 0.6 | -5.3 |  |
| money_delta | close | 3k+ bets | 166-207 | 44.5 | 0.9 | -1.9 |  |
| money_delta | close | <1k bets | 81-120 | 40.3 | -2.4 | -3.2 |  |
| money_delta | close | pin $1-2k | 227-232 | 49.5 | 3.7 | 5.6 |  |
| money_delta | close | pin $2k+ | 174-234 | 42.6 | 1.5 | -5.8 |  |
| money_delta | close | pin limit <$1k | 90-89 | 50.3 | 0.6 | -1.1 |  |
| pin_rlm | close | 1-3k bets | 173-205 | 45.8 | 4.0 | 5.6 |  |
| pin_rlm | close | 3k+ bets | 73-101 | 42.0 | 0.2 | -7.5 |  |
| pin_rlm | close | <1k bets | 42-47 | 47.2 | 5.6 | 19.8 |  |
| pin_rlm | close | pin $1-2k | 132-143 | 48.0 | 4.0 | 10.1 |  |
| pin_rlm | close | pin $2k+ | 93-156 | 37.3 | 1.6 | -5.8 |  |
| pin_rlm | close | pin limit <$1k | 63-54 | 53.8 | 4.6 | 10.9 |  |
| follow_move | close | 1-3k bets | 1054-1010 | 51.1 | 0.8 | -5.0 |  |
| follow_move | close | 3k+ bets | 402-405 | 49.8 | -0.8 | -7.0 |  |
| follow_move | close | <1k bets | 284-254 | 52.8 | 1.6 | -4.4 |  |
| follow_move | close | pin $1-2k | 556-575 | 49.2 | -1.0 | -6.3 |  |
| follow_move | close | pin $2k+ | 499-463 | 51.9 | 1.3 | -3.0 |  |
| follow_move | close | pin limit <$1k | 207-202 | 50.6 | 0.7 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 253-328 | 43.5 | 0.5 | -4.4 |  |
| rlm_ratio | close | 3k+ bets | 98-121 | 44.7 | 1.6 | -5.0 |  |
| rlm_ratio | close | <1k bets | 65-66 | 49.6 | 7.1 | 13.7 |  |
| rlm_ratio | close | pin $1-2k | 160-164 | 49.4 | 4.1 | 6.7 |  |
| rlm_ratio | close | pin $2k+ | 87-137 | 38.8 | 1.7 | -9.6 |  |
| rlm_ratio | close | pin limit <$1k | 80-65 | 55.2 | 5.6 | 6.3 |  |
| money_level | close | 1-3k bets | 1355-1007 | 57.4 | 2.2 | -3.2 |  |
| money_level | close | 3k+ bets | 507-444 | 53.3 | -1.5 | -7.2 |  |
| money_level | close | <1k bets | 345-254 | 57.6 | 1.8 | -6.7 |  |
| money_level | close | pin $1-2k | 653-604 | 51.9 | -1.6 | -8.1 |  |
| money_level | close | pin $2k+ | 622-501 | 55.4 | -1.7 | -8.0 |  |
| money_level | close | pin limit <$1k | 234-228 | 50.6 | 0.5 | -3.9 |  |
| sharp_gap | close | 1-3k bets | 1046-1214 | 46.3 | -1.3 | -8.3 |  |
| sharp_gap | close | 3k+ bets | 425-498 | 46.0 | -1.4 | -5.6 |  |
| sharp_gap | close | <1k bets | 280-289 | 49.2 | 1.2 | -3.2 |  |
| sharp_gap | close | pin $1-2k | 575-635 | 47.5 | -0.8 | -4.1 |  |
| sharp_gap | close | pin $2k+ | 489-592 | 45.2 | -1.1 | -6.7 |  |
| sharp_gap | close | pin limit <$1k | 218-225 | 49.2 | -0.5 | -3.8 |  |
| money_moving | close | 1-3k bets | 1059-1208 | 46.7 | -1.2 | -8.0 |  |
| money_moving | close | 3k+ bets | 428-497 | 46.3 | -1.5 | -6.1 |  |
| money_moving | close | <1k bets | 278-287 | 49.2 | 1.4 | -2.1 |  |
| money_moving | close | pin $1-2k | 575-638 | 47.4 | -1.1 | -4.4 |  |
| money_moving | close | pin $2k+ | 496-585 | 45.9 | -0.6 | -5.9 |  |
| money_moving | close | pin limit <$1k | 218-231 | 48.6 | -1.1 | -5.1 |  |
| pin_value | close | 1-3k bets | 472-443 | 51.6 | 2.9 | 3.3 |  |
| pin_value | close | 3k+ bets | 162-185 | 46.7 | -2.4 | -9.8 |  |
| pin_value | close | <1k bets | 116-101 | 53.5 | 5.2 | 7.3 |  |
| pin_value | close | pin $1-2k | 344-365 | 48.5 | -0.3 | -3.3 |  |
| pin_value | close | pin $2k+ | 229-232 | 49.7 | 2.0 | 1.2 |  |
| pin_value | close | pin limit <$1k | 179-133 | 57.4 | 7.5 | 10.3 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.9 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.9 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 403-421 | 48.9 | -1.5 | -6.9 |  |
| consensus_gap | close | 3k+ bets | 168-176 | 48.8 | -3.0 | -2.8 |  |
| consensus_gap | close | <1k bets | 100-125 | 44.4 | -4.4 | -16.4 |  |
| consensus_gap | close | pin $1-2k | 201-198 | 50.4 | -0.6 | 2.5 |  |
| consensus_gap | close | pin $2k+ | 213-195 | 52.2 | -1.8 | -2.5 |  |
| consensus_gap | close | pin limit <$1k | 75-64 | 54.0 | 4.1 | 4.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 148-125 | 54.2 | 2.4 | -0.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 268-162 | 62.3 | 3.2 | 2.6 |  |
| consensus_gap+money_moving | close | 1-3k bets | 169-217 | 43.8 | -3.3 | -6.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 105-86 | 55.0 | 4.0 | 10.9 |  |
| consensus_gap+pin_value | close | 1-3k bets | 151-152 | 49.8 | 2.8 | 3.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 168-222 | 43.1 | -3.5 | -7.4 |  |
| follow_move+money_level | close | 1-3k bets | 630-461 | 57.7 | 2.3 | -3.5 |  |
| follow_move+money_moving | close | 1-3k bets | 570-627 | 47.6 | -0.7 | -6.7 |  |
| follow_move+pin_move | close | 1-3k bets | 469-476 | 49.6 | 0.3 | -3.7 |  |
| follow_move+pin_value | close | 1-3k bets | 160-143 | 52.8 | 3.4 | 3.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 571-627 | 47.7 | -0.5 | -6.2 |  |
| money_level+money_moving | close | 1-3k bets | 733-647 | 53.1 | 0.9 | -4.1 |  |
| money_level+pin_move | close | 1-3k bets | 360-311 | 53.7 | 1.0 | -2.1 |  |
| money_level+pin_value | close | 1-3k bets | 237-204 | 53.7 | 3.9 | 0.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 714-640 | 52.7 | 0.7 | -4.2 |  |
| money_moving+pin_move | close | 1-3k bets | 377-389 | 49.2 | 1.0 | -1.1 |  |
| money_moving+pin_value | close | 1-3k bets | 212-221 | 49.0 | 0.8 | -1.2 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1017-1172 | 46.5 | -1.2 | -7.8 |  |
| pin_move+pin_value | close | 1-3k bets | 203-190 | 51.7 | 2.0 | -0.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 381-394 | 49.2 | 1.2 | -1.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 213-227 | 48.4 | 0.3 | -2.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 284-415 | 40.6 | -1.2 | -7.8 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 150-248 | 37.7 | -3.5 | -10.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 40-81 | 33.1 | -5.9 | -14.8 |  |
| follow_move+money_delta | close | 1-3k bets | 191-233 | 45.0 | 0.0 | -8.2 |  |
| money_delta+money_level | close | 1-3k bets | 119-109 | 52.2 | 4.5 | 6.2 |  |
| money_delta+money_moving | close | 1-3k bets | 269-378 | 41.6 | -1.1 | -9.3 |  |
| money_delta+pin_value | close | 1-3k bets | 82-67 | 55.0 | 7.6 | 11.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 268-375 | 41.7 | -1.1 | -9.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 137-150 | 47.7 | 2.1 | -1.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-38 | 41.5 | 2.3 | 12.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 66-47 | 58.4 | 11.1 | 13.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 163-167 | 49.4 | 6.0 | 8.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 50-42 | 54.3 | 7.7 | 19.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 173-205 | 45.8 | 4.0 | 5.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 95-117 | 44.8 | 3.2 | -0.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 168-197 | 46.0 | 4.1 | 6.7 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 33-44 | 42.9 | 2.3 | 3.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 253-328 | 43.5 | 0.5 | -4.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 132-174 | 43.1 | -0.0 | -9.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 103-93 | 52.6 | 4.6 | 2.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 246-317 | 43.7 | 0.5 | -3.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 144-149 | 49.1 | 5.0 | 4.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 46-37 | 55.4 | 7.0 | 6.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 253-328 | 43.5 | 0.5 | -4.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-51 | 30.1 | -7.4 | -17.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 135-158 | 46.1 | 3.3 | -0.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 144-244 | 37.1 | -3.9 | -11.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 139-177 | 44.0 | 0.7 | -3.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 65-110 | 37.1 | -2.6 | -11.7 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 135-158 | 46.1 | 3.3 | -0.9 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 120-214 | 35.9 | -3.9 | -11.1 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 82-143 | 36.4 | -5.3 | -20.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 36-42 | 46.2 | -1.3 | 1.8 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 63-55 | 53.4 | -0.5 | -3.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 70-97 | 41.9 | -6.6 | -1.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 51-46 | 52.6 | -0.3 | -1.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -5.0 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 59-61 | 49.2 | 1.6 | -1.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 2.8 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 69-98 | 41.3 | -6.7 | -0.2 |  |
| follow_move+money_moving | close | 3k+ bets | 211-252 | 45.6 | -2.7 | -11.2 |  |
| follow_move+pin_move | close | 3k+ bets | 204-215 | 48.7 | -1.1 | -5.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 64-75 | 46.0 | 3.3 | -0.6 |  |
| follow_move+pin_value | close | 3k+ bets | 65-67 | 49.2 | -0.7 | -7.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 98-121 | 44.7 | 1.6 | -5.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 210-251 | 45.6 | -2.3 | -10.0 |  |
| money_moving+pin_move | close | 3k+ bets | 143-183 | 43.9 | -4.3 | -12.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 71-98 | 42.0 | 0.4 | -7.1 |  |
| money_moving+pin_value | close | 3k+ bets | 79-100 | 44.1 | -4.3 | -12.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 94-118 | 44.3 | 1.3 | -5.9 |  |
| money_moving+sharp_gap | close | 3k+ bets | 415-484 | 46.2 | -1.4 | -5.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 69-85 | 44.8 | 1.4 | -1.4 |  |
| pin_move+pin_value | close | 3k+ bets | 77-87 | 47.0 | -2.7 | -11.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 65-74 | 46.8 | 2.7 | -0.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 141-184 | 43.4 | -4.5 | -12.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-25 | 39.0 | -8.9 | -25.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 64-75 | 46.0 | 3.3 | -0.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 73-101 | 42.0 | 0.2 | -7.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-18 | 48.6 | -1.6 | -7.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 79-100 | 44.1 | -4.5 | -12.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 98-121 | 44.7 | 1.6 | -5.0 |  |
| follow_move+money_delta | close | 3k+ bets | 77-104 | 42.5 | -1.7 | -11.9 |  |
| money_level+money_moving | close | 3k+ bets | 264-267 | 49.7 | -2.3 | -8.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 258-264 | 49.4 | -2.3 | -7.7 |  |
| follow_move+money_level | close | 3k+ bets | 215-187 | 53.5 | -2.4 | -9.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 30-29 | 50.8 | 4.0 | 3.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 105-92 | 53.3 | -5.3 | -11.1 |  |
| money_level+pin_move | close | 3k+ bets | 121-131 | 48.0 | -6.2 | -14.0 |  |
| money_level+pin_value | close | 3k+ bets | 77-93 | 45.3 | -5.0 | -15.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.4 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 128-170 | 43.0 | 0.7 | -7.1 |  |
| money_delta+money_moving | close | 3k+ bets | 127-160 | 44.3 | 1.6 | 0.9 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 57-81 | 41.3 | 0.4 | -8.9 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 72-103 | 41.1 | -1.0 | -11.7 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 69-102 | 40.4 | -1.8 | -13.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-32 | 41.8 | 1.6 | 17.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 37-61 | 37.8 | -3.8 | -18.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 125-157 | 44.3 | 1.7 | 1.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-91 | 44.8 | 1.8 | -2.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 36-52 | 40.9 | 0.5 | -8.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-27 | 41.3 | -8.5 | -21.4 |  |
| money_delta+money_level | close | 3k+ bets | 49-48 | 50.5 | 4.1 | 1.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 19-19 | 50.0 | 4.4 | 5.5 |  |
| money_delta+pin_value | close | 3k+ bets | 36-37 | 49.3 | 1.8 | -5.1 |  |
| money_delta+pin_move | close | 3k+ bets | 63-80 | 44.1 | -1.6 | -7.1 |  |
| money_delta+pin_rlm | close | 3k+ bets | 44-54 | 44.9 | 3.1 | -0.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 53-57 | 48.2 | 5.6 | 2.2 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.9 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 182-150 | 54.8 | 2.1 | -5.9 |  |
| money_level+sharp_gap | close | <1k bets | 187-152 | 55.2 | 2.2 | -6.2 |  |
| money_moving+sharp_gap | close | <1k bets | 272-283 | 49.0 | 1.3 | -2.5 |  |
| consensus_gap+money_level | close | <1k bets | 63-47 | 57.3 | -1.9 | -14.7 |  |
| consensus_gap+money_moving | close | <1k bets | 41-61 | 40.2 | -6.5 | -15.0 |  |
| consensus_gap+pin_move | close | <1k bets | 14-21 | 40.0 | -12.4 | -18.4 |  |
| consensus_gap+pin_value | close | <1k bets | 29-31 | 48.3 | 2.3 | 6.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 42-63 | 40.0 | -6.6 | -16.0 |  |
| money_level+pin_move | close | <1k bets | 79-74 | 51.6 | -2.0 | -7.5 |  |
| money_level+pin_value | close | <1k bets | 50-47 | 51.5 | 1.6 | -3.3 |  |
| money_moving+pin_move | close | <1k bets | 80-82 | 49.4 | 1.5 | 9.3 |  |
| money_moving+pin_value | close | <1k bets | 49-40 | 55.1 | 7.4 | 18.8 |  |
| pin_move+pin_value | close | <1k bets | 51-46 | 52.6 | 3.1 | 3.2 |  |
| pin_move+sharp_gap | close | <1k bets | 80-83 | 49.1 | 1.0 | 6.6 |  |
| pin_value+sharp_gap | close | <1k bets | 48-39 | 55.2 | 7.3 | 19.4 |  |
| follow_move+money_delta | close | <1k bets | 41-51 | 44.6 | 1.3 | 3.6 |  |
| follow_move+money_moving | close | <1k bets | 138-126 | 52.3 | 3.8 | 4.0 |  |
| follow_move+pin_move | close | <1k bets | 105-99 | 51.5 | 1.0 | 5.4 |  |
| follow_move+sharp_gap | close | <1k bets | 138-126 | 52.3 | 3.4 | 2.2 |  |
| money_delta+money_moving | close | <1k bets | 60-93 | 39.2 | -1.4 | 1.0 |  |
| money_delta+pin_move | close | <1k bets | 21-35 | 37.5 | -6.9 | -4.1 |  |
| money_delta+sharp_gap | close | <1k bets | 60-93 | 39.2 | -1.4 | 1.0 |  |
| follow_move+rlm_quiet | close | <1k bets | 76-99 | 43.4 | 1.6 | -1.3 |  |
| follow_move+rlm_ratio | close | <1k bets | 65-66 | 49.6 | 7.1 | 13.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 23-31 | 42.6 | 2.6 | 12.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 32-39 | 45.1 | 3.6 | 10.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 48-43 | 52.7 | 11.6 | 29.7 |  |
| money_moving+rlm_ratio | close | <1k bets | 65-66 | 49.6 | 7.1 | 13.7 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 39-38 | 50.6 | 10.5 | 27.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 46-43 | 51.7 | 10.3 | 25.6 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 65-66 | 49.6 | 7.1 | 13.7 |  |
| follow_move+money_level | close | <1k bets | 158-102 | 60.8 | 3.3 | -4.4 |  |
| consensus_gap+money_delta | close | <1k bets | 11-27 | 28.9 | -7.0 | -9.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 1.9 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 19-32 | 37.3 | -2.6 | 2.8 |  |
| money_moving+pin_rlm | close | <1k bets | 42-47 | 47.2 | 5.6 | 19.8 |  |
| pin_rlm+sharp_gap | close | <1k bets | 42-47 | 47.2 | 5.6 | 19.8 |  |
| money_delta+pin_value | close | <1k bets | 17-12 | 58.6 | 12.3 | 35.8 |  |
| consensus_gap+follow_move | close | <1k bets | 28-26 | 51.9 | -2.6 | -18.3 |  |
| follow_move+pin_rlm | close | <1k bets | 33-32 | 50.8 | 8.0 | 29.3 |  |
| follow_move+pin_value | close | <1k bets | 40-25 | 61.5 | 12.2 | 17.0 |  |
| pin_move+pin_rlm | close | <1k bets | 40-36 | 52.6 | 8.9 | 31.9 |  |
| pin_move+rlm_quiet | close | <1k bets | 34-30 | 53.1 | 8.4 | 37.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 33-30 | 52.4 | 7.9 | 32.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.9 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 21-17 | 55.3 | 15.2 | 59.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 33-32 | 50.8 | 8.0 | 29.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.1 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.6 | 43.4 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -4.1 | -36.2 |  |
| money_delta+money_level | close | <1k bets | 18-26 | 40.9 | -3.5 | -19.0 |  |
| money_level+rlm_ratio | close | <1k bets | 21-22 | 48.8 | 3.3 | -4.6 |  |
| money_level+pin_rlm | close | <1k bets | 13-13 | 50.0 | 4.4 | -2.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -17.0 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 79-67 | 54.1 | 1.1 | -1.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 86-103 | 45.5 | -3.3 | 2.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 76-71 | 51.7 | -0.4 | 5.6 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-21 | 47.5 | 4.8 | 27.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 106-116 | 47.7 | 0.5 | -1.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 22-18 | 55.0 | 9.9 | 15.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 84-101 | 45.4 | -2.8 | 3.4 |  |
| follow_move+money_moving | close | pin $1-2k | 325-354 | 47.9 | -0.9 | -4.5 |  |
| follow_move+pin_move | close | pin $1-2k | 349-366 | 48.8 | -1.0 | -3.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 113-114 | 49.8 | 4.5 | 10.9 |  |
| follow_move+pin_value | close | pin $1-2k | 124-128 | 49.2 | -0.5 | -7.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 160-164 | 49.4 | 4.1 | 6.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 329-353 | 48.2 | -0.6 | -4.0 |  |
| money_moving+pin_move | close | pin $1-2k | 282-302 | 48.3 | -0.5 | -0.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 128-136 | 48.5 | 4.2 | 11.6 |  |
| money_moving+pin_value | close | pin $1-2k | 144-172 | 45.6 | -2.8 | -8.6 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 157-157 | 50.0 | 4.5 | 8.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 558-618 | 47.4 | -0.9 | -3.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 129-126 | 50.6 | 5.4 | 14.8 |  |
| pin_move+pin_value | close | pin $1-2k | 147-169 | 46.5 | -3.4 | -11.1 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 124-114 | 52.1 | 5.9 | 14.3 |  |
| pin_move+sharp_gap | close | pin $1-2k | 285-307 | 48.1 | -0.4 | -1.1 |  |
| pin_rlm+pin_value | close | pin $1-2k | 32-38 | 45.7 | -2.9 | -8.5 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 113-114 | 49.8 | 4.5 | 10.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 132-143 | 48.0 | 4.0 | 10.1 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 36-34 | 51.4 | 2.3 | -2.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 143-168 | 46.0 | -2.4 | -7.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 160-164 | 49.4 | 4.1 | 6.7 |  |
| follow_move+money_level | close | pin $1-2k | 324-289 | 52.9 | -1.0 | -6.9 |  |
| money_level+rlm_ratio | close | pin $1-2k | 65-52 | 55.6 | 7.7 | 8.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 368-378 | 49.3 | -2.0 | -8.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-18 | 37.9 | -4.4 | -12.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 152-208 | 42.2 | -1.8 | -6.4 |  |
| money_level+money_moving | close | pin $1-2k | 370-381 | 49.3 | -2.2 | -9.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 123-100 | 55.2 | -1.7 | -5.9 |  |
| money_level+pin_value | close | pin $1-2k | 163-165 | 49.7 | -0.2 | -7.3 |  |
| money_level+pin_move | close | pin $1-2k | 257-252 | 50.5 | -1.9 | -7.4 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 92-114 | 44.7 | 0.8 | 4.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 107-127 | 45.7 | 0.4 | 4.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 56-76 | 42.4 | -1.2 | 6.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 74-98 | 43.0 | -0.1 | 3.8 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 92-115 | 44.4 | 0.5 | 3.2 |  |
| money_level+pin_rlm | close | pin $1-2k | 45-37 | 54.9 | 8.2 | 7.9 |  |
| follow_move+money_delta | close | pin $1-2k | 119-131 | 47.6 | 1.7 | -1.3 |  |
| money_delta+money_moving | close | pin $1-2k | 160-182 | 46.8 | 2.6 | 4.2 |  |
| money_delta+pin_move | close | pin $1-2k | 111-111 | 50.0 | 3.3 | 6.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 76-84 | 47.5 | 4.3 | 6.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 87-93 | 48.3 | 3.7 | 3.0 |  |
| money_delta+sharp_gap | close | pin $1-2k | 160-180 | 47.1 | 2.8 | 4.8 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.9 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 68-60 | 53.1 | 5.1 | 3.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 26-31 | 45.6 | 4.4 | 30.7 |  |
| money_delta+pin_value | close | pin $1-2k | 65-59 | 52.4 | 4.3 | 7.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 48-78 | 38.1 | -5.1 | -13.8 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 29-47 | 38.2 | -11.0 | -26.3 |  |
| consensus_gap+follow_move | close | pin $2k+ | 70-54 | 56.5 | 0.2 | -6.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-38 | 32.1 | -5.0 | -33.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 142-102 | 58.2 | -4.6 | -9.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 78-111 | 41.3 | -6.9 | -9.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 68-62 | 52.3 | 0.1 | -2.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 78-80 | 49.4 | 4.1 | 6.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-18 | 25.0 | -10.5 | -45.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 79-115 | 40.7 | -7.4 | -8.8 |  |
| follow_move+money_delta | close | pin $2k+ | 71-101 | 41.3 | 0.4 | -10.5 |  |
| follow_move+money_level | close | pin $2k+ | 272-199 | 57.7 | -0.9 | -6.5 |  |
| follow_move+money_moving | close | pin $2k+ | 232-267 | 46.5 | -0.3 | -8.0 |  |
| follow_move+pin_move | close | pin $2k+ | 318-310 | 50.6 | 1.3 | -1.6 |  |
| follow_move+pin_value | close | pin $2k+ | 72-58 | 55.4 | 6.4 | 11.9 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 87-137 | 38.8 | 1.7 | -9.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 227-267 | 46.0 | -0.6 | -8.5 |  |
| money_delta+money_level | close | pin $2k+ | 45-44 | 50.6 | 5.8 | 3.4 |  |
| money_delta+money_moving | close | pin $2k+ | 125-185 | 40.3 | 1.4 | -6.7 |  |
| money_delta+pin_move | close | pin $2k+ | 70-104 | 40.2 | -1.8 | -11.6 |  |
| money_delta+pin_value | close | pin $2k+ | 40-43 | 48.2 | 3.2 | -2.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 44-70 | 38.6 | 1.4 | -11.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 123-184 | 40.1 | 1.1 | -7.2 |  |
| money_level+money_moving | close | pin $2k+ | 329-318 | 50.9 | -1.7 | -7.6 |  |
| money_level+pin_move | close | pin $2k+ | 211-179 | 54.1 | -1.5 | -5.5 |  |
| money_level+pin_value | close | pin $2k+ | 107-106 | 50.2 | 0.1 | -6.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 27-33 | 45.0 | 0.2 | -7.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 324-321 | 50.2 | -2.2 | -8.1 |  |
| money_moving+pin_move | close | pin $2k+ | 214-245 | 46.6 | 0.0 | -4.6 |  |
| money_moving+pin_value | close | pin $2k+ | 114-128 | 47.1 | 0.2 | -0.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 87-135 | 39.2 | 2.1 | -8.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 483-579 | 45.5 | -0.8 | -6.2 |  |
| pin_move+pin_value | close | pin $2k+ | 106-96 | 52.5 | 3.5 | 0.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 69-95 | 42.1 | 3.9 | -0.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 212-247 | 46.2 | -0.3 | -4.9 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-11 | 52.2 | 5.4 | 1.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 114-132 | 46.3 | -0.7 | -1.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 87-137 | 38.8 | 1.7 | -9.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-34 | 27.7 | -7.1 | -23.0 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -3.1 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 70-108 | 39.3 | 3.2 | -6.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 143-186 | 43.5 | 5.6 | 2.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 93-154 | 37.7 | 2.0 | -5.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 69-107 | 39.2 | 3.7 | -6.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 81-108 | 42.9 | 5.4 | 3.4 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 101-127 | 44.3 | 5.2 | 2.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 44-81 | 35.2 | 2.3 | -9.7 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 70-108 | 39.3 | 3.2 | -6.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 93-156 | 37.3 | 1.6 | -5.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 52-92 | 36.1 | 3.0 | -9.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 68-108 | 38.6 | 3.1 | -7.8 |  |
| money_delta+pin_rlm | close | pin $2k+ | 49-88 | 35.8 | -0.0 | -10.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 28-23 | 54.9 | 11.0 | 11.7 |  |
| pin_rlm+pin_value | close | pin $2k+ | 18-24 | 42.9 | 0.9 | 5.4 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 40-65 | 38.1 | 0.7 | -13.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-15 | 50.0 | 4.8 | 28.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 50-58 | 46.3 | -3.3 | -11.1 |  |
| money_level+money_moving | close | pin limit <$1k | 127-133 | 48.8 | -1.0 | -6.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 122-127 | 49.0 | -0.9 | -6.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 206-213 | 49.2 | -0.5 | -3.8 |  |
| consensus_gap+money_level | close | pin limit <$1k | 40-36 | 52.6 | 2.2 | -2.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 26-20 | 56.5 | 7.5 | 16.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 56-48 | 53.8 | 4.4 | 5.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 128-136 | 48.5 | -1.2 | -7.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 132-135 | 49.4 | -0.2 | -5.2 |  |
| money_level+pin_move | close | pin limit <$1k | 92-88 | 51.1 | 1.2 | -2.6 |  |
| money_level+pin_value | close | pin limit <$1k | 94-74 | 56.0 | 6.0 | 5.9 |  |
| pin_move+pin_value | close | pin limit <$1k | 78-59 | 56.9 | 7.1 | 11.5 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 29-17 | 63.0 | 13.5 | 17.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 35-33 | 51.5 | 2.6 | 4.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 37-35 | 51.4 | 2.3 | 3.4 |  |
| follow_move+money_level | close | pin limit <$1k | 103-105 | 49.5 | -0.6 | -6.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 111-117 | 48.7 | -1.1 | -6.8 |  |
| follow_move+pin_value | close | pin limit <$1k | 69-50 | 58.0 | 8.2 | 10.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 104-110 | 48.6 | -1.1 | -5.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 82-62 | 56.9 | 7.3 | 11.2 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 105-110 | 48.8 | -0.8 | -4.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 83-67 | 55.3 | 5.6 | 8.0 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 82-77 | 51.6 | 1.8 | -0.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 52-48 | 52.0 | 2.4 | -0.1 |  |
| money_delta+money_moving | close | pin limit <$1k | 72-74 | 49.3 | -0.2 | -2.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-9 | 57.1 | 9.3 | 29.4 |  |
| money_delta+money_level | close | pin limit <$1k | 28-31 | 47.5 | -2.4 | -9.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 30-14 | 68.2 | 18.7 | 39.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 71-72 | 49.7 | 0.1 | -1.8 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 40-50 | 44.4 | -4.9 | -9.9 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.8 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 33-31 | 51.6 | 2.6 | 5.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 60-52 | 53.6 | 4.3 | 10.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 62-54 | 53.4 | 4.0 | 6.3 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-11 | 70.3 | 20.9 | 46.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 63-54 | 53.8 | 4.6 | 10.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.5 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 24-15 | 61.5 | 11.6 | 17.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 22-24 | 47.8 | -1.3 | -8.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 39-44 | 47.0 | -2.5 | -9.6 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 49-43 | 53.3 | 3.7 | 2.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 80-65 | 55.2 | 5.6 | 6.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 41-38 | 51.9 | 2.4 | -0.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 46-47 | 49.5 | -0.1 | -4.9 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 75-62 | 54.7 | 5.2 | 5.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 49-44 | 52.7 | 3.2 | 1.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 22-22 | 50.0 | 0.9 | -3.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 49-43 | 53.3 | 3.7 | 2.4 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 45-37 | 54.9 | 5.4 | 5.4 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 80-65 | 55.2 | 5.6 | 6.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 6.9 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-24 | 54.7 | 5.2 | 6.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 24-13 | 64.9 | 14.9 | 24.2 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 63-75 | 45.7 | 8.3 | 22.0 | 0.52 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.2 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-31 | 40.4 | -9.8 | -22.1 | 0.19 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.6 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-21 | 41.7 | -8.7 | -22.0 | 0.32 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.2 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.7 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -19.3 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.5 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.6 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 974-842 | 53.6 | 3.1 | -1.0 | 0.12 |
| follow_move | early | pin $1-2k | 47-39 | 54.7 | 5.5 | 5.1 | -0.41 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 70-65 | 51.9 | 2.0 | -1.8 | -0.15 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.6 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.1 | 59.7 | 0.33 |
| money_level | early | <1k bets | 246-167 | 59.6 | 1.0 | -6.1 | -0.26 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 3.2 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.0 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 199-177 | 52.9 | 4.0 | 6.0 | 0.26 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 147-124 | 54.2 | 3.8 | 4.8 | 0.17 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.7 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.3 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 68-71 | 48.9 | -0.2 | -7.5 | 0.13 |
| pin_value | early | pin $1-2k | 22-33 | 40.0 | -7.4 | -24.9 | 0.23 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 60-49 | 55.0 | 5.3 | 4.2 | 0.06 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.3 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.1 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 486-520 | 48.3 | -2.0 | -8.2 | 0.44 |
| consensus_gap | early | pin $1-2k | 29-30 | 49.2 | -0.4 | -8.5 | 0.44 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-42 | 40.8 | -9.2 | -18.1 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.1 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.6 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.7 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.2 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.1 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.2 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 18.9 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.7 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.6 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.4 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.6 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.9 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.8 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.2 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.6 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.1 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.3 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.8 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.5 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.1 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 77-66 | 53.8 | 0.6 | 1.5 | 0.99 |
| consensus_gap+money_level | early | <1k bets | 63-42 | 60.0 | -3.5 | -7.3 | -0.13 |
| consensus_gap+sharp_gap | early | <1k bets | 44-59 | 42.7 | -7.7 | -10.3 | 0.48 |
| follow_move+money_level | early | <1k bets | 118-55 | 68.2 | 8.6 | 1.5 | 0.0 |
| follow_move+sharp_gap | early | <1k bets | 100-59 | 62.9 | 13.8 | 25.9 | 0.47 |
| money_level+sharp_gap | early | <1k bets | 137-91 | 60.1 | 4.4 | -1.4 | -0.02 |
| follow_move+money_moving | early | <1k bets | 72-49 | 59.5 | 8.6 | 23.0 | 0.41 |
| money_level+money_moving | early | <1k bets | 85-55 | 60.7 | 3.6 | -2.2 | -0.12 |
| money_moving+sharp_gap | early | <1k bets | 90-75 | 54.5 | 6.3 | 14.6 | 0.34 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.6 | -4.6 | 0.59 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 63-75 | 45.7 | 8.3 | 22.0 | 0.52 |
| money_moving+rlm_quiet | early | <1k bets | 23-24 | 48.9 | 9.8 | 54.9 | 0.65 |
| rlm_quiet+sharp_gap | early | <1k bets | 29-27 | 51.8 | 14.3 | 52.1 | 0.28 |
| follow_move+rlm_ratio | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| rlm_quiet+rlm_ratio | early | <1k bets | 26-21 | 55.3 | 18.4 | 69.1 | 0.13 |
| rlm_ratio+sharp_gap | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| pin_move+pin_value | early | <1k bets | 8-15 | 34.8 | -15.5 | -33.6 | 0.23 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.3 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-30 | 47.4 | 0.0 | -11.2 | 0.28 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.5 | -52.3 | -0.45 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.5 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.8 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -17.9 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.7 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.5 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.1 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.4 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -29.0 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.4 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -19.3 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.7 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.5 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.5 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-14 | 58.8 | 19.4 | 91.1 | 1.05 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 7.9 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.4 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.7 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 4.4 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 4.4 | -35.8 | -1.27 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.1 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.5 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.7 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.1 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 1.4 | 6.2 | 0.21 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -17.8 | -20.5 | 0.3 |
| consensus_gap+pin_value | early | pin $1-2k | 10-12 | 45.5 | 1.8 | -16.2 | 0.26 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.2 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 1.0 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 9-8 | 52.9 | -7.8 | -22.9 | 0.11 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.6 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.8 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -13.8 | 16.0 | -2.38 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.1 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.1 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 16-10 | 61.5 | 1.0 | -3.9 | -0.3 |
| money_moving+sharp_gap | early | pin $1-2k | 5-10 | 33.3 | -20.9 | -49.3 | 0.18 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 7-7 | 50.0 | 0.0 | -4.2 | 0.37 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 2.6 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.2 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.0 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.3 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.1 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.4 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-5 | 50.0 | -4.2 | -17.1 | -0.85 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -43.0 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.0 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -43.0 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.5 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 2-3 | 40.0 | -9.4 | -30.0 | 0.12 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.1 | -63.3 | 0.4 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.0 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.0 | -31.3 | 0.13 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.1 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.1 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.1 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.1 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.4 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 28-20 | 58.3 | 8.8 | 8.7 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.2 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.0 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.2 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 23-23 | 50.0 | 1.2 | -5.9 | 0.31 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.0 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.4 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 22-17 | 56.4 | 7.0 | 6.8 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.9 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.3 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.0 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.6 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.5 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.9 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.5 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.3 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-12 | 36.8 | -13.8 | -29.2 | 0.27 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.5 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.0 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.7 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 168-247 | 40.5 | -1.7 | -7.8 |  |
| rlm_quiet | close | 3k+ bets | 84-110 | 43.3 | 0.8 | -6.5 |  |
| rlm_quiet | close | <1k bets | 54-71 | 43.2 | 0.7 | 0.6 |  |
| rlm_quiet | close | pin $1-2k | 106-127 | 45.5 | 0.8 | -0.4 |  |
| rlm_quiet | close | pin $2k+ | 90-123 | 42.3 | 3.7 | 4.2 |  |
| rlm_quiet | close | pin limit <$1k | 46-41 | 52.9 | 3.4 | 2.0 |  |
| pin_move | close | 1-3k bets | 345-328 | 51.3 | 2.3 | 1.3 |  |
| pin_move | close | 3k+ bets | 145-163 | 47.1 | -3.0 | -7.6 |  |
| pin_move | close | <1k bets | 86-78 | 52.4 | 2.6 | 10.1 |  |
| pin_move | close | pin $1-2k | 262-252 | 51.0 | 1.5 | 2.0 |  |
| pin_move | close | pin $2k+ | 238-239 | 49.9 | 0.8 | 0.1 |  |
| pin_move | close | pin limit <$1k | 76-81 | 48.4 | -1.4 | -7.4 |  |
| money_delta | close | 1-3k bets | 181-214 | 45.8 | 2.1 | -4.3 |  |
| money_delta | close | 3k+ bets | 87-98 | 47.0 | 3.1 | -0.5 |  |
| money_delta | close | <1k bets | 43-58 | 42.6 | -0.6 | 16.3 |  |
| money_delta | close | pin $1-2k | 115-117 | 49.6 | 4.0 | 7.8 |  |
| money_delta | close | pin $2k+ | 92-122 | 43.0 | 2.1 | -2.3 |  |
| money_delta | close | pin limit <$1k | 40-35 | 53.3 | 3.9 | 2.4 |  |
| pin_rlm | close | 1-3k bets | 86-111 | 43.7 | 2.4 | -4.8 |  |
| pin_rlm | close | 3k+ bets | 41-55 | 42.7 | 1.2 | -5.2 |  |
| pin_rlm | close | <1k bets | 21-26 | 44.7 | 2.3 | 27.6 |  |
| pin_rlm | close | pin $1-2k | 71-77 | 48.0 | 3.9 | 9.4 |  |
| pin_rlm | close | pin $2k+ | 55-90 | 37.9 | 1.6 | -7.3 |  |
| pin_rlm | close | pin limit <$1k | 22-25 | 46.8 | -2.4 | -10.0 |  |
| follow_move | close | 1-3k bets | 508-532 | 48.8 | -0.4 | -5.7 |  |
| follow_move | close | 3k+ bets | 212-228 | 48.2 | -1.5 | -8.5 |  |
| follow_move | close | <1k bets | 164-146 | 52.9 | 2.9 | 0.7 |  |
| follow_move | close | pin $1-2k | 299-292 | 50.6 | 1.0 | -1.9 |  |
| follow_move | close | pin $2k+ | 279-280 | 49.9 | 0.2 | -2.6 |  |
| follow_move | close | pin limit <$1k | 101-98 | 50.8 | 0.8 | -3.2 |  |
| rlm_ratio | close | 1-3k bets | 127-173 | 42.3 | 0.5 | -5.2 |  |
| rlm_ratio | close | 3k+ bets | 50-77 | 39.4 | -2.8 | -17.1 |  |
| rlm_ratio | close | <1k bets | 39-40 | 49.4 | 6.9 | 22.2 |  |
| rlm_ratio | close | pin $1-2k | 90-91 | 49.7 | 5.2 | 10.0 |  |
| rlm_ratio | close | pin $2k+ | 49-84 | 36.8 | 0.1 | -11.1 |  |
| rlm_ratio | close | pin limit <$1k | 36-31 | 53.7 | 4.4 | 3.2 |  |
| money_level | close | 1-3k bets | 662-515 | 56.2 | 1.3 | -4.5 |  |
| money_level | close | 3k+ bets | 263-251 | 51.2 | -3.4 | -10.8 |  |
| money_level | close | <1k bets | 200-136 | 59.5 | 4.0 | -2.9 |  |
| money_level | close | pin $1-2k | 335-327 | 50.6 | -2.8 | -11.0 |  |
| money_level | close | pin $2k+ | 343-285 | 54.6 | -2.1 | -8.7 |  |
| money_level | close | pin limit <$1k | 109-108 | 50.2 | -0.2 | -4.9 |  |
| sharp_gap | close | 1-3k bets | 525-595 | 46.9 | -0.9 | -8.3 |  |
| sharp_gap | close | 3k+ bets | 215-280 | 43.4 | -4.0 | -13.4 |  |
| sharp_gap | close | <1k bets | 166-152 | 52.2 | 4.1 | 5.8 |  |
| sharp_gap | close | pin $1-2k | 300-331 | 47.5 | -0.4 | -3.2 |  |
| sharp_gap | close | pin $2k+ | 266-337 | 44.1 | -2.3 | -9.8 |  |
| sharp_gap | close | pin limit <$1k | 103-103 | 50.0 | 0.3 | -4.5 |  |
| money_moving | close | 1-3k bets | 534-591 | 47.5 | -0.5 | -7.3 |  |
| money_moving | close | 3k+ bets | 219-277 | 44.2 | -3.7 | -12.9 |  |
| money_moving | close | <1k bets | 166-150 | 52.5 | 4.4 | 7.0 |  |
| money_moving | close | pin $1-2k | 304-329 | 48.0 | -0.1 | -2.6 |  |
| money_moving | close | pin $2k+ | 272-332 | 45.0 | -1.6 | -8.5 |  |
| money_moving | close | pin limit <$1k | 107-104 | 50.7 | 1.0 | -3.1 |  |
| pin_value | close | 1-3k bets | 252-213 | 54.2 | 4.7 | 6.2 |  |
| pin_value | close | 3k+ bets | 81-99 | 45.0 | -4.7 | -14.3 |  |
| pin_value | close | <1k bets | 62-57 | 52.1 | 3.1 | 4.6 |  |
| pin_value | close | pin $1-2k | 181-181 | 50.0 | 0.6 | -1.9 |  |
| pin_value | close | pin $2k+ | 130-119 | 52.2 | 3.1 | 3.8 |  |
| pin_value | close | pin limit <$1k | 86-70 | 55.1 | 5.1 | 4.8 |  |
| consensus_gap | close | 1-3k bets | 194-147 | 56.9 | 3.5 | 0.8 |  |
| consensus_gap | close | 3k+ bets | 87-81 | 51.8 | -3.9 | -11.1 |  |
| consensus_gap | close | <1k bets | 60-47 | 56.1 | 2.5 | -0.6 |  |
| consensus_gap | close | pin $1-2k | 93-79 | 54.1 | 1.0 | 7.3 |  |
| consensus_gap | close | pin $2k+ | 130-90 | 59.1 | 1.5 | 1.0 |  |
| consensus_gap | close | pin limit <$1k | 25-21 | 54.3 | 5.1 | 3.3 |  |
| follow_move+pin_move | close | 1-3k bets | 246-252 | 49.4 | 0.6 | -2.3 |  |
| money_delta+money_moving | close | 1-3k bets | 130-177 | 42.3 | 0.1 | -8.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 130-176 | 42.5 | 0.3 | -8.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 518-581 | 47.1 | -0.7 | -7.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 128-68 | 65.3 | 5.6 | 2.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 168-247 | 40.5 | -1.7 | -7.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 87-109 | 44.4 | 1.2 | -1.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 60-45 | 57.1 | 5.1 | 1.0 |  |
| follow_move+money_level | close | 1-3k bets | 260-209 | 55.4 | 0.5 | -4.5 |  |
| money_level+money_moving | close | 1-3k bets | 355-315 | 53.0 | 0.8 | -4.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 347-314 | 52.5 | 0.4 | -5.6 |  |
| consensus_gap+money_moving | close | 1-3k bets | 72-68 | 51.4 | 1.6 | -0.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 52-33 | 61.2 | 10.3 | 21.2 |  |
| consensus_gap+pin_value | close | 1-3k bets | 65-52 | 55.6 | 6.8 | 11.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 73-70 | 51.0 | 1.5 | -1.2 |  |
| follow_move+money_moving | close | 1-3k bets | 268-310 | 46.4 | -1.1 | -6.7 |  |
| follow_move+pin_value | close | 1-3k bets | 86-67 | 56.2 | 5.8 | 12.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 268-312 | 46.2 | -1.2 | -7.1 |  |
| money_level+pin_move | close | 1-3k bets | 167-138 | 54.8 | 2.0 | -0.1 |  |
| money_level+pin_value | close | 1-3k bets | 126-105 | 54.5 | 4.3 | 1.7 |  |
| money_moving+pin_move | close | 1-3k bets | 185-182 | 50.4 | 3.0 | 1.0 |  |
| money_moving+pin_value | close | 1-3k bets | 112-100 | 52.8 | 3.9 | 3.7 |  |
| pin_move+pin_value | close | 1-3k bets | 104-93 | 52.8 | 2.5 | -0.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 182-187 | 49.3 | 2.1 | -1.1 |  |
| pin_value+sharp_gap | close | 1-3k bets | 111-103 | 51.9 | 2.8 | 1.8 |  |
| follow_move+money_delta | close | 1-3k bets | 96-124 | 43.6 | 0.1 | -9.0 |  |
| money_delta+pin_move | close | 1-3k bets | 67-70 | 48.9 | 5.2 | -2.6 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 51-90 | 36.2 | -4.9 | -20.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 127-173 | 42.3 | 0.5 | -5.2 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 89-141 | 38.7 | -2.2 | -8.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 126-167 | 43.0 | 1.1 | -3.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 70-126 | 35.7 | -4.1 | -11.9 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 88-144 | 37.9 | -3.0 | -10.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 127-173 | 42.3 | 0.5 | -5.2 |  |
| money_delta+money_level | close | 1-3k bets | 45-37 | 54.9 | 7.9 | 8.2 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-21 | 32.3 | -6.9 | -32.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 14-14 | 50.0 | 10.0 | 3.2 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 66-97 | 40.5 | -0.8 | -12.5 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-11 | 47.6 | 6.8 | 2.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 27-18 | 60.0 | 14.1 | 17.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 86-106 | 44.8 | 3.4 | -2.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 86-111 | 43.7 | 2.4 | -4.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 44-37 | 54.3 | 8.1 | 6.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 15-17 | 46.9 | 6.4 | 9.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 73-86 | 45.9 | 4.3 | 1.7 |  |
| money_delta+pin_rlm | close | 1-3k bets | 46-63 | 42.2 | 2.0 | -14.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 84-89 | 48.6 | 6.1 | 5.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 77-81 | 48.7 | 5.8 | 6.8 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 41-68 | 37.6 | -2.3 | -9.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 73-86 | 45.9 | 4.3 | 1.7 |  |
| money_delta+pin_value | close | 1-3k bets | 38-22 | 63.3 | 16.3 | 30.5 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 22-22 | 50.0 | 1.1 | 18.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 21-15 | 58.3 | 9.5 | 11.5 |  |
| pin_rlm+pin_value | close | 1-3k bets | 21-18 | 53.8 | 6.7 | 3.4 |  |
| money_level+money_moving | close | 3k+ bets | 122-146 | 45.5 | -6.5 | -16.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 117-146 | 44.5 | -7.2 | -16.8 |  |
| money_moving+sharp_gap | close | 3k+ bets | 213-274 | 43.7 | -3.9 | -13.0 |  |
| follow_move+money_delta | close | 3k+ bets | 39-57 | 40.6 | -3.1 | -16.1 |  |
| follow_move+money_level | close | 3k+ bets | 96-97 | 49.7 | -6.0 | -16.2 |  |
| follow_move+money_moving | close | 3k+ bets | 110-146 | 43.0 | -4.9 | -17.0 |  |
| follow_move+pin_move | close | 3k+ bets | 112-125 | 47.3 | -2.5 | -8.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 34-44 | 43.6 | 2.0 | -7.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 50-77 | 39.4 | -2.8 | -17.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 107-146 | 42.3 | -5.1 | -16.6 |  |
| money_delta+money_level | close | 3k+ bets | 18-26 | 40.9 | -6.0 | -18.1 |  |
| money_delta+money_moving | close | 3k+ bets | 67-77 | 46.5 | 3.4 | 0.4 |  |
| money_delta+pin_move | close | 3k+ bets | 28-38 | 42.4 | -3.5 | -7.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 23-27 | 46.0 | 4.1 | 5.3 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 25-33 | 43.1 | 1.9 | -9.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 67-77 | 46.5 | 3.4 | 0.4 |  |
| money_level+pin_move | close | 3k+ bets | 55-70 | 44.0 | -11.1 | -23.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 4-10 | 28.6 | -17.8 | -44.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 7-17 | 29.2 | -17.1 | -43.8 |  |
| money_moving+pin_move | close | 3k+ bets | 72-100 | 41.9 | -6.6 | -15.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 40-53 | 43.0 | 1.6 | -4.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 48-76 | 38.7 | -3.4 | -18.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 38-45 | 45.8 | 2.6 | 1.1 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 32-42 | 43.2 | 0.3 | -9.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 70-101 | 40.9 | -7.1 | -16.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 34-44 | 43.6 | 2.0 | -7.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 41-55 | 42.7 | 1.2 | -5.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 50-77 | 39.4 | -2.8 | -17.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 61-48 | 56.0 | -4.0 | -9.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 37-45 | 45.1 | -7.3 | -17.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-46 | 43.2 | -8.5 | -19.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 84-110 | 43.3 | 0.8 | -6.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 48-61 | 44.0 | 1.1 | -4.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 0.6 | -10.0 |  |
| money_level+pin_value | close | 3k+ bets | 32-50 | 39.0 | -11.6 | -26.8 |  |
| money_moving+pin_value | close | 3k+ bets | 39-51 | 43.3 | -6.2 | -17.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 39-52 | 42.9 | -6.9 | -17.9 |  |
| consensus_gap+follow_move | close | 3k+ bets | 33-28 | 54.1 | -3.0 | -9.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 24-28 | 46.2 | -2.9 | -9.8 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 48-71 | 40.3 | -2.2 | -15.8 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 49-71 | 40.8 | -1.6 | -14.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 25-35 | 41.7 | 1.5 | -9.8 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 38-57 | 40.0 | -1.0 | -14.0 |  |
| pin_move+pin_value | close | 3k+ bets | 44-47 | 48.4 | -1.8 | -8.7 |  |
| follow_move+pin_value | close | 3k+ bets | 32-34 | 48.5 | -1.9 | -8.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 11-9 | 55.0 | 12.8 | 16.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 29-27 | 51.8 | -2.8 | -8.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 0.9 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 18-18 | 50.0 | 1.0 | -1.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | -5.7 | -15.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -4.1 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.1 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-10 | 50.0 | 0.7 | -5.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-8 | 50.0 | 0.3 | -4.7 |  |
| consensus_gap+money_level | close | <1k bets | 45-20 | 69.2 | 8.5 | 2.4 |  |
| consensus_gap+money_moving | close | <1k bets | 24-21 | 53.3 | 1.4 | 10.3 |  |
| consensus_gap+pin_value | close | <1k bets | 15-17 | 46.9 | -2.0 | -1.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 25-22 | 53.2 | 1.4 | 8.6 |  |
| follow_move+pin_move | close | <1k bets | 63-57 | 52.5 | 2.4 | 14.3 |  |
| follow_move+rlm_quiet | close | <1k bets | 54-71 | 43.2 | 0.7 | 0.6 |  |
| money_level+money_moving | close | <1k bets | 106-73 | 59.2 | 6.3 | 1.3 |  |
| money_level+pin_value | close | <1k bets | 32-30 | 51.6 | 1.8 | -2.8 |  |
| money_level+sharp_gap | close | <1k bets | 108-75 | 59.0 | 6.0 | 0.3 |  |
| money_moving+pin_value | close | <1k bets | 32-24 | 57.1 | 8.3 | 21.2 |  |
| money_moving+sharp_gap | close | <1k bets | 162-148 | 52.3 | 4.3 | 7.1 |  |
| pin_move+rlm_quiet | close | <1k bets | 24-20 | 54.5 | 9.5 | 50.2 |  |
| pin_value+sharp_gap | close | <1k bets | 31-24 | 56.4 | 7.6 | 19.9 |  |
| follow_move+money_moving | close | <1k bets | 84-63 | 57.1 | 9.2 | 18.2 |  |
| follow_move+sharp_gap | close | <1k bets | 82-63 | 56.6 | 8.5 | 17.2 |  |
| money_level+pin_move | close | <1k bets | 45-39 | 53.6 | 0.5 | -2.5 |  |
| money_moving+rlm_quiet | close | <1k bets | 34-31 | 52.3 | 10.7 | 33.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 33-30 | 52.4 | 10.7 | 34.8 |  |
| follow_move+money_delta | close | <1k bets | 23-31 | 42.6 | -1.5 | 8.5 |  |
| follow_move+pin_rlm | close | <1k bets | 17-21 | 44.7 | 1.9 | 37.9 |  |
| follow_move+pin_value | close | <1k bets | 22-13 | 62.9 | 13.0 | 19.8 |  |
| follow_move+rlm_ratio | close | <1k bets | 39-40 | 49.4 | 6.9 | 22.2 |  |
| money_delta+money_moving | close | <1k bets | 33-47 | 41.2 | 0.0 | 22.9 |  |
| money_delta+pin_move | close | <1k bets | 8-18 | 30.8 | -14.1 | 9.0 |  |
| money_delta+pin_rlm | close | <1k bets | 7-18 | 28.0 | -13.3 | 5.9 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.9 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 15-21 | 41.7 | 0.9 | 20.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 16-24 | 40.0 | -1.5 | 13.2 |  |
| money_delta+sharp_gap | close | <1k bets | 33-47 | 41.2 | 0.0 | 22.9 |  |
| money_moving+pin_move | close | <1k bets | 44-41 | 51.8 | 4.0 | 21.5 |  |
| money_moving+pin_rlm | close | <1k bets | 21-26 | 44.7 | 2.3 | 27.6 |  |
| money_moving+rlm_ratio | close | <1k bets | 39-40 | 49.4 | 6.9 | 22.2 |  |
| pin_move+pin_rlm | close | <1k bets | 21-20 | 51.2 | 7.2 | 46.3 |  |
| pin_move+pin_value | close | <1k bets | 26-26 | 50.0 | -0.2 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 17-17 | 50.0 | 5.8 | 54.1 |  |
| pin_move+sharp_gap | close | <1k bets | 44-41 | 51.8 | 4.0 | 21.5 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 13.4 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 14-12 | 53.8 | 14.1 | 79.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 17-21 | 44.7 | 1.9 | 37.9 |  |
| pin_rlm+sharp_gap | close | <1k bets | 21-26 | 44.7 | 2.3 | 27.6 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.5 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.8 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 29-28 | 50.9 | 10.0 | 35.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 39-40 | 49.4 | 6.9 | 22.2 |  |
| consensus_gap+follow_move | close | <1k bets | 19-6 | 76.0 | 17.0 | 20.1 |  |
| consensus_gap+pin_move | close | <1k bets | 8-8 | 50.0 | -4.7 | -8.9 |  |
| follow_move+money_level | close | <1k bets | 83-43 | 65.9 | 9.0 | 7.0 |  |
| money_delta+money_level | close | <1k bets | 6-9 | 40.0 | -5.8 | -19.3 |  |
| money_level+pin_rlm | close | <1k bets | 4-7 | 36.4 | -12.4 | -31.3 |  |
| money_level+rlm_ratio | close | <1k bets | 8-9 | 47.1 | 1.3 | -8.8 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 16.7 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.3 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 1.6 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 54.1 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 83-90 | 48.0 | 4.1 | 9.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 83-90 | 48.0 | 4.1 | 9.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 295-322 | 47.8 | -0.2 | -2.3 |  |
| consensus_gap+follow_move | close | pin $1-2k | 38-21 | 64.4 | 10.0 | 11.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 60-44 | 57.7 | 0.5 | -5.3 |  |
| consensus_gap+money_moving | close | pin $1-2k | 33-39 | 45.8 | -3.5 | 12.0 |  |
| consensus_gap+pin_move | close | pin $1-2k | 34-28 | 54.8 | 3.1 | 6.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 41-46 | 47.1 | -1.7 | 2.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 33-39 | 45.8 | -3.5 | 12.4 |  |
| follow_move+money_level | close | pin $1-2k | 146-120 | 54.9 | 1.3 | -2.8 |  |
| follow_move+money_moving | close | pin $1-2k | 173-167 | 50.9 | 2.9 | 3.0 |  |
| follow_move+pin_move | close | pin $1-2k | 185-194 | 48.8 | -0.4 | -0.8 |  |
| follow_move+pin_value | close | pin $1-2k | 68-61 | 52.7 | 2.6 | -0.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 174-169 | 50.7 | 2.6 | 2.7 |  |
| money_level+money_moving | close | pin $1-2k | 174-185 | 48.5 | -2.7 | -11.2 |  |
| money_level+pin_move | close | pin $1-2k | 115-119 | 49.1 | -3.0 | -9.3 |  |
| money_level+pin_value | close | pin $1-2k | 89-88 | 50.3 | 0.4 | -6.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 171-186 | 47.9 | -3.1 | -11.9 |  |
| money_moving+pin_move | close | pin $1-2k | 138-139 | 49.8 | 1.5 | 3.5 |  |
| money_moving+pin_value | close | pin $1-2k | 79-75 | 51.3 | 2.4 | 4.9 |  |
| pin_move+pin_value | close | pin $1-2k | 77-82 | 48.4 | -1.9 | -8.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 138-145 | 48.8 | 0.7 | 1.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 78-74 | 51.3 | 2.4 | 5.0 |  |
| follow_move+money_delta | close | pin $1-2k | 65-74 | 46.8 | 1.1 | -2.7 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 106-127 | 45.5 | 0.8 | -0.4 |  |
| money_delta+pin_move | close | pin $1-2k | 53-48 | 52.5 | 6.7 | 11.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 36-53 | 40.4 | -3.3 | -11.3 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 74-81 | 47.7 | 2.2 | 8.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 64-64 | 50.0 | 5.3 | 15.9 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 90-91 | 49.7 | 5.2 | 10.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 71-66 | 51.8 | 6.7 | 18.1 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 67-60 | 52.8 | 7.2 | 21.2 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 41-50 | 45.1 | 1.5 | 13.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 64-64 | 50.0 | 5.3 | 15.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 71-77 | 48.0 | 3.9 | 9.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 54-66 | 45.0 | 1.7 | 7.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 68-75 | 47.6 | 3.4 | 9.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 90-91 | 49.7 | 5.2 | 10.0 |  |
| money_delta+money_level | close | pin $1-2k | 26-23 | 53.1 | 5.4 | 3.2 |  |
| money_delta+pin_rlm | close | pin $1-2k | 39-42 | 48.1 | 5.3 | 5.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 45-52 | 46.4 | 2.7 | -0.2 |  |
| money_level+pin_rlm | close | pin $1-2k | 16-14 | 53.3 | 6.9 | 5.0 |  |
| money_level+rlm_ratio | close | pin $1-2k | 25-19 | 56.8 | 10.2 | 10.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 70-72 | 49.3 | 5.0 | 12.6 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 89-87 | 50.6 | 5.9 | 12.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 69-75 | 47.9 | 3.9 | 9.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-7 | 53.3 | 10.6 | 4.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 21-25 | 45.7 | -3.5 | -11.7 |  |
| money_delta+pin_value | close | pin $1-2k | 28-17 | 62.2 | 15.0 | 39.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 10-6 | 62.5 | 22.4 | 129.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 8-4 | 66.7 | 22.8 | 31.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 17-13 | 56.7 | 7.8 | 9.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 18-13 | 58.1 | 9.5 | 11.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-3 | 66.7 | 20.1 | 33.6 |  |
| follow_move+pin_move | close | pin $2k+ | 185-186 | 49.9 | 0.8 | -1.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 88-56 | 61.1 | -1.6 | -5.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 90-123 | 42.3 | 3.7 | 4.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 66-86 | 43.4 | 4.0 | 4.3 |  |
| money_level+money_moving | close | pin $2k+ | 179-185 | 49.2 | -3.3 | -10.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 174-187 | 48.2 | -4.0 | -11.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 265-330 | 44.5 | -1.9 | -9.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 44-34 | 56.4 | 7.7 | 7.5 |  |
| follow_move+money_level | close | pin $2k+ | 133-111 | 54.5 | -3.7 | -10.7 |  |
| follow_move+money_moving | close | pin $2k+ | 125-163 | 43.4 | -3.0 | -11.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 119-162 | 42.3 | -3.7 | -12.8 |  |
| money_level+pin_move | close | pin $2k+ | 110-90 | 55.0 | -1.1 | -5.0 |  |
| money_moving+pin_move | close | pin $2k+ | 118-138 | 46.1 | -0.4 | -3.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 116-139 | 45.5 | -0.9 | -4.3 |  |
| money_delta+money_level | close | pin $2k+ | 21-23 | 47.7 | 2.4 | -1.4 |  |
| money_delta+money_moving | close | pin $2k+ | 69-105 | 39.7 | 0.4 | -5.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 69-105 | 39.7 | 0.4 | -5.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 47-50 | 48.5 | -3.9 | -9.4 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 46-51 | 47.4 | -4.5 | -9.6 |  |
| money_level+pin_value | close | pin $2k+ | 53-56 | 48.6 | -2.0 | -9.5 |  |
| money_moving+pin_value | close | pin $2k+ | 58-64 | 47.5 | -1.2 | -7.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 58-67 | 46.4 | -2.7 | -9.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-14 | 39.1 | -0.7 | -17.9 |  |
| money_level+pin_rlm | close | pin $2k+ | 13-14 | 48.1 | 3.3 | -6.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 55-88 | 38.5 | 2.2 | -6.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 55-90 | 37.9 | 1.6 | -7.3 |  |
| follow_move+money_delta | close | pin $2k+ | 40-63 | 38.8 | -1.6 | -13.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 49-84 | 36.8 | 0.1 | -11.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 25-46 | 35.2 | -1.6 | -15.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 49-83 | 37.1 | 0.5 | -10.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 49-84 | 36.8 | 0.1 | -11.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 13-20 | 39.4 | -4.4 | -21.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 43-26 | 62.3 | 2.8 | 2.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 44-30 | 59.5 | 5.2 | 10.4 |  |
| follow_move+pin_value | close | pin $2k+ | 39-27 | 59.1 | 8.1 | 25.8 |  |
| pin_move+pin_value | close | pin $2k+ | 60-51 | 54.1 | 3.8 | 1.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 43-66 | 39.4 | 3.7 | -3.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 43-66 | 39.4 | 3.7 | -3.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 11-8 | 57.9 | 7.9 | 60.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 43-71 | 37.7 | 1.5 | -6.7 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 42-71 | 37.2 | 0.8 | -8.2 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 24-45 | 34.8 | -2.7 | -16.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 32-59 | 35.2 | 1.2 | -7.8 |  |
| money_delta+pin_move | close | pin $2k+ | 39-58 | 40.2 | -1.5 | -7.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 28-52 | 35.0 | -1.4 | -12.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 50-63 | 44.2 | 6.8 | 8.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 42-58 | 42.0 | 4.4 | 1.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 31-53 | 36.9 | 2.9 | -3.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 11-12 | 47.8 | 5.4 | 0.9 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | -0.1 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 22-21 | 51.2 | 4.3 | 8.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-5 | 54.5 | 14.7 | 18.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-4 | 66.7 | 16.5 | 26.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 12-11 | 52.2 | 6.2 | -1.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-7 | 61.1 | 12.1 | 16.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 12-11 | 52.2 | 1.8 | -1.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 13-16 | 44.8 | -3.9 | -14.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 20-17 | 54.1 | 4.5 | 2.5 |  |
| follow_move+money_level | close | pin limit <$1k | 49-51 | 49.0 | -1.4 | -7.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 63-63 | 50.0 | 0.3 | -4.2 |  |
| follow_move+pin_value | close | pin limit <$1k | 33-27 | 55.0 | 4.9 | 4.6 |  |
| money_level+money_moving | close | pin limit <$1k | 58-57 | 50.4 | 0.3 | -4.1 |  |
| money_level+pin_value | close | pin limit <$1k | 48-42 | 53.3 | 3.0 | 1.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 46-37 | 55.4 | 5.6 | 5.3 |  |
| follow_move+pin_move | close | pin limit <$1k | 51-57 | 47.2 | -2.5 | -9.5 |  |
| money_level+pin_move | close | pin limit <$1k | 42-41 | 50.6 | 0.4 | -3.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 102-100 | 50.5 | 0.8 | -3.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 37-34 | 52.1 | 2.0 | -0.8 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 46-41 | 52.9 | 3.4 | 2.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 45-49 | 47.9 | -1.8 | -8.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 5-3 | 62.5 | 15.1 | 20.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 11-10 | 52.4 | 3.3 | -0.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.9 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.2 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 3.5 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 13-17 | 43.3 | -5.4 | -17.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 19-21 | 47.5 | -1.7 | -8.6 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 17-21 | 44.7 | -4.4 | -14.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 36-31 | 53.7 | 4.4 | 3.2 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 62-62 | 50.0 | 0.3 | -4.3 |  |
| money_delta+money_moving | close | pin limit <$1k | 29-29 | 50.0 | 0.7 | -4.0 |  |
| money_delta+pin_move | close | pin limit <$1k | 11-20 | 35.5 | -13.6 | -31.9 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 9-14 | 39.1 | -9.6 | -24.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 13-7 | 65.0 | 16.3 | 25.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 16-17 | 48.5 | -0.6 | -6.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 29-29 | 50.0 | 0.7 | -4.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 22-25 | 46.8 | -2.4 | -10.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 27-22 | 55.1 | 5.9 | 6.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 35-30 | 53.8 | 4.5 | 3.4 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 22-25 | 46.8 | -2.4 | -10.0 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 19-23 | 45.2 | -4.0 | -12.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 17-22 | 43.6 | -5.6 | -16.3 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 42-48 | 46.7 | -3.0 | -10.7 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 8-12 | 40.0 | -8.7 | -22.8 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 17-21 | 44.7 | -4.4 | -14.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 22-25 | 46.8 | -2.4 | -10.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 24-19 | 55.8 | 6.6 | 7.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 27-22 | 55.1 | 5.9 | 6.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 36-31 | 53.7 | 4.4 | 3.2 |  |
| money_delta+pin_value | close | pin limit <$1k | 17-6 | 73.9 | 24.2 | 41.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 12-8 | 60.0 | 10.4 | 14.7 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 8-8 | 50.0 | 0.4 | -4.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 45-39 | 53.6 | 3.7 | 1.8 |  |
| money_level+sharp_gap | close | pin limit <$1k | 54-56 | 49.1 | -1.1 | -6.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-7 | 50.0 | 0.4 | -4.3 |  |
| money_delta+money_level | close | pin limit <$1k | 3-12 | 20.0 | -29.6 | -61.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -3.6 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-10 | 44.4 | -5.2 | -14.7 |  |
| rlm_quiet | early | <1k bets | 36-47 | 43.4 | 4.5 | 22.3 | 0.71 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.7 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.4 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-23 | 41.0 | -9.7 | -19.0 | 0.15 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.1 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-15 | 40.0 | -10.0 | -23.3 | 0.37 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 580-519 | 52.8 | 3.1 | 1.5 | 0.07 |
| follow_move | early | pin $1-2k | 20-22 | 47.6 | 2.7 | 0.7 | -0.49 |
| follow_move | early | pin limit <$1k | 23-26 | 46.9 | -2.3 | -8.1 | -0.21 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.1 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| money_level | early | <1k bets | 106-78 | 57.6 | 0.0 | -8.3 | -0.38 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.1 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 10.9 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 83-79 | 51.2 | 1.9 | 7.9 | 0.13 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.6 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.0 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 69-55 | 55.6 | 6.5 | 19.7 | 0.36 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 35.9 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-32 | 50.0 | 0.2 | -5.6 | 0.13 |
| pin_value | early | pin $1-2k | 9-14 | 39.1 | -9.9 | -26.8 | 0.38 |
| pin_value | early | pin limit <$1k | 24-19 | 55.8 | 5.7 | 5.7 | 0.02 |
| consensus_gap | early | <1k bets | 311-284 | 52.3 | 0.4 | -3.6 | 0.49 |
| consensus_gap | early | pin $1-2k | 17-10 | 63.0 | 9.5 | 14.8 | 0.36 |
| consensus_gap | early | pin limit <$1k | 11-8 | 57.9 | 7.6 | 9.5 | 0.14 |
| follow_move+money_level | early | <1k bets | 42-22 | 65.6 | 7.8 | -0.6 | 0.02 |
| follow_move+sharp_gap | early | <1k bets | 37-32 | 53.6 | 6.1 | 28.8 | 0.45 |
| money_level+sharp_gap | early | <1k bets | 58-44 | 56.9 | 1.9 | -5.7 | -0.23 |
| follow_move+money_moving | early | <1k bets | 31-26 | 54.4 | 6.4 | 37.4 | 0.5 |
| money_level+money_moving | early | <1k bets | 36-21 | 63.2 | 7.9 | 4.9 | 0.14 |
| consensus_gap+money_level | early | <1k bets | 36-21 | 63.2 | 1.0 | -4.0 | -0.54 |
| follow_move+rlm_quiet | early | <1k bets | 36-47 | 43.4 | 4.5 | 22.3 | 0.71 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.1 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.0 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-17 | 43.3 | 4.3 | 63.4 | 0.54 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.1 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 51-33 | 60.7 | 6.7 | 16.2 | 1.09 |
| money_moving+rlm_quiet | early | <1k bets | 14-16 | 46.7 | 5.7 | 69.5 | 0.77 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 16.3 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 44-35 | 55.7 | 8.5 | 34.8 | 0.52 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 12.0 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 22-21 | 51.2 | -3.8 | 1.3 | -0.26 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.6 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.9 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 21.6 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -15.3 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 21.6 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.6 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-7 | 66.7 | 18.5 | 25.1 | 0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.1 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.4 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-11 | 38.9 | -11.6 | -25.7 | 0.23 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.1 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 59.7 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -40.7 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.7 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 34.5 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.4 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -30.9 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -30.9 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -27.5 | -63.3 | 0.4 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.7 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -46.5 | 0.23 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.0 | -43.4 | -0.4 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.6 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.6 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 5-2 | 71.4 | 24.3 | 32.0 | 0.14 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -28.0 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.4 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-1 | 75.0 | 25.0 | 63.6 | 0.45 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.1 | -31.3 | 0.13 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 18.6 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 15.5 | 27.3 | -1.95 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 1-1 | 50.0 | 0.0 | 7.0 | -1.15 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.1 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 54.1 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 2-1 | 66.7 | 5.3 | 16.7 | 0.3 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.6 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -1.1 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 15.5 | 21.7 | 0.04 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.6 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.4 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.4 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.5 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.4 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.1 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 39.9 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-8 | 42.9 | -8.3 | -17.6 | 0.3 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.4 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.3 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.1 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 19.7 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.2 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 59.7 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.2 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -43.9 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.6 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 0.0 |
