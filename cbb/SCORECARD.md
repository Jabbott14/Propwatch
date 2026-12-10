# CBB scorecard

Generated 2026-12-10 03:44 UTC. 1571 graded games (14 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 872 on or after it (forward).**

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
sample ran **47.6% favourites** (n=1568) and **50.0% overs** (n=1571) and **71.7% moneyline favourites** (n=1408).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=872 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 37-49 | 43.0 | 38.2 | 4.8 | +17.43 | 20.3 | 0.6 | 44.2 | DROP: below break-even |
| pin_move | both | 16-27 | 37.2 | 51.2 | -13.9 | -11.41 | -26.5 | 0.38 | 46.5 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 36.2 | 8.2 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 776-708 | 52.3 | 49.8 | 2.5 | -13.99 | -0.9 | 0.09 | 39.2 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 39.5 | 3.8 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 114-81 | 58.5 | 58.4 | 0.1 | -14.46 | -7.4 | -0.31 | 35.9 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 92-80 | 53.5 | 49.7 | 3.8 | +20.03 | 11.6 | 0.15 | 42.4 | no edge shown yet |
| money_moving | both | 74-55 | 57.4 | 49.2 | 8.1 | +30.62 | 23.7 | 0.37 | 45.7 | no edge shown yet |
| pin_value | both | 33-36 | 47.8 | 49.9 | -2.1 | -6.71 | -9.7 | 0.11 | 39.1 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 402-362 | 52.6 | 52.5 | 0.1 | -37.21 | -4.9 | 0.43 | 46.2 | no edge shown yet |
| follow_move+money_level | both | 46-23 | 66.7 | 59.3 | 7.4 | -0.59 | -0.8 | 0.12 | 39.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 41-32 | 56.2 | 48.3 | 7.8 | +21.65 | 29.7 | 0.48 | 43.8 | no edge shown yet |
| money_level+sharp_gap | both | 64-44 | 59.3 | 56.0 | 3.3 | -2.97 | -2.8 | -0.15 | 38.0 | no edge shown yet |
| follow_move+money_moving | both | 34-26 | 56.7 | 48.6 | 8.0 | +23.02 | 38.4 | 0.56 | 43.3 | no edge shown yet |
| money_level+money_moving | both | 39-21 | 65.0 | 56.0 | 9.0 | +4.42 | 7.4 | 0.22 | 41.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 37-22 | 62.7 | 63.2 | -0.5 | -2.88 | -4.9 | -0.39 | 32.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 37-49 | 43.0 | 38.2 | 4.8 | +17.43 | 20.3 | 0.6 | 44.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 39.5 | 3.8 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 37.3 | 8.9 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 14-17 | 45.2 | 38.6 | 6.5 | +19.97 | 64.4 | 0.49 | 45.2 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 39.5 | 3.8 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 61-37 | 62.2 | 56.2 | 6.1 | +13.18 | 13.4 | 1.03 | 56.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 15-16 | 48.4 | 40.6 | 7.8 | +21.8 | 70.3 | 0.71 | 45.2 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 37.8 | 17.2 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 49-35 | 58.3 | 47.4 | 10.9 | +33.63 | 40.0 | 0.53 | 47.6 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.5 | 11.7 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 24-21 | 53.3 | 55.5 | -2.1 | +1.85 | 4.1 | -0.09 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 4-7 | 36.4 | 44.5 | -8.2 | -3.01 | -27.4 | 1.05 | 72.7 | keep collecting (11/30) |
| follow_move+pin_move | both | 7-13 | 35.0 | 47.8 | -12.8 | -4.92 | -24.6 | 0.5 | 45.0 | keep collecting (20/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 37.6 | 22.4 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.6 | -14.6 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.2 | 8.2 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 37.6 | 22.4 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.2 | 8.2 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 8-7 | 53.3 | 50.0 | 3.3 | +0.32 | 2.1 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 4-3 | 57.1 | 55.9 | 1.2 | +0.36 | 5.2 | -0.3 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 14-9 | 60.9 | 48.4 | 12.4 | +3.27 | 14.2 | -0.07 | 34.8 | keep collecting (23/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.3 | -13.0 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.1 | 4.0 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-13 | 35.0 | 50.5 | -15.5 | -6.63 | -33.1 | 0.36 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.2 | 18.2 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.0 | -20.7 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.6 | 60.4 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 39.9 | -39.9 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 29.5 | 37.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 39.8 | 35.2 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.6 | -39.6 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 29.5 | -29.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 21-36 | 36.8 | 32.4 | 4.4 | +15.75 | 27.6 | 0.6 | 40.4 | DROP: below break-even |
| rlm_quiet | total | 16-13 | 55.2 | 49.7 | 5.5 | +1.68 | 5.8 | 0.59 | 51.7 | keep collecting (29/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.8 | -23.5 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 49.0 | -24.0 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-12 | 45.5 | 50.0 | -4.5 | -2.82 | -12.8 | 0.32 | 50.0 | keep collecting (22/30) |
| money_delta | moneyline | 2-4 | 33.3 | 29.5 | 3.8 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 49.7 | 17.0 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 294-247 | 54.3 | 49.1 | 5.3 | +2.71 | 0.5 | -0.04 | 39.9 | no edge shown yet |
| follow_move | spread | 207-201 | 50.7 | 50.5 | 0.3 | -7.99 | -2.0 | 0.04 | 32.8 | no edge shown yet |
| follow_move | total | 275-260 | 51.4 | 50.0 | 1.4 | -8.71 | -1.6 | 0.26 | 43.4 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 33.1 | 1.7 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 49.7 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 69-42 | 62.2 | 64.6 | -2.4 | -16.33 | -14.7 | -0.37 | 36.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-38 | 53.7 | 50.3 | 3.4 | +1.92 | 2.3 | -0.28 | 35.4 | no edge shown yet |
| sharp_gap | moneyline | 49-48 | 50.5 | 49.4 | 1.1 | +12.93 | 13.3 | -0.09 | 42.3 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 53.0 | -53.0 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 43-30 | 58.9 | 50.0 | 8.9 | +9.1 | 12.5 | 0.4 | 41.1 | no edge shown yet |
| money_moving | moneyline | 37-32 | 53.6 | 48.5 | 5.1 | +19.86 | 28.8 | 0.47 | 50.7 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 53.0 | -53.0 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 37-21 | 63.8 | 50.0 | 13.8 | +12.76 | 22.0 | 0.17 | 37.9 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.8 | -56.8 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-18 | 45.5 | 49.0 | -3.6 | -5.01 | -15.2 | 0.24 | 36.4 | no edge shown yet |
| pin_value | total | 18-15 | 54.5 | 50.1 | 4.4 | +1.3 | 3.9 | -0.27 | 36.4 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 190-185 | 50.7 | 55.4 | -4.7 | -47.43 | -12.6 | 0.43 | 47.2 | no edge shown yet |
| consensus_gap | spread | 92-62 | 59.7 | 49.1 | 10.6 | +17.11 | 11.1 | 0.27 | 39.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap | total | 120-115 | 51.1 | 50.0 | 1.1 | -6.9 | -2.9 | 0.54 | 48.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 66.2 | -1.6 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-36 | 36.8 | 32.4 | 4.4 | +15.75 | 27.6 | 0.6 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-15 | 34.8 | 33.1 | 1.7 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 20-18 | 52.6 | 46.8 | 5.9 | +16.47 | 43.3 | 0.13 | 34.2 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-11 | 38.9 | 31.8 | 7.1 | +19.56 | 108.7 | 0.04 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 7-12 | 36.8 | 31.7 | 5.2 | +18.56 | 97.7 | 0.32 | 42.1 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 8-15 | 34.8 | 33.1 | 1.7 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 38-20 | 65.5 | 60.6 | 4.9 | +9.46 | 16.3 | 0.8 | 48.3 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 10-6 | 62.5 | 55.1 | 7.4 | +7.95 | 49.7 | 1.19 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 18-14 | 56.2 | 57.7 | -1.4 | +3.48 | 10.9 | -0.16 | 40.6 | no edge shown yet |
| money_level+money_moving | moneyline | 20-11 | 64.5 | 61.2 | 3.3 | -2.81 | -9.1 | 0.45 | 45.2 | no edge shown yet |
| money_level+sharp_gap | moneyline | 36-25 | 59.0 | 60.4 | -1.4 | -9.35 | -15.3 | -0.39 | 36.1 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 23-22 | 51.1 | 45.0 | 6.1 | +22.95 | 51.0 | 0.7 | 55.6 | no edge shown yet |
| follow_move+money_level | moneyline | 28-11 | 71.8 | 66.3 | 5.5 | -4.99 | -12.8 | -0.14 | 30.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 19-15 | 55.9 | 47.6 | 8.3 | +20.3 | 59.7 | 0.49 | 41.2 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 35.7 | 4.3 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 32.5 | 17.5 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 70.5 | -70.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 70.5 | -70.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 70.5 | -70.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 37.7 | -17.7 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.2 | -43.2 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 29.5 | 3.8 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 29.5 | 3.8 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 29.5 | 37.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 29.5 | 37.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 29.5 | 37.1 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 39.8 | 35.2 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 39.8 | -14.8 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 29.5 | -29.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 70.5 | -70.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 1-1 | 50.0 | 70.5 | -20.5 | -0.33 | -16.6 | 0.45 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 29.5 | 70.5 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.5 | -29.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.5 | -29.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 29.5 | -29.5 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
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
| pin_move+pin_value | spread | 1-5 | 16.7 | 48.0 | -31.3 | -4.17 | -69.5 | 0.5 | 33.3 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 48.2 | 21.8 | +2.91 | 29.1 | 0.1 | 30.0 | keep collecting (10/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.4 | -29.4 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.4 | -9.4 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 47.0 | 53.0 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.1 | 10.6 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 21-13 | 61.8 | 49.9 | 11.8 | +6.18 | 18.2 | 0.74 | 52.9 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.2 | 10.7 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 15-10 | 60.0 | 49.8 | 10.2 | +3.72 | 14.9 | 0.48 | 44.0 | keep collecting (25/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.2 | 17.6 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 16-13 | 55.2 | 49.7 | 5.5 | +1.68 | 5.8 | 0.59 | 51.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 49.7 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.7 | 12.8 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-5 | 58.3 | 49.7 | 8.7 | +1.41 | 11.7 | 0.75 | 50.0 | keep collecting (12/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 49.7 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-4 | 63.6 | 49.7 | 14.0 | +2.45 | 22.3 | 0.27 | 36.4 | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 26-11 | 70.3 | 50.0 | 20.3 | +12.68 | 34.3 | 0.19 | 35.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 49.9 | -4.5 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 49.9 | 10.1 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.3 | 4.3 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 6-7 | 46.2 | 50.1 | -3.9 | -1.62 | -12.5 | 0.08 | 30.8 | keep collecting (13/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.7 | 17.0 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.7 | 17.0 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.7 | 10.3 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-5 | 58.3 | 50.2 | 8.2 | +1.37 | 11.4 | -0.58 | 33.3 | keep collecting (12/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 50.3 | -25.3 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.2 | 16.4 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.1 | -3.9 | -1.46 | -11.2 | 0.15 | 46.2 | keep collecting (13/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.9 | 21.6 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.8 | 50.2 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.2 | -0.2 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 50.3 | -50.3 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 349-499 | 41.2 | 41.6 | -0.4 | -64.43 | -7.6 |  |  | DROP: below break-even |
| pin_move | both | 672-676 | 49.9 | 49.4 | 0.5 | -19.31 | -1.4 |  |  | DROP: below break-even |
| money_delta | both | 371-451 | 45.1 | 43.5 | 1.6 | -21.33 | -2.6 |  |  | DROP: below break-even |
| pin_rlm | both | 173-228 | 43.1 | 41.0 | 2.1 | -6.03 | -1.5 |  |  | DROP: below break-even |
| follow_move | both | 1041-1065 | 49.4 | 49.5 | -0.1 | -122.43 | -5.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 253-334 | 43.1 | 41.7 | 1.4 | -20.65 | -3.5 |  |  | DROP: below break-even |
| money_level | both | 1356-1068 | 55.9 | 55.4 | 0.6 | -132.29 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1087-1222 | 47.1 | 47.9 | -0.8 | -177.08 | -7.7 |  |  | DROP: below break-even |
| money_moving | both | 1099-1214 | 47.5 | 48.1 | -0.5 | -162.9 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 461-443 | 51.0 | 49.3 | 1.7 | -0.27 | -0.0 |  |  | no edge shown yet |
| consensus_gap | both | 407-328 | 55.4 | 54.1 | 1.3 | -21.63 | -2.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 499-506 | 49.7 | 49.3 | 0.3 | -16.02 | -1.6 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 278-364 | 43.3 | 42.2 | 1.1 | -20.49 | -3.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 278-362 | 43.4 | 42.2 | 1.3 | -18.49 | -2.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1072-1198 | 47.2 | 47.9 | -0.7 | -162.23 | -7.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 284-158 | 64.3 | 60.9 | 3.3 | -1.9 | -0.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 349-499 | 41.2 | 41.6 | -0.4 | -64.43 | -7.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 179-215 | 45.4 | 42.8 | 2.6 | +12.77 | 3.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 130-94 | 58.0 | 55.2 | 2.9 | -5.19 | -2.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 536-422 | 55.9 | 55.8 | 0.2 | -51.84 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 690-622 | 52.6 | 52.7 | -0.1 | -85.34 | -6.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 680-623 | 52.2 | 52.6 | -0.4 | -91.44 | -7.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 160-162 | 49.7 | 51.3 | -1.6 | -19.1 | -5.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 100-78 | 56.2 | 53.2 | 2.9 | +9.54 | 5.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 121-117 | 50.8 | 48.4 | 2.4 | +9.39 | 3.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 159-166 | 48.9 | 50.9 | -2.0 | -21.98 | -6.8 |  |  | no edge shown yet |
| follow_move+money_moving | both | 542-606 | 47.2 | 47.7 | -0.5 | -66.4 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 160-134 | 54.4 | 49.9 | 4.5 | +18.42 | 6.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 537-607 | 46.9 | 47.6 | -0.6 | -68.22 | -6.0 |  |  | DROP: below break-even |
| money_level+pin_move | both | 322-298 | 51.9 | 53.5 | -1.6 | -39.11 | -6.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 224-216 | 50.9 | 50.4 | 0.6 | -21.04 | -4.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 354-384 | 48.0 | 47.7 | 0.3 | -15.25 | -2.1 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 206-213 | 49.2 | 48.8 | 0.3 | -10.9 | -2.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 201-197 | 50.5 | 50.0 | 0.5 | -18.52 | -4.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 349-389 | 47.3 | 47.5 | -0.2 | -22.67 | -3.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 204-217 | 48.5 | 48.9 | -0.5 | -16.71 | -4.0 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 180-248 | 42.1 | 43.1 | -1.1 | -42.9 | -10.0 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 119-149 | 44.4 | 44.2 | 0.2 | -13.16 | -4.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 109-173 | 38.7 | 40.5 | -1.8 | -34.33 | -12.2 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 253-334 | 43.1 | 41.7 | 1.4 | -20.65 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 201-280 | 41.8 | 41.0 | 0.8 | -16.57 | -3.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 250-327 | 43.3 | 41.7 | 1.6 | -17.23 | -3.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 164-245 | 40.1 | 40.0 | 0.1 | -16.41 | -4.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 200-281 | 41.6 | 41.1 | 0.5 | -18.38 | -3.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 253-334 | 43.1 | 41.7 | 1.4 | -20.65 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 80-86 | 48.2 | 46.7 | 1.5 | -8.09 | -4.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-41 | 33.9 | 40.0 | -6.1 | -20.13 | -32.5 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 22-25 | 46.8 | 39.7 | 7.2 | -2.91 | -6.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 124-179 | 40.9 | 40.9 | 0.0 | -26.1 | -8.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-25 | 40.5 | 41.2 | -0.8 | -7.18 | -17.1 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 40-41 | 49.4 | 46.0 | 3.4 | -3.13 | -3.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 172-221 | 43.8 | 41.1 | 2.6 | +0.01 | 0.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 173-228 | 43.1 | 41.0 | 2.1 | -6.03 | -1.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 67-70 | 48.9 | 45.9 | 3.0 | -6.46 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 40-36 | 52.6 | 40.6 | 12.1 | +22.71 | 29.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 145-173 | 45.6 | 41.5 | 4.1 | +16.75 | 5.3 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 88-127 | 40.9 | 40.4 | 0.5 | -16.71 | -7.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 166-184 | 47.4 | 42.6 | 4.8 | +24.52 | 7.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 146-161 | 47.6 | 42.9 | 4.7 | +22.55 | 7.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 94-130 | 42.0 | 39.6 | 2.3 | +11.09 | 5.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 145-173 | 45.6 | 41.5 | 4.1 | +16.75 | 5.3 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 81-61 | 57.0 | 47.3 | 9.7 | +28.47 | 20.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 47-50 | 48.5 | 48.6 | -0.1 | +2.78 | 2.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 38-31 | 55.1 | 48.0 | 7.1 | +3.64 | 5.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 40-40 | 50.0 | 47.1 | 2.9 | -3.58 | -4.5 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 105-255 | 29.2 | 30.0 | -0.8 | -46.52 | -12.9 |  |  | DROP: below break-even |
| rlm_quiet | spread | 74-69 | 51.7 | 51.3 | 0.4 | -0.08 | -0.1 |  |  | no edge shown yet |
| rlm_quiet | total | 170-175 | 49.3 | 49.7 | -0.4 | -17.84 | -5.2 |  |  | no edge shown yet |
| pin_move | moneyline | 175-178 | 49.6 | 47.0 | 2.5 | +25.34 | 7.2 |  |  | no edge shown yet |
| pin_move | spread | 248-238 | 51.0 | 50.5 | 0.5 | -11.66 | -2.4 |  |  | no edge shown yet |
| pin_move | total | 249-260 | 48.9 | 50.0 | -1.0 | -32.99 | -6.5 |  |  | DROP: below break-even |
| money_delta | moneyline | 89-194 | 31.4 | 31.1 | 0.3 | -21.93 | -7.7 |  |  | DROP: below break-even |
| money_delta | spread | 108-115 | 48.4 | 50.5 | -2.1 | -17.21 | -7.7 |  |  | no edge shown yet |
| money_delta | total | 174-142 | 55.1 | 49.7 | 5.4 | +17.81 | 5.6 |  |  | no edge shown yet |
| pin_rlm | moneyline | 54-130 | 29.3 | 30.6 | -1.3 | -17.21 | -9.4 |  |  | DROP: below break-even |
| pin_rlm | spread | 32-24 | 57.1 | 50.3 | 6.8 | +5.05 | 9.0 |  |  | no edge shown yet |
| pin_rlm | total | 87-74 | 54.0 | 49.7 | 4.3 | +6.13 | 3.8 |  |  | no edge shown yet |
| follow_move | moneyline | 359-391 | 47.9 | 48.3 | -0.4 | -73.06 | -9.7 |  |  | DROP: below break-even |
| follow_move | spread | 308-300 | 50.7 | 50.5 | 0.2 | -16.84 | -2.8 |  |  | no edge shown yet |
| follow_move | total | 374-374 | 50.0 | 49.9 | 0.1 | -32.53 | -4.3 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 71-175 | 28.9 | 30.4 | -1.5 | -28.71 | -11.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 40-36 | 52.6 | 50.5 | 2.2 | +0.55 | 0.7 |  |  | no edge shown yet |
| rlm_ratio | total | 142-123 | 53.6 | 49.7 | 3.9 | +7.51 | 2.8 |  |  | no edge shown yet |
| money_level | moneyline | 550-260 | 67.9 | 66.4 | 1.5 | -49.23 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 383-363 | 51.3 | 49.4 | 2.0 | -17.98 | -2.4 |  |  | no edge shown yet |
| money_level | total | 423-445 | 48.7 | 50.3 | -1.5 | -65.08 | -7.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 307-434 | 41.4 | 43.9 | -2.5 | -96.2 | -13.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 368-373 | 49.7 | 49.6 | 0.0 | -41.25 | -5.6 |  |  | no edge shown yet |
| sharp_gap | total | 412-415 | 49.8 | 49.9 | -0.1 | -39.64 | -4.8 |  |  | no edge shown yet |
| money_moving | moneyline | 314-424 | 42.5 | 44.3 | -1.8 | -84.44 | -11.4 |  |  | DROP: below break-even |
| money_moving | spread | 368-373 | 49.7 | 49.6 | 0.0 | -41.25 | -5.6 |  |  | no edge shown yet |
| money_moving | total | 417-417 | 50.0 | 49.9 | 0.1 | -37.21 | -4.5 |  |  | no edge shown yet |
| pin_value | moneyline | 22-44 | 33.3 | 39.5 | -6.1 | +10.62 | 16.1 |  |  | DROP: below break-even |
| pin_value | spread | 208-189 | 52.4 | 50.1 | 2.3 | -8.31 | -2.1 |  |  | no edge shown yet |
| pin_value | total | 231-210 | 52.4 | 50.1 | 2.3 | -2.57 | -0.6 |  |  | no edge shown yet |
| consensus_gap | moneyline | 230-175 | 56.8 | 57.5 | -0.7 | -24.03 | -5.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 75-69 | 52.1 | 49.7 | 2.4 | -4.51 | -3.1 |  |  | no edge shown yet |
| consensus_gap | total | 102-84 | 54.8 | 50.1 | 4.7 | +6.92 | 3.7 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 188-77 | 70.9 | 68.3 | 2.6 | -4.51 | -1.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 143-147 | 49.3 | 47.0 | 2.3 | +16.9 | 5.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 105-255 | 29.2 | 30.0 | -0.8 | -46.52 | -12.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 58-88 | 39.7 | 30.1 | 9.6 | +27.66 | 18.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 74-56 | 56.9 | 58.8 | -1.9 | -16.58 | -12.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 223-117 | 65.6 | 66.1 | -0.5 | -30.87 | -9.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 297-416 | 41.7 | 43.8 | -2.2 | -82.72 | -11.6 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 154-229 | 40.2 | 43.0 | -2.8 | -43.62 | -11.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 148-229 | 39.3 | 42.6 | -3.3 | -45.38 | -12.0 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 204-134 | 60.4 | 61.4 | -1.0 | -34.8 | -10.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 198-137 | 59.1 | 61.1 | -2.0 | -39.41 | -11.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 71-175 | 28.9 | 30.4 | -1.5 | -28.71 | -11.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 60-152 | 28.3 | 29.7 | -1.4 | -18.47 | -8.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 70-171 | 29.0 | 30.4 | -1.3 | -26.43 | -11.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 54-145 | 27.1 | 29.5 | -2.4 | -17.85 | -9.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 60-151 | 28.4 | 29.7 | -1.3 | -17.33 | -8.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 71-175 | 28.9 | 30.4 | -1.5 | -28.71 | -11.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 76-86 | 46.9 | 52.8 | -5.9 | -17.09 | -10.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-28 | 15.2 | 30.8 | -15.6 | -21.52 | -65.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 5-19 | 20.8 | 29.5 | -8.7 | -12.04 | -50.2 |  |  | keep collecting (24/30) |
| consensus_gap+sharp_gap | moneyline | 75-89 | 45.7 | 52.0 | -6.3 | -18.97 | -11.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-14 | 30.0 | 31.6 | -1.6 | -5.94 | -29.7 |  |  | keep collecting (20/30) |
| money_level+pin_rlm | moneyline | 10-15 | 40.0 | 37.7 | 2.3 | -4.58 | -18.3 |  |  | keep collecting (25/30) |
| money_moving+pin_rlm | moneyline | 54-125 | 30.2 | 30.7 | -0.5 | -12.21 | -6.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 54-130 | 29.3 | 30.6 | -1.3 | -17.21 | -9.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 12-20 | 37.5 | 38.5 | -1.0 | +10.85 | 33.9 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-24 | 35.1 | 35.1 | 0.1 | -9.69 | -26.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 46-25 | 64.8 | 57.8 | 7.0 | +15.08 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 87-60 | 59.2 | 64.6 | -5.4 | -13.04 | -8.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 13-26 | 33.3 | 31.6 | 1.7 | +8.57 | 22.0 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 49-117 | 29.5 | 32.0 | -2.5 | -32.11 | -19.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 47-92 | 33.8 | 30.7 | 3.1 | +7.61 | 5.5 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 81-180 | 31.0 | 30.8 | 0.2 | -16.34 | -6.3 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 30-57 | 34.5 | 31.9 | 2.6 | -2.41 | -2.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 30-79 | 27.5 | 31.0 | -3.5 | -21.96 | -20.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 37-97 | 27.6 | 29.8 | -2.2 | -24.82 | -18.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 39-105 | 27.1 | 31.0 | -3.9 | -30.2 | -21.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 81-179 | 31.2 | 30.8 | 0.4 | -15.34 | -5.9 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 76-108 | 41.3 | 40.7 | 0.6 | +8.37 | 4.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 47-86 | 35.3 | 30.8 | 4.6 | +13.34 | 10.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 41-72 | 36.3 | 31.0 | 5.3 | +15.21 | 13.5 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 73-111 | 39.7 | 40.0 | -0.3 | +4.72 | 2.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 36-77 | 31.9 | 29.5 | 2.3 | +10.64 | 9.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 47-92 | 33.8 | 30.7 | 3.1 | +7.61 | 5.5 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-8 | 33.3 | 43.2 | -9.8 | +5.32 | 44.3 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | moneyline | 2-6 | 25.0 | 29.5 | -4.5 | +5.98 | 74.8 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 18-22 | 45.0 | 36.7 | 8.3 | -0.35 | -0.9 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-10 | 41.2 | 60.8 | -19.7 | -5.52 | -32.4 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 6-13 | 31.6 | 44.6 | -13.0 | -7.39 | -38.9 |  |  | keep collecting (19/30) |
| money_delta+pin_value | moneyline | 6-13 | 31.6 | 29.5 | 2.0 | +9.28 | 48.8 |  |  | keep collecting (19/30) |
| money_moving+pin_value | moneyline | 10-24 | 29.4 | 36.8 | -7.3 | +4.78 | 14.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 10-26 | 27.8 | 38.6 | -10.9 | +2.78 | 7.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 1-10 | 9.1 | 29.5 | -20.4 | -8.62 | -78.4 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 1-5 | 16.7 | 29.5 | -12.9 | -3.62 | -60.3 |  |  | keep collecting (6/30) |
| follow_move+pin_move | spread | 169-160 | 51.4 | 50.6 | 0.8 | -4.71 | -1.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 368-373 | 49.7 | 49.6 | 0.0 | -41.25 | -5.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 74-69 | 51.7 | 51.3 | 0.4 | -0.08 | -0.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 282-273 | 50.8 | 49.3 | 1.5 | -19.14 | -3.4 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 282-273 | 50.8 | 49.3 | 1.5 | -19.14 | -3.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 41-44 | 48.2 | 51.5 | -3.3 | -5.8 | -6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 54-51 | 51.4 | 49.9 | 1.6 | -4.45 | -4.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 141-125 | 53.0 | 50.0 | 3.0 | +3.85 | 1.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 152-141 | 51.9 | 50.2 | 1.7 | -2.31 | -0.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 152-141 | 51.9 | 50.2 | 1.7 | -2.31 | -0.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 118-104 | 53.2 | 50.0 | 3.2 | +2.62 | 1.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 129-119 | 52.0 | 50.1 | 1.9 | -2.52 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 129-119 | 52.0 | 50.1 | 1.9 | -2.52 | -1.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 32-30 | 51.6 | 49.8 | 1.8 | -1.16 | -1.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 67-73 | 47.9 | 50.3 | -2.5 | -12.59 | -9.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 67-73 | 47.9 | 50.3 | -2.5 | -12.59 | -9.0 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 34-32 | 51.5 | 49.1 | 2.4 | -2.91 | -4.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 32-35 | 47.8 | 49.4 | -1.7 | -7.57 | -11.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 32-35 | 47.8 | 49.4 | -1.7 | -7.57 | -11.3 |  |  | no edge shown yet |
| money_level+pin_value | spread | 91-85 | 51.7 | 49.5 | 2.2 | -6.54 | -3.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 90-93 | 49.2 | 49.7 | -0.5 | -15.15 | -8.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 90-93 | 49.2 | 49.7 | -0.5 | -15.15 | -8.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 42-49 | 46.2 | 51.0 | -4.9 | -10.57 | -11.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 40-36 | 52.6 | 50.5 | 2.2 | +0.55 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 14-16 | 46.7 | 51.0 | -4.3 | -3.23 | -10.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 40-36 | 52.6 | 50.5 | 2.2 | +0.55 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 40-36 | 52.6 | 50.5 | 2.2 | +0.55 | 0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 62-43 | 59.0 | 50.5 | 8.5 | +11.47 | 10.9 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 90-80 | 52.9 | 50.7 | 2.3 | -1.51 | -0.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 23-25 | 47.9 | 50.4 | -2.5 | -5.08 | -10.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 18-11 | 62.1 | 50.3 | 11.8 | +4.6 | 15.9 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_quiet | spread | 4-3 | 57.1 | 53.0 | 4.2 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | spread | 11-12 | 47.8 | 51.9 | -4.1 | -2.25 | -9.8 |  |  | keep collecting (23/30) |
| money_delta+rlm_quiet | spread | 17-25 | 40.5 | 51.1 | -10.7 | -9.22 | -22.0 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 24-25 | 49.0 | 51.2 | -2.2 | -2.98 | -6.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 11-10 | 52.4 | 51.6 | 0.8 | +0.09 | 0.4 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | spread | 24-25 | 49.0 | 51.2 | -2.2 | -2.98 | -6.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 9-5 | 64.3 | 50.4 | 13.9 | +2.81 | 20.1 |  |  | keep collecting (14/30) |
| money_delta+pin_move | spread | 34-37 | 47.9 | 50.7 | -2.8 | -6.32 | -8.9 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 34-22 | 60.7 | 50.4 | 10.3 | +7.98 | 14.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 32-24 | 57.1 | 50.3 | 6.8 | +5.05 | 9.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 32-24 | 57.1 | 50.3 | 6.8 | +5.05 | 9.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.45 | 11.2 |  |  | keep collecting (22/30) |
| pin_rlm+sharp_gap | spread | 32-24 | 57.1 | 50.3 | 6.8 | +5.05 | 9.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 51.8 | 28.2 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 23-20 | 53.5 | 49.9 | 3.6 | +1.04 | 2.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 29-20 | 59.2 | 50.2 | 9.0 | +6.42 | 13.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 9-4 | 69.2 | 49.8 | 19.5 | +3.9 | 30.0 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | spread | 24-16 | 60.0 | 50.3 | 9.7 | +5.96 | 14.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 15-12 | 55.6 | 51.2 | 4.3 | +1.66 | 6.1 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_quiet | spread | 9-5 | 64.3 | 51.3 | 13.0 | +3.33 | 23.8 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | spread | 24-16 | 60.0 | 50.3 | 9.7 | +5.96 | 14.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 15-12 | 55.6 | 49.7 | 5.9 | +1.59 | 5.9 |  |  | keep collecting (27/30) |
| consensus_gap+pin_rlm | spread | 5-6 | 45.5 | 50.3 | -4.8 | -1.66 | -15.1 |  |  | keep collecting (11/30) |
| money_delta+money_moving | total | 130-111 | 53.9 | 49.7 | 4.2 | +8.44 | 3.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 130-110 | 54.2 | 49.7 | 4.4 | +9.44 | 3.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 407-409 | 49.9 | 49.9 | -0.1 | -38.26 | -4.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 170-175 | 49.3 | 49.7 | -0.4 | -17.84 | -5.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 38-27 | 58.5 | 50.1 | 8.4 | +6.78 | 10.4 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 62-49 | 55.9 | 50.3 | 5.5 | +5.53 | 5.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 52-41 | 55.9 | 50.0 | 5.9 | +5.56 | 6.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 31-28 | 52.5 | 50.1 | 2.4 | -0.45 | -0.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 55-46 | 54.5 | 50.1 | 4.4 | +2.99 | 3.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 52-42 | 55.3 | 50.0 | 5.3 | +4.56 | 4.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 172-180 | 48.9 | 50.2 | -1.3 | -24.83 | -7.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 236-236 | 50.0 | 49.9 | 0.1 | -20.47 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 187-199 | 48.4 | 50.0 | -1.5 | -28.2 | -7.3 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 94-83 | 53.1 | 50.0 | 3.1 | +1.63 | 0.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 237-237 | 50.0 | 49.9 | 0.1 | -20.52 | -4.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 204-215 | 48.7 | 50.2 | -1.5 | -31.41 | -7.5 |  |  | DROP: below break-even |
| money_level+pin_move | total | 117-134 | 46.6 | 50.2 | -3.6 | -28.69 | -11.4 |  |  | DROP: below break-even |
| money_level+pin_value | total | 126-121 | 51.0 | 50.3 | 0.7 | -8.99 | -3.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 200-213 | 48.4 | 50.2 | -1.8 | -32.89 | -8.0 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 149-157 | 48.7 | 49.9 | -1.2 | -21.09 | -6.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 106-96 | 52.5 | 50.0 | 2.4 | -0.53 | -0.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 105-104 | 50.2 | 50.0 | 0.2 | -9.62 | -4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 147-159 | 48.0 | 49.9 | -1.9 | -24.87 | -8.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | total | 104-98 | 51.5 | 50.0 | 1.5 | -4.35 | -2.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 89-82 | 52.0 | 49.7 | 2.3 | -0.22 | -0.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 55-55 | 50.0 | 49.7 | 0.3 | -4.43 | -4.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 55-51 | 51.9 | 49.7 | 2.2 | -0.29 | -0.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 80-83 | 49.1 | 49.7 | -0.6 | -9.09 | -5.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 142-123 | 53.6 | 49.7 | 3.9 | +7.51 | 2.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 71-58 | 55.0 | 49.7 | 5.4 | +7.34 | 5.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 117-103 | 53.2 | 49.7 | 3.5 | +4.88 | 2.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 140-120 | 53.8 | 49.7 | 4.1 | +8.65 | 3.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 99-90 | 52.4 | 49.7 | 2.7 | +1.35 | 0.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 116-105 | 52.5 | 49.7 | 2.8 | +1.93 | 0.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 142-123 | 53.6 | 49.7 | 3.9 | +7.51 | 2.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 18-5 | 78.3 | 49.7 | 28.5 | +11.32 | 49.2 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.7 | 4.9 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 13-5 | 72.2 | 49.8 | 22.5 | +6.69 | 37.2 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 41-26 | 61.2 | 49.7 | 11.4 | +11.21 | 16.7 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 34-32 | 51.5 | 49.7 | 1.8 | -0.95 | -1.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 28-22 | 56.0 | 49.7 | 6.3 | +3.36 | 6.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 74-65 | 53.2 | 49.7 | 3.5 | +3.18 | 2.3 |  |  | no edge shown yet |
| money_delta+money_level | total | 30-34 | 46.9 | 49.8 | -3.0 | -6.58 | -10.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 43-36 | 54.4 | 49.7 | 4.8 | +3.6 | 4.6 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 15-14 | 51.7 | 49.7 | 2.0 | -0.15 | -0.5 |  |  | keep collecting (29/30) |
| money_level+rlm_ratio | total | 31-26 | 54.4 | 49.8 | 4.5 | +2.18 | 3.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 86-72 | 54.4 | 49.7 | 4.7 | +7.18 | 4.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 87-74 | 54.0 | 49.7 | 4.3 | +6.13 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 76-69 | 52.4 | 49.7 | 2.7 | +0.92 | 0.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 74-65 | 53.2 | 49.7 | 3.5 | +3.18 | 2.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 87-74 | 54.0 | 49.7 | 4.3 | +6.13 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 49-48 | 50.5 | 49.7 | 0.8 | -2.88 | -3.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.7 | 4.8 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 26-21 | 55.3 | 49.7 | 5.6 | +2.58 | 5.5 |  |  | no edge shown yet |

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
| rlm_quiet | both | 68-86 | 44.2 | 37.3 | 6.9 | +27.93 | 18.1 | 0.4 | 43.5 | DROP: below break-even |
| pin_move | both | 21-36 | 36.8 | 50.5 | -13.7 | -16.51 | -29.0 | 0.34 | 47.4 | DROP: below break-even |
| money_delta | both | 14-13 | 51.9 | 40.3 | 11.5 | +4.9 | 18.2 | 0.94 | 55.6 | keep collecting (27/30) |
| pin_rlm | both | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1257-1123 | 52.8 | 50.7 | 2.1 | -67.25 | -2.8 | 0.12 | 40.2 | no edge shown yet |
| rlm_ratio | both | 46-39 | 54.1 | 39.1 | 15.0 | +38.54 | 45.3 | 0.41 | 51.8 | no edge shown yet |
| money_level | both | 287-193 | 59.8 | 58.6 | 1.2 | -27.46 | -5.7 | -0.18 | 38.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 239-203 | 54.1 | 48.9 | 5.2 | +38.84 | 8.8 | 0.23 | 42.8 | no edge shown yet |
| money_moving | both | 178-138 | 56.3 | 50.4 | 6.0 | +29.75 | 9.4 | 0.19 | 43.7 | no edge shown yet |
| pin_value | both | 84-85 | 49.7 | 49.0 | 0.7 | -10.41 | -6.2 | 0.1 | 37.9 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.2 | -34.6 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 627-655 | 48.9 | 50.5 | -1.6 | -97.66 | -7.6 | 0.41 | 45.8 | DROP: below break-even |
| consensus_gap+money_level | both | 70-50 | 58.3 | 63.4 | -5.0 | -12.5 | -10.4 | -0.02 | 40.8 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-37 | 47.9 | 47.3 | 0.6 | -7.43 | -10.5 | 0.24 | 43.7 | no edge shown yet |
| follow_move+rlm_quiet | both | 68-86 | 44.2 | 37.3 | 6.9 | +27.93 | 18.1 | 0.4 | 43.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 46-39 | 54.1 | 39.1 | 15.0 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 118-71 | 62.4 | 49.3 | 13.1 | +45.89 | 24.3 | 0.41 | 46.0 | !! CHECK: follow_move+sharp_gap early both all sits +13.1 pts from its base (49.3%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 105-62 | 62.9 | 57.0 | 5.8 | +3.49 | 2.1 | 0.0 | 45.5 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.5 | 5.0 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.9 | 12.7 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 29-25 | 53.7 | 36.7 | 17.0 | +35.26 | 65.3 | 0.05 | 46.3 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 33-31 | 51.6 | 37.4 | 14.1 | +32.94 | 51.5 | 0.17 | 45.3 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 46-39 | 54.1 | 39.1 | 15.0 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 163-105 | 60.8 | 55.7 | 5.1 | +1.13 | 0.4 | 0.04 | 41.4 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 111-84 | 56.9 | 48.2 | 8.7 | +38.57 | 19.8 | 0.35 | 46.2 | no edge shown yet |
| money_delta+money_level | both | 4-6 | 40.0 | 43.7 | -3.7 | -1.63 | -16.3 | 1.45 | 80.0 | keep collecting (10/30) |
| money_delta+money_moving | both | 13-13 | 50.0 | 40.0 | 10.0 | +3.99 | 15.4 | 0.98 | 57.7 | keep collecting (26/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-11 | 50.0 | 39.2 | 10.8 | +4.25 | 19.3 | 1.16 | 68.2 | keep collecting (22/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 93-79 | 54.1 | 54.2 | -0.1 | -2.84 | -1.6 | 0.91 | 55.8 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.3 | 8.4 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.2 | 3.7 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 43.8 | -15.2 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 50-67 | 42.7 | 49.5 | -6.7 | -9.44 | -8.1 | 0.48 | 44.4 | DROP: below break-even |
| follow_move+money_level | both | 139-69 | 66.8 | 59.6 | 7.3 | -1.01 | -0.5 | 0.06 | 42.3 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 42.9 | 8.9 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 88-56 | 61.1 | 51.1 | 10.0 | +31.85 | 22.1 | 0.41 | 47.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.4 | 50.6 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-6 | 57.1 | 40.5 | 16.6 | +6.51 | 46.5 | 1.15 | 64.3 | keep collecting (14/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.1 | 23.0 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 26-27 | 49.1 | 38.8 | 10.2 | +25.67 | 48.4 | 0.52 | 43.4 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-17 | 57.5 | 39.2 | 18.3 | +30.93 | 77.3 | 0.85 | 55.0 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.1 | 20.9 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-17 | 32.0 | 50.3 | -18.3 | -9.72 | -38.9 | 0.33 | 40.0 | keep collecting (25/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 48.9 | -6.0 | -4.02 | -14.4 | 0.48 | 50.0 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 4-8 | 33.3 | 51.4 | -18.1 | -4.64 | -38.7 | -0.07 | 41.7 | keep collecting (12/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.7 | -9.7 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 37.0 | -17.0 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.3 | -28.3 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 37.0 | -17.0 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.8 | -50.8 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 43.8 | -15.2 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.8 | -9.4 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 28.3 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 28.3 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.4 | 26.1 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 50.0 | -0.0 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.1 | -39.1 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-61 | 37.8 | 30.0 | 7.7 | +24.65 | 25.2 | 0.32 | 41.8 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 28-23 | 54.9 | 50.0 | 4.9 | +2.63 | 5.2 | 0.67 | 51.0 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.1 | -17.4 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.3 | -25.8 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.8 | -2.96 | -11.4 | 0.31 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.3 | 5.1 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-4 | 69.2 | 50.0 | 19.2 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 492-375 | 56.7 | 51.8 | 5.0 | -22.91 | -2.6 | 0.05 | 42.1 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 338-345 | 49.5 | 50.1 | -0.6 | -31.36 | -4.6 | 0.02 | 33.4 | DROP: below break-even |
| follow_move | total | 427-403 | 51.4 | 50.0 | 1.4 | -12.98 | -1.6 | 0.29 | 43.9 | no edge shown yet |
| rlm_ratio | moneyline | 21-26 | 44.7 | 30.1 | 14.6 | +28.49 | 60.6 | 0.17 | 48.9 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 51.6 | -1.6 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 22-10 | 68.8 | 50.0 | 18.7 | +10.21 | 31.9 | 0.78 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 168-81 | 67.5 | 66.7 | 0.8 | -23.4 | -9.4 | -0.29 | 41.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 19-18 | 51.4 | 49.3 | 2.1 | -0.84 | -2.3 | 0.97 | 51.4 | no edge shown yet |
| money_level | total | 100-94 | 51.5 | 50.0 | 1.6 | -3.21 | -1.7 | -0.26 | 32.5 | no edge shown yet |
| sharp_gap | moneyline | 111-111 | 50.0 | 47.8 | 2.2 | +14.55 | 6.6 | 0.13 | 45.9 | no edge shown yet |
| sharp_gap | spread | 21-16 | 56.8 | 49.9 | 6.8 | +2.91 | 7.9 | 0.81 | 43.2 | no edge shown yet |
| sharp_gap | total | 107-76 | 58.5 | 50.0 | 8.5 | +21.38 | 11.7 | 0.24 | 38.8 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 82-74 | 52.6 | 50.8 | 1.7 | +6.49 | 4.2 | 0.12 | 48.1 | no edge shown yet |
| money_moving | spread | 19-7 | 73.1 | 49.4 | 23.6 | +10.09 | 38.8 | 0.58 | 50.0 | keep collecting (26/30) |
| money_moving | total | 77-57 | 57.5 | 50.0 | 7.5 | +13.18 | 9.8 | 0.19 | 37.3 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.1 | -21.9 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-38 | 51.3 | 49.3 | 2.0 | -3.03 | -3.9 | 0.24 | 37.2 | no edge shown yet |
| pin_value | total | 42-38 | 52.5 | 50.0 | 2.5 | -0.08 | -0.1 | -0.12 | 35.0 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.4 | -19.1 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 281-352 | 44.4 | 51.4 | -7.0 | -100.49 | -15.9 | 0.31 | 45.2 | DROP: below break-even |
| consensus_gap | spread | 158-123 | 56.2 | 49.2 | 7.0 | +13.77 | 4.9 | 0.32 | 40.6 | no edge shown yet |
| consensus_gap | total | 188-180 | 51.1 | 50.0 | 1.1 | -10.94 | -3.0 | 0.65 | 50.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 83-44 | 65.4 | 62.1 | 3.2 | -10.42 | -8.2 | -0.17 | 44.9 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 49-42 | 53.8 | 58.4 | -4.5 | -5.23 | -5.7 | 0.58 | 50.5 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.1 | -10.9 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 32.6 | 7.4 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.8 | -9.4 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-61 | 37.8 | 30.0 | 7.7 | +24.65 | 25.2 | 0.32 | 41.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 51-24 | 68.0 | 65.9 | 2.1 | -7.69 | -10.3 | -0.2 | 48.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.3 | -28.3 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-51 | 39.3 | 49.5 | -10.2 | -8.55 | -10.2 | 0.47 | 46.4 | DROP: below break-even |
| follow_move+money_level | moneyline | 88-27 | 76.5 | 67.6 | 8.9 | -5.39 | -4.7 | -0.21 | 40.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 48-28 | 63.2 | 52.3 | 10.9 | +23.25 | 30.6 | 0.25 | 47.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 55-36 | 60.4 | 67.9 | -7.5 | -11.71 | -12.9 | -0.17 | 41.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 57-36 | 61.3 | 48.8 | 12.5 | +25.3 | 27.2 | 0.18 | 45.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 46-48 | 48.9 | 46.3 | 2.6 | +15.44 | 16.4 | 0.34 | 53.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 18-27 | 40.0 | 49.5 | -9.5 | -4.32 | -9.6 | 0.58 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-26 | 44.7 | 30.1 | 14.6 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-19 | 45.7 | 29.5 | 16.2 | +29.4 | 84.0 | -0.1 | 42.9 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-23 | 41.0 | 29.4 | 11.6 | +25.4 | 65.1 | -0.05 | 43.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-26 | 44.7 | 30.1 | 14.6 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.3 | 11.7 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-20 | 39.4 | 32.2 | 7.2 | +20.84 | 63.2 | 0.72 | 48.5 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-11 | 50.0 | 30.2 | 19.8 | +25.85 | 117.5 | 0.95 | 54.5 | keep collecting (22/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.3 | 5.1 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.3 | 8.1 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 1-4 | 20.0 | 54.3 | -34.3 | -3.33 | -66.7 | 0.24 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.9 | -4.0 | -0.32 | -4.6 | 0.2 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 37.0 | -17.0 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.3 | -28.3 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 37.0 | -17.0 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-5 | 16.7 | 35.5 | -18.8 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.1 | 10.9 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 31.9 | 9.8 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.8 | -9.4 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 28.3 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.3 | 5.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.3 | 38.4 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.3 | 31.7 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.3 | 51.7 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.3 | 5.1 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.7 | -71.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.7 | -71.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.7 | -71.7 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.3 | -28.3 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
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
| follow_move+rlm_quiet | total | 28-23 | 54.9 | 50.0 | 4.9 | +2.63 | 5.2 | 0.67 | 51.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-32 | 57.3 | 50.0 | 7.3 | +7.16 | 9.5 | -0.08 | 37.3 | no edge shown yet |
| money_level+sharp_gap | total | 65-49 | 57.0 | 50.0 | 7.0 | +10.02 | 8.8 | -0.01 | 36.0 | no edge shown yet |
| money_moving+sharp_gap | total | 54-31 | 63.5 | 50.0 | 13.5 | +18.18 | 21.4 | 0.25 | 36.5 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.0 | 21.4 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-32 | 54.9 | 50.0 | 4.9 | +3.41 | 4.8 | 0.25 | 43.7 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.9 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 22-10 | 68.8 | 50.0 | 18.7 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 51-28 | 64.6 | 50.0 | 14.6 | +18.51 | 23.4 | 0.57 | 48.1 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 50.0 | 11.5 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 22-10 | 68.8 | 50.0 | 18.7 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 31-25 | 55.4 | 50.0 | 5.4 | +3.38 | 6.0 | 0.55 | 48.2 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.0 | 5.6 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-19 | 42.4 | 50.0 | -7.6 | -6.47 | -19.6 | 0.09 | 42.4 | no edge shown yet |
| consensus_gap+sharp_gap | total | 12-13 | 48.0 | 50.0 | -2.0 | -2.21 | -8.8 | 0.0 | 28.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 50.0 | 16.6 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 50.0 | 10.0 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 50.0 | -7.2 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 50.0 | 16.7 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 50.0 | 20.0 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.0 | 11.1 | +3.09 | 17.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.0 | -16.7 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 50.0 | 20.6 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 16-7 | 69.6 | 50.0 | 19.5 | +7.63 | 33.2 | 0.7 | 52.2 | keep collecting (23/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.0 | -0.0 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 50.0 | 3.8 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.0 | -0.0 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.0 | -30.0 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-8 | 42.9 | 50.0 | -7.1 | -2.46 | -17.6 | 0.14 | 42.9 | keep collecting (14/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 50.0 | -16.7 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 50.0 | -0.0 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 538-764 | 41.3 | 41.7 | -0.3 | -97.68 | -7.5 |  |  | DROP: below break-even |
| pin_move | both | 1173-1193 | 49.6 | 49.6 | 0.0 | -64.4 | -2.7 |  |  | DROP: below break-even |
| money_delta | both | 693-883 | 44.0 | 43.8 | 0.2 | -80.78 | -5.1 |  |  | DROP: below break-even |
| pin_rlm | both | 314-395 | 44.3 | 41.5 | 2.8 | +17.09 | 2.4 |  |  | DROP: below break-even |
| follow_move | both | 1913-1841 | 51.0 | 50.5 | 0.5 | -211.96 | -5.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 456-562 | 44.8 | 42.8 | 2.0 | -16.55 | -1.6 |  |  | DROP: below break-even |
| money_level | both | 2457-1892 | 56.5 | 55.4 | 1.1 | -207.46 | -4.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1950-2216 | 46.8 | 47.7 | -0.9 | -297.38 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 1962-2209 | 47.0 | 47.9 | -0.9 | -292.71 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 823-809 | 50.4 | 48.7 | 1.8 | +3.69 | 0.2 |  |  | DROP: below break-even |
| book_lag | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 741-784 | 48.6 | 50.7 | -2.1 | -114.18 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 259-221 | 54.0 | 53.1 | 0.8 | -18.64 | -3.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 310-407 | 43.2 | 47.6 | -4.4 | -52.29 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 184-166 | 52.6 | 52.0 | 0.6 | +10.27 | 2.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-67 | 37.4 | 38.9 | -1.5 | -0.15 | -0.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 259-265 | 49.4 | 47.0 | 2.5 | +16.35 | 3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 47-68 | 40.9 | 39.9 | 1.0 | -4.58 | -4.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 308-415 | 42.6 | 47.2 | -4.6 | -56.16 | -7.8 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1010-1100 | 47.9 | 48.4 | -0.5 | -129.73 | -6.1 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 860-870 | 49.7 | 49.6 | 0.1 | -52.19 | -3.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 254-290 | 46.7 | 42.6 | 4.1 | +20.16 | 3.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 287-256 | 52.9 | 49.4 | 3.4 | +9.55 | 1.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 456-562 | 44.8 | 42.8 | 2.0 | -16.55 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1010-1098 | 47.9 | 48.3 | -0.4 | -121.43 | -5.8 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 657-726 | 47.5 | 48.1 | -0.5 | -49.78 | -3.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 307-384 | 44.4 | 41.5 | 2.9 | +21.17 | 3.1 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 366-400 | 47.8 | 48.1 | -0.3 | -24.41 | -3.2 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 445-548 | 44.8 | 42.9 | 2.0 | -14.05 | -1.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1899-2153 | 46.9 | 47.8 | -0.9 | -275.02 | -6.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 296-323 | 47.8 | 43.2 | 4.6 | +42.85 | 6.9 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 361-358 | 50.2 | 49.5 | 0.7 | -25.9 | -3.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 263-277 | 48.7 | 44.0 | 4.7 | +33.64 | 6.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 659-731 | 47.4 | 47.9 | -0.5 | -50.96 | -3.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 80-82 | 49.4 | 46.5 | 2.9 | +8.0 | 4.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 254-290 | 46.7 | 42.6 | 4.1 | +20.16 | 3.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 314-395 | 44.3 | 41.5 | 2.8 | +17.09 | 2.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 76-64 | 54.3 | 48.4 | 5.9 | +5.38 | 3.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 366-405 | 47.5 | 48.1 | -0.7 | -29.42 | -3.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 456-562 | 44.8 | 42.8 | 2.0 | -16.55 | -1.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 333-429 | 43.7 | 44.3 | -0.6 | -66.26 | -8.7 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1294-1163 | 52.7 | 52.5 | 0.1 | -136.75 | -5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1276-1155 | 52.5 | 52.4 | 0.1 | -134.48 | -5.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 1107-827 | 57.2 | 56.1 | 1.2 | -98.07 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 162-152 | 51.6 | 47.3 | 4.3 | +3.22 | 1.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 490-328 | 59.9 | 59.6 | 0.3 | -27.47 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 617-575 | 51.8 | 53.2 | -1.5 | -74.17 | -6.2 |  |  | no edge shown yet |
| money_level+pin_value | both | 402-378 | 51.5 | 50.0 | 1.5 | -28.31 | -3.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-88 | 31.2 | 38.3 | -7.0 | -29.2 | -22.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 538-764 | 41.3 | 41.7 | -0.3 | -97.68 | -7.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 303-435 | 41.1 | 41.3 | -0.3 | -36.31 | -4.9 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 509-704 | 42.0 | 42.3 | -0.4 | -71.85 | -5.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 82-148 | 35.7 | 38.4 | -2.7 | -10.06 | -4.4 |  |  | DROP: below break-even |
| money_delta+money_level | both | 198-201 | 49.6 | 46.8 | 2.8 | +0.38 | 0.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 151-134 | 53.0 | 47.2 | 5.8 | +22.72 | 8.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 506-697 | 42.1 | 42.3 | -0.3 | -68.02 | -5.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 246-369 | 40.0 | 40.0 | -0.0 | -24.1 | -3.9 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 296-432 | 40.7 | 41.2 | -0.6 | -38.4 | -5.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 159-263 | 37.7 | 41.1 | -3.4 | -64.92 | -15.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 269-328 | 45.1 | 43.2 | 1.9 | +4.31 | 0.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 137-196 | 41.1 | 39.9 | 1.3 | +0.45 | 0.1 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 238-294 | 44.7 | 45.3 | -0.5 | -28.19 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 103-87 | 54.2 | 46.4 | 7.8 | +13.11 | 6.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 170-227 | 42.8 | 41.2 | 1.7 | -10.27 | -2.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 235-298 | 44.1 | 42.6 | 1.5 | -26.0 | -4.9 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 71-87 | 44.9 | 48.1 | -3.2 | -11.8 | -7.5 |  |  | DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 159-365 | 30.3 | 28.8 | 1.5 | -48.94 | -9.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 121-116 | 51.1 | 51.0 | 0.1 | -3.55 | -1.5 |  |  | no edge shown yet |
| rlm_quiet | total | 258-283 | 47.7 | 50.0 | -2.3 | -45.2 | -8.4 |  |  | DROP: below break-even |
| pin_move | moneyline | 279-284 | 49.6 | 47.6 | 1.9 | +29.17 | 5.2 |  |  | no edge shown yet |
| pin_move | spread | 443-454 | 49.4 | 50.3 | -0.9 | -49.98 | -5.6 |  |  | DROP: below break-even |
| pin_move | total | 451-455 | 49.8 | 50.0 | -0.2 | -43.6 | -4.8 |  |  | DROP: below break-even |
| money_delta | moneyline | 139-363 | 27.7 | 29.8 | -2.1 | -66.66 | -13.3 |  |  | DROP: below break-even |
| money_delta | spread | 233-243 | 48.9 | 50.7 | -1.7 | -31.42 | -6.6 |  |  | DROP: below break-even |
| money_delta | total | 321-277 | 53.7 | 50.0 | 3.7 | +17.29 | 2.9 |  |  | no edge shown yet |
| pin_rlm | moneyline | 93-207 | 31.0 | 29.6 | 1.4 | +2.6 | 0.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 57-48 | 54.3 | 50.6 | 3.7 | +3.84 | 3.7 |  |  | no edge shown yet |
| pin_rlm | total | 164-140 | 53.9 | 50.0 | 3.9 | +10.65 | 3.5 |  |  | no edge shown yet |
| follow_move | moneyline | 680-596 | 53.3 | 51.4 | 1.9 | -93.19 | -7.3 |  |  | no edge shown yet |
| follow_move | spread | 558-566 | 49.6 | 50.0 | -0.3 | -55.79 | -5.0 |  |  | DROP: below break-even |
| follow_move | total | 675-679 | 49.9 | 50.0 | -0.2 | -62.98 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 110-255 | 30.1 | 29.8 | 0.3 | -26.45 | -7.2 |  |  | DROP: below break-even |
| rlm_ratio | spread | 82-80 | 50.6 | 50.3 | 0.3 | -5.31 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | total | 264-227 | 53.8 | 50.0 | 3.7 | +15.2 | 3.1 |  |  | no edge shown yet |
| money_level | moneyline | 973-420 | 69.8 | 67.6 | 2.3 | -74.0 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 703-698 | 50.2 | 49.4 | 0.8 | -64.43 | -4.6 |  |  | DROP: below break-even |
| money_level | total | 781-774 | 50.2 | 50.0 | 0.2 | -69.04 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 513-765 | 40.1 | 43.0 | -2.8 | -149.85 | -11.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 697-691 | 50.2 | 49.7 | 0.6 | -62.38 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | total | 740-760 | 49.3 | 50.0 | -0.7 | -85.15 | -5.7 |  |  | DROP: below break-even |
| money_moving | moneyline | 528-745 | 41.5 | 43.6 | -2.2 | -129.05 | -10.1 |  |  | DROP: below break-even |
| money_moving | spread | 694-694 | 50.0 | 49.6 | 0.4 | -68.25 | -4.9 |  |  | DROP: below break-even |
| money_moving | total | 740-770 | 49.0 | 50.0 | -1.0 | -95.41 | -6.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 40-99 | 28.8 | 35.1 | -6.4 | +20.49 | 14.7 |  |  | DROP: below break-even |
| pin_value | spread | 371-339 | 52.3 | 49.9 | 2.4 | -16.04 | -2.3 |  |  | no edge shown yet |
| pin_value | total | 412-371 | 52.6 | 50.0 | 2.6 | -0.75 | -0.1 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 371-454 | 45.0 | 51.5 | -6.5 | -107.97 | -13.1 |  |  | DROP: below break-even |
| consensus_gap | spread | 161-144 | 52.8 | 49.4 | 3.4 | -6.21 | -2.0 |  |  | no edge shown yet |
| consensus_gap | total | 209-186 | 52.9 | 50.0 | 2.9 | +0.0 | 0.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 352-218 | 61.8 | 62.1 | -0.4 | -42.04 | -7.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 337-219 | 60.6 | 61.7 | -1.1 | -46.27 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 489-723 | 40.3 | 42.9 | -2.6 | -123.61 | -10.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 126-123 | 50.6 | 56.4 | -5.8 | -37.0 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-64 | 15.8 | 30.0 | -14.2 | -30.16 | -39.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 159-365 | 30.3 | 28.8 | 1.5 | -48.94 | -9.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 284-145 | 66.2 | 68.7 | -2.5 | -23.88 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 131-243 | 35.0 | 45.8 | -10.8 | -44.84 | -12.0 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 473-196 | 70.7 | 68.1 | 2.6 | -42.08 | -6.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 260-338 | 43.5 | 44.7 | -1.2 | -50.78 | -8.5 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 128-332 | 27.8 | 29.5 | -1.7 | -47.03 | -10.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 126-330 | 27.6 | 29.5 | -1.9 | -47.22 | -10.4 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 128-251 | 33.8 | 44.9 | -11.1 | -49.6 | -13.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 251-337 | 42.7 | 44.1 | -1.4 | -51.95 | -8.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 85-219 | 28.0 | 28.7 | -0.7 | -19.35 | -6.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 86-219 | 28.2 | 28.7 | -0.5 | -19.75 | -6.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 74-63 | 54.0 | 55.2 | -1.2 | +17.01 | 12.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-45 | 26.2 | 30.4 | -4.2 | +0.71 | 1.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-49 | 15.5 | 29.8 | -14.2 | -19.08 | -32.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 227-215 | 51.4 | 48.3 | 3.0 | +24.09 | 5.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 72-132 | 35.3 | 30.0 | 5.3 | +10.91 | 5.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 110-255 | 30.1 | 29.8 | 0.3 | -26.45 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 123-174 | 41.4 | 41.0 | 0.4 | +16.9 | 5.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 92-200 | 31.5 | 29.6 | 1.9 | +8.2 | 2.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 108-247 | 30.4 | 29.9 | 0.6 | -21.57 | -6.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 75-135 | 35.7 | 29.7 | 6.0 | +28.36 | 13.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 82-121 | 40.4 | 29.1 | 11.3 | +38.37 | 18.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 63-103 | 38.0 | 30.4 | 7.6 | +24.33 | 14.7 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 120-178 | 40.3 | 40.4 | -0.1 | +12.07 | 4.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 51-110 | 31.7 | 28.8 | 2.9 | +7.29 | 4.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 72-132 | 35.3 | 30.0 | 5.3 | +10.91 | 5.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 93-207 | 31.0 | 29.6 | 1.4 | +2.6 | 0.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 79-210 | 27.3 | 28.6 | -1.2 | -18.73 | -6.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 110-255 | 30.1 | 29.8 | 0.3 | -26.45 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 24-110 | 17.9 | 29.9 | -12.0 | -23.04 | -17.2 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 25-65 | 27.8 | 33.6 | -5.8 | +12.23 | 13.6 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 46-94 | 32.9 | 31.1 | 1.8 | -3.57 | -2.6 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 52-126 | 29.2 | 30.0 | -0.8 | -17.33 | -9.7 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 8-31 | 20.5 | 28.3 | -7.8 | -1.9 | -4.9 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 20-57 | 26.0 | 33.3 | -7.4 | +13.22 | 17.2 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-23 | 34.3 | 39.4 | -5.2 | -1.12 | -3.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-21 | 22.2 | 28.3 | -6.0 | +2.45 | 9.1 |  |  | keep collecting (27/30) |
| pin_value+sharp_gap | moneyline | 20-61 | 24.7 | 34.2 | -9.5 | +9.22 | 11.4 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 73-164 | 30.8 | 31.2 | -0.4 | -39.0 | -16.5 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 32-46 | 41.0 | 33.8 | 7.2 | +4.75 | 6.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 61-143 | 29.9 | 30.4 | -0.5 | -30.0 | -14.7 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 154-103 | 59.9 | 65.5 | -5.6 | -20.81 | -8.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-25 | 45.7 | 34.9 | 10.8 | +0.19 | 0.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-35 | 42.6 | 36.1 | 6.5 | -3.59 | -5.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 53-132 | 28.6 | 29.2 | -0.6 | -31.57 | -17.1 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-12 | 50.0 | 62.7 | -12.7 | -4.83 | -20.1 |  |  | keep collecting (24/30) |
| follow_move+pin_value | moneyline | 6-15 | 28.6 | 38.6 | -10.0 | +0.52 | 2.5 |  |  | keep collecting (21/30) |
| pin_value+rlm_quiet | moneyline | 3-12 | 20.0 | 28.3 | -8.3 | +1.5 | 10.0 |  |  | keep collecting (15/30) |
| pin_value+rlm_ratio | moneyline | 2-8 | 20.0 | 28.3 | -8.3 | -5.1 | -51.0 |  |  | keep collecting (10/30) |
| consensus_gap+follow_move | spread | 52-38 | 57.8 | 49.0 | 8.7 | +6.51 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 80-77 | 51.0 | 49.2 | 1.8 | -8.7 | -5.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 48-53 | 47.5 | 49.7 | -2.2 | -11.81 | -11.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-9 | 47.1 | 50.1 | -3.1 | -2.15 | -12.7 |  |  | keep collecting (17/30) |
| consensus_gap+pin_value | spread | 115-96 | 54.5 | 49.5 | 5.0 | +2.33 | 1.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.6 | 11.0 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 79-77 | 50.6 | 49.3 | 1.4 | -9.6 | -6.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 312-304 | 50.6 | 49.7 | 1.0 | -20.62 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 292-301 | 49.2 | 50.2 | -1.0 | -33.66 | -5.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 43-36 | 54.4 | 50.5 | 3.9 | +3.31 | 4.2 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 118-94 | 55.7 | 49.7 | 6.0 | +9.24 | 4.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 82-80 | 50.6 | 50.3 | 0.3 | -5.31 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 313-303 | 50.8 | 49.7 | 1.1 | -18.48 | -3.0 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 246-250 | 49.6 | 50.0 | -0.4 | -27.52 | -5.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 55-48 | 53.4 | 50.6 | 2.8 | +2.01 | 2.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 170-173 | 49.6 | 49.5 | 0.1 | -26.15 | -7.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 80-79 | 50.3 | 50.3 | 0.1 | -6.24 | -3.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 689-686 | 50.1 | 49.6 | 0.5 | -64.75 | -4.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 57-48 | 54.3 | 50.6 | 3.7 | +3.84 | 3.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 163-161 | 50.3 | 50.1 | 0.2 | -18.21 | -5.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 51-47 | 52.0 | 50.4 | 1.6 | -0.53 | -0.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 249-250 | 49.9 | 50.0 | -0.1 | -24.79 | -5.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 20-19 | 51.3 | 50.4 | 0.8 | -1.43 | -3.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 43-36 | 54.4 | 50.5 | 3.9 | +3.31 | 4.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 57-48 | 54.3 | 50.6 | 3.7 | +3.84 | 3.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 16-12 | 57.1 | 49.7 | 7.5 | +1.89 | 6.8 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | spread | 170-173 | 49.6 | 49.5 | 0.0 | -26.21 | -7.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 82-80 | 50.6 | 50.3 | 0.3 | -5.31 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 294-291 | 50.3 | 49.4 | 0.8 | -23.88 | -4.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 44-48 | 47.8 | 49.9 | -2.1 | -8.08 | -8.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 533-522 | 50.5 | 49.3 | 1.2 | -42.03 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 91-79 | 53.5 | 48.9 | 4.6 | -1.2 | -0.7 |  |  | no edge shown yet |
| money_level+money_moving | spread | 532-523 | 50.4 | 49.3 | 1.1 | -43.95 | -4.2 |  |  | no edge shown yet |
| money_level+pin_move | spread | 225-234 | 49.0 | 49.8 | -0.7 | -30.87 | -6.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 178-173 | 50.7 | 49.3 | 1.5 | -19.46 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 23-19 | 54.8 | 50.5 | 4.3 | +0.72 | 1.7 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 80-98 | 44.9 | 50.5 | -5.6 | -25.19 | -14.2 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 73-71 | 50.7 | 50.0 | 0.7 | -5.24 | -3.6 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 137-150 | 47.7 | 50.4 | -2.6 | -26.44 | -9.2 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 67-49 | 57.8 | 50.5 | 7.3 | +9.77 | 8.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 136-148 | 47.9 | 50.4 | -2.5 | -25.42 | -9.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 121-116 | 51.1 | 51.0 | 0.1 | -3.55 | -1.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 26-15 | 63.4 | 51.1 | 12.3 | +8.78 | 21.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 47-37 | 56.0 | 51.0 | 5.0 | +6.1 | 7.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 29-23 | 55.8 | 50.1 | 5.7 | +3.17 | 6.1 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 70-84 | 45.5 | 50.8 | -5.3 | -20.41 | -13.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 30-43 | 41.1 | 50.4 | -9.3 | -16.01 | -21.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 28-29 | 49.1 | 50.9 | -1.8 | -3.65 | -6.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 31-44 | 41.3 | 51.0 | -9.7 | -15.29 | -20.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 46-37 | 55.4 | 51.0 | 4.5 | +5.14 | 6.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 67-67 | 50.0 | 51.2 | -1.2 | -4.65 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 15-8 | 65.2 | 51.4 | 13.8 | +5.89 | 25.6 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_quiet | spread | 6-6 | 50.0 | 51.6 | -1.6 | -0.82 | -6.9 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 15-16 | 48.4 | 50.9 | -2.5 | -2.76 | -8.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 180-167 | 51.9 | 50.0 | 1.9 | -2.07 | -0.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 410-422 | 49.3 | 50.0 | -0.7 | -50.77 | -6.1 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 406-414 | 49.5 | 50.0 | -0.5 | -46.18 | -5.6 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 721-744 | 49.2 | 50.0 | -0.8 | -86.66 | -5.9 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 115-104 | 52.5 | 50.0 | 2.5 | -2.39 | -1.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 62-50 | 55.4 | 50.0 | 5.4 | +5.07 | 4.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 119-104 | 53.4 | 50.0 | 3.4 | +1.79 | 0.8 |  |  | no edge shown yet |
| follow_move+money_moving | total | 438-458 | 48.9 | 50.0 | -1.1 | -58.34 | -6.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 446-458 | 49.3 | 50.0 | -0.7 | -50.99 | -5.6 |  |  | DROP: below break-even |
| money_level+pin_move | total | 238-238 | 50.0 | 50.0 | 0.0 | -22.49 | -4.7 |  |  | no edge shown yet |
| money_level+pin_value | total | 212-193 | 52.3 | 50.0 | 2.4 | -4.02 | -1.0 |  |  | no edge shown yet |
| pin_move+pin_value | total | 186-174 | 51.7 | 50.0 | 1.7 | -6.57 | -1.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 258-283 | 47.7 | 50.0 | -2.3 | -45.2 | -8.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 288-302 | 48.8 | 50.0 | -1.2 | -39.15 | -6.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 170-179 | 48.7 | 50.0 | -1.3 | -22.65 | -6.5 |  |  | no edge shown yet |
| money_delta+money_moving | total | 244-222 | 52.4 | 50.0 | 2.3 | +1.62 | 0.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 340-340 | 50.0 | 50.0 | 0.0 | -32.12 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 163-147 | 52.6 | 50.0 | 2.6 | -0.22 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 176-170 | 50.9 | 50.0 | 0.9 | -11.48 | -3.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 176-171 | 50.7 | 50.0 | 0.7 | -12.44 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 99-87 | 53.2 | 50.0 | 3.2 | +1.25 | 0.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 101-87 | 53.7 | 50.0 | 3.7 | +3.04 | 1.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 81-60 | 57.4 | 50.0 | 7.5 | +11.86 | 8.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 35-19 | 64.8 | 50.0 | 14.8 | +12.26 | 22.7 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 50.0 | 5.0 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 75-87 | 46.3 | 50.0 | -3.7 | -18.06 | -11.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 244-219 | 52.7 | 50.0 | 2.7 | +4.62 | 1.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 165-176 | 48.4 | 50.0 | -1.6 | -24.19 | -7.1 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 93-84 | 52.5 | 50.0 | 2.5 | +0.86 | 0.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 122-116 | 51.3 | 50.0 | 1.2 | -4.2 | -1.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 290-303 | 48.9 | 50.0 | -1.1 | -38.24 | -6.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 341-354 | 49.1 | 50.0 | -0.9 | -42.62 | -6.1 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 53-59 | 47.3 | 50.0 | -2.7 | -10.53 | -9.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 50.0 | 5.2 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 30-14 | 68.2 | 50.0 | 18.2 | +12.74 | 28.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 139-122 | 53.3 | 50.0 | 3.2 | +5.94 | 2.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 264-227 | 53.8 | 50.0 | 3.7 | +15.2 | 3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 53-39 | 57.6 | 50.0 | 7.6 | +9.76 | 10.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 92-69 | 57.1 | 50.0 | 7.1 | +14.89 | 9.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 160-136 | 54.1 | 50.0 | 4.0 | +10.96 | 3.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 257-222 | 53.7 | 50.0 | 3.6 | +13.76 | 2.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 164-140 | 53.9 | 50.0 | 3.9 | +10.65 | 3.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 149-127 | 54.0 | 50.0 | 4.0 | +9.84 | 3.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 54-42 | 56.2 | 50.0 | 6.2 | +6.98 | 7.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 139-122 | 53.3 | 50.0 | 3.2 | +5.94 | 2.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 164-140 | 53.9 | 50.0 | 3.9 | +10.65 | 3.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 58-44 | 56.9 | 50.0 | 6.8 | +8.59 | 8.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 264-227 | 53.8 | 50.0 | 3.7 | +15.2 | 3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 90-72 | 55.6 | 50.0 | 5.5 | +10.71 | 6.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 144-112 | 56.2 | 50.0 | 6.2 | +20.02 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_value | total | 76-54 | 58.5 | 50.0 | 8.4 | +14.86 | 11.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 120-140 | 46.2 | 50.0 | -3.9 | -29.41 | -11.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 71-78 | 47.7 | 50.0 | -2.4 | -12.73 | -8.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 141-144 | 49.5 | 50.0 | -0.6 | -14.15 | -5.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 317-473 | 40.1 | -1.4 | -9.4 |  |
| rlm_quiet | close | 3k+ bets | 140-187 | 42.8 | 1.0 | -6.5 |  |
| rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.9 | -1.4 |  |
| rlm_quiet | close | pin $1-2k | 164-229 | 41.7 | -2.3 | -8.2 |  |
| rlm_quiet | close | pin $2k+ | 158-203 | 43.8 | 6.5 | 4.0 |  |
| rlm_quiet | close | pin limit <$1k | 88-82 | 51.8 | 2.0 | -0.4 |  |
| pin_move | close | 1-3k bets | 717-698 | 50.7 | 1.4 | -0.9 |  |
| pin_move | close | 3k+ bets | 300-335 | 47.2 | -2.6 | -8.0 |  |
| pin_move | close | <1k bets | 156-157 | 49.8 | -0.3 | 0.5 |  |
| pin_move | close | pin $1-2k | 543-541 | 50.1 | 0.1 | -1.4 |  |
| pin_move | close | pin $2k+ | 451-470 | 49.0 | -0.0 | -3.8 |  |
| pin_move | close | pin limit <$1k | 179-182 | 49.6 | -0.2 | -4.0 |  |
| money_delta | close | 1-3k bets | 416-522 | 44.3 | 0.2 | -7.2 |  |
| money_delta | close | 3k+ bets | 191-234 | 44.9 | 1.4 | -1.0 |  |
| money_delta | close | <1k bets | 86-127 | 40.4 | -2.3 | -4.1 |  |
| money_delta | close | pin $1-2k | 251-260 | 49.1 | 3.5 | 4.0 |  |
| money_delta | close | pin $2k+ | 192-266 | 41.9 | 1.2 | -7.5 |  |
| money_delta | close | pin limit <$1k | 99-95 | 51.0 | 1.3 | 0.1 |  |
| pin_rlm | close | 1-3k bets | 191-230 | 45.4 | 3.9 | 4.6 |  |
| pin_rlm | close | 3k+ bets | 80-115 | 41.0 | -0.4 | -9.2 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 142-162 | 46.7 | 2.6 | 5.9 |  |
| pin_rlm | close | pin $2k+ | 104-177 | 37.0 | 1.9 | -5.8 |  |
| pin_rlm | close | pin limit <$1k | 68-56 | 54.8 | 5.5 | 12.5 |  |
| follow_move | close | 1-3k bets | 1164-1111 | 51.2 | 1.0 | -5.0 |  |
| follow_move | close | 3k+ bets | 450-461 | 49.4 | -1.3 | -7.5 |  |
| follow_move | close | <1k bets | 299-266 | 52.9 | 1.6 | -4.6 |  |
| follow_move | close | pin $1-2k | 609-626 | 49.3 | -1.0 | -6.4 |  |
| follow_move | close | pin $2k+ | 553-500 | 52.5 | 1.9 | -1.7 |  |
| follow_move | close | pin limit <$1k | 224-219 | 50.6 | 0.6 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 282-354 | 44.3 | 1.4 | -2.8 |  |
| rlm_ratio | close | 3k+ bets | 107-140 | 43.3 | 0.6 | -6.8 |  |
| rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.2 | 13.2 |  |
| rlm_ratio | close | pin $1-2k | 172-179 | 49.0 | 3.7 | 5.3 |  |
| rlm_ratio | close | pin $2k+ | 100-149 | 40.2 | 3.5 | -5.0 |  |
| rlm_ratio | close | pin limit <$1k | 84-69 | 54.9 | 5.3 | 5.8 |  |
| money_level | close | 1-3k bets | 1513-1111 | 57.7 | 2.2 | -2.9 |  |
| money_level | close | 3k+ bets | 579-504 | 53.5 | -1.6 | -7.2 |  |
| money_level | close | <1k bets | 365-272 | 57.3 | 1.3 | -7.5 |  |
| money_level | close | pin $1-2k | 729-660 | 52.5 | -1.1 | -7.0 |  |
| money_level | close | pin $2k+ | 693-556 | 55.5 | -2.1 | -8.0 |  |
| money_level | close | pin limit <$1k | 251-255 | 49.6 | -0.5 | -5.9 |  |
| sharp_gap | close | 1-3k bets | 1172-1334 | 46.8 | -0.9 | -7.9 |  |
| sharp_gap | close | 3k+ bets | 486-568 | 46.1 | -1.4 | -5.9 |  |
| sharp_gap | close | <1k bets | 292-310 | 48.5 | 0.2 | -5.6 |  |
| sharp_gap | close | pin $1-2k | 636-697 | 47.7 | -0.6 | -4.2 |  |
| sharp_gap | close | pin $2k+ | 541-663 | 44.9 | -1.2 | -7.0 |  |
| sharp_gap | close | pin limit <$1k | 242-242 | 50.0 | 0.3 | -2.4 |  |
| money_moving | close | 1-3k bets | 1183-1330 | 47.1 | -0.9 | -7.8 |  |
| money_moving | close | 3k+ bets | 489-567 | 46.3 | -1.5 | -6.3 |  |
| money_moving | close | <1k bets | 290-308 | 48.5 | 0.3 | -4.6 |  |
| money_moving | close | pin $1-2k | 636-700 | 47.6 | -0.9 | -4.5 |  |
| money_moving | close | pin $2k+ | 547-657 | 45.4 | -0.8 | -6.5 |  |
| money_moving | close | pin limit <$1k | 240-250 | 49.0 | -0.7 | -4.4 |  |
| pin_value | close | 1-3k bets | 511-489 | 51.1 | 2.5 | 1.9 |  |
| pin_value | close | 3k+ bets | 187-215 | 46.5 | -2.6 | -10.0 |  |
| pin_value | close | <1k bets | 123-104 | 54.2 | 5.9 | 10.3 |  |
| pin_value | close | pin $1-2k | 382-401 | 48.8 | -0.1 | -3.4 |  |
| pin_value | close | pin $2k+ | 250-261 | 48.9 | 1.3 | 0.3 |  |
| pin_value | close | pin limit <$1k | 191-147 | 56.5 | 6.7 | 8.5 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.6 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.6 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 444-458 | 49.2 | -1.4 | -8.0 |  |
| consensus_gap | close | 3k+ bets | 190-194 | 49.5 | -2.7 | -2.4 |  |
| consensus_gap | close | <1k bets | 106-129 | 45.1 | -3.7 | -13.1 |  |
| consensus_gap | close | pin $1-2k | 223-211 | 51.4 | 0.4 | 3.7 |  |
| consensus_gap | close | pin $2k+ | 237-216 | 52.3 | -2.0 | -2.1 |  |
| consensus_gap | close | pin limit <$1k | 78-70 | 52.7 | 2.8 | 1.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 158-133 | 54.3 | 2.4 | -1.0 |  |
| consensus_gap+money_level | close | 1-3k bets | 304-177 | 63.2 | 3.6 | 2.8 |  |
| consensus_gap+money_moving | close | 1-3k bets | 187-239 | 43.9 | -3.3 | -8.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 113-95 | 54.3 | 3.6 | 8.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 162-167 | 49.2 | 2.4 | 1.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 186-244 | 43.3 | -3.4 | -9.3 |  |
| follow_move+money_level | close | 1-3k bets | 691-495 | 58.3 | 2.6 | -2.8 |  |
| follow_move+money_moving | close | 1-3k bets | 628-674 | 48.2 | -0.0 | -5.3 |  |
| follow_move+pin_move | close | 1-3k bets | 520-515 | 50.2 | 0.9 | -2.8 |  |
| follow_move+pin_value | close | 1-3k bets | 175-155 | 53.0 | 3.7 | 3.3 |  |
| follow_move+sharp_gap | close | 1-3k bets | 629-673 | 48.3 | 0.2 | -4.8 |  |
| money_level+money_moving | close | 1-3k bets | 805-696 | 53.6 | 1.1 | -3.5 |  |
| money_level+pin_move | close | 1-3k bets | 392-339 | 53.6 | 0.8 | -2.4 |  |
| money_level+pin_value | close | 1-3k bets | 259-220 | 54.1 | 4.2 | 1.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 788-689 | 53.4 | 1.0 | -3.6 |  |
| money_moving+pin_move | close | 1-3k bets | 414-426 | 49.3 | 1.3 | -1.1 |  |
| money_moving+pin_value | close | 1-3k bets | 228-244 | 48.3 | 0.3 | -3.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1140-1291 | 46.9 | -0.9 | -7.5 |  |
| pin_move+pin_value | close | 1-3k bets | 222-211 | 51.3 | 1.8 | -1.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 418-429 | 49.4 | 1.5 | -0.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 229-250 | 47.8 | -0.2 | -4.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 317-473 | 40.1 | -1.4 | -9.4 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 174-273 | 38.9 | -2.2 | -8.4 |  |
| consensus_gap+money_delta | close | 1-3k bets | 43-89 | 32.6 | -5.8 | -17.6 |  |
| follow_move+money_delta | close | 1-3k bets | 208-256 | 44.8 | 0.0 | -8.9 |  |
| money_delta+money_level | close | 1-3k bets | 127-119 | 51.6 | 4.0 | 4.5 |  |
| money_delta+money_moving | close | 1-3k bets | 301-424 | 41.5 | -1.0 | -10.4 |  |
| money_delta+pin_value | close | 1-3k bets | 89-76 | 53.9 | 6.7 | 8.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 300-420 | 41.7 | -0.9 | -10.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 150-167 | 47.3 | 1.9 | -2.6 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-45 | 37.5 | -1.0 | 1.2 |  |
| money_level+pin_rlm | close | 1-3k bets | 68-50 | 57.6 | 10.4 | 11.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 180-186 | 49.2 | 5.9 | 8.0 |  |
| pin_rlm+pin_value | close | 1-3k bets | 51-51 | 50.0 | 4.0 | 9.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 191-230 | 45.4 | 3.9 | 4.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 102-132 | 43.6 | 2.3 | -4.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 186-222 | 45.6 | 4.0 | 5.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 33-47 | 41.2 | 1.5 | -0.1 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 282-354 | 44.3 | 1.4 | -2.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 143-188 | 43.2 | 0.2 | -10.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 108-97 | 52.7 | 4.7 | 2.2 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 275-343 | 44.5 | 1.5 | -2.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 159-159 | 50.0 | 5.9 | 6.6 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 48-41 | 53.9 | 6.0 | 3.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 282-354 | 44.3 | 1.4 | -2.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-56 | 28.2 | -8.6 | -23.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 150-169 | 47.0 | 4.4 | 2.1 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 168-271 | 38.3 | -2.7 | -9.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 155-195 | 44.3 | 1.1 | -3.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 76-119 | 39.0 | -0.6 | -6.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 150-169 | 47.0 | 4.4 | 2.1 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 142-235 | 37.7 | -2.1 | -8.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 93-160 | 36.8 | -4.7 | -20.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-50 | 43.8 | -3.5 | -4.4 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 72-62 | 53.7 | -1.2 | -4.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 79-106 | 42.7 | -6.1 | -0.2 |  |
| consensus_gap+pin_move | close | 3k+ bets | 56-50 | 52.8 | -1.1 | -1.6 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -4.7 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 66-67 | 49.6 | 1.9 | 0.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-13 | 43.5 | 1.8 | -0.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 78-107 | 42.2 | -6.2 | 0.6 |  |
| follow_move+money_moving | close | 3k+ bets | 236-289 | 45.0 | -3.5 | -12.2 |  |
| follow_move+pin_move | close | 3k+ bets | 233-246 | 48.6 | -1.3 | -5.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 70-86 | 44.9 | 2.4 | -2.4 |  |
| follow_move+pin_value | close | 3k+ bets | 71-75 | 48.6 | -1.1 | -8.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 107-140 | 43.3 | 0.6 | -6.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 235-288 | 44.9 | -3.1 | -11.1 |  |
| money_moving+pin_move | close | 3k+ bets | 162-208 | 43.8 | -4.4 | -12.7 |  |
| money_moving+pin_rlm | close | 3k+ bets | 78-112 | 41.1 | -0.2 | -8.9 |  |
| money_moving+pin_value | close | 3k+ bets | 89-114 | 43.8 | -4.6 | -12.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 103-137 | 42.9 | 0.3 | -7.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 476-554 | 46.2 | -1.4 | -5.8 |  |
| pin_move+pin_rlm | close | 3k+ bets | 75-98 | 43.4 | 0.3 | -5.0 |  |
| pin_move+pin_value | close | 3k+ bets | 87-99 | 46.8 | -2.9 | -11.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 70-85 | 45.2 | 1.3 | -3.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 160-209 | 43.4 | -4.5 | -12.6 |  |
| pin_rlm+pin_value | close | 3k+ bets | 19-25 | 43.2 | -4.7 | -17.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 70-86 | 44.9 | 2.4 | -2.4 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 80-115 | 41.0 | -0.4 | -9.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 19-20 | 48.7 | -0.2 | -7.3 |  |
| pin_value+sharp_gap | close | 3k+ bets | 89-114 | 43.8 | -4.7 | -12.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 107-140 | 43.3 | 0.6 | -6.8 |  |
| follow_move+money_delta | close | 3k+ bets | 82-116 | 41.4 | -2.2 | -12.2 |  |
| money_level+money_moving | close | 3k+ bets | 298-299 | 49.9 | -2.4 | -8.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 292-296 | 49.7 | -2.4 | -7.7 |  |
| follow_move+money_level | close | 3k+ bets | 248-220 | 53.0 | -3.1 | -10.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 33-32 | 50.8 | 4.4 | 2.7 |  |
| consensus_gap+money_level | close | 3k+ bets | 118-103 | 53.4 | -6.0 | -11.7 |  |
| money_level+pin_move | close | 3k+ bets | 144-153 | 48.5 | -5.7 | -12.6 |  |
| money_level+pin_value | close | 3k+ bets | 91-107 | 46.0 | -4.4 | -14.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-24 | 40.0 | -1.5 | -12.5 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 140-187 | 42.8 | 1.0 | -6.5 |  |
| money_delta+money_moving | close | 3k+ bets | 146-182 | 44.5 | 1.9 | 1.6 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 63-95 | 39.9 | -0.6 | -10.1 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 80-117 | 40.6 | -1.1 | -11.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 77-116 | 39.9 | -1.8 | -12.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 28-33 | 45.9 | 5.9 | 25.9 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 41-69 | 37.3 | -3.4 | -16.2 |  |
| money_delta+sharp_gap | close | 3k+ bets | 144-179 | 44.6 | 2.0 | 1.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 79-100 | 44.1 | 1.5 | -3.7 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-59 | 39.8 | -0.6 | -9.7 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-29 | 39.6 | -9.3 | -24.7 |  |
| money_delta+money_level | close | 3k+ bets | 53-53 | 50.0 | 3.8 | 0.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 22-22 | 50.0 | 5.0 | 4.6 |  |
| money_delta+pin_value | close | 3k+ bets | 44-46 | 48.9 | 1.5 | -3.5 |  |
| money_delta+pin_move | close | 3k+ bets | 66-88 | 42.9 | -2.5 | -9.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 48-60 | 44.4 | 2.9 | -0.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 58-68 | 46.0 | 4.0 | 0.7 |  |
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
| pin_move+sharp_gap | close | <1k bets | 81-90 | 47.4 | -0.7 | 2.8 |  |
| pin_value+sharp_gap | close | <1k bets | 48-40 | 54.5 | 6.5 | 18.0 |  |
| follow_move+money_delta | close | <1k bets | 43-57 | 43.0 | -0.3 | -0.8 |  |
| follow_move+money_moving | close | <1k bets | 146-134 | 52.1 | 3.2 | 2.3 |  |
| follow_move+pin_move | close | <1k bets | 107-106 | 50.2 | -0.2 | 2.8 |  |
| follow_move+sharp_gap | close | <1k bets | 146-134 | 52.1 | 2.8 | 0.6 |  |
| money_delta+money_moving | close | <1k bets | 62-98 | 38.8 | -1.9 | -1.1 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.2 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 62-98 | 38.8 | -1.9 | -1.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.9 | -1.4 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.2 | 13.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-34 | 42.4 | 2.2 | 9.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-42 | 44.7 | 3.2 | 8.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-45 | 53.1 | 11.7 | 29.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.2 | 13.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-39 | 51.2 | 11.0 | 27.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.5 | 25.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-68 | 49.6 | 7.2 | 13.2 |  |
| follow_move+money_level | close | <1k bets | 168-109 | 60.6 | 2.9 | -5.0 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -6.0 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.4 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.6 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.4 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-26 | 52.7 | -2.4 | -17.9 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.7 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.6 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-33 | 51.5 | 6.7 | 32.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.4 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.9 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.7 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.6 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.0 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.4 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-29 | 38.3 | -6.0 | -24.2 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.3 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.5 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.8 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.7 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 85-69 | 55.2 | 2.0 | 0.6 |  |
| consensus_gap+money_moving | close | pin $1-2k | 96-108 | 47.1 | -1.6 | 4.0 |  |
| consensus_gap+pin_move | close | pin $1-2k | 83-75 | 52.5 | 0.3 | 5.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-23 | 45.2 | 3.0 | 21.5 |  |
| consensus_gap+pin_value | close | pin $1-2k | 118-125 | 48.6 | 1.3 | -0.5 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 22-19 | 53.7 | 9.1 | 13.0 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 94-106 | 47.0 | -1.1 | 4.8 |  |
| follow_move+money_moving | close | pin $1-2k | 353-381 | 48.1 | -0.8 | -4.4 |  |
| follow_move+pin_move | close | pin $1-2k | 391-408 | 48.9 | -1.0 | -3.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 122-129 | 48.6 | 3.3 | 7.2 |  |
| follow_move+pin_value | close | pin $1-2k | 136-138 | 49.6 | -0.0 | -6.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 172-179 | 49.0 | 3.7 | 5.3 |  |
| follow_move+sharp_gap | close | pin $1-2k | 357-380 | 48.4 | -0.4 | -3.9 |  |
| money_moving+pin_move | close | pin $1-2k | 309-333 | 48.1 | -0.7 | -1.8 |  |
| money_moving+pin_rlm | close | pin $1-2k | 138-155 | 47.1 | 2.7 | 7.0 |  |
| money_moving+pin_value | close | pin $1-2k | 160-190 | 45.7 | -2.8 | -8.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 169-172 | 49.6 | 4.1 | 6.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 619-680 | 47.7 | -0.7 | -4.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 139-144 | 49.1 | 3.8 | 10.2 |  |
| pin_move+pin_value | close | pin $1-2k | 163-186 | 46.7 | -3.1 | -10.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 133-128 | 51.0 | 4.7 | 10.9 |  |
| pin_move+sharp_gap | close | pin $1-2k | 312-338 | 48.0 | -0.6 | -2.1 |  |
| pin_rlm+pin_value | close | pin $1-2k | 35-43 | 44.9 | -3.5 | -10.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 122-129 | 48.6 | 3.3 | 7.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 142-162 | 46.7 | 2.6 | 5.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 38-37 | 50.7 | 1.7 | -3.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 159-186 | 46.1 | -2.4 | -8.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 172-179 | 49.0 | 3.7 | 5.3 |  |
| follow_move+money_level | close | pin $1-2k | 354-312 | 53.2 | -0.8 | -6.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 67-57 | 54.0 | 6.4 | 5.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 402-404 | 49.9 | -1.4 | -7.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-20 | 35.5 | -6.4 | -18.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 164-229 | 41.7 | -2.3 | -8.2 |  |
| money_level+money_moving | close | pin $1-2k | 404-407 | 49.8 | -1.7 | -8.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 137-106 | 56.4 | -0.4 | -3.9 |  |
| money_level+pin_value | close | pin $1-2k | 186-179 | 51.0 | 1.0 | -4.9 |  |
| money_level+pin_move | close | pin $1-2k | 283-276 | 50.6 | -1.9 | -7.4 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 100-126 | 44.2 | 0.2 | 2.4 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 116-145 | 44.4 | -1.0 | 0.2 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 62-85 | 42.2 | -1.7 | 3.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 82-107 | 43.4 | 0.1 | 3.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 100-127 | 44.1 | -0.0 | 1.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 46-42 | 52.3 | 5.9 | 2.8 |  |
| follow_move+money_delta | close | pin $1-2k | 128-143 | 47.2 | 1.5 | -2.3 |  |
| money_delta+money_moving | close | pin $1-2k | 179-204 | 46.7 | 2.5 | 2.8 |  |
| money_delta+pin_move | close | pin $1-2k | 119-124 | 49.0 | 2.4 | 3.1 |  |
| money_delta+pin_rlm | close | pin $1-2k | 81-94 | 46.3 | 2.9 | 3.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 93-101 | 47.9 | 3.4 | 1.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 179-202 | 47.0 | 2.8 | 3.3 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.6 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 72-66 | 52.2 | 4.5 | 1.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 31-32 | 49.2 | 7.9 | 33.2 |  |
| money_delta+pin_value | close | pin $1-2k | 75-68 | 52.4 | 4.2 | 6.1 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 53-85 | 38.4 | -4.8 | -13.9 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-53 | 36.1 | -12.9 | -30.3 |  |
| consensus_gap+follow_move | close | pin $2k+ | 78-58 | 57.4 | -0.1 | -5.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 19-43 | 30.6 | -5.2 | -33.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 160-111 | 59.0 | -4.8 | -9.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 84-125 | 40.2 | -8.0 | -11.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 73-68 | 51.8 | -0.9 | -3.7 |  |
| consensus_gap+pin_value | close | pin $2k+ | 83-88 | 48.5 | 3.7 | 8.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-19 | 24.0 | -10.6 | -47.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 85-129 | 39.7 | -8.4 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 77-112 | 40.7 | 0.4 | -10.9 |  |
| follow_move+money_level | close | pin $2k+ | 306-218 | 58.4 | -0.7 | -5.5 |  |
| follow_move+money_moving | close | pin $2k+ | 258-292 | 46.9 | 0.3 | -6.0 |  |
| follow_move+pin_move | close | pin $2k+ | 348-332 | 51.2 | 1.9 | -0.2 |  |
| follow_move+pin_value | close | pin $2k+ | 76-64 | 54.3 | 5.7 | 9.3 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 100-149 | 40.2 | 3.5 | -5.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 253-291 | 46.5 | 0.1 | -6.2 |  |
| money_delta+money_level | close | pin $2k+ | 51-49 | 51.0 | 6.2 | 3.5 |  |
| money_delta+money_moving | close | pin $2k+ | 140-211 | 39.9 | 1.3 | -8.0 |  |
| money_delta+pin_move | close | pin $2k+ | 75-118 | 38.9 | -2.7 | -14.8 |  |
| money_delta+pin_value | close | pin $2k+ | 45-51 | 46.9 | 2.2 | -3.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 48-77 | 38.4 | 1.6 | -10.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 138-209 | 39.8 | 1.1 | -8.1 |  |
| money_level+money_moving | close | pin $2k+ | 359-351 | 50.6 | -2.3 | -8.0 |  |
| money_level+pin_move | close | pin $2k+ | 233-197 | 54.2 | -1.5 | -5.1 |  |
| money_level+pin_value | close | pin $2k+ | 113-115 | 49.6 | -0.7 | -8.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 32-34 | 48.5 | 3.8 | -1.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 355-354 | 50.1 | -2.7 | -8.4 |  |
| money_moving+pin_move | close | pin $2k+ | 234-273 | 46.2 | -0.1 | -5.3 |  |
| money_moving+pin_value | close | pin $2k+ | 120-142 | 45.8 | -0.8 | -2.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 100-147 | 40.5 | 3.9 | -4.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 534-650 | 45.1 | -1.0 | -6.6 |  |
| pin_move+pin_value | close | pin $2k+ | 113-106 | 51.6 | 2.7 | -1.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 79-102 | 43.6 | 5.8 | 2.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 232-274 | 45.8 | -0.3 | -5.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 13-14 | 48.1 | 3.6 | -6.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 120-146 | 45.1 | -1.7 | -4.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 100-149 | 40.2 | 3.5 | -5.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-39 | 25.0 | -9.2 | -30.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-22 | 31.2 | -3.4 | -33.5 |  |
| follow_move+pin_rlm | close | pin $2k+ | 81-116 | 41.1 | 5.4 | 0.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 158-203 | 43.8 | 6.5 | 4.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 104-175 | 37.3 | 2.2 | -5.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 79-120 | 39.7 | 4.8 | -2.9 |  |
| pin_move+pin_rlm | close | pin $2k+ | 90-123 | 42.3 | 5.4 | 1.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 111-137 | 44.8 | 6.3 | 4.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 51-88 | 36.7 | 4.2 | -2.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 81-116 | 41.1 | 5.4 | 0.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 104-177 | 37.0 | 1.9 | -5.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 60-103 | 36.8 | 4.2 | -4.7 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 78-120 | 39.4 | 4.3 | -3.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 53-100 | 34.6 | -0.4 | -13.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 32-25 | 56.1 | 12.6 | 13.5 |  |
| pin_rlm+pin_value | close | pin $2k+ | 19-28 | 40.4 | -0.6 | -1.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 44-75 | 37.0 | 0.2 | -14.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-19 | 45.7 | 1.8 | 15.7 |  |
| follow_move+money_delta | close | pin limit <$1k | 53-61 | 46.5 | -3.2 | -10.7 |  |
| money_level+money_moving | close | pin limit <$1k | 134-144 | 48.2 | -1.7 | -7.9 |  |
| money_level+sharp_gap | close | pin limit <$1k | 130-137 | 48.7 | -1.2 | -7.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 228-230 | 49.8 | 0.1 | -2.7 |  |
| consensus_gap+money_level | close | pin limit <$1k | 42-41 | 50.6 | 0.2 | -6.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 28-23 | 54.9 | 5.9 | 12.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 58-52 | 52.7 | 3.3 | 3.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 139-146 | 48.8 | -0.9 | -6.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 143-144 | 49.8 | 0.1 | -4.4 |  |
| money_level+pin_move | close | pin limit <$1k | 101-102 | 49.8 | -0.2 | -5.3 |  |
| money_level+pin_value | close | pin limit <$1k | 103-84 | 55.1 | 5.2 | 4.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 85-66 | 56.3 | 6.4 | 9.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 31-19 | 62.0 | 12.3 | 15.3 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 37-38 | 49.3 | 0.3 | -0.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 39-40 | 49.4 | 0.3 | -0.9 |  |
| follow_move+money_level | close | pin limit <$1k | 113-117 | 49.1 | -1.0 | -6.8 |  |
| follow_move+pin_move | close | pin limit <$1k | 121-130 | 48.2 | -1.6 | -7.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 75-54 | 58.1 | 8.3 | 10.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 114-120 | 48.7 | -1.0 | -4.9 |  |
| money_moving+pin_value | close | pin limit <$1k | 86-68 | 55.8 | 6.2 | 8.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 115-119 | 49.1 | -0.6 | -4.1 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 87-73 | 54.4 | 4.7 | 6.0 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 88-82 | 51.8 | 2.0 | -0.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 58-50 | 53.7 | 4.0 | 3.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 80-80 | 50.0 | 0.4 | -1.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 13-10 | 56.5 | 8.5 | 26.6 |  |
| money_delta+money_level | close | pin limit <$1k | 28-33 | 45.9 | -4.1 | -12.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-15 | 67.4 | 17.9 | 37.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 79-78 | 50.3 | 0.7 | -0.7 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 44-52 | 45.8 | -3.6 | -7.5 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.9 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 36-33 | 52.2 | 3.1 | 6.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 65-54 | 54.6 | 5.3 | 12.4 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 67-56 | 54.5 | 5.0 | 8.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-11 | 70.3 | 20.8 | 46.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 68-56 | 54.8 | 5.5 | 12.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.5 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-15 | 62.5 | 12.5 | 19.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 25-26 | 49.0 | -0.3 | -5.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 42-46 | 47.7 | -1.9 | -8.1 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 51-45 | 53.1 | 3.5 | 2.2 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 84-69 | 54.9 | 5.3 | 5.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 43-41 | 51.2 | 1.7 | -1.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 52-50 | 51.0 | 1.3 | -1.9 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 79-66 | 54.5 | 4.9 | 5.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 51-47 | 52.0 | 2.4 | 0.1 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 24-23 | 51.1 | 1.9 | -1.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 51-45 | 53.1 | 3.5 | 2.2 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 49-39 | 55.7 | 6.1 | 7.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 84-69 | 54.9 | 5.3 | 5.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-20 | 55.6 | 5.5 | 6.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-26 | 52.7 | 3.1 | 2.2 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 15.8 | 26.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.0 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.3 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.2 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 65-77 | 45.8 | 8.8 | 21.3 | 0.44 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -0.6 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-32 | 39.6 | -10.6 | -23.6 | 0.2 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.7 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-22 | 40.5 | -9.9 | -24.1 | 0.34 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-12 | 50.0 | 10.9 | 17.5 | 1.02 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.3 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.5 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -18.8 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.1 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.4 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.2 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 1067-932 | 53.4 | 2.7 | -1.9 | 0.12 |
| follow_move | early | pin $1-2k | 49-41 | 54.4 | 4.8 | 4.0 | -0.4 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 72-66 | 52.2 | 2.3 | -1.1 | -0.14 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.1 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.6 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.4 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 43.6 | 59.7 | 0.33 |
| money_level | early | <1k bets | 256-173 | 59.7 | 0.7 | -6.5 | -0.2 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 2.7 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.2 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 211-181 | 53.8 | 4.8 | 7.3 | 0.26 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.2 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 153-127 | 54.6 | 4.1 | 5.8 | 0.2 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.9 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.1 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 69-74 | 48.3 | -0.9 | -8.8 | 0.11 |
| pin_value | early | pin $1-2k | 22-34 | 39.3 | -8.3 | -26.3 | 0.2 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 61-51 | 54.5 | 4.7 | 3.1 | 0.05 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.5 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.3 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 528-555 | 48.8 | -1.8 | -8.5 | 0.42 |
| consensus_gap | early | pin $1-2k | 29-33 | 46.8 | -3.1 | -12.9 | 0.37 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-43 | 40.3 | -9.9 | -19.2 | 0.21 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.4 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.2 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.5 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.0 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.1 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.1 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.7 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -1.0 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.1 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.4 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.6 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.3 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -20.4 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.1 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.2 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.4 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.1 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.5 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 23.1 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.2 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.2 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.2 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.2 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.2 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.3 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 16.3 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.2 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.2 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.4 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.1 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.0 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 83-70 | 54.2 | -0.2 | 0.1 | 1.02 |
| consensus_gap+money_level | early | <1k bets | 65-43 | 60.2 | -4.0 | -7.6 | -0.04 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 124-58 | 68.1 | 7.8 | 0.4 | 0.06 |
| follow_move+sharp_gap | early | <1k bets | 106-61 | 63.5 | 13.9 | 25.0 | 0.47 |
| money_level+sharp_gap | early | <1k bets | 144-92 | 61.0 | 4.8 | -0.6 | 0.04 |
| follow_move+money_moving | early | <1k bets | 76-51 | 59.8 | 8.5 | 21.7 | 0.44 |
| money_level+money_moving | early | <1k bets | 89-57 | 61.0 | 3.5 | -2.3 | -0.03 |
| money_moving+sharp_gap | early | <1k bets | 96-77 | 55.5 | 7.1 | 16.4 | 0.37 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.7 | -4.6 | 0.59 |
| follow_move+money_delta | early | <1k bets | 6-6 | 50.0 | 10.9 | 40.1 | 1.34 |
| money_delta+money_level | early | <1k bets | 4-5 | 44.4 | 1.7 | -7.0 | 1.5 |
| money_delta+money_moving | early | <1k bets | 11-12 | 47.8 | 9.2 | 14.3 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 10-10 | 50.0 | 11.9 | 21.9 | 1.23 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.0 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 65-77 | 45.8 | 8.8 | 21.3 | 0.44 |
| money_moving+rlm_quiet | early | <1k bets | 24-25 | 49.0 | 10.1 | 52.6 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 31-28 | 52.5 | 15.1 | 50.9 | 0.22 |
| follow_move+rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| rlm_quiet+rlm_ratio | early | <1k bets | 27-22 | 55.1 | 18.4 | 66.1 | 0.1 |
| rlm_ratio+sharp_gap | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.1 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.4 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-32 | 45.8 | -1.7 | -14.3 | 0.22 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.2 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.1 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.7 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.3 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.9 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.3 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.0 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.3 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.0 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -18.8 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.9 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.5 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.8 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.8 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-15 | 57.1 | 18.3 | 85.7 | 1.0 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.2 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.4 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 5.1 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.1 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.1 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.1 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | -0.0 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.3 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 0.8 | 6.2 | 0.21 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -18.2 | -20.5 | 0.3 |
| consensus_gap+pin_value | early | pin $1-2k | 10-13 | 43.5 | -0.5 | -19.9 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -0.6 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -12.8 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 0.8 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 9-8 | 52.9 | -8.3 | -22.9 | 0.11 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -19.1 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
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
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.0 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.2 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.3 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 2.7 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.1 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -8.0 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-5 | 50.0 | -4.3 | -17.1 | -0.85 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.3 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.1 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 2-3 | 40.0 | -9.5 | -30.0 | 0.12 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.5 | -63.3 | 0.4 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.7 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.0 | -31.3 | 0.13 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 52.4 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.3 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -52.4 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -52.4 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -52.4 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.3 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.3 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.3 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 28-20 | 58.3 | 8.8 | 8.7 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.1 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.7 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.4 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.5 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 23-24 | 48.9 | 0.1 | -7.9 | 0.26 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.0 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.2 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 22-17 | 56.4 | 6.8 | 6.8 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.9 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.6 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.5 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.6 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.0 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.2 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.8 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.4 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.6 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.6 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.4 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.8 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 37.0 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.9 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.7 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.4 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.2 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.6 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.0 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.7 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | -0.0 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 198-300 | 39.8 | -1.7 | -10.1 |  |
| rlm_quiet | close | 3k+ bets | 94-125 | 42.9 | 1.3 | -6.8 |  |
| rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.5 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 117-144 | 44.8 | 0.4 | -2.7 |  |
| rlm_quiet | close | pin $2k+ | 103-138 | 42.7 | 5.4 | 6.5 |  |
| rlm_quiet | close | pin limit <$1k | 51-45 | 53.1 | 3.6 | 2.5 |  |
| pin_move | close | 1-3k bets | 405-382 | 51.5 | 2.5 | 0.9 |  |
| pin_move | close | 3k+ bets | 178-206 | 46.4 | -3.6 | -9.2 |  |
| pin_move | close | <1k bets | 89-85 | 51.1 | 1.3 | 6.8 |  |
| pin_move | close | pin $1-2k | 308-303 | 50.4 | 0.7 | -0.4 |  |
| pin_move | close | pin $2k+ | 274-276 | 49.8 | 0.9 | -0.3 |  |
| pin_move | close | pin limit <$1k | 90-97 | 48.1 | -1.7 | -8.0 |  |
| money_delta | close | 1-3k bets | 214-262 | 45.0 | 1.5 | -7.0 |  |
| money_delta | close | 3k+ bets | 110-124 | 47.0 | 3.1 | -0.5 |  |
| money_delta | close | <1k bets | 47-65 | 42.0 | -0.9 | 11.8 |  |
| money_delta | close | pin $1-2k | 135-142 | 48.7 | 3.4 | 4.5 |  |
| money_delta | close | pin $2k+ | 109-149 | 42.2 | 1.8 | -4.3 |  |
| money_delta | close | pin limit <$1k | 49-41 | 54.4 | 5.0 | 4.5 |  |
| pin_rlm | close | 1-3k bets | 103-133 | 43.6 | 2.7 | -4.3 |  |
| pin_rlm | close | 3k+ bets | 48-67 | 41.7 | 0.9 | -6.9 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 2.0 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 81-94 | 46.3 | 2.1 | 3.4 |  |
| pin_rlm | close | pin $2k+ | 65-107 | 37.8 | 2.5 | -5.8 |  |
| pin_rlm | close | pin limit <$1k | 27-27 | 50.0 | 0.7 | -3.7 |  |
| follow_move | close | 1-3k bets | 609-626 | 49.3 | 0.2 | -5.5 |  |
| follow_move | close | 3k+ bets | 257-281 | 47.8 | -2.2 | -9.6 |  |
| follow_move | close | <1k bets | 175-155 | 53.0 | 2.9 | 0.1 |  |
| follow_move | close | pin $1-2k | 347-337 | 50.7 | 1.0 | -2.3 |  |
| follow_move | close | pin $2k+ | 329-314 | 51.2 | 1.4 | -0.4 |  |
| follow_move | close | pin limit <$1k | 116-114 | 50.4 | 0.5 | -3.8 |  |
| rlm_ratio | close | 1-3k bets | 154-198 | 43.8 | 2.1 | -2.6 |  |
| rlm_ratio | close | 3k+ bets | 58-94 | 38.2 | -3.5 | -18.9 |  |
| rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.3 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 102-104 | 49.5 | 5.1 | 8.3 |  |
| rlm_ratio | close | pin $2k+ | 60-95 | 38.7 | 2.9 | -4.6 |  |
| rlm_ratio | close | pin limit <$1k | 40-35 | 53.3 | 3.9 | 2.6 |  |
| money_level | close | 1-3k bets | 808-608 | 57.1 | 1.7 | -3.6 |  |
| money_level | close | 3k+ bets | 332-308 | 51.9 | -3.2 | -10.0 |  |
| money_level | close | <1k bets | 216-148 | 59.3 | 3.3 | -3.7 |  |
| money_level | close | pin $1-2k | 404-377 | 51.7 | -1.7 | -8.6 |  |
| money_level | close | pin $2k+ | 408-334 | 55.0 | -2.6 | -8.3 |  |
| money_level | close | pin limit <$1k | 124-133 | 48.2 | -2.1 | -8.7 |  |
| sharp_gap | close | 1-3k bets | 640-704 | 47.6 | -0.3 | -7.6 |  |
| sharp_gap | close | 3k+ bets | 272-348 | 43.9 | -3.7 | -12.9 |  |
| sharp_gap | close | <1k bets | 175-167 | 51.2 | 2.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 355-388 | 47.8 | -0.2 | -3.6 |  |
| sharp_gap | close | pin $2k+ | 314-400 | 44.0 | -2.2 | -9.4 |  |
| sharp_gap | close | pin limit <$1k | 123-120 | 50.6 | 0.9 | -3.2 |  |
| money_moving | close | 1-3k bets | 648-701 | 48.0 | 0.0 | -6.9 |  |
| money_moving | close | 3k+ bets | 276-345 | 44.4 | -3.5 | -12.6 |  |
| money_moving | close | <1k bets | 175-165 | 51.5 | 3.1 | 3.3 |  |
| money_moving | close | pin $1-2k | 359-386 | 48.2 | 0.1 | -3.0 |  |
| money_moving | close | pin $2k+ | 319-396 | 44.6 | -1.7 | -8.5 |  |
| money_moving | close | pin limit <$1k | 127-121 | 51.2 | 1.4 | -2.1 |  |
| pin_value | close | 1-3k bets | 289-254 | 53.2 | 3.9 | 3.7 |  |
| pin_value | close | 3k+ bets | 103-129 | 44.4 | -5.2 | -14.8 |  |
| pin_value | close | <1k bets | 67-59 | 53.2 | 4.2 | 9.7 |  |
| pin_value | close | pin $1-2k | 215-213 | 50.2 | 0.8 | -2.2 |  |
| pin_value | close | pin $2k+ | 149-147 | 50.3 | 1.5 | 1.7 |  |
| pin_value | close | pin limit <$1k | 97-83 | 53.9 | 3.9 | 2.4 |  |
| consensus_gap | close | 1-3k bets | 232-178 | 56.6 | 3.0 | -2.2 |  |
| consensus_gap | close | 3k+ bets | 108-97 | 52.7 | -3.1 | -8.3 |  |
| consensus_gap | close | <1k bets | 66-51 | 56.4 | 3.0 | 4.5 |  |
| consensus_gap | close | pin $1-2k | 112-90 | 55.4 | 2.5 | 9.0 |  |
| consensus_gap | close | pin $2k+ | 153-107 | 58.8 | 1.0 | 2.5 |  |
| consensus_gap | close | pin limit <$1k | 27-27 | 50.0 | 0.7 | -5.0 |  |
| follow_move+pin_move | close | 1-3k bets | 294-289 | 50.4 | 1.5 | -1.2 |  |
| money_delta+money_moving | close | 1-3k bets | 159-214 | 42.6 | 0.6 | -9.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 159-212 | 42.9 | 0.8 | -9.1 |  |
| money_moving+sharp_gap | close | 1-3k bets | 632-690 | 47.8 | -0.2 | -7.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 162-80 | 66.9 | 6.4 | 3.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 198-300 | 39.8 | -1.7 | -10.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 101-125 | 44.7 | 1.9 | -1.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 69-53 | 56.6 | 4.5 | -1.3 |  |
| follow_move+money_level | close | 1-3k bets | 317-241 | 56.8 | 1.5 | -2.8 |  |
| money_level+money_moving | close | 1-3k bets | 422-359 | 54.0 | 1.4 | -3.7 |  |
| money_level+sharp_gap | close | 1-3k bets | 415-358 | 53.7 | 1.2 | -4.2 |  |
| consensus_gap+money_moving | close | 1-3k bets | 88-86 | 50.6 | 0.5 | -5.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 58-39 | 59.8 | 9.0 | 17.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 74-66 | 52.9 | 4.7 | 5.3 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 89-88 | 50.3 | 0.5 | -6.0 |  |
| follow_move+money_moving | close | 1-3k bets | 321-353 | 47.6 | 0.3 | -4.2 |  |
| follow_move+pin_value | close | 1-3k bets | 100-78 | 56.2 | 6.1 | 11.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 321-354 | 47.6 | 0.2 | -4.5 |  |
| money_level+pin_move | close | 1-3k bets | 198-162 | 55.0 | 2.0 | -0.2 |  |
| money_level+pin_value | close | 1-3k bets | 147-119 | 55.3 | 5.0 | 3.1 |  |
| money_moving+pin_move | close | 1-3k bets | 219-213 | 50.7 | 3.4 | 1.3 |  |
| money_moving+pin_value | close | 1-3k bets | 126-122 | 50.8 | 2.2 | -0.8 |  |
| pin_move+pin_value | close | 1-3k bets | 121-110 | 52.4 | 2.4 | -1.2 |  |
| pin_move+sharp_gap | close | 1-3k bets | 216-217 | 49.9 | 2.7 | -0.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 125-125 | 50.0 | 1.3 | -2.3 |  |
| follow_move+money_delta | close | 1-3k bets | 112-144 | 43.8 | 0.5 | -9.4 |  |
| money_delta+pin_move | close | 1-3k bets | 79-83 | 48.8 | 5.2 | -3.3 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 62-105 | 37.1 | -3.4 | -19.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 154-198 | 43.8 | 2.1 | -2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 111-165 | 40.2 | -0.4 | -6.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 153-192 | 44.3 | 2.6 | -1.2 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 90-147 | 38.0 | -1.7 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 110-167 | 39.7 | -1.0 | -7.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 154-198 | 43.8 | 2.1 | -2.6 |  |
| money_delta+money_level | close | 1-3k bets | 52-44 | 54.2 | 7.1 | 6.2 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-26 | 27.8 | -10.0 | -41.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 14-17 | 45.2 | 6.9 | -6.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 77-110 | 41.2 | 0.2 | -11.9 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-16 | 38.5 | -1.2 | -16.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 29-20 | 59.2 | 13.2 | 15.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 103-128 | 44.6 | 3.5 | -2.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 103-133 | 43.6 | 2.7 | -4.3 |  |
| money_level+rlm_ratio | close | 1-3k bets | 49-40 | 55.1 | 8.9 | 7.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 17-21 | 44.7 | 5.1 | 1.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 87-97 | 47.3 | 5.9 | 5.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 53-75 | 41.4 | 1.5 | -16.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 100-106 | 48.5 | 6.1 | 4.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 91-91 | 50.0 | 7.1 | 8.7 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 51-77 | 39.8 | 0.3 | -3.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 87-97 | 47.3 | 5.9 | 5.6 |  |
| money_delta+pin_value | close | 1-3k bets | 44-30 | 59.5 | 12.8 | 20.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 25-29 | 46.3 | -2.0 | 7.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 23-19 | 54.8 | 6.9 | 4.6 |  |
| pin_rlm+pin_value | close | 1-3k bets | 22-27 | 44.9 | -0.9 | -13.9 |  |
| money_level+money_moving | close | 3k+ bets | 155-178 | 46.5 | -5.9 | -14.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 150-178 | 45.7 | -6.5 | -15.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 270-342 | 44.1 | -3.5 | -12.6 |  |
| follow_move+money_delta | close | 3k+ bets | 43-68 | 38.7 | -3.9 | -18.3 |  |
| follow_move+money_level | close | 3k+ bets | 128-129 | 49.8 | -6.2 | -15.7 |  |
| follow_move+money_moving | close | 3k+ bets | 132-181 | 42.2 | -5.9 | -18.6 |  |
| follow_move+pin_move | close | 3k+ bets | 140-153 | 47.8 | -2.0 | -7.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 40-53 | 43.0 | 1.8 | -7.4 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 58-94 | 38.2 | -3.5 | -18.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 129-181 | 41.6 | -6.0 | -18.3 |  |
| money_delta+money_level | close | 3k+ bets | 22-31 | 41.5 | -5.0 | -17.4 |  |
| money_delta+money_moving | close | 3k+ bets | 84-98 | 46.2 | 3.2 | 0.0 |  |
| money_delta+pin_move | close | 3k+ bets | 31-45 | 40.8 | -4.6 | -10.8 |  |
| money_delta+pin_rlm | close | 3k+ bets | 27-32 | 45.8 | 4.5 | 6.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 29-43 | 40.3 | -0.3 | -12.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 84-98 | 46.2 | 3.2 | 0.0 |  |
| money_level+pin_move | close | 3k+ bets | 77-91 | 45.8 | -8.9 | -18.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 7-13 | 35.0 | -10.1 | -31.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 10-20 | 33.3 | -12.2 | -35.3 |  |
| money_moving+pin_move | close | 3k+ bets | 90-123 | 42.3 | -6.1 | -15.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 47-65 | 42.0 | 1.2 | -6.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 56-93 | 37.6 | -4.0 | -20.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 44-56 | 44.0 | 1.5 | -3.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 37-51 | 42.0 | -0.6 | -12.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 88-124 | 41.5 | -6.5 | -15.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 40-53 | 43.0 | 1.8 | -7.4 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 48-67 | 41.7 | 0.9 | -6.9 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 58-94 | 38.2 | -3.5 | -18.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 73-57 | 56.2 | -5.0 | -9.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 45-54 | 45.5 | -7.0 | -13.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 43-55 | 43.9 | -8.0 | -15.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 94-125 | 42.9 | 1.3 | -6.8 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 53-68 | 43.8 | 1.7 | -4.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 30-44 | 40.5 | 0.4 | -11.0 |  |
| money_level+pin_value | close | 3k+ bets | 43-64 | 40.2 | -10.5 | -24.5 |  |
| money_moving+pin_value | close | 3k+ bets | 48-65 | 42.5 | -6.7 | -16.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 48-66 | 42.1 | -7.3 | -17.4 |  |
| consensus_gap+follow_move | close | 3k+ bets | 41-35 | 53.9 | -4.5 | -11.4 |  |
| consensus_gap+pin_value | close | 3k+ bets | 30-34 | 46.9 | -2.0 | -6.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 54-83 | 39.4 | -2.3 | -16.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 55-83 | 39.9 | -1.7 | -15.3 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 28-40 | 41.2 | 1.5 | -8.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 43-69 | 38.4 | -1.9 | -16.2 |  |
| pin_move+pin_value | close | 3k+ bets | 53-59 | 47.3 | -2.6 | -10.6 |  |
| follow_move+pin_value | close | 3k+ bets | 37-42 | 46.8 | -2.8 | -11.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 16-10 | 61.5 | 19.8 | 35.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 33-31 | 51.6 | -4.5 | -9.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-12 | 42.9 | -1.6 | -18.9 |  |
| money_delta+pin_value | close | 3k+ bets | 26-27 | 49.1 | 0.6 | -0.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-17 | 41.4 | -7.1 | -21.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -3.5 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-7 | 46.2 | 3.9 | -12.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 13-10 | 56.5 | 7.4 | 7.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 10-10 | 50.0 | 2.4 | -4.6 |  |
| consensus_gap+money_level | close | <1k bets | 49-20 | 71.0 | 8.8 | 3.6 |  |
| consensus_gap+money_moving | close | <1k bets | 27-22 | 55.1 | 1.8 | 8.5 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | -0.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-23 | 54.0 | 1.2 | 7.1 |  |
| follow_move+pin_move | close | <1k bets | 65-61 | 51.6 | 1.7 | 11.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.5 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 113-82 | 57.9 | 4.5 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 34-32 | 51.5 | 1.4 | -3.0 |  |
| money_level+sharp_gap | close | <1k bets | 115-84 | 57.8 | 4.2 | -3.0 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.1 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 170-163 | 51.1 | 2.8 | 3.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-22 | 53.2 | 8.5 | 44.8 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.3 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 89-69 | 56.3 | 8.1 | 14.8 |  |
| follow_move+sharp_gap | close | <1k bets | 87-69 | 55.8 | 7.5 | 13.9 |  |
| money_level+pin_move | close | <1k bets | 47-42 | 52.8 | -0.5 | -4.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-32 | 52.9 | 11.5 | 33.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-31 | 53.0 | 11.5 | 34.5 |  |
| follow_move+money_delta | close | <1k bets | 25-36 | 41.0 | -2.7 | 2.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.5 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 14.0 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.3 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 35-52 | 40.2 | -0.7 | 17.4 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.4 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.4 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.8 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-24 | 41.5 | 0.9 | 15.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-26 | 40.9 | -0.4 | 11.7 |  |
| money_delta+sharp_gap | close | <1k bets | 35-52 | 40.2 | -0.7 | 17.4 |  |
| money_moving+pin_move | close | <1k bets | 45-45 | 50.0 | 2.3 | 16.9 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 2.0 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.3 | 21.0 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.3 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.4 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 4.9 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 45-45 | 50.0 | 2.3 | 16.9 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 13.2 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 13.8 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.5 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 2.0 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.5 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.8 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-29 | 51.7 | 11.0 | 35.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-42 | 49.4 | 7.3 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 20-6 | 76.9 | 16.8 | 19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -3.4 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 91-49 | 65.0 | 7.7 | 5.2 |  |
| money_delta+money_level | close | <1k bets | 6-11 | 35.3 | -9.8 | -28.8 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.2 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.4 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.2 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.7 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.4 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 53.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 99-109 | 47.6 | 3.7 | 6.0 |  |
| money_delta+sharp_gap | close | pin $1-2k | 99-109 | 47.6 | 3.7 | 6.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 350-379 | 48.0 | -0.0 | -2.9 |  |
| consensus_gap+follow_move | close | pin $1-2k | 43-23 | 65.2 | 10.7 | 12.6 |  |
| consensus_gap+money_level | close | pin $1-2k | 72-49 | 59.5 | 2.4 | -2.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 41-43 | 48.8 | -0.3 | 13.4 |  |
| consensus_gap+pin_move | close | pin $1-2k | 39-31 | 55.7 | 3.6 | 6.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 51-54 | 48.6 | -0.1 | 2.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 41-43 | 48.8 | -0.3 | 13.8 |  |
| follow_move+money_level | close | pin $1-2k | 173-141 | 55.1 | 1.3 | -2.6 |  |
| follow_move+money_moving | close | pin $1-2k | 198-191 | 50.9 | 2.8 | 2.3 |  |
| follow_move+pin_move | close | pin $1-2k | 225-231 | 49.3 | -0.2 | -1.6 |  |
| follow_move+pin_value | close | pin $1-2k | 79-70 | 53.0 | 3.1 | 0.4 |  |
| follow_move+sharp_gap | close | pin $1-2k | 199-193 | 50.8 | 2.6 | 2.1 |  |
| money_level+money_moving | close | pin $1-2k | 205-209 | 49.5 | -1.6 | -8.9 |  |
| money_level+pin_move | close | pin $1-2k | 140-139 | 50.2 | -2.2 | -8.1 |  |
| money_level+pin_value | close | pin $1-2k | 110-101 | 52.1 | 2.0 | -2.8 |  |
| money_level+sharp_gap | close | pin $1-2k | 202-210 | 49.0 | -1.9 | -9.5 |  |
| money_moving+pin_move | close | pin $1-2k | 163-166 | 49.5 | 1.0 | 1.5 |  |
| money_moving+pin_value | close | pin $1-2k | 93-92 | 50.3 | 1.3 | 1.5 |  |
| pin_move+pin_value | close | pin $1-2k | 91-95 | 48.9 | -1.3 | -7.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 163-172 | 48.7 | 0.4 | -0.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 92-91 | 50.3 | 1.3 | 1.6 |  |
| follow_move+money_delta | close | pin $1-2k | 73-84 | 46.5 | 1.2 | -3.6 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 117-144 | 44.8 | 0.4 | -2.7 |  |
| money_delta+pin_move | close | pin $1-2k | 60-59 | 50.4 | 4.8 | 5.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 41-59 | 41.0 | -2.4 | -10.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 82-96 | 46.1 | 0.6 | 3.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 73-77 | 48.7 | 4.0 | 10.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 102-104 | 49.5 | 5.1 | 8.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 81-82 | 49.7 | 4.5 | 11.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 76-72 | 51.4 | 5.8 | 15.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 47-58 | 44.8 | 1.1 | 9.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 73-77 | 48.7 | 4.0 | 10.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 81-94 | 46.3 | 2.1 | 3.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 62-74 | 45.6 | 2.3 | 6.9 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 76-85 | 47.2 | 3.1 | 7.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 102-104 | 49.5 | 5.1 | 8.3 |  |
| money_delta+money_level | close | pin $1-2k | 30-28 | 51.7 | 4.6 | 0.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 44-51 | 46.3 | 3.3 | -0.3 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 51-59 | 46.4 | 2.9 | -0.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 17-18 | 48.6 | 3.0 | -4.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 27-23 | 54.0 | 7.9 | 4.8 |  |
| money_moving+pin_rlm | close | pin $1-2k | 80-89 | 47.3 | 2.9 | 6.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 101-100 | 50.2 | 5.7 | 10.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 77-85 | 47.5 | 3.6 | 7.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-9 | 47.1 | 5.1 | -7.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-30 | 42.3 | -6.4 | -18.3 |  |
| money_delta+pin_value | close | pin $1-2k | 36-25 | 59.0 | 11.5 | 27.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 14-6 | 70.0 | 28.7 | 121.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 8-5 | 61.5 | 19.3 | 21.5 |  |
| pin_rlm+pin_value | close | pin $1-2k | 20-18 | 52.6 | 4.4 | 1.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 20-16 | 55.6 | 7.5 | 6.6 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-5 | 54.5 | 9.9 | 9.3 |  |
| follow_move+pin_move | close | pin $2k+ | 214-205 | 51.1 | 2.1 | 1.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 105-63 | 62.5 | -1.9 | -4.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 103-138 | 42.7 | 5.4 | 6.5 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 75-94 | 44.4 | 6.1 | 6.6 |  |
| money_level+money_moving | close | pin $2k+ | 207-214 | 49.2 | -3.7 | -10.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 203-216 | 48.4 | -4.3 | -11.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 312-393 | 44.3 | -1.9 | -8.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 49-42 | 53.8 | 6.3 | 9.8 |  |
| follow_move+money_level | close | pin $2k+ | 166-129 | 56.3 | -2.7 | -8.0 |  |
| follow_move+money_moving | close | pin $2k+ | 148-185 | 44.4 | -1.5 | -8.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 142-183 | 43.7 | -2.0 | -8.6 |  |
| money_level+pin_move | close | pin $2k+ | 132-105 | 55.7 | -0.7 | -3.2 |  |
| money_moving+pin_move | close | pin $2k+ | 137-160 | 46.1 | 0.1 | -3.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 135-160 | 45.8 | -0.1 | -4.0 |  |
| money_delta+money_level | close | pin $2k+ | 26-27 | 49.1 | 3.5 | -0.2 |  |
| money_delta+money_moving | close | pin $2k+ | 83-126 | 39.7 | 1.1 | -6.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 83-125 | 39.9 | 1.2 | -5.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 53-62 | 46.1 | -6.2 | -11.7 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 52-63 | 45.2 | -6.7 | -11.9 |  |
| money_level+pin_value | close | pin $2k+ | 58-64 | 47.5 | -3.2 | -11.5 |  |
| money_moving+pin_value | close | pin $2k+ | 64-78 | 45.1 | -2.9 | -10.5 |  |
| pin_value+sharp_gap | close | pin $2k+ | 64-81 | 44.1 | -4.1 | -12.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-17 | 34.6 | -4.3 | -27.4 |  |
| money_level+pin_rlm | close | pin $2k+ | 17-15 | 53.1 | 8.3 | 2.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 65-105 | 38.2 | 3.0 | -4.7 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 65-107 | 37.8 | 2.5 | -5.8 |  |
| follow_move+money_delta | close | pin $2k+ | 46-72 | 39.0 | -0.4 | -11.9 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 60-95 | 38.7 | 2.9 | -4.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 29-52 | 35.8 | -0.0 | -12.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 60-94 | 39.0 | 3.2 | -4.0 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 60-95 | 38.7 | 2.9 | -4.6 |  |
| money_level+rlm_ratio | close | pin $2k+ | 18-21 | 46.2 | 2.5 | -8.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 51-30 | 63.0 | 1.7 | 2.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 49-34 | 59.0 | 3.7 | 8.6 |  |
| follow_move+pin_value | close | pin $2k+ | 43-33 | 56.6 | 6.8 | 19.2 |  |
| pin_move+pin_value | close | pin $2k+ | 67-61 | 52.3 | 2.6 | -1.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 53-73 | 42.1 | 7.0 | 5.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 53-73 | 42.1 | 7.0 | 5.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-12 | 50.0 | 2.8 | 35.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 51-82 | 38.3 | 3.4 | -2.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 50-81 | 38.2 | 3.0 | -2.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 28-53 | 34.6 | -1.6 | -15.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 38-69 | 35.5 | 2.8 | -3.1 |  |
| money_delta+pin_move | close | pin $2k+ | 44-68 | 39.3 | -1.8 | -10.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 32-60 | 34.8 | -0.4 | -12.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 58-75 | 43.6 | 6.9 | 6.4 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 51-64 | 44.3 | 7.3 | 5.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 37-59 | 38.5 | 5.6 | 4.9 |  |
| consensus_gap+money_delta | close | pin $2k+ | 12-15 | 44.4 | 4.6 | 1.9 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | -1.2 | -15.1 |  |
| money_delta+pin_value | close | pin $2k+ | 27-29 | 48.2 | 2.2 | 4.0 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-6 | 50.0 | 11.7 | 8.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 9-7 | 56.2 | 10.2 | 6.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 13-15 | 46.4 | 2.2 | -12.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 12-9 | 57.1 | 8.0 | 8.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 13-16 | 44.8 | -5.5 | -15.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 14-21 | 40.0 | -8.9 | -23.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 21-21 | 50.0 | 0.4 | -5.3 |  |
| follow_move+money_level | close | pin limit <$1k | 58-63 | 47.9 | -2.4 | -9.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 72-72 | 50.0 | 0.2 | -4.2 |  |
| follow_move+pin_value | close | pin limit <$1k | 38-31 | 55.1 | 4.9 | 4.7 |  |
| money_level+money_moving | close | pin limit <$1k | 64-67 | 48.9 | -1.3 | -7.1 |  |
| money_level+pin_value | close | pin limit <$1k | 56-51 | 52.3 | 2.0 | -1.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 49-43 | 53.3 | 3.4 | 1.3 |  |
| follow_move+pin_move | close | pin limit <$1k | 60-70 | 46.2 | -3.7 | -11.6 |  |
| money_level+pin_move | close | pin limit <$1k | 50-54 | 48.1 | -2.1 | -8.6 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 122-117 | 51.0 | 1.3 | -2.4 |  |
| pin_move+pin_value | close | pin limit <$1k | 43-41 | 51.2 | 1.1 | -2.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 51-45 | 53.1 | 3.6 | 2.5 |  |
| money_moving+pin_move | close | pin limit <$1k | 54-58 | 48.2 | -1.5 | -7.7 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 6-4 | 60.0 | 12.3 | 15.5 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 12-13 | 48.0 | -1.3 | -8.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.6 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.4 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 3.7 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 14-22 | 38.9 | -10.0 | -25.9 |  |
| follow_move+money_delta | close | pin limit <$1k | 22-24 | 47.8 | -1.4 | -7.9 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 19-23 | 45.2 | -4.0 | -13.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 40-35 | 53.3 | 3.9 | 2.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 71-71 | 50.0 | 0.2 | -4.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 37-35 | 51.4 | 2.0 | -1.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 15-22 | 40.5 | -8.6 | -22.0 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 12-16 | 42.9 | -6.1 | -17.2 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 16-9 | 64.0 | 15.1 | 23.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 18-20 | 47.4 | -1.8 | -8.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 37-35 | 51.4 | 2.0 | -1.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 27-27 | 50.0 | 0.7 | -3.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 32-24 | 57.1 | 7.8 | 10.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 39-34 | 53.4 | 4.0 | 2.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 27-27 | 50.0 | 0.7 | -3.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 22-25 | 46.8 | -2.5 | -9.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 19-25 | 43.2 | -6.1 | -16.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 51-57 | 47.2 | -2.5 | -9.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 10-13 | 43.5 | -5.3 | -15.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 19-23 | 45.2 | -4.0 | -13.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 27-27 | 50.0 | 0.7 | -3.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 28-21 | 57.1 | 7.9 | 10.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 32-24 | 57.1 | 7.8 | 10.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 40-35 | 53.3 | 3.9 | 2.6 |  |
| money_delta+pin_value | close | pin limit <$1k | 18-7 | 72.0 | 22.3 | 37.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 13-8 | 61.9 | 12.2 | 18.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 9-8 | 52.9 | 3.2 | 1.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 48-45 | 51.6 | 1.8 | -1.9 |  |
| money_level+sharp_gap | close | pin limit <$1k | 60-66 | 47.6 | -2.5 | -9.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-7 | 50.0 | 0.3 | -4.3 |  |
| money_delta+money_level | close | pin limit <$1k | 3-14 | 17.6 | -32.0 | -65.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-8 | 42.9 | -6.9 | -17.9 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-12 | 40.0 | -9.8 | -23.2 |  |
| rlm_quiet | early | <1k bets | 37-48 | 43.5 | 5.4 | 21.7 | 0.59 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.6 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.3 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-24 | 40.0 | -10.8 | -21.0 | 0.17 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.6 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-16 | 38.5 | -11.5 | -26.2 | 0.39 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 8.2 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.2 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 668-597 | 52.8 | 2.9 | 0.4 | 0.08 |
| follow_move | early | pin $1-2k | 22-23 | 48.9 | 3.1 | 1.1 | -0.51 |
| follow_move | early | pin limit <$1k | 25-26 | 49.0 | -0.3 | -4.2 | -0.19 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.8 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| money_level | early | <1k bets | 112-81 | 58.0 | -0.5 | -8.4 | -0.3 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.7 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 11.0 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 91-80 | 53.2 | 3.5 | 11.2 | 0.16 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.7 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.2 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 73-55 | 57.0 | 7.8 | 23.2 | 0.38 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 35.9 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-35 | 47.8 | -2.2 | -9.8 | 0.1 |
| pin_value | early | pin $1-2k | 9-15 | 37.5 | -12.0 | -29.8 | 0.32 |
| pin_value | early | pin limit <$1k | 24-21 | 53.3 | 3.2 | 1.0 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | -3.0 |
| consensus_gap | early | <1k bets | 348-317 | 52.3 | 0.0 | -4.9 | 0.47 |
| consensus_gap | early | pin $1-2k | 17-12 | 58.6 | 4.3 | 6.9 | 0.17 |
| consensus_gap | early | pin limit <$1k | 11-9 | 55.0 | 4.8 | 4.1 | 0.03 |
| follow_move+money_level | early | <1k bets | 46-23 | 66.7 | 7.4 | -0.8 | 0.12 |
| follow_move+sharp_gap | early | <1k bets | 41-32 | 56.2 | 7.8 | 29.7 | 0.48 |
| money_level+sharp_gap | early | <1k bets | 63-44 | 58.9 | 2.8 | -3.6 | -0.14 |
| follow_move+money_moving | early | <1k bets | 34-26 | 56.7 | 8.0 | 38.4 | 0.56 |
| money_level+money_moving | early | <1k bets | 38-21 | 64.4 | 8.4 | 6.0 | 0.24 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | -0.5 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 37-48 | 43.5 | 5.4 | 21.7 | 0.59 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.8 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.9 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 14-17 | 45.2 | 6.5 | 64.4 | 0.49 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.8 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 57-36 | 61.3 | 5.4 | 13.5 | 1.12 |
| money_moving+rlm_quiet | early | <1k bets | 15-16 | 48.4 | 7.8 | 70.3 | 0.71 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 17.2 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 48-35 | 57.8 | 10.5 | 39.5 | 0.55 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 11.7 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.1 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.2 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.8 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.4 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.6 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 8.2 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.4 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 8.2 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.2 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-9 | 60.9 | 12.4 | 14.2 | -0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.0 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.6 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.8 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.0 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.8 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.4 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.2 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.2 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.2 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.9 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 37.1 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.2 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -29.5 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -29.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.2 | -63.3 | 0.4 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.6 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -46.5 | 0.23 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -70.5 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.5 | -43.4 | -0.4 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.7 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -57.2 | 0.38 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.7 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 5-3 | 62.5 | 14.7 | 15.5 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -29.3 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.8 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -70.5 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -70.5 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.9 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.1 | -31.3 | 0.13 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 17.7 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 14.8 | 27.3 | -1.95 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 1-1 | 50.0 | 0.0 | 7.0 | -1.15 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -70.5 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.0 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 2-1 | 66.7 | 4.0 | 16.7 | 0.3 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.5 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.5 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.8 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 11.2 | 13.6 | -0.1 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.8 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.3 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.7 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.2 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.4 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.0 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.1 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.2 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.3 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.6 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.4 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 20.0 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.2 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.4 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.2 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -43.4 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -29.5 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 0.0 |
