# CBB scorecard

Generated 2026-12-07 23:20 UTC. 1486 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 787 on or after it (forward).**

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
sample ran **47.1% favourites** (n=1483) and **50.1% overs** (n=1486) and **71.3% moneyline favourites** (n=1333).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=787 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 36-49 | 42.4 | 38.5 | 3.8 | +16.48 | 19.4 | 0.62 | 44.7 | DROP: below break-even |
| pin_move | both | 16-27 | 37.2 | 51.0 | -13.8 | -11.41 | -26.5 | 0.38 | 46.5 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 36.8 | 7.7 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 721-648 | 52.7 | 49.7 | 3.0 | +4.18 | 0.3 | 0.06 | 38.5 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 39.8 | 3.4 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 113-80 | 58.5 | 58.1 | 0.4 | -14.19 | -7.4 | -0.35 | 35.2 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 90-80 | 52.9 | 49.6 | 3.3 | +18.35 | 10.8 | 0.12 | 42.4 | no edge shown yet |
| money_moving | both | 72-55 | 56.7 | 49.1 | 7.6 | +28.94 | 22.8 | 0.34 | 45.7 | no edge shown yet |
| pin_value | both | 33-36 | 47.8 | 49.8 | -1.9 | -6.71 | -9.7 | 0.11 | 39.1 | no edge shown yet |
| consensus_gap | both | 374-340 | 52.4 | 52.3 | 0.1 | -31.95 | -4.5 | 0.47 | 46.6 | no edge shown yet |
| follow_move+money_level | both | 45-23 | 66.2 | 58.7 | 7.4 | -1.32 | -1.9 | 0.03 | 38.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 39-32 | 54.9 | 48.1 | 6.9 | +19.97 | 28.1 | 0.42 | 43.7 | no edge shown yet |
| money_level+sharp_gap | both | 63-44 | 58.9 | 55.7 | 3.2 | -3.7 | -3.5 | -0.21 | 37.4 | no edge shown yet |
| follow_move+money_moving | both | 32-26 | 55.2 | 48.3 | 6.9 | +21.34 | 36.8 | 0.49 | 43.1 | no edge shown yet |
| money_level+money_moving | both | 38-21 | 64.4 | 55.6 | 8.8 | +3.69 | 6.3 | 0.11 | 40.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 37-22 | 62.7 | 62.7 | 0.0 | -2.88 | -4.9 | -0.39 | 32.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 36-49 | 42.4 | 38.5 | 3.8 | +16.48 | 19.4 | 0.62 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 39.8 | 3.4 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 37.8 | 8.4 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 13-17 | 43.3 | 38.7 | 4.6 | +19.01 | 63.4 | 0.54 | 46.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 39.8 | 3.4 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 57-36 | 61.3 | 55.1 | 6.2 | +13.32 | 14.3 | 0.99 | 54.8 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 14-16 | 46.7 | 40.7 | 6.0 | +20.85 | 69.5 | 0.77 | 46.7 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 38.3 | 16.7 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 47-35 | 57.3 | 47.2 | 10.1 | +31.95 | 39.0 | 0.48 | 47.6 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.3 | 11.9 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 24-21 | 53.3 | 55.2 | -1.9 | +1.85 | 4.1 | -0.09 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 4-7 | 36.4 | 44.7 | -8.4 | -3.01 | -27.4 | 1.05 | 72.7 | keep collecting (11/30) |
| follow_move+pin_move | both | 7-13 | 35.0 | 47.7 | -12.7 | -4.92 | -24.6 | 0.5 | 45.0 | keep collecting (20/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 38.0 | 22.0 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.9 | -14.9 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.8 | 7.7 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 38.0 | 22.0 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.8 | 7.7 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 8-7 | 53.3 | 50.0 | 3.3 | +0.32 | 2.1 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 4-3 | 57.1 | 55.7 | 1.5 | +0.36 | 5.2 | -0.3 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 14-9 | 60.9 | 48.3 | 12.6 | +3.27 | 14.2 | -0.07 | 34.8 | keep collecting (23/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.5 | -13.2 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.2 | 4.0 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-13 | 35.0 | 50.3 | -15.3 | -6.63 | -33.1 | 0.36 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.1 | 18.4 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.2 | -20.8 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.9 | 60.1 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 40.6 | -40.6 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.5 | 36.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 40.2 | 34.8 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.3 | 0.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 30.5 | -30.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 30.5 | -30.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.9 | -39.9 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 30.5 | -30.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 21-36 | 36.8 | 33.2 | 3.6 | +15.75 | 27.6 | 0.6 | 40.4 | DROP: below break-even |
| rlm_quiet | total | 15-13 | 53.6 | 49.3 | 4.3 | +0.72 | 2.6 | 0.64 | 53.6 | keep collecting (28/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.5 | -23.2 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 48.7 | -23.7 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-12 | 45.5 | 50.0 | -4.5 | -2.82 | -12.8 | 0.32 | 50.0 | keep collecting (22/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.5 | 2.8 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 49.3 | 17.4 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 276-225 | 55.1 | 48.7 | 6.4 | +17.44 | 3.5 | -0.12 | 39.3 | no edge shown yet |
| follow_move | spread | 187-181 | 50.8 | 50.5 | 0.3 | -6.92 | -1.9 | 0.03 | 31.5 | no edge shown yet |
| follow_move | total | 258-242 | 51.6 | 50.0 | 1.6 | -6.34 | -1.3 | 0.26 | 42.8 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 33.9 | 0.9 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 49.3 | 12.2 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 68-42 | 61.8 | 63.8 | -2.0 | -17.06 | -15.5 | -0.43 | 35.5 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-37 | 54.3 | 50.5 | 3.8 | +2.92 | 3.6 | -0.3 | 34.6 | no edge shown yet |
| sharp_gap | moneyline | 48-48 | 50.0 | 49.2 | 0.8 | +12.2 | 12.7 | -0.16 | 41.7 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 54.0 | -54.0 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 42-30 | 58.3 | 50.0 | 8.3 | +8.15 | 11.3 | 0.42 | 41.7 | no edge shown yet |
| money_moving | moneyline | 36-32 | 52.9 | 48.3 | 4.7 | +19.13 | 28.1 | 0.38 | 50.0 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 54.0 | -54.0 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 36-21 | 63.2 | 49.9 | 13.2 | +11.81 | 20.7 | 0.19 | 38.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.5 | -56.5 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-18 | 45.5 | 48.7 | -3.2 | -5.01 | -15.2 | 0.24 | 36.4 | no edge shown yet |
| pin_value | total | 18-15 | 54.5 | 50.2 | 4.3 | +1.3 | 3.9 | -0.27 | 36.4 | no edge shown yet |
| consensus_gap | moneyline | 176-177 | 49.9 | 55.0 | -5.2 | -44.09 | -12.5 | 0.47 | 47.3 | no edge shown yet |
| consensus_gap | spread | 82-59 | 58.2 | 48.8 | 9.3 | +11.6 | 8.2 | 0.33 | 41.1 | no edge shown yet |
| consensus_gap | total | 116-104 | 52.7 | 50.0 | 2.7 | +0.54 | 0.2 | 0.57 | 49.1 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 65.4 | -0.9 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-36 | 36.8 | 33.2 | 3.6 | +15.75 | 27.6 | 0.6 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-15 | 34.8 | 33.9 | 0.9 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-18 | 51.4 | 46.3 | 5.0 | +15.74 | 42.5 | -0.04 | 32.4 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-11 | 38.9 | 32.7 | 6.2 | +19.56 | 108.7 | 0.04 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 7-12 | 36.8 | 32.6 | 4.3 | +18.56 | 97.7 | 0.32 | 42.1 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 8-15 | 34.8 | 33.9 | 0.9 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 34-19 | 64.2 | 59.2 | 5.0 | +9.61 | 18.1 | 0.69 | 45.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | moneyline | 10-6 | 62.5 | 54.9 | 7.6 | +7.95 | 49.7 | 1.19 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 18-14 | 56.2 | 57.3 | -1.1 | +3.48 | 10.9 | -0.16 | 40.6 | no edge shown yet |
| money_level+money_moving | moneyline | 19-11 | 63.3 | 60.4 | 2.9 | -3.54 | -11.8 | 0.26 | 43.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 35-25 | 58.3 | 59.8 | -1.4 | -10.08 | -16.8 | -0.5 | 35.0 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 22-22 | 50.0 | 44.7 | 5.3 | +22.22 | 50.5 | 0.57 | 54.5 | no edge shown yet |
| follow_move+money_level | moneyline | 27-11 | 71.1 | 65.4 | 5.7 | -5.72 | -15.1 | -0.31 | 28.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 18-15 | 54.5 | 47.0 | 7.5 | +19.57 | 59.3 | 0.31 | 39.4 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 36.3 | 3.7 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 33.3 | 16.7 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.5 | -69.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.5 | -69.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.5 | -69.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 38.3 | -18.3 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.5 | -43.5 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.5 | 2.8 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.5 | 2.8 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.5 | -30.5 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.5 | 36.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.5 | 36.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.5 | 36.2 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 40.2 | 34.8 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 40.2 | -15.2 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 30.5 | -30.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 30.5 | -30.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 30.5 | -30.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 30.5 | -30.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 69.5 | -69.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 1-1 | 50.0 | 69.5 | -19.5 | -0.33 | -16.6 | 0.45 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 30.5 | 69.5 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.5 | -30.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.5 | -30.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 30.5 | -30.5 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 54.0 | -54.0 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 1-5 | 16.7 | 47.3 | -30.7 | -4.17 | -69.5 | 0.5 | 33.3 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 47.6 | 22.4 | +2.91 | 29.1 | 0.1 | 30.0 | keep collecting (10/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.2 | -29.2 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.2 | -9.2 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.0 | 54.0 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 54.0 | -54.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.3 | 10.4 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 20-13 | 60.6 | 49.9 | 10.8 | +5.23 | 15.8 | 0.79 | 54.5 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.4 | 10.4 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 14-10 | 58.3 | 49.7 | 8.6 | +2.77 | 11.6 | 0.54 | 45.8 | keep collecting (24/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.4 | 17.4 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 15-13 | 53.6 | 49.3 | 4.3 | +0.72 | 2.6 | 0.64 | 53.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 49.3 | 12.2 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.3 | 13.2 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 49.3 | 5.2 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 49.3 | 12.2 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 6-4 | 60.0 | 49.3 | 10.7 | +1.5 | 15.0 | 0.4 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.3 | 30.7 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 49.8 | -4.4 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 49.7 | 10.3 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.6 | 4.0 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 6-7 | 46.2 | 50.2 | -4.0 | -1.62 | -12.5 | 0.08 | 30.8 | keep collecting (13/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.3 | 0.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.3 | 0.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.3 | 17.4 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.3 | 0.7 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.3 | 17.4 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.3 | 10.7 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.1 | 13.6 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.2 | 16.4 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-5 | 58.3 | 50.3 | 8.0 | +1.37 | 11.4 | -0.58 | 33.3 | keep collecting (12/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 50.7 | -25.7 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.5 | 16.2 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.2 | -4.0 | -1.46 | -11.2 | 0.15 | 46.2 | keep collecting (13/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.7 | 21.7 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.6 | 50.4 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.3 | -0.3 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 50.7 | -50.7 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.3 | 0.7 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 49.3 | 50.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 325-452 | 41.8 | 42.0 | -0.1 | -42.01 | -5.4 |  |  | DROP: below break-even |
| pin_move | both | 620-613 | 50.3 | 49.3 | 0.9 | -3.93 | -0.3 |  |  | no edge shown yet |
| money_delta | both | 330-397 | 45.4 | 43.4 | 2.0 | -8.33 | -1.1 |  |  | DROP: below break-even |
| pin_rlm | both | 160-210 | 43.2 | 41.0 | 2.2 | -1.05 | -0.3 |  |  | DROP: below break-even |
| follow_move | both | 949-961 | 49.7 | 49.5 | 0.2 | -90.06 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 234-304 | 43.5 | 41.8 | 1.7 | -9.26 | -1.7 |  |  | DROP: below break-even |
| money_level | both | 1214-968 | 55.6 | 55.2 | 0.4 | -125.08 | -5.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 973-1106 | 46.8 | 47.8 | -1.0 | -157.44 | -7.6 |  |  | DROP: below break-even |
| money_moving | both | 986-1098 | 47.3 | 48.0 | -0.7 | -143.25 | -6.9 |  |  | DROP: below break-even |
| pin_value | both | 425-393 | 52.0 | 49.4 | 2.5 | +16.12 | 2.0 |  |  | no edge shown yet |
| consensus_gap | both | 367-291 | 55.8 | 54.3 | 1.5 | -12.49 | -1.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 455-462 | 49.6 | 49.2 | 0.4 | -12.35 | -1.3 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 246-322 | 43.3 | 42.1 | 1.2 | -11.5 | -2.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 246-320 | 43.5 | 42.1 | 1.4 | -9.5 | -1.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 959-1082 | 47.0 | 47.8 | -0.8 | -142.58 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 255-144 | 63.9 | 60.6 | 3.3 | -2.7 | -0.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 325-452 | 41.8 | 42.0 | -0.1 | -42.01 | -5.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 167-201 | 45.4 | 43.0 | 2.4 | +13.74 | 3.7 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 117-82 | 58.8 | 55.1 | 3.7 | -0.67 | -0.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 475-375 | 55.9 | 55.6 | 0.3 | -45.71 | -5.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 622-571 | 52.1 | 52.5 | -0.3 | -83.21 | -7.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 611-572 | 51.6 | 52.4 | -0.7 | -89.31 | -7.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 144-144 | 50.0 | 51.5 | -1.5 | -15.54 | -5.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 94-71 | 57.0 | 52.8 | 4.2 | +12.11 | 7.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 108-102 | 51.4 | 48.7 | 2.8 | +11.1 | 5.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 143-148 | 49.1 | 51.1 | -2.0 | -18.42 | -6.3 |  |  | no edge shown yet |
| follow_move+money_moving | both | 496-552 | 47.3 | 47.6 | -0.3 | -51.78 | -4.9 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 151-120 | 55.7 | 50.2 | 5.5 | +24.45 | 9.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 490-553 | 47.0 | 47.5 | -0.5 | -53.6 | -5.1 |  |  | DROP: below break-even |
| money_level+pin_move | both | 293-264 | 52.6 | 53.5 | -0.9 | -29.84 | -5.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 206-196 | 51.2 | 50.4 | 0.8 | -16.78 | -4.2 |  |  | no edge shown yet |
| money_moving+pin_move | both | 322-353 | 47.7 | 47.6 | 0.1 | -13.74 | -2.0 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 192-189 | 50.4 | 48.9 | 1.5 | -1.64 | -0.4 |  |  | no edge shown yet |
| pin_move+pin_value | both | 188-178 | 51.4 | 50.1 | 1.2 | -11.0 | -3.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 317-358 | 47.0 | 47.4 | -0.4 | -21.16 | -3.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 190-193 | 49.6 | 49.0 | 0.6 | -7.46 | -1.9 |  |  | no edge shown yet |
| follow_move+money_delta | both | 168-223 | 43.0 | 43.3 | -0.3 | -29.72 | -7.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 111-137 | 44.8 | 44.2 | 0.6 | -9.28 | -3.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 100-156 | 39.1 | 40.7 | -1.7 | -26.44 | -10.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 234-304 | 43.5 | 41.8 | 1.7 | -9.26 | -1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 186-257 | 42.0 | 41.2 | 0.8 | -8.37 | -1.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 231-297 | 43.8 | 41.8 | 2.0 | -5.84 | -1.1 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 151-222 | 40.5 | 40.0 | 0.5 | -6.37 | -1.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 185-258 | 41.8 | 41.2 | 0.6 | -10.18 | -2.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 234-304 | 43.5 | 41.8 | 1.7 | -9.26 | -1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 72-77 | 48.3 | 46.7 | 1.6 | -6.46 | -4.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-34 | 38.2 | 41.3 | -3.1 | -13.13 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 22-21 | 51.2 | 41.0 | 10.1 | +1.09 | 2.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 114-160 | 41.6 | 41.0 | 0.6 | -17.11 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-22 | 43.6 | 41.8 | 1.8 | -4.18 | -10.7 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 37-37 | 50.0 | 46.3 | 3.7 | -2.04 | -2.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 159-203 | 43.9 | 41.1 | 2.8 | +5.0 | 1.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 160-210 | 43.2 | 41.0 | 2.2 | -1.05 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 62-66 | 48.4 | 46.0 | 2.4 | -7.24 | -5.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 33-32 | 50.8 | 40.8 | 10.0 | +18.0 | 27.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 135-160 | 45.8 | 41.4 | 4.4 | +19.46 | 6.6 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 82-118 | 41.0 | 40.4 | 0.6 | -14.02 | -7.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 153-169 | 47.5 | 42.4 | 5.1 | +26.5 | 8.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 136-149 | 47.7 | 42.8 | 4.9 | +24.26 | 8.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 88-122 | 41.9 | 39.5 | 2.4 | +12.58 | 6.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 135-160 | 45.8 | 41.4 | 4.4 | +19.46 | 6.6 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 71-50 | 58.7 | 47.2 | 11.5 | +28.18 | 23.3 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 47-43 | 52.2 | 49.1 | 3.2 | +9.78 | 10.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 36-26 | 58.1 | 48.7 | 9.3 | +6.82 | 11.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 37-35 | 51.4 | 47.3 | 4.0 | -1.28 | -1.8 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 102-227 | 31.0 | 31.0 | 0.0 | -23.58 | -7.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 66-60 | 52.4 | 51.7 | 0.7 | +1.44 | 1.1 |  |  | no edge shown yet |
| rlm_quiet | total | 157-165 | 48.8 | 49.4 | -0.6 | -19.87 | -6.2 |  |  | no edge shown yet |
| pin_move | moneyline | 164-167 | 49.5 | 46.8 | 2.8 | +26.15 | 7.9 |  |  | no edge shown yet |
| pin_move | spread | 228-212 | 51.8 | 50.7 | 1.1 | -4.01 | -0.9 |  |  | no edge shown yet |
| pin_move | total | 228-234 | 49.4 | 49.9 | -0.5 | -26.07 | -5.6 |  |  | no edge shown yet |
| money_delta | moneyline | 84-178 | 32.1 | 32.1 | -0.1 | -14.37 | -5.5 |  |  | DROP: below break-even |
| money_delta | spread | 91-93 | 49.5 | 50.4 | -0.9 | -10.25 | -5.6 |  |  | no edge shown yet |
| money_delta | total | 155-126 | 55.2 | 49.4 | 5.7 | +16.29 | 5.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 52-124 | 29.5 | 31.6 | -2.1 | -14.05 | -8.0 |  |  | DROP: below break-even |
| pin_rlm | spread | 27-19 | 58.7 | 50.0 | 8.7 | +5.46 | 11.9 |  |  | no edge shown yet |
| pin_rlm | total | 81-67 | 54.7 | 49.4 | 5.4 | +7.54 | 5.1 |  |  | no edge shown yet |
| follow_move | moneyline | 329-352 | 48.3 | 48.1 | 0.2 | -49.22 | -7.2 |  |  | DROP: below break-even |
| follow_move | spread | 280-267 | 51.2 | 50.6 | 0.6 | -9.43 | -1.7 |  |  | no edge shown yet |
| follow_move | total | 340-342 | 49.9 | 49.9 | -0.0 | -31.41 | -4.6 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 69-162 | 29.9 | 31.3 | -1.5 | -18.55 | -8.0 |  |  | DROP: below break-even |
| rlm_ratio | spread | 34-30 | 53.1 | 50.3 | 2.9 | +0.98 | 1.5 |  |  | no edge shown yet |
| rlm_ratio | total | 131-112 | 53.9 | 49.4 | 4.5 | +8.31 | 3.4 |  |  | no edge shown yet |
| money_level | moneyline | 493-243 | 67.0 | 65.6 | 1.4 | -48.51 | -6.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 339-324 | 51.1 | 49.2 | 1.9 | -18.94 | -2.9 |  |  | no edge shown yet |
| money_level | total | 382-401 | 48.8 | 50.5 | -1.7 | -57.63 | -7.4 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 276-402 | 40.7 | 43.9 | -3.2 | -84.76 | -12.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 322-335 | 49.0 | 49.4 | -0.4 | -45.05 | -6.9 |  |  | DROP: below break-even |
| sharp_gap | total | 375-369 | 50.4 | 49.9 | 0.5 | -27.63 | -3.7 |  |  | no edge shown yet |
| money_moving | moneyline | 284-392 | 42.0 | 44.4 | -2.4 | -73.0 | -10.8 |  |  | DROP: below break-even |
| money_moving | spread | 322-335 | 49.0 | 49.4 | -0.4 | -45.05 | -6.9 |  |  | DROP: below break-even |
| money_moving | total | 380-371 | 50.6 | 49.9 | 0.7 | -25.2 | -3.4 |  |  | no edge shown yet |
| pin_value | moneyline | 19-39 | 32.8 | 39.9 | -7.2 | +11.09 | 19.1 |  |  | DROP: below break-even |
| pin_value | spread | 191-166 | 53.5 | 50.1 | 3.4 | -0.2 | -0.1 |  |  | no edge shown yet |
| pin_value | total | 215-188 | 53.3 | 50.1 | 3.2 | +5.23 | 1.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 205-155 | 56.9 | 57.9 | -1.0 | -18.72 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 69-62 | 52.7 | 49.5 | 3.1 | -2.61 | -2.0 |  |  | no edge shown yet |
| consensus_gap | total | 93-74 | 55.7 | 50.2 | 5.5 | +8.84 | 5.3 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 167-73 | 69.6 | 67.6 | 2.0 | -8.45 | -3.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 132-137 | 49.1 | 46.6 | 2.5 | +16.71 | 6.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 102-227 | 31.0 | 31.0 | 0.0 | -23.58 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 56-84 | 40.0 | 31.1 | 8.9 | +28.02 | 20.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 64-49 | 56.6 | 58.8 | -2.2 | -14.47 | -12.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 198-107 | 64.9 | 65.2 | -0.2 | -29.24 | -9.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 267-384 | 41.0 | 43.9 | -2.8 | -71.28 | -10.9 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 145-212 | 40.6 | 43.1 | -2.4 | -32.08 | -9.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 138-212 | 39.4 | 42.5 | -3.1 | -33.84 | -9.7 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 181-126 | 59.0 | 60.6 | -1.7 | -34.75 | -11.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 174-129 | 57.4 | 60.2 | -2.8 | -39.37 | -13.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 69-162 | 29.9 | 31.3 | -1.5 | -18.55 | -8.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 59-140 | 29.6 | 30.7 | -1.0 | -8.23 | -4.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 68-158 | 30.1 | 31.4 | -1.3 | -16.27 | -7.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 53-133 | 28.5 | 30.5 | -2.0 | -7.61 | -4.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 59-139 | 29.8 | 30.7 | -0.9 | -7.09 | -3.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 69-162 | 29.9 | 31.3 | -1.5 | -18.55 | -8.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 67-77 | 46.5 | 53.3 | -6.7 | -16.35 | -11.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-22 | 18.5 | 31.9 | -13.4 | -15.52 | -57.5 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 5-15 | 25.0 | 30.5 | -5.5 | -8.04 | -40.2 |  |  | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 66-80 | 45.2 | 52.4 | -7.2 | -18.24 | -12.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 32.7 | 0.7 | -3.94 | -21.9 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 9-14 | 39.1 | 39.0 | 0.2 | -4.66 | -20.3 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | moneyline | 52-119 | 30.4 | 31.6 | -1.2 | -9.05 | -5.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 52-124 | 29.5 | 31.6 | -2.1 | -14.05 | -8.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 10-16 | 38.5 | 39.5 | -1.0 | +11.17 | 43.0 |  |  | keep collecting (26/30) |
| money_level+rlm_ratio | moneyline | 12-23 | 34.3 | 36.1 | -1.8 | -9.77 | -27.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 42-24 | 63.6 | 56.5 | 7.1 | +13.37 | 20.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 80-54 | 59.7 | 64.0 | -4.3 | -11.87 | -8.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 12-23 | 34.3 | 32.7 | 1.6 | +8.27 | 23.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 48-106 | 31.2 | 33.0 | -1.9 | -22.87 | -14.9 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 45-89 | 33.6 | 31.7 | 1.9 | +7.77 | 5.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 76-166 | 31.4 | 31.8 | -0.4 | -10.78 | -4.5 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 29-54 | 34.9 | 32.8 | 2.1 | -1.17 | -1.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 29-76 | 27.6 | 32.0 | -4.4 | -20.72 | -19.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 36-87 | 29.3 | 30.8 | -1.5 | -16.58 | -13.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 38-96 | 28.4 | 32.0 | -3.6 | -22.96 | -17.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 76-165 | 31.5 | 31.8 | -0.3 | -9.78 | -4.1 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 71-104 | 40.6 | 40.8 | -0.2 | +7.64 | 4.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 45-83 | 35.2 | 31.7 | 3.4 | +13.5 | 10.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 39-70 | 35.8 | 31.9 | 3.8 | +14.38 | 13.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 68-107 | 38.9 | 40.1 | -1.2 | +4.0 | 2.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 35-75 | 31.8 | 30.5 | 1.3 | +10.88 | 9.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 45-89 | 33.6 | 31.7 | 1.9 | +7.77 | 5.8 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-5 | 44.4 | 47.8 | -3.4 | +8.32 | 92.4 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 2-3 | 40.0 | 30.5 | 9.5 | +8.98 | 179.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | moneyline | 17-20 | 45.9 | 37.9 | 8.1 | +0.7 | 1.9 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 6-10 | 37.5 | 59.8 | -22.3 | -6.36 | -39.8 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 6-13 | 31.6 | 44.9 | -13.3 | -7.39 | -38.9 |  |  | keep collecting (19/30) |
| money_delta+pin_value | moneyline | 5-12 | 29.4 | 30.5 | -1.1 | +6.98 | 41.1 |  |  | keep collecting (17/30) |
| money_moving+pin_value | moneyline | 8-20 | 28.6 | 37.5 | -8.9 | +4.63 | 16.5 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | moneyline | 8-22 | 26.7 | 39.6 | -12.9 | +2.63 | 8.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 30.5 | -19.4 | -6.62 | -73.6 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 1-2 | 33.3 | 30.5 | 2.8 | -0.62 | -20.7 |  |  | keep collecting (3/30) |
| follow_move+pin_move | spread | 151-144 | 51.2 | 50.8 | 0.4 | -5.2 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 322-335 | 49.0 | 49.4 | -0.4 | -45.05 | -6.9 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 66-60 | 52.4 | 51.7 | 0.7 | +1.44 | 1.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 249-248 | 50.1 | 49.1 | 1.0 | -24.22 | -4.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 249-248 | 50.1 | 49.1 | 1.0 | -24.22 | -4.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 35-38 | 47.9 | 52.1 | -4.2 | -5.42 | -7.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 49-46 | 51.6 | 49.8 | 1.8 | -3.72 | -3.9 |  |  | no edge shown yet |
| follow_move+money_level | spread | 125-108 | 53.6 | 50.1 | 3.5 | +6.3 | 2.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 132-125 | 51.4 | 50.3 | 1.1 | -4.62 | -1.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 132-125 | 51.4 | 50.3 | 1.1 | -4.62 | -1.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 109-92 | 54.2 | 50.1 | 4.1 | +6.35 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 114-108 | 51.4 | 50.1 | 1.2 | -5.29 | -2.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 114-108 | 51.4 | 50.1 | 1.2 | -5.29 | -2.4 |  |  | no edge shown yet |
| money_delta+money_level | spread | 28-25 | 52.8 | 49.5 | 3.4 | +0.21 | 0.4 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 57-60 | 48.7 | 50.1 | -1.4 | -8.46 | -7.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 57-60 | 48.7 | 50.1 | -1.4 | -8.46 | -7.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 31-30 | 50.8 | 49.0 | 1.8 | -3.43 | -5.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 28-32 | 46.7 | 49.3 | -2.7 | -7.93 | -13.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 28-32 | 46.7 | 49.3 | -2.7 | -7.93 | -13.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 86-77 | 52.8 | 49.3 | 3.5 | -2.87 | -1.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 82-85 | 49.1 | 49.5 | -0.4 | -14.1 | -8.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 82-85 | 49.1 | 49.5 | -0.4 | -14.1 | -8.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 39-41 | 48.8 | 51.1 | -2.4 | -5.25 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 34-30 | 53.1 | 50.3 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 12-12 | 50.0 | 50.7 | -0.7 | -1.01 | -4.2 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | spread | 34-30 | 53.1 | 50.3 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 34-30 | 53.1 | 50.3 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 58-38 | 60.4 | 50.8 | 9.6 | +12.98 | 13.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 85-72 | 54.1 | 50.9 | 3.2 | +2.09 | 1.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 22-23 | 48.9 | 50.4 | -1.6 | -3.93 | -8.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-9 | 65.4 | 50.6 | 14.8 | +5.76 | 22.1 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 4-2 | 66.7 | 54.0 | 12.7 | +1.51 | 25.2 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | spread | 11-9 | 55.0 | 52.8 | 2.2 | +0.75 | 3.8 |  |  | keep collecting (20/30) |
| money_delta+rlm_quiet | spread | 15-22 | 40.5 | 51.4 | -10.9 | -8.03 | -21.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.75 | -8.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.3 | 2.0 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.75 | -8.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.13 | 9.4 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 31-31 | 50.0 | 50.8 | -0.8 | -3.0 | -4.8 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 29-16 | 64.4 | 50.4 | 14.0 | +9.67 | 21.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_rlm | spread | 27-19 | 58.7 | 50.0 | 8.7 | +5.46 | 11.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 27-19 | 58.7 | 50.0 | 8.7 | +5.46 | 11.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 12-7 | 63.2 | 50.6 | 12.5 | +3.58 | 18.9 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | spread | 27-19 | 58.7 | 50.0 | 8.7 | +5.46 | 11.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 52.4 | 27.6 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 21-18 | 53.8 | 49.9 | 3.9 | +1.19 | 3.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 24-16 | 60.0 | 49.8 | 10.2 | +5.82 | 14.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 8-3 | 72.7 | 50.4 | 22.4 | +4.03 | 36.7 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | spread | 19-12 | 61.3 | 49.9 | 11.4 | +5.37 | 17.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 13-9 | 59.1 | 51.1 | 8.0 | +2.88 | 13.1 |  |  | keep collecting (22/30) |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 50.4 | 16.2 | +2.48 | 27.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 19-12 | 61.3 | 49.9 | 11.4 | +5.37 | 17.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 14-10 | 58.3 | 49.7 | 8.7 | +2.72 | 11.3 |  |  | keep collecting (24/30) |
| consensus_gap+pin_rlm | spread | 5-5 | 50.0 | 50.0 | -0.0 | -0.66 | -6.6 |  |  | keep collecting (10/30) |
| money_delta+money_moving | total | 113-96 | 54.1 | 49.5 | 4.6 | +7.74 | 3.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 113-95 | 54.3 | 49.5 | 4.9 | +8.74 | 4.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 370-363 | 50.5 | 49.9 | 0.6 | -26.25 | -3.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 157-165 | 48.8 | 49.4 | -0.6 | -19.87 | -6.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 36-24 | 60.0 | 50.1 | 9.9 | +8.04 | 13.4 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 57-41 | 58.2 | 50.6 | 7.5 | +9.18 | 9.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 49-35 | 58.3 | 50.1 | 8.2 | +8.74 | 10.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 30-24 | 55.6 | 50.2 | 5.4 | +2.68 | 5.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 49-40 | 55.1 | 50.2 | 4.9 | +3.65 | 4.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 49-36 | 57.6 | 50.1 | 7.5 | +7.74 | 9.1 |  |  | no edge shown yet |
| follow_move+money_level | total | 152-160 | 48.7 | 50.4 | -1.7 | -22.77 | -7.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 219-215 | 50.5 | 49.8 | 0.6 | -15.08 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 172-181 | 48.7 | 49.9 | -1.1 | -23.86 | -6.8 |  |  | no edge shown yet |
| follow_move+pin_value | total | 89-77 | 53.6 | 50.0 | 3.6 | +3.16 | 1.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 220-216 | 50.5 | 49.8 | 0.6 | -15.14 | -3.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 192-197 | 49.4 | 50.4 | -1.0 | -24.24 | -6.2 |  |  | no edge shown yet |
| money_level+pin_move | total | 104-118 | 46.8 | 50.4 | -3.5 | -24.32 | -11.0 |  |  | DROP: below break-even |
| money_level+pin_value | total | 114-109 | 51.1 | 50.6 | 0.6 | -7.55 | -3.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 188-195 | 49.1 | 50.4 | -1.3 | -25.72 | -6.7 |  |  | no edge shown yet |
| money_moving+pin_move | total | 137-141 | 49.3 | 49.8 | -0.6 | -16.1 | -5.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 102-84 | 54.8 | 50.1 | 4.8 | +7.83 | 4.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 97-93 | 51.1 | 50.0 | 1.0 | -5.7 | -3.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 135-143 | 48.6 | 49.8 | -1.3 | -19.88 | -7.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 100-86 | 53.8 | 50.1 | 3.7 | +4.01 | 2.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 81-76 | 51.6 | 49.4 | 2.2 | -1.61 | -1.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 51-52 | 49.5 | 49.4 | 0.1 | -5.12 | -5.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 49-47 | 51.0 | 49.3 | 1.7 | -1.83 | -1.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 76-79 | 49.0 | 49.4 | -0.3 | -8.86 | -5.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 131-112 | 53.9 | 49.4 | 4.5 | +8.31 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 64-52 | 55.2 | 49.4 | 5.8 | +6.86 | 5.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 107-95 | 53.0 | 49.3 | 3.6 | +3.62 | 1.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 129-109 | 54.2 | 49.4 | 4.8 | +9.45 | 4.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 90-82 | 52.3 | 49.3 | 3.0 | +1.0 | 0.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 106-97 | 52.2 | 49.3 | 2.9 | +0.67 | 0.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 131-112 | 53.9 | 49.4 | 4.5 | +8.31 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 14-4 | 77.8 | 49.5 | 28.2 | +8.6 | 47.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.4 | 5.2 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 13-5 | 72.2 | 49.5 | 22.7 | +6.69 | 37.2 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 37-22 | 62.7 | 49.5 | 13.2 | +11.53 | 19.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 34-31 | 52.3 | 49.3 | 3.0 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 27-21 | 56.2 | 49.5 | 6.8 | +3.41 | 7.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 71-59 | 54.6 | 49.4 | 5.2 | +6.33 | 4.9 |  |  | no edge shown yet |
| money_delta+money_level | total | 27-32 | 45.8 | 49.7 | -3.9 | -7.37 | -12.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 40-33 | 54.8 | 49.3 | 5.5 | +3.83 | 5.2 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 14-13 | 51.9 | 49.5 | 2.4 | -0.1 | -0.4 |  |  | keep collecting (27/30) |
| money_level+rlm_ratio | total | 29-25 | 53.7 | 49.7 | 4.0 | +1.33 | 2.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 80-65 | 55.2 | 49.4 | 5.8 | +8.59 | 5.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 81-67 | 54.7 | 49.4 | 5.4 | +7.54 | 5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 73-63 | 53.7 | 49.4 | 4.3 | +4.07 | 3.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 71-59 | 54.6 | 49.4 | 5.2 | +6.33 | 4.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 81-67 | 54.7 | 49.4 | 5.4 | +7.54 | 5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 47-44 | 51.6 | 49.4 | 2.3 | -0.78 | -0.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.4 | 5.1 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 24-20 | 54.5 | 49.4 | 5.2 | +1.76 | 4.0 |  |  | no edge shown yet |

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
| rlm_quiet | both | 67-86 | 43.8 | 37.4 | 6.4 | +26.98 | 17.6 | 0.41 | 43.8 | DROP: below break-even |
| pin_move | both | 21-36 | 36.8 | 50.5 | -13.6 | -16.51 | -29.0 | 0.34 | 47.4 | DROP: below break-even |
| money_delta | both | 14-13 | 51.9 | 40.5 | 11.3 | +4.9 | 18.2 | 0.94 | 55.6 | keep collecting (27/30) |
| pin_rlm | both | 1-5 | 16.7 | 35.8 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1202-1063 | 53.1 | 50.6 | 2.5 | -49.08 | -2.2 | 0.11 | 39.8 | no edge shown yet |
| rlm_ratio | both | 46-39 | 54.1 | 39.3 | 14.8 | +38.54 | 45.3 | 0.41 | 51.8 | no edge shown yet |
| money_level | both | 286-192 | 59.8 | 58.4 | 1.4 | -27.19 | -5.7 | -0.19 | 38.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 237-203 | 53.9 | 48.9 | 5.0 | +37.16 | 8.4 | 0.22 | 42.7 | no edge shown yet |
| money_moving | both | 176-138 | 56.1 | 50.3 | 5.8 | +28.07 | 8.9 | 0.18 | 43.6 | no edge shown yet |
| pin_value | both | 84-85 | 49.7 | 49.0 | 0.7 | -10.41 | -6.2 | 0.1 | 37.9 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.8 | -31.8 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 599-633 | 48.6 | 50.4 | -1.7 | -92.4 | -7.5 | 0.43 | 46.0 | DROP: below break-even |
| consensus_gap+money_level | both | 70-50 | 58.3 | 63.0 | -4.7 | -12.5 | -10.4 | -0.02 | 40.8 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-37 | 47.9 | 47.2 | 0.7 | -7.43 | -10.5 | 0.24 | 43.7 | no edge shown yet |
| follow_move+rlm_quiet | both | 67-86 | 43.8 | 37.4 | 6.4 | +26.98 | 17.6 | 0.41 | 43.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 46-39 | 54.1 | 39.3 | 14.8 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 116-71 | 62.0 | 49.2 | 12.8 | +44.21 | 23.6 | 0.39 | 46.0 | !! CHECK: follow_move+sharp_gap early both all sits +12.8 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 104-62 | 62.7 | 56.8 | 5.8 | +2.76 | 1.7 | -0.04 | 45.2 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.5 | 5.1 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.8 | 12.8 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 29-25 | 53.7 | 37.0 | 16.7 | +35.26 | 65.3 | 0.05 | 46.3 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 32-31 | 50.8 | 37.5 | 13.3 | +31.99 | 50.8 | 0.19 | 46.0 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 46-39 | 54.1 | 39.3 | 14.8 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 162-105 | 60.7 | 55.5 | 5.2 | +0.4 | 0.1 | 0.01 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 109-84 | 56.5 | 48.1 | 8.4 | +36.88 | 19.1 | 0.33 | 46.1 | no edge shown yet |
| money_delta+money_level | both | 4-6 | 40.0 | 43.9 | -3.9 | -1.63 | -16.3 | 1.45 | 80.0 | keep collecting (10/30) |
| money_delta+money_moving | both | 13-13 | 50.0 | 40.2 | 9.8 | +3.99 | 15.4 | 0.98 | 57.7 | keep collecting (26/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-11 | 50.0 | 39.5 | 10.5 | +4.25 | 19.3 | 1.16 | 68.2 | keep collecting (22/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 89-78 | 53.3 | 53.5 | -0.2 | -2.69 | -1.6 | 0.88 | 55.1 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.4 | 8.2 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.1 | 3.7 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 43.9 | -15.3 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 50-67 | 42.7 | 49.4 | -6.7 | -9.44 | -8.1 | 0.48 | 44.4 | DROP: below break-even |
| follow_move+money_level | both | 138-69 | 66.7 | 59.3 | 7.4 | -1.74 | -0.8 | 0.03 | 42.0 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 43.0 | 8.7 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 86-56 | 60.6 | 50.9 | 9.7 | +30.16 | 21.2 | 0.38 | 47.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.3 | 50.7 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-6 | 57.1 | 40.6 | 16.5 | +6.51 | 46.5 | 1.15 | 64.3 | keep collecting (14/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.4 | 22.8 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 25-27 | 48.1 | 38.8 | 9.3 | +24.71 | 47.5 | 0.55 | 44.2 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-17 | 57.5 | 39.4 | 18.1 | +30.93 | 77.3 | 0.85 | 55.0 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.3 | 20.7 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-17 | 32.0 | 50.2 | -18.2 | -9.72 | -38.9 | 0.33 | 40.0 | keep collecting (25/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 48.8 | -5.9 | -4.02 | -14.4 | 0.48 | 50.0 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 4-8 | 33.3 | 51.3 | -18.0 | -4.64 | -38.7 | -0.07 | 41.7 | keep collecting (12/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.8 | -9.8 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 35.8 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.4 | -51.4 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 44.0 | -15.4 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.9 | -9.6 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 28.7 | 4.6 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 28.7 | 4.6 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.7 | 25.8 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.9 | 0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.3 | -39.3 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-61 | 37.8 | 30.5 | 7.3 | +24.65 | 25.2 | 0.32 | 41.8 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 27-23 | 54.0 | 49.9 | 4.1 | +1.68 | 3.4 | 0.7 | 52.0 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.0 | -17.3 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.1 | -25.6 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.8 | -2.96 | -11.4 | 0.31 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.7 | 4.6 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-4 | 69.2 | 49.9 | 19.3 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 35.8 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 474-353 | 57.3 | 51.6 | 5.7 | -8.18 | -1.0 | 0.0 | 41.8 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 318-325 | 49.5 | 50.0 | -0.6 | -30.29 | -4.7 | 0.02 | 32.7 | no edge shown yet |
| follow_move | total | 410-385 | 51.6 | 50.0 | 1.6 | -10.61 | -1.3 | 0.29 | 43.5 | no edge shown yet |
| rlm_ratio | moneyline | 21-26 | 44.7 | 30.5 | 14.1 | +28.49 | 60.6 | 0.17 | 48.9 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.0 | -2.0 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 22-10 | 68.8 | 49.9 | 18.9 | +10.21 | 31.9 | 0.78 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 167-81 | 67.3 | 66.3 | 1.0 | -24.13 | -9.7 | -0.31 | 40.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 19-18 | 51.4 | 49.1 | 2.2 | -0.84 | -2.3 | 0.97 | 51.4 | no edge shown yet |
| money_level | total | 100-93 | 51.8 | 50.1 | 1.7 | -2.21 | -1.1 | -0.26 | 32.1 | no edge shown yet |
| sharp_gap | moneyline | 110-111 | 49.8 | 47.8 | 2.0 | +13.82 | 6.3 | 0.1 | 45.7 | no edge shown yet |
| sharp_gap | spread | 21-16 | 56.8 | 49.9 | 6.8 | +2.91 | 7.9 | 0.81 | 43.2 | no edge shown yet |
| sharp_gap | total | 106-76 | 58.2 | 50.0 | 8.3 | +20.43 | 11.2 | 0.25 | 39.0 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 81-74 | 52.3 | 50.7 | 1.6 | +5.76 | 3.7 | 0.08 | 47.7 | no edge shown yet |
| money_moving | spread | 19-7 | 73.1 | 49.3 | 23.8 | +10.09 | 38.8 | 0.58 | 50.0 | keep collecting (26/30) |
| money_moving | total | 76-57 | 57.1 | 50.0 | 7.1 | +12.22 | 9.2 | 0.2 | 37.6 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.3 | -22.2 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-38 | 51.3 | 49.2 | 2.1 | -3.03 | -3.9 | 0.24 | 37.2 | no edge shown yet |
| pin_value | total | 42-38 | 52.5 | 50.0 | 2.5 | -0.08 | -0.1 | -0.12 | 35.0 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.9 | -19.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 267-344 | 43.7 | 51.1 | -7.4 | -97.16 | -15.9 | 0.33 | 45.2 | DROP: below break-even |
| consensus_gap | spread | 148-120 | 55.2 | 49.0 | 6.2 | +8.26 | 3.1 | 0.35 | 41.4 | no edge shown yet |
| consensus_gap | total | 184-169 | 52.1 | 50.0 | 2.1 | -3.5 | -1.0 | 0.68 | 51.0 | no edge shown yet |
| money_level+sharp_gap | moneyline | 82-44 | 65.1 | 61.8 | 3.3 | -11.15 | -8.9 | -0.22 | 44.4 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 45-41 | 52.3 | 57.4 | -5.1 | -5.08 | -5.9 | 0.5 | 48.8 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.5 | -11.2 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 33.0 | 7.0 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-61 | 37.8 | 30.5 | 7.3 | +24.65 | 25.2 | 0.32 | 41.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 50-24 | 67.6 | 65.5 | 2.0 | -8.42 | -11.4 | -0.29 | 47.3 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-51 | 39.3 | 49.5 | -10.2 | -8.55 | -10.2 | 0.47 | 46.4 | DROP: below break-even |
| follow_move+money_level | moneyline | 87-27 | 76.3 | 67.2 | 9.2 | -6.12 | -5.4 | -0.26 | 40.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 47-28 | 62.7 | 52.0 | 10.7 | +22.52 | 30.0 | 0.17 | 46.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 55-36 | 60.4 | 67.5 | -7.1 | -11.71 | -12.9 | -0.17 | 41.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 56-36 | 60.9 | 48.6 | 12.3 | +24.57 | 26.7 | 0.12 | 44.6 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 45-48 | 48.4 | 46.1 | 2.3 | +14.71 | 15.8 | 0.28 | 52.7 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 18-27 | 40.0 | 49.5 | -9.5 | -4.32 | -9.6 | 0.58 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-26 | 44.7 | 30.5 | 14.1 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-19 | 45.7 | 29.9 | 15.8 | +29.4 | 84.0 | -0.1 | 42.9 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-23 | 41.0 | 29.8 | 11.2 | +25.4 | 65.1 | -0.05 | 43.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-26 | 44.7 | 30.5 | 14.1 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.7 | 11.3 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-20 | 39.4 | 32.6 | 6.8 | +20.84 | 63.2 | 0.72 | 48.5 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-11 | 50.0 | 30.7 | 19.3 | +25.85 | 117.5 | 0.95 | 54.5 | keep collecting (22/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.7 | 4.6 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.7 | 7.6 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 1-4 | 20.0 | 54.3 | -34.3 | -3.33 | -66.7 | 0.24 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 47.0 | -4.1 | -0.32 | -4.6 | 0.2 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-5 | 16.7 | 35.8 | -19.2 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.4 | 10.6 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 32.3 | 9.4 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 28.7 | 4.6 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.7 | 4.6 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.7 | 37.9 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.7 | 31.3 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.7 | 51.3 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.7 | 4.6 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 47.1 | -1.6 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 47.1 | 36.3 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 18-11 | 62.1 | 48.3 | 13.8 | +4.34 | 15.0 | 0.34 | 41.4 | keep collecting (29/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.0 | -2.0 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.8 | 10.0 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 11-6 | 64.7 | 48.8 | 15.9 | +4.03 | 23.7 | 1.24 | 70.6 | keep collecting (17/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.7 | -5.9 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.6 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.0 | -2.0 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 15-12 | 55.6 | 49.2 | 6.3 | +1.53 | 5.7 | 1.19 | 48.1 | keep collecting (27/30) |
| money_moving+sharp_gap | spread | 11-5 | 68.8 | 49.6 | 19.1 | +4.94 | 30.9 | 0.94 | 56.2 | keep collecting (16/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 11-15 | 42.3 | 48.2 | -5.9 | -5.46 | -21.0 | 1.0 | 50.0 | keep collecting (26/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 47.1 | 15.4 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.4 | 6.1 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 48.9 | 7.7 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 48.0 | 27.0 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.1 | 52.9 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 52.9 | -2.9 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.0 | 15.7 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 48.2 | -28.2 | -6.26 | -62.6 | 0.4 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 48.5 | -23.5 | -2.17 | -54.2 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+pin_move | spread | 2-6 | 25.0 | 48.5 | -23.5 | -4.15 | -51.8 | 0.12 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 27-23 | 54.0 | 49.9 | 4.1 | +1.68 | 3.4 | 0.7 | 52.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-32 | 57.3 | 50.1 | 7.3 | +7.16 | 9.5 | -0.08 | 37.3 | no edge shown yet |
| money_level+sharp_gap | total | 65-49 | 57.0 | 50.0 | 7.0 | +10.02 | 8.8 | -0.01 | 36.0 | no edge shown yet |
| money_moving+sharp_gap | total | 53-31 | 63.1 | 50.0 | 13.1 | +17.23 | 20.5 | 0.26 | 36.9 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 49.9 | 21.5 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-32 | 54.9 | 50.1 | 4.9 | +3.41 | 4.8 | 0.25 | 43.7 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.8 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 22-10 | 68.8 | 49.9 | 18.9 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 50-28 | 64.1 | 50.0 | 14.1 | +17.55 | 22.5 | 0.59 | 48.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 49.9 | 11.7 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.9 | 25.1 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 22-10 | 68.8 | 49.9 | 18.9 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 30-25 | 54.5 | 50.0 | 4.6 | +2.42 | 4.4 | 0.58 | 49.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.1 | 5.5 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-19 | 42.4 | 50.0 | -7.6 | -6.47 | -19.6 | 0.09 | 42.4 | no edge shown yet |
| consensus_gap+sharp_gap | total | 12-13 | 48.0 | 50.0 | -2.0 | -2.21 | -8.8 | 0.0 | 28.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.9 | 16.8 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 50.0 | 10.0 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 49.9 | -7.1 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 49.9 | 16.7 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 49.9 | 20.1 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 10-7 | 58.8 | 49.9 | 8.9 | +2.13 | 12.5 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.0 | -16.6 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 49.9 | 20.7 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 15-7 | 68.2 | 49.9 | 18.3 | +6.68 | 30.4 | 0.77 | 54.5 | keep collecting (22/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 49.9 | 3.9 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.9 | 0.1 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.9 | 30.1 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.1 | -30.1 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-8 | 42.9 | 50.0 | -7.2 | -2.46 | -17.6 | 0.14 | 42.9 | keep collecting (14/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.9 | -16.5 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 514-717 | 41.8 | 41.9 | -0.1 | -75.26 | -6.1 |  |  | DROP: below break-even |
| pin_move | both | 1121-1130 | 49.8 | 49.5 | 0.3 | -49.02 | -2.2 |  |  | DROP: below break-even |
| money_delta | both | 652-829 | 44.0 | 43.8 | 0.2 | -67.79 | -4.6 |  |  | DROP: below break-even |
| pin_rlm | both | 301-377 | 44.4 | 41.5 | 2.9 | +22.07 | 3.3 |  |  | DROP: below break-even |
| follow_move | both | 1821-1737 | 51.2 | 50.5 | 0.7 | -179.59 | -5.0 |  |  | no edge shown yet |
| rlm_ratio | both | 437-532 | 45.1 | 42.9 | 2.2 | -5.16 | -0.5 |  |  | DROP: below break-even |
| money_level | both | 2315-1792 | 56.4 | 55.3 | 1.1 | -200.26 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1836-2100 | 46.6 | 47.7 | -1.0 | -277.75 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 1849-2093 | 46.9 | 47.9 | -1.0 | -273.07 | -6.9 |  |  | DROP: below break-even |
| pin_value | both | 787-759 | 50.9 | 48.7 | 2.2 | +20.08 | 1.3 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.0 | 15.7 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 701-747 | 48.4 | 50.7 | -2.2 | -105.04 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 246-209 | 54.1 | 53.0 | 1.1 | -14.12 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 294-389 | 43.0 | 47.6 | -4.6 | -48.73 | -7.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 178-159 | 52.8 | 51.7 | 1.2 | +12.84 | 3.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-64 | 38.5 | 39.2 | -0.7 | +2.85 | 2.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 246-250 | 49.6 | 47.0 | 2.6 | +18.06 | 3.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 47-64 | 42.3 | 40.5 | 1.8 | -0.58 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 292-397 | 42.4 | 47.1 | -4.8 | -52.6 | -7.6 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 964-1046 | 48.0 | 48.4 | -0.4 | -115.1 | -5.7 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 816-826 | 49.7 | 49.6 | 0.1 | -48.52 | -3.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 244-277 | 46.8 | 42.5 | 4.3 | +22.87 | 4.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 278-242 | 53.5 | 49.5 | 3.9 | +15.58 | 3.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 437-532 | 45.1 | 42.9 | 2.2 | -5.16 | -0.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 963-1044 | 48.0 | 48.2 | -0.2 | -106.81 | -5.3 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 625-695 | 47.3 | 48.0 | -0.6 | -48.27 | -3.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 294-366 | 44.5 | 41.5 | 3.1 | +26.15 | 4.0 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 352-376 | 48.4 | 48.1 | 0.2 | -15.15 | -2.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 426-518 | 45.1 | 42.9 | 2.2 | -2.66 | -0.3 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1786-2037 | 46.7 | 47.7 | -1.0 | -255.38 | -6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 283-308 | 47.9 | 43.2 | 4.7 | +44.83 | 7.6 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 348-339 | 50.7 | 49.5 | 1.1 | -18.39 | -2.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 253-265 | 48.8 | 44.0 | 4.8 | +35.36 | 6.8 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 627-700 | 47.2 | 47.9 | -0.6 | -49.45 | -3.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 77-77 | 50.0 | 46.6 | 3.4 | +10.31 | 6.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 244-277 | 46.8 | 42.5 | 4.3 | +22.87 | 4.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 301-377 | 44.4 | 41.5 | 2.9 | +22.07 | 3.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 74-59 | 55.6 | 48.8 | 6.9 | +8.56 | 6.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 352-381 | 48.0 | 48.1 | -0.1 | -20.17 | -2.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 437-532 | 45.1 | 42.9 | 2.2 | -5.16 | -0.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 321-404 | 44.3 | 44.4 | -0.1 | -53.08 | -7.3 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1226-1112 | 52.4 | 52.4 | 0.1 | -134.62 | -5.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1207-1104 | 52.2 | 52.2 | -0.0 | -132.35 | -5.7 |  |  | no edge shown yet |
| follow_move+money_level | both | 1046-780 | 57.3 | 55.9 | 1.3 | -91.94 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 157-148 | 51.5 | 47.4 | 4.1 | +2.45 | 0.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 461-314 | 59.5 | 59.3 | 0.2 | -28.27 | -3.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 588-541 | 52.1 | 53.2 | -1.1 | -64.89 | -5.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 384-358 | 51.8 | 50.0 | 1.7 | -24.05 | -3.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-81 | 33.1 | 38.9 | -5.8 | -22.2 | -18.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 514-717 | 41.8 | 41.9 | -0.1 | -75.26 | -6.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 288-412 | 41.1 | 41.4 | -0.2 | -28.11 | -4.0 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 477-662 | 41.9 | 42.3 | -0.4 | -62.87 | -5.5 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 75-144 | 34.2 | 38.5 | -4.2 | -14.77 | -6.7 |  |  | DROP: below break-even |
| money_delta+money_level | both | 190-192 | 49.7 | 46.9 | 2.9 | +2.0 | 0.5 |  |  | no edge shown yet |
| money_delta+pin_value | both | 141-123 | 53.4 | 47.2 | 6.2 | +22.43 | 8.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 474-655 | 42.0 | 42.3 | -0.3 | -59.04 | -5.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 233-346 | 40.2 | 40.0 | 0.2 | -14.06 | -2.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 281-409 | 40.7 | 41.3 | -0.6 | -30.2 | -4.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 150-246 | 37.9 | 41.2 | -3.4 | -57.02 | -14.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 257-314 | 45.0 | 43.2 | 1.8 | +5.29 | 0.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 131-188 | 41.1 | 39.8 | 1.3 | +1.93 | 0.6 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.0 | 15.7 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 230-282 | 44.9 | 45.3 | -0.4 | -24.3 | -4.7 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 100-83 | 54.6 | 46.5 | 8.1 | +14.21 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 164-218 | 42.9 | 41.2 | 1.8 | -7.58 | -2.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 225-279 | 44.6 | 42.6 | 2.0 | -17.01 | -3.4 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 71-80 | 47.0 | 48.4 | -1.4 | -4.8 | -3.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 156-337 | 31.6 | 29.3 | 2.3 | -26.0 | -5.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 113-107 | 51.4 | 51.1 | 0.2 | -2.03 | -0.9 |  |  | no edge shown yet |
| rlm_quiet | total | 245-273 | 47.3 | 49.9 | -2.6 | -47.23 | -9.1 |  |  | DROP: below break-even |
| pin_move | moneyline | 268-273 | 49.5 | 47.4 | 2.1 | +29.98 | 5.5 |  |  | no edge shown yet |
| pin_move | spread | 423-428 | 49.7 | 50.4 | -0.7 | -42.33 | -5.0 |  |  | DROP: below break-even |
| pin_move | total | 430-429 | 50.1 | 50.0 | 0.1 | -36.68 | -4.3 |  |  | no edge shown yet |
| money_delta | moneyline | 134-347 | 27.9 | 30.3 | -2.5 | -59.1 | -12.3 |  |  | DROP: below break-even |
| money_delta | spread | 216-221 | 49.4 | 50.7 | -1.3 | -24.46 | -5.6 |  |  | no edge shown yet |
| money_delta | total | 302-261 | 53.6 | 49.9 | 3.7 | +15.77 | 2.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 91-201 | 31.2 | 30.0 | 1.1 | +5.76 | 2.0 |  |  | DROP: below break-even |
| pin_rlm | spread | 52-43 | 54.7 | 50.6 | 4.1 | +4.24 | 4.5 |  |  | no edge shown yet |
| pin_rlm | total | 158-133 | 54.3 | 49.9 | 4.4 | +12.07 | 4.1 |  |  | no edge shown yet |
| follow_move | moneyline | 650-557 | 53.9 | 51.4 | 2.4 | -69.34 | -5.7 |  |  | no edge shown yet |
| follow_move | spread | 530-533 | 49.9 | 50.0 | -0.1 | -48.38 | -4.6 |  |  | DROP: below break-even |
| follow_move | total | 641-647 | 49.8 | 50.0 | -0.2 | -61.86 | -4.8 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 108-242 | 30.9 | 30.3 | 0.5 | -16.29 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 76-74 | 50.7 | 50.2 | 0.4 | -4.88 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | total | 253-216 | 53.9 | 49.9 | 4.0 | +16.0 | 3.4 |  |  | no edge shown yet |
| money_level | moneyline | 916-403 | 69.4 | 67.1 | 2.3 | -73.28 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 659-659 | 50.0 | 49.2 | 0.8 | -65.39 | -5.0 |  |  | DROP: below break-even |
| money_level | total | 740-730 | 50.3 | 50.1 | 0.3 | -61.59 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 482-733 | 39.7 | 42.9 | -3.2 | -138.41 | -11.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 651-653 | 49.9 | 49.5 | 0.4 | -66.19 | -5.1 |  |  | DROP: below break-even |
| sharp_gap | total | 703-714 | 49.6 | 50.0 | -0.4 | -73.15 | -5.2 |  |  | DROP: below break-even |
| money_moving | moneyline | 498-713 | 41.1 | 43.6 | -2.5 | -117.61 | -9.7 |  |  | DROP: below break-even |
| money_moving | spread | 648-656 | 49.7 | 49.5 | 0.2 | -72.06 | -5.5 |  |  | DROP: below break-even |
| money_moving | total | 703-724 | 49.3 | 50.0 | -0.7 | -83.4 | -5.8 |  |  | DROP: below break-even |
| pin_value | moneyline | 37-94 | 28.2 | 35.2 | -7.0 | +20.96 | 16.0 |  |  | DROP: below break-even |
| pin_value | spread | 354-316 | 52.8 | 49.8 | 3.0 | -7.93 | -1.2 |  |  | no edge shown yet |
| pin_value | total | 396-349 | 53.2 | 50.0 | 3.1 | +7.05 | 0.9 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.9 | 47.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 346-434 | 44.4 | 51.5 | -7.1 | -102.66 | -13.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 155-137 | 53.1 | 49.3 | 3.8 | -4.31 | -1.5 |  |  | no edge shown yet |
| consensus_gap | total | 200-176 | 53.2 | 50.1 | 3.1 | +1.93 | 0.5 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 329-210 | 61.0 | 61.7 | -0.7 | -41.99 | -7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 313-211 | 59.7 | 61.3 | -1.6 | -46.23 | -8.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 459-691 | 39.9 | 42.9 | -2.9 | -112.17 | -9.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 116-116 | 50.0 | 56.2 | -6.2 | -34.9 | -15.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-58 | 17.1 | 30.6 | -13.4 | -24.16 | -34.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 156-337 | 31.6 | 29.3 | 2.3 | -26.0 | -5.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 263-141 | 65.1 | 68.3 | -3.2 | -27.82 | -6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 122-234 | 34.3 | 45.8 | -11.5 | -44.1 | -12.4 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 448-186 | 70.7 | 67.6 | 3.0 | -40.45 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 251-321 | 43.9 | 44.7 | -0.8 | -39.23 | -6.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 123-318 | 27.9 | 30.0 | -2.1 | -41.47 | -9.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 121-316 | 27.7 | 30.0 | -2.3 | -41.66 | -9.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 119-242 | 33.0 | 44.9 | -11.9 | -48.87 | -13.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 241-320 | 43.0 | 44.0 | -1.1 | -40.41 | -7.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 84-207 | 28.9 | 29.2 | -0.3 | -9.11 | -3.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 85-207 | 29.1 | 29.2 | -0.1 | -9.51 | -3.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 70-62 | 53.0 | 54.5 | -1.5 | +15.3 | 11.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-43 | 27.1 | 30.9 | -3.8 | +2.71 | 4.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-45 | 16.7 | 30.3 | -13.6 | -15.08 | -27.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 216-205 | 51.3 | 48.0 | 3.3 | +23.9 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 70-129 | 35.2 | 30.4 | 4.7 | +11.07 | 5.6 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 108-242 | 30.9 | 30.3 | 0.5 | -16.29 | -4.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 118-170 | 41.0 | 41.0 | -0.0 | +16.17 | 5.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 90-194 | 31.7 | 30.1 | 1.6 | +11.36 | 4.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 106-234 | 31.2 | 30.4 | 0.8 | -11.41 | -3.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 73-132 | 35.6 | 30.2 | 5.4 | +28.52 | 13.9 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 80-117 | 40.6 | 29.6 | 11.0 | +38.73 | 19.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 61-101 | 37.7 | 30.8 | 6.8 | +23.49 | 14.5 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 115-174 | 39.8 | 40.4 | -0.6 | +11.35 | 3.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 50-108 | 31.6 | 29.3 | 2.4 | +7.53 | 4.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 70-129 | 35.2 | 30.4 | 4.7 | +11.07 | 5.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 91-201 | 31.2 | 30.0 | 1.1 | +5.76 | 2.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 78-198 | 28.3 | 29.0 | -0.8 | -8.49 | -3.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 108-242 | 30.9 | 30.3 | 0.5 | -16.29 | -4.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 23-107 | 17.7 | 30.4 | -12.7 | -23.34 | -18.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 23-61 | 27.4 | 33.8 | -6.4 | +12.55 | 14.9 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 45-91 | 33.1 | 31.5 | 1.5 | -2.33 | -1.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 51-123 | 29.3 | 30.4 | -1.1 | -16.09 | -9.2 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 7-30 | 18.9 | 28.7 | -9.8 | -4.2 | -11.4 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 18-53 | 25.4 | 33.5 | -8.2 | +13.07 | 18.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-23 | 34.3 | 39.7 | -5.4 | -1.12 | -3.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-19 | 24.0 | 28.7 | -4.7 | +4.45 | 17.8 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | moneyline | 18-57 | 24.0 | 34.4 | -10.4 | +9.07 | 12.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 72-153 | 32.0 | 31.8 | 0.2 | -29.76 | -13.2 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 31-44 | 41.3 | 34.4 | 6.9 | +5.81 | 7.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 60-134 | 30.9 | 30.9 | 0.0 | -22.76 | -11.7 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 147-97 | 60.2 | 65.2 | -4.9 | -19.64 | -8.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 20-24 | 45.5 | 35.5 | 10.0 | +0.11 | 0.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 25-34 | 42.4 | 36.7 | 5.7 | -3.67 | -6.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 52-122 | 29.9 | 29.7 | 0.2 | -23.33 | -13.4 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-12 | 47.8 | 62.0 | -14.2 | -5.68 | -24.7 |  |  | keep collecting (23/30) |
| follow_move+pin_value | moneyline | 6-12 | 33.3 | 40.5 | -7.2 | +3.52 | 19.6 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | moneyline | 3-9 | 25.0 | 28.7 | -3.7 | +4.5 | 37.5 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 2-5 | 28.6 | 28.7 | -0.2 | -2.1 | -30.0 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 51-36 | 58.6 | 48.8 | 9.8 | +7.66 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 76-74 | 50.7 | 49.0 | 1.6 | -9.06 | -6.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 47-51 | 48.0 | 49.6 | -1.6 | -10.66 | -10.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-8 | 50.0 | 50.0 | 0.0 | -1.15 | -7.2 |  |  | keep collecting (16/30) |
| consensus_gap+pin_value | spread | 110-91 | 54.7 | 49.3 | 5.4 | +3.06 | 1.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.7 | 10.9 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 75-74 | 50.3 | 49.2 | 1.2 | -9.96 | -6.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 292-288 | 50.3 | 49.6 | 0.8 | -22.92 | -4.0 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 274-285 | 49.0 | 50.3 | -1.2 | -34.15 | -6.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 38-32 | 54.3 | 50.5 | 3.8 | +2.72 | 3.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 114-89 | 56.2 | 49.6 | 6.5 | +10.75 | 5.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 76-74 | 50.7 | 50.2 | 0.4 | -4.88 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 293-287 | 50.5 | 49.6 | 0.9 | -20.79 | -3.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 231-239 | 49.1 | 49.9 | -0.8 | -30.28 | -6.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 50-43 | 53.8 | 50.6 | 3.2 | +2.42 | 2.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 162-165 | 49.5 | 49.3 | 0.2 | -25.1 | -7.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 74-73 | 50.3 | 50.2 | 0.2 | -5.81 | -4.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 643-648 | 49.8 | 49.5 | 0.3 | -68.56 | -5.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 52-43 | 54.7 | 50.6 | 4.1 | +4.24 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 158-153 | 50.8 | 50.2 | 0.6 | -14.62 | -4.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 46-43 | 51.7 | 50.4 | 1.3 | -1.12 | -1.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 234-239 | 49.5 | 49.9 | -0.5 | -27.55 | -5.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 19-17 | 52.8 | 50.7 | 2.1 | -0.3 | -0.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 38-32 | 54.3 | 50.5 | 3.8 | +2.72 | 3.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 52-43 | 54.7 | 50.6 | 4.1 | +4.24 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-11 | 57.7 | 49.8 | 7.9 | +2.02 | 7.8 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | spread | 162-165 | 49.5 | 49.4 | 0.1 | -25.16 | -7.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 76-74 | 50.7 | 50.2 | 0.4 | -4.88 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 278-274 | 50.4 | 49.3 | 1.0 | -21.43 | -3.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 42-46 | 47.7 | 49.9 | -2.1 | -7.93 | -9.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 500-497 | 50.2 | 49.2 | 0.9 | -47.12 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 88-77 | 53.3 | 48.7 | 4.6 | -1.71 | -1.0 |  |  | no edge shown yet |
| money_level+money_moving | spread | 499-498 | 50.1 | 49.2 | 0.9 | -49.04 | -4.9 |  |  | no edge shown yet |
| money_level+pin_move | spread | 216-222 | 49.3 | 49.7 | -0.4 | -27.13 | -6.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 173-165 | 51.2 | 49.1 | 2.1 | -15.79 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 21-19 | 52.5 | 50.7 | 1.8 | -0.96 | -2.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 77-90 | 46.1 | 50.5 | -4.4 | -19.86 | -11.9 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 69-66 | 51.1 | 49.9 | 1.2 | -3.87 | -2.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 127-137 | 48.1 | 50.4 | -2.2 | -22.31 | -8.5 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 62-43 | 59.0 | 50.5 | 8.5 | +11.45 | 10.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 126-135 | 48.3 | 50.3 | -2.1 | -21.29 | -8.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 113-107 | 51.4 | 51.1 | 0.2 | -2.03 | -0.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 23-12 | 65.7 | 51.1 | 14.6 | +8.93 | 25.5 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 43-34 | 55.8 | 51.1 | 4.7 | +5.32 | 6.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 28-21 | 57.1 | 50.2 | 7.0 | +4.3 | 8.8 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 67-78 | 46.2 | 50.9 | -4.7 | -17.09 | -11.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 28-39 | 41.8 | 50.2 | -8.4 | -13.79 | -20.6 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.9 | 47.1 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 26-26 | 50.0 | 50.9 | -0.9 | -2.43 | -4.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 29-41 | 41.4 | 51.2 | -9.7 | -14.1 | -20.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 42-34 | 55.3 | 51.1 | 4.2 | +4.37 | 5.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 61-61 | 50.0 | 51.5 | -1.5 | -4.27 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-6 | 66.7 | 51.3 | 15.4 | +5.04 | 28.0 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | spread | 6-5 | 54.5 | 51.9 | 2.7 | +0.18 | 1.6 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 15-13 | 53.6 | 51.0 | 2.5 | +0.24 | 0.8 |  |  | keep collecting (28/30) |
| follow_move+money_delta | total | 172-161 | 51.7 | 49.9 | 1.7 | -3.45 | -1.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 398-404 | 49.6 | 50.0 | -0.4 | -43.6 | -5.4 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 394-396 | 49.9 | 50.0 | -0.2 | -39.01 | -4.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 684-698 | 49.5 | 50.0 | -0.5 | -74.65 | -5.4 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 110-96 | 53.4 | 50.1 | 3.3 | +1.26 | 0.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 61-46 | 57.0 | 50.0 | 7.0 | +8.2 | 7.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 113-98 | 53.6 | 50.1 | 3.5 | +2.45 | 1.2 |  |  | no edge shown yet |
| follow_move+money_moving | total | 421-437 | 49.1 | 50.0 | -0.9 | -52.95 | -6.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 429-437 | 49.5 | 50.0 | -0.4 | -45.61 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_move | total | 225-222 | 50.3 | 50.0 | 0.3 | -18.12 | -4.1 |  |  | no edge shown yet |
| money_level+pin_value | total | 200-181 | 52.5 | 50.1 | 2.4 | -2.58 | -0.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 178-163 | 52.2 | 50.0 | 2.2 | -2.65 | -0.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 245-273 | 47.3 | 49.9 | -2.6 | -47.23 | -9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 276-286 | 49.1 | 50.0 | -0.9 | -34.16 | -6.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 160-171 | 48.3 | 49.9 | -1.6 | -23.92 | -7.2 |  |  | no edge shown yet |
| money_delta+money_moving | total | 227-207 | 52.3 | 49.9 | 2.4 | +0.91 | 0.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 320-320 | 50.0 | 50.0 | -0.0 | -30.06 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 158-141 | 52.8 | 50.0 | 2.8 | +1.31 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 172-158 | 52.1 | 50.0 | 2.1 | -3.12 | -0.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 172-159 | 52.0 | 50.0 | 2.0 | -4.08 | -1.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 96-81 | 54.2 | 50.0 | 4.2 | +4.44 | 2.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 98-81 | 54.7 | 50.0 | 4.7 | +6.22 | 3.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 79-57 | 58.1 | 50.1 | 8.0 | +13.12 | 9.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 31-18 | 63.3 | 50.0 | 13.3 | +9.54 | 19.5 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 49.9 | 5.1 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 69-83 | 45.4 | 49.9 | -4.5 | -19.6 | -12.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 227-204 | 52.7 | 49.9 | 2.8 | +3.91 | 0.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 155-168 | 48.0 | 49.9 | -1.9 | -25.46 | -7.9 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 90-82 | 52.3 | 49.9 | 2.4 | +0.07 | 0.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 118-113 | 51.1 | 49.9 | 1.2 | -4.89 | -2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 278-287 | 49.2 | 50.0 | -0.8 | -33.25 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 326-336 | 49.2 | 50.0 | -0.7 | -38.27 | -5.8 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 53-58 | 47.7 | 49.9 | -2.2 | -9.53 | -8.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 50.0 | 5.2 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 30-14 | 68.2 | 50.0 | 18.2 | +12.74 | 28.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 136-116 | 54.0 | 49.9 | 4.1 | +9.08 | 3.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 253-216 | 53.9 | 49.9 | 4.0 | +16.0 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 52-38 | 57.8 | 49.9 | 7.9 | +9.81 | 10.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 90-68 | 57.0 | 49.9 | 7.0 | +14.05 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 154-129 | 54.4 | 49.9 | 4.5 | +12.38 | 4.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 246-211 | 53.8 | 49.9 | 3.9 | +14.56 | 3.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 158-133 | 54.3 | 49.9 | 4.4 | +12.07 | 4.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 146-121 | 54.7 | 49.9 | 4.8 | +12.99 | 4.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 52-41 | 55.9 | 49.9 | 6.0 | +6.16 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 136-116 | 54.0 | 49.9 | 4.1 | +9.08 | 3.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 158-133 | 54.3 | 49.9 | 4.4 | +12.07 | 4.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 57-43 | 57.0 | 49.9 | 7.1 | +8.63 | 8.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 253-216 | 53.9 | 49.9 | 4.0 | +16.0 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 87-69 | 55.8 | 49.9 | 5.9 | +10.93 | 7.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 137-106 | 56.4 | 49.9 | 6.5 | +19.54 | 8.0 |  |  | no edge shown yet |
| money_delta+pin_value | total | 72-50 | 59.0 | 49.9 | 9.1 | +15.17 | 12.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 116-136 | 46.0 | 49.9 | -3.9 | -29.17 | -11.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 69-74 | 48.3 | 49.9 | -1.6 | -10.64 | -7.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 132-136 | 49.3 | 49.9 | -0.6 | -14.5 | -5.4 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 301-438 | 40.7 | -1.0 | -7.3 |  |
| rlm_quiet | close | 3k+ bets | 132-175 | 43.0 | 0.9 | -6.0 |  |
| rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.7 | -1.4 |  |
| rlm_quiet | close | pin $1-2k | 157-217 | 42.0 | -2.1 | -7.1 |  |
| rlm_quiet | close | pin $2k+ | 153-197 | 43.7 | 6.2 | 4.0 |  |
| rlm_quiet | close | pin limit <$1k | 86-80 | 51.8 | 2.1 | -0.3 |  |
| pin_move | close | 1-3k bets | 695-668 | 51.0 | 1.7 | -0.1 |  |
| pin_move | close | 3k+ bets | 270-302 | 47.2 | -2.5 | -8.0 |  |
| pin_move | close | <1k bets | 156-157 | 49.8 | -0.3 | 0.5 |  |
| pin_move | close | pin $1-2k | 517-510 | 50.3 | 0.4 | -0.7 |  |
| pin_move | close | pin $2k+ | 435-450 | 49.2 | 0.2 | -3.5 |  |
| pin_move | close | pin limit <$1k | 169-170 | 49.9 | 0.1 | -3.4 |  |
| money_delta | close | 1-3k bets | 394-492 | 44.5 | 0.4 | -6.6 |  |
| money_delta | close | 3k+ bets | 172-210 | 45.0 | 1.4 | -0.2 |  |
| money_delta | close | <1k bets | 86-127 | 40.4 | -2.4 | -4.1 |  |
| money_delta | close | pin $1-2k | 235-244 | 49.1 | 3.4 | 4.5 |  |
| money_delta | close | pin $2k+ | 185-250 | 42.5 | 1.7 | -6.4 |  |
| money_delta | close | pin limit <$1k | 93-90 | 50.8 | 1.2 | -0.1 |  |
| pin_rlm | close | 1-3k bets | 184-220 | 45.5 | 4.1 | 5.7 |  |
| pin_rlm | close | 3k+ bets | 74-107 | 40.9 | -0.6 | -9.1 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 136-151 | 47.4 | 3.3 | 8.1 |  |
| pin_rlm | close | pin $2k+ | 100-171 | 36.9 | 1.7 | -5.5 |  |
| pin_rlm | close | pin limit <$1k | 65-55 | 54.2 | 4.9 | 11.4 |  |
| follow_move | close | 1-3k bets | 1114-1051 | 51.5 | 1.2 | -4.3 |  |
| follow_move | close | 3k+ bets | 409-417 | 49.5 | -1.0 | -7.0 |  |
| follow_move | close | <1k bets | 298-266 | 52.8 | 1.6 | -4.7 |  |
| follow_move | close | pin $1-2k | 579-598 | 49.2 | -1.1 | -6.5 |  |
| follow_move | close | pin $2k+ | 529-482 | 52.3 | 1.9 | -1.7 |  |
| follow_move | close | pin limit <$1k | 215-208 | 50.8 | 0.9 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 270-338 | 44.4 | 1.4 | -2.1 |  |
| rlm_ratio | close | 3k+ bets | 100-126 | 44.2 | 1.4 | -4.5 |  |
| rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| rlm_ratio | close | pin $1-2k | 165-169 | 49.4 | 4.2 | 6.6 |  |
| rlm_ratio | close | pin $2k+ | 96-144 | 40.0 | 3.1 | -5.0 |  |
| rlm_ratio | close | pin limit <$1k | 83-67 | 55.3 | 5.8 | 6.6 |  |
| money_level | close | 1-3k bets | 1430-1060 | 57.4 | 2.1 | -3.1 |  |
| money_level | close | 3k+ bets | 521-456 | 53.3 | -1.6 | -7.2 |  |
| money_level | close | <1k bets | 364-272 | 57.2 | 1.4 | -7.5 |  |
| money_level | close | pin $1-2k | 685-632 | 52.0 | -1.6 | -8.0 |  |
| money_level | close | pin $2k+ | 660-531 | 55.4 | -1.8 | -8.1 |  |
| money_level | close | pin limit <$1k | 241-237 | 50.4 | 0.2 | -4.4 |  |
| sharp_gap | close | 1-3k bets | 1108-1274 | 46.5 | -1.1 | -7.9 |  |
| sharp_gap | close | 3k+ bets | 437-512 | 46.0 | -1.4 | -5.4 |  |
| sharp_gap | close | <1k bets | 291-310 | 48.4 | 0.2 | -5.6 |  |
| sharp_gap | close | pin $1-2k | 600-664 | 47.5 | -0.8 | -4.4 |  |
| sharp_gap | close | pin $2k+ | 516-632 | 44.9 | -1.3 | -7.1 |  |
| sharp_gap | close | pin limit <$1k | 229-229 | 50.0 | 0.3 | -2.3 |  |
| money_moving | close | 1-3k bets | 1119-1270 | 46.8 | -1.0 | -7.8 |  |
| money_moving | close | 3k+ bets | 440-511 | 46.3 | -1.5 | -5.8 |  |
| money_moving | close | <1k bets | 290-308 | 48.5 | 0.4 | -4.6 |  |
| money_moving | close | pin $1-2k | 600-667 | 47.4 | -1.1 | -4.7 |  |
| money_moving | close | pin $2k+ | 522-626 | 45.5 | -0.9 | -6.5 |  |
| money_moving | close | pin limit <$1k | 227-237 | 48.9 | -0.7 | -4.4 |  |
| pin_value | close | 1-3k bets | 493-465 | 51.5 | 2.8 | 2.8 |  |
| pin_value | close | 3k+ bets | 169-189 | 47.2 | -1.9 | -8.9 |  |
| pin_value | close | <1k bets | 123-104 | 54.2 | 5.9 | 10.3 |  |
| pin_value | close | pin $1-2k | 362-378 | 48.9 | 0.1 | -2.8 |  |
| pin_value | close | pin $2k+ | 240-245 | 49.5 | 1.8 | 1.3 |  |
| pin_value | close | pin limit <$1k | 185-136 | 57.6 | 7.8 | 10.8 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.1 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 424-436 | 49.3 | -1.3 | -7.1 |  |
| consensus_gap | close | 3k+ bets | 170-182 | 48.3 | -3.7 | -4.1 |  |
| consensus_gap | close | <1k bets | 106-127 | 45.5 | -3.4 | -12.4 |  |
| consensus_gap | close | pin $1-2k | 210-202 | 51.0 | 0.1 | 3.9 |  |
| consensus_gap | close | pin $2k+ | 223-208 | 51.7 | -2.4 | -3.3 |  |
| consensus_gap | close | pin limit <$1k | 76-64 | 54.3 | 4.4 | 5.0 |  |
| consensus_gap+follow_move | close | 1-3k bets | 153-126 | 54.8 | 2.8 | 0.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 286-170 | 62.7 | 3.3 | 2.5 |  |
| consensus_gap+money_moving | close | 1-3k bets | 179-227 | 44.1 | -3.1 | -7.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 111-91 | 55.0 | 4.2 | 10.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 155-157 | 49.7 | 2.7 | 3.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 178-232 | 43.4 | -3.3 | -8.0 |  |
| follow_move+money_level | close | 1-3k bets | 662-475 | 58.2 | 2.7 | -2.9 |  |
| follow_move+money_moving | close | 1-3k bets | 603-649 | 48.2 | -0.1 | -5.3 |  |
| follow_move+pin_move | close | 1-3k bets | 502-493 | 50.5 | 1.1 | -2.2 |  |
| follow_move+pin_value | close | 1-3k bets | 170-148 | 53.5 | 4.1 | 4.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 604-648 | 48.2 | 0.1 | -4.7 |  |
| money_level+money_moving | close | 1-3k bets | 766-672 | 53.3 | 1.0 | -3.9 |  |
| money_level+pin_move | close | 1-3k bets | 383-324 | 54.2 | 1.4 | -1.4 |  |
| money_level+pin_value | close | 1-3k bets | 249-211 | 54.1 | 4.2 | 1.2 |  |
| money_level+sharp_gap | close | 1-3k bets | 749-665 | 53.0 | 0.8 | -3.9 |  |
| money_moving+pin_move | close | 1-3k bets | 400-412 | 49.3 | 1.3 | -0.9 |  |
| money_moving+pin_value | close | 1-3k bets | 222-232 | 48.9 | 0.9 | -1.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1076-1231 | 46.6 | -1.0 | -7.5 |  |
| pin_move+pin_value | close | 1-3k bets | 216-202 | 51.7 | 2.1 | -0.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 404-415 | 49.3 | 1.5 | -0.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 223-238 | 48.4 | 0.4 | -2.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 301-438 | 40.7 | -1.0 | -7.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 164-259 | 38.8 | -2.3 | -7.8 |  |
| consensus_gap+money_delta | close | 1-3k bets | 41-86 | 32.3 | -6.2 | -17.3 |  |
| follow_move+money_delta | close | 1-3k bets | 199-242 | 45.1 | 0.3 | -8.0 |  |
| money_delta+money_level | close | 1-3k bets | 123-114 | 51.9 | 4.3 | 5.3 |  |
| money_delta+money_moving | close | 1-3k bets | 283-402 | 41.3 | -1.2 | -10.3 |  |
| money_delta+pin_value | close | 1-3k bets | 86-72 | 54.4 | 7.3 | 10.2 |  |
| money_delta+sharp_gap | close | 1-3k bets | 282-398 | 41.5 | -1.1 | -9.9 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 145-161 | 47.4 | 2.0 | -2.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-42 | 39.1 | 0.3 | 5.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 68-49 | 58.1 | 10.9 | 12.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 173-178 | 49.3 | 6.2 | 8.8 |  |
| pin_rlm+pin_value | close | 1-3k bets | 51-46 | 52.6 | 6.3 | 14.9 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 184-220 | 45.5 | 4.1 | 5.7 |  |
| money_delta+pin_rlm | close | 1-3k bets | 99-128 | 43.6 | 2.4 | -3.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 179-212 | 45.8 | 4.3 | 6.7 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 33-44 | 42.9 | 2.5 | 3.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 270-338 | 44.4 | 1.4 | -2.1 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 136-179 | 43.2 | 0.2 | -9.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 106-96 | 52.5 | 4.5 | 1.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 263-327 | 44.6 | 1.5 | -1.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 154-153 | 50.2 | 6.2 | 7.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 48-38 | 55.8 | 7.7 | 7.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 270-338 | 44.4 | 1.4 | -2.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-51 | 30.1 | -7.2 | -17.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 145-162 | 47.2 | 4.7 | 3.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 158-257 | 38.1 | -2.9 | -8.9 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 148-185 | 44.4 | 1.4 | -2.3 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 72-113 | 38.9 | -0.4 | -5.6 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 145-162 | 47.2 | 4.7 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 133-221 | 37.6 | -2.1 | -7.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 86-150 | 36.4 | -5.0 | -20.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-45 | 46.4 | -0.9 | 1.3 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 64-57 | 52.9 | -1.3 | -4.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 71-100 | 41.5 | -7.2 | -2.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 52-47 | 52.5 | -0.5 | -1.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -4.9 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 60-62 | 49.2 | 1.5 | -1.2 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 2.9 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 70-101 | 40.9 | -7.4 | -1.5 |  |
| follow_move+money_moving | close | 3k+ bets | 215-260 | 45.3 | -3.0 | -11.0 |  |
| follow_move+pin_move | close | 3k+ bets | 207-224 | 48.0 | -1.7 | -6.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 65-80 | 44.8 | 2.3 | -2.3 |  |
| follow_move+pin_value | close | 3k+ bets | 67-68 | 49.6 | -0.3 | -6.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 100-126 | 44.2 | 1.4 | -4.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 214-259 | 45.2 | -2.6 | -9.8 |  |
| money_moving+pin_move | close | 3k+ bets | 144-191 | 43.0 | -5.1 | -13.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 72-104 | 40.9 | -0.4 | -8.8 |  |
| money_moving+pin_value | close | 3k+ bets | 81-102 | 44.3 | -4.2 | -12.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 96-123 | 43.8 | 1.0 | -5.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 427-498 | 46.2 | -1.4 | -5.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 69-91 | 43.1 | -0.0 | -5.1 |  |
| pin_move+pin_value | close | 3k+ bets | 80-89 | 47.3 | -2.3 | -10.7 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 65-79 | 45.1 | 1.2 | -3.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 142-192 | 42.5 | -5.2 | -13.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-25 | 39.0 | -8.8 | -25.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 65-80 | 44.8 | 2.3 | -2.3 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 74-107 | 40.9 | -0.6 | -9.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-18 | 48.6 | -1.5 | -7.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 81-102 | 44.3 | -4.4 | -12.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 100-126 | 44.2 | 1.4 | -4.5 |  |
| follow_move+money_delta | close | 3k+ bets | 79-105 | 42.9 | -1.1 | -9.1 |  |
| money_level+money_moving | close | 3k+ bets | 269-272 | 49.7 | -2.5 | -8.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 263-269 | 49.4 | -2.5 | -7.7 |  |
| follow_move+money_level | close | 3k+ bets | 217-193 | 52.9 | -3.0 | -10.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 30-29 | 50.8 | 4.1 | 3.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 107-97 | 52.5 | -6.4 | -12.5 |  |
| money_level+pin_move | close | 3k+ bets | 124-134 | 48.1 | -6.2 | -13.8 |  |
| money_level+pin_value | close | 3k+ bets | 83-96 | 46.4 | -3.9 | -13.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.3 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 132-175 | 43.0 | 0.9 | -6.0 |  |
| money_delta+money_moving | close | 3k+ bets | 132-162 | 44.9 | 2.3 | 3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 59-86 | 40.7 | 0.1 | -8.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 75-108 | 41.0 | -0.9 | -10.2 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 72-107 | 40.2 | -1.7 | -11.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-32 | 41.8 | 1.8 | 17.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 39-62 | 38.6 | -2.7 | -13.4 |  |
| money_delta+sharp_gap | close | 3k+ bets | 130-159 | 45.0 | 2.4 | 3.4 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-96 | 43.5 | 0.7 | -5.3 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 37-57 | 39.4 | -0.9 | -10.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-27 | 41.3 | -8.5 | -21.4 |  |
| money_delta+money_level | close | 3k+ bets | 49-49 | 50.0 | 3.6 | 0.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 19-19 | 50.0 | 4.5 | 5.5 |  |
| money_delta+pin_value | close | 3k+ bets | 37-39 | 48.7 | 1.1 | -6.4 |  |
| money_delta+pin_move | close | 3k+ bets | 63-82 | 43.4 | -2.2 | -8.4 |  |
| money_delta+pin_rlm | close | 3k+ bets | 45-55 | 45.0 | 3.4 | 1.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 55-58 | 48.7 | 6.3 | 6.4 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.1 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 191-164 | 53.8 | 0.8 | -8.8 |  |
| money_level+sharp_gap | close | <1k bets | 195-166 | 54.0 | 0.9 | -9.0 |  |
| money_moving+sharp_gap | close | <1k bets | 283-304 | 48.2 | 0.2 | -5.1 |  |
| consensus_gap+money_level | close | <1k bets | 68-47 | 59.1 | -0.5 | -12.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-62 | 41.5 | -5.9 | -14.8 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.3 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-31 | 49.2 | 3.4 | 15.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-64 | 40.7 | -6.3 | -16.1 |  |
| money_level+pin_move | close | <1k bets | 81-80 | 50.3 | -3.2 | -10.0 |  |
| money_level+pin_value | close | <1k bets | 52-50 | 51.0 | 0.9 | -4.3 |  |
| money_moving+pin_move | close | <1k bets | 81-89 | 47.6 | -0.1 | 5.3 |  |
| money_moving+pin_value | close | <1k bets | 49-41 | 54.4 | 6.7 | 17.5 |  |
| pin_move+pin_value | close | <1k bets | 52-47 | 52.5 | 3.1 | 3.0 |  |
| pin_move+sharp_gap | close | <1k bets | 81-90 | 47.4 | -0.7 | 2.8 |  |
| pin_value+sharp_gap | close | <1k bets | 48-40 | 54.5 | 6.6 | 18.0 |  |
| follow_move+money_delta | close | <1k bets | 43-57 | 43.0 | -0.3 | -0.8 |  |
| follow_move+money_moving | close | <1k bets | 146-134 | 52.1 | 3.3 | 2.3 |  |
| follow_move+pin_move | close | <1k bets | 107-106 | 50.2 | -0.1 | 2.8 |  |
| follow_move+sharp_gap | close | <1k bets | 145-134 | 52.0 | 2.8 | 0.6 |  |
| money_delta+money_moving | close | <1k bets | 62-98 | 38.8 | -2.0 | -1.1 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.3 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 62-98 | 38.8 | -2.0 | -1.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.7 | -1.4 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-34 | 42.4 | 2.0 | 9.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-42 | 44.7 | 3.1 | 8.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-45 | 53.1 | 11.6 | 29.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-39 | 51.2 | 10.8 | 27.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.4 | 25.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-68 | 49.6 | 7.1 | 13.2 |  |
| follow_move+money_level | close | <1k bets | 167-109 | 60.5 | 3.0 | -5.0 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -6.2 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.1 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.8 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.7 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.4 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-26 | 52.7 | -2.2 | -17.9 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.8 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.6 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-33 | 51.5 | 6.6 | 32.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.3 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.9 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.6 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.5 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.1 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.6 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-29 | 38.3 | -6.0 | -24.2 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.4 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.6 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -4.0 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.9 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 82-67 | 55.0 | 1.9 | 0.4 |  |
| consensus_gap+money_moving | close | pin $1-2k | 91-105 | 46.4 | -2.3 | 3.6 |  |
| consensus_gap+pin_move | close | pin $1-2k | 81-73 | 52.6 | 0.5 | 6.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-22 | 46.3 | 3.6 | 24.4 |  |
| consensus_gap+pin_value | close | pin $1-2k | 109-118 | 48.0 | 0.8 | -0.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 22-18 | 55.0 | 9.9 | 15.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 89-103 | 46.4 | -1.8 | 4.5 |  |
| follow_move+money_moving | close | pin $1-2k | 337-365 | 48.0 | -0.8 | -4.3 |  |
| follow_move+pin_move | close | pin $1-2k | 368-384 | 48.9 | -1.0 | -3.6 |  |
| follow_move+pin_rlm | close | pin $1-2k | 117-119 | 49.6 | 4.3 | 9.9 |  |
| follow_move+pin_value | close | pin $1-2k | 130-131 | 49.8 | 0.1 | -5.8 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 165-169 | 49.4 | 4.2 | 6.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 341-364 | 48.4 | -0.4 | -3.8 |  |
| money_moving+pin_move | close | pin $1-2k | 293-317 | 48.0 | -0.7 | -1.5 |  |
| money_moving+pin_rlm | close | pin $1-2k | 132-144 | 47.8 | 3.5 | 9.5 |  |
| money_moving+pin_value | close | pin $1-2k | 150-180 | 45.5 | -2.9 | -9.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 162-162 | 50.0 | 4.6 | 8.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 583-647 | 47.4 | -0.9 | -4.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 133-134 | 49.8 | 4.6 | 12.5 |  |
| pin_move+pin_value | close | pin $1-2k | 156-178 | 46.7 | -3.1 | -10.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 128-119 | 51.8 | 5.6 | 13.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 296-322 | 47.9 | -0.6 | -1.9 |  |
| pin_rlm+pin_value | close | pin $1-2k | 33-40 | 45.2 | -3.4 | -9.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 117-119 | 49.6 | 4.3 | 9.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 136-151 | 47.4 | 3.3 | 8.1 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 37-34 | 52.1 | 3.0 | -0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 149-176 | 45.8 | -2.5 | -8.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 165-169 | 49.4 | 4.2 | 6.6 |  |
| follow_move+money_level | close | pin $1-2k | 336-300 | 52.8 | -1.1 | -7.3 |  |
| money_level+rlm_ratio | close | pin $1-2k | 65-55 | 54.2 | 6.5 | 5.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 379-390 | 49.3 | -2.0 | -8.9 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-18 | 37.9 | -4.3 | -12.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 157-217 | 42.0 | -2.1 | -7.1 |  |
| money_level+money_moving | close | pin $1-2k | 381-393 | 49.2 | -2.2 | -9.2 |  |
| consensus_gap+money_level | close | pin $1-2k | 128-102 | 55.7 | -1.2 | -4.9 |  |
| money_level+pin_value | close | pin $1-2k | 175-171 | 50.6 | 0.7 | -5.6 |  |
| money_level+pin_move | close | pin $1-2k | 269-264 | 50.5 | -2.0 | -7.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 96-119 | 44.7 | 0.7 | 4.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 111-134 | 45.3 | -0.2 | 2.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 59-78 | 43.1 | -0.7 | 6.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 78-100 | 43.8 | 0.7 | 5.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 96-120 | 44.4 | 0.5 | 2.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 45-40 | 52.9 | 6.4 | 4.1 |  |
| follow_move+money_delta | close | pin $1-2k | 123-136 | 47.5 | 1.7 | -1.5 |  |
| money_delta+money_moving | close | pin $1-2k | 166-193 | 46.2 | 2.1 | 2.6 |  |
| money_delta+pin_move | close | pin $1-2k | 114-118 | 49.1 | 2.5 | 3.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 77-89 | 46.4 | 3.1 | 4.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 89-96 | 48.1 | 3.6 | 2.7 |  |
| money_delta+sharp_gap | close | pin $1-2k | 166-191 | 46.5 | 2.4 | 3.2 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 68-64 | 51.5 | 3.6 | 0.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 27-32 | 45.8 | 4.7 | 29.5 |  |
| money_delta+pin_value | close | pin $1-2k | 68-63 | 51.9 | 3.9 | 5.7 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 50-80 | 38.5 | -4.7 | -13.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-49 | 38.0 | -11.2 | -26.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 71-56 | 55.9 | -0.7 | -7.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-41 | 30.5 | -6.1 | -37.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 151-109 | 58.1 | -5.1 | -10.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 80-119 | 40.2 | -8.1 | -12.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 70-66 | 51.5 | -0.6 | -4.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 80-84 | 48.8 | 3.7 | 7.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-18 | 25.0 | -10.3 | -45.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 81-123 | 39.7 | -8.5 | -11.7 |  |
| follow_move+money_delta | close | pin $2k+ | 76-107 | 41.5 | 0.9 | -9.5 |  |
| follow_move+money_level | close | pin $2k+ | 288-207 | 58.2 | -0.6 | -5.8 |  |
| follow_move+money_moving | close | pin $2k+ | 248-282 | 46.8 | 0.1 | -6.3 |  |
| follow_move+pin_move | close | pin $2k+ | 333-321 | 50.9 | 1.8 | -0.8 |  |
| follow_move+pin_value | close | pin $2k+ | 75-60 | 55.6 | 6.7 | 12.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 96-144 | 40.0 | 3.1 | -5.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 243-281 | 46.4 | -0.1 | -6.5 |  |
| money_delta+money_level | close | pin $2k+ | 49-46 | 51.6 | 7.0 | 4.8 |  |
| money_delta+money_moving | close | pin $2k+ | 135-199 | 40.4 | 1.6 | -7.1 |  |
| money_delta+pin_move | close | pin $2k+ | 74-113 | 39.6 | -2.1 | -13.5 |  |
| money_delta+pin_value | close | pin $2k+ | 42-46 | 47.7 | 3.0 | -3.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 47-73 | 39.2 | 2.1 | -9.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 133-197 | 40.3 | 1.5 | -7.3 |  |
| money_level+money_moving | close | pin $2k+ | 344-337 | 50.5 | -2.2 | -8.2 |  |
| money_level+pin_move | close | pin $2k+ | 224-186 | 54.6 | -0.9 | -4.5 |  |
| money_level+pin_value | close | pin $2k+ | 111-110 | 50.2 | 0.1 | -6.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 30-33 | 47.6 | 2.7 | -3.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 340-340 | 50.0 | -2.6 | -8.6 |  |
| money_moving+pin_move | close | pin $2k+ | 225-264 | 46.0 | -0.2 | -5.5 |  |
| money_moving+pin_value | close | pin $2k+ | 117-133 | 46.8 | -0.0 | -1.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 96-142 | 40.3 | 3.5 | -4.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 509-619 | 45.1 | -1.1 | -6.7 |  |
| pin_move+pin_value | close | pin $2k+ | 111-101 | 52.4 | 3.5 | 0.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 75-100 | 42.9 | 4.9 | 1.5 |  |
| pin_move+sharp_gap | close | pin $2k+ | 223-265 | 45.7 | -0.5 | -5.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-12 | 50.0 | 4.1 | -3.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 117-137 | 46.1 | -0.9 | -2.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 96-144 | 40.0 | 3.1 | -5.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-37 | 26.0 | -8.3 | -27.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -2.9 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 77-114 | 40.3 | 4.5 | -1.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 153-197 | 43.7 | 6.2 | 4.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 100-169 | 37.2 | 2.0 | -4.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 76-116 | 39.6 | 4.4 | -2.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 86-119 | 42.0 | 5.0 | 1.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 106-134 | 44.2 | 5.4 | 3.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 49-87 | 36.0 | 3.4 | -3.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 77-114 | 40.3 | 4.5 | -1.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 100-171 | 36.9 | 1.7 | -5.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 58-99 | 36.9 | 4.1 | -4.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 75-116 | 39.3 | 3.9 | -3.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 52-97 | 34.9 | -0.4 | -12.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 30-24 | 55.6 | 11.8 | 12.5 |  |
| pin_rlm+pin_value | close | pin $2k+ | 18-26 | 40.9 | -0.3 | 0.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 43-71 | 37.7 | 0.6 | -13.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-16 | 50.0 | 5.2 | 26.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 51-59 | 46.4 | -3.2 | -10.9 |  |
| money_level+money_moving | close | pin limit <$1k | 130-136 | 48.9 | -1.0 | -6.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 126-129 | 49.4 | -0.5 | -5.6 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 215-217 | 49.8 | 0.1 | -2.7 |  |
| consensus_gap+money_level | close | pin limit <$1k | 41-36 | 53.2 | 2.8 | -1.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 27-20 | 57.4 | 8.4 | 17.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 57-48 | 54.3 | 4.8 | 6.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 134-140 | 48.9 | -0.8 | -6.2 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 138-138 | 50.0 | 0.3 | -4.1 |  |
| money_level+pin_move | close | pin limit <$1k | 95-91 | 51.1 | 1.1 | -2.7 |  |
| money_level+pin_value | close | pin limit <$1k | 98-77 | 56.0 | 6.0 | 6.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 81-60 | 57.4 | 7.6 | 12.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 30-17 | 63.8 | 14.2 | 18.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 36-33 | 52.2 | 3.2 | 5.2 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 38-35 | 52.1 | 3.0 | 4.5 |  |
| follow_move+money_level | close | pin limit <$1k | 107-108 | 49.8 | -0.4 | -5.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 115-121 | 48.7 | -1.0 | -6.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 73-51 | 58.9 | 9.0 | 11.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 107-114 | 48.4 | -1.2 | -5.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 85-63 | 57.4 | 7.8 | 12.1 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 108-113 | 48.9 | -0.8 | -4.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 86-68 | 55.8 | 6.1 | 9.0 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 86-80 | 51.8 | 2.1 | -0.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 56-49 | 53.3 | 3.8 | 2.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 75-75 | 50.0 | 0.5 | -1.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-9 | 57.1 | 9.3 | 29.4 |  |
| money_delta+money_level | close | pin limit <$1k | 28-31 | 47.5 | -2.4 | -9.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-14 | 68.9 | 19.4 | 40.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 74-73 | 50.3 | 0.8 | -0.5 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 42-51 | 45.2 | -4.2 | -8.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.8 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 35-32 | 52.2 | 3.3 | 6.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 62-53 | 53.9 | 4.7 | 11.2 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 64-55 | 53.8 | 4.4 | 6.9 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-11 | 70.3 | 20.9 | 46.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 65-55 | 54.2 | 4.9 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.5 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-15 | 62.5 | 12.6 | 19.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 23-25 | 47.9 | -1.2 | -7.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 40-46 | 46.5 | -3.0 | -10.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 50-44 | 53.2 | 3.7 | 2.3 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 83-67 | 55.3 | 5.8 | 6.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 42-39 | 51.9 | 2.5 | -0.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 50-49 | 50.5 | 1.0 | -2.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 78-64 | 54.9 | 5.5 | 5.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 50-46 | 52.1 | 2.6 | 0.1 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 23-23 | 50.0 | 1.0 | -3.8 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 50-44 | 53.2 | 3.7 | 2.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 48-38 | 55.8 | 6.4 | 7.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 83-67 | 55.3 | 5.8 | 6.6 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 6.9 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-25 | 53.7 | 4.2 | 4.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 15.9 | 26.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.6 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 64-77 | 45.4 | 8.3 | 20.8 | 0.45 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.0 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-32 | 39.6 | -10.6 | -23.6 | 0.2 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.6 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-22 | 40.5 | -9.9 | -24.1 | 0.34 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-12 | 50.0 | 10.7 | 17.5 | 1.02 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.8 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.6 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -19.2 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.4 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.6 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 1029-889 | 53.6 | 3.0 | -1.1 | 0.11 |
| follow_move | early | pin $1-2k | 49-41 | 54.4 | 4.8 | 4.0 | -0.4 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 72-66 | 52.2 | 2.3 | -1.1 | -0.14 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.8 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.7 | 43.9 | 0.5 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.2 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.5 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 43.9 | 59.7 | 0.33 |
| money_level | early | <1k bets | 255-172 | 59.7 | 0.9 | -6.5 | -0.22 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 3.1 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.1 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 209-181 | 53.6 | 4.6 | 6.9 | 0.25 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.5 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 151-127 | 54.3 | 3.9 | 5.3 | 0.18 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.8 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.2 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 69-74 | 48.3 | -0.9 | -8.8 | 0.11 |
| pin_value | early | pin $1-2k | 22-34 | 39.3 | -8.2 | -26.3 | 0.2 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 61-51 | 54.5 | 4.7 | 3.1 | 0.05 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.2 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.1 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 507-538 | 48.5 | -1.9 | -8.4 | 0.44 |
| consensus_gap | early | pin $1-2k | 29-33 | 46.8 | -3.0 | -12.9 | 0.37 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-43 | 40.3 | -9.8 | -19.2 | 0.21 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.9 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.5 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.7 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.2 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.2 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.0 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.7 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.8 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.3 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.5 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.8 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.6 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.6 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -20.0 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.2 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.5 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.8 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.3 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.8 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.3 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.4 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.4 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.9 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.9 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.9 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.5 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.4 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.1 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 80-69 | 53.7 | -0.1 | 0.2 | 0.98 |
| consensus_gap+money_level | early | <1k bets | 65-43 | 60.2 | -3.7 | -7.6 | -0.04 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 123-58 | 68.0 | 7.9 | -0.0 | 0.03 |
| follow_move+sharp_gap | early | <1k bets | 104-61 | 63.0 | 13.7 | 24.3 | 0.45 |
| money_level+sharp_gap | early | <1k bets | 143-92 | 60.9 | 4.8 | -0.9 | 0.01 |
| follow_move+money_moving | early | <1k bets | 74-51 | 59.2 | 8.1 | 20.7 | 0.41 |
| money_level+money_moving | early | <1k bets | 88-57 | 60.7 | 3.4 | -2.9 | -0.08 |
| money_moving+sharp_gap | early | <1k bets | 94-77 | 55.0 | 6.7 | 15.6 | 0.34 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.6 | -4.6 | 0.59 |
| follow_move+money_delta | early | <1k bets | 6-6 | 50.0 | 10.7 | 40.1 | 1.34 |
| money_delta+money_level | early | <1k bets | 4-5 | 44.4 | 1.6 | -7.0 | 1.5 |
| money_delta+money_moving | early | <1k bets | 11-12 | 47.8 | 9.0 | 14.3 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 10-10 | 50.0 | 11.7 | 21.9 | 1.23 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 64-77 | 45.4 | 8.3 | 20.8 | 0.45 |
| money_moving+rlm_quiet | early | <1k bets | 23-25 | 47.9 | 9.1 | 51.7 | 0.62 |
| rlm_quiet+sharp_gap | early | <1k bets | 30-28 | 51.7 | 14.3 | 50.2 | 0.24 |
| follow_move+rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.7 | 43.9 | 0.5 |
| rlm_quiet+rlm_ratio | early | <1k bets | 27-22 | 55.1 | 18.2 | 66.1 | 0.1 |
| rlm_ratio+sharp_gap | early | <1k bets | 40-35 | 53.3 | 14.7 | 43.9 | 0.5 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.0 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.3 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-32 | 45.8 | -1.6 | -14.3 | 0.22 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.3 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.0 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.8 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.7 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.2 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.7 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -19.2 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.8 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.4 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.6 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-15 | 57.1 | 18.1 | 85.7 | 1.0 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.4 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.6 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 4.6 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 4.6 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.7 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.8 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.1 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 1.2 | 6.2 | 0.21 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -17.9 | -20.5 | 0.3 |
| consensus_gap+pin_value | early | pin $1-2k | 10-13 | 43.5 | -0.4 | -19.9 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.0 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.2 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 0.9 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 9-8 | 52.9 | -8.0 | -22.9 | 0.11 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.7 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.6 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -13.6 | 16.0 | -2.38 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -13.2 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -40.8 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -36.8 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.9 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -36.8 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 16-10 | 61.5 | 0.9 | -3.9 | -0.3 |
| money_moving+sharp_gap | early | pin $1-2k | 5-10 | 33.3 | -20.9 | -49.3 | 0.18 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 7-9 | 43.8 | -7.4 | -16.2 | 0.23 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 2.8 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.2 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.7 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.1 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.1 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.6 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-5 | 50.0 | -4.3 | -17.1 | -0.85 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.7 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.4 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 2-3 | 40.0 | -9.4 | -30.0 | 0.12 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.2 | -63.3 | 0.4 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.3 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.0 | -31.3 | 0.13 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 52.9 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -52.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -52.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -52.9 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.7 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.4 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 28-20 | 58.3 | 8.8 | 8.7 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.7 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.2 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.1 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.3 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 23-24 | 48.9 | 0.1 | -7.9 | 0.26 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.0 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.3 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 22-17 | 56.4 | 6.9 | 6.8 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.9 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.4 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.1 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.5 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.0 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.5 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.5 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.9 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.6 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.7 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.5 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.1 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.7 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.3 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 182-265 | 40.7 | -1.1 | -6.8 |  |
| rlm_quiet | close | 3k+ bets | 86-113 | 43.2 | 1.1 | -6.0 |  |
| rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.2 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 110-132 | 45.5 | 1.0 | -0.6 |  |
| rlm_quiet | close | pin $2k+ | 98-132 | 42.6 | 4.6 | 6.5 |  |
| rlm_quiet | close | pin limit <$1k | 49-43 | 53.3 | 4.1 | 2.8 |  |
| pin_move | close | 1-3k bets | 383-352 | 52.1 | 3.1 | 2.4 |  |
| pin_move | close | 3k+ bets | 148-173 | 46.1 | -3.8 | -9.5 |  |
| pin_move | close | <1k bets | 89-85 | 51.1 | 1.4 | 6.8 |  |
| pin_move | close | pin $1-2k | 282-272 | 50.9 | 1.3 | 1.0 |  |
| pin_move | close | pin $2k+ | 258-256 | 50.2 | 1.3 | 0.5 |  |
| pin_move | close | pin limit <$1k | 80-85 | 48.5 | -1.3 | -7.3 |  |
| money_delta | close | 1-3k bets | 192-232 | 45.3 | 2.0 | -5.6 |  |
| money_delta | close | 3k+ bets | 91-100 | 47.6 | 3.8 | 1.2 |  |
| money_delta | close | <1k bets | 47-65 | 42.0 | -1.1 | 11.8 |  |
| money_delta | close | pin $1-2k | 119-126 | 48.6 | 3.3 | 5.6 |  |
| money_delta | close | pin $2k+ | 102-133 | 43.4 | 2.8 | -2.0 |  |
| money_delta | close | pin limit <$1k | 43-36 | 54.4 | 5.3 | 4.5 |  |
| pin_rlm | close | 1-3k bets | 96-123 | 43.8 | 3.0 | -3.0 |  |
| pin_rlm | close | 3k+ bets | 42-59 | 41.6 | 0.7 | -6.4 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.8 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 75-83 | 47.5 | 3.5 | 7.3 |  |
| pin_rlm | close | pin $2k+ | 61-101 | 37.7 | 2.0 | -5.4 |  |
| pin_rlm | close | pin limit <$1k | 24-26 | 48.0 | -1.0 | -7.6 |  |
| follow_move | close | 1-3k bets | 559-566 | 49.7 | 0.5 | -4.1 |  |
| follow_move | close | 3k+ bets | 216-237 | 47.7 | -1.9 | -9.0 |  |
| follow_move | close | <1k bets | 174-155 | 52.9 | 2.8 | 0.1 |  |
| follow_move | close | pin $1-2k | 317-309 | 50.6 | 1.0 | -2.2 |  |
| follow_move | close | pin $2k+ | 305-296 | 50.7 | 1.2 | -0.5 |  |
| follow_move | close | pin limit <$1k | 107-103 | 51.0 | 1.0 | -2.8 |  |
| rlm_ratio | close | 1-3k bets | 142-182 | 43.8 | 2.2 | -1.4 |  |
| rlm_ratio | close | 3k+ bets | 51-80 | 38.9 | -2.8 | -17.0 |  |
| rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 95-94 | 50.3 | 6.0 | 10.9 |  |
| rlm_ratio | close | pin $2k+ | 56-90 | 38.4 | 2.1 | -4.7 |  |
| rlm_ratio | close | pin limit <$1k | 39-33 | 54.2 | 5.0 | 4.1 |  |
| money_level | close | 1-3k bets | 725-557 | 56.6 | 1.4 | -4.1 |  |
| money_level | close | 3k+ bets | 274-260 | 51.3 | -3.5 | -10.5 |  |
| money_level | close | <1k bets | 215-148 | 59.2 | 3.4 | -3.8 |  |
| money_level | close | pin $1-2k | 360-349 | 50.8 | -2.7 | -10.6 |  |
| money_level | close | pin $2k+ | 375-309 | 54.8 | -2.2 | -8.6 |  |
| money_level | close | pin limit <$1k | 114-115 | 49.8 | -0.9 | -5.8 |  |
| sharp_gap | close | 1-3k bets | 576-644 | 47.2 | -0.6 | -7.6 |  |
| sharp_gap | close | 3k+ bets | 223-292 | 43.3 | -4.2 | -13.5 |  |
| sharp_gap | close | <1k bets | 174-167 | 51.0 | 2.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 319-355 | 47.3 | -0.5 | -3.9 |  |
| sharp_gap | close | pin $2k+ | 289-369 | 43.9 | -2.4 | -9.7 |  |
| sharp_gap | close | pin limit <$1k | 110-107 | 50.7 | 1.0 | -3.1 |  |
| money_moving | close | 1-3k bets | 584-641 | 47.7 | -0.2 | -6.9 |  |
| money_moving | close | 3k+ bets | 227-289 | 44.0 | -3.9 | -13.1 |  |
| money_moving | close | <1k bets | 175-165 | 51.5 | 3.1 | 3.3 |  |
| money_moving | close | pin $1-2k | 323-353 | 47.8 | -0.2 | -3.3 |  |
| money_moving | close | pin $2k+ | 294-365 | 44.6 | -1.9 | -8.8 |  |
| money_moving | close | pin limit <$1k | 114-108 | 51.4 | 1.6 | -1.8 |  |
| pin_value | close | 1-3k bets | 271-230 | 54.1 | 4.6 | 5.7 |  |
| pin_value | close | 3k+ bets | 85-103 | 45.2 | -4.5 | -13.9 |  |
| pin_value | close | <1k bets | 67-59 | 53.2 | 4.2 | 9.7 |  |
| pin_value | close | pin $1-2k | 195-190 | 50.6 | 1.3 | -0.9 |  |
| pin_value | close | pin $2k+ | 139-131 | 51.5 | 2.5 | 3.6 |  |
| pin_value | close | pin limit <$1k | 91-72 | 55.8 | 5.7 | 6.1 |  |
| consensus_gap | close | 1-3k bets | 212-156 | 57.6 | 3.8 | 0.7 |  |
| consensus_gap | close | 3k+ bets | 88-85 | 50.9 | -5.0 | -12.8 |  |
| consensus_gap | close | <1k bets | 66-49 | 57.4 | 3.8 | 6.4 |  |
| consensus_gap | close | pin $1-2k | 99-81 | 55.0 | 1.9 | 10.1 |  |
| consensus_gap | close | pin $2k+ | 139-99 | 58.4 | 0.6 | 0.7 |  |
| consensus_gap | close | pin limit <$1k | 25-21 | 54.3 | 5.1 | 3.3 |  |
| follow_move+pin_move | close | 1-3k bets | 276-267 | 50.8 | 2.0 | -0.1 |  |
| money_delta+money_moving | close | 1-3k bets | 141-192 | 42.3 | 0.5 | -9.2 |  |
| money_delta+sharp_gap | close | 1-3k bets | 141-190 | 42.6 | 0.7 | -8.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 568-630 | 47.4 | -0.4 | -7.0 |  |
| consensus_gap+money_level | close | 1-3k bets | 144-73 | 66.4 | 6.0 | 3.5 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 182-265 | 40.7 | -1.1 | -6.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 94-115 | 45.0 | 2.2 | 0.0 |  |
| consensus_gap+follow_move | close | 1-3k bets | 64-46 | 58.2 | 5.6 | 2.0 |  |
| follow_move+money_level | close | 1-3k bets | 288-221 | 56.6 | 1.4 | -2.9 |  |
| money_level+money_moving | close | 1-3k bets | 383-335 | 53.3 | 1.0 | -4.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 376-334 | 53.0 | 0.7 | -4.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 80-74 | 51.9 | 1.6 | -1.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 56-35 | 61.5 | 10.6 | 20.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 67-56 | 54.5 | 5.9 | 9.3 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 81-76 | 51.6 | 1.5 | -2.2 |  |
| follow_move+money_moving | close | 1-3k bets | 296-328 | 47.4 | 0.0 | -4.0 |  |
| follow_move+pin_value | close | 1-3k bets | 95-71 | 57.2 | 6.9 | 14.0 |  |
| follow_move+sharp_gap | close | 1-3k bets | 296-329 | 47.4 | -0.0 | -4.3 |  |
| money_level+pin_move | close | 1-3k bets | 189-147 | 56.2 | 3.2 | 2.0 |  |
| money_level+pin_value | close | 1-3k bets | 137-110 | 55.5 | 5.0 | 3.4 |  |
| money_moving+pin_move | close | 1-3k bets | 205-199 | 50.7 | 3.5 | 1.7 |  |
| money_moving+pin_value | close | 1-3k bets | 120-110 | 52.2 | 3.5 | 2.1 |  |
| pin_move+pin_value | close | 1-3k bets | 115-101 | 53.2 | 3.1 | 0.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 202-203 | 49.9 | 2.8 | 0.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 119-113 | 51.3 | 2.5 | 0.4 |  |
| follow_move+money_delta | close | 1-3k bets | 103-130 | 44.2 | 1.1 | -7.8 |  |
| money_delta+pin_move | close | 1-3k bets | 74-77 | 49.0 | 5.6 | -2.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 55-95 | 36.7 | -3.8 | -19.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 142-182 | 43.8 | 2.2 | -1.4 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 101-151 | 40.1 | -0.5 | -4.7 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 141-176 | 44.5 | 2.8 | 0.2 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 81-133 | 37.9 | -1.7 | -6.4 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 100-153 | 39.5 | -1.2 | -6.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 142-182 | 43.8 | 2.2 | -1.4 |  |
| money_delta+money_level | close | 1-3k bets | 48-39 | 55.2 | 8.3 | 8.5 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-21 | 32.3 | -6.6 | -32.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 14-14 | 50.0 | 10.3 | 3.2 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 70-101 | 40.9 | 0.0 | -11.4 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-13 | 43.5 | 3.1 | -6.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 29-19 | 60.4 | 14.4 | 17.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 96-118 | 44.9 | 3.9 | -0.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 96-123 | 43.8 | 3.0 | -3.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 47-39 | 54.7 | 8.4 | 6.7 |  |
| consensus_gap+money_delta | close | 1-3k bets | 15-18 | 45.5 | 5.5 | 5.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 82-90 | 47.7 | 6.4 | 7.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 50-71 | 41.3 | 1.5 | -16.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 93-98 | 48.7 | 6.6 | 6.1 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 86-85 | 50.3 | 7.6 | 10.1 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 47-71 | 39.8 | 0.5 | -1.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 82-90 | 47.7 | 6.4 | 7.3 |  |
| money_delta+pin_value | close | 1-3k bets | 41-26 | 61.2 | 15.0 | 25.3 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 25-24 | 51.0 | 2.6 | 18.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 23-16 | 59.0 | 10.7 | 12.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 22-22 | 50.0 | 3.7 | -4.1 |  |
| money_level+money_moving | close | 3k+ bets | 126-151 | 45.5 | -6.8 | -16.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 121-151 | 44.5 | -7.5 | -16.8 |  |
| money_moving+sharp_gap | close | 3k+ bets | 221-286 | 43.6 | -4.0 | -13.1 |  |
| follow_move+money_delta | close | 3k+ bets | 40-57 | 41.2 | -2.1 | -13.3 |  |
| follow_move+money_level | close | 3k+ bets | 97-102 | 48.7 | -7.1 | -17.8 |  |
| follow_move+money_moving | close | 3k+ bets | 111-152 | 42.2 | -5.6 | -17.9 |  |
| follow_move+pin_move | close | 3k+ bets | 114-131 | 46.5 | -3.1 | -9.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 35-47 | 42.7 | 1.7 | -7.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 51-80 | 38.9 | -2.8 | -17.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 108-152 | 41.5 | -5.8 | -17.5 |  |
| money_delta+money_level | close | 3k+ bets | 18-27 | 40.0 | -6.9 | -19.9 |  |
| money_delta+money_moving | close | 3k+ bets | 70-78 | 47.3 | 4.3 | 2.7 |  |
| money_delta+pin_move | close | 3k+ bets | 28-39 | 41.8 | -4.1 | -8.6 |  |
| money_delta+pin_rlm | close | 3k+ bets | 24-27 | 47.1 | 5.7 | 10.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 26-33 | 44.1 | 3.3 | -4.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 70-78 | 47.3 | 4.3 | 2.7 |  |
| money_level+pin_move | close | 3k+ bets | 57-72 | 44.2 | -11.0 | -23.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 4-10 | 28.6 | -17.6 | -44.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 7-17 | 29.2 | -16.9 | -43.8 |  |
| money_moving+pin_move | close | 3k+ bets | 72-106 | 40.4 | -7.8 | -18.4 |  |
| money_moving+pin_rlm | close | 3k+ bets | 41-57 | 41.8 | 1.0 | -5.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 49-79 | 38.3 | -3.4 | -18.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 38-49 | 43.7 | 1.2 | -3.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 32-45 | 41.6 | -0.9 | -13.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 70-107 | 39.5 | -8.3 | -18.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 35-47 | 42.7 | 1.7 | -7.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 42-59 | 41.6 | 0.7 | -6.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 51-80 | 38.9 | -2.8 | -17.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 62-51 | 54.9 | -5.5 | -11.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 37-48 | 43.5 | -9.3 | -20.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-49 | 41.7 | -10.5 | -22.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 86-113 | 43.2 | 1.1 | -6.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 48-64 | 42.9 | 0.4 | -6.6 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 28-37 | 43.1 | 2.0 | -5.9 |  |
| money_level+pin_value | close | 3k+ bets | 35-53 | 39.8 | -10.9 | -25.3 |  |
| money_moving+pin_value | close | 3k+ bets | 40-53 | 43.0 | -6.6 | -17.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 40-54 | 42.6 | -7.2 | -18.5 |  |
| consensus_gap+follow_move | close | 3k+ bets | 33-30 | 52.4 | -5.2 | -12.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 24-29 | 45.3 | -3.8 | -11.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 49-74 | 39.8 | -2.2 | -15.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 50-74 | 40.3 | -1.6 | -14.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 26-38 | 40.6 | 1.0 | -9.9 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 39-60 | 39.4 | -1.1 | -13.9 |  |
| pin_move+pin_value | close | 3k+ bets | 46-49 | 48.4 | -1.7 | -8.5 |  |
| follow_move+pin_value | close | 3k+ bets | 33-35 | 48.5 | -1.8 | -8.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 11-9 | 55.0 | 13.1 | 16.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 29-28 | 50.9 | -4.0 | -10.1 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 1.1 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 19-20 | 48.7 | -0.5 | -4.7 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | -5.5 | -15.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -3.8 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.3 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-10 | 50.0 | 0.9 | -5.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-8 | 50.0 | 0.4 | -4.7 |  |
| consensus_gap+money_level | close | <1k bets | 49-20 | 71.0 | 9.5 | 3.6 |  |
| consensus_gap+money_moving | close | <1k bets | 27-22 | 55.1 | 2.2 | 8.5 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | 0.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-23 | 54.0 | 1.5 | 7.1 |  |
| follow_move+pin_move | close | <1k bets | 65-61 | 51.6 | 1.7 | 11.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.2 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 113-82 | 57.9 | 4.7 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 34-32 | 51.5 | 1.5 | -3.0 |  |
| money_level+sharp_gap | close | <1k bets | 114-84 | 57.6 | 4.3 | -3.1 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.3 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 170-163 | 51.1 | 2.9 | 3.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-22 | 53.2 | 8.2 | 44.8 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.5 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 89-69 | 56.3 | 8.2 | 14.8 |  |
| follow_move+sharp_gap | close | <1k bets | 86-69 | 55.5 | 7.3 | 14.0 |  |
| money_level+pin_move | close | <1k bets | 47-42 | 52.8 | -0.2 | -4.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-32 | 52.9 | 11.3 | 33.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-31 | 53.0 | 11.3 | 34.5 |  |
| follow_move+money_delta | close | <1k bets | 25-36 | 41.0 | -2.9 | 2.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.3 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 14.1 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 35-52 | 40.2 | -1.0 | 17.4 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.5 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.6 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 27.1 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-24 | 41.5 | 0.5 | 15.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-26 | 40.9 | -0.6 | 11.7 |  |
| money_delta+sharp_gap | close | <1k bets | 35-52 | 40.2 | -1.0 | 17.4 |  |
| money_moving+pin_move | close | <1k bets | 45-45 | 50.0 | 2.4 | 16.9 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 1.8 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.2 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.2 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 4.7 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 45-45 | 50.0 | 2.4 | 16.9 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 13.6 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 13.5 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.3 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 1.8 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.8 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 22.1 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-29 | 51.7 | 10.7 | 35.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-42 | 49.4 | 7.1 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 20-6 | 76.9 | 17.4 | 19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -2.8 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 90-49 | 64.7 | 7.9 | 5.2 |  |
| money_delta+money_level | close | <1k bets | 6-11 | 35.3 | -9.9 | -28.8 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -13.9 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.4 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 16.9 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.6 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.0 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 54.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 86-98 | 46.7 | 3.1 | 6.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 86-98 | 46.7 | 3.1 | 6.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 314-346 | 47.6 | -0.3 | -3.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 40-21 | 65.6 | 10.8 | 13.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 63-45 | 58.3 | 0.9 | -4.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 36-40 | 47.4 | -2.0 | 13.6 |  |
| consensus_gap+pin_move | close | pin $1-2k | 37-29 | 56.1 | 4.1 | 8.0 |  |
| consensus_gap+pin_value | close | pin $1-2k | 42-47 | 47.2 | -1.6 | 2.6 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 36-40 | 47.4 | -2.0 | 13.9 |  |
| follow_move+money_level | close | pin $1-2k | 155-129 | 54.6 | 0.8 | -3.9 |  |
| follow_move+money_moving | close | pin $1-2k | 182-175 | 51.0 | 3.1 | 3.1 |  |
| follow_move+pin_move | close | pin $1-2k | 202-207 | 49.4 | 0.0 | -0.8 |  |
| follow_move+pin_value | close | pin $1-2k | 73-63 | 53.7 | 3.6 | 1.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 183-177 | 50.8 | 2.8 | 2.9 |  |
| money_level+money_moving | close | pin $1-2k | 182-195 | 48.3 | -2.9 | -11.5 |  |
| money_level+pin_move | close | pin $1-2k | 126-127 | 49.8 | -2.6 | -8.9 |  |
| money_level+pin_value | close | pin $1-2k | 99-93 | 51.6 | 1.4 | -3.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 179-196 | 47.7 | -3.2 | -12.1 |  |
| money_moving+pin_move | close | pin $1-2k | 147-150 | 49.5 | 1.2 | 2.3 |  |
| money_moving+pin_value | close | pin $1-2k | 83-82 | 50.3 | 1.5 | 2.4 |  |
| pin_move+pin_value | close | pin $1-2k | 84-87 | 49.1 | -1.1 | -7.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 147-156 | 48.5 | 0.5 | 0.5 |  |
| pin_value+sharp_gap | close | pin $1-2k | 82-81 | 50.3 | 1.5 | 2.5 |  |
| follow_move+money_delta | close | pin $1-2k | 68-77 | 46.9 | 1.5 | -2.2 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 110-132 | 45.5 | 1.0 | -0.6 |  |
| money_delta+pin_move | close | pin $1-2k | 55-53 | 50.9 | 5.3 | 7.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 38-54 | 41.3 | -2.1 | -9.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 77-85 | 47.5 | 2.1 | 7.7 |  |
| follow_move+pin_rlm | close | pin $1-2k | 68-67 | 50.4 | 5.8 | 15.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 95-94 | 50.3 | 6.0 | 10.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 75-72 | 51.0 | 6.1 | 15.3 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 71-63 | 53.0 | 7.6 | 20.6 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 44-51 | 46.3 | 2.8 | 15.0 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 68-67 | 50.4 | 5.8 | 15.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 75-83 | 47.5 | 3.5 | 7.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 58-67 | 46.4 | 3.3 | 10.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 72-78 | 48.0 | 4.1 | 9.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 95-94 | 50.3 | 6.0 | 10.9 |  |
| money_delta+money_level | close | pin $1-2k | 26-26 | 50.0 | 2.5 | -2.8 |  |
| money_delta+pin_rlm | close | pin $1-2k | 40-46 | 46.5 | 3.8 | 1.3 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 47-54 | 46.5 | 3.2 | 0.4 |  |
| money_level+pin_rlm | close | pin $1-2k | 16-16 | 50.0 | 4.0 | -1.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 25-21 | 54.3 | 8.1 | 5.4 |  |
| money_moving+pin_rlm | close | pin $1-2k | 74-78 | 48.7 | 4.4 | 10.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 94-90 | 51.1 | 6.7 | 12.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 73-78 | 48.3 | 4.5 | 10.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-7 | 53.3 | 10.8 | 4.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-26 | 45.8 | -3.1 | -11.5 |  |
| money_delta+pin_value | close | pin $1-2k | 29-20 | 59.2 | 12.3 | 31.9 |  |
| consensus_gap+money_delta | close | pin $1-2k | 10-6 | 62.5 | 22.6 | 129.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 8-4 | 66.7 | 23.0 | 31.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 18-15 | 54.5 | 5.9 | 4.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 19-13 | 59.4 | 10.9 | 13.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-4 | 60.0 | 13.7 | 20.2 |  |
| follow_move+pin_move | close | pin $2k+ | 199-194 | 50.6 | 1.7 | 0.6 |  |
| consensus_gap+money_level | close | pin $2k+ | 96-61 | 61.1 | -2.2 | -6.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 98-132 | 42.6 | 4.6 | 6.5 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 70-91 | 43.5 | 4.7 | 4.8 |  |
| money_level+money_moving | close | pin $2k+ | 192-200 | 49.0 | -3.6 | -10.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 188-202 | 48.2 | -4.3 | -11.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 287-362 | 44.2 | -2.1 | -9.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 46-38 | 54.8 | 6.6 | 9.4 |  |
| follow_move+money_level | close | pin $2k+ | 148-118 | 55.6 | -2.7 | -8.7 |  |
| follow_move+money_moving | close | pin $2k+ | 138-175 | 44.1 | -2.0 | -8.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 132-173 | 43.3 | -2.5 | -9.2 |  |
| money_level+pin_move | close | pin $2k+ | 123-94 | 56.7 | 0.5 | -1.8 |  |
| money_moving+pin_move | close | pin $2k+ | 128-151 | 45.9 | -0.2 | -4.2 |  |
| pin_move+sharp_gap | close | pin $2k+ | 126-151 | 45.5 | -0.5 | -4.4 |  |
| money_delta+money_level | close | pin $2k+ | 24-24 | 50.0 | 4.7 | 2.1 |  |
| money_delta+money_moving | close | pin $2k+ | 78-114 | 40.6 | 1.6 | -4.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 78-113 | 40.8 | 1.8 | -4.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 49-56 | 46.7 | -6.0 | -13.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 48-57 | 45.7 | -6.6 | -13.3 |  |
| money_level+pin_value | close | pin $2k+ | 56-59 | 48.7 | -2.0 | -9.4 |  |
| money_moving+pin_value | close | pin $2k+ | 61-69 | 46.9 | -1.4 | -8.4 |  |
| pin_value+sharp_gap | close | pin $2k+ | 61-72 | 45.9 | -2.8 | -10.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-15 | 37.5 | -1.7 | -21.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 15-14 | 51.7 | 6.6 | -0.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 61-99 | 38.1 | 2.5 | -4.2 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 61-101 | 37.7 | 2.0 | -5.4 |  |
| follow_move+money_delta | close | pin $2k+ | 45-67 | 40.2 | 0.3 | -9.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 56-90 | 38.4 | 2.1 | -4.7 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 28-48 | 36.8 | 0.5 | -10.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 56-89 | 38.6 | 2.5 | -4.1 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 56-90 | 38.4 | 2.1 | -4.7 |  |
| money_level+rlm_ratio | close | pin $2k+ | 16-20 | 44.4 | 0.4 | -12.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 44-28 | 61.1 | 0.9 | -0.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 46-32 | 59.0 | 4.5 | 8.9 |  |
| follow_move+pin_value | close | pin $2k+ | 42-29 | 59.2 | 8.6 | 24.9 |  |
| pin_move+pin_value | close | pin $2k+ | 65-56 | 53.7 | 3.7 | 0.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 49-71 | 40.8 | 5.5 | 3.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 49-71 | 40.8 | 5.5 | 3.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-9 | 57.1 | 8.0 | 54.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 48-78 | 38.1 | 2.6 | -2.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 47-77 | 37.9 | 2.2 | -2.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 27-49 | 35.5 | -1.2 | -13.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 36-65 | 35.6 | 2.4 | -2.0 |  |
| money_delta+pin_move | close | pin $2k+ | 43-63 | 40.6 | -0.7 | -7.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 31-57 | 35.2 | -0.5 | -11.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 54-71 | 43.2 | 6.3 | 6.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 47-62 | 43.1 | 5.9 | 3.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 35-58 | 37.6 | 4.3 | 3.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 11-13 | 45.8 | 4.1 | -3.3 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | 0.2 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 24-24 | 50.0 | 3.6 | 4.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-5 | 54.5 | 14.9 | 18.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-5 | 61.5 | 13.0 | 16.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 12-13 | 48.0 | 3.4 | -9.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-7 | 61.1 | 12.1 | 16.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 12-11 | 52.2 | 1.5 | -1.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 13-16 | 44.8 | -3.9 | -14.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 20-17 | 54.1 | 4.5 | 2.5 |  |
| follow_move+money_level | close | pin limit <$1k | 52-54 | 49.1 | -1.5 | -7.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 67-66 | 50.4 | 0.7 | -3.4 |  |
| follow_move+pin_value | close | pin limit <$1k | 36-28 | 56.2 | 6.0 | 6.9 |  |
| money_level+money_moving | close | pin limit <$1k | 60-59 | 50.4 | 0.1 | -4.1 |  |
| money_level+pin_value | close | pin limit <$1k | 51-44 | 53.7 | 3.1 | 1.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 48-38 | 55.8 | 5.9 | 6.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 54-61 | 47.0 | -2.8 | -10.1 |  |
| money_level+pin_move | close | pin limit <$1k | 44-43 | 50.6 | 0.2 | -3.8 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 109-104 | 51.2 | 1.5 | -2.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 39-35 | 52.7 | 2.5 | 0.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 49-43 | 53.3 | 4.1 | 2.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 47-52 | 47.5 | -2.2 | -9.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 5-3 | 62.5 | 15.4 | 20.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 11-10 | 52.4 | 3.2 | -0.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.5 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.5 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 3.8 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 13-17 | 43.3 | -5.4 | -17.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 20-22 | 47.6 | -1.3 | -8.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 18-22 | 45.0 | -3.9 | -13.5 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 39-33 | 54.2 | 5.0 | 4.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 66-65 | 50.4 | 0.7 | -3.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 32-30 | 51.6 | 2.5 | -0.8 |  |
| money_delta+pin_move | close | pin limit <$1k | 13-21 | 38.2 | -10.6 | -26.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 11-15 | 42.3 | -6.3 | -18.4 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 14-8 | 63.6 | 15.2 | 22.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 17-18 | 48.6 | -0.2 | -6.4 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 32-30 | 51.6 | 2.5 | -0.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 24-26 | 48.0 | -1.0 | -7.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 30-23 | 56.6 | 7.6 | 9.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 38-32 | 54.3 | 5.2 | 4.4 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 24-26 | 48.0 | -1.0 | -7.6 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 20-25 | 44.4 | -4.6 | -14.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 18-24 | 42.9 | -6.1 | -17.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 44-51 | 46.3 | -3.3 | -11.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 9-13 | 40.9 | -7.6 | -20.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 18-22 | 45.0 | -3.9 | -13.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 24-26 | 48.0 | -1.0 | -7.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 27-20 | 57.4 | 8.5 | 10.7 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 30-23 | 56.6 | 7.6 | 9.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 39-33 | 54.2 | 5.0 | 4.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 18-6 | 75.0 | 25.5 | 43.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 13-8 | 61.9 | 12.5 | 18.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 9-8 | 52.9 | 3.6 | 1.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 47-40 | 54.0 | 4.1 | 2.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 56-58 | 49.1 | -1.2 | -6.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-7 | 50.0 | 0.7 | -4.3 |  |
| money_delta+money_level | close | pin limit <$1k | 3-12 | 20.0 | -29.4 | -61.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -3.4 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-11 | 42.1 | -7.4 | -19.2 |  |
| rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.5 | 20.8 | 0.61 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.0 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.7 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-24 | 40.0 | -10.7 | -21.0 | 0.17 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.2 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-16 | 38.5 | -11.5 | -26.2 | 0.39 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.7 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.5 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 630-554 | 53.2 | 3.4 | 1.8 | 0.06 |
| follow_move | early | pin $1-2k | 22-23 | 48.9 | 2.8 | 1.1 | -0.51 |
| follow_move | early | pin limit <$1k | 25-26 | 49.0 | -0.2 | -4.2 | -0.19 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.4 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.1 | 51.0 | 0.68 |
| money_level | early | <1k bets | 111-80 | 58.1 | -0.1 | -8.4 | -0.34 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.3 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 10.7 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 89-80 | 52.7 | 3.1 | 10.3 | 0.13 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.6 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.0 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 71-55 | 56.3 | 7.3 | 22.3 | 0.35 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 36.0 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-35 | 47.8 | -2.0 | -9.8 | 0.1 |
| pin_value | early | pin $1-2k | 9-15 | 37.5 | -11.5 | -29.8 | 0.32 |
| pin_value | early | pin limit <$1k | 24-21 | 53.3 | 3.2 | 1.0 | -0.01 |
| consensus_gap | early | <1k bets | 327-300 | 52.2 | 0.1 | -4.4 | 0.5 |
| consensus_gap | early | pin $1-2k | 17-12 | 58.6 | 4.7 | 6.9 | 0.17 |
| consensus_gap | early | pin limit <$1k | 11-9 | 55.0 | 4.6 | 4.1 | 0.03 |
| follow_move+money_level | early | <1k bets | 45-23 | 66.2 | 7.4 | -1.9 | 0.03 |
| follow_move+sharp_gap | early | <1k bets | 39-32 | 54.9 | 6.9 | 28.1 | 0.42 |
| money_level+sharp_gap | early | <1k bets | 62-44 | 58.5 | 2.8 | -4.3 | -0.2 |
| follow_move+money_moving | early | <1k bets | 32-26 | 55.2 | 6.9 | 36.8 | 0.49 |
| money_level+money_moving | early | <1k bets | 37-21 | 63.8 | 8.1 | 4.9 | 0.13 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | 0.0 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.5 | 20.8 | 0.61 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.4 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.4 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-17 | 43.3 | 4.6 | 63.4 | 0.54 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.4 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 54-35 | 60.7 | 5.7 | 14.3 | 1.06 |
| money_moving+rlm_quiet | early | <1k bets | 14-16 | 46.7 | 6.0 | 69.5 | 0.77 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 16.7 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 46-35 | 56.8 | 9.6 | 38.4 | 0.5 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 11.9 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -1.9 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.4 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.8 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.0 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.9 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.7 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.0 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.7 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.5 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-9 | 60.9 | 12.6 | 14.2 | -0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.2 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.6 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.7 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.2 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.8 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.1 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.5 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.5 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.5 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -40.6 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 36.2 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 34.8 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.7 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -30.5 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -30.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.7 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -27.6 | -63.3 | 0.4 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.0 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -46.5 | 0.23 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -69.5 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.2 | -43.4 | -0.4 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 5-3 | 62.5 | 15.5 | 15.5 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -28.3 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.5 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.5 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.5 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 6.1 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.1 | -31.3 | 0.13 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 18.3 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 15.2 | 27.3 | -1.95 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 1-1 | 50.0 | 0.0 | 7.0 | -1.15 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.5 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 54.0 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 2-1 | 66.7 | 5.0 | 16.7 | 0.3 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.5 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.5 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.8 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -1.2 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 11.0 | 13.6 | -0.1 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.9 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.7 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.5 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.7 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.2 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.4 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.0 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.2 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.4 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.1 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.1 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.1 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 19.7 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.4 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.1 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.3 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 35.1 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -44.0 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.7 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.5 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.3 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.7 | 90.9 | 0.0 |
