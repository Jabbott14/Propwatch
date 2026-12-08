# CBB scorecard

Generated 2026-12-08 23:21 UTC. 1500 graded games (5 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 801 on or after it (forward).**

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
sample ran **47.1% favourites** (n=1497) and **50.3% overs** (n=1500) and **71.4% moneyline favourites** (n=1346).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=801 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 36-49 | 42.4 | 38.3 | 4.1 | +16.48 | 19.4 | 0.62 | 44.7 | DROP: below break-even |
| pin_move | both | 16-27 | 37.2 | 51.0 | -13.8 | -11.41 | -26.5 | 0.38 | 46.5 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 36.5 | 8.0 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 737-662 | 52.7 | 49.7 | 3.0 | +0.88 | 0.1 | 0.07 | 38.7 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 39.6 | 3.7 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 113-80 | 58.5 | 58.3 | 0.2 | -14.19 | -7.4 | -0.35 | 35.2 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 90-80 | 52.9 | 49.6 | 3.3 | +18.35 | 10.8 | 0.12 | 42.4 | no edge shown yet |
| money_moving | both | 72-55 | 56.7 | 49.1 | 7.6 | +28.94 | 22.8 | 0.34 | 45.7 | no edge shown yet |
| pin_value | both | 33-36 | 47.8 | 49.8 | -2.0 | -6.71 | -9.7 | 0.11 | 39.1 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 381-346 | 52.4 | 52.4 | 0.0 | -34.5 | -4.7 | 0.46 | 46.8 | no edge shown yet |
| follow_move+money_level | both | 45-23 | 66.2 | 58.9 | 7.3 | -1.32 | -1.9 | 0.03 | 38.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 39-32 | 54.9 | 48.0 | 6.9 | +19.97 | 28.1 | 0.42 | 43.7 | no edge shown yet |
| money_level+sharp_gap | both | 63-44 | 58.9 | 55.9 | 3.0 | -3.7 | -3.5 | -0.21 | 37.4 | no edge shown yet |
| follow_move+money_moving | both | 32-26 | 55.2 | 48.2 | 7.0 | +21.34 | 36.8 | 0.49 | 43.1 | no edge shown yet |
| money_level+money_moving | both | 38-21 | 64.4 | 55.7 | 8.7 | +3.69 | 6.3 | 0.11 | 40.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 37-22 | 62.7 | 62.9 | -0.2 | -2.88 | -4.9 | -0.39 | 32.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 36-49 | 42.4 | 38.3 | 4.1 | +16.48 | 19.4 | 0.62 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 39.6 | 3.7 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 37.5 | 8.6 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 13-17 | 43.3 | 38.4 | 4.9 | +19.01 | 63.4 | 0.54 | 46.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 39.6 | 3.7 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 59-36 | 62.1 | 55.4 | 6.7 | +14.06 | 14.8 | 1.03 | 55.8 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 14-16 | 46.7 | 40.4 | 6.2 | +20.85 | 69.5 | 0.77 | 46.7 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 38.1 | 16.9 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 47-35 | 57.3 | 47.2 | 10.1 | +31.95 | 39.0 | 0.48 | 47.6 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.3 | 11.9 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 24-21 | 53.3 | 55.3 | -2.0 | +1.85 | 4.1 | -0.09 | 37.8 | no edge shown yet |
| money_level+rlm_ratio | both | 4-7 | 36.4 | 44.5 | -8.1 | -3.01 | -27.4 | 1.05 | 72.7 | keep collecting (11/30) |
| follow_move+pin_move | both | 7-13 | 35.0 | 47.7 | -12.7 | -4.92 | -24.6 | 0.5 | 45.0 | keep collecting (20/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 37.7 | 22.3 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.6 | -14.6 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 36.5 | 8.0 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 37.7 | 22.3 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 36.5 | 8.0 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 8-7 | 53.3 | 50.1 | 3.3 | +0.32 | 2.1 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 4-3 | 57.1 | 55.8 | 1.3 | +0.36 | 5.2 | -0.3 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 14-9 | 60.9 | 48.4 | 12.5 | +3.27 | 14.2 | -0.07 | 34.8 | keep collecting (23/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.8 | -13.4 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.4 | 3.7 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-13 | 35.0 | 50.4 | -15.4 | -6.63 | -33.1 | 0.36 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 52.9 | 18.5 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.3 | -21.0 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 39.6 | 60.4 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 40.6 | -40.6 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.2 | 36.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 40.1 | 34.9 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 48.9 | 1.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.6 | -39.6 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 21-36 | 36.8 | 33.0 | 3.8 | +15.75 | 27.6 | 0.6 | 40.4 | DROP: below break-even |
| rlm_quiet | total | 15-13 | 53.6 | 48.9 | 4.6 | +0.72 | 2.6 | 0.64 | 53.6 | keep collecting (28/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.6 | -23.3 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 48.7 | -23.7 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-12 | 45.5 | 50.0 | -4.5 | -2.82 | -12.8 | 0.32 | 50.0 | keep collecting (22/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.2 | 3.1 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 48.9 | 17.7 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 282-230 | 55.1 | 48.8 | 6.2 | +13.74 | 2.7 | -0.07 | 39.6 | no edge shown yet |
| follow_move | spread | 196-183 | 51.7 | 50.5 | 1.2 | -0.43 | -0.1 | 0.04 | 32.2 | no edge shown yet |
| follow_move | total | 259-249 | 51.0 | 50.0 | 1.0 | -12.43 | -2.4 | 0.24 | 42.5 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 33.7 | 1.1 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 48.9 | 12.6 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 68-42 | 61.8 | 64.0 | -2.2 | -17.06 | -15.5 | -0.43 | 35.5 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-37 | 54.3 | 50.8 | 3.5 | +2.92 | 3.6 | -0.3 | 34.6 | no edge shown yet |
| sharp_gap | moneyline | 48-48 | 50.0 | 49.2 | 0.8 | +12.2 | 12.7 | -0.16 | 41.7 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 53.9 | -53.9 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 42-30 | 58.3 | 50.0 | 8.3 | +8.15 | 11.3 | 0.42 | 41.7 | no edge shown yet |
| money_moving | moneyline | 36-32 | 52.9 | 48.3 | 4.7 | +19.13 | 28.1 | 0.38 | 50.0 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 53.9 | -53.9 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 36-21 | 63.2 | 49.9 | 13.3 | +11.81 | 20.7 | 0.19 | 38.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.6 | -56.6 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-18 | 45.5 | 48.7 | -3.2 | -5.01 | -15.2 | 0.24 | 36.4 | no edge shown yet |
| pin_value | total | 18-15 | 54.5 | 50.4 | 4.2 | +1.3 | 3.9 | -0.27 | 36.4 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 181-178 | 50.4 | 55.2 | -4.8 | -43.32 | -12.1 | 0.44 | 47.4 | no edge shown yet |
| consensus_gap | spread | 84-60 | 58.3 | 48.9 | 9.4 | +12.28 | 8.5 | 0.33 | 41.0 | no edge shown yet |
| consensus_gap | total | 116-108 | 51.8 | 50.0 | 1.8 | -3.46 | -1.5 | 0.57 | 49.6 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 65.6 | -1.1 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-36 | 36.8 | 33.0 | 3.8 | +15.75 | 27.6 | 0.6 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-15 | 34.8 | 33.7 | 1.1 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-18 | 51.4 | 46.3 | 5.1 | +15.74 | 42.5 | -0.04 | 32.4 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-11 | 38.9 | 32.4 | 6.5 | +19.56 | 108.7 | 0.04 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 7-12 | 36.8 | 32.3 | 4.5 | +18.56 | 97.7 | 0.32 | 42.1 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 8-15 | 34.8 | 33.7 | 1.1 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 36-19 | 65.5 | 59.7 | 5.8 | +10.34 | 18.8 | 0.78 | 47.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | moneyline | 10-6 | 62.5 | 54.9 | 7.6 | +7.95 | 49.7 | 1.19 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 18-14 | 56.2 | 57.4 | -1.2 | +3.48 | 10.9 | -0.16 | 40.6 | no edge shown yet |
| money_level+money_moving | moneyline | 19-11 | 63.3 | 60.5 | 2.8 | -3.54 | -11.8 | 0.26 | 43.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 35-25 | 58.3 | 59.9 | -1.5 | -10.08 | -16.8 | -0.5 | 35.0 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 22-22 | 50.0 | 44.6 | 5.4 | +22.22 | 50.5 | 0.57 | 54.5 | no edge shown yet |
| follow_move+money_level | moneyline | 27-11 | 71.1 | 65.6 | 5.5 | -5.72 | -15.1 | -0.31 | 28.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 18-15 | 54.5 | 47.0 | 7.5 | +19.57 | 59.3 | 0.31 | 39.4 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 36.2 | 3.8 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 33.1 | 16.9 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.8 | -69.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.8 | -69.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.8 | -69.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 38.1 | -18.1 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.4 | -43.4 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.2 | 3.1 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.2 | 3.1 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.2 | 36.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.2 | 36.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.2 | 36.4 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 40.1 | 34.9 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 40.1 | -15.1 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 69.8 | -69.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 1-1 | 50.0 | 69.8 | -19.8 | -0.33 | -16.6 | 0.45 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 30.2 | 69.8 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | redundant -- identical record to money_level alone, not independent confirmation |
| follow_move+money_moving | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+money_moving | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 0-2 | 0.0 | 53.9 | -53.9 | -2.0 | -100.0 | 3.0 | 100.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 1-5 | 16.7 | 47.4 | -30.7 | -4.17 | -69.5 | 0.5 | 33.3 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 47.6 | 22.4 | +2.91 | 29.1 | 0.1 | 30.0 | keep collecting (10/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.2 | -29.2 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.2 | -9.2 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.5 | 10.3 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 20-13 | 60.6 | 49.8 | 10.8 | +5.23 | 15.8 | 0.79 | 54.5 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.6 | 10.2 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 14-10 | 58.3 | 49.6 | 8.8 | +2.77 | 11.6 | 0.54 | 45.8 | keep collecting (24/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.7 | 17.2 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 15-13 | 53.6 | 48.9 | 4.6 | +0.72 | 2.6 | 0.64 | 53.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 48.9 | 12.6 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 48.9 | 13.6 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 48.9 | 5.6 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 48.9 | 12.6 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 6-4 | 60.0 | 48.9 | 11.1 | +1.5 | 15.0 | 0.4 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 48.9 | 31.1 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 49.7 | -4.3 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 49.6 | 10.4 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.9 | 3.7 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 6-7 | 46.2 | 50.2 | -4.1 | -1.62 | -12.5 | 0.08 | 30.8 | keep collecting (13/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 48.9 | 1.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 48.9 | 1.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 48.9 | 17.7 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 48.9 | 1.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 48.9 | 17.7 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 48.9 | 11.1 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.1 | 13.5 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.4 | 16.3 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-5 | 58.3 | 50.5 | 7.8 | +1.37 | 11.4 | -0.58 | 33.3 | keep collecting (12/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 51.1 | -26.1 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.7 | 16.0 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.2 | -4.1 | -1.46 | -11.2 | 0.15 | 46.2 | keep collecting (13/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.5 | 21.9 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.4 | 50.6 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.5 | -0.5 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 51.1 | -51.1 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 48.9 | 1.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 327-464 | 41.3 | 41.7 | -0.4 | -52.15 | -6.6 |  |  | DROP: below break-even |
| pin_move | both | 629-625 | 50.2 | 49.3 | 0.9 | -7.98 | -0.6 |  |  | DROP: below break-even |
| money_delta | both | 335-406 | 45.2 | 43.2 | 2.0 | -12.87 | -1.7 |  |  | DROP: below break-even |
| pin_rlm | both | 163-213 | 43.4 | 40.7 | 2.6 | -1.11 | -0.3 |  |  | DROP: below break-even |
| follow_move | both | 965-983 | 49.5 | 49.4 | 0.1 | -99.93 | -5.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 236-311 | 43.1 | 41.5 | 1.6 | -14.23 | -2.6 |  |  | DROP: below break-even |
| money_level | both | 1243-980 | 55.9 | 55.3 | 0.6 | -117.55 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 996-1122 | 47.0 | 47.8 | -0.8 | -156.82 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 1009-1114 | 47.5 | 48.0 | -0.5 | -142.63 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 432-400 | 51.9 | 49.5 | 2.4 | +14.71 | 1.8 |  |  | no edge shown yet |
| consensus_gap | both | 374-297 | 55.7 | 54.4 | 1.4 | -15.16 | -2.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 463-473 | 49.5 | 49.2 | 0.3 | -16.31 | -1.7 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 250-329 | 43.2 | 41.9 | 1.3 | -14.91 | -2.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 250-327 | 43.3 | 41.9 | 1.5 | -12.91 | -2.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 982-1098 | 47.2 | 47.8 | -0.6 | -141.96 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 260-146 | 64.0 | 60.8 | 3.2 | -2.6 | -0.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 327-464 | 41.3 | 41.7 | -0.4 | -52.15 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 168-205 | 45.0 | 42.7 | 2.3 | +10.69 | 2.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 120-85 | 58.5 | 55.3 | 3.3 | -1.75 | -0.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 488-382 | 56.1 | 55.7 | 0.4 | -43.31 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 641-578 | 52.6 | 52.6 | -0.0 | -77.14 | -6.3 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 630-579 | 52.1 | 52.5 | -0.4 | -83.24 | -6.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 148-147 | 50.2 | 51.7 | -1.5 | -16.62 | -5.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 96-74 | 56.5 | 52.9 | 3.6 | +10.47 | 6.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 111-104 | 51.6 | 48.8 | 2.8 | +11.2 | 5.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 147-151 | 49.3 | 51.2 | -1.9 | -19.51 | -6.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 506-562 | 47.4 | 47.6 | -0.2 | -54.17 | -5.1 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 153-123 | 55.4 | 50.3 | 5.2 | +23.19 | 8.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 500-563 | 47.0 | 47.4 | -0.4 | -55.99 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_move | both | 299-270 | 52.5 | 53.6 | -1.0 | -30.62 | -5.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 209-198 | 51.4 | 50.6 | 0.7 | -16.19 | -4.0 |  |  | no edge shown yet |
| money_moving+pin_move | both | 328-359 | 47.7 | 47.5 | 0.2 | -14.49 | -2.1 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 194-191 | 50.4 | 49.0 | 1.4 | -1.95 | -0.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 190-181 | 51.2 | 50.2 | 1.1 | -12.26 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 323-364 | 47.0 | 47.3 | -0.3 | -21.92 | -3.2 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 192-195 | 49.6 | 49.1 | 0.5 | -7.77 | -2.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 169-230 | 42.4 | 43.0 | -0.7 | -35.77 | -9.0 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 112-141 | 44.3 | 43.9 | 0.4 | -12.33 | -4.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 101-160 | 38.7 | 40.4 | -1.7 | -29.48 | -11.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 236-311 | 43.1 | 41.5 | 1.6 | -14.23 | -2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 187-261 | 41.7 | 40.9 | 0.8 | -11.41 | -2.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 233-304 | 43.4 | 41.5 | 1.8 | -10.81 | -2.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 152-226 | 40.2 | 39.8 | 0.5 | -9.42 | -2.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 186-262 | 41.5 | 40.9 | 0.6 | -13.23 | -3.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 236-311 | 43.1 | 41.5 | 1.6 | -14.23 | -2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 73-79 | 48.0 | 46.4 | 1.7 | -7.52 | -4.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-35 | 37.5 | 41.3 | -3.8 | -14.13 | -25.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 22-21 | 51.2 | 40.8 | 10.4 | +1.09 | 2.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 115-166 | 40.9 | 40.7 | 0.2 | -22.16 | -7.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-22 | 43.6 | 41.6 | 1.9 | -4.18 | -10.7 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 38-39 | 49.4 | 45.7 | 3.6 | -2.96 | -3.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 162-206 | 44.0 | 40.8 | 3.2 | +4.94 | 1.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 163-213 | 43.4 | 40.7 | 2.6 | -1.11 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 63-68 | 48.1 | 45.7 | 2.4 | -8.16 | -6.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 34-32 | 51.5 | 40.7 | 10.8 | +18.85 | 28.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 137-163 | 45.7 | 41.1 | 4.6 | +18.49 | 6.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 83-121 | 40.7 | 40.1 | 0.5 | -16.07 | -7.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 156-172 | 47.6 | 42.2 | 5.4 | +26.44 | 8.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 138-152 | 47.6 | 42.5 | 5.1 | +23.3 | 8.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 89-123 | 42.0 | 39.3 | 2.7 | +12.53 | 5.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 137-163 | 45.7 | 41.1 | 4.6 | +18.49 | 6.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 72-52 | 58.1 | 47.0 | 11.1 | +27.03 | 21.8 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 47-45 | 51.1 | 48.8 | 2.3 | +7.78 | 8.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 36-26 | 58.1 | 48.5 | 9.6 | +6.82 | 11.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 37-35 | 51.4 | 47.1 | 4.3 | -1.28 | -1.8 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 102-233 | 30.4 | 30.7 | -0.3 | -29.58 | -8.8 |  |  | DROP: below break-even |
| rlm_quiet | spread | 67-62 | 51.9 | 51.7 | 0.3 | +0.35 | 0.3 |  |  | no edge shown yet |
| rlm_quiet | total | 158-169 | 48.3 | 49.0 | -0.7 | -22.92 | -7.0 |  |  | no edge shown yet |
| pin_move | moneyline | 166-170 | 49.4 | 46.6 | 2.8 | +24.71 | 7.4 |  |  | no edge shown yet |
| pin_move | spread | 231-217 | 51.6 | 50.7 | 0.8 | -6.27 | -1.4 |  |  | no edge shown yet |
| pin_move | total | 232-238 | 49.4 | 49.8 | -0.5 | -26.43 | -5.6 |  |  | no edge shown yet |
| money_delta | moneyline | 85-182 | 31.8 | 31.9 | -0.0 | -17.43 | -6.5 |  |  | DROP: below break-even |
| money_delta | spread | 94-95 | 49.7 | 50.3 | -0.6 | -9.68 | -5.1 |  |  | no edge shown yet |
| money_delta | total | 156-129 | 54.7 | 49.1 | 5.6 | +14.25 | 5.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 53-126 | 29.6 | 31.3 | -1.7 | -14.97 | -8.4 |  |  | DROP: below break-even |
| pin_rlm | spread | 27-19 | 58.7 | 50.0 | 8.7 | +5.46 | 11.9 |  |  | no edge shown yet |
| pin_rlm | total | 83-68 | 55.0 | 49.1 | 5.9 | +8.41 | 5.6 |  |  | no edge shown yet |
| follow_move | moneyline | 334-360 | 48.1 | 48.1 | 0.1 | -55.04 | -7.9 |  |  | DROP: below break-even |
| follow_move | spread | 287-273 | 51.2 | 50.6 | 0.6 | -9.08 | -1.6 |  |  | no edge shown yet |
| follow_move | total | 344-350 | 49.6 | 49.8 | -0.2 | -35.81 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 70-165 | 29.8 | 31.1 | -1.3 | -20.47 | -8.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | no edge shown yet |
| rlm_ratio | total | 132-116 | 53.2 | 49.1 | 4.1 | +5.27 | 2.1 |  |  | no edge shown yet |
| money_level | moneyline | 505-244 | 67.4 | 65.7 | 1.7 | -45.3 | -6.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 347-330 | 51.3 | 49.3 | 2.0 | -17.56 | -2.6 |  |  | no edge shown yet |
| money_level | total | 391-406 | 49.1 | 50.8 | -1.7 | -54.69 | -6.9 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 285-406 | 41.2 | 44.0 | -2.7 | -84.77 | -12.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 331-339 | 49.4 | 49.4 | -0.0 | -40.94 | -6.1 |  |  | DROP: below break-even |
| sharp_gap | total | 380-377 | 50.2 | 49.9 | 0.3 | -31.11 | -4.1 |  |  | no edge shown yet |
| money_moving | moneyline | 293-396 | 42.5 | 44.5 | -1.9 | -73.01 | -10.6 |  |  | DROP: below break-even |
| money_moving | spread | 331-339 | 49.4 | 49.4 | -0.0 | -40.94 | -6.1 |  |  | DROP: below break-even |
| money_moving | total | 385-379 | 50.4 | 49.9 | 0.5 | -28.68 | -3.8 |  |  | no edge shown yet |
| pin_value | moneyline | 21-39 | 35.0 | 40.8 | -5.8 | +12.32 | 20.5 |  |  | DROP: below break-even |
| pin_value | spread | 194-170 | 53.3 | 50.1 | 3.2 | -1.58 | -0.4 |  |  | no edge shown yet |
| pin_value | total | 217-191 | 53.2 | 50.2 | 3.0 | +3.97 | 1.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 210-157 | 57.2 | 58.0 | -0.8 | -19.11 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 70-64 | 52.2 | 49.6 | 2.6 | -3.77 | -2.8 |  |  | no edge shown yet |
| consensus_gap | total | 94-76 | 55.3 | 50.3 | 5.0 | +7.71 | 4.5 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 171-73 | 70.1 | 67.8 | 2.3 | -7.22 | -3.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 134-140 | 48.9 | 46.4 | 2.5 | +15.27 | 5.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 102-233 | 30.4 | 30.7 | -0.3 | -29.58 | -8.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 56-86 | 39.4 | 30.8 | 8.6 | +26.02 | 18.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 66-49 | 57.4 | 59.1 | -1.7 | -13.41 | -11.7 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 203-108 | 65.3 | 65.2 | 0.1 | -28.06 | -9.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 276-388 | 41.6 | 43.9 | -2.4 | -71.29 | -10.7 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 149-215 | 40.9 | 43.1 | -2.1 | -32.94 | -9.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 142-215 | 39.8 | 42.5 | -2.8 | -34.7 | -9.7 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 190-127 | 59.9 | 60.7 | -0.7 | -31.75 | -10.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 183-130 | 58.5 | 60.3 | -1.8 | -36.38 | -11.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 70-165 | 29.8 | 31.1 | -1.3 | -20.47 | -8.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 59-142 | 29.4 | 30.4 | -1.1 | -10.23 | -5.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 69-161 | 30.0 | 31.1 | -1.1 | -18.19 | -7.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 53-135 | 28.2 | 30.2 | -2.0 | -9.61 | -5.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 59-141 | 29.5 | 30.4 | -0.9 | -9.09 | -4.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 70-165 | 29.8 | 31.1 | -1.3 | -20.47 | -8.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 70-78 | 47.3 | 53.5 | -6.2 | -16.29 | -11.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-22 | 18.5 | 31.7 | -13.2 | -15.52 | -57.5 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 5-15 | 25.0 | 30.2 | -5.2 | -8.04 | -40.2 |  |  | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 69-81 | 46.0 | 52.6 | -6.6 | -18.17 | -12.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 32.4 | 0.9 | -3.94 | -21.9 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 10-15 | 40.0 | 38.1 | 1.9 | -4.58 | -18.3 |  |  | keep collecting (25/30) |
| money_moving+pin_rlm | moneyline | 53-121 | 30.5 | 31.4 | -0.9 | -9.97 | -5.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 53-126 | 29.6 | 31.3 | -1.7 | -14.97 | -8.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 11-16 | 40.7 | 40.5 | 0.3 | +11.55 | 42.8 |  |  | keep collecting (27/30) |
| money_level+rlm_ratio | moneyline | 13-24 | 35.1 | 35.6 | -0.4 | -9.69 | -26.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 43-24 | 64.2 | 56.8 | 7.4 | +13.86 | 20.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 82-55 | 59.9 | 63.7 | -3.8 | -11.3 | -8.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 12-23 | 34.3 | 32.5 | 1.8 | +8.27 | 23.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 48-110 | 30.4 | 32.7 | -2.4 | -26.87 | -17.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 46-91 | 33.6 | 31.4 | 2.2 | +6.85 | 5.0 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 77-169 | 31.3 | 31.5 | -0.2 | -12.84 | -5.2 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 29-57 | 33.7 | 32.5 | 1.2 | -4.17 | -4.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 29-78 | 27.1 | 31.7 | -4.6 | -22.72 | -21.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 36-90 | 28.6 | 30.6 | -2.0 | -19.58 | -15.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 38-99 | 27.7 | 31.7 | -3.9 | -25.96 | -19.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 77-168 | 31.4 | 31.5 | -0.1 | -11.84 | -4.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 73-106 | 40.8 | 40.6 | 0.2 | +7.21 | 4.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 46-85 | 35.1 | 31.4 | 3.7 | +12.58 | 9.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 40-72 | 35.7 | 31.7 | 4.1 | +13.46 | 12.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 70-109 | 39.1 | 40.0 | -0.8 | +3.57 | 2.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 35-76 | 31.5 | 30.2 | 1.3 | +9.88 | 8.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 46-91 | 33.6 | 31.4 | 2.2 | +6.85 | 5.0 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-5 | 44.4 | 47.8 | -3.4 | +8.32 | 92.4 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 2-3 | 40.0 | 30.2 | 9.8 | +8.98 | 179.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | moneyline | 18-21 | 46.2 | 37.3 | 8.8 | +0.65 | 1.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-10 | 41.2 | 60.5 | -19.3 | -5.52 | -32.4 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 6-13 | 31.6 | 44.8 | -13.2 | -7.39 | -38.9 |  |  | keep collecting (19/30) |
| money_delta+pin_value | moneyline | 5-12 | 29.4 | 30.2 | -0.8 | +6.98 | 41.1 |  |  | keep collecting (17/30) |
| money_moving+pin_value | moneyline | 9-20 | 31.0 | 38.4 | -7.4 | +5.48 | 18.9 |  |  | keep collecting (29/30) |
| pin_value+sharp_gap | moneyline | 9-22 | 29.0 | 40.4 | -11.4 | +3.48 | 11.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 30.2 | -19.1 | -6.62 | -73.6 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 1-2 | 33.3 | 30.2 | 3.1 | -0.62 | -20.7 |  |  | keep collecting (3/30) |
| follow_move+pin_move | spread | 154-149 | 50.8 | 50.9 | -0.0 | -7.46 | -2.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 331-339 | 49.4 | 49.4 | -0.0 | -40.94 | -6.1 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 67-62 | 51.9 | 51.7 | 0.3 | +0.35 | 0.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 256-251 | 50.5 | 49.1 | 1.4 | -20.8 | -4.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 256-251 | 50.5 | 49.1 | 1.4 | -20.8 | -4.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 35-40 | 46.7 | 52.0 | -5.4 | -7.42 | -9.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 50-47 | 51.5 | 49.8 | 1.7 | -3.87 | -4.0 |  |  | no edge shown yet |
| follow_move+money_level | spread | 130-111 | 53.9 | 50.1 | 3.8 | +7.87 | 3.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 136-126 | 51.9 | 50.3 | 1.6 | -2.02 | -0.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 136-126 | 51.9 | 50.3 | 1.6 | -2.02 | -0.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 111-94 | 54.1 | 50.2 | 4.0 | +6.23 | 3.0 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 115-109 | 51.3 | 50.2 | 1.2 | -5.38 | -2.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 115-109 | 51.3 | 50.2 | 1.2 | -5.38 | -2.4 |  |  | no edge shown yet |
| money_delta+money_level | spread | 28-25 | 52.8 | 49.5 | 3.3 | +0.21 | 0.4 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 59-61 | 49.2 | 50.1 | -0.9 | -7.76 | -6.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 59-61 | 49.2 | 50.1 | -0.9 | -7.76 | -6.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 31-30 | 50.8 | 49.0 | 1.8 | -3.43 | -5.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 29-32 | 47.5 | 49.3 | -1.7 | -7.08 | -11.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 29-32 | 47.5 | 49.3 | -1.7 | -7.08 | -11.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 86-77 | 52.8 | 49.3 | 3.5 | -2.87 | -1.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 83-86 | 49.1 | 49.5 | -0.4 | -14.26 | -8.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 83-86 | 49.1 | 49.5 | -0.4 | -14.26 | -8.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 39-41 | 48.8 | 51.1 | -2.3 | -5.25 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 12-12 | 50.0 | 50.7 | -0.7 | -1.01 | -4.2 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 59-40 | 59.6 | 50.8 | 8.8 | +11.85 | 12.0 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 86-74 | 53.8 | 50.9 | 2.8 | +0.96 | 0.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 22-24 | 47.8 | 50.5 | -2.7 | -4.93 | -10.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-10 | 63.0 | 50.7 | 12.2 | +4.76 | 17.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_quiet | spread | 4-3 | 57.1 | 53.9 | 3.2 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | spread | 11-11 | 50.0 | 52.5 | -2.5 | -1.25 | -5.7 |  |  | keep collecting (22/30) |
| money_delta+rlm_quiet | spread | 15-22 | 40.5 | 51.4 | -10.8 | -8.03 | -21.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.75 | -8.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.3 | 2.0 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.75 | -8.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 8-5 | 61.5 | 50.9 | 10.6 | +1.98 | 15.2 |  |  | keep collecting (13/30) |
| money_delta+pin_move | spread | 31-31 | 50.0 | 50.8 | -0.8 | -3.0 | -4.8 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 30-18 | 62.5 | 50.2 | 12.3 | +8.52 | 17.7 |  |  | no edge shown yet |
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
| consensus_gap+pin_rlm | spread | 5-5 | 50.0 | 50.0 | 0.0 | -0.66 | -6.6 |  |  | keep collecting (10/30) |
| money_delta+money_moving | total | 114-99 | 53.5 | 49.2 | 4.4 | +5.69 | 2.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 114-98 | 53.8 | 49.2 | 4.6 | +6.69 | 3.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 375-371 | 50.3 | 49.9 | 0.4 | -29.74 | -4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 158-169 | 48.3 | 49.0 | -0.7 | -22.92 | -7.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 37-26 | 58.7 | 50.2 | 8.5 | +6.91 | 11.0 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 58-43 | 57.4 | 51.0 | 6.4 | +8.05 | 8.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 49-37 | 57.0 | 50.2 | 6.8 | +6.74 | 7.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 31-26 | 54.4 | 50.3 | 4.1 | +1.55 | 2.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 50-41 | 54.9 | 50.3 | 4.7 | +3.52 | 3.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 49-38 | 56.3 | 50.2 | 6.1 | +5.74 | 6.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 155-163 | 48.7 | 50.6 | -1.8 | -23.12 | -7.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 221-221 | 50.0 | 49.7 | 0.3 | -19.22 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 175-184 | 48.7 | 49.8 | -1.1 | -24.13 | -6.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 90-78 | 53.6 | 50.0 | 3.5 | +3.03 | 1.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 222-222 | 50.0 | 49.7 | 0.3 | -19.28 | -4.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 195-200 | 49.4 | 50.6 | -1.2 | -24.58 | -6.2 |  |  | no edge shown yet |
| money_level+pin_move | total | 106-121 | 46.7 | 50.6 | -3.9 | -25.54 | -11.3 |  |  | DROP: below break-even |
| money_level+pin_value | total | 116-111 | 51.1 | 50.8 | 0.3 | -7.81 | -3.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 191-198 | 49.1 | 50.6 | -1.5 | -26.06 | -6.7 |  |  | no edge shown yet |
| money_moving+pin_move | total | 140-144 | 49.3 | 49.8 | -0.5 | -16.33 | -5.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 102-85 | 54.5 | 50.1 | 4.4 | +6.83 | 3.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 98-94 | 51.0 | 50.0 | 1.0 | -5.83 | -3.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 138-146 | 48.6 | 49.7 | -1.2 | -20.11 | -7.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 100-87 | 53.5 | 50.1 | 3.4 | +3.01 | 1.6 |  |  | no edge shown yet |
| follow_move+money_delta | total | 82-79 | 50.9 | 49.1 | 1.8 | -3.65 | -2.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 52-53 | 49.5 | 49.1 | 0.5 | -5.16 | -4.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 50-48 | 51.0 | 48.9 | 2.1 | -1.88 | -1.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 77-79 | 49.4 | 49.0 | 0.3 | -7.9 | -5.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 132-116 | 53.2 | 49.1 | 4.1 | +5.27 | 2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 65-55 | 54.2 | 49.0 | 5.1 | +4.81 | 4.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 108-97 | 52.7 | 49.0 | 3.7 | +2.57 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 130-113 | 53.5 | 49.1 | 4.4 | +6.4 | 2.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 91-84 | 52.0 | 49.0 | 3.0 | -0.05 | -0.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 107-99 | 51.9 | 49.0 | 2.9 | -0.38 | -0.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 132-116 | 53.2 | 49.1 | 4.1 | +5.27 | 2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 14-4 | 77.8 | 49.3 | 28.5 | +8.6 | 47.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.0 | 5.5 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 13-5 | 72.2 | 49.3 | 22.9 | +6.69 | 37.2 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 37-22 | 62.7 | 49.2 | 13.5 | +11.53 | 19.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 34-31 | 52.3 | 49.0 | 3.3 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 27-21 | 56.2 | 49.2 | 7.0 | +3.41 | 7.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 72-60 | 54.5 | 49.1 | 5.5 | +6.28 | 4.8 |  |  | no edge shown yet |
| money_delta+money_level | total | 27-33 | 45.0 | 49.5 | -4.5 | -8.37 | -14.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 41-34 | 54.7 | 49.0 | 5.7 | +3.78 | 5.0 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 14-14 | 50.0 | 49.2 | 0.8 | -1.1 | -3.9 |  |  | keep collecting (28/30) |
| money_level+rlm_ratio | total | 29-26 | 52.7 | 49.5 | 3.2 | +0.33 | 0.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 82-66 | 55.4 | 49.1 | 6.4 | +9.45 | 6.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 83-68 | 55.0 | 49.1 | 5.9 | +8.41 | 5.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 74-64 | 53.6 | 49.1 | 4.5 | +4.02 | 2.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 72-60 | 54.5 | 49.1 | 5.5 | +6.28 | 4.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 83-68 | 55.0 | 49.1 | 5.9 | +8.41 | 5.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 48-44 | 52.2 | 49.0 | 3.1 | +0.17 | 0.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.1 | 5.4 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 24-20 | 54.5 | 49.0 | 5.5 | +1.76 | 4.0 |  |  | no edge shown yet |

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
| rlm_quiet | both | 67-86 | 43.8 | 37.3 | 6.5 | +26.98 | 17.6 | 0.41 | 43.8 | DROP: below break-even |
| pin_move | both | 21-36 | 36.8 | 50.5 | -13.7 | -16.51 | -29.0 | 0.34 | 47.4 | DROP: below break-even |
| money_delta | both | 14-13 | 51.9 | 40.4 | 11.4 | +4.9 | 18.2 | 0.94 | 55.6 | keep collecting (27/30) |
| pin_rlm | both | 1-5 | 16.7 | 35.7 | -19.1 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1218-1077 | 53.1 | 50.6 | 2.4 | -52.38 | -2.3 | 0.11 | 39.9 | no edge shown yet |
| rlm_ratio | both | 46-39 | 54.1 | 39.2 | 14.9 | +38.54 | 45.3 | 0.41 | 51.8 | no edge shown yet |
| money_level | both | 286-192 | 59.8 | 58.5 | 1.3 | -27.19 | -5.7 | -0.19 | 38.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 237-203 | 53.9 | 48.9 | 5.0 | +37.16 | 8.4 | 0.22 | 42.7 | no edge shown yet |
| money_moving | both | 176-138 | 56.1 | 50.3 | 5.8 | +28.07 | 8.9 | 0.18 | 43.6 | no edge shown yet |
| pin_value | both | 84-85 | 49.7 | 49.0 | 0.7 | -10.41 | -6.2 | 0.1 | 37.9 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.4 | -34.7 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 606-639 | 48.7 | 50.4 | -1.8 | -94.95 | -7.6 | 0.42 | 46.1 | DROP: below break-even |
| consensus_gap+money_level | both | 70-50 | 58.3 | 63.1 | -4.8 | -12.5 | -10.4 | -0.02 | 40.8 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-37 | 47.9 | 47.2 | 0.6 | -7.43 | -10.5 | 0.24 | 43.7 | no edge shown yet |
| follow_move+rlm_quiet | both | 67-86 | 43.8 | 37.3 | 6.5 | +26.98 | 17.6 | 0.41 | 43.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 46-39 | 54.1 | 39.2 | 14.9 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 116-71 | 62.0 | 49.2 | 12.8 | +44.21 | 23.6 | 0.39 | 46.0 | !! CHECK: follow_move+sharp_gap early both all sits +12.8 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 104-62 | 62.7 | 56.9 | 5.7 | +2.76 | 1.7 | -0.04 | 45.2 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.5 | 5.1 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.7 | 12.9 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 29-25 | 53.7 | 36.8 | 16.9 | +35.26 | 65.3 | 0.05 | 46.3 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 32-31 | 50.8 | 37.3 | 13.5 | +31.99 | 50.8 | 0.19 | 46.0 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 46-39 | 54.1 | 39.2 | 14.9 | +38.54 | 45.3 | 0.41 | 51.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 162-105 | 60.7 | 55.6 | 5.1 | +0.4 | 0.1 | 0.01 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 109-84 | 56.5 | 48.1 | 8.4 | +36.88 | 19.1 | 0.33 | 46.1 | no edge shown yet |
| money_delta+money_level | both | 4-6 | 40.0 | 43.8 | -3.8 | -1.63 | -16.3 | 1.45 | 80.0 | keep collecting (10/30) |
| money_delta+money_moving | both | 13-13 | 50.0 | 40.0 | 10.0 | +3.99 | 15.4 | 0.98 | 57.7 | keep collecting (26/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-11 | 50.0 | 39.4 | 10.6 | +4.25 | 19.3 | 1.16 | 68.2 | keep collecting (22/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 91-78 | 53.8 | 53.8 | 0.1 | -1.96 | -1.2 | 0.9 | 55.6 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.3 | 8.4 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.1 | 3.7 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 43.8 | -15.3 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 50-67 | 42.7 | 49.4 | -6.7 | -9.44 | -8.1 | 0.48 | 44.4 | DROP: below break-even |
| follow_move+money_level | both | 138-69 | 66.7 | 59.4 | 7.3 | -1.74 | -0.8 | 0.03 | 42.0 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 42.9 | 8.8 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.6 | 14.4 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 86-56 | 60.6 | 50.9 | 9.7 | +30.16 | 21.2 | 0.38 | 47.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.4 | 50.6 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-6 | 57.1 | 40.6 | 16.6 | +6.51 | 46.5 | 1.15 | 64.3 | keep collecting (14/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.3 | 22.9 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 25-27 | 48.1 | 38.7 | 9.4 | +24.71 | 47.5 | 0.55 | 44.2 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-17 | 57.5 | 39.3 | 18.2 | +30.93 | 77.3 | 0.85 | 55.0 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.1 | 20.9 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-17 | 32.0 | 50.2 | -18.2 | -9.72 | -38.9 | 0.33 | 40.0 | keep collecting (25/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 48.8 | -5.9 | -4.02 | -14.4 | 0.48 | 50.0 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 4-8 | 33.3 | 51.3 | -18.0 | -4.64 | -38.7 | -0.07 | 41.7 | keep collecting (12/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.9 | -9.9 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 35.7 | -19.1 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 44.0 | -15.5 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 42.9 | -9.5 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 28.6 | 4.7 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 28.6 | 4.7 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.5 | 26.0 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.1 | -39.1 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-61 | 37.8 | 30.3 | 7.4 | +24.65 | 25.2 | 0.32 | 41.8 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 27-23 | 54.0 | 49.7 | 4.3 | +1.68 | 3.4 | 0.7 | 52.0 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.1 | -17.3 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.1 | -25.6 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.8 | -2.96 | -11.4 | 0.31 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 4-8 | 33.3 | 28.6 | 4.7 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-4 | 69.2 | 49.8 | 19.4 | +4.08 | 31.4 | 1.31 | 46.2 | keep collecting (13/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 35.7 | -19.1 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 480-358 | 57.3 | 51.7 | 5.6 | -11.87 | -1.4 | 0.03 | 42.0 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 327-327 | 50.0 | 50.0 | -0.0 | -23.81 | -3.6 | 0.02 | 33.0 | no edge shown yet |
| follow_move | total | 411-392 | 51.2 | 50.0 | 1.2 | -16.7 | -2.1 | 0.28 | 43.3 | no edge shown yet |
| rlm_ratio | moneyline | 21-26 | 44.7 | 30.4 | 14.3 | +28.49 | 60.6 | 0.17 | 48.9 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 51.9 | -1.9 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 22-10 | 68.8 | 49.7 | 19.0 | +10.21 | 31.9 | 0.78 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 167-81 | 67.3 | 66.4 | 0.9 | -24.13 | -9.7 | -0.31 | 40.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 19-18 | 51.4 | 49.1 | 2.2 | -0.84 | -2.3 | 0.97 | 51.4 | no edge shown yet |
| money_level | total | 100-93 | 51.8 | 50.2 | 1.6 | -2.21 | -1.1 | -0.26 | 32.1 | no edge shown yet |
| sharp_gap | moneyline | 110-111 | 49.8 | 47.8 | 2.0 | +13.82 | 6.3 | 0.1 | 45.7 | no edge shown yet |
| sharp_gap | spread | 21-16 | 56.8 | 49.9 | 6.8 | +2.91 | 7.9 | 0.81 | 43.2 | no edge shown yet |
| sharp_gap | total | 106-76 | 58.2 | 50.0 | 8.3 | +20.43 | 11.2 | 0.25 | 39.0 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 81-74 | 52.3 | 50.7 | 1.6 | +5.76 | 3.7 | 0.08 | 47.7 | no edge shown yet |
| money_moving | spread | 19-7 | 73.1 | 49.3 | 23.7 | +10.09 | 38.8 | 0.58 | 50.0 | keep collecting (26/30) |
| money_moving | total | 76-57 | 57.1 | 50.0 | 7.2 | +12.22 | 9.2 | 0.2 | 37.6 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.3 | -22.1 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-38 | 51.3 | 49.2 | 2.1 | -3.03 | -3.9 | 0.24 | 37.2 | no edge shown yet |
| pin_value | total | 42-38 | 52.5 | 50.0 | 2.5 | -0.08 | -0.1 | -0.12 | 35.0 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.9 | -19.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 49.9 | -49.9 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 272-345 | 44.1 | 51.3 | -7.2 | -96.39 | -15.6 | 0.31 | 45.2 | DROP: below break-even |
| consensus_gap | spread | 150-121 | 55.4 | 49.0 | 6.3 | +8.94 | 3.3 | 0.35 | 41.3 | no edge shown yet |
| consensus_gap | total | 184-173 | 51.5 | 50.0 | 1.5 | -7.5 | -2.1 | 0.67 | 51.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 82-44 | 65.1 | 61.9 | 3.2 | -11.15 | -8.9 | -0.22 | 44.4 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 47-41 | 53.4 | 57.8 | -4.4 | -4.35 | -4.9 | 0.57 | 50.0 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.4 | -11.1 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 32.9 | 7.1 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.9 | -9.5 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-61 | 37.8 | 30.3 | 7.4 | +24.65 | 25.2 | 0.32 | 41.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 50-24 | 67.6 | 65.6 | 2.0 | -8.42 | -11.4 | -0.29 | 47.3 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-51 | 39.3 | 49.5 | -10.2 | -8.55 | -10.2 | 0.47 | 46.4 | DROP: below break-even |
| follow_move+money_level | moneyline | 87-27 | 76.3 | 67.3 | 9.0 | -6.12 | -5.4 | -0.26 | 40.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 47-28 | 62.7 | 52.0 | 10.7 | +22.52 | 30.0 | 0.17 | 46.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 55-36 | 60.4 | 67.6 | -7.2 | -11.71 | -12.9 | -0.17 | 41.8 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 56-36 | 60.9 | 48.6 | 12.3 | +24.57 | 26.7 | 0.12 | 44.6 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 45-48 | 48.4 | 46.1 | 2.3 | +14.71 | 15.8 | 0.28 | 52.7 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 18-27 | 40.0 | 49.5 | -9.5 | -4.32 | -9.6 | 0.58 | 51.1 | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 21-26 | 44.7 | 30.4 | 14.3 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-19 | 45.7 | 29.8 | 15.9 | +29.4 | 84.0 | -0.1 | 42.9 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-23 | 41.0 | 29.7 | 11.3 | +25.4 | 65.1 | -0.05 | 43.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-26 | 44.7 | 30.4 | 14.3 | +28.49 | 60.6 | 0.17 | 48.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 2-3 | 40.0 | 28.6 | 11.4 | +7.52 | 150.4 | 1.26 | 80.0 | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 13-20 | 39.4 | 32.5 | 6.9 | +20.84 | 63.2 | 0.72 | 48.5 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 11-11 | 50.0 | 30.5 | 19.5 | +25.85 | 117.5 | 0.95 | 54.5 | keep collecting (22/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 28.6 | 4.7 | +0.99 | 8.2 | 0.62 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 28.6 | 7.8 | +1.99 | 18.1 | 0.68 | 72.7 | keep collecting (11/30) |
| consensus_gap+pin_move | moneyline | 1-4 | 20.0 | 54.3 | -34.3 | -3.33 | -66.7 | 0.24 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.9 | -4.1 | -0.32 | -4.6 | 0.2 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 1-4 | 20.0 | 37.2 | -17.2 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | moneyline | 1-5 | 16.7 | 35.7 | -19.1 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-2 | 50.0 | 39.3 | 10.7 | -0.87 | -21.7 | -1.12 | 25.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 5-7 | 41.7 | 32.2 | 9.5 | -0.91 | -7.6 | 0.97 | 66.7 | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 42.9 | -9.5 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 1-2 | 33.3 | 28.6 | 4.7 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 28.6 | 4.7 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-2 | 66.7 | 28.6 | 38.1 | +6.99 | 116.5 | 1.02 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-2 | 60.0 | 28.6 | 31.4 | +5.35 | 107.0 | 0.46 | 60.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 4-1 | 80.0 | 28.6 | 51.4 | +7.99 | 159.8 | 2.26 | 80.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.6 | 4.7 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 47.1 | -1.6 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 47.1 | 36.2 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 18-11 | 62.1 | 48.3 | 13.8 | +4.34 | 15.0 | 0.34 | 41.4 | keep collecting (29/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 51.9 | -1.9 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.8 | 10.0 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 11-6 | 64.7 | 48.8 | 15.9 | +4.03 | 23.7 | 1.24 | 70.6 | keep collecting (17/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.8 | -5.9 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.6 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 51.9 | -1.9 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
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
| follow_move+money_moving | spread | 9-3 | 75.0 | 48.1 | 26.9 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.1 | 52.9 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 52.9 | -2.9 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.0 | 15.7 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 48.3 | -28.3 | -6.26 | -62.6 | 0.4 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 48.5 | -23.5 | -2.17 | -54.2 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+pin_move | spread | 2-6 | 25.0 | 48.5 | -23.5 | -4.15 | -51.8 | 0.12 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 47.1 | 52.9 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 27-23 | 54.0 | 49.7 | 4.3 | +1.68 | 3.4 | 0.7 | 52.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-32 | 57.3 | 50.1 | 7.2 | +7.16 | 9.5 | -0.08 | 37.3 | no edge shown yet |
| money_level+sharp_gap | total | 65-49 | 57.0 | 50.1 | 6.9 | +10.02 | 8.8 | -0.01 | 36.0 | no edge shown yet |
| money_moving+sharp_gap | total | 53-31 | 63.1 | 50.0 | 13.1 | +17.23 | 20.5 | 0.26 | 36.9 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 49.9 | 21.6 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-32 | 54.9 | 50.1 | 4.8 | +3.41 | 4.8 | 0.25 | 43.7 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.8 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 22-10 | 68.8 | 49.7 | 19.0 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 50-28 | 64.1 | 49.9 | 14.2 | +17.55 | 22.5 | 0.59 | 48.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 49.7 | 11.8 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.8 | 25.2 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 22-10 | 68.8 | 49.7 | 19.0 | +10.21 | 31.9 | 0.78 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 30-25 | 54.5 | 49.9 | 4.6 | +2.42 | 4.4 | 0.58 | 49.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.2 | 5.3 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-19 | 42.4 | 50.1 | -7.7 | -6.47 | -19.6 | 0.09 | 42.4 | no edge shown yet |
| consensus_gap+sharp_gap | total | 12-13 | 48.0 | 50.0 | -2.0 | -2.21 | -8.8 | 0.0 | 28.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.8 | 16.9 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 49.9 | 10.1 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-4 | 42.9 | 49.9 | -7.0 | -1.31 | -18.7 | 1.43 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | total | 8-4 | 66.7 | 49.8 | 16.8 | +3.17 | 26.4 | 1.42 | 50.0 | keep collecting (12/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-3 | 70.0 | 49.9 | 20.1 | +3.26 | 32.6 | 1.7 | 60.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 10-7 | 58.8 | 49.7 | 9.1 | +2.13 | 12.5 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 49.9 | -16.6 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 12-5 | 70.6 | 49.7 | 20.9 | +5.95 | 35.0 | 0.53 | 58.8 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 15-7 | 68.2 | 49.7 | 18.5 | +6.68 | 30.4 | 0.77 | 54.5 | keep collecting (22/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 49.9 | 0.1 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 49.9 | 4.0 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.7 | -49.7 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.3 | -30.3 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-8 | 42.9 | 50.1 | -7.2 | -2.46 | -17.6 | 0.14 | 42.9 | keep collecting (14/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.3 | -50.3 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.7 | -16.3 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 516-729 | 41.4 | 41.8 | -0.3 | -85.4 | -6.9 |  |  | DROP: below break-even |
| pin_move | both | 1130-1142 | 49.7 | 49.5 | 0.3 | -53.07 | -2.3 |  |  | DROP: below break-even |
| money_delta | both | 657-838 | 43.9 | 43.7 | 0.3 | -72.33 | -4.8 |  |  | DROP: below break-even |
| pin_rlm | both | 304-380 | 44.4 | 41.3 | 3.1 | +22.01 | 3.2 |  |  | DROP: below break-even |
| follow_move | both | 1837-1759 | 51.1 | 50.4 | 0.6 | -189.46 | -5.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 439-539 | 44.9 | 42.7 | 2.1 | -10.13 | -1.0 |  |  | DROP: below break-even |
| money_level | both | 2344-1804 | 56.5 | 55.3 | 1.2 | -192.73 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1859-2116 | 46.8 | 47.7 | -0.9 | -277.12 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 1872-2109 | 47.0 | 47.9 | -0.9 | -272.45 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 794-766 | 50.9 | 48.7 | 2.2 | +18.67 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.0 | 15.7 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 708-753 | 48.5 | 50.7 | -2.3 | -107.71 | -7.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 249-212 | 54.0 | 53.1 | 0.9 | -15.19 | -3.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 298-392 | 43.2 | 47.7 | -4.5 | -49.81 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 180-162 | 52.6 | 51.7 | 0.9 | +11.19 | 3.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-64 | 38.5 | 39.1 | -0.6 | +2.85 | 2.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 249-252 | 49.7 | 47.1 | 2.6 | +18.16 | 3.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 47-64 | 42.3 | 40.4 | 1.9 | -0.58 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 296-400 | 42.5 | 47.2 | -4.7 | -53.68 | -7.7 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 974-1056 | 48.0 | 48.3 | -0.4 | -117.5 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 824-837 | 49.6 | 49.5 | 0.1 | -52.48 | -3.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 246-280 | 46.8 | 42.4 | 4.4 | +21.9 | 4.2 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 280-245 | 53.3 | 49.5 | 3.8 | +14.32 | 2.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 439-539 | 44.9 | 42.7 | 2.1 | -10.13 | -1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 973-1054 | 48.0 | 48.2 | -0.2 | -109.2 | -5.4 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 631-701 | 47.4 | 47.9 | -0.6 | -49.02 | -3.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 297-369 | 44.6 | 41.3 | 3.3 | +26.1 | 3.9 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 354-378 | 48.4 | 48.1 | 0.2 | -15.46 | -2.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 428-525 | 44.9 | 42.8 | 2.1 | -7.62 | -0.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1809-2053 | 46.8 | 47.7 | -0.8 | -254.75 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 286-311 | 47.9 | 43.0 | 4.9 | +44.78 | 7.5 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 350-342 | 50.6 | 49.6 | 1.0 | -19.65 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 255-268 | 48.8 | 43.8 | 4.9 | +34.39 | 6.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 633-706 | 47.3 | 47.8 | -0.5 | -50.21 | -3.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 77-77 | 50.0 | 46.5 | 3.5 | +10.31 | 6.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 246-280 | 46.8 | 42.4 | 4.4 | +21.9 | 4.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 304-380 | 44.4 | 41.3 | 3.1 | +22.01 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 74-59 | 55.6 | 48.7 | 6.9 | +8.56 | 6.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 354-383 | 48.0 | 48.2 | -0.1 | -20.48 | -2.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 439-539 | 44.9 | 42.7 | 2.1 | -10.13 | -1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 322-411 | 43.9 | 44.3 | -0.3 | -59.13 | -8.1 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1245-1119 | 52.7 | 52.4 | 0.2 | -128.55 | -5.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1226-1111 | 52.5 | 52.3 | 0.2 | -126.29 | -5.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 1059-787 | 57.4 | 56.0 | 1.4 | -89.54 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 158-150 | 51.3 | 47.2 | 4.1 | +1.53 | 0.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 466-316 | 59.6 | 59.4 | 0.2 | -28.17 | -3.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 594-547 | 52.1 | 53.2 | -1.1 | -65.68 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 387-360 | 51.8 | 50.1 | 1.7 | -23.46 | -3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-82 | 32.8 | 38.9 | -6.1 | -23.2 | -19.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 516-729 | 41.4 | 41.8 | -0.3 | -85.4 | -6.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 289-416 | 41.0 | 41.3 | -0.3 | -31.15 | -4.4 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 481-669 | 41.8 | 42.2 | -0.4 | -66.28 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 76-144 | 34.5 | 38.4 | -3.9 | -13.92 | -6.3 |  |  | DROP: below break-even |
| money_delta+money_level | both | 191-194 | 49.6 | 46.7 | 2.9 | +0.95 | 0.2 |  |  | no edge shown yet |
| money_delta+pin_value | both | 142-125 | 53.2 | 47.1 | 6.1 | +21.27 | 8.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 478-662 | 41.9 | 42.2 | -0.3 | -62.45 | -5.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 234-350 | 40.1 | 39.9 | 0.2 | -17.11 | -2.9 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 282-413 | 40.6 | 41.2 | -0.6 | -33.25 | -4.8 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 151-250 | 37.7 | 41.1 | -3.4 | -60.07 | -15.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 258-318 | 44.8 | 43.1 | 1.7 | +2.24 | 0.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 132-189 | 41.1 | 39.6 | 1.5 | +1.89 | 0.6 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.0 | 15.7 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 231-286 | 44.7 | 45.1 | -0.5 | -27.35 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 101-85 | 54.3 | 46.2 | 8.1 | +13.29 | 7.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 165-221 | 42.7 | 41.0 | 1.7 | -9.63 | -2.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 226-285 | 44.2 | 42.5 | 1.7 | -22.06 | -4.3 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 71-82 | 46.4 | 48.3 | -1.9 | -6.8 | -4.4 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 156-343 | 31.3 | 29.2 | 2.1 | -32.0 | -6.4 |  |  | DROP: below break-even |
| rlm_quiet | spread | 114-109 | 51.1 | 51.1 | 0.0 | -3.12 | -1.4 |  |  | no edge shown yet |
| rlm_quiet | total | 246-277 | 47.0 | 49.8 | -2.7 | -50.28 | -9.6 |  |  | DROP: below break-even |
| pin_move | moneyline | 270-276 | 49.5 | 47.3 | 2.1 | +28.55 | 5.2 |  |  | no edge shown yet |
| pin_move | spread | 426-433 | 49.6 | 50.4 | -0.8 | -44.59 | -5.2 |  |  | DROP: below break-even |
| pin_move | total | 434-433 | 50.1 | 49.9 | 0.1 | -37.04 | -4.3 |  |  | no edge shown yet |
| money_delta | moneyline | 135-351 | 27.8 | 30.2 | -2.4 | -62.16 | -12.8 |  |  | DROP: below break-even |
| money_delta | spread | 219-223 | 49.5 | 50.7 | -1.1 | -23.9 | -5.4 |  |  | no edge shown yet |
| money_delta | total | 303-264 | 53.4 | 49.8 | 3.7 | +13.73 | 2.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 92-203 | 31.2 | 29.9 | 1.3 | +4.84 | 1.6 |  |  | DROP: below break-even |
| pin_rlm | spread | 52-43 | 54.7 | 50.6 | 4.1 | +4.24 | 4.5 |  |  | no edge shown yet |
| pin_rlm | total | 160-134 | 54.4 | 49.7 | 4.7 | +12.93 | 4.4 |  |  | no edge shown yet |
| follow_move | moneyline | 655-565 | 53.7 | 51.4 | 2.3 | -75.16 | -6.2 |  |  | no edge shown yet |
| follow_move | spread | 537-539 | 49.9 | 50.0 | -0.1 | -48.03 | -4.5 |  |  | DROP: below break-even |
| follow_move | total | 645-655 | 49.6 | 50.0 | -0.3 | -66.26 | -5.1 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 109-245 | 30.8 | 30.2 | 0.6 | -18.21 | -5.1 |  |  | DROP: below break-even |
| rlm_ratio | spread | 76-74 | 50.7 | 50.2 | 0.4 | -4.88 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | total | 254-220 | 53.6 | 49.8 | 3.8 | +12.96 | 2.7 |  |  | no edge shown yet |
| money_level | moneyline | 928-404 | 69.7 | 67.2 | 2.5 | -70.07 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 667-665 | 50.1 | 49.3 | 0.8 | -64.01 | -4.8 |  |  | DROP: below break-even |
| money_level | total | 749-735 | 50.5 | 50.2 | 0.3 | -58.65 | -4.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 491-737 | 40.0 | 43.0 | -3.0 | -138.42 | -11.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 660-657 | 50.1 | 49.5 | 0.6 | -62.07 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | total | 708-722 | 49.5 | 49.9 | -0.4 | -76.63 | -5.4 |  |  | DROP: below break-even |
| money_moving | moneyline | 507-717 | 41.4 | 43.7 | -2.3 | -117.61 | -9.6 |  |  | DROP: below break-even |
| money_moving | spread | 657-660 | 49.9 | 49.5 | 0.4 | -67.95 | -5.2 |  |  | DROP: below break-even |
| money_moving | total | 708-732 | 49.2 | 49.9 | -0.8 | -86.89 | -6.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 39-94 | 29.3 | 35.7 | -6.4 | +22.19 | 16.7 |  |  | DROP: below break-even |
| pin_value | spread | 357-320 | 52.7 | 49.8 | 2.9 | -9.31 | -1.4 |  |  | no edge shown yet |
| pin_value | total | 398-352 | 53.1 | 50.1 | 3.0 | +5.79 | 0.8 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.9 | 47.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 351-436 | 44.6 | 51.5 | -6.9 | -103.05 | -13.1 |  |  | DROP: below break-even |
| consensus_gap | spread | 156-139 | 52.9 | 49.3 | 3.6 | -5.47 | -1.9 |  |  | no edge shown yet |
| consensus_gap | total | 201-178 | 53.0 | 50.1 | 2.9 | +0.8 | 0.2 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 338-211 | 61.6 | 61.7 | -0.2 | -38.99 | -7.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 322-212 | 60.3 | 61.3 | -1.0 | -43.23 | -8.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 468-695 | 40.2 | 42.9 | -2.7 | -112.17 | -9.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 118-116 | 50.4 | 56.4 | -6.0 | -33.84 | -14.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-58 | 17.1 | 30.4 | -13.3 | -24.16 | -34.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 156-343 | 31.3 | 29.2 | 2.1 | -32.0 | -6.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 267-141 | 65.4 | 68.5 | -3.0 | -26.59 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 125-235 | 34.7 | 46.0 | -11.2 | -44.04 | -12.2 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 453-187 | 70.8 | 67.7 | 3.1 | -39.27 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 255-324 | 44.0 | 44.7 | -0.7 | -40.09 | -6.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 124-321 | 27.9 | 29.9 | -2.0 | -43.53 | -9.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 122-319 | 27.7 | 29.9 | -2.2 | -43.72 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 122-243 | 33.4 | 45.0 | -11.6 | -48.8 | -13.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 245-323 | 43.1 | 44.0 | -0.9 | -41.27 | -7.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 84-209 | 28.7 | 29.0 | -0.4 | -11.11 | -3.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 85-209 | 28.9 | 29.0 | -0.1 | -11.51 | -3.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 71-62 | 53.4 | 54.7 | -1.3 | +15.79 | 11.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-43 | 27.1 | 30.8 | -3.7 | +2.71 | 4.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-45 | 16.7 | 30.2 | -13.5 | -15.08 | -27.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 218-208 | 51.2 | 47.9 | 3.3 | +22.47 | 5.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 71-131 | 35.1 | 30.3 | 4.9 | +10.15 | 5.0 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 109-245 | 30.8 | 30.2 | 0.6 | -18.21 | -5.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 120-172 | 41.1 | 40.9 | 0.2 | +15.74 | 5.4 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 91-196 | 31.7 | 29.9 | 1.8 | +10.44 | 3.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 107-237 | 31.1 | 30.2 | 0.9 | -13.33 | -3.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 74-134 | 35.6 | 30.0 | 5.5 | +27.6 | 13.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 80-119 | 40.2 | 29.5 | 10.7 | +36.73 | 18.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 62-103 | 37.6 | 30.7 | 6.9 | +22.57 | 13.7 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 117-176 | 39.9 | 40.3 | -0.4 | +10.92 | 3.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 50-109 | 31.4 | 29.1 | 2.3 | +6.53 | 4.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 71-131 | 35.1 | 30.3 | 4.9 | +10.15 | 5.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 92-203 | 31.2 | 29.9 | 1.3 | +4.84 | 1.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 78-200 | 28.1 | 28.9 | -0.9 | -10.49 | -3.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 109-245 | 30.8 | 30.2 | 0.6 | -18.21 | -5.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 23-107 | 17.7 | 30.2 | -12.6 | -23.34 | -18.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 24-61 | 28.2 | 34.1 | -5.9 | +12.93 | 15.2 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 45-94 | 32.4 | 31.4 | 1.0 | -5.33 | -3.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 51-125 | 29.0 | 30.3 | -1.3 | -18.09 | -10.3 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 7-30 | 18.9 | 28.6 | -9.7 | -4.2 | -11.4 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 19-53 | 26.4 | 34.0 | -7.6 | +13.92 | 19.3 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-23 | 34.3 | 39.6 | -5.3 | -1.12 | -3.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-19 | 24.0 | 28.6 | -4.6 | +4.45 | 17.8 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | moneyline | 19-57 | 25.0 | 34.8 | -9.8 | +9.92 | 13.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 72-157 | 31.4 | 31.6 | -0.2 | -33.76 | -14.7 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 32-45 | 41.6 | 34.2 | 7.4 | +5.75 | 7.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 60-137 | 30.5 | 30.8 | -0.3 | -25.76 | -13.1 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 149-98 | 60.3 | 65.0 | -4.7 | -19.07 | -7.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-25 | 45.7 | 35.1 | 10.5 | +0.19 | 0.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-35 | 42.6 | 36.3 | 6.3 | -3.59 | -5.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 52-125 | 29.4 | 29.6 | -0.2 | -26.33 | -14.9 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-12 | 50.0 | 62.5 | -12.5 | -4.83 | -20.1 |  |  | keep collecting (24/30) |
| follow_move+pin_value | moneyline | 6-12 | 33.3 | 40.5 | -7.2 | +3.52 | 19.6 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | moneyline | 3-9 | 25.0 | 28.6 | -3.6 | +4.5 | 37.5 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 2-5 | 28.6 | 28.6 | -0.0 | -2.1 | -30.0 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 51-37 | 58.0 | 48.9 | 9.1 | +6.66 | 7.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 77-74 | 51.0 | 49.0 | 2.0 | -8.22 | -5.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 47-52 | 47.5 | 49.6 | -2.1 | -11.66 | -11.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-8 | 50.0 | 50.0 | 0.0 | -1.15 | -7.2 |  |  | keep collecting (16/30) |
| consensus_gap+pin_value | spread | 111-92 | 54.7 | 49.3 | 5.4 | +2.91 | 1.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.7 | 10.9 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 76-74 | 50.7 | 49.1 | 1.5 | -9.11 | -6.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 296-289 | 50.6 | 49.6 | 1.0 | -20.32 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 277-290 | 48.9 | 50.3 | -1.4 | -36.41 | -6.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 38-32 | 54.3 | 50.5 | 3.8 | +2.72 | 3.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 115-91 | 55.8 | 49.6 | 6.2 | +9.62 | 4.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 76-74 | 50.7 | 50.2 | 0.4 | -4.88 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 297-288 | 50.8 | 49.6 | 1.2 | -18.18 | -3.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 232-240 | 49.2 | 49.9 | -0.8 | -30.37 | -6.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 50-43 | 53.8 | 50.6 | 3.2 | +2.42 | 2.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 163-166 | 49.5 | 49.3 | 0.2 | -25.26 | -7.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 74-73 | 50.3 | 50.2 | 0.2 | -5.81 | -4.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 652-652 | 50.0 | 49.5 | 0.5 | -64.45 | -4.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 52-43 | 54.7 | 50.6 | 4.1 | +4.24 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 159-155 | 50.6 | 50.2 | 0.5 | -15.75 | -5.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 46-43 | 51.7 | 50.4 | 1.3 | -1.12 | -1.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 235-240 | 49.5 | 49.9 | -0.5 | -27.64 | -5.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 19-17 | 52.8 | 50.6 | 2.1 | -0.3 | -0.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 38-32 | 54.3 | 50.5 | 3.8 | +2.72 | 3.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 52-43 | 54.7 | 50.6 | 4.1 | +4.24 | 4.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-11 | 57.7 | 49.8 | 7.9 | +2.02 | 7.8 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | spread | 163-166 | 49.5 | 49.4 | 0.2 | -25.32 | -7.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 76-74 | 50.7 | 50.2 | 0.4 | -4.88 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 283-277 | 50.5 | 49.3 | 1.2 | -19.86 | -3.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 42-46 | 47.7 | 49.9 | -2.1 | -7.93 | -9.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 507-500 | 50.3 | 49.2 | 1.1 | -43.7 | -4.3 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 88-77 | 53.3 | 48.7 | 4.6 | -1.71 | -1.0 |  |  | no edge shown yet |
| money_level+money_moving | spread | 506-501 | 50.2 | 49.2 | 1.0 | -45.62 | -4.5 |  |  | no edge shown yet |
| money_level+pin_move | spread | 218-224 | 49.3 | 49.8 | -0.5 | -27.26 | -6.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 173-165 | 51.2 | 49.1 | 2.1 | -15.79 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 22-19 | 53.7 | 50.6 | 3.0 | -0.11 | -0.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 77-90 | 46.1 | 50.5 | -4.4 | -19.86 | -11.9 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 69-66 | 51.1 | 49.9 | 1.2 | -3.87 | -2.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 129-138 | 48.3 | 50.3 | -2.0 | -21.62 | -8.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 63-45 | 58.3 | 50.4 | 7.9 | +10.3 | 9.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 128-136 | 48.5 | 50.3 | -1.8 | -20.6 | -7.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 114-109 | 51.1 | 51.1 | 0.0 | -3.12 | -1.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 23-12 | 65.7 | 51.1 | 14.6 | +8.93 | 25.5 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 43-34 | 55.8 | 51.1 | 4.7 | +5.32 | 6.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 28-21 | 57.1 | 50.2 | 7.0 | +4.3 | 8.8 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 67-78 | 46.2 | 50.9 | -4.7 | -17.09 | -11.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 28-39 | 41.8 | 50.2 | -8.4 | -13.79 | -20.6 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.9 | 47.1 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 26-26 | 50.0 | 50.9 | -0.9 | -2.43 | -4.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 29-41 | 41.4 | 51.2 | -9.7 | -14.1 | -20.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 42-34 | 55.3 | 51.1 | 4.2 | +4.37 | 5.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 61-63 | 49.2 | 51.5 | -2.3 | -6.27 | -5.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-6 | 66.7 | 51.3 | 15.4 | +5.04 | 28.0 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | spread | 6-6 | 50.0 | 51.9 | -1.9 | -0.82 | -6.9 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 15-15 | 50.0 | 51.0 | -1.0 | -1.76 | -5.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 173-164 | 51.3 | 49.8 | 1.6 | -5.5 | -1.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 401-407 | 49.6 | 50.1 | -0.5 | -43.94 | -5.4 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 397-399 | 49.9 | 50.1 | -0.2 | -39.36 | -4.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 689-706 | 49.4 | 49.9 | -0.6 | -78.13 | -5.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 111-98 | 53.1 | 50.3 | 2.8 | +0.13 | 0.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 62-48 | 56.4 | 50.1 | 6.2 | +7.07 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 114-99 | 53.5 | 50.1 | 3.4 | +2.32 | 1.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 423-443 | 48.8 | 49.9 | -1.1 | -57.09 | -6.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 431-443 | 49.3 | 49.9 | -0.6 | -49.75 | -5.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 227-225 | 50.2 | 50.1 | 0.1 | -19.34 | -4.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 202-183 | 52.5 | 50.2 | 2.3 | -2.84 | -0.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 179-164 | 52.2 | 50.0 | 2.2 | -2.78 | -0.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 246-277 | 47.0 | 49.8 | -2.7 | -50.28 | -9.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 279-289 | 49.1 | 49.9 | -0.8 | -34.39 | -6.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 161-173 | 48.2 | 49.7 | -1.5 | -24.96 | -7.5 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 228-210 | 52.1 | 49.8 | 2.3 | -1.14 | -0.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 323-323 | 50.0 | 50.1 | -0.1 | -30.41 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 159-142 | 52.8 | 50.0 | 2.8 | +1.18 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 172-159 | 52.0 | 50.0 | 1.9 | -4.12 | -1.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 172-160 | 51.8 | 50.0 | 1.8 | -5.08 | -1.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 96-83 | 53.6 | 50.1 | 3.5 | +2.44 | 1.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 98-83 | 54.1 | 50.1 | 4.0 | +4.22 | 2.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 80-59 | 57.6 | 50.1 | 7.4 | +11.99 | 8.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 31-18 | 63.3 | 49.9 | 13.3 | +9.54 | 19.5 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 49.8 | 5.2 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 70-84 | 45.5 | 49.7 | -4.2 | -19.64 | -12.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 228-207 | 52.4 | 49.8 | 2.6 | +1.86 | 0.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 156-170 | 47.9 | 49.7 | -1.9 | -26.5 | -8.1 |  |  | DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 90-83 | 52.0 | 49.9 | 2.2 | -0.93 | -0.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 119-114 | 51.1 | 49.7 | 1.3 | -4.94 | -2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 281-290 | 49.2 | 49.9 | -0.7 | -33.48 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 329-339 | 49.3 | 49.9 | -0.7 | -38.54 | -5.8 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | total | 53-58 | 47.7 | 49.8 | -2.0 | -9.53 | -8.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 49.9 | 5.3 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 30-14 | 68.2 | 50.0 | 18.2 | +12.74 | 28.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 137-117 | 53.9 | 49.7 | 4.2 | +9.03 | 3.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 254-220 | 53.6 | 49.8 | 3.8 | +12.96 | 2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 52-39 | 57.1 | 49.8 | 7.4 | +8.81 | 9.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 90-69 | 56.6 | 49.9 | 6.7 | +13.05 | 8.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 156-130 | 54.5 | 49.7 | 4.8 | +13.24 | 4.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 247-215 | 53.5 | 49.8 | 3.7 | +11.51 | 2.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 160-134 | 54.4 | 49.7 | 4.7 | +12.93 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 147-122 | 54.6 | 49.8 | 4.9 | +12.94 | 4.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 52-41 | 55.9 | 49.8 | 6.1 | +6.16 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 137-117 | 53.9 | 49.7 | 4.2 | +9.03 | 3.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 160-134 | 54.4 | 49.7 | 4.7 | +12.93 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 57-43 | 57.0 | 49.8 | 7.2 | +8.63 | 8.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 254-220 | 53.6 | 49.8 | 3.8 | +12.96 | 2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 88-70 | 55.7 | 49.7 | 6.0 | +10.89 | 6.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 138-109 | 55.9 | 49.8 | 6.1 | +17.49 | 7.1 |  |  | no edge shown yet |
| money_delta+pin_value | total | 72-50 | 59.0 | 49.8 | 9.2 | +15.17 | 12.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 117-136 | 46.2 | 49.8 | -3.5 | -28.22 | -11.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 70-74 | 48.6 | 49.7 | -1.1 | -9.69 | -6.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 133-138 | 49.1 | 49.7 | -0.6 | -15.55 | -5.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 302-448 | 40.3 | -1.4 | -8.4 |  |
| rlm_quiet | close | 3k+ bets | 133-177 | 42.9 | 0.9 | -6.3 |  |
| rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.9 | -1.4 |  |
| rlm_quiet | close | pin $1-2k | 157-221 | 41.5 | -2.4 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 153-197 | 43.7 | 6.2 | 4.0 |  |
| rlm_quiet | close | pin limit <$1k | 87-82 | 51.5 | 1.9 | -1.0 |  |
| pin_move | close | 1-3k bets | 699-674 | 50.9 | 1.7 | -0.3 |  |
| pin_move | close | 3k+ bets | 275-308 | 47.2 | -2.5 | -8.2 |  |
| pin_move | close | <1k bets | 156-157 | 49.8 | -0.3 | 0.5 |  |
| pin_move | close | pin $1-2k | 520-519 | 50.0 | 0.2 | -1.3 |  |
| pin_move | close | pin $2k+ | 437-450 | 49.3 | 0.3 | -3.2 |  |
| pin_move | close | pin limit <$1k | 173-173 | 50.0 | 0.3 | -3.1 |  |
| money_delta | close | 1-3k bets | 397-494 | 44.6 | 0.5 | -6.4 |  |
| money_delta | close | 3k+ bets | 174-217 | 44.5 | 1.1 | -1.5 |  |
| money_delta | close | <1k bets | 86-127 | 40.4 | -2.3 | -4.1 |  |
| money_delta | close | pin $1-2k | 237-248 | 48.9 | 3.4 | 4.0 |  |
| money_delta | close | pin $2k+ | 185-251 | 42.4 | 1.6 | -6.6 |  |
| money_delta | close | pin limit <$1k | 94-92 | 50.5 | 1.1 | -0.7 |  |
| pin_rlm | close | 1-3k bets | 186-221 | 45.7 | 4.4 | 5.9 |  |
| pin_rlm | close | 3k+ bets | 75-109 | 40.8 | -0.5 | -9.5 |  |
| pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.8 | 16.7 |  |
| pin_rlm | close | pin $1-2k | 136-153 | 47.1 | 3.2 | 7.4 |  |
| pin_rlm | close | pin $2k+ | 101-171 | 37.1 | 2.0 | -5.1 |  |
| pin_rlm | close | pin limit <$1k | 67-56 | 54.5 | 5.4 | 11.8 |  |
| follow_move | close | 1-3k bets | 1122-1064 | 51.3 | 1.1 | -4.6 |  |
| follow_move | close | 3k+ bets | 417-426 | 49.5 | -1.0 | -7.1 |  |
| follow_move | close | <1k bets | 298-266 | 52.8 | 1.6 | -4.7 |  |
| follow_move | close | pin $1-2k | 583-606 | 49.0 | -1.2 | -6.9 |  |
| follow_move | close | pin $2k+ | 531-482 | 52.4 | 2.0 | -1.5 |  |
| follow_move | close | pin limit <$1k | 218-213 | 50.6 | 0.6 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 271-341 | 44.3 | 1.4 | -2.4 |  |
| rlm_ratio | close | 3k+ bets | 101-130 | 43.7 | 1.1 | -5.7 |  |
| rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.3 | 13.2 |  |
| rlm_ratio | close | pin $1-2k | 165-171 | 49.1 | 4.1 | 6.0 |  |
| rlm_ratio | close | pin $2k+ | 97-144 | 40.2 | 3.5 | -4.6 |  |
| rlm_ratio | close | pin limit <$1k | 84-69 | 54.9 | 5.6 | 5.8 |  |
| money_level | close | 1-3k bets | 1446-1067 | 57.5 | 2.2 | -3.0 |  |
| money_level | close | 3k+ bets | 534-461 | 53.7 | -1.2 | -6.5 |  |
| money_level | close | <1k bets | 364-272 | 57.2 | 1.3 | -7.5 |  |
| money_level | close | pin $1-2k | 694-637 | 52.1 | -1.6 | -7.7 |  |
| money_level | close | pin $2k+ | 662-531 | 55.5 | -1.8 | -7.9 |  |
| money_level | close | pin limit <$1k | 245-242 | 50.3 | 0.0 | -4.6 |  |
| sharp_gap | close | 1-3k bets | 1121-1282 | 46.7 | -1.0 | -7.8 |  |
| sharp_gap | close | 3k+ bets | 447-520 | 46.2 | -1.2 | -5.2 |  |
| sharp_gap | close | <1k bets | 291-310 | 48.4 | 0.2 | -5.6 |  |
| sharp_gap | close | pin $1-2k | 609-668 | 47.7 | -0.6 | -4.1 |  |
| sharp_gap | close | pin $2k+ | 517-633 | 45.0 | -1.3 | -7.0 |  |
| sharp_gap | close | pin limit <$1k | 232-234 | 49.8 | 0.2 | -2.8 |  |
| money_moving | close | 1-3k bets | 1132-1278 | 47.0 | -0.9 | -7.7 |  |
| money_moving | close | 3k+ bets | 450-519 | 46.4 | -1.3 | -5.7 |  |
| money_moving | close | <1k bets | 290-308 | 48.5 | 0.4 | -4.6 |  |
| money_moving | close | pin $1-2k | 609-671 | 47.6 | -0.9 | -4.4 |  |
| money_moving | close | pin $2k+ | 523-627 | 45.5 | -0.9 | -6.5 |  |
| money_moving | close | pin limit <$1k | 230-242 | 48.7 | -0.9 | -4.8 |  |
| pin_value | close | 1-3k bets | 498-468 | 51.6 | 2.9 | 2.9 |  |
| pin_value | close | 3k+ bets | 171-193 | 47.0 | -2.2 | -9.5 |  |
| pin_value | close | <1k bets | 123-104 | 54.2 | 5.9 | 10.3 |  |
| pin_value | close | pin $1-2k | 367-381 | 49.1 | 0.2 | -2.7 |  |
| pin_value | close | pin $2k+ | 240-246 | 49.4 | 1.7 | 1.1 |  |
| pin_value | close | pin limit <$1k | 187-139 | 57.4 | 7.4 | 10.2 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.1 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 429-441 | 49.3 | -1.4 | -7.3 |  |
| consensus_gap | close | 3k+ bets | 172-183 | 48.5 | -3.7 | -4.1 |  |
| consensus_gap | close | <1k bets | 106-127 | 45.5 | -3.4 | -12.4 |  |
| consensus_gap | close | pin $1-2k | 214-203 | 51.3 | 0.2 | 4.1 |  |
| consensus_gap | close | pin $2k+ | 223-208 | 51.7 | -2.5 | -3.3 |  |
| consensus_gap | close | pin limit <$1k | 77-66 | 53.8 | 3.8 | 4.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 155-128 | 54.8 | 2.6 | 0.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 290-171 | 62.9 | 3.3 | 2.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 182-229 | 44.3 | -3.0 | -7.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 112-93 | 54.6 | 3.9 | 9.4 |  |
| consensus_gap+pin_value | close | 1-3k bets | 157-158 | 49.8 | 2.8 | 3.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 181-234 | 43.6 | -3.2 | -8.0 |  |
| follow_move+money_level | close | 1-3k bets | 668-478 | 58.3 | 2.6 | -2.8 |  |
| follow_move+money_moving | close | 1-3k bets | 608-654 | 48.2 | -0.1 | -5.4 |  |
| follow_move+pin_move | close | 1-3k bets | 505-499 | 50.3 | 1.0 | -2.6 |  |
| follow_move+pin_value | close | 1-3k bets | 172-150 | 53.4 | 4.0 | 4.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 609-653 | 48.3 | 0.1 | -4.8 |  |
| money_level+money_moving | close | 1-3k bets | 776-675 | 53.5 | 1.1 | -3.7 |  |
| money_level+pin_move | close | 1-3k bets | 384-327 | 54.0 | 1.2 | -1.7 |  |
| money_level+pin_value | close | 1-3k bets | 251-212 | 54.2 | 4.2 | 1.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 759-668 | 53.2 | 1.0 | -3.7 |  |
| money_moving+pin_move | close | 1-3k bets | 402-415 | 49.2 | 1.3 | -1.1 |  |
| money_moving+pin_value | close | 1-3k bets | 223-232 | 49.0 | 1.0 | -1.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1089-1239 | 46.8 | -0.9 | -7.4 |  |
| pin_move+pin_value | close | 1-3k bets | 218-204 | 51.7 | 2.1 | -0.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 406-418 | 49.3 | 1.5 | -0.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 224-238 | 48.5 | 0.5 | -2.5 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 302-448 | 40.3 | -1.4 | -8.4 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 165-262 | 38.6 | -2.3 | -8.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 42-86 | 32.8 | -5.7 | -16.5 |  |
| follow_move+money_delta | close | 1-3k bets | 200-244 | 45.0 | 0.3 | -8.2 |  |
| money_delta+money_level | close | 1-3k bets | 123-114 | 51.9 | 4.4 | 5.3 |  |
| money_delta+money_moving | close | 1-3k bets | 285-404 | 41.4 | -1.1 | -10.2 |  |
| money_delta+pin_value | close | 1-3k bets | 87-72 | 54.7 | 7.7 | 10.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 284-400 | 41.5 | -0.9 | -9.9 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 146-162 | 47.4 | 2.2 | -2.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-42 | 39.1 | 0.4 | 5.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 68-49 | 58.1 | 11.0 | 12.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 175-179 | 49.4 | 6.5 | 8.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 51-46 | 52.6 | 6.4 | 14.9 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 186-221 | 45.7 | 4.4 | 5.9 |  |
| money_delta+pin_rlm | close | 1-3k bets | 100-129 | 43.7 | 2.6 | -3.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 181-213 | 45.9 | 4.6 | 6.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 33-44 | 42.9 | 2.5 | 3.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 271-341 | 44.3 | 1.4 | -2.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 137-181 | 43.1 | 0.2 | -9.9 |  |
| money_level+rlm_ratio | close | 1-3k bets | 106-96 | 52.5 | 4.5 | 1.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 264-330 | 44.4 | 1.5 | -1.8 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 155-154 | 50.2 | 6.3 | 7.2 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 48-38 | 55.8 | 7.8 | 7.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 271-341 | 44.3 | 1.4 | -2.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-52 | 29.7 | -7.7 | -18.9 |  |
| follow_move+pin_rlm | close | 1-3k bets | 146-163 | 47.2 | 4.9 | 3.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 159-260 | 37.9 | -2.9 | -9.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 149-188 | 44.2 | 1.2 | -2.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 73-114 | 39.0 | -0.1 | -5.6 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 146-163 | 47.2 | 4.9 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 134-224 | 37.4 | -2.2 | -7.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 87-152 | 36.4 | -4.9 | -21.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-47 | 45.3 | -1.9 | -1.0 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 65-58 | 52.8 | -1.5 | -4.6 |  |
| consensus_gap+money_moving | close | 3k+ bets | 72-101 | 41.6 | -7.3 | -2.6 |  |
| consensus_gap+pin_move | close | 3k+ bets | 53-48 | 52.5 | -0.8 | -1.9 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -4.8 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 61-63 | 49.2 | 1.3 | -1.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 3.0 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 71-102 | 41.0 | -7.4 | -1.8 |  |
| follow_move+money_moving | close | 3k+ bets | 220-265 | 45.4 | -2.8 | -11.0 |  |
| follow_move+pin_move | close | 3k+ bets | 212-229 | 48.1 | -1.6 | -6.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 66-82 | 44.6 | 2.3 | -2.9 |  |
| follow_move+pin_value | close | 3k+ bets | 67-69 | 49.3 | -0.7 | -7.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 101-130 | 43.7 | 1.1 | -5.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 219-264 | 45.3 | -2.4 | -9.8 |  |
| money_moving+pin_move | close | 3k+ bets | 148-194 | 43.3 | -4.8 | -13.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 73-106 | 40.8 | -0.4 | -9.1 |  |
| money_moving+pin_value | close | 3k+ bets | 82-104 | 44.1 | -4.5 | -12.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 97-127 | 43.3 | 0.7 | -6.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 437-506 | 46.3 | -1.2 | -5.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 70-93 | 42.9 | 0.0 | -5.5 |  |
| pin_move+pin_value | close | 3k+ bets | 80-90 | 47.1 | -2.6 | -11.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 66-81 | 44.9 | 1.2 | -4.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 146-195 | 42.8 | -4.9 | -13.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-25 | 39.0 | -8.8 | -25.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 66-82 | 44.6 | 2.3 | -2.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 75-109 | 40.8 | -0.5 | -9.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-18 | 48.6 | -1.5 | -7.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 82-104 | 44.1 | -4.7 | -12.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 101-130 | 43.7 | 1.1 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 79-110 | 41.8 | -2.0 | -11.5 |  |
| money_level+money_moving | close | 3k+ bets | 278-276 | 50.2 | -1.9 | -7.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 272-273 | 49.9 | -1.9 | -6.8 |  |
| follow_move+money_level | close | 3k+ bets | 224-197 | 53.2 | -2.6 | -9.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 31-31 | 50.0 | 3.8 | 1.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 108-98 | 52.4 | -6.5 | -12.7 |  |
| money_level+pin_move | close | 3k+ bets | 129-137 | 48.5 | -5.6 | -12.9 |  |
| money_level+pin_value | close | 3k+ bets | 84-97 | 46.4 | -4.0 | -13.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.2 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 133-177 | 42.9 | 0.9 | -6.3 |  |
| money_delta+money_moving | close | 3k+ bets | 134-167 | 44.5 | 2.0 | 1.9 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 59-87 | 40.4 | -0.0 | -8.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 75-109 | 40.8 | -0.9 | -10.7 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 72-108 | 40.0 | -1.7 | -12.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-32 | 41.8 | 1.9 | 17.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 39-64 | 37.9 | -3.1 | -15.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 132-164 | 44.6 | 2.2 | 2.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-97 | 43.3 | 0.6 | -5.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 37-57 | 39.4 | -0.8 | -10.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-27 | 41.3 | -8.4 | -21.4 |  |
| money_delta+money_level | close | 3k+ bets | 50-51 | 49.5 | 3.5 | -0.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 20-21 | 48.8 | 4.1 | 2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 37-41 | 47.4 | -0.1 | -8.8 |  |
| money_delta+pin_move | close | 3k+ bets | 63-85 | 42.6 | -2.8 | -10.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 45-57 | 44.1 | 2.6 | -0.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 55-62 | 47.0 | 4.9 | 2.7 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.1 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 191-164 | 53.8 | 0.8 | -8.8 |  |
| money_level+sharp_gap | close | <1k bets | 195-166 | 54.0 | 0.8 | -9.0 |  |
| money_moving+sharp_gap | close | <1k bets | 283-304 | 48.2 | 0.2 | -5.1 |  |
| consensus_gap+money_level | close | <1k bets | 68-47 | 59.1 | -0.6 | -12.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-62 | 41.5 | -5.9 | -14.8 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.3 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-31 | 49.2 | 3.4 | 15.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-64 | 40.7 | -6.3 | -16.1 |  |
| money_level+pin_move | close | <1k bets | 81-80 | 50.3 | -3.2 | -10.0 |  |
| money_level+pin_value | close | <1k bets | 52-50 | 51.0 | 0.8 | -4.3 |  |
| money_moving+pin_move | close | <1k bets | 81-89 | 47.6 | -0.1 | 5.3 |  |
| money_moving+pin_value | close | <1k bets | 49-41 | 54.4 | 6.7 | 17.5 |  |
| pin_move+pin_value | close | <1k bets | 52-47 | 52.5 | 3.1 | 3.0 |  |
| pin_move+sharp_gap | close | <1k bets | 81-90 | 47.4 | -0.6 | 2.8 |  |
| pin_value+sharp_gap | close | <1k bets | 48-40 | 54.5 | 6.6 | 18.0 |  |
| follow_move+money_delta | close | <1k bets | 43-57 | 43.0 | -0.2 | -0.8 |  |
| follow_move+money_moving | close | <1k bets | 146-134 | 52.1 | 3.3 | 2.3 |  |
| follow_move+pin_move | close | <1k bets | 107-106 | 50.2 | -0.1 | 2.8 |  |
| follow_move+sharp_gap | close | <1k bets | 145-134 | 52.0 | 2.9 | 0.6 |  |
| money_delta+money_moving | close | <1k bets | 62-98 | 38.8 | -1.9 | -1.1 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -8.2 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 62-98 | 38.8 | -1.9 | -1.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 81-104 | 43.8 | 1.9 | -1.4 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.3 | 13.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-34 | 42.4 | 2.2 | 9.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-42 | 44.7 | 3.3 | 8.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-45 | 53.1 | 11.8 | 29.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-68 | 49.6 | 7.3 | 13.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-39 | 51.2 | 11.0 | 27.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.5 | 25.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-68 | 49.6 | 7.3 | 13.2 |  |
| follow_move+money_level | close | <1k bets | 167-109 | 60.5 | 3.0 | -5.0 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -6.1 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.2 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.6 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 43-50 | 46.2 | 4.8 | 16.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-50 | 46.2 | 4.8 | 16.7 |  |
| money_delta+pin_value | close | <1k bets | 18-12 | 60.0 | 13.5 | 37.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-26 | 52.7 | -2.2 | -17.9 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 6.6 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.8 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-39 | 51.2 | 7.7 | 27.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-33 | 51.5 | 6.7 | 32.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.5 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 17.1 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 14.7 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 6.6 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.3 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.8 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-29 | 38.3 | -5.9 | -24.2 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.5 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.7 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.9 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.8 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 83-68 | 55.0 | 1.6 | 0.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 93-105 | 47.0 | -1.9 | 4.3 |  |
| consensus_gap+pin_move | close | pin $1-2k | 82-74 | 52.6 | 0.3 | 6.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-22 | 46.3 | 3.7 | 24.4 |  |
| consensus_gap+pin_value | close | pin $1-2k | 111-119 | 48.3 | 0.9 | -0.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 22-18 | 55.0 | 9.9 | 15.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 91-103 | 46.9 | -1.3 | 5.2 |  |
| follow_move+money_moving | close | pin $1-2k | 340-368 | 48.0 | -0.7 | -4.4 |  |
| follow_move+pin_move | close | pin $1-2k | 371-392 | 48.6 | -1.2 | -4.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 117-121 | 49.2 | 4.2 | 9.0 |  |
| follow_move+pin_value | close | pin $1-2k | 131-133 | 49.6 | -0.1 | -6.2 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 165-171 | 49.1 | 4.1 | 6.0 |  |
| follow_move+sharp_gap | close | pin $1-2k | 344-367 | 48.4 | -0.4 | -3.9 |  |
| money_moving+pin_move | close | pin $1-2k | 295-320 | 48.0 | -0.8 | -1.8 |  |
| money_moving+pin_rlm | close | pin $1-2k | 132-146 | 47.5 | 3.4 | 8.7 |  |
| money_moving+pin_value | close | pin $1-2k | 152-180 | 45.8 | -2.7 | -8.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 162-164 | 49.7 | 4.5 | 7.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 592-651 | 47.6 | -0.7 | -3.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 133-136 | 49.4 | 4.5 | 11.7 |  |
| pin_move+pin_value | close | pin $1-2k | 157-180 | 46.6 | -3.2 | -11.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 128-121 | 51.4 | 5.4 | 12.3 |  |
| pin_move+sharp_gap | close | pin $1-2k | 298-325 | 47.8 | -0.6 | -2.1 |  |
| pin_rlm+pin_value | close | pin $1-2k | 33-40 | 45.2 | -3.2 | -9.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 117-121 | 49.2 | 4.2 | 9.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 136-153 | 47.1 | 3.2 | 7.4 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 37-34 | 52.1 | 3.0 | -0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 151-176 | 46.2 | -2.2 | -7.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 165-171 | 49.1 | 4.1 | 6.0 |  |
| follow_move+money_level | close | pin $1-2k | 339-303 | 52.8 | -1.2 | -7.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 65-56 | 53.7 | 6.2 | 4.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 387-393 | 49.6 | -1.7 | -8.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-19 | 36.7 | -5.8 | -15.8 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 157-221 | 41.5 | -2.4 | -8.1 |  |
| money_level+money_moving | close | pin $1-2k | 389-396 | 49.6 | -1.9 | -8.6 |  |
| consensus_gap+money_level | close | pin $1-2k | 130-102 | 56.0 | -1.1 | -4.6 |  |
| money_level+pin_value | close | pin $1-2k | 176-171 | 50.7 | 0.7 | -5.3 |  |
| money_level+pin_move | close | pin $1-2k | 271-267 | 50.4 | -2.2 | -8.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 96-120 | 44.4 | 0.7 | 3.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 111-138 | 44.6 | -0.7 | 1.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 59-79 | 42.8 | -0.7 | 5.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 78-101 | 43.6 | 0.6 | 4.5 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 96-121 | 44.2 | 0.5 | 2.4 |  |
| money_level+pin_rlm | close | pin $1-2k | 45-41 | 52.3 | 6.1 | 2.9 |  |
| follow_move+money_delta | close | pin $1-2k | 123-139 | 46.9 | 1.5 | -2.6 |  |
| money_delta+money_moving | close | pin $1-2k | 167-195 | 46.1 | 2.2 | 2.3 |  |
| money_delta+pin_move | close | pin $1-2k | 114-121 | 48.5 | 2.2 | 2.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 77-91 | 45.8 | 2.9 | 2.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 89-98 | 47.6 | 3.4 | 1.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 167-193 | 46.4 | 2.5 | 2.9 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 68-65 | 51.1 | 3.4 | -0.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 28-32 | 46.7 | 5.6 | 30.4 |  |
| money_delta+pin_value | close | pin $1-2k | 69-64 | 51.9 | 3.9 | 5.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 50-82 | 37.9 | -4.9 | -14.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-51 | 37.0 | -12.0 | -28.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 71-56 | 55.9 | -0.8 | -7.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-41 | 30.5 | -6.0 | -37.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 151-109 | 58.1 | -5.2 | -10.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 80-119 | 40.2 | -8.1 | -12.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 70-66 | 51.5 | -0.6 | -4.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 80-84 | 48.8 | 3.7 | 7.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-18 | 25.0 | -10.2 | -45.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 81-123 | 39.7 | -8.5 | -11.7 |  |
| follow_move+money_delta | close | pin $2k+ | 76-107 | 41.5 | 1.0 | -9.5 |  |
| follow_move+money_level | close | pin $2k+ | 290-207 | 58.4 | -0.4 | -5.4 |  |
| follow_move+money_moving | close | pin $2k+ | 249-282 | 46.9 | 0.3 | -6.0 |  |
| follow_move+pin_move | close | pin $2k+ | 335-321 | 51.1 | 2.0 | -0.5 |  |
| follow_move+pin_value | close | pin $2k+ | 75-60 | 55.6 | 6.7 | 12.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 97-144 | 40.2 | 3.5 | -4.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 244-281 | 46.5 | 0.1 | -6.3 |  |
| money_delta+money_level | close | pin $2k+ | 49-46 | 51.6 | 7.0 | 4.8 |  |
| money_delta+money_moving | close | pin $2k+ | 135-200 | 40.3 | 1.6 | -7.4 |  |
| money_delta+pin_move | close | pin $2k+ | 74-113 | 39.6 | -2.0 | -13.5 |  |
| money_delta+pin_value | close | pin $2k+ | 42-47 | 47.2 | 2.4 | -4.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 47-73 | 39.2 | 2.2 | -9.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 133-198 | 40.2 | 1.4 | -7.6 |  |
| money_level+money_moving | close | pin $2k+ | 345-337 | 50.6 | -2.1 | -8.0 |  |
| money_level+pin_move | close | pin $2k+ | 226-186 | 54.9 | -0.7 | -4.0 |  |
| money_level+pin_value | close | pin $2k+ | 111-110 | 50.2 | 0.1 | -6.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 31-33 | 48.4 | 3.8 | -1.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 341-340 | 50.1 | -2.5 | -8.5 |  |
| money_moving+pin_move | close | pin $2k+ | 226-264 | 46.1 | -0.1 | -5.3 |  |
| money_moving+pin_value | close | pin $2k+ | 117-134 | 46.6 | -0.2 | -1.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 97-142 | 40.6 | 3.9 | -3.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 510-620 | 45.1 | -1.1 | -6.6 |  |
| pin_move+pin_value | close | pin $2k+ | 111-101 | 52.4 | 3.5 | 0.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 76-100 | 43.2 | 5.4 | 2.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 224-265 | 45.8 | -0.3 | -5.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-12 | 50.0 | 4.2 | -3.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 117-138 | 45.9 | -1.0 | -3.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 97-144 | 40.2 | 3.5 | -4.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-37 | 26.0 | -8.1 | -27.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -2.8 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 78-114 | 40.6 | 5.0 | -0.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 153-197 | 43.7 | 6.2 | 4.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 101-169 | 37.4 | 2.3 | -4.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 76-116 | 39.6 | 4.5 | -2.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 87-119 | 42.2 | 5.5 | 2.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 106-134 | 44.2 | 5.5 | 3.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 49-87 | 36.0 | 3.6 | -3.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 78-114 | 40.6 | 5.0 | -0.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 101-171 | 37.1 | 2.0 | -5.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 58-99 | 36.9 | 4.2 | -4.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 75-116 | 39.3 | 4.1 | -3.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 52-97 | 34.9 | -0.3 | -12.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 31-24 | 56.4 | 12.9 | 14.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 18-26 | 40.9 | -0.2 | 0.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 43-71 | 37.7 | 0.7 | -13.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-16 | 50.0 | 5.3 | 26.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 52-61 | 46.0 | -3.4 | -11.6 |  |
| money_level+money_moving | close | pin limit <$1k | 131-139 | 48.5 | -1.4 | -7.3 |  |
| money_level+sharp_gap | close | pin limit <$1k | 127-132 | 49.0 | -0.9 | -6.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 218-222 | 49.5 | -0.1 | -3.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 42-38 | 52.5 | 1.9 | -2.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 28-22 | 56.0 | 6.9 | 14.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 58-49 | 54.2 | 4.6 | 6.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 136-144 | 48.6 | -1.0 | -6.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 140-142 | 49.6 | 0.0 | -4.8 |  |
| money_level+pin_move | close | pin limit <$1k | 97-94 | 50.8 | 0.8 | -3.3 |  |
| money_level+pin_value | close | pin limit <$1k | 100-79 | 55.9 | 5.7 | 5.7 |  |
| pin_move+pin_value | close | pin limit <$1k | 82-61 | 57.3 | 7.4 | 12.0 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 31-19 | 62.0 | 12.3 | 15.3 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 36-35 | 50.7 | 1.7 | 2.2 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 38-37 | 50.7 | 1.5 | 1.8 |  |
| follow_move+money_level | close | pin limit <$1k | 109-111 | 49.5 | -0.7 | -6.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 118-124 | 48.8 | -0.9 | -6.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 74-52 | 58.7 | 8.8 | 11.5 |  |
| money_moving+pin_move | close | pin limit <$1k | 110-117 | 48.5 | -1.1 | -5.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 85-64 | 57.0 | 7.3 | 11.3 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 111-116 | 48.9 | -0.7 | -4.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 86-69 | 55.5 | 5.7 | 8.3 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 87-82 | 51.5 | 1.9 | -1.0 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 57-50 | 53.3 | 3.9 | 2.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 76-77 | 49.7 | 0.3 | -1.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-9 | 57.1 | 9.4 | 29.4 |  |
| money_delta+money_level | close | pin limit <$1k | 28-32 | 46.7 | -3.1 | -10.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-14 | 68.9 | 19.5 | 40.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 75-75 | 50.0 | 0.6 | -1.2 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 43-52 | 45.3 | -3.9 | -8.5 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.9 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 36-33 | 52.2 | 3.3 | 6.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 64-54 | 54.2 | 5.2 | 11.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 66-56 | 54.1 | 4.8 | 7.5 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-11 | 70.3 | 21.0 | 46.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 67-56 | 54.5 | 5.4 | 11.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-15 | 62.5 | 12.7 | 19.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 24-26 | 48.0 | -1.0 | -7.6 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 41-46 | 47.1 | -2.2 | -9.2 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 51-45 | 53.1 | 3.8 | 2.2 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 84-69 | 54.9 | 5.6 | 5.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 43-41 | 51.2 | 1.9 | -1.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 51-50 | 50.5 | 1.1 | -2.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 79-66 | 54.5 | 5.2 | 5.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 51-47 | 52.0 | 2.7 | 0.1 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 24-23 | 51.1 | 2.2 | -1.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 51-45 | 53.1 | 3.8 | 2.2 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 49-39 | 55.7 | 6.4 | 7.1 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 84-69 | 54.9 | 5.6 | 5.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-20 | 55.6 | 5.8 | 6.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-26 | 52.7 | 3.3 | 2.2 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 16.0 | 26.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.3 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.6 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 64-77 | 45.4 | 8.4 | 20.8 | 0.45 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -0.9 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-32 | 39.6 | -10.6 | -23.6 | 0.2 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.6 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-22 | 40.5 | -9.9 | -24.1 | 0.34 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-12 | 50.0 | 10.8 | 17.5 | 1.02 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -36.7 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.7 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -19.1 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.3 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.6 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 1043-901 | 53.7 | 3.0 | -1.2 | 0.12 |
| follow_move | early | pin $1-2k | 49-41 | 54.4 | 4.8 | 4.0 | -0.4 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 72-66 | 52.2 | 2.3 | -1.1 | -0.14 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.9 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.1 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.6 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.5 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 43.9 | 59.7 | 0.33 |
| money_level | early | <1k bets | 255-172 | 59.7 | 0.8 | -6.5 | -0.22 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 3.0 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.2 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.1 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.7 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 209-181 | 53.6 | 4.6 | 6.9 | 0.25 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 151-127 | 54.3 | 3.9 | 5.3 | 0.18 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.8 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.3 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 69-74 | 48.3 | -0.9 | -8.8 | 0.11 |
| pin_value | early | pin $1-2k | 22-34 | 39.3 | -8.2 | -26.3 | 0.2 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 61-51 | 54.5 | 4.7 | 3.1 | 0.05 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.6 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.1 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.2 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 514-544 | 48.6 | -2.0 | -8.5 | 0.43 |
| consensus_gap | early | pin $1-2k | 29-33 | 46.8 | -3.1 | -12.9 | 0.37 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-43 | 40.3 | -9.9 | -19.2 | 0.21 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.9 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.6 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.7 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.3 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.3 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.1 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.8 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.8 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.3 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.4 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.8 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.6 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.7 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -20.0 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.1 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.5 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.9 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.4 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.9 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.3 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.3 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.0 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 16.0 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 16.0 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.9 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.9 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.5 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.3 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 82-69 | 54.3 | 0.2 | 0.7 | 1.01 |
| consensus_gap+money_level | early | <1k bets | 65-43 | 60.2 | -3.8 | -7.6 | -0.04 |
| consensus_gap+sharp_gap | early | <1k bets | 46-60 | 43.4 | -7.1 | -9.7 | 0.51 |
| follow_move+money_level | early | <1k bets | 123-58 | 68.0 | 7.8 | -0.0 | 0.03 |
| follow_move+sharp_gap | early | <1k bets | 104-61 | 63.0 | 13.7 | 24.3 | 0.45 |
| money_level+sharp_gap | early | <1k bets | 143-92 | 60.9 | 4.7 | -0.9 | 0.01 |
| follow_move+money_moving | early | <1k bets | 74-51 | 59.2 | 8.1 | 20.7 | 0.41 |
| money_level+money_moving | early | <1k bets | 88-57 | 60.7 | 3.3 | -2.9 | -0.08 |
| money_moving+sharp_gap | early | <1k bets | 94-77 | 55.0 | 6.7 | 15.6 | 0.34 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.6 | -4.6 | 0.59 |
| follow_move+money_delta | early | <1k bets | 6-6 | 50.0 | 10.8 | 40.1 | 1.34 |
| money_delta+money_level | early | <1k bets | 4-5 | 44.4 | 1.7 | -7.0 | 1.5 |
| money_delta+money_moving | early | <1k bets | 11-12 | 47.8 | 9.1 | 14.3 | 1.07 |
| money_delta+sharp_gap | early | <1k bets | 10-10 | 50.0 | 11.9 | 21.9 | 1.23 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.0 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 64-77 | 45.4 | 8.4 | 20.8 | 0.45 |
| money_moving+rlm_quiet | early | <1k bets | 23-25 | 47.9 | 9.2 | 51.7 | 0.62 |
| rlm_quiet+sharp_gap | early | <1k bets | 30-28 | 51.7 | 14.4 | 50.2 | 0.24 |
| follow_move+rlm_ratio | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| rlm_quiet+rlm_ratio | early | <1k bets | 27-22 | 55.1 | 18.4 | 66.1 | 0.1 |
| rlm_ratio+sharp_gap | early | <1k bets | 40-35 | 53.3 | 14.9 | 43.9 | 0.5 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.0 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.3 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-32 | 45.8 | -1.7 | -14.3 | 0.22 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.2 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.0 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.9 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.8 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.4 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -28.6 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.2 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -19.1 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.0 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.7 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.8 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-15 | 57.1 | 18.3 | 85.7 | 1.0 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.5 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.5 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 4.7 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 4.7 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.9 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 26.0 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 1.2 | 6.2 | 0.21 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -18.0 | -20.5 | 0.3 |
| consensus_gap+pin_value | early | pin $1-2k | 10-13 | 43.5 | -0.4 | -19.9 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -0.9 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.1 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 0.9 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 9-8 | 52.9 | -8.0 | -22.9 | 0.11 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.8 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.5 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -13.5 | 16.0 | -2.38 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -13.1 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -40.8 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -36.7 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.9 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -36.7 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 16-10 | 61.5 | 0.8 | -3.9 | -0.3 |
| money_moving+sharp_gap | early | pin $1-2k | 5-10 | 33.3 | -20.9 | -49.3 | 0.18 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 7-9 | 43.8 | -7.4 | -16.2 | 0.23 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 2.8 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.2 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.6 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.0 | -0.4 | -0.03 |
| money_level+rlm_ratio | early | pin $1-2k | 1-1 | 50.0 | -12.2 | -1.0 | 0.75 |
| follow_move+money_moving | early | pin $1-2k | 4-3 | 57.1 | -7.7 | -23.6 | -0.13 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-5 | 50.0 | -4.3 | -17.1 | -0.85 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -28.6 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -39.3 | -100.0 | -1.57 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 2-3 | 40.0 | -9.4 | -30.0 | 0.12 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.3 | -63.3 | 0.4 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.4 | -100.0 | 1.5 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.0 | -31.3 | 0.13 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 52.9 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -52.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -52.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -52.9 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -40.8 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.0 | -12.4 | 0.26 |
| money_level+money_moving | early | pin limit <$1k | 19-7 | 73.1 | 22.4 | 37.7 | 0.32 |
| money_level+sharp_gap | early | pin limit <$1k | 28-20 | 58.3 | 8.8 | 8.7 | 0.24 |
| money_moving+sharp_gap | early | pin limit <$1k | 25-6 | 80.6 | 32.8 | 70.4 | 0.19 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 13-8 | 61.9 | 11.9 | 17.4 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 12-4 | 75.0 | 25.3 | 42.2 | 0.25 |
| pin_value+sharp_gap | early | pin limit <$1k | 14-8 | 63.6 | 13.8 | 20.6 | 0.14 |
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.2 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.3 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 23-24 | 48.9 | 0.0 | -7.9 | 0.26 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.1 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.3 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 22-17 | 56.4 | 6.9 | 6.8 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.9 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.6 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.6 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.2 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.6 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.1 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.6 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.6 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 52.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 22.0 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -9.9 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 37.0 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.1 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.5 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.4 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.7 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.5 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.1 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.9 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.3 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.4 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 183-275 | 40.0 | -1.6 | -8.7 |  |
| rlm_quiet | close | 3k+ bets | 87-115 | 43.1 | 1.3 | -6.5 |  |
| rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.4 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 110-136 | 44.7 | 0.6 | -2.3 |  |
| rlm_quiet | close | pin $2k+ | 98-132 | 42.6 | 4.8 | 6.5 |  |
| rlm_quiet | close | pin limit <$1k | 50-45 | 52.6 | 3.8 | 1.6 |  |
| pin_move | close | 1-3k bets | 387-358 | 51.9 | 3.0 | 2.1 |  |
| pin_move | close | 3k+ bets | 153-179 | 46.1 | -3.7 | -9.7 |  |
| pin_move | close | <1k bets | 89-85 | 51.1 | 1.4 | 6.8 |  |
| pin_move | close | pin $1-2k | 285-281 | 50.4 | 0.8 | -0.2 |  |
| pin_move | close | pin $2k+ | 260-256 | 50.4 | 1.6 | 0.9 |  |
| pin_move | close | pin limit <$1k | 84-88 | 48.8 | -0.9 | -6.6 |  |
| money_delta | close | 1-3k bets | 195-234 | 45.5 | 2.3 | -5.4 |  |
| money_delta | close | 3k+ bets | 93-107 | 46.5 | 2.9 | -1.5 |  |
| money_delta | close | <1k bets | 47-65 | 42.0 | -0.9 | 11.8 |  |
| money_delta | close | pin $1-2k | 121-130 | 48.2 | 3.3 | 4.5 |  |
| money_delta | close | pin $2k+ | 102-134 | 43.2 | 2.7 | -2.4 |  |
| money_delta | close | pin limit <$1k | 44-38 | 53.7 | 4.8 | 3.1 |  |
| pin_rlm | close | 1-3k bets | 98-124 | 44.1 | 3.6 | -2.6 |  |
| pin_rlm | close | 3k+ bets | 43-61 | 41.3 | 0.8 | -7.1 |  |
| pin_rlm | close | <1k bets | 22-28 | 44.0 | 2.1 | 23.9 |  |
| pin_rlm | close | pin $1-2k | 75-85 | 46.9 | 3.3 | 5.9 |  |
| pin_rlm | close | pin $2k+ | 62-101 | 38.0 | 2.6 | -4.7 |  |
| pin_rlm | close | pin limit <$1k | 26-27 | 49.1 | 0.4 | -5.6 |  |
| follow_move | close | 1-3k bets | 567-579 | 49.5 | 0.3 | -4.8 |  |
| follow_move | close | 3k+ bets | 224-246 | 47.7 | -1.8 | -9.1 |  |
| follow_move | close | <1k bets | 174-155 | 52.9 | 2.8 | 0.1 |  |
| follow_move | close | pin $1-2k | 321-317 | 50.3 | 0.7 | -2.9 |  |
| follow_move | close | pin $2k+ | 307-296 | 50.9 | 1.4 | -0.1 |  |
| follow_move | close | pin limit <$1k | 110-108 | 50.5 | 0.6 | -3.7 |  |
| rlm_ratio | close | 1-3k bets | 143-185 | 43.6 | 2.2 | -2.0 |  |
| rlm_ratio | close | 3k+ bets | 52-84 | 38.2 | -3.1 | -18.5 |  |
| rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.4 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 95-96 | 49.7 | 5.9 | 9.7 |  |
| rlm_ratio | close | pin $2k+ | 57-90 | 38.8 | 2.8 | -4.0 |  |
| rlm_ratio | close | pin limit <$1k | 40-35 | 53.3 | 4.5 | 2.6 |  |
| money_level | close | 1-3k bets | 741-564 | 56.8 | 1.4 | -3.9 |  |
| money_level | close | 3k+ bets | 287-265 | 52.0 | -2.8 | -9.2 |  |
| money_level | close | <1k bets | 215-148 | 59.2 | 3.3 | -3.8 |  |
| money_level | close | pin $1-2k | 369-354 | 51.0 | -2.6 | -10.1 |  |
| money_level | close | pin $2k+ | 377-309 | 55.0 | -2.2 | -8.3 |  |
| money_level | close | pin limit <$1k | 118-120 | 49.6 | -1.3 | -6.2 |  |
| sharp_gap | close | 1-3k bets | 589-652 | 47.5 | -0.3 | -7.5 |  |
| sharp_gap | close | 3k+ bets | 233-300 | 43.7 | -3.7 | -13.0 |  |
| sharp_gap | close | <1k bets | 174-167 | 51.0 | 2.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 328-359 | 47.7 | -0.1 | -3.3 |  |
| sharp_gap | close | pin $2k+ | 290-370 | 43.9 | -2.3 | -9.7 |  |
| sharp_gap | close | pin limit <$1k | 113-112 | 50.2 | 0.6 | -4.0 |  |
| money_moving | close | 1-3k bets | 597-649 | 47.9 | -0.0 | -6.8 |  |
| money_moving | close | 3k+ bets | 237-297 | 44.4 | -3.5 | -12.5 |  |
| money_moving | close | <1k bets | 175-165 | 51.5 | 3.1 | 3.3 |  |
| money_moving | close | pin $1-2k | 332-357 | 48.2 | 0.2 | -2.7 |  |
| money_moving | close | pin $2k+ | 295-366 | 44.6 | -1.8 | -8.7 |  |
| money_moving | close | pin limit <$1k | 117-113 | 50.9 | 1.2 | -2.7 |  |
| pin_value | close | 1-3k bets | 276-233 | 54.2 | 4.7 | 5.9 |  |
| pin_value | close | 3k+ bets | 87-107 | 44.8 | -5.0 | -14.9 |  |
| pin_value | close | <1k bets | 67-59 | 53.2 | 4.2 | 9.7 |  |
| pin_value | close | pin $1-2k | 200-193 | 50.9 | 1.4 | -0.7 |  |
| pin_value | close | pin $2k+ | 139-132 | 51.3 | 2.3 | 3.2 |  |
| pin_value | close | pin limit <$1k | 93-75 | 55.4 | 5.1 | 5.2 |  |
| consensus_gap | close | 1-3k bets | 217-161 | 57.4 | 3.5 | -0.0 |  |
| consensus_gap | close | 3k+ bets | 90-86 | 51.1 | -5.0 | -12.7 |  |
| consensus_gap | close | <1k bets | 66-49 | 57.4 | 3.7 | 6.4 |  |
| consensus_gap | close | pin $1-2k | 103-82 | 55.7 | 2.2 | 10.3 |  |
| consensus_gap | close | pin $2k+ | 139-99 | 58.4 | 0.5 | 0.7 |  |
| consensus_gap | close | pin limit <$1k | 26-23 | 53.1 | 3.7 | 0.8 |  |
| follow_move+pin_move | close | 1-3k bets | 279-273 | 50.5 | 1.7 | -0.7 |  |
| money_delta+money_moving | close | 1-3k bets | 143-194 | 42.4 | 0.7 | -9.1 |  |
| money_delta+sharp_gap | close | 1-3k bets | 143-192 | 42.7 | 1.0 | -8.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 581-638 | 47.7 | -0.2 | -6.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 148-74 | 66.7 | 6.0 | 3.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 183-275 | 40.0 | -1.6 | -8.7 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 95-118 | 44.6 | 2.1 | -0.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 66-48 | 57.9 | 5.1 | 1.5 |  |
| follow_move+money_level | close | 1-3k bets | 294-224 | 56.8 | 1.4 | -2.8 |  |
| money_level+money_moving | close | 1-3k bets | 393-338 | 53.8 | 1.2 | -4.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 386-337 | 53.4 | 0.9 | -4.5 |  |
| consensus_gap+money_moving | close | 1-3k bets | 83-76 | 52.2 | 1.7 | -2.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 57-37 | 60.6 | 9.6 | 18.9 |  |
| consensus_gap+pin_value | close | 1-3k bets | 69-57 | 54.8 | 6.1 | 9.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 84-78 | 51.9 | 1.6 | -2.4 |  |
| follow_move+money_moving | close | 1-3k bets | 301-333 | 47.5 | 0.1 | -4.2 |  |
| follow_move+pin_value | close | 1-3k bets | 97-73 | 57.1 | 6.7 | 13.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 301-334 | 47.4 | 0.0 | -4.5 |  |
| money_level+pin_move | close | 1-3k bets | 190-150 | 55.9 | 2.8 | 1.3 |  |
| money_level+pin_value | close | 1-3k bets | 139-111 | 55.6 | 5.0 | 3.7 |  |
| money_moving+pin_move | close | 1-3k bets | 207-202 | 50.6 | 3.4 | 1.4 |  |
| money_moving+pin_value | close | 1-3k bets | 121-110 | 52.4 | 3.7 | 2.5 |  |
| pin_move+pin_value | close | 1-3k bets | 117-103 | 53.2 | 3.0 | 0.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 204-206 | 49.8 | 2.7 | -0.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 120-113 | 51.5 | 2.7 | 0.8 |  |
| follow_move+money_delta | close | 1-3k bets | 104-132 | 44.1 | 1.1 | -8.2 |  |
| money_delta+pin_move | close | 1-3k bets | 75-78 | 49.0 | 5.9 | -2.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 56-97 | 36.6 | -3.7 | -19.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 143-185 | 43.6 | 2.2 | -2.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 102-154 | 39.8 | -0.5 | -5.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 142-179 | 44.2 | 2.7 | -0.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 82-136 | 37.6 | -1.7 | -7.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 101-156 | 39.3 | -1.2 | -6.8 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 143-185 | 43.6 | 2.2 | -2.0 |  |
| money_delta+money_level | close | 1-3k bets | 48-39 | 55.2 | 8.4 | 8.5 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-22 | 31.2 | -7.8 | -34.2 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 14-14 | 50.0 | 10.6 | 3.2 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 71-103 | 40.8 | 0.1 | -11.8 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-13 | 43.5 | 3.3 | -6.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 29-19 | 60.4 | 14.5 | 17.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 98-119 | 45.2 | 4.4 | -0.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 98-124 | 44.1 | 3.6 | -2.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 47-39 | 54.7 | 8.5 | 6.7 |  |
| consensus_gap+money_delta | close | 1-3k bets | 16-18 | 47.1 | 7.2 | 8.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 83-91 | 47.7 | 6.7 | 7.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 51-72 | 41.5 | 1.9 | -16.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 95-99 | 49.0 | 7.1 | 6.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 87-86 | 50.3 | 7.9 | 9.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 48-72 | 40.0 | 0.9 | -1.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 83-91 | 47.7 | 6.7 | 7.2 |  |
| money_delta+pin_value | close | 1-3k bets | 42-26 | 61.8 | 15.8 | 26.1 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 25-26 | 49.0 | 0.8 | 13.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 23-16 | 59.0 | 10.9 | 12.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 22-22 | 50.0 | 4.0 | -4.1 |  |
| money_level+money_moving | close | 3k+ bets | 135-155 | 46.6 | -5.7 | -14.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 130-155 | 45.6 | -6.3 | -14.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 231-294 | 44.0 | -3.6 | -12.5 |  |
| follow_move+money_delta | close | 3k+ bets | 40-62 | 39.2 | -3.7 | -17.6 |  |
| follow_move+money_level | close | 3k+ bets | 104-106 | 49.5 | -6.1 | -15.9 |  |
| follow_move+money_moving | close | 3k+ bets | 116-157 | 42.5 | -5.2 | -17.5 |  |
| follow_move+pin_move | close | 3k+ bets | 119-136 | 46.7 | -2.8 | -9.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 36-49 | 42.4 | 1.7 | -8.7 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 52-84 | 38.2 | -3.1 | -18.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 113-157 | 41.9 | -5.3 | -17.1 |  |
| money_delta+money_level | close | 3k+ bets | 19-29 | 39.6 | -6.6 | -20.9 |  |
| money_delta+money_moving | close | 3k+ bets | 72-83 | 46.5 | 3.7 | 0.5 |  |
| money_delta+pin_move | close | 3k+ bets | 28-42 | 40.0 | -5.3 | -12.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 24-29 | 45.3 | 4.2 | 6.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 26-37 | 41.3 | 0.8 | -10.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 72-83 | 46.5 | 3.7 | 0.5 |  |
| money_level+pin_move | close | 3k+ bets | 62-75 | 45.3 | -9.7 | -20.7 |  |
| money_level+pin_rlm | close | 3k+ bets | 5-12 | 29.4 | -14.9 | -41.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 8-19 | 29.6 | -15.3 | -42.3 |  |
| money_moving+pin_move | close | 3k+ bets | 76-109 | 41.1 | -7.0 | -17.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 42-59 | 41.6 | 1.1 | -6.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 50-83 | 37.6 | -3.7 | -20.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 39-51 | 43.3 | 1.2 | -4.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 33-47 | 41.2 | -0.8 | -14.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 74-110 | 40.2 | -7.6 | -18.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 36-49 | 42.4 | 1.7 | -8.7 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 43-61 | 41.3 | 0.8 | -7.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 52-84 | 38.2 | -3.1 | -18.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 63-52 | 54.8 | -5.8 | -11.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 38-49 | 43.7 | -9.4 | -20.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 36-50 | 41.9 | -10.5 | -22.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 87-115 | 43.1 | 1.3 | -6.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 48-65 | 42.5 | 0.3 | -7.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 28-39 | 41.8 | 1.3 | -8.7 |  |
| money_level+pin_value | close | 3k+ bets | 36-54 | 40.0 | -11.0 | -24.9 |  |
| money_moving+pin_value | close | 3k+ bets | 41-55 | 42.7 | -7.0 | -18.3 |  |
| pin_value+sharp_gap | close | 3k+ bets | 41-56 | 42.3 | -7.6 | -19.1 |  |
| consensus_gap+follow_move | close | 3k+ bets | 34-31 | 52.3 | -5.5 | -13.0 |  |
| consensus_gap+pin_value | close | 3k+ bets | 25-30 | 45.5 | -4.0 | -12.2 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 49-75 | 39.5 | -2.2 | -16.3 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 50-75 | 40.0 | -1.6 | -14.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 26-38 | 40.6 | 1.3 | -9.9 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 39-61 | 39.0 | -1.1 | -14.7 |  |
| pin_move+pin_value | close | 3k+ bets | 46-50 | 47.9 | -2.1 | -9.5 |  |
| follow_move+pin_value | close | 3k+ bets | 33-36 | 47.8 | -2.4 | -9.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 11-9 | 55.0 | 13.3 | 16.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 30-29 | 50.8 | -4.3 | -10.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 1.4 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 19-22 | 46.3 | -2.6 | -9.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | -5.3 | -15.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -3.7 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.5 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-10 | 50.0 | 1.1 | -5.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-8 | 50.0 | 0.7 | -4.7 |  |
| consensus_gap+money_level | close | <1k bets | 49-20 | 71.0 | 9.3 | 3.6 |  |
| consensus_gap+money_moving | close | <1k bets | 27-22 | 55.1 | 2.1 | 8.5 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | 0.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-23 | 54.0 | 1.5 | 7.1 |  |
| follow_move+pin_move | close | <1k bets | 65-61 | 51.6 | 1.8 | 11.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 57-74 | 43.5 | 1.4 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 113-82 | 57.9 | 4.6 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 34-32 | 51.5 | 1.3 | -3.0 |  |
| money_level+sharp_gap | close | <1k bets | 114-84 | 57.6 | 4.2 | -3.1 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.3 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 170-163 | 51.1 | 2.9 | 3.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-22 | 53.2 | 8.4 | 44.8 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.6 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 89-69 | 56.3 | 8.2 | 14.8 |  |
| follow_move+sharp_gap | close | <1k bets | 86-69 | 55.5 | 7.4 | 14.0 |  |
| money_level+pin_move | close | <1k bets | 47-42 | 52.8 | -0.4 | -4.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-32 | 52.9 | 11.6 | 33.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-31 | 53.0 | 11.6 | 34.5 |  |
| follow_move+money_delta | close | <1k bets | 25-36 | 41.0 | -2.7 | 2.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 1.5 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 14.1 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.4 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 35-52 | 40.2 | -0.7 | 17.4 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -14.3 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -12.3 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 27.3 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-24 | 41.5 | 0.7 | 15.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-26 | 40.9 | -0.3 | 11.7 |  |
| money_delta+sharp_gap | close | <1k bets | 35-52 | 40.2 | -0.7 | 17.4 |  |
| money_moving+pin_move | close | <1k bets | 45-45 | 50.0 | 2.4 | 16.9 |  |
| money_moving+pin_rlm | close | <1k bets | 22-28 | 44.0 | 2.1 | 23.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-42 | 49.4 | 7.4 | 21.0 |  |
| pin_move+pin_rlm | close | <1k bets | 22-22 | 50.0 | 6.5 | 40.8 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.3 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 5.0 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 45-45 | 50.0 | 2.4 | 16.9 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 13.9 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 13.7 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 1.5 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-28 | 44.0 | 2.1 | 23.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 22.1 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 22.5 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-29 | 51.7 | 11.0 | 35.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-42 | 49.4 | 7.4 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 20-6 | 76.9 | 17.3 | 19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -2.9 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 90-49 | 64.7 | 7.7 | 5.2 |  |
| money_delta+money_level | close | <1k bets | 6-11 | 35.3 | -9.7 | -28.8 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -13.9 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.2 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.1 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.0 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.3 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 53.9 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 87-100 | 46.5 | 3.3 | 5.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 87-100 | 46.5 | 3.3 | 5.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 323-350 | 48.0 | 0.1 | -2.5 |  |
| consensus_gap+follow_move | close | pin $1-2k | 41-22 | 65.1 | 10.0 | 12.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 65-45 | 59.1 | 1.2 | -3.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 38-40 | 48.7 | -0.9 | 14.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 38-30 | 55.9 | 3.5 | 7.0 |  |
| consensus_gap+pin_value | close | pin $1-2k | 44-48 | 47.8 | -1.3 | 2.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 38-40 | 48.7 | -0.9 | 15.3 |  |
| follow_move+money_level | close | pin $1-2k | 158-132 | 54.5 | 0.6 | -4.0 |  |
| follow_move+money_moving | close | pin $1-2k | 185-178 | 51.0 | 3.1 | 2.9 |  |
| follow_move+pin_move | close | pin $1-2k | 205-215 | 48.8 | -0.5 | -2.1 |  |
| follow_move+pin_value | close | pin $1-2k | 74-65 | 53.2 | 3.2 | 0.9 |  |
| follow_move+sharp_gap | close | pin $1-2k | 186-180 | 50.8 | 2.9 | 2.6 |  |
| money_level+money_moving | close | pin $1-2k | 190-198 | 49.0 | -2.3 | -10.2 |  |
| money_level+pin_move | close | pin $1-2k | 128-130 | 49.6 | -3.0 | -9.4 |  |
| money_level+pin_value | close | pin $1-2k | 100-93 | 51.8 | 1.4 | -3.5 |  |
| money_level+sharp_gap | close | pin $1-2k | 187-199 | 48.4 | -2.6 | -10.8 |  |
| money_moving+pin_move | close | pin $1-2k | 149-153 | 49.3 | 1.1 | 1.8 |  |
| money_moving+pin_value | close | pin $1-2k | 85-82 | 50.9 | 2.0 | 3.4 |  |
| pin_move+pin_value | close | pin $1-2k | 85-89 | 48.9 | -1.4 | -7.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 149-159 | 48.4 | 0.5 | 0.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 84-81 | 50.9 | 2.0 | 3.5 |  |
| follow_move+money_delta | close | pin $1-2k | 68-80 | 45.9 | 1.1 | -4.2 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 110-136 | 44.7 | 0.6 | -2.3 |  |
| money_delta+pin_move | close | pin $1-2k | 55-56 | 49.5 | 4.6 | 4.4 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 38-56 | 40.4 | -2.4 | -11.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 77-89 | 46.4 | 1.4 | 5.1 |  |
| follow_move+pin_rlm | close | pin $1-2k | 68-69 | 49.6 | 5.5 | 13.8 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 95-96 | 49.7 | 5.9 | 9.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 75-74 | 50.3 | 5.8 | 13.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 71-65 | 52.2 | 7.3 | 18.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 44-52 | 45.8 | 2.8 | 13.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 68-69 | 49.6 | 5.5 | 13.8 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 75-85 | 46.9 | 3.3 | 5.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 58-68 | 46.0 | 3.3 | 9.2 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 72-79 | 47.7 | 4.1 | 9.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 95-96 | 49.7 | 5.9 | 9.7 |  |
| money_delta+money_level | close | pin $1-2k | 26-27 | 49.1 | 2.0 | -4.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 40-48 | 45.5 | 3.3 | -1.0 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 47-56 | 45.6 | 2.9 | -1.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 16-17 | 48.5 | 3.1 | -4.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 25-22 | 53.2 | 7.4 | 3.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 74-80 | 48.1 | 4.2 | 8.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 94-92 | 50.5 | 6.5 | 11.6 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 73-79 | 48.0 | 4.6 | 9.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-8 | 50.0 | 7.0 | -2.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-28 | 44.0 | -4.7 | -15.0 |  |
| money_delta+pin_value | close | pin $1-2k | 30-21 | 58.8 | 12.2 | 30.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 11-6 | 64.7 | 24.7 | 126.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 8-4 | 66.7 | 23.2 | 31.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 18-15 | 54.5 | 6.2 | 4.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 19-13 | 59.4 | 11.1 | 13.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-4 | 60.0 | 13.9 | 20.2 |  |
| follow_move+pin_move | close | pin $2k+ | 201-194 | 50.9 | 2.1 | 1.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 96-61 | 61.1 | -2.4 | -6.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 98-132 | 42.6 | 4.8 | 6.5 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 70-91 | 43.5 | 4.9 | 4.8 |  |
| money_level+money_moving | close | pin $2k+ | 193-200 | 49.1 | -3.5 | -10.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 189-202 | 48.3 | -4.1 | -11.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 288-363 | 44.2 | -2.0 | -9.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 46-38 | 54.8 | 6.7 | 9.4 |  |
| follow_move+money_level | close | pin $2k+ | 150-118 | 56.0 | -2.4 | -7.9 |  |
| follow_move+money_moving | close | pin $2k+ | 139-175 | 44.3 | -1.7 | -8.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 133-173 | 43.5 | -2.2 | -8.8 |  |
| money_level+pin_move | close | pin $2k+ | 125-94 | 57.1 | 1.0 | -0.9 |  |
| money_moving+pin_move | close | pin $2k+ | 129-151 | 46.1 | 0.1 | -3.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 127-151 | 45.7 | -0.2 | -3.9 |  |
| money_delta+money_level | close | pin $2k+ | 24-24 | 50.0 | 4.8 | 2.1 |  |
| money_delta+money_moving | close | pin $2k+ | 78-115 | 40.4 | 1.5 | -5.0 |  |
| money_delta+sharp_gap | close | pin $2k+ | 78-114 | 40.6 | 1.7 | -4.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 49-56 | 46.7 | -6.0 | -13.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 48-57 | 45.7 | -6.6 | -13.3 |  |
| money_level+pin_value | close | pin $2k+ | 56-59 | 48.7 | -2.1 | -9.4 |  |
| money_moving+pin_value | close | pin $2k+ | 61-70 | 46.6 | -1.8 | -9.1 |  |
| pin_value+sharp_gap | close | pin $2k+ | 61-73 | 45.5 | -3.1 | -11.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-15 | 37.5 | -1.5 | -21.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 16-14 | 53.3 | 8.8 | 3.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 62-99 | 38.5 | 3.2 | -3.5 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 62-101 | 38.0 | 2.6 | -4.7 |  |
| follow_move+money_delta | close | pin $2k+ | 45-67 | 40.2 | 0.5 | -9.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 57-90 | 38.8 | 2.8 | -4.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 28-48 | 36.8 | 0.7 | -10.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 57-89 | 39.0 | 3.1 | -3.3 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 57-90 | 38.8 | 2.8 | -4.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 17-20 | 45.9 | 2.4 | -8.7 |  |
| consensus_gap+follow_move | close | pin $2k+ | 44-28 | 61.1 | 0.8 | -0.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 46-32 | 59.0 | 4.5 | 8.9 |  |
| follow_move+pin_value | close | pin $2k+ | 42-29 | 59.2 | 8.6 | 24.9 |  |
| pin_move+pin_value | close | pin $2k+ | 65-56 | 53.7 | 3.8 | 0.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 50-71 | 41.3 | 6.3 | 4.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 50-71 | 41.3 | 6.3 | 4.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-9 | 57.1 | 8.2 | 54.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 48-78 | 38.1 | 2.9 | -2.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 47-77 | 37.9 | 2.4 | -2.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 27-49 | 35.5 | -1.0 | -13.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 36-65 | 35.6 | 2.6 | -2.0 |  |
| money_delta+pin_move | close | pin $2k+ | 43-63 | 40.6 | -0.5 | -7.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 31-57 | 35.2 | -0.3 | -11.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 55-71 | 43.7 | 7.0 | 7.1 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 48-62 | 43.6 | 6.7 | 4.7 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 35-58 | 37.6 | 4.5 | 3.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 11-13 | 45.8 | 4.3 | -3.3 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | 0.4 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 24-25 | 49.0 | 2.7 | 2.4 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-5 | 54.5 | 15.2 | 18.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-5 | 61.5 | 13.2 | 16.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 12-13 | 48.0 | 3.6 | -9.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 12-9 | 57.1 | 7.8 | 8.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 13-13 | 50.0 | -1.0 | -5.9 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 13-18 | 41.9 | -7.0 | -20.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 21-18 | 53.8 | 4.1 | 2.0 |  |
| follow_move+money_level | close | pin limit <$1k | 54-57 | 48.6 | -2.1 | -8.1 |  |
| follow_move+money_moving | close | pin limit <$1k | 69-70 | 49.6 | -0.0 | -4.8 |  |
| follow_move+pin_value | close | pin limit <$1k | 37-29 | 56.1 | 5.8 | 6.5 |  |
| money_level+money_moving | close | pin limit <$1k | 61-62 | 49.6 | -0.9 | -5.7 |  |
| money_level+pin_value | close | pin limit <$1k | 53-46 | 53.5 | 2.6 | 1.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 48-39 | 55.2 | 5.2 | 4.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 57-64 | 47.1 | -2.6 | -9.8 |  |
| money_level+pin_move | close | pin limit <$1k | 46-46 | 50.0 | -0.5 | -4.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 112-109 | 50.7 | 1.0 | -3.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 40-36 | 52.6 | 2.4 | 0.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 50-45 | 52.6 | 3.8 | 1.6 |  |
| money_moving+pin_move | close | pin limit <$1k | 50-55 | 47.6 | -2.0 | -8.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 5-3 | 62.5 | 15.6 | 20.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 12-12 | 50.0 | 0.6 | -5.0 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.2 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.9 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 4.2 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 13-19 | 40.6 | -8.3 | -22.7 |  |
| follow_move+money_delta | close | pin limit <$1k | 21-24 | 46.7 | -2.0 | -10.1 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 19-23 | 45.2 | -3.4 | -13.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 40-35 | 53.3 | 4.5 | 2.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 68-69 | 49.6 | -0.0 | -4.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 33-32 | 50.8 | 2.0 | -2.4 |  |
| money_delta+pin_move | close | pin limit <$1k | 14-22 | 38.9 | -9.6 | -25.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 12-16 | 42.9 | -5.4 | -17.2 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 15-9 | 62.5 | 14.3 | 20.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 18-20 | 47.4 | -1.1 | -8.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 33-32 | 50.8 | 2.0 | -2.4 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 26-27 | 49.1 | 0.4 | -5.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 31-24 | 56.4 | 7.7 | 8.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 39-34 | 53.4 | 4.6 | 2.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 26-27 | 49.1 | 0.4 | -5.6 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 21-25 | 45.7 | -3.1 | -11.8 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 19-25 | 43.2 | -5.5 | -16.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 47-54 | 46.5 | -3.0 | -10.9 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 10-13 | 43.5 | -4.7 | -15.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 19-23 | 45.2 | -3.4 | -13.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 26-27 | 49.1 | 0.4 | -5.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 28-21 | 57.1 | 8.5 | 10.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 31-24 | 56.4 | 7.7 | 8.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 40-35 | 53.3 | 4.5 | 2.6 |  |
| money_delta+pin_value | close | pin limit <$1k | 18-6 | 75.0 | 25.8 | 43.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 13-8 | 61.9 | 12.9 | 18.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 9-8 | 52.9 | 3.9 | 1.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 47-41 | 53.4 | 3.5 | 1.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 57-61 | 48.3 | -2.2 | -8.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-7 | 50.0 | 1.1 | -4.3 |  |
| money_delta+money_level | close | pin limit <$1k | 3-13 | 18.8 | -30.3 | -63.7 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-8 | 42.9 | -6.4 | -17.9 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-12 | 40.0 | -9.3 | -23.2 |  |
| rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.7 | 20.8 | 0.61 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.2 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 1.1 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-24 | 40.0 | -10.7 | -21.0 | 0.17 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.3 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-16 | 38.5 | -11.5 | -26.2 | 0.39 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 8.0 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.4 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 644-566 | 53.2 | 3.4 | 1.5 | 0.08 |
| follow_move | early | pin $1-2k | 22-23 | 48.9 | 2.8 | 1.1 | -0.51 |
| follow_move | early | pin limit <$1k | 25-26 | 49.0 | -0.1 | -4.2 | -0.19 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.7 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| money_level | early | <1k bets | 111-80 | 58.1 | -0.3 | -8.4 | -0.34 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.4 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 10.6 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 89-80 | 52.7 | 3.1 | 10.3 | 0.13 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.7 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.0 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 71-55 | 56.3 | 7.3 | 22.3 | 0.35 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 36.2 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-35 | 47.8 | -2.1 | -9.8 | 0.1 |
| pin_value | early | pin $1-2k | 9-15 | 37.5 | -11.5 | -29.8 | 0.32 |
| pin_value | early | pin limit <$1k | 24-21 | 53.3 | 3.1 | 1.0 | -0.01 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -48.9 | -100.0 | -3.0 |
| consensus_gap | early | <1k bets | 334-306 | 52.2 | -0.0 | -4.7 | 0.48 |
| consensus_gap | early | pin $1-2k | 17-12 | 58.6 | 4.7 | 6.9 | 0.17 |
| consensus_gap | early | pin limit <$1k | 11-9 | 55.0 | 4.5 | 4.1 | 0.03 |
| follow_move+money_level | early | <1k bets | 45-23 | 66.2 | 7.3 | -1.9 | 0.03 |
| follow_move+sharp_gap | early | <1k bets | 39-32 | 54.9 | 6.9 | 28.1 | 0.42 |
| money_level+sharp_gap | early | <1k bets | 62-44 | 58.5 | 2.6 | -4.3 | -0.2 |
| follow_move+money_moving | early | <1k bets | 32-26 | 55.2 | 7.0 | 36.8 | 0.49 |
| money_level+money_moving | early | <1k bets | 37-21 | 63.8 | 8.0 | 4.9 | 0.13 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | -0.2 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.7 | 20.8 | 0.61 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.7 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.6 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-17 | 43.3 | 4.9 | 63.4 | 0.54 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.7 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 56-35 | 61.5 | 6.2 | 14.8 | 1.11 |
| money_moving+rlm_quiet | early | <1k bets | 14-16 | 46.7 | 6.2 | 69.5 | 0.77 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 16.9 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 46-35 | 56.8 | 9.6 | 38.4 | 0.5 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 11.9 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 24-21 | 53.3 | -2.0 | 4.1 | -0.09 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.1 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.8 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 22.3 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.6 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 8.0 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 22.3 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 8.0 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.3 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-9 | 60.9 | 12.5 | 14.2 | -0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.4 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.8 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -13.7 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.4 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -35.0 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.4 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.4 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.4 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.4 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -40.6 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 36.4 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 34.9 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 1.1 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -30.2 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -30.2 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 51.1 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -48.9 | -100.0 | -3.0 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -27.6 | -63.3 | 0.4 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 13.2 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -46.5 | 0.23 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -69.8 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.3 | -43.4 | -0.4 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 5-3 | 62.5 | 15.4 | 15.5 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -28.5 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.6 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.8 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.8 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 6.0 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.0 | -31.3 | 0.13 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 18.1 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 15.1 | 27.3 | -1.95 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 1-1 | 50.0 | 0.0 | 7.0 | -1.15 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.8 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.9 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 2-1 | 66.7 | 4.8 | 16.7 | 0.3 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.2 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.4 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.6 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -1.2 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 10.9 | 13.6 | -0.1 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 28.1 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 1.1 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.7 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.9 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.0 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.7 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.1 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.3 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -48.9 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.4 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.1 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 19.6 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.6 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.4 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.5 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 35.4 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -44.1 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 1.1 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.2 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -48.9 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 51.1 | 90.9 | 0.0 |
