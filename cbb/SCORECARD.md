# CBB scorecard

Generated 2026-12-13 01:46 UTC. 1596 graded games (18 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 897 on or after it (forward).**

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
sample ran **47.6% favourites** (n=1593) and **49.7% overs** (n=1596) and **71.8% moneyline favourites** (n=1431).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=897 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 37-49 | 43.0 | 38.3 | 4.7 | +17.43 | 20.3 | 0.6 | 44.2 | DROP: below break-even |
| pin_move | both | 16-27 | 37.2 | 51.2 | -14.0 | -11.41 | -26.5 | 0.38 | 46.5 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 36.3 | 8.1 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 786-726 | 52.0 | 49.7 | 2.2 | -22.85 | -1.5 | 0.08 | 39.2 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 39.5 | 3.7 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 114-81 | 58.5 | 58.3 | 0.2 | -14.46 | -7.4 | -0.31 | 35.9 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 92-80 | 53.5 | 49.7 | 3.8 | +20.03 | 11.6 | 0.15 | 42.4 | no edge shown yet |
| money_moving | both | 74-55 | 57.4 | 49.3 | 8.1 | +30.62 | 23.7 | 0.37 | 45.7 | no edge shown yet |
| pin_value | both | 33-36 | 47.8 | 49.8 | -2.0 | -6.71 | -9.7 | 0.11 | 39.1 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 405-366 | 52.5 | 52.5 | 0.0 | -39.43 | -5.1 | 0.43 | 46.0 | no edge shown yet |
| follow_move+money_level | both | 46-23 | 66.7 | 59.2 | 7.4 | -0.59 | -0.8 | 0.12 | 39.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 41-32 | 56.2 | 48.4 | 7.8 | +21.65 | 29.7 | 0.48 | 43.8 | no edge shown yet |
| money_level+sharp_gap | both | 64-44 | 59.3 | 55.9 | 3.3 | -2.97 | -2.8 | -0.15 | 38.0 | no edge shown yet |
| follow_move+money_moving | both | 34-26 | 56.7 | 48.7 | 8.0 | +23.02 | 38.4 | 0.56 | 43.3 | no edge shown yet |
| money_level+money_moving | both | 39-21 | 65.0 | 55.9 | 9.1 | +4.42 | 7.4 | 0.22 | 41.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 37-22 | 62.7 | 63.2 | -0.5 | -2.88 | -4.9 | -0.39 | 32.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 37-49 | 43.0 | 38.3 | 4.7 | +17.43 | 20.3 | 0.6 | 44.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 39.5 | 3.7 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 37.4 | 8.8 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 14-17 | 45.2 | 38.7 | 6.4 | +19.97 | 64.4 | 0.49 | 45.2 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 39.5 | 3.7 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 62-37 | 62.6 | 56.0 | 6.6 | +14.73 | 14.9 | 1.01 | 55.6 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 15-16 | 48.4 | 40.7 | 7.7 | +21.8 | 70.3 | 0.71 | 45.2 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 37.8 | 17.2 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 49-35 | 58.3 | 47.4 | 11.0 | +33.63 | 40.0 | 0.53 | 47.6 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.6 | 11.6 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 24-21 | 53.3 | 55.5 | -2.1 | +1.85 | 4.1 | -0.09 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 4-7 | 36.4 | 44.7 | -8.3 | -3.01 | -27.4 | 1.05 | 72.7 | keep collecting (11/30) |
| follow_move+pin_move | both | 7-13 | 35.0 | 47.8 | -12.8 | -4.92 | -24.6 | 0.5 | 45.0 | keep collecting (20/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 37.7 | 22.3 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.7 | -14.7 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.3 | 8.1 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 37.7 | 22.3 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.3 | 8.1 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 8-7 | 53.3 | 50.0 | 3.3 | +0.32 | 2.1 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 4-3 | 57.1 | 55.9 | 1.3 | +0.36 | 5.2 | -0.3 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 14-9 | 60.9 | 48.3 | 12.5 | +3.27 | 14.2 | -0.07 | 34.8 | keep collecting (23/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.0 | -12.7 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 52.9 | 4.2 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-13 | 35.0 | 50.4 | -15.4 | -6.63 | -33.1 | 0.36 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.4 | 18.0 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 53.9 | -20.6 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.7 | 60.3 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 39.7 | -39.7 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 29.4 | 37.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 39.7 | 35.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 50.1 | -0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.7 | -39.7 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 21-36 | 36.8 | 32.3 | 4.5 | +15.75 | 27.6 | 0.6 | 40.4 | DROP: below break-even |
| rlm_quiet | total | 16-13 | 55.2 | 50.1 | 5.1 | +1.68 | 5.8 | 0.59 | 51.7 | keep collecting (29/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.9 | -23.5 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 49.0 | -24.0 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-12 | 45.5 | 50.0 | -4.5 | -2.82 | -12.8 | 0.32 | 50.0 | keep collecting (22/30) |
| money_delta | moneyline | 2-4 | 33.3 | 29.4 | 3.9 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 297-254 | 53.9 | 48.9 | 5.0 | -1.79 | -0.3 | -0.04 | 39.9 | no edge shown yet |
| follow_move | spread | 211-205 | 50.7 | 50.5 | 0.3 | -8.16 | -2.0 | 0.03 | 32.9 | no edge shown yet |
| follow_move | total | 278-267 | 51.0 | 50.0 | 1.0 | -12.91 | -2.4 | 0.25 | 43.3 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 33.0 | 1.8 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 50.1 | 11.5 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 69-42 | 62.2 | 64.6 | -2.5 | -16.33 | -14.7 | -0.37 | 36.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-38 | 53.7 | 50.0 | 3.7 | +1.92 | 2.3 | -0.28 | 35.4 | no edge shown yet |
| sharp_gap | moneyline | 49-48 | 50.5 | 49.4 | 1.2 | +12.93 | 13.3 | -0.09 | 42.3 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 53.0 | -53.0 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 43-30 | 58.9 | 50.0 | 8.9 | +9.1 | 12.5 | 0.4 | 41.1 | no edge shown yet |
| money_moving | moneyline | 37-32 | 53.6 | 48.5 | 5.1 | +19.86 | 28.8 | 0.47 | 50.7 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 53.0 | -53.0 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 37-21 | 63.8 | 50.0 | 13.8 | +12.76 | 22.0 | 0.17 | 37.9 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.9 | -56.9 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-18 | 45.5 | 49.0 | -3.6 | -5.01 | -15.2 | 0.24 | 36.4 | no edge shown yet |
| pin_value | total | 18-15 | 54.5 | 50.0 | 4.6 | +1.3 | 3.9 | -0.27 | 36.4 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 193-186 | 50.9 | 55.5 | -4.6 | -46.64 | -12.3 | 0.42 | 47.0 | no edge shown yet |
| consensus_gap | spread | 92-63 | 59.4 | 49.1 | 10.3 | +16.11 | 10.4 | 0.26 | 39.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap | total | 120-117 | 50.6 | 50.0 | 0.6 | -8.9 | -3.8 | 0.54 | 48.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 66.3 | -1.7 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-36 | 36.8 | 32.3 | 4.5 | +15.75 | 27.6 | 0.6 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-15 | 34.8 | 33.0 | 1.8 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 20-18 | 52.6 | 46.8 | 5.9 | +16.47 | 43.3 | 0.13 | 34.2 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-11 | 38.9 | 31.7 | 7.2 | +19.56 | 108.7 | 0.04 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 7-12 | 36.8 | 31.6 | 5.2 | +18.56 | 97.7 | 0.32 | 42.1 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 8-15 | 34.8 | 33.0 | 1.8 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 39-20 | 66.1 | 60.1 | 6.0 | +11.01 | 18.7 | 0.76 | 47.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | moneyline | 10-6 | 62.5 | 55.1 | 7.4 | +7.95 | 49.7 | 1.19 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 18-14 | 56.2 | 57.7 | -1.5 | +3.48 | 10.9 | -0.16 | 40.6 | no edge shown yet |
| money_level+money_moving | moneyline | 20-11 | 64.5 | 61.3 | 3.2 | -2.81 | -9.1 | 0.45 | 45.2 | no edge shown yet |
| money_level+sharp_gap | moneyline | 36-25 | 59.0 | 60.4 | -1.4 | -9.35 | -15.3 | -0.39 | 36.1 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 23-22 | 51.1 | 45.0 | 6.1 | +22.95 | 51.0 | 0.7 | 55.6 | no edge shown yet |
| follow_move+money_level | moneyline | 28-11 | 71.8 | 66.3 | 5.5 | -4.99 | -12.8 | -0.14 | 30.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 19-15 | 55.9 | 47.6 | 8.3 | +20.3 | 59.7 | 0.49 | 41.2 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 35.6 | 4.4 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 32.4 | 17.6 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 37.7 | -17.7 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.1 | -43.1 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 29.4 | 3.9 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 29.4 | 3.9 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 29.4 | 37.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 29.4 | 37.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 29.4 | 37.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 39.7 | 35.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 39.7 | -14.7 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.6 | -70.6 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 1-1 | 50.0 | 70.6 | -20.6 | -0.33 | -16.6 | 0.45 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 29.4 | 70.6 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 53.0 | -53.0 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 1-5 | 16.7 | 48.0 | -31.4 | -4.17 | -69.5 | 0.5 | 33.3 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 48.2 | 21.8 | +2.91 | 29.1 | 0.1 | 30.0 | keep collecting (10/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.4 | -29.4 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.4 | -9.4 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 47.0 | 53.0 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.0 | 10.7 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 21-13 | 61.8 | 50.0 | 11.8 | +6.18 | 18.2 | 0.74 | 52.9 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.0 | 10.9 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 15-10 | 60.0 | 50.0 | 10.0 | +3.72 | 14.9 | 0.48 | 44.0 | keep collecting (25/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.0 | 17.9 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 16-13 | 55.2 | 50.1 | 5.1 | +1.68 | 5.8 | 0.59 | 51.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 50.1 | 11.5 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 50.1 | 12.4 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-5 | 58.3 | 50.1 | 8.3 | +1.41 | 11.7 | 0.75 | 50.0 | keep collecting (12/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 50.1 | 11.5 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-4 | 63.6 | 50.1 | 13.6 | +2.45 | 22.3 | 0.27 | 36.4 | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 50.1 | 29.9 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 26-11 | 70.3 | 50.0 | 20.3 | +12.68 | 34.3 | 0.19 | 35.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 50.0 | -4.6 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 50.0 | 10.0 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.0 | 4.6 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.62 | -12.5 | 0.08 | 30.8 | keep collecting (13/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 50.1 | -0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 50.1 | -0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 50.1 | -0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 50.1 | 9.9 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-5 | 58.3 | 50.0 | 8.4 | +1.37 | 11.4 | -0.58 | 33.3 | keep collecting (12/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 49.9 | -24.9 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.46 | -11.2 | 0.15 | 46.2 | keep collecting (13/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 50.0 | 21.4 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 50.0 | 50.0 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 50.1 | -0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 358-510 | 41.2 | 41.7 | -0.5 | -61.5 | -7.1 |  |  | DROP: below break-even |
| pin_move | both | 691-698 | 49.7 | 49.4 | 0.4 | -19.87 | -1.4 |  |  | DROP: below break-even |
| money_delta | both | 385-464 | 45.3 | 43.6 | 1.8 | -14.81 | -1.7 |  |  | DROP: below break-even |
| pin_rlm | both | 179-234 | 43.3 | 41.1 | 2.3 | -0.21 | -0.1 |  |  | DROP: below break-even |
| follow_move | both | 1070-1091 | 49.5 | 49.5 | -0.0 | -121.68 | -5.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 259-343 | 43.0 | 41.8 | 1.3 | -18.56 | -3.1 |  |  | DROP: below break-even |
| money_level | both | 1397-1099 | 56.0 | 55.3 | 0.7 | -136.52 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1121-1258 | 47.1 | 47.9 | -0.8 | -176.11 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 1133-1250 | 47.5 | 48.0 | -0.5 | -161.92 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 477-460 | 50.9 | 49.2 | 1.7 | -2.27 | -0.2 |  |  | no edge shown yet |
| consensus_gap | both | 418-339 | 55.2 | 53.9 | 1.4 | -21.25 | -2.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 511-517 | 49.7 | 49.4 | 0.3 | -11.88 | -1.2 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 289-376 | 43.5 | 42.2 | 1.2 | -15.77 | -2.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 289-374 | 43.6 | 42.2 | 1.4 | -13.77 | -2.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1106-1234 | 47.3 | 47.9 | -0.6 | -161.25 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 289-163 | 63.9 | 60.7 | 3.3 | -2.52 | -0.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 358-510 | 41.2 | 41.7 | -0.5 | -61.5 | -7.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 183-217 | 45.8 | 42.9 | 2.8 | +20.14 | 5.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 132-99 | 57.1 | 54.8 | 2.3 | -8.36 | -3.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 554-435 | 56.0 | 55.7 | 0.3 | -54.0 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 709-639 | 52.6 | 52.6 | -0.0 | -86.34 | -6.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 699-640 | 52.2 | 52.5 | -0.3 | -92.44 | -6.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 168-168 | 50.0 | 51.0 | -1.0 | -16.43 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 105-84 | 55.6 | 52.8 | 2.7 | +8.84 | 4.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 126-123 | 50.6 | 48.3 | 2.3 | +8.68 | 3.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 167-172 | 49.3 | 50.6 | -1.4 | -19.32 | -5.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 555-619 | 47.3 | 47.7 | -0.4 | -62.97 | -5.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 163-142 | 53.4 | 49.8 | 3.6 | +13.16 | 4.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 550-620 | 47.0 | 47.6 | -0.5 | -64.79 | -5.5 |  |  | DROP: below break-even |
| money_level+pin_move | both | 334-311 | 51.8 | 53.4 | -1.6 | -43.57 | -6.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 234-228 | 50.6 | 50.2 | 0.5 | -24.31 | -5.3 |  |  | no edge shown yet |
| money_moving+pin_move | both | 365-398 | 47.8 | 47.6 | 0.2 | -12.97 | -1.7 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 217-226 | 49.0 | 48.7 | 0.3 | -13.39 | -3.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 210-211 | 49.9 | 49.9 | -0.0 | -23.62 | -5.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 360-403 | 47.2 | 47.5 | -0.3 | -20.4 | -2.7 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 215-230 | 48.3 | 48.8 | -0.5 | -19.21 | -4.3 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 189-255 | 42.6 | 43.1 | -0.6 | -35.83 | -8.1 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 124-155 | 44.4 | 44.2 | 0.2 | -8.92 | -3.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 114-176 | 39.3 | 40.5 | -1.2 | -27.02 | -9.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 259-343 | 43.0 | 41.8 | 1.3 | -18.56 | -3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 205-286 | 41.8 | 41.1 | 0.7 | -13.2 | -2.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 256-336 | 43.2 | 41.8 | 1.5 | -15.14 | -2.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 167-251 | 40.0 | 40.0 | -0.1 | -13.95 | -3.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 204-287 | 41.5 | 41.1 | 0.4 | -15.01 | -3.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 259-343 | 43.0 | 41.8 | 1.3 | -18.56 | -3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 84-89 | 48.6 | 46.6 | 1.9 | -7.26 | -4.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 22-43 | 33.8 | 39.9 | -6.1 | -21.18 | -32.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 24-27 | 47.1 | 39.7 | 7.4 | -3.08 | -6.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 129-185 | 41.1 | 40.9 | 0.1 | -21.85 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 20-25 | 44.4 | 41.4 | 3.0 | -3.71 | -8.3 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 43-42 | 50.6 | 46.1 | 4.5 | -1.5 | -1.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 178-227 | 44.0 | 41.1 | 2.8 | +5.84 | 1.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 179-234 | 43.3 | 41.1 | 2.3 | -0.21 | -0.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 70-72 | 49.3 | 46.0 | 3.3 | -5.83 | -4.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 44-39 | 53.0 | 41.0 | 12.0 | +24.05 | 29.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 150-175 | 46.2 | 41.6 | 4.6 | +24.93 | 7.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 92-131 | 41.3 | 40.4 | 0.9 | -11.37 | -5.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 172-189 | 47.6 | 42.6 | 5.0 | +31.34 | 8.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 151-164 | 47.9 | 43.0 | 4.9 | +29.74 | 9.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 96-131 | 42.3 | 39.7 | 2.6 | +17.64 | 7.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 150-175 | 46.2 | 41.6 | 4.6 | +24.93 | 7.7 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 83-67 | 55.3 | 47.2 | 8.2 | +24.3 | 16.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 48-51 | 48.5 | 48.6 | -0.1 | +2.73 | 2.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 40-34 | 54.1 | 47.8 | 6.3 | +2.47 | 3.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 43-43 | 50.0 | 46.8 | 3.2 | -3.11 | -3.6 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 107-261 | 29.1 | 29.9 | -0.8 | -44.97 | -12.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 76-73 | 51.0 | 51.3 | -0.3 | -2.3 | -1.5 |  |  | no edge shown yet |
| rlm_quiet | total | 175-176 | 49.9 | 50.1 | -0.2 | -14.23 | -4.1 |  |  | no edge shown yet |
| pin_move | moneyline | 180-185 | 49.3 | 47.0 | 2.3 | +27.13 | 7.4 |  |  | no edge shown yet |
| pin_move | spread | 254-246 | 50.8 | 50.5 | 0.3 | -14.29 | -2.9 |  |  | no edge shown yet |
| pin_move | total | 257-267 | 49.0 | 50.0 | -1.0 | -32.71 | -6.2 |  |  | DROP: below break-even |
| money_delta | moneyline | 93-201 | 31.6 | 31.0 | 0.7 | -18.61 | -6.3 |  |  | DROP: below break-even |
| money_delta | spread | 113-117 | 49.1 | 50.6 | -1.4 | -14.57 | -6.3 |  |  | no edge shown yet |
| money_delta | total | 179-146 | 55.1 | 50.0 | 5.0 | +18.37 | 5.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 56-135 | 29.3 | 30.5 | -1.2 | -13.97 | -7.3 |  |  | DROP: below break-even |
| pin_rlm | spread | 33-24 | 57.9 | 50.4 | 7.5 | +5.89 | 10.3 |  |  | no edge shown yet |
| pin_rlm | total | 90-75 | 54.5 | 50.0 | 4.5 | +7.87 | 4.8 |  |  | no edge shown yet |
| follow_move | moneyline | 369-402 | 47.9 | 48.4 | -0.5 | -74.67 | -9.7 |  |  | DROP: below break-even |
| follow_move | spread | 315-307 | 50.6 | 50.4 | 0.2 | -17.38 | -2.8 |  |  | no edge shown yet |
| follow_move | total | 386-382 | 50.3 | 50.0 | 0.3 | -29.63 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 72-182 | 28.3 | 30.2 | -1.9 | -29.11 | -11.5 |  |  | DROP: below break-even |
| rlm_ratio | spread | 41-36 | 53.2 | 50.5 | 2.7 | +1.4 | 1.8 |  |  | no edge shown yet |
| rlm_ratio | total | 146-125 | 53.9 | 50.0 | 3.8 | +9.16 | 3.4 |  |  | no edge shown yet |
| money_level | moneyline | 567-266 | 68.1 | 66.5 | 1.6 | -49.86 | -6.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 396-374 | 51.4 | 49.4 | 2.1 | -17.47 | -2.3 |  |  | no edge shown yet |
| money_level | total | 434-459 | 48.6 | 50.0 | -1.4 | -69.2 | -7.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 314-449 | 41.2 | 43.7 | -2.6 | -98.61 | -12.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 382-383 | 49.9 | 49.7 | 0.3 | -38.74 | -5.1 |  |  | no edge shown yet |
| sharp_gap | total | 425-426 | 49.9 | 50.0 | -0.1 | -38.76 | -4.6 |  |  | no edge shown yet |
| money_moving | moneyline | 321-439 | 42.2 | 44.2 | -1.9 | -86.85 | -11.4 |  |  | DROP: below break-even |
| money_moving | spread | 382-383 | 49.9 | 49.7 | 0.3 | -38.74 | -5.1 |  |  | no edge shown yet |
| money_moving | total | 430-428 | 50.1 | 50.0 | 0.1 | -36.33 | -4.2 |  |  | no edge shown yet |
| pin_value | moneyline | 23-48 | 32.4 | 39.3 | -6.9 | +8.26 | 11.6 |  |  | DROP: below break-even |
| pin_value | spread | 217-193 | 52.9 | 50.1 | 2.8 | -4.36 | -1.1 |  |  | no edge shown yet |
| pin_value | total | 237-219 | 52.0 | 50.0 | 2.0 | -6.17 | -1.4 |  |  | no edge shown yet |
| consensus_gap | moneyline | 233-179 | 56.6 | 57.2 | -0.6 | -23.95 | -5.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 79-72 | 52.3 | 49.7 | 2.6 | -3.88 | -2.6 |  |  | no edge shown yet |
| consensus_gap | total | 106-88 | 54.6 | 50.0 | 4.7 | +6.58 | 3.4 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 189-77 | 71.1 | 68.4 | 2.7 | -3.71 | -1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 146-151 | 49.2 | 47.2 | 2.0 | +19.91 | 6.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 107-261 | 29.1 | 29.9 | -0.8 | -44.97 | -12.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 59-89 | 39.9 | 30.0 | 9.9 | +33.26 | 22.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 74-58 | 56.1 | 58.4 | -2.4 | -18.58 | -14.1 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 231-120 | 65.8 | 66.2 | -0.4 | -32.02 | -9.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 304-431 | 41.4 | 43.7 | -2.3 | -85.13 | -11.6 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 157-237 | 39.8 | 42.9 | -3.1 | -44.29 | -11.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 151-237 | 38.9 | 42.5 | -3.6 | -46.04 | -11.9 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 208-137 | 60.3 | 61.4 | -1.1 | -35.09 | -10.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 202-140 | 59.1 | 61.1 | -2.0 | -39.71 | -11.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 72-182 | 28.3 | 30.2 | -1.9 | -29.11 | -11.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 61-157 | 28.0 | 29.6 | -1.6 | -16.87 | -7.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 71-178 | 28.5 | 30.3 | -1.8 | -26.83 | -10.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 55-150 | 26.8 | 29.4 | -2.6 | -16.25 | -7.9 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 61-156 | 28.1 | 29.6 | -1.5 | -15.73 | -7.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 72-182 | 28.3 | 30.2 | -1.9 | -29.11 | -11.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 78-88 | 47.0 | 52.2 | -5.2 | -15.81 | -9.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-30 | 14.3 | 30.6 | -16.3 | -23.52 | -67.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 5-21 | 19.2 | 29.4 | -10.2 | -14.04 | -54.0 |  |  | keep collecting (26/30) |
| consensus_gap+sharp_gap | moneyline | 77-91 | 45.8 | 51.5 | -5.6 | -17.69 | -10.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-14 | 33.3 | 31.4 | 1.9 | -4.3 | -20.5 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | moneyline | 10-16 | 38.5 | 37.3 | 1.1 | -5.58 | -21.5 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | moneyline | 56-130 | 30.1 | 30.5 | -0.4 | -8.97 | -4.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 56-135 | 29.3 | 30.5 | -1.2 | -13.97 | -7.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-21 | 38.2 | 37.9 | 0.3 | +11.49 | 33.8 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-25 | 34.2 | 34.9 | -0.6 | -10.69 | -28.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 47-26 | 64.4 | 57.0 | 7.3 | +15.72 | 21.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 90-62 | 59.2 | 64.6 | -5.4 | -14.49 | -9.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 14-27 | 34.1 | 31.4 | 2.7 | +9.21 | 22.5 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 51-122 | 29.5 | 31.8 | -2.3 | -29.57 | -17.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 48-94 | 33.8 | 30.6 | 3.2 | +12.21 | 8.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 84-187 | 31.0 | 30.7 | 0.3 | -13.96 | -5.2 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 31-60 | 34.1 | 31.7 | 2.4 | +1.19 | 1.3 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 31-83 | 27.2 | 30.9 | -3.7 | -19.36 | -17.0 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 39-100 | 28.1 | 29.7 | -1.7 | -20.27 | -14.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 40-110 | 26.7 | 30.8 | -4.1 | -28.6 | -19.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 84-186 | 31.1 | 30.7 | 0.5 | -12.96 | -4.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 78-113 | 40.8 | 40.4 | 0.4 | +11.61 | 6.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 49-90 | 35.3 | 30.6 | 4.6 | +17.58 | 12.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 42-74 | 36.2 | 30.9 | 5.3 | +19.81 | 17.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 75-116 | 39.3 | 39.8 | -0.5 | +7.96 | 4.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 37-78 | 32.2 | 29.4 | 2.7 | +16.24 | 14.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 48-94 | 33.8 | 30.6 | 3.2 | +12.21 | 8.6 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-11 | 26.7 | 43.1 | -16.5 | +2.32 | 15.4 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | moneyline | 2-7 | 22.2 | 29.4 | -7.2 | +4.98 | 55.3 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 19-23 | 45.2 | 36.3 | 8.9 | -0.21 | -0.5 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-12 | 36.8 | 59.7 | -22.9 | -7.52 | -39.6 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 7-16 | 30.4 | 43.7 | -13.3 | -8.75 | -38.1 |  |  | keep collecting (23/30) |
| money_delta+pin_value | moneyline | 6-16 | 27.3 | 29.4 | -2.2 | +6.28 | 28.5 |  |  | keep collecting (22/30) |
| money_moving+pin_value | moneyline | 11-28 | 28.2 | 36.8 | -8.6 | +2.42 | 6.2 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 11-30 | 26.8 | 38.5 | -11.6 | +0.42 | 1.0 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-12 | 14.3 | 29.4 | -15.2 | -8.98 | -64.1 |  |  | keep collecting (14/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 29.4 | -16.9 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 171-163 | 51.2 | 50.6 | 0.6 | -5.96 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 382-383 | 49.9 | 49.7 | 0.3 | -38.74 | -5.1 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 76-73 | 51.0 | 51.3 | -0.3 | -2.3 | -1.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 292-281 | 51.0 | 49.3 | 1.6 | -18.32 | -3.2 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 292-281 | 51.0 | 49.3 | 1.6 | -18.32 | -3.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 42-45 | 48.3 | 51.5 | -3.2 | -5.89 | -6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 56-53 | 51.4 | 49.9 | 1.5 | -4.62 | -4.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 144-128 | 52.9 | 49.9 | 3.0 | +3.55 | 1.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 155-142 | 52.2 | 50.2 | 2.0 | -0.56 | -0.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 155-142 | 52.2 | 50.2 | 2.0 | -0.56 | -0.2 |  |  | no edge shown yet |
| money_level+pin_move | spread | 122-109 | 52.8 | 49.9 | 2.9 | +1.1 | 0.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 133-123 | 52.0 | 50.1 | 1.9 | -3.04 | -1.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 133-123 | 52.0 | 50.1 | 1.9 | -3.04 | -1.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 33-30 | 52.4 | 49.9 | 2.5 | -0.25 | -0.4 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 70-75 | 48.3 | 50.4 | -2.1 | -11.8 | -8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 70-75 | 48.3 | 50.4 | -2.1 | -11.8 | -8.1 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 36-33 | 52.2 | 49.1 | 3.1 | -2.14 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 35-37 | 48.6 | 49.5 | -0.9 | -6.92 | -9.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 35-37 | 48.6 | 49.5 | -0.9 | -6.92 | -9.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 98-87 | 53.0 | 49.4 | 3.5 | -2.47 | -1.3 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 97-96 | 50.3 | 49.7 | 0.5 | -12.02 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 97-96 | 50.3 | 49.7 | 0.5 | -12.02 | -6.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 44-49 | 47.3 | 51.0 | -3.7 | -8.59 | -9.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 41-36 | 53.2 | 50.5 | 2.7 | +1.4 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 14-16 | 46.7 | 51.0 | -4.3 | -3.23 | -10.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 41-36 | 53.2 | 50.5 | 2.7 | +1.4 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 41-36 | 53.2 | 50.5 | 2.7 | +1.4 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 62-43 | 59.0 | 50.5 | 8.5 | +11.47 | 10.9 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 94-84 | 52.8 | 50.6 | 2.2 | -1.89 | -1.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 25-27 | 48.1 | 50.3 | -2.3 | -5.26 | -10.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 18-11 | 62.1 | 50.3 | 11.8 | +4.6 | 15.9 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_quiet | spread | 4-3 | 57.1 | 53.0 | 4.2 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | spread | 11-12 | 47.8 | 51.9 | -4.1 | -2.25 | -9.8 |  |  | keep collecting (23/30) |
| money_delta+rlm_quiet | spread | 17-25 | 40.5 | 51.1 | -10.6 | -9.22 | -22.0 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 24-25 | 49.0 | 51.1 | -2.2 | -2.98 | -6.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 11-10 | 52.4 | 51.5 | 0.8 | +0.09 | 0.4 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | spread | 24-25 | 49.0 | 51.1 | -2.2 | -2.98 | -6.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 10-6 | 62.5 | 50.7 | 11.8 | +2.69 | 16.8 |  |  | keep collecting (16/30) |
| money_delta+pin_move | spread | 34-38 | 47.2 | 50.7 | -3.5 | -7.32 | -10.2 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 34-23 | 59.6 | 50.5 | 9.2 | +6.98 | 12.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 33-24 | 57.9 | 50.4 | 7.5 | +5.89 | 10.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 33-24 | 57.9 | 50.4 | 7.5 | +5.89 | 10.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.45 | 11.2 |  |  | keep collecting (22/30) |
| pin_rlm+sharp_gap | spread | 33-24 | 57.9 | 50.4 | 7.5 | +5.89 | 10.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 51.8 | 28.2 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 24-20 | 54.5 | 50.0 | 4.5 | +1.89 | 4.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 30-20 | 60.0 | 50.2 | 9.8 | +7.26 | 14.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 9-4 | 69.2 | 49.8 | 19.5 | +3.9 | 30.0 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | spread | 25-16 | 61.0 | 50.4 | 10.6 | +6.81 | 16.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 15-12 | 55.6 | 51.2 | 4.4 | +1.66 | 6.1 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_quiet | spread | 9-5 | 64.3 | 51.3 | 13.0 | +3.33 | 23.8 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | spread | 25-16 | 61.0 | 50.4 | 10.6 | +6.81 | 16.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 16-12 | 57.1 | 49.8 | 7.4 | +2.44 | 8.7 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | spread | 5-6 | 45.5 | 50.3 | -4.8 | -1.66 | -15.1 |  |  | keep collecting (11/30) |
| money_delta+money_moving | total | 135-114 | 54.2 | 50.0 | 4.2 | +10.0 | 4.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 135-113 | 54.4 | 50.0 | 4.4 | +11.0 | 4.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 420-420 | 50.0 | 50.0 | -0.0 | -37.39 | -4.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 175-176 | 49.9 | 50.1 | -0.2 | -14.23 | -4.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 40-30 | 57.1 | 50.0 | 7.2 | +5.61 | 8.0 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 64-53 | 54.7 | 49.9 | 4.8 | +3.33 | 2.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 55-43 | 56.1 | 50.0 | 6.1 | +6.29 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 33-31 | 51.6 | 50.0 | 1.6 | -1.62 | -2.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 57-49 | 53.8 | 50.0 | 3.8 | +1.82 | 1.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 55-44 | 55.6 | 50.0 | 5.6 | +5.29 | 5.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 179-187 | 48.9 | 50.0 | -1.1 | -25.54 | -7.0 |  |  | no edge shown yet |
| follow_move+money_moving | total | 243-240 | 50.3 | 50.0 | 0.3 | -18.13 | -3.8 |  |  | no edge shown yet |
| follow_move+pin_move | total | 194-203 | 48.9 | 50.0 | -1.1 | -25.83 | -6.5 |  |  | no edge shown yet |
| follow_move+pin_value | total | 97-88 | 52.4 | 50.0 | 2.4 | -0.63 | -0.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 244-241 | 50.3 | 50.0 | 0.3 | -18.19 | -3.8 |  |  | no edge shown yet |
| money_level+money_moving | total | 209-221 | 48.6 | 50.0 | -1.4 | -32.94 | -7.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 122-140 | 46.6 | 50.0 | -3.4 | -30.18 | -11.5 |  |  | DROP: below break-even |
| money_level+pin_value | total | 129-129 | 50.0 | 50.0 | 0.0 | -14.32 | -5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 205-219 | 48.3 | 50.0 | -1.6 | -34.42 | -8.1 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 154-162 | 48.7 | 50.0 | -1.3 | -21.54 | -6.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 109-102 | 51.7 | 50.0 | 1.7 | -3.79 | -1.8 |  |  | no edge shown yet |
| pin_move+pin_value | total | 109-111 | 49.5 | 50.0 | -0.4 | -12.97 | -5.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 152-164 | 48.1 | 50.0 | -1.9 | -25.31 | -8.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | total | 107-104 | 50.7 | 50.0 | 0.7 | -7.61 | -3.6 |  |  | no edge shown yet |
| follow_move+money_delta | total | 94-84 | 52.8 | 50.0 | 2.8 | +2.34 | 1.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 59-57 | 50.9 | 50.0 | 0.8 | -2.79 | -2.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 58-51 | 53.2 | 50.1 | 3.2 | +2.48 | 2.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 82-83 | 49.7 | 50.1 | -0.4 | -7.23 | -4.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 146-125 | 53.9 | 50.0 | 3.8 | +9.16 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 75-59 | 56.0 | 50.0 | 5.9 | +9.99 | 7.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 120-104 | 53.6 | 50.1 | 3.5 | +6.65 | 3.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 144-122 | 54.1 | 50.0 | 4.1 | +10.3 | 3.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 101-91 | 52.6 | 50.1 | 2.6 | +2.21 | 1.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 119-106 | 52.9 | 50.1 | 2.8 | +3.7 | 1.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 146-125 | 53.9 | 50.0 | 3.8 | +9.16 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 20-6 | 76.9 | 50.0 | 26.9 | +12.15 | 46.7 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | total | 13-10 | 56.5 | 50.1 | 6.5 | +1.83 | 8.0 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | total | 15-5 | 75.0 | 50.0 | 25.0 | +8.52 | 42.6 |  |  | keep collecting (20/30) |
| money_delta+pin_value | total | 43-28 | 60.6 | 50.0 | 10.5 | +11.04 | 15.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 35-32 | 52.2 | 50.1 | 2.2 | +0.0 | 0.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 30-23 | 56.6 | 50.0 | 6.6 | +4.19 | 7.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 77-65 | 54.2 | 50.0 | 4.2 | +5.92 | 4.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 32-36 | 47.1 | 50.0 | -3.0 | -6.79 | -10.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 46-36 | 56.1 | 50.1 | 6.0 | +6.34 | 7.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 17-14 | 54.8 | 50.0 | 4.8 | +1.64 | 5.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 33-27 | 55.0 | 50.0 | 5.0 | +2.96 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 89-73 | 54.9 | 50.0 | 4.9 | +8.92 | 5.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 90-75 | 54.5 | 50.0 | 4.5 | +7.87 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 79-70 | 53.0 | 50.0 | 3.0 | +2.66 | 1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 77-65 | 54.2 | 50.0 | 4.2 | +5.92 | 4.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 90-75 | 54.5 | 50.0 | 4.5 | +7.87 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 50-48 | 51.0 | 50.1 | 1.0 | -1.92 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 8-5 | 61.5 | 50.0 | 11.5 | +2.25 | 17.3 |  |  | keep collecting (13/30) |
| pin_rlm+pin_value | total | 28-22 | 56.0 | 50.0 | 6.0 | +3.41 | 6.8 |  |  | no edge shown yet |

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
| rlm_quiet | both | 68-86 | 44.2 | 37.3 | 6.8 | +27.93 | 18.1 | 0.4 | 43.5 | DROP: below break-even |
| pin_move | both | 21-36 | 36.8 | 50.6 | -13.7 | -16.51 | -29.0 | 0.34 | 47.4 | DROP: below break-even |
| money_delta | both | 14-13 | 51.9 | 40.4 | 11.5 | +4.9 | 18.2 | 0.94 | 55.6 | keep collecting (27/30) |
| pin_rlm | both | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1267-1141 | 52.6 | 50.6 | 2.0 | -76.11 | -3.2 | 0.12 | 40.2 | no edge shown yet |
| rlm_ratio | both | 46-39 | 54.1 | 39.2 | 14.9 | +38.54 | 45.3 | 0.41 | 51.8 | no edge shown yet |
| money_level | both | 287-193 | 59.8 | 58.5 | 1.2 | -27.46 | -5.7 | -0.18 | 38.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 239-203 | 54.1 | 48.9 | 5.1 | +38.84 | 8.8 | 0.23 | 42.8 | no edge shown yet |
| money_moving | both | 178-138 | 56.3 | 50.4 | 6.0 | +29.75 | 9.4 | 0.19 | 43.7 | no edge shown yet |
| pin_value | both | 84-85 | 49.7 | 49.0 | 0.7 | -10.41 | -6.2 | 0.1 | 37.9 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.3 | -34.6 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 630-659 | 48.9 | 50.5 | -1.7 | -99.88 | -7.7 | 0.41 | 45.7 | DROP: below break-even |
| consensus_gap+money_level | both | 70-50 | 58.3 | 63.4 | -5.0 | -12.5 | -10.4 | -0.02 | 40.8 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-37 | 47.9 | 47.2 | 0.7 | -7.43 | -10.5 | 0.24 | 43.7 | no edge shown yet |
| follow_move+rlm_quiet | both | 68-86 | 44.2 | 37.3 | 6.8 | +27.93 | 18.1 | 0.4 | 43.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 46-39 | 54.1 | 39.2 | 14.9 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 118-71 | 62.4 | 49.4 | 13.1 | +45.89 | 24.3 | 0.41 | 46.0 | !! CHECK: follow_move+sharp_gap early both all sits +13.1 pts from its base (49.4%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 105-62 | 62.9 | 57.0 | 5.9 | +3.49 | 2.1 | 0.0 | 45.5 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.5 | 5.0 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.9 | 12.7 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 29-25 | 53.7 | 36.8 | 16.9 | +35.26 | 65.3 | 0.05 | 46.3 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 33-31 | 51.6 | 37.5 | 14.1 | +32.94 | 51.5 | 0.17 | 45.3 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 46-39 | 54.1 | 39.2 | 14.9 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 163-105 | 60.8 | 55.7 | 5.2 | +1.13 | 0.4 | 0.04 | 41.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 111-84 | 56.9 | 48.2 | 8.7 | +38.57 | 19.8 | 0.35 | 46.2 | no edge shown yet |
| money_delta+money_level | both | 4-6 | 40.0 | 43.8 | -3.8 | -1.63 | -16.3 | 1.45 | 80.0 | keep collecting (10/30) |
| money_delta+money_moving | both | 13-13 | 50.0 | 40.0 | 10.0 | +3.99 | 15.4 | 0.98 | 57.7 | keep collecting (26/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.1 | 29.9 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-11 | 50.0 | 39.3 | 10.7 | +4.25 | 19.3 | 1.16 | 68.2 | keep collecting (22/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.5 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 94-79 | 54.3 | 54.1 | 0.3 | -1.29 | -0.7 | 0.89 | 55.5 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.3 | 8.4 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.2 | 3.7 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 43.8 | -15.2 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 50-67 | 42.7 | 49.5 | -6.7 | -9.44 | -8.1 | 0.48 | 44.4 | DROP: below break-even |
| follow_move+money_level | both | 139-69 | 66.8 | 59.6 | 7.3 | -1.01 | -0.5 | 0.06 | 42.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 42.9 | 8.8 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 88-56 | 61.1 | 51.1 | 10.0 | +31.85 | 22.1 | 0.41 | 47.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.3 | 50.7 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-6 | 57.1 | 40.6 | 16.6 | +6.51 | 46.5 | 1.15 | 64.3 | keep collecting (14/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.1 | 23.0 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 26-27 | 49.1 | 38.9 | 10.2 | +25.67 | 48.4 | 0.52 | 43.4 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-17 | 57.5 | 39.2 | 18.3 | +30.93 | 77.3 | 0.85 | 55.0 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.2 | 20.8 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-17 | 32.0 | 50.3 | -18.3 | -9.72 | -38.9 | 0.33 | 40.0 | keep collecting (25/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 48.9 | -6.1 | -4.02 | -14.4 | 0.48 | 50.0 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 4-8 | 33.3 | 51.4 | -18.1 | -4.64 | -38.7 | -0.07 | 41.7 | keep collecting (12/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.6 | -9.6 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 51.0 | -51.0 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 43.7 | -15.1 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.7 | -9.4 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 28.2 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 28.2 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.5 | 26.0 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 50.3 | -0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.2 | -39.2 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-61 | 37.8 | 30.0 | 7.7 | +24.65 | 25.2 | 0.32 | 41.8 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 28-23 | 54.9 | 50.2 | 4.7 | +2.63 | 5.2 | 0.67 | 51.0 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.1 | -17.4 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.3 | -25.8 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.8 | -2.96 | -11.4 | 0.31 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.2 | 5.1 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-4 | 69.2 | 50.1 | 19.1 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 495-382 | 56.4 | 51.7 | 4.8 | -27.41 | -3.1 | 0.04 | 42.1 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 342-349 | 49.5 | 50.1 | -0.6 | -31.53 | -4.6 | 0.02 | 33.4 | DROP: below break-even |
| follow_move | total | 430-410 | 51.2 | 50.0 | 1.2 | -17.18 | -2.0 | 0.28 | 43.8 | no edge shown yet |
| rlm_ratio | moneyline | 21-26 | 44.7 | 30.1 | 14.6 | +28.49 | 60.6 | 0.17 | 48.9 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 51.6 | -1.6 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 22-10 | 68.8 | 50.2 | 18.5 | +10.21 | 31.9 | 0.78 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 168-81 | 67.5 | 66.7 | 0.8 | -23.4 | -9.4 | -0.29 | 41.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 19-18 | 51.4 | 49.3 | 2.1 | -0.84 | -2.3 | 0.97 | 51.4 | no edge shown yet |
| money_level | total | 100-94 | 51.5 | 49.9 | 1.7 | -3.21 | -1.7 | -0.26 | 32.5 | no edge shown yet |
| sharp_gap | moneyline | 111-111 | 50.0 | 47.8 | 2.2 | +14.55 | 6.6 | 0.13 | 45.9 | no edge shown yet |
| sharp_gap | spread | 21-16 | 56.8 | 49.9 | 6.8 | +2.91 | 7.9 | 0.81 | 43.2 | no edge shown yet |
| sharp_gap | total | 107-76 | 58.5 | 50.0 | 8.4 | +21.38 | 11.7 | 0.24 | 38.8 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 82-74 | 52.6 | 50.8 | 1.7 | +6.49 | 4.2 | 0.12 | 48.1 | no edge shown yet |
| money_moving | spread | 19-7 | 73.1 | 49.4 | 23.6 | +10.09 | 38.8 | 0.58 | 50.0 | keep collecting (26/30) |
| money_moving | total | 77-57 | 57.5 | 50.0 | 7.4 | +13.18 | 9.8 | 0.19 | 37.3 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.1 | -21.9 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-38 | 51.3 | 49.3 | 2.0 | -3.03 | -3.9 | 0.24 | 37.2 | no edge shown yet |
| pin_value | total | 42-38 | 52.5 | 50.0 | 2.5 | -0.08 | -0.1 | -0.12 | 35.0 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.4 | -19.1 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 284-353 | 44.6 | 51.5 | -6.9 | -99.71 | -15.7 | 0.31 | 45.1 | DROP: below break-even |
| consensus_gap | spread | 158-124 | 56.0 | 49.2 | 6.9 | +12.77 | 4.5 | 0.31 | 40.4 | no edge shown yet |
| consensus_gap | total | 188-182 | 50.8 | 50.0 | 0.8 | -12.94 | -3.5 | 0.65 | 50.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 83-44 | 65.4 | 62.2 | 3.2 | -10.42 | -8.2 | -0.17 | 44.9 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 50-42 | 54.3 | 58.0 | -3.7 | -3.68 | -4.0 | 0.56 | 50.0 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.1 | -10.8 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 32.6 | 7.4 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-61 | 37.8 | 30.0 | 7.7 | +24.65 | 25.2 | 0.32 | 41.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 51-24 | 68.0 | 66.0 | 2.0 | -7.69 | -10.3 | -0.2 | 48.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-51 | 39.3 | 49.5 | -10.2 | -8.55 | -10.2 | 0.47 | 46.4 | DROP: below break-even |
| follow_move+money_level | moneyline | 88-27 | 76.5 | 67.6 | 8.9 | -5.39 | -4.7 | -0.21 | 40.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 48-28 | 63.2 | 52.3 | 10.9 | +23.25 | 30.6 | 0.25 | 47.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 55-36 | 60.4 | 67.9 | -7.5 | -11.71 | -12.9 | -0.17 | 41.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 57-36 | 61.3 | 48.8 | 12.5 | +25.3 | 27.2 | 0.18 | 45.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 46-48 | 48.9 | 46.3 | 2.6 | +15.44 | 16.4 | 0.34 | 53.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 18-27 | 40.0 | 49.5 | -9.5 | -4.32 | -9.6 | 0.58 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-26 | 44.7 | 30.1 | 14.6 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-19 | 45.7 | 29.5 | 16.2 | +29.4 | 84.0 | -0.1 | 42.9 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-23 | 41.0 | 29.3 | 11.7 | +25.4 | 65.1 | -0.05 | 43.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-26 | 44.7 | 30.1 | 14.6 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.2 | 11.8 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-20 | 39.4 | 32.2 | 7.2 | +20.84 | 63.2 | 0.72 | 48.5 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-11 | 50.0 | 30.2 | 19.8 | +25.85 | 117.5 | 0.95 | 54.5 | keep collecting (22/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.2 | 5.1 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.2 | 8.1 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 1-4 | 20.0 | 54.4 | -34.4 | -3.33 | -66.7 | 0.24 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.9 | -4.0 | -0.32 | -4.6 | 0.2 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 36.9 | -16.9 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.1 | 10.9 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 31.9 | 9.8 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.2 | 38.4 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.2 | 31.8 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.2 | 51.8 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.8 | -71.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 47.6 | -2.1 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 47.6 | 35.8 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 18-11 | 62.1 | 48.6 | 13.5 | +4.34 | 15.0 | 0.34 | 41.4 | keep collecting (29/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 51.6 | -1.6 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 49.0 | 9.8 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 11-6 | 64.7 | 49.0 | 15.7 | +4.03 | 23.7 | 1.24 | 70.6 | keep collecting (17/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 49.0 | -6.1 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.7 | 7.5 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 51.6 | -1.6 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 52.4 | -52.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 52.4 | -52.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 15-12 | 55.6 | 49.4 | 6.2 | +1.53 | 5.7 | 1.19 | 48.1 | keep collecting (27/30) |
| money_moving+sharp_gap | spread | 11-5 | 68.8 | 49.7 | 19.1 | +4.94 | 30.9 | 0.94 | 56.2 | keep collecting (16/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 11-15 | 42.3 | 48.5 | -6.2 | -5.46 | -21.0 | 1.0 | 50.0 | keep collecting (26/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 47.6 | 14.9 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.7 | 5.9 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 49.1 | 7.5 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 48.4 | 26.6 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.6 | 52.4 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 52.4 | -2.4 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 50.8 | 15.9 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 48.5 | -28.5 | -6.26 | -62.6 | 0.4 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 48.8 | -23.8 | -2.17 | -54.2 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+pin_move | spread | 2-6 | 25.0 | 48.8 | -23.8 | -4.15 | -51.8 | 0.12 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.4 | -52.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 28-23 | 54.9 | 50.2 | 4.7 | +2.63 | 5.2 | 0.67 | 51.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-32 | 57.3 | 49.9 | 7.4 | +7.16 | 9.5 | -0.08 | 37.3 | no edge shown yet |
| money_level+sharp_gap | total | 65-49 | 57.0 | 49.9 | 7.1 | +10.02 | 8.8 | -0.01 | 36.0 | no edge shown yet |
| money_moving+sharp_gap | total | 54-31 | 63.5 | 50.0 | 13.5 | +18.18 | 21.4 | 0.25 | 36.5 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.1 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.1 | 21.3 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-32 | 54.9 | 49.9 | 5.0 | +3.41 | 4.8 | 0.25 | 43.7 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.9 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 22-10 | 68.8 | 50.2 | 18.5 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 51-28 | 64.6 | 50.0 | 14.5 | +18.51 | 23.4 | 0.57 | 48.1 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 50.2 | 11.3 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 50.1 | 24.9 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 22-10 | 68.8 | 50.2 | 18.5 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 31-25 | 55.4 | 50.1 | 5.3 | +3.38 | 6.0 | 0.55 | 48.2 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 49.8 | 5.7 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-19 | 42.4 | 49.9 | -7.5 | -6.47 | -19.6 | 0.09 | 42.4 | no edge shown yet |
| consensus_gap+sharp_gap | total | 12-13 | 48.0 | 50.0 | -2.0 | -2.21 | -8.8 | 0.0 | 28.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 50.2 | 16.5 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 50.1 | 9.9 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 50.1 | -7.3 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 50.1 | 16.5 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 50.1 | 19.9 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.2 | 10.9 | +3.09 | 17.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.1 | -16.8 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 50.2 | 20.4 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 16-7 | 69.6 | 50.2 | 19.3 | +7.63 | 33.2 | 0.7 | 52.2 | keep collecting (23/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.1 | -0.1 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 50.1 | 3.7 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.3 | -50.3 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.3 | -0.3 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 50.3 | 29.7 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 49.7 | -29.7 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-8 | 42.9 | 49.9 | -7.1 | -2.46 | -17.6 | 0.14 | 42.9 | keep collecting (14/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 49.7 | -49.7 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 50.3 | -16.9 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 49.9 | 16.8 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 50.3 | -0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 547-775 | 41.4 | 41.7 | -0.3 | -94.76 | -7.2 |  |  | DROP: below break-even |
| pin_move | both | 1192-1215 | 49.5 | 49.6 | -0.0 | -64.96 | -2.7 |  |  | DROP: below break-even |
| money_delta | both | 707-896 | 44.1 | 43.8 | 0.3 | -74.27 | -4.6 |  |  | DROP: below break-even |
| pin_rlm | both | 320-401 | 44.4 | 41.5 | 2.9 | +22.91 | 3.2 |  |  | DROP: below break-even |
| follow_move | both | 1942-1867 | 51.0 | 50.5 | 0.5 | -211.21 | -5.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 462-571 | 44.7 | 42.8 | 1.9 | -14.46 | -1.4 |  |  | DROP: below break-even |
| money_level | both | 2498-1923 | 56.5 | 55.4 | 1.1 | -211.7 | -4.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1984-2252 | 46.8 | 47.7 | -0.9 | -296.41 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 1996-2245 | 47.1 | 47.9 | -0.9 | -291.74 | -6.9 |  |  | DROP: below break-even |
| pin_value | both | 839-826 | 50.4 | 48.6 | 1.7 | +1.69 | 0.1 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 752-795 | 48.6 | 50.6 | -2.0 | -113.81 | -7.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 261-226 | 53.6 | 53.0 | 0.6 | -21.81 | -4.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 318-413 | 43.5 | 47.5 | -4.0 | -49.62 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 189-172 | 52.4 | 51.8 | 0.6 | +9.56 | 2.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 43-67 | 39.1 | 39.0 | 0.1 | +3.32 | 3.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 264-271 | 49.3 | 46.9 | 2.4 | +15.64 | 2.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 49-70 | 41.2 | 39.8 | 1.3 | -4.75 | -4.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 316-421 | 42.9 | 47.1 | -4.2 | -53.49 | -7.3 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1023-1113 | 47.9 | 48.4 | -0.5 | -126.3 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 872-881 | 49.7 | 49.7 | 0.1 | -48.05 | -2.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 259-292 | 47.0 | 42.6 | 4.4 | +28.34 | 5.1 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 290-264 | 52.3 | 49.4 | 3.0 | +4.29 | 0.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 462-571 | 44.7 | 42.8 | 1.9 | -14.46 | -1.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1023-1111 | 47.9 | 48.3 | -0.3 | -118.0 | -5.5 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 668-740 | 47.4 | 48.0 | -0.6 | -47.5 | -3.4 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 313-390 | 44.5 | 41.5 | 3.1 | +27.0 | 3.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 377-413 | 47.7 | 48.1 | -0.3 | -26.9 | -3.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 451-557 | 44.7 | 42.9 | 1.9 | -11.95 | -1.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1933-2189 | 46.9 | 47.7 | -0.8 | -274.05 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 302-328 | 47.9 | 43.2 | 4.7 | +49.68 | 7.9 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 370-372 | 49.9 | 49.5 | 0.4 | -31.0 | -4.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 268-280 | 48.9 | 44.1 | 4.8 | +40.83 | 7.5 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 670-745 | 47.3 | 47.9 | -0.6 | -48.68 | -3.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 83-85 | 49.4 | 46.3 | 3.1 | +8.47 | 5.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 259-292 | 47.0 | 42.6 | 4.4 | +28.34 | 5.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 320-401 | 44.4 | 41.5 | 2.9 | +22.91 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 78-67 | 53.8 | 48.2 | 5.6 | +4.21 | 2.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 377-418 | 47.4 | 48.1 | -0.7 | -31.92 | -4.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 462-571 | 44.7 | 42.8 | 1.9 | -14.46 | -1.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 342-436 | 44.0 | 44.3 | -0.3 | -59.18 | -7.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1313-1180 | 52.7 | 52.5 | 0.2 | -137.76 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1295-1172 | 52.5 | 52.4 | 0.1 | -135.49 | -5.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 1125-840 | 57.3 | 56.1 | 1.2 | -100.23 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 165-154 | 51.7 | 47.3 | 4.4 | +3.85 | 1.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 495-333 | 59.8 | 59.4 | 0.3 | -28.09 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 629-588 | 51.7 | 53.2 | -1.5 | -78.63 | -6.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 412-390 | 51.4 | 50.0 | 1.4 | -31.58 | -3.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 41-90 | 31.3 | 38.2 | -6.9 | -30.25 | -23.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 547-775 | 41.4 | 41.7 | -0.3 | -94.76 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 307-441 | 41.0 | 41.3 | -0.3 | -32.94 | -4.4 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 520-716 | 42.1 | 42.3 | -0.3 | -67.13 | -5.4 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 86-151 | 36.3 | 38.5 | -2.3 | -8.72 | -3.7 |  |  | DROP: below break-even |
| money_delta+money_level | both | 202-204 | 49.8 | 46.8 | 2.9 | +1.21 | 0.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 153-140 | 52.2 | 47.1 | 5.1 | +18.55 | 6.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 517-709 | 42.2 | 42.3 | -0.2 | -63.3 | -5.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 249-375 | 39.9 | 40.0 | -0.1 | -21.64 | -3.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 300-438 | 40.7 | 41.2 | -0.6 | -35.03 | -4.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 164-266 | 38.1 | 41.0 | -2.9 | -57.61 | -13.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 273-330 | 45.3 | 43.2 | 2.0 | +11.68 | 1.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 139-197 | 41.4 | 39.9 | 1.5 | +7.0 | 2.1 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 243-300 | 44.8 | 45.3 | -0.5 | -23.94 | -4.4 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 106-88 | 54.6 | 46.4 | 8.2 | +14.74 | 7.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 174-231 | 43.0 | 41.1 | 1.8 | -4.93 | -1.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 240-304 | 44.1 | 42.5 | 1.6 | -21.75 | -4.0 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 72-88 | 45.0 | 48.1 | -3.1 | -11.84 | -7.4 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.3 | 49.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 161-371 | 30.3 | 28.8 | 1.5 | -47.39 | -8.9 |  |  | DROP: below break-even |
| rlm_quiet | spread | 123-120 | 50.6 | 50.9 | -0.3 | -5.77 | -2.4 |  |  | no edge shown yet |
| rlm_quiet | total | 263-284 | 48.1 | 50.2 | -2.1 | -41.59 | -7.6 |  |  | DROP: below break-even |
| pin_move | moneyline | 284-291 | 49.4 | 47.6 | 1.8 | +30.96 | 5.4 |  |  | no edge shown yet |
| pin_move | spread | 449-462 | 49.3 | 50.3 | -1.0 | -52.61 | -5.8 |  |  | DROP: below break-even |
| pin_move | total | 459-462 | 49.8 | 50.0 | -0.2 | -43.32 | -4.7 |  |  | DROP: below break-even |
| money_delta | moneyline | 143-370 | 27.9 | 29.8 | -1.9 | -63.33 | -12.3 |  |  | DROP: below break-even |
| money_delta | spread | 238-245 | 49.3 | 50.7 | -1.4 | -28.79 | -6.0 |  |  | no edge shown yet |
| money_delta | total | 326-281 | 53.7 | 50.2 | 3.5 | +17.85 | 2.9 |  |  | no edge shown yet |
| pin_rlm | moneyline | 95-212 | 30.9 | 29.5 | 1.4 | +5.84 | 1.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 58-48 | 54.7 | 50.6 | 4.1 | +4.68 | 4.4 |  |  | no edge shown yet |
| pin_rlm | total | 167-141 | 54.2 | 50.2 | 4.0 | +12.39 | 4.0 |  |  | no edge shown yet |
| follow_move | moneyline | 690-607 | 53.2 | 51.4 | 1.8 | -94.8 | -7.3 |  |  | no edge shown yet |
| follow_move | spread | 565-573 | 49.6 | 50.0 | -0.3 | -56.33 | -4.9 |  |  | DROP: below break-even |
| follow_move | total | 687-687 | 50.0 | 50.0 | -0.0 | -60.08 | -4.4 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 111-262 | 29.8 | 29.7 | 0.0 | -26.85 | -7.2 |  |  | DROP: below break-even |
| rlm_ratio | spread | 83-80 | 50.9 | 50.3 | 0.6 | -4.46 | -2.7 |  |  | no edge shown yet |
| rlm_ratio | total | 268-229 | 53.9 | 50.2 | 3.7 | +16.85 | 3.4 |  |  | no edge shown yet |
| money_level | moneyline | 990-426 | 69.9 | 67.6 | 2.3 | -74.62 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 716-709 | 50.2 | 49.4 | 0.9 | -63.92 | -4.5 |  |  | DROP: below break-even |
| money_level | total | 792-788 | 50.1 | 49.9 | 0.3 | -73.16 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 520-780 | 40.0 | 42.9 | -2.9 | -152.26 | -11.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 711-701 | 50.4 | 49.7 | 0.7 | -59.87 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | total | 753-771 | 49.4 | 50.0 | -0.6 | -84.28 | -5.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 535-760 | 41.3 | 43.5 | -2.2 | -131.46 | -10.2 |  |  | DROP: below break-even |
| money_moving | spread | 708-704 | 50.1 | 49.6 | 0.5 | -65.74 | -4.7 |  |  | DROP: below break-even |
| money_moving | total | 753-781 | 49.1 | 50.0 | -1.0 | -94.54 | -6.2 |  |  | DROP: below break-even |
| pin_value | moneyline | 41-103 | 28.5 | 35.2 | -6.7 | +18.13 | 12.6 |  |  | DROP: below break-even |
| pin_value | spread | 380-343 | 52.6 | 49.9 | 2.7 | -12.09 | -1.7 |  |  | no edge shown yet |
| pin_value | total | 418-380 | 52.4 | 50.0 | 2.4 | -4.35 | -0.5 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 374-458 | 45.0 | 51.4 | -6.4 | -107.89 | -13.0 |  |  | DROP: below break-even |
| consensus_gap | spread | 165-147 | 52.9 | 49.5 | 3.4 | -5.58 | -1.8 |  |  | no edge shown yet |
| consensus_gap | total | 213-190 | 52.9 | 49.9 | 3.0 | -0.33 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 356-221 | 61.7 | 62.1 | -0.4 | -42.33 | -7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 341-222 | 60.6 | 61.7 | -1.1 | -46.56 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 496-738 | 40.2 | 42.8 | -2.6 | -126.02 | -10.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 126-125 | 50.2 | 56.2 | -6.0 | -39.0 | -15.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-66 | 15.4 | 29.9 | -14.5 | -32.16 | -41.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 161-371 | 30.3 | 28.8 | 1.5 | -47.39 | -8.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 285-145 | 66.3 | 68.7 | -2.5 | -23.08 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 133-245 | 35.2 | 45.6 | -10.4 | -43.56 | -11.5 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 481-199 | 70.7 | 68.1 | 2.6 | -43.23 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 263-346 | 43.2 | 44.6 | -1.4 | -51.44 | -8.4 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 131-339 | 27.9 | 29.4 | -1.6 | -44.65 | -9.5 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 129-337 | 27.7 | 29.4 | -1.8 | -44.84 | -9.6 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 130-253 | 33.9 | 44.7 | -10.8 | -48.32 | -12.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 254-345 | 42.4 | 44.0 | -1.6 | -52.62 | -8.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 86-224 | 27.7 | 28.7 | -0.9 | -17.75 | -5.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 87-224 | 28.0 | 28.7 | -0.7 | -18.15 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 75-64 | 54.0 | 54.9 | -0.9 | +17.65 | 12.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-45 | 27.4 | 30.3 | -2.9 | +2.35 | 3.8 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-51 | 15.0 | 29.7 | -14.7 | -21.08 | -35.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 230-219 | 51.2 | 48.4 | 2.8 | +27.1 | 6.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 73-134 | 35.3 | 29.9 | 5.4 | +15.51 | 7.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 111-262 | 29.8 | 29.7 | 0.0 | -26.85 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 125-179 | 41.1 | 40.8 | 0.3 | +20.14 | 6.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 94-205 | 31.4 | 29.5 | 1.9 | +11.44 | 3.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 109-254 | 30.0 | 29.8 | 0.2 | -21.97 | -6.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 77-139 | 35.6 | 29.6 | 6.0 | +32.6 | 15.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 83-122 | 40.5 | 29.1 | 11.4 | +43.97 | 21.4 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 64-105 | 37.9 | 30.3 | 7.6 | +28.93 | 17.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 122-183 | 40.0 | 40.2 | -0.2 | +15.31 | 5.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 52-111 | 31.9 | 28.8 | 3.1 | +12.89 | 7.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 73-134 | 35.3 | 29.9 | 5.4 | +15.51 | 7.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 95-212 | 30.9 | 29.5 | 1.4 | +5.84 | 1.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 80-215 | 27.1 | 28.5 | -1.4 | -17.13 | -5.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 111-262 | 29.8 | 29.7 | 0.0 | -26.85 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 25-111 | 18.4 | 29.8 | -11.5 | -22.4 | -16.5 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-66 | 28.3 | 33.4 | -5.2 | +12.87 | 14.0 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 47-97 | 32.6 | 31.0 | 1.7 | +0.03 | 0.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 53-130 | 29.0 | 29.9 | -0.9 | -14.73 | -8.0 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 8-34 | 19.0 | 28.2 | -9.2 | -4.9 | -11.7 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 21-61 | 25.6 | 33.5 | -7.9 | +10.86 | 13.2 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-26 | 33.3 | 39.4 | -6.1 | -2.48 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-23 | 23.3 | 28.2 | -4.9 | +2.09 | 7.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 21-65 | 24.4 | 34.3 | -9.9 | +6.86 | 8.0 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 75-169 | 30.7 | 31.1 | -0.3 | -36.46 | -14.9 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 33-47 | 41.2 | 33.7 | 7.6 | +4.89 | 6.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 62-148 | 29.5 | 30.3 | -0.8 | -28.4 | -13.5 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 157-105 | 59.9 | 65.5 | -5.5 | -22.25 | -8.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-26 | 44.7 | 34.7 | 10.0 | -0.81 | -1.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-36 | 41.9 | 36.0 | 6.0 | -4.59 | -7.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 55-135 | 28.9 | 29.1 | -0.2 | -27.03 | -14.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-14 | 46.2 | 61.7 | -15.6 | -6.83 | -26.3 |  |  | keep collecting (26/30) |
| follow_move+pin_value | moneyline | 6-18 | 25.0 | 39.1 | -14.1 | -2.48 | -10.3 |  |  | keep collecting (24/30) |
| pin_value+rlm_quiet | moneyline | 3-13 | 18.8 | 28.2 | -9.5 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 28.2 | -11.6 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 52-38 | 57.8 | 49.0 | 8.7 | +6.51 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 83-79 | 51.2 | 49.2 | 2.0 | -8.05 | -5.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 50-55 | 47.6 | 49.7 | -2.1 | -11.98 | -11.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-9 | 47.1 | 50.1 | -3.1 | -2.15 | -12.7 |  |  | keep collecting (17/30) |
| consensus_gap+pin_value | spread | 117-98 | 54.4 | 49.5 | 4.9 | +2.16 | 1.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.6 | 11.0 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 82-79 | 50.9 | 49.3 | 1.6 | -8.95 | -5.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 315-305 | 50.8 | 49.7 | 1.1 | -18.86 | -3.0 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 294-304 | 49.2 | 50.2 | -1.0 | -34.91 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 44-36 | 55.0 | 50.5 | 4.5 | +4.16 | 5.2 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 118-94 | 55.7 | 49.7 | 6.0 | +9.24 | 4.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 83-80 | 50.9 | 50.3 | 0.6 | -4.46 | -2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 316-304 | 51.0 | 49.7 | 1.3 | -16.73 | -2.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 250-254 | 49.6 | 49.9 | -0.3 | -28.04 | -5.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 56-48 | 53.8 | 50.6 | 3.2 | +2.86 | 2.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 177-176 | 50.1 | 49.5 | 0.6 | -23.02 | -6.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 81-79 | 50.6 | 50.3 | 0.4 | -5.39 | -3.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 703-696 | 50.3 | 49.6 | 0.6 | -62.25 | -4.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 58-48 | 54.7 | 50.6 | 4.1 | +4.68 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 167-165 | 50.3 | 50.1 | 0.2 | -18.6 | -5.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 52-47 | 52.5 | 50.4 | 2.1 | +0.32 | 0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 253-254 | 49.9 | 49.9 | -0.0 | -25.31 | -5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 20-19 | 51.3 | 50.4 | 0.8 | -1.43 | -3.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 44-36 | 55.0 | 50.5 | 4.5 | +4.16 | 5.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 58-48 | 54.7 | 50.6 | 4.1 | +4.68 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 16-12 | 57.1 | 49.7 | 7.5 | +1.89 | 6.8 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | spread | 177-176 | 50.1 | 49.5 | 0.6 | -23.08 | -6.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 83-80 | 50.9 | 50.3 | 0.6 | -4.46 | -2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 297-294 | 50.3 | 49.4 | 0.8 | -24.18 | -4.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 45-48 | 48.4 | 49.9 | -1.5 | -7.24 | -7.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 543-530 | 50.6 | 49.4 | 1.3 | -41.22 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 93-80 | 53.8 | 48.9 | 4.8 | -0.42 | -0.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 542-531 | 50.5 | 49.3 | 1.2 | -43.13 | -4.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 229-239 | 48.9 | 49.7 | -0.8 | -32.39 | -6.9 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 185-175 | 51.4 | 49.3 | 2.1 | -15.39 | -4.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 24-20 | 54.5 | 50.5 | 4.0 | +0.6 | 1.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 82-98 | 45.6 | 50.5 | -5.0 | -23.21 | -12.9 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 74-71 | 51.0 | 50.0 | 1.1 | -4.33 | -3.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 140-152 | 47.9 | 50.4 | -2.5 | -25.66 | -8.8 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 67-50 | 57.3 | 50.5 | 6.8 | +8.77 | 7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 139-150 | 48.1 | 50.4 | -2.3 | -24.64 | -8.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 123-120 | 50.6 | 50.9 | -0.3 | -5.77 | -2.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 26-15 | 63.4 | 51.1 | 12.3 | +8.78 | 21.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 47-37 | 56.0 | 51.0 | 5.0 | +6.1 | 7.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 30-23 | 56.6 | 50.1 | 6.5 | +4.01 | 7.6 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 70-85 | 45.2 | 50.8 | -5.6 | -21.41 | -13.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 30-43 | 41.1 | 50.4 | -9.3 | -16.01 | -21.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 28-29 | 49.1 | 50.9 | -1.8 | -3.65 | -6.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 31-44 | 41.3 | 51.0 | -9.7 | -15.29 | -20.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 46-37 | 55.4 | 51.0 | 4.5 | +5.14 | 6.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 68-68 | 50.0 | 51.2 | -1.2 | -4.74 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 15-8 | 65.2 | 51.4 | 13.9 | +5.89 | 25.6 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_quiet | spread | 6-6 | 50.0 | 51.6 | -1.6 | -0.82 | -6.9 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 15-16 | 48.4 | 50.9 | -2.5 | -2.76 | -8.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 185-169 | 52.3 | 50.2 | 2.1 | +0.49 | 0.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 415-428 | 49.2 | 49.9 | -0.7 | -52.29 | -6.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 411-420 | 49.5 | 49.9 | -0.5 | -47.71 | -5.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 734-755 | 49.3 | 50.0 | -0.8 | -85.78 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 117-108 | 52.0 | 49.8 | 2.2 | -4.59 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 64-53 | 54.7 | 49.9 | 4.8 | +3.9 | 3.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 121-107 | 53.1 | 49.9 | 3.2 | +0.62 | 0.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 445-462 | 49.1 | 50.1 | -1.0 | -56.0 | -6.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 453-462 | 49.5 | 50.1 | -0.5 | -48.66 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_move | total | 243-244 | 49.9 | 49.9 | -0.0 | -23.98 | -4.9 |  |  | no edge shown yet |
| money_level+pin_value | total | 215-201 | 51.7 | 49.8 | 1.8 | -9.35 | -2.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 190-181 | 51.2 | 50.0 | 1.2 | -9.92 | -2.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 263-284 | 48.1 | 50.2 | -2.1 | -41.59 | -7.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 293-307 | 48.8 | 50.1 | -1.2 | -39.6 | -6.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 173-180 | 49.0 | 50.2 | -1.2 | -20.88 | -5.9 |  |  | no edge shown yet |
| money_delta+money_moving | total | 249-225 | 52.5 | 50.2 | 2.4 | +3.17 | 0.7 |  |  | no edge shown yet |
| follow_move+money_level | total | 347-347 | 50.0 | 49.9 | 0.1 | -32.83 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 166-152 | 52.2 | 50.0 | 2.2 | -2.48 | -0.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 179-176 | 50.4 | 50.0 | 0.4 | -14.74 | -4.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 179-177 | 50.3 | 50.0 | 0.3 | -15.7 | -4.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 102-89 | 53.4 | 49.9 | 3.5 | +1.99 | 1.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 104-89 | 53.9 | 49.9 | 3.9 | +3.78 | 2.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 83-63 | 56.8 | 49.9 | 6.9 | +10.69 | 7.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 37-20 | 64.9 | 50.1 | 14.8 | +13.09 | 23.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 23-18 | 56.1 | 50.1 | 6.0 | +2.73 | 6.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 78-87 | 47.3 | 50.2 | -3.0 | -15.29 | -9.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 249-222 | 52.9 | 50.2 | 2.7 | +6.17 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 168-177 | 48.7 | 50.2 | -1.5 | -22.42 | -6.5 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 95-86 | 52.5 | 50.1 | 2.4 | +0.65 | 0.4 |  |  | no edge shown yet |
| money_delta+pin_move | total | 126-118 | 51.6 | 50.2 | 1.5 | -2.56 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 295-308 | 48.9 | 50.1 | -1.1 | -38.69 | -6.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 348-358 | 49.3 | 50.0 | -0.7 | -40.25 | -5.7 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 54-59 | 47.8 | 50.2 | -2.4 | -9.58 | -8.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 18-13 | 58.1 | 50.1 | 8.0 | +3.12 | 10.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 32-14 | 69.6 | 50.0 | 19.5 | +14.56 | 31.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 142-122 | 53.8 | 50.2 | 3.6 | +8.67 | 3.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 268-229 | 53.9 | 50.2 | 3.7 | +16.85 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 55-39 | 58.5 | 50.2 | 8.3 | +11.55 | 12.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 94-70 | 57.3 | 50.1 | 7.2 | +15.68 | 9.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 163-137 | 54.3 | 50.2 | 4.1 | +12.7 | 4.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 261-224 | 53.8 | 50.2 | 3.6 | +15.41 | 3.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 167-141 | 54.2 | 50.2 | 4.0 | +12.39 | 4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 152-128 | 54.3 | 50.2 | 4.1 | +11.58 | 4.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 56-43 | 56.6 | 50.2 | 6.4 | +7.81 | 7.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 142-122 | 53.8 | 50.2 | 3.6 | +8.67 | 3.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 167-141 | 54.2 | 50.2 | 4.0 | +12.39 | 4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 60-45 | 57.1 | 50.1 | 7.0 | +9.42 | 9.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 268-229 | 53.9 | 50.2 | 3.7 | +16.85 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 93-72 | 56.4 | 50.2 | 6.1 | +13.45 | 8.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 148-113 | 56.7 | 50.2 | 6.5 | +22.66 | 8.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 78-56 | 58.2 | 50.1 | 8.1 | +14.68 | 11.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 122-140 | 46.6 | 50.2 | -3.6 | -27.55 | -10.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 72-78 | 48.0 | 50.2 | -2.2 | -11.78 | -7.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 143-145 | 49.7 | 50.2 | -0.6 | -13.29 | -4.6 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.3 | 49.7 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 320-481 | 40.0 | -1.7 | -9.9 |  |
| rlm_quiet | close | 3k+ bets | 146-190 | 43.5 | 1.6 | -3.9 |  |
| rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.8 | -1.4 |  |
| rlm_quiet | close | pin $1-2k | 166-233 | 41.6 | -2.5 | -8.6 |  |
| rlm_quiet | close | pin $2k+ | 160-207 | 43.6 | 6.3 | 4.9 |  |
| rlm_quiet | close | pin limit <$1k | 92-83 | 52.6 | 2.6 | 1.1 |  |
| pin_move | close | 1-3k bets | 727-708 | 50.7 | 1.4 | -1.0 |  |
| pin_move | close | 3k+ bets | 309-347 | 47.1 | -2.7 | -7.6 |  |
| pin_move | close | <1k bets | 156-157 | 49.8 | -0.4 | 0.5 |  |
| pin_move | close | pin $1-2k | 555-547 | 50.4 | 0.4 | -1.0 |  |
| pin_move | close | pin $2k+ | 455-480 | 48.7 | -0.3 | -3.9 |  |
| pin_move | close | pin limit <$1k | 182-188 | 49.2 | -0.7 | -4.8 |  |
| money_delta | close | 1-3k bets | 422-527 | 44.5 | 0.3 | -7.1 |  |
| money_delta | close | 3k+ bets | 199-242 | 45.1 | 1.6 | 0.4 |  |
| money_delta | close | <1k bets | 86-127 | 40.4 | -2.4 | -4.1 |  |
| money_delta | close | pin $1-2k | 255-265 | 49.0 | 3.4 | 3.7 |  |
| money_delta | close | pin $2k+ | 194-272 | 41.6 | 1.0 | -7.0 |  |
| money_delta | close | pin limit <$1k | 102-95 | 51.8 | 1.9 | 1.5 |  |
| pin_rlm | close | 1-3k bets | 194-233 | 45.4 | 3.9 | 4.7 |  |
| pin_rlm | close | 3k+ bets | 83-118 | 41.3 | 0.0 | -6.3 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 145-163 | 47.1 | 2.9 | 6.6 |  |
| pin_rlm | close | pin $2k+ | 106-181 | 36.9 | 1.9 | -4.4 |  |
| pin_rlm | close | pin limit <$1k | 69-57 | 54.8 | 5.2 | 12.2 |  |
| follow_move | close | 1-3k bets | 1174-1127 | 51.0 | 0.9 | -5.4 |  |
| follow_move | close | 3k+ bets | 469-471 | 49.9 | -0.8 | -6.2 |  |
| follow_move | close | <1k bets | 299-266 | 52.9 | 1.5 | -4.6 |  |
| follow_move | close | pin $1-2k | 616-636 | 49.2 | -1.1 | -6.7 |  |
| follow_move | close | pin $2k+ | 563-506 | 52.7 | 2.0 | -1.1 |  |
| follow_move | close | pin limit <$1k | 229-223 | 50.7 | 0.6 | -3.3 |  |
| rlm_ratio | close | 1-3k bets | 285-360 | 44.2 | 1.2 | -3.2 |  |
| rlm_ratio | close | 3k+ bets | 110-143 | 43.5 | 0.8 | -4.5 |  |
| rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| rlm_ratio | close | pin $1-2k | 174-182 | 48.9 | 3.6 | 4.9 |  |
| rlm_ratio | close | pin $2k+ | 102-151 | 40.3 | 3.7 | -2.7 |  |
| rlm_ratio | close | pin limit <$1k | 86-70 | 55.1 | 5.3 | 6.3 |  |
| money_level | close | 1-3k bets | 1534-1126 | 57.7 | 2.3 | -3.0 |  |
| money_level | close | 3k+ bets | 599-520 | 53.5 | -1.5 | -7.0 |  |
| money_level | close | <1k bets | 365-272 | 57.3 | 1.3 | -7.5 |  |
| money_level | close | pin $1-2k | 742-671 | 52.5 | -1.0 | -7.0 |  |
| money_level | close | pin $2k+ | 707-562 | 55.7 | -1.8 | -7.6 |  |
| money_level | close | pin limit <$1k | 254-263 | 49.1 | -1.0 | -6.8 |  |
| sharp_gap | close | 1-3k bets | 1193-1349 | 46.9 | -0.7 | -7.6 |  |
| sharp_gap | close | 3k+ bets | 499-589 | 45.9 | -1.6 | -6.0 |  |
| sharp_gap | close | <1k bets | 292-310 | 48.5 | 0.2 | -5.6 |  |
| sharp_gap | close | pin $1-2k | 646-708 | 47.7 | -0.6 | -4.3 |  |
| sharp_gap | close | pin $2k+ | 550-674 | 44.9 | -1.2 | -6.7 |  |
| sharp_gap | close | pin limit <$1k | 246-249 | 49.7 | -0.1 | -3.0 |  |
| money_moving | close | 1-3k bets | 1204-1345 | 47.2 | -0.7 | -7.5 |  |
| money_moving | close | 3k+ bets | 502-588 | 46.1 | -1.8 | -6.3 |  |
| money_moving | close | <1k bets | 290-308 | 48.5 | 0.3 | -4.6 |  |
| money_moving | close | pin $1-2k | 646-711 | 47.6 | -0.9 | -4.5 |  |
| money_moving | close | pin $2k+ | 556-668 | 45.4 | -0.8 | -6.1 |  |
| money_moving | close | pin limit <$1k | 244-257 | 48.7 | -1.1 | -5.0 |  |
| pin_value | close | 1-3k bets | 522-494 | 51.4 | 2.8 | 2.4 |  |
| pin_value | close | 3k+ bets | 192-227 | 45.8 | -3.3 | -11.4 |  |
| pin_value | close | <1k bets | 123-104 | 54.2 | 5.9 | 10.3 |  |
| pin_value | close | pin $1-2k | 391-406 | 49.1 | 0.2 | -2.9 |  |
| pin_value | close | pin $2k+ | 253-267 | 48.7 | 1.1 | -0.4 |  |
| pin_value | close | pin limit <$1k | 195-153 | 56.0 | 6.2 | 7.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.6 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.6 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 453-465 | 49.3 | -1.2 | -7.7 |  |
| consensus_gap | close | 3k+ bets | 192-198 | 49.2 | -2.8 | -2.7 |  |
| consensus_gap | close | <1k bets | 106-129 | 45.1 | -3.7 | -13.1 |  |
| consensus_gap | close | pin $1-2k | 227-213 | 51.6 | 0.8 | 4.2 |  |
| consensus_gap | close | pin $2k+ | 237-219 | 52.0 | -2.2 | -2.7 |  |
| consensus_gap | close | pin limit <$1k | 79-72 | 52.3 | 2.5 | 1.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 159-137 | 53.7 | 2.0 | -2.0 |  |
| consensus_gap+money_level | close | 1-3k bets | 308-180 | 63.1 | 3.6 | 2.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 193-242 | 44.4 | -2.7 | -7.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 117-97 | 54.7 | 4.1 | 9.6 |  |
| consensus_gap+pin_value | close | 1-3k bets | 166-170 | 49.4 | 2.7 | 2.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 192-247 | 43.7 | -2.8 | -8.4 |  |
| follow_move+money_level | close | 1-3k bets | 696-502 | 58.1 | 2.4 | -3.3 |  |
| follow_move+money_moving | close | 1-3k bets | 633-681 | 48.2 | -0.1 | -5.5 |  |
| follow_move+pin_move | close | 1-3k bets | 523-521 | 50.1 | 0.7 | -3.1 |  |
| follow_move+pin_value | close | 1-3k bets | 176-158 | 52.7 | 3.4 | 2.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 634-680 | 48.2 | 0.2 | -5.0 |  |
| money_level+money_moving | close | 1-3k bets | 814-700 | 53.8 | 1.3 | -3.3 |  |
| money_level+pin_move | close | 1-3k bets | 398-345 | 53.6 | 0.8 | -2.7 |  |
| money_level+pin_value | close | 1-3k bets | 265-223 | 54.3 | 4.5 | 1.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 797-693 | 53.5 | 1.2 | -3.3 |  |
| money_moving+pin_move | close | 1-3k bets | 421-431 | 49.4 | 1.4 | -0.8 |  |
| money_moving+pin_value | close | 1-3k bets | 237-247 | 49.0 | 1.0 | -1.8 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1161-1306 | 47.1 | -0.7 | -7.2 |  |
| pin_move+pin_value | close | 1-3k bets | 229-215 | 51.6 | 2.1 | -0.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 425-434 | 49.5 | 1.6 | -0.5 |  |
| pin_value+sharp_gap | close | 1-3k bets | 238-253 | 48.5 | 0.6 | -2.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 320-481 | 40.0 | -1.7 | -9.9 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 176-278 | 38.8 | -2.3 | -9.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 45-90 | 33.3 | -5.1 | -16.6 |  |
| follow_move+money_delta | close | 1-3k bets | 213-260 | 45.0 | 0.3 | -8.6 |  |
| money_delta+money_level | close | 1-3k bets | 128-119 | 51.8 | 4.2 | 4.9 |  |
| money_delta+money_moving | close | 1-3k bets | 306-429 | 41.6 | -1.0 | -10.3 |  |
| money_delta+pin_value | close | 1-3k bets | 90-77 | 53.9 | 6.7 | 8.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 305-425 | 41.8 | -0.8 | -10.0 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 152-168 | 47.5 | 2.1 | -2.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 29-45 | 39.2 | 0.7 | 4.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 69-50 | 58.0 | 10.7 | 12.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 183-189 | 49.2 | 6.0 | 8.0 |  |
| pin_rlm+pin_value | close | 1-3k bets | 53-52 | 50.5 | 4.5 | 10.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 194-233 | 45.4 | 3.9 | 4.7 |  |
| money_delta+pin_rlm | close | 1-3k bets | 104-133 | 43.9 | 2.5 | -3.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 189-225 | 45.7 | 4.0 | 5.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 34-49 | 41.0 | 1.4 | -1.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 285-360 | 44.2 | 1.2 | -3.2 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 146-192 | 43.2 | 0.2 | -10.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 109-97 | 52.9 | 4.8 | 2.6 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 278-349 | 44.3 | 1.3 | -2.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 161-160 | 50.2 | 6.0 | 6.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 49-42 | 53.8 | 6.0 | 3.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 285-360 | 44.2 | 1.2 | -3.2 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 23-58 | 28.4 | -8.4 | -23.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 152-170 | 47.2 | 4.5 | 2.4 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 170-276 | 38.1 | -2.9 | -10.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 156-197 | 44.2 | 1.0 | -3.4 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 77-120 | 39.1 | -0.5 | -6.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 152-170 | 47.2 | 4.5 | 2.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 144-240 | 37.5 | -2.3 | -8.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 95-163 | 36.8 | -4.6 | -20.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 40-51 | 44.0 | -3.3 | -4.3 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.7 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 73-63 | 53.7 | -1.2 | -4.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 81-109 | 42.6 | -6.1 | -0.4 |  |
| consensus_gap+pin_move | close | 3k+ bets | 57-54 | 51.4 | -2.2 | -4.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -2.5 | -8.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 67-70 | 48.9 | 1.2 | -0.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 11-13 | 45.8 | 3.8 | 3.1 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 80-110 | 42.1 | -6.2 | 0.3 |  |
| follow_move+money_moving | close | 3k+ bets | 244-295 | 45.3 | -3.2 | -10.6 |  |
| follow_move+pin_move | close | 3k+ bets | 242-251 | 49.1 | -0.9 | -3.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 73-87 | 45.6 | 3.1 | 2.3 |  |
| follow_move+pin_value | close | 3k+ bets | 73-80 | 47.7 | -2.0 | -10.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 110-143 | 43.5 | 0.8 | -4.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 243-294 | 45.3 | -2.8 | -9.5 |  |
| money_moving+pin_move | close | 3k+ bets | 166-217 | 43.3 | -4.8 | -12.2 |  |
| money_moving+pin_rlm | close | 3k+ bets | 81-115 | 41.3 | 0.2 | -5.9 |  |
| money_moving+pin_value | close | 3k+ bets | 91-124 | 42.3 | -6.1 | -15.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 106-140 | 43.1 | 0.5 | -5.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 489-575 | 46.0 | -1.6 | -5.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 78-100 | 43.8 | 0.9 | -1.3 |  |
| pin_move+pin_value | close | 3k+ bets | 89-109 | 44.9 | -4.6 | -15.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 73-87 | 45.6 | 1.8 | 0.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 164-218 | 42.9 | -5.0 | -12.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 20-27 | 42.6 | -4.6 | -19.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 73-87 | 45.6 | 3.1 | 2.3 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 83-118 | 41.3 | 0.0 | -6.3 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 20-22 | 47.6 | -1.0 | -9.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 91-124 | 42.3 | -6.2 | -15.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 110-143 | 43.5 | 0.8 | -4.5 |  |
| follow_move+money_delta | close | 3k+ bets | 86-119 | 42.0 | -1.6 | -8.7 |  |
| money_level+money_moving | close | 3k+ bets | 308-312 | 49.7 | -2.6 | -8.5 |  |
| money_level+sharp_gap | close | 3k+ bets | 302-309 | 49.4 | -2.6 | -8.1 |  |
| follow_move+money_level | close | 3k+ bets | 261-226 | 53.6 | -2.4 | -9.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 35-34 | 50.7 | 4.4 | 2.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 119-105 | 53.1 | -6.1 | -12.0 |  |
| money_level+pin_move | close | 3k+ bets | 150-160 | 48.4 | -5.6 | -12.8 |  |
| money_level+pin_value | close | 3k+ bets | 95-116 | 45.0 | -5.3 | -16.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-24 | 40.0 | -1.5 | -12.5 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 146-190 | 43.5 | 1.6 | -3.9 |  |
| money_delta+money_moving | close | 3k+ bets | 152-189 | 44.6 | 2.0 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 64-96 | 40.0 | -0.4 | -6.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 82-118 | 41.0 | -0.7 | -7.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 79-117 | 40.3 | -1.4 | -9.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 30-35 | 46.2 | 5.8 | 25.1 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 44-69 | 38.9 | -1.7 | -8.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 150-186 | 44.6 | 2.2 | 3.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 82-100 | 45.1 | 2.4 | 1.0 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 40-59 | 40.4 | 0.1 | -2.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-29 | 39.6 | -9.4 | -24.7 |  |
| money_delta+money_level | close | 3k+ bets | 56-56 | 50.0 | 4.0 | 0.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 24-23 | 51.1 | 6.1 | 5.8 |  |
| money_delta+pin_value | close | 3k+ bets | 45-51 | 46.9 | -0.3 | -7.6 |  |
| money_delta+pin_move | close | 3k+ bets | 69-93 | 42.6 | -2.7 | -6.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 50-63 | 44.2 | 3.1 | 3.6 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 60-70 | 46.2 | 4.2 | 4.8 |  |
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
| money_level+pin_value | close | <1k bets | 52-50 | 51.0 | 0.9 | -4.3 |  |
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
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.3 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 62-98 | 38.8 | -2.0 | -1.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.8 | -1.4 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-34 | 42.4 | 2.2 | 9.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-42 | 44.7 | 3.1 | 8.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-45 | 53.1 | 11.6 | 29.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-39 | 51.2 | 10.9 | 27.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.4 | 25.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| follow_move+money_level | close | <1k bets | 168-109 | 60.6 | 2.9 | -5.0 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -6.0 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.4 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.7 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.4 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-26 | 52.7 | -2.4 | -17.9 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.7 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.5 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-33 | 51.5 | 6.6 | 32.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.3 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.7 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.6 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 11.9 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.2 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-29 | 38.3 | -6.1 | -24.2 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.3 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.5 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.8 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.8 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 86-71 | 54.8 | 1.7 | -0.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 99-109 | 47.6 | -1.0 | 5.0 |  |
| consensus_gap+pin_move | close | pin $1-2k | 87-77 | 53.0 | 1.1 | 7.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-23 | 47.7 | 5.6 | 26.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 122-127 | 49.0 | 1.8 | 0.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 97-107 | 47.5 | -0.4 | 5.9 |  |
| follow_move+money_moving | close | pin $1-2k | 356-387 | 47.9 | -0.9 | -4.8 |  |
| follow_move+pin_move | close | pin $1-2k | 397-414 | 49.0 | -1.0 | -4.0 |  |
| follow_move+pin_rlm | close | pin $1-2k | 124-130 | 48.8 | 3.5 | 7.4 |  |
| follow_move+pin_value | close | pin $1-2k | 137-142 | 49.1 | -0.6 | -7.2 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 174-182 | 48.9 | 3.6 | 4.9 |  |
| follow_move+sharp_gap | close | pin $1-2k | 360-386 | 48.3 | -0.6 | -4.3 |  |
| money_moving+pin_move | close | pin $1-2k | 316-337 | 48.4 | -0.5 | -1.3 |  |
| money_moving+pin_rlm | close | pin $1-2k | 141-156 | 47.5 | 3.0 | 7.8 |  |
| money_moving+pin_value | close | pin $1-2k | 166-193 | 46.2 | -2.2 | -7.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 171-175 | 49.4 | 3.9 | 6.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 629-691 | 47.7 | -0.7 | -4.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 142-145 | 49.5 | 4.1 | 10.9 |  |
| pin_move+pin_value | close | pin $1-2k | 169-189 | 47.2 | -2.6 | -9.7 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 135-130 | 50.9 | 4.6 | 10.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 319-342 | 48.3 | -0.3 | -1.6 |  |
| pin_rlm+pin_value | close | pin $1-2k | 37-43 | 46.2 | -2.0 | -7.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 124-130 | 48.8 | 3.5 | 7.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 145-163 | 47.1 | 2.9 | 6.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 39-38 | 50.6 | 1.6 | -3.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 165-189 | 46.6 | -1.8 | -7.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 174-182 | 48.9 | 3.6 | 4.9 |  |
| follow_move+money_level | close | pin $1-2k | 359-318 | 53.0 | -0.9 | -6.8 |  |
| money_level+rlm_ratio | close | pin $1-2k | 69-58 | 54.3 | 6.6 | 5.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 408-411 | 49.8 | -1.5 | -7.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-20 | 35.5 | -6.5 | -18.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 166-233 | 41.6 | -2.5 | -8.6 |  |
| money_level+money_moving | close | pin $1-2k | 410-414 | 49.8 | -1.7 | -8.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 139-108 | 56.3 | -0.4 | -3.9 |  |
| money_level+pin_value | close | pin $1-2k | 192-184 | 51.1 | 1.2 | -4.7 |  |
| money_level+pin_move | close | pin $1-2k | 292-281 | 51.0 | -1.5 | -7.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 101-128 | 44.1 | 0.1 | 1.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 117-146 | 44.5 | -1.0 | 0.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 62-86 | 41.9 | -2.0 | 2.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 82-109 | 42.9 | -0.3 | 2.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 101-129 | 43.9 | -0.1 | 0.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 48-42 | 53.3 | 6.8 | 4.7 |  |
| follow_move+money_delta | close | pin $1-2k | 132-147 | 47.3 | 1.6 | -2.4 |  |
| money_delta+money_moving | close | pin $1-2k | 182-208 | 46.7 | 2.4 | 2.4 |  |
| money_delta+pin_move | close | pin $1-2k | 122-127 | 49.0 | 2.4 | 2.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 83-95 | 46.6 | 3.2 | 3.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 95-104 | 47.7 | 3.2 | 1.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 182-206 | 46.9 | 2.6 | 2.9 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.6 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 74-68 | 52.1 | 4.3 | 1.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 32-33 | 49.2 | 7.6 | 32.0 |  |
| money_delta+pin_value | close | pin $1-2k | 76-70 | 52.1 | 3.7 | 5.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 55-87 | 38.7 | -4.3 | -13.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-53 | 36.1 | -13.0 | -30.3 |  |
| consensus_gap+follow_move | close | pin $2k+ | 78-59 | 56.9 | -0.3 | -6.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 19-45 | 29.7 | -6.3 | -35.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 160-111 | 59.0 | -4.9 | -9.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 84-127 | 39.8 | -8.3 | -12.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 73-70 | 51.0 | -1.5 | -5.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 83-90 | 48.0 | 3.1 | 6.9 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-20 | 23.1 | -11.3 | -49.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 85-131 | 39.4 | -8.7 | -11.8 |  |
| follow_move+money_delta | close | pin $2k+ | 78-114 | 40.6 | 0.5 | -8.4 |  |
| follow_move+money_level | close | pin $2k+ | 314-219 | 58.9 | -0.2 | -4.8 |  |
| follow_move+money_moving | close | pin $2k+ | 262-294 | 47.1 | 0.5 | -4.7 |  |
| follow_move+pin_move | close | pin $2k+ | 352-335 | 51.2 | 2.0 | 0.6 |  |
| follow_move+pin_value | close | pin $2k+ | 76-66 | 53.5 | 5.2 | 7.8 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 102-151 | 40.3 | 3.7 | -2.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 257-293 | 46.7 | 0.3 | -4.9 |  |
| money_delta+money_level | close | pin $2k+ | 52-50 | 51.0 | 6.5 | 3.5 |  |
| money_delta+money_moving | close | pin $2k+ | 142-217 | 39.6 | 1.1 | -7.3 |  |
| money_delta+pin_move | close | pin $2k+ | 76-121 | 38.6 | -2.8 | -12.6 |  |
| money_delta+pin_value | close | pin $2k+ | 45-55 | 45.0 | 0.8 | -7.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 49-79 | 38.3 | 1.7 | -6.7 |  |
| money_delta+sharp_gap | close | pin $2k+ | 140-215 | 39.4 | 0.9 | -7.5 |  |
| money_level+money_moving | close | pin $2k+ | 366-355 | 50.8 | -2.1 | -7.6 |  |
| money_level+pin_move | close | pin $2k+ | 235-200 | 54.0 | -1.7 | -5.5 |  |
| money_level+pin_value | close | pin $2k+ | 115-117 | 49.6 | -0.6 | -8.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 33-35 | 48.5 | 3.9 | -1.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 362-358 | 50.3 | -2.5 | -8.0 |  |
| money_moving+pin_move | close | pin $2k+ | 236-278 | 45.9 | -0.2 | -4.8 |  |
| money_moving+pin_value | close | pin $2k+ | 123-147 | 45.6 | -1.0 | -3.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 102-149 | 40.6 | 4.1 | -2.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 543-661 | 45.1 | -1.0 | -6.3 |  |
| pin_move+pin_value | close | pin $2k+ | 113-111 | 50.4 | 1.7 | -3.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 81-103 | 44.0 | 6.2 | 6.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 234-279 | 45.6 | -0.5 | -4.9 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 13-16 | 44.8 | 1.4 | -13.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 123-151 | 44.9 | -1.8 | -4.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 102-151 | 40.3 | 3.7 | -2.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-39 | 25.0 | -9.2 | -30.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-23 | 30.3 | -4.1 | -35.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 83-117 | 41.5 | 5.8 | 3.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 160-207 | 43.6 | 6.3 | 4.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 106-179 | 37.2 | 2.2 | -3.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 80-121 | 39.8 | 5.0 | -0.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 92-126 | 42.2 | 5.5 | 3.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 113-138 | 45.0 | 6.5 | 7.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 52-88 | 37.1 | 4.7 | 2.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 83-117 | 41.5 | 5.8 | 3.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 106-181 | 36.9 | 1.9 | -4.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 61-104 | 37.0 | 4.4 | -1.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 79-121 | 39.5 | 4.5 | -0.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 54-103 | 34.4 | -0.5 | -10.6 |  |
| money_level+pin_rlm | close | pin $2k+ | 33-26 | 55.9 | 12.5 | 12.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 19-30 | 38.8 | -1.8 | -5.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 45-76 | 37.2 | 0.5 | -9.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-20 | 44.4 | 1.0 | 12.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 55-61 | 47.4 | -2.4 | -8.9 |  |
| money_level+money_moving | close | pin limit <$1k | 134-148 | 47.5 | -2.4 | -9.2 |  |
| money_level+sharp_gap | close | pin limit <$1k | 130-141 | 48.0 | -1.9 | -8.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 232-237 | 49.5 | -0.3 | -3.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 42-43 | 49.4 | -0.8 | -8.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 29-25 | 53.7 | 4.7 | 9.5 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 59-54 | 52.2 | 2.8 | 2.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 141-148 | 48.8 | -1.1 | -6.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 145-146 | 49.8 | -0.0 | -4.4 |  |
| money_level+pin_move | close | pin limit <$1k | 102-107 | 48.8 | -1.2 | -7.1 |  |
| money_level+pin_value | close | pin limit <$1k | 105-89 | 54.1 | 4.3 | 2.4 |  |
| pin_move+pin_value | close | pin limit <$1k | 88-72 | 55.0 | 5.1 | 7.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 32-19 | 62.7 | 13.1 | 16.9 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 38-40 | 48.7 | -0.2 | -2.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 40-42 | 48.8 | -0.3 | -2.2 |  |
| follow_move+money_level | close | pin limit <$1k | 114-120 | 48.7 | -1.5 | -7.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 123-132 | 48.2 | -1.7 | -7.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 77-56 | 57.9 | 7.9 | 10.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 116-125 | 48.1 | -1.7 | -6.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 88-73 | 54.7 | 4.9 | 6.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 117-124 | 48.5 | -1.3 | -5.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 89-78 | 53.3 | 3.5 | 3.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 92-83 | 52.6 | 2.6 | 1.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 60-51 | 54.1 | 4.2 | 3.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 82-80 | 50.6 | 0.8 | -0.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-10 | 58.3 | 10.2 | 29.5 |  |
| money_delta+money_level | close | pin limit <$1k | 28-33 | 45.9 | -4.2 | -12.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 32-15 | 68.1 | 18.4 | 39.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 81-78 | 50.9 | 1.2 | 0.4 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 45-52 | 46.4 | -3.2 | -6.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 9-5 | 64.3 | 17.4 | 54.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 37-33 | 52.9 | 3.6 | 7.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 66-55 | 54.5 | 5.1 | 12.1 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 68-57 | 54.4 | 4.7 | 8.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 27-12 | 69.2 | 19.6 | 43.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 69-57 | 54.8 | 5.2 | 12.2 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 9-4 | 69.2 | 20.8 | 32.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 26-15 | 63.4 | 13.2 | 21.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 27-26 | 50.9 | 1.5 | -1.9 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 43-46 | 48.3 | -1.4 | -6.9 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 52-45 | 53.6 | 3.8 | 3.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 86-70 | 55.1 | 5.3 | 6.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 45-41 | 52.3 | 2.6 | 0.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 54-51 | 51.4 | 1.6 | -1.0 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 81-67 | 54.7 | 5.0 | 5.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 52-47 | 52.5 | 2.8 | 1.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 25-23 | 52.1 | 2.7 | 0.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 52-45 | 53.6 | 3.8 | 3.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 51-40 | 56.0 | 6.3 | 7.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 86-70 | 55.1 | 5.3 | 6.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-20 | 55.6 | 5.4 | 6.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-26 | 52.7 | 2.9 | 2.2 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 26-13 | 66.7 | 16.5 | 27.8 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 9-6 | 60.0 | 11.4 | 15.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.7 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.2 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 65-77 | 45.8 | 8.7 | 21.3 | 0.44 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -0.5 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-32 | 39.6 | -10.6 | -23.6 | 0.2 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.7 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-22 | 40.5 | -9.9 | -24.1 | 0.34 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-12 | 50.0 | 10.8 | 17.5 | 1.02 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.4 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -18.8 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.1 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.4 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 1077-946 | 53.2 | 2.6 | -2.1 | 0.12 |
| follow_move | early | pin $1-2k | 49-41 | 54.4 | 4.8 | 4.0 | -0.4 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 72-66 | 52.2 | 2.3 | -1.1 | -0.14 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.1 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.3 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 43.5 | 59.7 | 0.33 |
| money_level | early | <1k bets | 256-173 | 59.7 | 0.7 | -6.5 | -0.2 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 2.7 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.2 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.5 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 211-181 | 53.8 | 4.8 | 7.3 | 0.26 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.4 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.1 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 153-127 | 54.6 | 4.1 | 5.8 | 0.2 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.9 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.6 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.1 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 69-74 | 48.3 | -0.9 | -8.8 | 0.11 |
| pin_value | early | pin $1-2k | 22-34 | 39.3 | -8.3 | -26.3 | 0.2 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 61-51 | 54.5 | 4.7 | 3.1 | 0.05 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.6 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.3 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 531-559 | 48.7 | -1.9 | -8.7 | 0.42 |
| consensus_gap | early | pin $1-2k | 29-33 | 46.8 | -3.1 | -12.9 | 0.37 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-43 | 40.3 | -9.8 | -19.2 | 0.21 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.4 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.1 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.4 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 4.8 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.1 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.0 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.1 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.6 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -1.0 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.1 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.3 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.5 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.2 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.5 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -20.5 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.1 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.2 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.4 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.1 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.4 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 23.1 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.1 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.6 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.2 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.4 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 16.4 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.1 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.0 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 49.7 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 84-70 | 54.5 | 0.3 | 1.1 | 1.0 |
| consensus_gap+money_level | early | <1k bets | 65-43 | 60.2 | -4.0 | -7.6 | -0.04 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 124-58 | 68.1 | 7.9 | 0.4 | 0.06 |
| follow_move+sharp_gap | early | <1k bets | 106-61 | 63.5 | 13.9 | 25.0 | 0.47 |
| money_level+sharp_gap | early | <1k bets | 144-92 | 61.0 | 4.8 | -0.6 | 0.04 |
| follow_move+money_moving | early | <1k bets | 76-51 | 59.8 | 8.5 | 21.7 | 0.44 |
| money_level+money_moving | early | <1k bets | 89-57 | 61.0 | 3.5 | -2.3 | -0.03 |
| money_moving+sharp_gap | early | <1k bets | 96-77 | 55.5 | 7.0 | 16.4 | 0.37 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.7 | -4.6 | 0.59 |
| follow_move+money_delta | early | <1k bets | 6-6 | 50.0 | 10.8 | 40.1 | 1.34 |
| money_delta+money_level | early | <1k bets | 4-5 | 44.4 | 1.6 | -7.0 | 1.5 |
| money_delta+money_moving | early | <1k bets | 11-12 | 47.8 | 9.1 | 14.3 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 10-10 | 50.0 | 11.9 | 21.9 | 1.23 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 65-77 | 45.8 | 8.7 | 21.3 | 0.44 |
| money_moving+rlm_quiet | early | <1k bets | 24-25 | 49.0 | 10.0 | 52.6 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 31-28 | 52.5 | 15.0 | 50.9 | 0.22 |
| follow_move+rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| rlm_quiet+rlm_ratio | early | <1k bets | 27-22 | 55.1 | 18.4 | 66.1 | 0.1 |
| rlm_ratio+sharp_gap | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.0 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.4 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-32 | 45.8 | -1.6 | -14.3 | 0.22 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.3 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.1 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.6 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.8 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.2 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.9 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.9 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -18.8 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.8 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.5 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -51.0 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.5 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.7 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-15 | 57.1 | 18.3 | 85.7 | 1.0 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.1 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.4 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 5.1 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.1 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.1 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.0 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.7 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | -0.3 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 0.8 | 6.2 | 0.21 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -18.2 | -20.5 | 0.3 |
| consensus_gap+pin_value | early | pin $1-2k | 10-13 | 43.5 | -0.5 | -19.9 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -0.5 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 0.8 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 9-8 | 52.9 | -8.3 | -22.9 | 0.11 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -19.1 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.9 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.1 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -13.1 | 16.0 | -2.38 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -40.3 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.4 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 16-10 | 61.5 | 0.7 | -3.9 | -0.3 |
| money_moving+sharp_gap | early | pin $1-2k | 5-10 | 33.3 | -21.0 | -49.3 | 0.18 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.5 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 7-9 | 43.8 | -7.5 | -16.2 | 0.23 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.1 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.3 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.2 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 2.7 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.1 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -8.1 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-5 | 50.0 | -4.4 | -17.1 | -0.85 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.1 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 2-3 | 40.0 | -9.5 | -30.0 | 0.12 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.5 | -63.3 | 0.4 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.8 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.0 | -31.3 | 0.13 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 52.4 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.2 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -52.4 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -52.4 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -52.4 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.2 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.3 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 28-20 | 58.3 | 8.8 | 8.7 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.1 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.7 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.3 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.5 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 23-24 | 48.9 | 0.1 | -7.9 | 0.26 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.0 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.2 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 22-17 | 56.4 | 6.9 | 6.8 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.8 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.4 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 24.9 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 28.9 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.1 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.4 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.6 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.1 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 11.0 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.7 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.3 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.2 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.5 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.9 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.8 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 49.7 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.7 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | -0.3 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 201-308 | 39.5 | -2.1 | -10.9 |  |
| rlm_quiet | close | 3k+ bets | 100-128 | 43.9 | 2.2 | -2.9 |  |
| rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.4 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 119-148 | 44.6 | 0.0 | -3.4 |  |
| rlm_quiet | close | pin $2k+ | 105-142 | 42.5 | 5.2 | 7.7 |  |
| rlm_quiet | close | pin limit <$1k | 55-46 | 54.5 | 4.6 | 5.1 |  |
| pin_move | close | 1-3k bets | 415-392 | 51.4 | 2.4 | 0.7 |  |
| pin_move | close | 3k+ bets | 187-218 | 46.2 | -3.8 | -8.5 |  |
| pin_move | close | <1k bets | 89-85 | 51.1 | 1.3 | 6.8 |  |
| pin_move | close | pin $1-2k | 320-309 | 50.9 | 1.2 | 0.2 |  |
| pin_move | close | pin $2k+ | 278-286 | 49.3 | 0.5 | -0.6 |  |
| pin_move | close | pin limit <$1k | 93-103 | 47.4 | -2.5 | -9.3 |  |
| money_delta | close | 1-3k bets | 220-267 | 45.2 | 1.6 | -6.7 |  |
| money_delta | close | 3k+ bets | 118-132 | 47.2 | 3.4 | 1.9 |  |
| money_delta | close | <1k bets | 47-65 | 42.0 | -1.0 | 11.8 |  |
| money_delta | close | pin $1-2k | 139-147 | 48.6 | 3.1 | 3.9 |  |
| money_delta | close | pin $2k+ | 111-155 | 41.7 | 1.4 | -3.5 |  |
| money_delta | close | pin limit <$1k | 52-41 | 55.9 | 6.1 | 7.3 |  |
| pin_rlm | close | 1-3k bets | 106-136 | 43.8 | 2.8 | -3.9 |  |
| pin_rlm | close | 3k+ bets | 51-70 | 42.1 | 1.4 | -2.2 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 84-95 | 46.9 | 2.7 | 4.7 |  |
| pin_rlm | close | pin $2k+ | 67-111 | 37.6 | 2.5 | -3.7 |  |
| pin_rlm | close | pin limit <$1k | 28-28 | 50.0 | 0.3 | -3.7 |  |
| follow_move | close | 1-3k bets | 619-642 | 49.1 | -0.0 | -6.2 |  |
| follow_move | close | 3k+ bets | 276-291 | 48.7 | -1.4 | -7.2 |  |
| follow_move | close | <1k bets | 175-155 | 53.0 | 2.8 | 0.1 |  |
| follow_move | close | pin $1-2k | 354-347 | 50.5 | 0.8 | -2.9 |  |
| follow_move | close | pin $2k+ | 339-320 | 51.4 | 1.6 | 0.5 |  |
| follow_move | close | pin limit <$1k | 121-118 | 50.6 | 0.5 | -3.4 |  |
| rlm_ratio | close | 1-3k bets | 157-204 | 43.5 | 1.8 | -3.5 |  |
| rlm_ratio | close | 3k+ bets | 61-97 | 38.6 | -3.1 | -14.8 |  |
| rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 104-107 | 49.3 | 4.8 | 7.5 |  |
| rlm_ratio | close | pin $2k+ | 62-97 | 39.0 | 3.2 | -1.1 |  |
| rlm_ratio | close | pin limit <$1k | 42-36 | 53.8 | 4.1 | 3.6 |  |
| money_level | close | 1-3k bets | 829-623 | 57.1 | 1.8 | -3.7 |  |
| money_level | close | 3k+ bets | 352-324 | 52.1 | -2.9 | -9.5 |  |
| money_level | close | <1k bets | 216-148 | 59.3 | 3.3 | -3.7 |  |
| money_level | close | pin $1-2k | 417-388 | 51.8 | -1.5 | -8.7 |  |
| money_level | close | pin $2k+ | 422-340 | 55.4 | -2.2 | -7.7 |  |
| money_level | close | pin limit <$1k | 127-141 | 47.4 | -2.8 | -10.3 |  |
| sharp_gap | close | 1-3k bets | 661-719 | 47.9 | 0.0 | -7.1 |  |
| sharp_gap | close | 3k+ bets | 285-369 | 43.6 | -4.0 | -12.7 |  |
| sharp_gap | close | <1k bets | 175-167 | 51.2 | 2.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 365-399 | 47.8 | -0.2 | -3.6 |  |
| sharp_gap | close | pin $2k+ | 323-411 | 44.0 | -2.1 | -8.8 |  |
| sharp_gap | close | pin limit <$1k | 127-127 | 50.0 | 0.1 | -4.4 |  |
| money_moving | close | 1-3k bets | 669-716 | 48.3 | 0.3 | -6.4 |  |
| money_moving | close | 3k+ bets | 289-366 | 44.1 | -3.8 | -12.4 |  |
| money_moving | close | <1k bets | 175-165 | 51.5 | 3.0 | 3.3 |  |
| money_moving | close | pin $1-2k | 369-397 | 48.2 | 0.1 | -3.1 |  |
| money_moving | close | pin $2k+ | 328-407 | 44.6 | -1.6 | -7.9 |  |
| money_moving | close | pin limit <$1k | 131-128 | 50.6 | 0.7 | -3.3 |  |
| pin_value | close | 1-3k bets | 300-259 | 53.7 | 4.5 | 4.6 |  |
| pin_value | close | 3k+ bets | 108-141 | 43.4 | -6.2 | -16.9 |  |
| pin_value | close | <1k bets | 67-59 | 53.2 | 4.2 | 9.7 |  |
| pin_value | close | pin $1-2k | 224-218 | 50.7 | 1.4 | -1.3 |  |
| pin_value | close | pin $2k+ | 152-153 | 49.8 | 1.2 | 0.5 |  |
| pin_value | close | pin limit <$1k | 101-89 | 53.2 | 3.2 | 1.0 |  |
| consensus_gap | close | 1-3k bets | 241-185 | 56.6 | 3.3 | -1.6 |  |
| consensus_gap | close | 3k+ bets | 110-101 | 52.1 | -3.3 | -8.8 |  |
| consensus_gap | close | <1k bets | 66-51 | 56.4 | 2.9 | 4.5 |  |
| consensus_gap | close | pin $1-2k | 116-92 | 55.8 | 3.1 | 9.9 |  |
| consensus_gap | close | pin $2k+ | 153-110 | 58.2 | 0.5 | 1.3 |  |
| consensus_gap | close | pin limit <$1k | 28-29 | 49.1 | -0.1 | -6.5 |  |
| follow_move+pin_move | close | 1-3k bets | 297-295 | 50.2 | 1.2 | -1.8 |  |
| money_delta+money_moving | close | 1-3k bets | 164-219 | 42.8 | 0.7 | -9.4 |  |
| money_delta+sharp_gap | close | 1-3k bets | 164-217 | 43.0 | 0.9 | -8.9 |  |
| money_moving+sharp_gap | close | 1-3k bets | 653-705 | 48.1 | 0.2 | -6.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 166-83 | 66.7 | 6.4 | 4.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 201-308 | 39.5 | -2.1 | -10.9 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 102-127 | 44.5 | 1.6 | -1.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 70-57 | 55.1 | 3.5 | -3.7 |  |
| follow_move+money_level | close | 1-3k bets | 322-248 | 56.5 | 1.2 | -3.8 |  |
| money_level+money_moving | close | 1-3k bets | 431-363 | 54.3 | 1.8 | -3.2 |  |
| money_level+sharp_gap | close | 1-3k bets | 424-362 | 53.9 | 1.5 | -3.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 94-89 | 51.4 | 1.7 | -3.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 62-41 | 60.2 | 9.7 | 18.5 |  |
| consensus_gap+pin_value | close | 1-3k bets | 78-69 | 53.1 | 5.2 | 6.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 95-91 | 51.1 | 1.6 | -4.0 |  |
| follow_move+money_moving | close | 1-3k bets | 326-360 | 47.5 | 0.2 | -4.6 |  |
| follow_move+pin_value | close | 1-3k bets | 101-81 | 55.5 | 5.6 | 10.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 326-361 | 47.5 | 0.2 | -4.9 |  |
| money_level+pin_move | close | 1-3k bets | 204-168 | 54.8 | 1.9 | -0.8 |  |
| money_level+pin_value | close | 1-3k bets | 153-122 | 55.6 | 5.6 | 3.8 |  |
| money_moving+pin_move | close | 1-3k bets | 226-218 | 50.9 | 3.7 | 1.7 |  |
| money_moving+pin_value | close | 1-3k bets | 135-125 | 51.9 | 3.5 | 1.5 |  |
| pin_move+pin_value | close | 1-3k bets | 128-114 | 52.9 | 3.0 | 0.1 |  |
| pin_move+sharp_gap | close | 1-3k bets | 223-222 | 50.1 | 3.0 | 0.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 134-128 | 51.1 | 2.6 | -0.0 |  |
| follow_move+money_delta | close | 1-3k bets | 117-148 | 44.2 | 0.9 | -8.8 |  |
| money_delta+pin_move | close | 1-3k bets | 81-84 | 49.1 | 5.4 | -2.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 64-108 | 37.2 | -3.4 | -19.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 157-204 | 43.5 | 1.8 | -3.5 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 113-170 | 39.9 | -0.8 | -6.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 156-198 | 44.1 | 2.3 | -2.1 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 92-152 | 37.7 | -2.0 | -9.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 112-172 | 39.4 | -1.4 | -8.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 157-204 | 43.5 | 1.8 | -3.5 |  |
| money_delta+money_level | close | 1-3k bets | 53-44 | 54.6 | 7.5 | 7.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 11-28 | 28.2 | -9.5 | -41.0 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 15-19 | 44.1 | 6.0 | -9.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 80-114 | 41.2 | 0.3 | -12.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 12-16 | 42.9 | 3.1 | -6.5 |  |
| money_level+pin_rlm | close | 1-3k bets | 30-20 | 60.0 | 13.8 | 17.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 106-131 | 44.7 | 3.6 | -1.9 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 106-136 | 43.8 | 2.8 | -3.9 |  |
| money_level+rlm_ratio | close | 1-3k bets | 50-40 | 55.6 | 9.3 | 8.4 |  |
| consensus_gap+money_delta | close | 1-3k bets | 19-22 | 46.3 | 6.4 | 3.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 89-98 | 47.6 | 6.1 | 6.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 55-76 | 42.0 | 1.9 | -15.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 103-109 | 48.6 | 6.1 | 5.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 93-92 | 50.3 | 7.3 | 9.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 52-78 | 40.0 | 0.3 | -3.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 89-98 | 47.6 | 6.1 | 6.0 |  |
| money_delta+pin_value | close | 1-3k bets | 45-31 | 59.2 | 12.6 | 20.3 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 26-30 | 46.4 | -1.8 | 6.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 24-20 | 54.5 | 6.9 | 4.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 24-28 | 46.2 | 0.4 | -10.1 |  |
| money_level+money_moving | close | 3k+ bets | 165-191 | 46.3 | -6.1 | -15.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 160-191 | 45.6 | -6.6 | -15.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 283-363 | 43.8 | -3.9 | -12.4 |  |
| follow_move+money_delta | close | 3k+ bets | 47-71 | 39.8 | -2.8 | -11.9 |  |
| follow_move+money_level | close | 3k+ bets | 141-135 | 51.1 | -4.8 | -13.2 |  |
| follow_move+money_moving | close | 3k+ bets | 140-187 | 42.8 | -5.3 | -15.8 |  |
| follow_move+pin_move | close | 3k+ bets | 149-158 | 48.5 | -1.4 | -4.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 43-54 | 44.3 | 3.0 | 0.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 61-97 | 38.6 | -3.1 | -14.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 137-187 | 42.3 | -5.4 | -15.5 |  |
| money_delta+money_level | close | 3k+ bets | 25-34 | 42.4 | -3.8 | -15.7 |  |
| money_delta+money_moving | close | 3k+ bets | 90-105 | 46.2 | 3.3 | 2.6 |  |
| money_delta+pin_move | close | 3k+ bets | 34-50 | 40.5 | -4.8 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 29-35 | 45.3 | 4.6 | 12.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 31-45 | 40.8 | 0.2 | -4.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 90-105 | 46.2 | 3.3 | 2.6 |  |
| money_level+pin_move | close | 3k+ bets | 83-98 | 45.9 | -8.6 | -18.7 |  |
| money_level+pin_rlm | close | 3k+ bets | 9-14 | 39.1 | -5.9 | -24.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 12-22 | 35.3 | -10.3 | -32.0 |  |
| money_moving+pin_move | close | 3k+ bets | 94-132 | 41.6 | -6.7 | -14.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 50-68 | 42.4 | 1.7 | -1.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 59-96 | 38.1 | -3.6 | -16.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 47-58 | 44.8 | 2.3 | 2.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 40-53 | 43.0 | 0.3 | -4.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 92-133 | 40.9 | -7.1 | -14.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 43-54 | 44.3 | 3.0 | 0.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 51-70 | 42.1 | 1.4 | -2.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 61-97 | 38.6 | -3.1 | -14.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 74-59 | 55.6 | -5.2 | -10.6 |  |
| consensus_gap+money_moving | close | 3k+ bets | 47-57 | 45.2 | -7.0 | -13.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 45-58 | 43.7 | -7.9 | -15.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 100-128 | 43.9 | 2.2 | -2.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 56-68 | 45.2 | 3.0 | 2.8 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 33-44 | 42.9 | 2.8 | 0.4 |  |
| money_level+pin_value | close | 3k+ bets | 47-73 | 39.2 | -11.3 | -26.4 |  |
| money_moving+pin_value | close | 3k+ bets | 50-75 | 40.0 | -9.1 | -21.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 50-76 | 39.7 | -9.6 | -22.3 |  |
| consensus_gap+follow_move | close | 3k+ bets | 42-36 | 53.8 | -4.4 | -11.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 31-37 | 45.6 | -3.4 | -8.7 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 56-84 | 40.0 | -1.7 | -11.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 57-84 | 40.4 | -1.2 | -10.3 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 29-40 | 42.0 | 2.4 | 1.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 44-70 | 38.6 | -1.6 | -11.0 |  |
| pin_move+pin_value | close | 3k+ bets | 55-69 | 44.4 | -5.4 | -16.2 |  |
| follow_move+pin_value | close | 3k+ bets | 39-47 | 45.3 | -4.3 | -14.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 18-12 | 60.0 | 17.7 | 32.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 34-35 | 49.3 | -6.1 | -13.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-12 | 42.9 | -1.7 | -18.9 |  |
| money_delta+pin_value | close | 3k+ bets | 27-32 | 45.8 | -2.3 | -7.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-17 | 41.4 | -7.2 | -21.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 7-9 | 43.8 | -0.2 | -17.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 7-7 | 50.0 | 7.1 | -5.3 |  |
| pin_rlm+pin_value | close | 3k+ bets | 14-12 | 53.8 | 6.1 | 2.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 11-12 | 47.8 | 0.6 | -8.9 |  |
| consensus_gap+money_level | close | <1k bets | 49-20 | 71.0 | 8.8 | 3.6 |  |
| consensus_gap+money_moving | close | <1k bets | 27-22 | 55.1 | 1.8 | 8.5 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | -0.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-23 | 54.0 | 1.2 | 7.1 |  |
| follow_move+pin_move | close | <1k bets | 65-61 | 51.6 | 1.7 | 11.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.4 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 113-82 | 57.9 | 4.5 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 34-32 | 51.5 | 1.6 | -3.0 |  |
| money_level+sharp_gap | close | <1k bets | 115-84 | 57.8 | 4.2 | -3.0 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.1 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 170-163 | 51.1 | 2.8 | 3.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-22 | 53.2 | 8.4 | 44.8 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.3 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 89-69 | 56.3 | 8.1 | 14.8 |  |
| follow_move+sharp_gap | close | <1k bets | 87-69 | 55.8 | 7.4 | 13.9 |  |
| money_level+pin_move | close | <1k bets | 47-42 | 52.8 | -0.4 | -4.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-32 | 52.9 | 11.3 | 33.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-31 | 53.0 | 11.4 | 34.5 |  |
| follow_move+money_delta | close | <1k bets | 25-36 | 41.0 | -2.8 | 2.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.4 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 14.0 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 35-52 | 40.2 | -0.8 | 17.4 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.5 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.5 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.6 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-24 | 41.5 | 0.8 | 15.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-26 | 40.9 | -0.6 | 11.7 |  |
| money_delta+sharp_gap | close | <1k bets | 35-52 | 40.2 | -0.8 | 17.4 |  |
| money_moving+pin_move | close | <1k bets | 45-45 | 50.0 | 2.2 | 16.9 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.2 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.4 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 4.7 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 45-45 | 50.0 | 2.2 | 16.9 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 12.8 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 13.7 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.4 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 1.9 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.2 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.4 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-29 | 51.7 | 10.8 | 35.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 20-6 | 76.9 | 16.8 | 19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -3.4 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 91-49 | 65.0 | 7.8 | 5.2 |  |
| money_delta+money_level | close | <1k bets | 6-11 | 35.3 | -9.9 | -28.8 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.2 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.5 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.1 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.5 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.3 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 53.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 102-113 | 47.4 | 3.4 | 5.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 102-113 | 47.4 | 3.4 | 5.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 360-390 | 48.0 | -0.0 | -3.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 44-25 | 63.8 | 9.5 | 10.5 |  |
| consensus_gap+money_level | close | pin $1-2k | 74-51 | 59.2 | 2.4 | -2.3 |  |
| consensus_gap+money_moving | close | pin $1-2k | 44-44 | 50.0 | 1.1 | 15.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 43-33 | 56.6 | 4.9 | 9.1 |  |
| consensus_gap+pin_value | close | pin $1-2k | 55-56 | 49.5 | 1.0 | 4.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 44-44 | 50.0 | 1.1 | 15.8 |  |
| follow_move+money_level | close | pin $1-2k | 178-147 | 54.8 | 1.2 | -3.2 |  |
| follow_move+money_moving | close | pin $1-2k | 201-197 | 50.5 | 2.4 | 1.5 |  |
| follow_move+pin_move | close | pin $1-2k | 231-237 | 49.4 | -0.2 | -1.8 |  |
| follow_move+pin_value | close | pin $1-2k | 80-74 | 51.9 | 2.0 | -1.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 202-199 | 50.4 | 2.3 | 1.2 |  |
| money_level+money_moving | close | pin $1-2k | 211-216 | 49.4 | -1.6 | -9.1 |  |
| money_level+pin_move | close | pin $1-2k | 149-144 | 50.9 | -1.4 | -7.2 |  |
| money_level+pin_value | close | pin $1-2k | 116-106 | 52.3 | 2.3 | -2.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 208-217 | 48.9 | -1.9 | -9.6 |  |
| money_moving+pin_move | close | pin $1-2k | 170-170 | 50.0 | 1.6 | 2.3 |  |
| money_moving+pin_value | close | pin $1-2k | 99-95 | 51.0 | 2.2 | 3.0 |  |
| pin_move+pin_value | close | pin $1-2k | 97-98 | 49.7 | -0.3 | -5.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 170-176 | 49.1 | 1.0 | 0.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 98-94 | 51.0 | 2.2 | 3.1 |  |
| follow_move+money_delta | close | pin $1-2k | 77-88 | 46.7 | 1.4 | -3.7 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 119-148 | 44.6 | 0.0 | -3.4 |  |
| money_delta+pin_move | close | pin $1-2k | 63-62 | 50.4 | 4.6 | 4.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 43-61 | 41.3 | -1.9 | -10.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 83-97 | 46.1 | 0.5 | 3.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 75-78 | 49.0 | 4.2 | 10.7 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 104-107 | 49.3 | 4.8 | 7.5 |  |
| pin_move+pin_rlm | close | pin $1-2k | 84-83 | 50.3 | 5.0 | 12.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 78-74 | 51.3 | 5.6 | 15.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 47-59 | 44.3 | 0.6 | 8.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 75-78 | 49.0 | 4.2 | 10.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 84-95 | 46.9 | 2.7 | 4.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 62-76 | 44.9 | 1.6 | 5.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 77-87 | 47.0 | 2.8 | 6.3 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 104-107 | 49.3 | 4.8 | 7.5 |  |
| money_delta+money_level | close | pin $1-2k | 32-30 | 51.6 | 4.3 | -0.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 46-52 | 46.9 | 3.8 | 0.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 53-62 | 46.1 | 2.6 | -1.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 19-18 | 51.4 | 5.4 | 0.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 29-24 | 54.7 | 8.3 | 6.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 83-90 | 48.0 | 3.5 | 7.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 103-103 | 50.0 | 5.4 | 9.2 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 78-87 | 47.3 | 3.2 | 6.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-9 | 47.1 | 5.0 | -7.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-30 | 42.3 | -6.7 | -18.3 |  |
| money_delta+pin_value | close | pin $1-2k | 37-27 | 57.8 | 10.0 | 24.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 15-7 | 68.2 | 26.0 | 109.8 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.4 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 22-18 | 55.0 | 7.0 | 7.4 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 21-17 | 55.3 | 6.9 | 5.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-5 | 61.5 | 17.6 | 27.2 |  |
| follow_move+pin_move | close | pin $2k+ | 218-208 | 51.2 | 2.2 | 2.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 105-63 | 62.5 | -2.0 | -4.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 105-142 | 42.5 | 5.2 | 7.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 77-95 | 44.8 | 6.5 | 10.3 |  |
| money_level+money_moving | close | pin $2k+ | 214-218 | 49.5 | -3.3 | -9.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 210-220 | 48.8 | -3.8 | -10.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 321-404 | 44.3 | -1.8 | -8.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 49-44 | 52.7 | 5.2 | 7.5 |  |
| follow_move+money_level | close | pin $2k+ | 174-130 | 57.2 | -1.7 | -6.6 |  |
| follow_move+money_moving | close | pin $2k+ | 152-187 | 44.8 | -1.0 | -5.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 146-185 | 44.1 | -1.5 | -6.3 |  |
| money_level+pin_move | close | pin $2k+ | 134-108 | 55.4 | -0.9 | -3.9 |  |
| money_moving+pin_move | close | pin $2k+ | 139-165 | 45.7 | -0.1 | -3.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 137-165 | 45.4 | -0.4 | -3.1 |  |
| money_delta+money_level | close | pin $2k+ | 27-28 | 49.1 | 4.2 | 0.1 |  |
| money_delta+money_moving | close | pin $2k+ | 85-132 | 39.2 | 0.7 | -5.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 85-131 | 39.4 | 0.8 | -4.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 53-64 | 45.3 | -6.8 | -13.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 52-65 | 44.4 | -7.3 | -13.4 |  |
| money_level+pin_value | close | pin $2k+ | 60-66 | 47.6 | -3.0 | -11.4 |  |
| money_moving+pin_value | close | pin $2k+ | 67-83 | 44.7 | -3.0 | -11.5 |  |
| pin_value+sharp_gap | close | pin $2k+ | 67-86 | 43.8 | -4.2 | -13.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-17 | 34.6 | -4.3 | -27.4 |  |
| money_level+pin_rlm | close | pin $2k+ | 18-16 | 52.9 | 8.4 | 2.3 |  |
| money_moving+pin_rlm | close | pin $2k+ | 67-109 | 38.1 | 3.0 | -2.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 67-111 | 37.6 | 2.5 | -3.7 |  |
| follow_move+money_delta | close | pin $2k+ | 47-74 | 38.8 | -0.2 | -7.8 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 62-97 | 39.0 | 3.2 | -1.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 30-54 | 35.7 | 0.2 | -7.0 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 62-96 | 39.2 | 3.6 | -0.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 62-97 | 39.0 | 3.2 | -1.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 19-22 | 46.3 | 2.8 | -8.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 51-31 | 62.2 | 1.3 | 0.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 49-36 | 57.6 | 2.6 | 6.1 |  |
| follow_move+pin_value | close | pin $2k+ | 43-35 | 55.1 | 5.9 | 16.1 |  |
| pin_move+pin_value | close | pin $2k+ | 67-66 | 50.4 | 0.8 | -5.5 |  |
| follow_move+pin_rlm | close | pin $2k+ | 55-74 | 42.6 | 7.6 | 10.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 55-74 | 42.6 | 7.6 | 10.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-13 | 48.0 | 1.5 | 29.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 52-83 | 38.5 | 3.7 | 1.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 51-82 | 38.3 | 3.3 | 1.5 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 29-54 | 34.9 | -1.0 | -8.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 39-70 | 35.8 | 3.1 | 2.1 |  |
| money_delta+pin_move | close | pin $2k+ | 45-71 | 38.8 | -2.0 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 33-63 | 34.4 | -0.5 | -8.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 60-78 | 43.5 | 6.9 | 9.4 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 53-65 | 44.9 | 7.9 | 11.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 38-59 | 39.2 | 6.3 | 11.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 12-17 | 41.4 | 1.5 | -5.1 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-10 | 37.5 | -3.0 | -20.4 |  |
| money_delta+pin_value | close | pin $2k+ | 27-33 | 45.0 | -0.3 | -2.9 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-7 | 46.2 | 8.6 | 0.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 9-9 | 50.0 | 5.7 | -5.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-17 | 43.3 | 0.1 | -18.1 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 13-9 | 59.1 | 10.0 | 12.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 13-18 | 41.9 | -7.9 | -21.1 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 15-23 | 39.5 | -9.4 | -24.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 22-23 | 48.9 | -0.6 | -7.2 |  |
| follow_move+money_level | close | pin limit <$1k | 59-66 | 47.2 | -3.1 | -10.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 74-74 | 50.0 | 0.0 | -4.1 |  |
| follow_move+pin_value | close | pin limit <$1k | 40-33 | 54.8 | 4.5 | 4.2 |  |
| money_level+money_moving | close | pin limit <$1k | 64-71 | 47.4 | -2.7 | -9.9 |  |
| money_level+pin_value | close | pin limit <$1k | 58-56 | 50.9 | 0.7 | -3.8 |  |
| money_moving+pin_value | close | pin limit <$1k | 51-48 | 51.5 | 1.6 | -2.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 62-72 | 46.3 | -3.7 | -11.4 |  |
| money_level+pin_move | close | pin limit <$1k | 51-59 | 46.4 | -3.8 | -11.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 126-124 | 50.4 | 0.5 | -3.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 46-47 | 49.5 | -0.7 | -5.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 55-46 | 54.5 | 4.6 | 5.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 56-63 | 47.1 | -2.9 | -9.9 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-4 | 63.6 | 15.5 | 22.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 13-15 | 46.4 | -2.7 | -11.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 3-3 | 50.0 | 3.4 | -2.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 5-3 | 62.5 | 15.0 | 21.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 4-3 | 57.1 | 10.0 | 11.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 15-24 | 38.5 | -10.4 | -26.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 24-24 | 50.0 | 0.4 | -3.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 20-23 | 46.5 | -3.1 | -10.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 42-36 | 53.8 | 4.1 | 3.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 73-73 | 50.0 | 0.0 | -4.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 39-35 | 52.7 | 2.9 | 1.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 16-22 | 42.1 | -7.4 | -18.9 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 13-16 | 44.8 | -4.5 | -13.4 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 18-9 | 66.7 | 17.4 | 28.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 20-20 | 50.0 | 0.5 | -3.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 39-35 | 52.7 | 2.9 | 1.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 28-28 | 50.0 | 0.3 | -3.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 34-25 | 57.6 | 7.9 | 11.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 41-35 | 53.9 | 4.2 | 3.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 28-28 | 50.0 | 0.3 | -3.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 23-25 | 47.9 | -1.7 | -7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 20-25 | 44.4 | -5.1 | -14.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 53-62 | 46.1 | -3.9 | -11.7 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 11-13 | 45.8 | -3.4 | -11.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 20-23 | 46.5 | -3.1 | -10.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 28-28 | 50.0 | 0.3 | -3.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 30-22 | 57.7 | 8.0 | 11.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 34-25 | 57.6 | 7.9 | 11.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 42-36 | 53.8 | 4.1 | 3.6 |  |
| money_delta+pin_value | close | pin limit <$1k | 19-7 | 73.1 | 23.0 | 39.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 14-8 | 63.6 | 13.6 | 22.0 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 10-8 | 55.6 | 5.5 | 6.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 50-50 | 50.0 | 0.0 | -4.9 |  |
| money_level+sharp_gap | close | pin limit <$1k | 60-70 | 46.2 | -3.9 | -12.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 8-8 | 50.0 | -0.1 | -4.0 |  |
| money_delta+money_level | close | pin limit <$1k | 3-14 | 17.6 | -32.4 | -65.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-8 | 42.9 | -7.2 | -17.9 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-12 | 40.0 | -10.0 | -23.2 |  |
| rlm_quiet | early | <1k bets | 37-48 | 43.5 | 5.4 | 21.7 | 0.59 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.7 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | -0.1 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-24 | 40.0 | -10.8 | -21.0 | 0.17 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.6 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-16 | 38.5 | -11.5 | -26.2 | 0.39 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 8.1 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 678-611 | 52.6 | 2.7 | -0.0 | 0.08 |
| follow_move | early | pin $1-2k | 22-23 | 48.9 | 3.1 | 1.1 | -0.51 |
| follow_move | early | pin limit <$1k | 25-26 | 49.0 | -0.4 | -4.2 | -0.19 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.7 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.3 | 51.0 | 0.68 |
| money_level | early | <1k bets | 112-81 | 58.0 | -0.4 | -8.4 | -0.3 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.8 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 11.3 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 91-80 | 53.2 | 3.5 | 11.2 | 0.16 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.7 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.2 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 73-55 | 57.0 | 7.8 | 23.2 | 0.38 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 35.7 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-35 | 47.8 | -2.1 | -9.8 | 0.1 |
| pin_value | early | pin $1-2k | 9-15 | 37.5 | -12.0 | -29.8 | 0.32 |
| pin_value | early | pin limit <$1k | 24-21 | 53.3 | 3.3 | 1.0 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -50.1 | -100.0 | -3.0 |
| consensus_gap | early | <1k bets | 351-321 | 52.2 | -0.1 | -5.2 | 0.46 |
| consensus_gap | early | pin $1-2k | 17-12 | 58.6 | 4.3 | 6.9 | 0.17 |
| consensus_gap | early | pin limit <$1k | 11-9 | 55.0 | 4.9 | 4.1 | 0.03 |
| follow_move+money_level | early | <1k bets | 46-23 | 66.7 | 7.4 | -0.8 | 0.12 |
| follow_move+sharp_gap | early | <1k bets | 41-32 | 56.2 | 7.8 | 29.7 | 0.48 |
| money_level+sharp_gap | early | <1k bets | 63-44 | 58.9 | 2.9 | -3.6 | -0.14 |
| follow_move+money_moving | early | <1k bets | 34-26 | 56.7 | 8.0 | 38.4 | 0.56 |
| money_level+money_moving | early | <1k bets | 38-21 | 64.4 | 8.4 | 6.0 | 0.24 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | -0.5 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 37-48 | 43.5 | 5.4 | 21.7 | 0.59 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.7 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.8 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 14-17 | 45.2 | 6.4 | 64.4 | 0.49 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.7 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 58-36 | 61.7 | 6.0 | 15.0 | 1.09 |
| money_moving+rlm_quiet | early | <1k bets | 15-16 | 48.4 | 7.7 | 70.3 | 0.71 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 17.2 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 48-35 | 57.8 | 10.5 | 39.5 | 0.55 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 11.6 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.1 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.3 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.8 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.3 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.7 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 8.1 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.3 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 8.1 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.3 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-9 | 60.9 | 12.5 | 14.2 | -0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -12.7 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.4 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.8 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 12.7 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.3 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.1 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.7 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 37.2 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.3 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | -0.1 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -29.4 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -29.4 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -50.1 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.2 | -63.3 | 0.4 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.7 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -46.5 | 0.23 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -70.6 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.5 | -43.4 | -0.4 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -57.2 | 0.38 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 5-3 | 62.5 | 14.7 | 15.5 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -29.4 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.9 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.6 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -70.6 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.9 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.1 | -31.3 | 0.13 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 17.7 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 14.7 | 27.3 | -1.95 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 1-1 | 50.0 | 0.0 | 7.0 | -1.15 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -70.6 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.0 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 2-1 | 66.7 | 3.9 | 16.7 | 0.3 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.4 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.6 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.7 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 11.4 | 13.6 | -0.1 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.5 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | -0.1 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.6 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -25.8 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.7 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.6 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.1 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.2 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.6 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.3 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.4 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.3 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 20.1 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.0 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.3 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 0.0 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 35.3 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -43.1 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | -0.1 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -29.4 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 0.0 |
