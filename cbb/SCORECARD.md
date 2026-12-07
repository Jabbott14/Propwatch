# CBB scorecard

Generated 2026-12-07 09:00 UTC. 1452 graded games (38 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 768 on or after it (forward).**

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
sample ran **46.9% favourites** (n=1451) and **50.1% overs** (n=1452) and **71.0% moneyline favourites** (n=1305).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=768 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 36-49 | 42.4 | 38.8 | 3.6 | +16.48 | 19.4 | 0.62 | 44.7 | DROP: below break-even |
| pin_move | both | 16-26 | 38.1 | 51.0 | -12.9 | -10.41 | -24.8 | 0.37 | 45.2 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 37.1 | 7.4 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 703-635 | 52.5 | 49.6 | 2.9 | +3.79 | 0.3 | 0.07 | 38.3 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 40.1 | 3.2 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 111-79 | 58.4 | 57.8 | 0.6 | -13.99 | -7.4 | -0.34 | 35.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 88-79 | 52.7 | 49.6 | 3.1 | +17.67 | 10.6 | 0.15 | 43.1 | no edge shown yet |
| money_moving | both | 72-55 | 56.7 | 49.1 | 7.6 | +28.94 | 22.8 | 0.34 | 45.7 | no edge shown yet |
| pin_value | both | 33-33 | 50.0 | 49.8 | 0.2 | -3.71 | -5.6 | 0.14 | 39.4 | no edge shown yet |
| consensus_gap | both | 365-332 | 52.4 | 52.2 | 0.2 | -31.13 | -4.5 | 0.47 | 46.8 | no edge shown yet |
| follow_move+money_level | both | 44-23 | 65.7 | 58.4 | 7.3 | -1.34 | -2.0 | 0.02 | 37.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 39-32 | 54.9 | 48.1 | 6.8 | +19.97 | 28.1 | 0.42 | 43.7 | no edge shown yet |
| money_level+sharp_gap | both | 62-44 | 58.5 | 55.4 | 3.1 | -4.47 | -4.2 | -0.18 | 37.7 | no edge shown yet |
| follow_move+money_moving | both | 32-26 | 55.2 | 48.3 | 6.8 | +21.34 | 36.8 | 0.49 | 43.1 | no edge shown yet |
| money_level+money_moving | both | 38-21 | 64.4 | 55.4 | 9.0 | +3.69 | 6.3 | 0.11 | 40.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 37-22 | 62.7 | 62.4 | 0.3 | -2.88 | -4.9 | -0.39 | 32.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 36-49 | 42.4 | 38.8 | 3.6 | +16.48 | 19.4 | 0.62 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 40.1 | 3.2 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 38.1 | 8.1 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 13-17 | 43.3 | 39.0 | 4.4 | +19.01 | 63.4 | 0.54 | 46.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 40.1 | 3.2 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 56-35 | 61.5 | 54.7 | 6.8 | +14.01 | 15.4 | 1.03 | 54.9 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 14-16 | 46.7 | 40.9 | 5.8 | +20.85 | 69.5 | 0.77 | 46.7 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 38.6 | 16.4 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 47-35 | 57.3 | 47.3 | 10.0 | +31.95 | 39.0 | 0.48 | 47.6 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.3 | 12.0 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 23-21 | 52.3 | 55.3 | -3.0 | +0.94 | 2.1 | -0.1 | 38.6 | no edge shown yet |
| money_level+rlm_ratio | both | 4-7 | 36.4 | 44.9 | -8.5 | -3.01 | -27.4 | 1.05 | 72.7 | keep collecting (11/30) |
| follow_move+pin_move | both | 7-13 | 35.0 | 47.8 | -12.8 | -4.92 | -24.6 | 0.5 | 45.0 | keep collecting (20/30) |
| follow_move+money_delta | both | 3-2 | 60.0 | 38.3 | 21.7 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 40.2 | -15.2 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 4-5 | 44.4 | 37.1 | 7.4 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-2 | 60.0 | 38.3 | 21.7 | +3.56 | 71.2 | 2.74 | 100.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-5 | 44.4 | 37.1 | 7.4 | +1.47 | 16.3 | 3.02 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_value | both | 8-7 | 53.3 | 50.0 | 3.3 | +0.32 | 2.1 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 4-3 | 57.1 | 55.5 | 1.6 | +0.36 | 5.2 | -0.3 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 14-7 | 66.7 | 48.3 | 18.4 | +5.27 | 25.1 | 0.07 | 38.1 | keep collecting (21/30) |
| money_level+pin_move | both | 2-4 | 33.3 | 46.5 | -13.2 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 53.0 | 4.1 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-12 | 36.8 | 50.3 | -13.5 | -5.63 | -29.6 | 0.33 | 42.1 | keep collecting (19/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.1 | 18.4 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.0 | -20.7 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 40.2 | 59.8 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 40.7 | -40.7 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 40.4 | 34.6 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.5 | 0.5 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 21-36 | 36.8 | 33.5 | 3.3 | +15.75 | 27.6 | 0.6 | 40.4 | DROP: below break-even |
| rlm_quiet | total | 15-13 | 53.6 | 49.5 | 4.1 | +0.72 | 2.6 | 0.64 | 53.6 | keep collecting (28/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.4 | -23.1 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 48.7 | -23.7 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-11 | 47.6 | 50.0 | -2.4 | -1.82 | -8.7 | 0.29 | 47.6 | keep collecting (21/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.8 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 49.5 | 17.2 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 269-219 | 55.1 | 48.6 | 6.5 | +20.16 | 4.1 | -0.09 | 39.1 | no edge shown yet |
| follow_move | spread | 181-178 | 50.4 | 50.5 | -0.1 | -9.48 | -2.6 | 0.03 | 30.9 | no edge shown yet |
| follow_move | total | 253-238 | 51.5 | 50.0 | 1.5 | -6.89 | -1.4 | 0.25 | 42.8 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 34.2 | 0.6 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 49.5 | 12.1 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 66-42 | 61.1 | 63.5 | -2.4 | -17.85 | -16.5 | -0.42 | 35.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-36 | 55.0 | 50.4 | 4.6 | +3.92 | 4.9 | -0.3 | 35.0 | no edge shown yet |
| sharp_gap | moneyline | 47-47 | 50.0 | 49.2 | 0.8 | +12.43 | 13.2 | -0.12 | 42.6 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 53.9 | -53.9 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 41-30 | 57.7 | 50.0 | 7.7 | +7.24 | 10.2 | 0.42 | 42.3 | no edge shown yet |
| money_moving | moneyline | 36-32 | 52.9 | 48.3 | 4.6 | +19.13 | 28.1 | 0.38 | 50.0 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 53.9 | -53.9 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 36-21 | 63.2 | 49.9 | 13.2 | +11.81 | 20.7 | 0.19 | 38.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.4 | -56.4 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-17 | 46.9 | 48.8 | -1.9 | -4.01 | -12.5 | 0.28 | 37.5 | no edge shown yet |
| pin_value | total | 18-13 | 58.1 | 50.2 | 7.9 | +3.3 | 10.6 | -0.26 | 35.5 | no edge shown yet |
| consensus_gap | moneyline | 173-172 | 50.1 | 54.9 | -4.8 | -41.01 | -11.9 | 0.44 | 47.0 | no edge shown yet |
| consensus_gap | spread | 80-58 | 58.0 | 48.8 | 9.2 | +10.94 | 7.9 | 0.33 | 41.3 | no edge shown yet |
| consensus_gap | total | 112-102 | 52.3 | 50.0 | 2.3 | -1.05 | -0.5 | 0.6 | 50.0 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 65.2 | -0.6 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-36 | 36.8 | 33.5 | 3.3 | +15.75 | 27.6 | 0.6 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 8-15 | 34.8 | 34.2 | 0.6 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-18 | 51.4 | 46.4 | 5.0 | +15.74 | 42.5 | -0.04 | 32.4 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 7-11 | 38.9 | 33.0 | 5.9 | +19.56 | 108.7 | 0.04 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 7-12 | 36.8 | 32.9 | 4.0 | +18.56 | 97.7 | 0.32 | 42.1 | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 8-15 | 34.8 | 34.2 | 0.6 | +16.78 | 73.0 | -0.07 | 39.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 33-18 | 64.7 | 58.6 | 6.1 | +10.29 | 20.2 | 0.76 | 45.1 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | moneyline | 10-6 | 62.5 | 54.8 | 7.7 | +7.95 | 49.7 | 1.19 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 18-14 | 56.2 | 57.2 | -0.9 | +3.48 | 10.9 | -0.16 | 40.6 | no edge shown yet |
| money_level+money_moving | moneyline | 19-11 | 63.3 | 60.2 | 3.1 | -3.54 | -11.8 | 0.26 | 43.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 34-25 | 57.6 | 59.4 | -1.8 | -10.85 | -18.4 | -0.46 | 35.6 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 22-22 | 50.0 | 44.8 | 5.2 | +22.22 | 50.5 | 0.57 | 54.5 | no edge shown yet |
| follow_move+money_level | moneyline | 26-11 | 70.3 | 65.0 | 5.3 | -5.74 | -15.5 | -0.34 | 27.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 18-15 | 54.5 | 47.1 | 7.4 | +19.57 | 59.3 | 0.31 | 39.4 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-12 | 40.0 | 36.6 | 3.4 | +19.35 | 96.7 | 0.95 | 50.0 | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 7-7 | 50.0 | 33.6 | 16.4 | +22.63 | 161.6 | 1.4 | 57.1 | keep collecting (14/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 38.5 | -18.5 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.8 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.8 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.8 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 40.4 | 34.6 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 40.4 | -15.4 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 30.8 | -30.8 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 69.2 | -69.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 1-1 | 50.0 | 69.2 | -19.2 | -0.33 | -16.6 | 0.45 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 1-0 | 100.0 | 30.8 | 69.2 | +9.2 | 920.0 | 1.8 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 30.8 | -30.8 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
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
| consensus_gap+pin_value | spread | 7-2 | 77.8 | 47.8 | 29.9 | +3.91 | 43.4 | 0.22 | 33.3 | keep collecting (9/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.2 | -29.2 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.2 | -9.2 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.1 | 53.9 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 53.9 | -53.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.2 | 10.5 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 20-13 | 60.6 | 49.9 | 10.7 | +5.23 | 15.8 | 0.79 | 54.5 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.3 | 10.6 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 14-10 | 58.3 | 49.8 | 8.6 | +2.77 | 11.6 | 0.54 | 45.8 | keep collecting (24/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.3 | 17.5 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 15-13 | 53.6 | 49.5 | 4.1 | +0.72 | 2.6 | 0.64 | 53.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 49.5 | 12.1 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.5 | 13.0 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 49.5 | 5.1 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 49.5 | 12.1 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 6-4 | 60.0 | 49.5 | 10.5 | +1.5 | 15.0 | 0.4 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.5 | 30.5 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 49.9 | -4.4 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 49.8 | 10.2 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.4 | 4.1 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-7 | 41.7 | 50.2 | -8.5 | -2.53 | -21.1 | 0.08 | 33.3 | keep collecting (12/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.5 | 17.2 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.5 | 17.2 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.5 | 10.5 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-4 | 63.6 | 50.2 | 13.4 | +2.37 | 21.5 | -0.45 | 36.4 | keep collecting (11/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 50.5 | -25.5 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.3 | 16.3 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-6 | 50.0 | 50.2 | -0.2 | -0.46 | -3.8 | 0.08 | 41.7 | keep collecting (12/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 5-2 | 71.4 | 49.8 | 21.7 | +2.55 | 36.4 | 0.57 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 5-0 | 100.0 | 49.7 | 50.3 | +4.55 | 91.0 | 0.4 | 60.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.3 | -0.3 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-2 | 0.0 | 50.5 | -50.5 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 320-444 | 41.9 | 42.2 | -0.3 | -40.92 | -5.4 |  |  | DROP: below break-even |
| pin_move | both | 606-597 | 50.4 | 49.4 | 1.0 | -1.76 | -0.1 |  |  | no edge shown yet |
| money_delta | both | 323-386 | 45.6 | 43.6 | 1.9 | -4.24 | -0.6 |  |  | DROP: below break-even |
| pin_rlm | both | 157-202 | 43.7 | 41.3 | 2.4 | +1.89 | 0.5 |  |  | DROP: below break-even |
| follow_move | both | 927-941 | 49.6 | 49.5 | 0.1 | -88.86 | -4.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 230-298 | 43.6 | 42.0 | 1.6 | -9.19 | -1.7 |  |  | DROP: below break-even |
| money_level | both | 1180-949 | 55.4 | 55.0 | 0.4 | -129.57 | -6.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 948-1081 | 46.7 | 47.8 | -1.1 | -155.0 | -7.6 |  |  | DROP: below break-even |
| money_moving | both | 961-1072 | 47.3 | 48.0 | -0.7 | -138.95 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 417-385 | 52.0 | 49.4 | 2.6 | +17.1 | 2.1 |  |  | no edge shown yet |
| consensus_gap | both | 358-285 | 55.7 | 54.1 | 1.6 | -9.67 | -1.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 445-450 | 49.7 | 49.3 | 0.4 | -10.6 | -1.2 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 241-313 | 43.5 | 42.2 | 1.3 | -7.54 | -1.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 241-312 | 43.6 | 42.2 | 1.4 | -6.54 | -1.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 935-1057 | 46.9 | 47.8 | -0.9 | -139.27 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 247-141 | 63.7 | 60.2 | 3.4 | -2.02 | -0.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 320-444 | 41.9 | 42.2 | -0.3 | -40.92 | -5.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 165-196 | 45.7 | 43.3 | 2.4 | +14.63 | 4.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 115-81 | 58.7 | 54.8 | 3.9 | +0.03 | 0.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 462-367 | 55.7 | 55.5 | 0.2 | -45.87 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 605-560 | 51.9 | 52.4 | -0.4 | -84.26 | -7.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 594-561 | 51.4 | 52.3 | -0.8 | -91.22 | -7.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 140-141 | 49.8 | 51.2 | -1.4 | -13.46 | -4.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 92-69 | 57.1 | 52.6 | 4.6 | +12.96 | 8.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 107-99 | 51.9 | 48.7 | 3.3 | +13.23 | 6.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 140-145 | 49.1 | 50.9 | -1.8 | -16.33 | -5.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 485-541 | 47.3 | 47.7 | -0.4 | -51.79 | -5.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 149-119 | 55.6 | 50.2 | 5.4 | +23.67 | 8.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 480-543 | 46.9 | 47.6 | -0.6 | -54.6 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_move | both | 286-259 | 52.5 | 53.4 | -1.0 | -29.92 | -5.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 202-193 | 51.1 | 50.3 | 0.8 | -17.28 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 316-343 | 48.0 | 47.7 | 0.2 | -11.56 | -1.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 191-184 | 50.9 | 48.9 | 2.0 | +2.48 | 0.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 184-175 | 51.3 | 50.1 | 1.1 | -11.54 | -3.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 311-349 | 47.1 | 47.5 | -0.4 | -19.99 | -3.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 189-188 | 50.1 | 49.0 | 1.1 | -3.34 | -0.9 |  |  | no edge shown yet |
| follow_move+money_delta | both | 165-218 | 43.1 | 43.5 | -0.5 | -27.9 | -7.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 108-133 | 44.8 | 44.4 | 0.4 | -8.5 | -3.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 98-152 | 39.2 | 41.0 | -1.8 | -24.7 | -9.9 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 230-298 | 43.6 | 42.0 | 1.6 | -9.19 | -1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 182-252 | 41.9 | 41.4 | 0.5 | -9.29 | -2.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 227-291 | 43.8 | 42.0 | 1.8 | -5.77 | -1.1 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 147-218 | 40.3 | 40.3 | -0.0 | -8.3 | -2.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 181-254 | 41.6 | 41.4 | 0.2 | -12.11 | -2.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 230-298 | 43.6 | 42.0 | 1.6 | -9.19 | -1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 72-74 | 49.3 | 46.9 | 2.5 | -3.46 | -2.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-34 | 38.2 | 41.5 | -3.3 | -13.13 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 22-21 | 51.2 | 41.2 | 9.9 | +1.09 | 2.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 112-157 | 41.6 | 41.2 | 0.5 | -16.38 | -6.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-21 | 44.7 | 41.9 | 2.8 | -3.18 | -8.4 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 37-36 | 50.7 | 46.6 | 4.1 | -1.04 | -1.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 156-195 | 44.4 | 41.4 | 3.0 | +7.93 | 2.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 157-202 | 43.7 | 41.3 | 2.4 | +1.89 | 0.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 62-64 | 49.2 | 46.2 | 3.0 | -5.24 | -4.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 33-32 | 50.8 | 41.0 | 9.8 | +18.0 | 27.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 133-156 | 46.0 | 41.8 | 4.3 | +19.35 | 6.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 80-113 | 41.5 | 40.7 | 0.7 | -11.33 | -5.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 150-163 | 47.9 | 42.8 | 5.2 | +27.44 | 8.8 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 134-144 | 48.2 | 43.1 | 5.1 | +25.15 | 9.0 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 86-119 | 42.0 | 39.9 | 2.0 | +11.47 | 5.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 133-156 | 46.0 | 41.8 | 4.3 | +19.35 | 6.7 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 71-48 | 59.7 | 47.2 | 12.4 | +30.18 | 25.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 47-43 | 52.2 | 49.2 | 3.0 | +9.78 | 10.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 36-26 | 58.1 | 48.8 | 9.2 | +6.82 | 11.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 37-33 | 52.9 | 47.5 | 5.4 | +0.72 | 1.0 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 100-222 | 31.1 | 31.3 | -0.3 | -22.69 | -7.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 65-60 | 52.0 | 51.7 | 0.3 | +0.46 | 0.4 |  |  | no edge shown yet |
| rlm_quiet | total | 155-162 | 48.9 | 49.5 | -0.6 | -18.69 | -5.9 |  |  | no edge shown yet |
| pin_move | moneyline | 160-162 | 49.7 | 46.9 | 2.8 | +26.46 | 8.2 |  |  | no edge shown yet |
| pin_move | spread | 223-208 | 51.7 | 50.7 | 1.1 | -4.6 | -1.1 |  |  | no edge shown yet |
| pin_move | total | 223-227 | 49.6 | 49.9 | -0.4 | -23.62 | -5.2 |  |  | no edge shown yet |
| money_delta | moneyline | 83-173 | 32.4 | 32.5 | -0.1 | -10.74 | -4.2 |  |  | DROP: below break-even |
| money_delta | spread | 88-92 | 48.9 | 50.4 | -1.5 | -12.03 | -6.7 |  |  | no edge shown yet |
| money_delta | total | 152-121 | 55.7 | 49.6 | 6.1 | +18.52 | 6.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 50-119 | 29.6 | 32.0 | -2.4 | -13.16 | -7.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 27-18 | 60.0 | 50.1 | 9.9 | +6.46 | 14.3 |  |  | no edge shown yet |
| pin_rlm | total | 80-65 | 55.2 | 49.5 | 5.6 | +8.59 | 5.9 |  |  | no edge shown yet |
| follow_move | moneyline | 321-344 | 48.3 | 48.2 | 0.1 | -47.11 | -7.1 |  |  | DROP: below break-even |
| follow_move | spread | 270-263 | 50.7 | 50.6 | 0.0 | -14.7 | -2.8 |  |  | no edge shown yet |
| follow_move | total | 336-334 | 50.1 | 49.9 | 0.3 | -27.05 | -4.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 67-159 | 29.6 | 31.7 | -2.0 | -19.66 | -8.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | no edge shown yet |
| rlm_ratio | total | 129-109 | 54.2 | 49.6 | 4.6 | +9.5 | 4.0 |  |  | no edge shown yet |
| money_level | moneyline | 479-239 | 66.7 | 65.3 | 1.5 | -49.95 | -7.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 329-318 | 50.9 | 49.2 | 1.6 | -22.01 | -3.4 |  |  | no edge shown yet |
| money_level | total | 372-392 | 48.7 | 50.4 | -1.7 | -57.6 | -7.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 268-395 | 40.4 | 43.9 | -3.5 | -84.92 | -12.8 |  |  | DROP: below break-even |
| sharp_gap | spread | 314-327 | 49.0 | 49.4 | -0.5 | -44.26 | -6.9 |  |  | DROP: below break-even |
| sharp_gap | total | 366-359 | 50.5 | 49.9 | 0.6 | -25.82 | -3.6 |  |  | no edge shown yet |
| money_moving | moneyline | 276-384 | 41.8 | 44.4 | -2.6 | -71.31 | -10.8 |  |  | DROP: below break-even |
| money_moving | spread | 314-327 | 49.0 | 49.4 | -0.5 | -44.26 | -6.9 |  |  | DROP: below break-even |
| money_moving | total | 371-361 | 50.7 | 49.9 | 0.7 | -23.39 | -3.2 |  |  | no edge shown yet |
| pin_value | moneyline | 19-39 | 32.8 | 40.1 | -7.3 | +11.09 | 19.1 |  |  | DROP: below break-even |
| pin_value | spread | 187-160 | 53.9 | 50.1 | 3.7 | +2.33 | 0.7 |  |  | no edge shown yet |
| pin_value | total | 211-186 | 53.1 | 50.1 | 3.0 | +3.67 | 0.9 |  |  | no edge shown yet |
| consensus_gap | moneyline | 198-153 | 56.4 | 57.6 | -1.2 | -18.16 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 69-59 | 53.9 | 49.6 | 4.3 | +0.39 | 0.3 |  |  | no edge shown yet |
| consensus_gap | total | 91-73 | 55.5 | 50.1 | 5.3 | +8.1 | 4.9 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 160-72 | 69.0 | 67.2 | 1.8 | -8.9 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 128-132 | 49.2 | 46.8 | 2.5 | +17.02 | 6.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 100-222 | 31.1 | 31.3 | -0.3 | -22.69 | -7.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 54-81 | 40.0 | 31.4 | 8.6 | +26.91 | 19.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 62-48 | 56.4 | 58.4 | -2.0 | -13.77 | -12.5 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 192-105 | 64.6 | 64.9 | -0.3 | -29.02 | -9.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 260-377 | 40.8 | 43.9 | -3.1 | -70.57 | -11.1 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 141-207 | 40.5 | 43.2 | -2.7 | -31.7 | -9.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 135-208 | 39.4 | 42.7 | -3.3 | -34.45 | -10.0 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 175-124 | 58.5 | 60.3 | -1.8 | -34.94 | -11.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 168-127 | 56.9 | 59.9 | -3.0 | -40.42 | -13.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 67-159 | 29.6 | 31.7 | -2.0 | -19.66 | -8.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 57-137 | 29.4 | 31.0 | -1.7 | -9.34 | -4.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 66-155 | 29.9 | 31.7 | -1.8 | -17.38 | -7.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 51-131 | 28.0 | 30.8 | -2.8 | -9.72 | -5.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 57-137 | 29.4 | 31.0 | -1.7 | -9.2 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 67-159 | 29.6 | 31.7 | -2.0 | -19.66 | -8.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 64-76 | 45.7 | 52.7 | -7.0 | -15.41 | -11.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 5-22 | 18.5 | 32.3 | -13.7 | -15.52 | -57.5 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 5-15 | 25.0 | 30.8 | -5.8 | -8.04 | -40.2 |  |  | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 64-79 | 44.8 | 52.0 | -7.3 | -17.28 | -12.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 33.0 | 0.4 | -3.94 | -21.9 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 9-13 | 40.9 | 39.6 | 1.4 | -3.66 | -16.6 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | moneyline | 50-114 | 30.5 | 32.0 | -1.5 | -8.16 | -5.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 50-119 | 29.6 | 32.0 | -2.4 | -13.16 | -7.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 10-16 | 38.5 | 39.7 | -1.2 | +11.17 | 43.0 |  |  | keep collecting (26/30) |
| money_level+rlm_ratio | moneyline | 12-22 | 35.3 | 36.5 | -1.2 | -8.77 | -25.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 41-23 | 64.1 | 56.0 | 8.1 | +14.08 | 22.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 78-52 | 60.0 | 63.9 | -3.9 | -10.45 | -8.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 12-23 | 34.3 | 33.0 | 1.3 | +8.27 | 23.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 47-103 | 31.3 | 33.4 | -2.1 | -21.23 | -14.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 43-86 | 33.3 | 32.0 | 1.3 | +6.65 | 5.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 75-162 | 31.6 | 32.1 | -0.5 | -8.14 | -3.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 28-52 | 35.0 | 33.2 | 1.8 | -0.53 | -0.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 28-73 | 27.7 | 32.4 | -4.6 | -19.08 | -18.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 35-85 | 29.2 | 31.2 | -2.0 | -15.94 | -13.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 37-95 | 28.0 | 32.3 | -4.3 | -23.32 | -17.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 75-162 | 31.6 | 32.1 | -0.5 | -8.14 | -3.4 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 69-99 | 41.1 | 41.1 | -0.0 | +8.53 | 5.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 43-80 | 35.0 | 32.1 | 2.9 | +12.39 | 10.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 37-67 | 35.6 | 32.3 | 3.3 | +13.27 | 12.8 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 66-103 | 39.1 | 40.4 | -1.3 | +3.89 | 2.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 33-73 | 31.1 | 30.8 | 0.3 | +8.77 | 8.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 43-86 | 33.3 | 32.0 | 1.3 | +6.65 | 5.2 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-5 | 44.4 | 47.9 | -3.4 | +8.32 | 92.4 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 2-3 | 40.0 | 30.8 | 9.2 | +8.98 | 179.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | moneyline | 17-19 | 47.2 | 38.3 | 8.9 | +1.7 | 4.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 6-10 | 37.5 | 59.6 | -22.1 | -6.36 | -39.8 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 6-13 | 31.6 | 45.0 | -13.4 | -7.39 | -38.9 |  |  | keep collecting (19/30) |
| money_delta+pin_value | moneyline | 5-12 | 29.4 | 30.8 | -1.4 | +6.98 | 41.1 |  |  | keep collecting (17/30) |
| money_moving+pin_value | moneyline | 8-20 | 28.6 | 37.7 | -9.1 | +4.63 | 16.5 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | moneyline | 8-22 | 26.7 | 39.8 | -13.1 | +2.63 | 8.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 30.8 | -19.7 | -6.62 | -73.6 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 1-2 | 33.3 | 30.8 | 2.5 | -0.62 | -20.7 |  |  | keep collecting (3/30) |
| follow_move+pin_move | spread | 147-142 | 50.9 | 50.8 | 0.1 | -6.94 | -2.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 314-327 | 49.0 | 49.4 | -0.5 | -44.26 | -6.9 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 65-60 | 52.0 | 51.7 | 0.3 | +0.46 | 0.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 243-244 | 49.9 | 49.1 | 0.8 | -25.61 | -5.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 243-244 | 49.9 | 49.1 | 0.8 | -25.61 | -5.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 35-38 | 47.9 | 52.1 | -4.1 | -5.42 | -7.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 49-43 | 53.3 | 49.8 | 3.4 | -0.72 | -0.8 |  |  | no edge shown yet |
| follow_move+money_level | spread | 119-106 | 52.9 | 50.2 | 2.7 | +2.79 | 1.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 127-124 | 50.6 | 50.3 | 0.3 | -8.19 | -3.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 127-124 | 50.6 | 50.3 | 0.3 | -8.19 | -3.3 |  |  | no edge shown yet |
| money_level+pin_move | spread | 106-91 | 53.8 | 50.1 | 3.7 | +4.58 | 2.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 112-107 | 51.1 | 50.1 | 1.0 | -6.17 | -2.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 112-107 | 51.1 | 50.1 | 1.0 | -6.17 | -2.8 |  |  | no edge shown yet |
| money_delta+money_level | spread | 28-24 | 53.8 | 49.5 | 4.3 | +1.21 | 2.3 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 55-59 | 48.2 | 50.1 | -1.8 | -9.28 | -8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 55-59 | 48.2 | 50.1 | -1.8 | -9.28 | -8.1 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 31-29 | 51.7 | 49.0 | 2.7 | -2.43 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 28-30 | 48.3 | 49.3 | -1.1 | -5.93 | -10.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 28-30 | 48.3 | 49.3 | -1.1 | -5.93 | -10.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 84-75 | 52.8 | 49.2 | 3.6 | -2.59 | -1.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 81-82 | 49.7 | 49.5 | 0.1 | -11.98 | -7.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 81-82 | 49.7 | 49.5 | 0.1 | -11.98 | -7.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 38-41 | 48.1 | 51.0 | -2.9 | -6.15 | -7.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 12-12 | 50.0 | 50.7 | -0.7 | -1.01 | -4.2 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 34-30 | 53.1 | 50.2 | 2.9 | +0.98 | 1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 57-37 | 60.6 | 50.8 | 9.8 | +13.07 | 13.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 83-70 | 54.2 | 50.9 | 3.3 | +2.33 | 1.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 22-22 | 50.0 | 50.5 | -0.5 | -2.93 | -6.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-9 | 65.4 | 50.6 | 14.8 | +5.76 | 22.1 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 4-2 | 66.7 | 53.9 | 12.8 | +1.51 | 25.2 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | spread | 11-9 | 55.0 | 52.7 | 2.3 | +0.75 | 3.8 |  |  | keep collecting (20/30) |
| money_delta+rlm_quiet | spread | 15-22 | 40.5 | 51.4 | -10.8 | -8.03 | -21.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.75 | -8.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.3 | 2.0 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 20-22 | 47.6 | 51.3 | -3.7 | -3.75 | -8.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.13 | 9.4 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 30-31 | 49.2 | 50.7 | -1.5 | -3.91 | -6.4 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 29-16 | 64.4 | 50.4 | 14.0 | +9.67 | 21.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_rlm | spread | 27-18 | 60.0 | 50.1 | 9.9 | +6.46 | 14.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 27-18 | 60.0 | 50.1 | 9.9 | +6.46 | 14.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 12-6 | 66.7 | 50.9 | 15.8 | +4.58 | 25.5 |  |  | keep collecting (18/30) |
| pin_rlm+sharp_gap | spread | 27-18 | 60.0 | 50.1 | 9.9 | +6.46 | 14.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 52.3 | 27.7 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 21-18 | 53.8 | 49.9 | 3.9 | +1.19 | 3.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 24-16 | 60.0 | 49.8 | 10.2 | +5.82 | 14.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 8-3 | 72.7 | 50.4 | 22.4 | +4.03 | 36.7 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | spread | 19-12 | 61.3 | 49.9 | 11.4 | +5.37 | 17.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 13-9 | 59.1 | 51.1 | 8.0 | +2.88 | 13.1 |  |  | keep collecting (22/30) |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 50.4 | 16.2 | +2.48 | 27.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 19-12 | 61.3 | 49.9 | 11.4 | +5.37 | 17.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 14-10 | 58.3 | 49.7 | 8.7 | +2.72 | 11.3 |  |  | keep collecting (24/30) |
| consensus_gap+pin_rlm | spread | 5-4 | 55.6 | 50.4 | 5.1 | +0.34 | 3.7 |  |  | keep collecting (9/30) |
| money_delta+money_moving | total | 111-92 | 54.7 | 49.6 | 5.1 | +9.88 | 4.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 111-91 | 55.0 | 49.6 | 5.4 | +10.88 | 5.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 361-353 | 50.6 | 49.9 | 0.6 | -24.44 | -3.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 155-162 | 48.9 | 49.5 | -0.6 | -18.69 | -5.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 36-24 | 60.0 | 50.1 | 9.9 | +8.04 | 13.4 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 56-40 | 58.3 | 50.5 | 7.9 | +9.31 | 9.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 48-35 | 57.8 | 50.1 | 7.7 | +7.87 | 9.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 29-24 | 54.7 | 50.1 | 4.6 | +1.81 | 3.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 48-40 | 54.5 | 50.1 | 4.4 | +2.78 | 3.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 48-36 | 57.1 | 50.1 | 7.1 | +6.87 | 8.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 151-156 | 49.2 | 50.3 | -1.1 | -19.64 | -6.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 217-210 | 50.8 | 49.9 | 0.9 | -11.9 | -2.8 |  |  | no edge shown yet |
| follow_move+pin_move | total | 170-176 | 49.1 | 49.9 | -0.8 | -20.68 | -6.0 |  |  | no edge shown yet |
| follow_move+pin_value | total | 88-77 | 53.3 | 50.0 | 3.3 | +2.29 | 1.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 218-211 | 50.8 | 49.9 | 0.9 | -11.95 | -2.8 |  |  | no edge shown yet |
| money_level+money_moving | total | 187-192 | 49.3 | 50.3 | -0.9 | -23.7 | -6.3 |  |  | no edge shown yet |
| money_level+pin_move | total | 102-116 | 46.8 | 50.3 | -3.5 | -24.06 | -11.0 |  |  | DROP: below break-even |
| money_level+pin_value | total | 112-108 | 50.9 | 50.4 | 0.5 | -8.33 | -3.8 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 183-190 | 49.1 | 50.3 | -1.2 | -25.19 | -6.8 |  |  | no edge shown yet |
| money_moving+pin_move | total | 135-137 | 49.6 | 49.9 | -0.2 | -13.92 | -5.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 102-82 | 55.4 | 50.1 | 5.4 | +9.83 | 5.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 95-92 | 50.8 | 50.0 | 0.8 | -6.48 | -3.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 133-139 | 48.9 | 49.9 | -1.0 | -17.7 | -6.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 100-84 | 54.3 | 50.0 | 4.3 | +6.01 | 3.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 80-74 | 51.9 | 49.6 | 2.4 | -0.51 | -0.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 50-50 | 50.0 | 49.5 | 0.5 | -4.07 | -4.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 48-45 | 51.6 | 49.5 | 2.1 | -0.74 | -0.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 76-77 | 49.7 | 49.5 | 0.1 | -6.86 | -4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 129-109 | 54.2 | 49.6 | 4.6 | +9.5 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 63-50 | 55.8 | 49.5 | 6.2 | +7.95 | 7.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 105-93 | 53.0 | 49.5 | 3.5 | +3.8 | 1.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 127-106 | 54.5 | 49.6 | 4.9 | +10.64 | 4.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 88-80 | 52.4 | 49.5 | 2.9 | +1.18 | 0.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 104-95 | 52.3 | 49.5 | 2.7 | +0.85 | 0.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 129-109 | 54.2 | 49.6 | 4.6 | +9.5 | 4.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 14-4 | 77.8 | 49.7 | 28.1 | +8.6 | 47.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.5 | 5.0 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 13-5 | 72.2 | 49.7 | 22.6 | +6.69 | 37.2 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 37-20 | 64.9 | 49.6 | 15.3 | +13.53 | 23.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 34-31 | 52.3 | 49.5 | 2.8 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 27-21 | 56.2 | 49.6 | 6.6 | +3.41 | 7.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 71-58 | 55.0 | 49.5 | 5.5 | +7.33 | 5.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 27-31 | 46.6 | 49.7 | -3.2 | -6.37 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 39-31 | 55.7 | 49.5 | 6.2 | +4.87 | 7.0 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 14-13 | 51.9 | 49.6 | 2.3 | -0.1 | -0.4 |  |  | keep collecting (27/30) |
| money_level+rlm_ratio | total | 29-24 | 54.7 | 49.8 | 5.0 | +2.33 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 79-63 | 55.6 | 49.5 | 6.1 | +9.64 | 6.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 80-65 | 55.2 | 49.5 | 5.6 | +8.59 | 5.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 73-61 | 54.5 | 49.6 | 4.9 | +6.07 | 4.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 71-58 | 55.0 | 49.5 | 5.5 | +7.33 | 5.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 80-65 | 55.2 | 49.5 | 5.6 | +8.59 | 5.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 47-43 | 52.2 | 49.5 | 2.7 | +0.22 | 0.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.6 | 5.0 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 24-19 | 55.8 | 49.5 | 6.3 | +2.76 | 6.4 |  |  | no edge shown yet |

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
| rlm_quiet | both | 66-85 | 43.7 | 37.5 | 6.2 | +27.07 | 17.9 | 0.43 | 44.4 | DROP: below break-even |
| pin_move | both | 21-35 | 37.5 | 50.5 | -13.0 | -15.51 | -27.7 | 0.33 | 46.4 | DROP: below break-even |
| money_delta | both | 14-12 | 53.8 | 40.2 | 13.6 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1177-1037 | 53.2 | 50.6 | 2.6 | -40.69 | -1.8 | 0.11 | 39.7 | no edge shown yet |
| rlm_ratio | both | 45-38 | 54.2 | 39.5 | 14.8 | +38.63 | 46.5 | 0.44 | 53.0 | no edge shown yet |
| money_level | both | 280-188 | 59.8 | 58.3 | 1.6 | -25.32 | -5.4 | -0.21 | 37.6 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 231-199 | 53.7 | 48.9 | 4.8 | +36.76 | 8.5 | 0.23 | 43.3 | no edge shown yet |
| money_moving | both | 174-135 | 56.3 | 50.3 | 6.0 | +30.13 | 9.8 | 0.16 | 43.4 | no edge shown yet |
| pin_value | both | 83-82 | 50.3 | 49.0 | 1.3 | -8.32 | -5.0 | 0.11 | 38.2 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.8 | -31.8 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 584-622 | 48.4 | 50.3 | -1.9 | -92.59 | -7.7 | 0.43 | 46.0 | DROP: below break-even |
| consensus_gap+money_level | both | 69-50 | 58.0 | 62.8 | -4.8 | -12.59 | -10.6 | -0.03 | 40.3 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-35 | 49.3 | 47.2 | 2.1 | -5.43 | -7.9 | 0.29 | 44.9 | no edge shown yet |
| follow_move+rlm_quiet | both | 66-85 | 43.7 | 37.5 | 6.2 | +27.07 | 17.9 | 0.43 | 44.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 45-38 | 54.2 | 39.5 | 14.8 | +38.63 | 46.5 | 0.44 | 53.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 114-69 | 62.3 | 49.2 | 13.1 | +45.28 | 24.7 | 0.39 | 46.4 | !! CHECK: follow_move+sharp_gap early both all sits +13.1 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 102-60 | 63.0 | 56.8 | 6.2 | +3.82 | 2.4 | -0.07 | 44.4 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.4 | 5.1 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.8 | 12.9 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 28-24 | 53.8 | 37.0 | 16.8 | +35.35 | 68.0 | 0.08 | 48.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 31-30 | 50.8 | 37.5 | 13.3 | +32.08 | 52.6 | 0.22 | 47.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 45-38 | 54.2 | 39.5 | 14.8 | +38.63 | 46.5 | 0.44 | 53.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 159-104 | 60.5 | 55.4 | 5.1 | -0.31 | -0.1 | 0.01 | 41.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 107-82 | 56.6 | 48.1 | 8.6 | +37.95 | 20.1 | 0.32 | 46.0 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.3 | 1.2 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.9 | 12.1 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.1 | 13.3 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 88-76 | 53.7 | 53.3 | 0.4 | -1.01 | -0.6 | 0.89 | 54.9 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.5 | 8.1 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.1 | 3.7 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 44.0 | -15.4 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 49-66 | 42.6 | 49.6 | -7.0 | -9.35 | -8.1 | 0.51 | 45.2 | DROP: below break-even |
| follow_move+money_level | both | 135-67 | 66.8 | 59.1 | 7.7 | -0.1 | -0.0 | 0.01 | 41.6 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 43.1 | 8.6 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 85-54 | 61.2 | 50.9 | 10.3 | +32.14 | 23.1 | 0.38 | 48.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.3 | 50.7 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 40.0 | 21.5 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.5 | 22.6 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 25-26 | 49.0 | 39.1 | 9.9 | +25.71 | 50.4 | 0.57 | 45.1 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-16 | 59.0 | 39.8 | 19.2 | +31.93 | 81.9 | 0.88 | 56.4 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.4 | 20.6 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.1 | -16.8 | -8.72 | -36.3 | 0.3 | 37.5 | keep collecting (24/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 48.8 | -5.9 | -4.02 | -14.4 | 0.48 | 50.0 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 4-8 | 33.3 | 51.3 | -17.9 | -4.64 | -38.7 | -0.07 | 41.7 | keep collecting (12/30) |
| money_level+pin_move | both | 4-6 | 40.0 | 49.8 | -9.8 | -3.02 | -30.2 | 0.14 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 37.4 | -17.4 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 | -4.55 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 37.4 | -17.4 | -3.07 | -61.5 | -1.42 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.5 | -51.5 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 44.0 | -15.5 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.8 | 25.7 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.9 | 0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.4 | -39.4 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-60 | 38.1 | 30.7 | 7.4 | +25.65 | 26.4 | 0.33 | 42.3 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 26-23 | 53.1 | 49.9 | 3.2 | +0.77 | 1.6 | 0.73 | 53.1 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.0 | -17.3 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.1 | -25.6 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-13 | 48.0 | 50.0 | -2.0 | -1.96 | -7.9 | 0.28 | 48.0 | keep collecting (25/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.0 | 4.4 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 49.9 | 25.1 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 464-345 | 57.4 | 51.5 | 5.8 | -3.93 | -0.5 | 0.02 | 41.9 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 309-318 | 49.3 | 50.1 | -0.8 | -31.69 | -5.1 | 0.02 | 32.4 | DROP: below break-even |
| follow_move | total | 404-374 | 51.9 | 50.0 | 1.9 | -5.07 | -0.7 | 0.28 | 43.4 | no edge shown yet |
| rlm_ratio | moneyline | 21-25 | 45.7 | 30.8 | 14.9 | +29.49 | 64.1 | 0.19 | 50.0 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.0 | -2.0 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 21-10 | 67.7 | 49.9 | 17.9 | +9.3 | 30.0 | 0.84 | 64.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 162-81 | 66.7 | 66.0 | 0.7 | -25.36 | -10.4 | -0.32 | 40.3 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 49.0 | 1.0 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 100-89 | 52.9 | 50.1 | 2.8 | +1.79 | 0.9 | -0.29 | 31.7 | no edge shown yet |
| sharp_gap | moneyline | 108-108 | 50.0 | 47.9 | 2.1 | +16.02 | 7.4 | 0.13 | 46.8 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.7 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 103-75 | 57.9 | 50.0 | 7.9 | +18.73 | 10.5 | 0.25 | 39.3 | no edge shown yet |
| money_moving | moneyline | 80-73 | 52.3 | 50.7 | 1.6 | +6.73 | 4.4 | 0.09 | 48.4 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.1 | 22.9 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 76-55 | 58.0 | 50.0 | 8.0 | +14.22 | 10.9 | 0.18 | 36.6 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.4 | -22.3 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-37 | 51.9 | 49.2 | 2.8 | -2.03 | -2.6 | 0.26 | 37.7 | no edge shown yet |
| pin_value | total | 41-36 | 53.2 | 50.0 | 3.2 | +1.01 | 1.3 | -0.12 | 35.1 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.1 | -19.7 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 262-336 | 43.8 | 51.1 | -7.3 | -91.61 | -15.3 | 0.31 | 45.0 | DROP: below break-even |
| consensus_gap | spread | 144-119 | 54.8 | 49.0 | 5.8 | +5.85 | 2.2 | 0.34 | 40.7 | no edge shown yet |
| consensus_gap | total | 178-167 | 51.6 | 50.0 | 1.6 | -6.83 | -2.0 | 0.72 | 51.9 | no edge shown yet |
| money_level+sharp_gap | moneyline | 80-44 | 64.5 | 61.5 | 3.0 | -11.95 | -9.6 | -0.2 | 45.2 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 44-40 | 52.4 | 57.0 | -4.6 | -4.4 | -5.2 | 0.54 | 48.8 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 33.6 | -11.4 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 4-6 | 40.0 | 33.2 | 6.8 | +7.0 | 70.0 | 1.04 | 80.0 | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 43.0 | -9.7 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 37-60 | 38.1 | 30.7 | 7.4 | +25.65 | 26.4 | 0.33 | 42.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 49-24 | 67.1 | 65.3 | 1.9 | -8.45 | -11.6 | -0.29 | 47.9 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 33-50 | 39.8 | 49.7 | -10.0 | -7.55 | -9.1 | 0.5 | 47.0 | DROP: below break-even |
| follow_move+money_level | moneyline | 84-27 | 75.7 | 66.9 | 8.8 | -6.48 | -5.8 | -0.29 | 39.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 46-27 | 63.0 | 52.0 | 11.0 | +23.49 | 32.2 | 0.19 | 47.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 54-36 | 60.0 | 67.3 | -7.3 | -11.81 | -13.1 | -0.18 | 41.1 | no edge shown yet |
| follow_move+sharp_gap | moneyline | 55-35 | 61.1 | 48.6 | 12.5 | +25.55 | 28.4 | 0.13 | 45.6 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 44-47 | 48.4 | 46.1 | 2.3 | +15.69 | 17.2 | 0.29 | 53.8 | no edge shown yet |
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
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.9 | -1.5 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.9 | 36.4 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 18-10 | 64.3 | 48.2 | 16.0 | +5.34 | 19.1 | 0.39 | 42.9 | keep collecting (28/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.0 | -2.0 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.7 | 10.1 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.5 | 14.0 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.7 | -5.8 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.6 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.0 | -2.0 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 49.1 | 4.8 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.4 | 17.3 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 11-14 | 44.0 | 48.2 | -4.2 | -4.46 | -17.8 | 0.96 | 48.0 | keep collecting (25/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.9 | 15.6 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.3 | 6.2 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 48.8 | 7.7 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 48.0 | 27.0 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.9 | 53.1 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.1 | -3.1 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.0 | 15.6 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 48.2 | -28.2 | -6.26 | -62.6 | 0.4 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 48.5 | -23.5 | -2.17 | -54.2 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+pin_move | spread | 2-6 | 25.0 | 48.5 | -23.5 | -4.15 | -51.8 | 0.12 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.1 | -53.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.9 | 53.1 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 26-23 | 53.1 | 49.9 | 3.2 | +0.77 | 1.6 | 0.73 | 53.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-30 | 58.9 | 50.1 | 8.8 | +9.16 | 12.5 | -0.12 | 35.6 | no edge shown yet |
| money_level+sharp_gap | total | 65-48 | 57.5 | 50.0 | 7.5 | +11.02 | 9.8 | -0.03 | 35.4 | no edge shown yet |
| money_moving+sharp_gap | total | 53-30 | 63.9 | 50.0 | 13.9 | +18.23 | 22.0 | 0.24 | 36.1 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 49.9 | 21.5 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-30 | 56.5 | 50.1 | 6.5 | +5.41 | 7.8 | 0.23 | 43.5 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.8 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 21-10 | 67.7 | 49.9 | 17.9 | +9.3 | 30.0 | 0.84 | 64.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 49-27 | 64.5 | 50.0 | 14.5 | +17.64 | 23.2 | 0.59 | 48.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 49.9 | 11.7 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 49.9 | 25.1 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 21-10 | 67.7 | 49.9 | 17.9 | +9.3 | 30.0 | 0.84 | 64.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 30-24 | 55.6 | 50.0 | 5.6 | +3.42 | 6.3 | 0.56 | 48.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.1 | 5.5 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-18 | 43.8 | 50.0 | -6.3 | -5.47 | -17.1 | 0.16 | 43.8 | no edge shown yet |
| consensus_gap+sharp_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.11 | -13.0 | 0.0 | 29.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 49.9 | 16.8 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 50.0 | 10.0 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 49.9 | 0.1 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 49.9 | 22.8 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 49.9 | 27.9 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 10-7 | 58.8 | 49.9 | 8.9 | +2.13 | 12.5 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.0 | -16.6 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 49.9 | 18.9 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 49.9 | 16.8 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 49.9 | 3.9 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 49.9 | 10.1 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.9 | 0.1 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 49.9 | 30.1 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.1 | -30.1 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.1 | -3.9 | -1.46 | -11.2 | 0.08 | 38.5 | keep collecting (13/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.9 | -16.5 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 502-700 | 41.8 | 41.9 | -0.2 | -74.83 | -6.2 |  |  | DROP: below break-even |
| pin_move | both | 1102-1097 | 50.1 | 49.6 | 0.5 | -35.25 | -1.6 |  |  | DROP: below break-even |
| money_delta | both | 639-808 | 44.2 | 43.9 | 0.3 | -61.41 | -4.2 |  |  | DROP: below break-even |
| pin_rlm | both | 297-363 | 45.0 | 41.7 | 3.3 | +29.17 | 4.4 |  |  | DROP: below break-even |
| follow_move | both | 1783-1704 | 51.1 | 50.5 | 0.7 | -178.46 | -5.1 |  |  | no edge shown yet |
| rlm_ratio | both | 430-523 | 45.1 | 43.0 | 2.1 | -8.04 | -0.8 |  |  | DROP: below break-even |
| money_level | both | 2262-1753 | 56.3 | 55.2 | 1.1 | -196.4 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1793-2056 | 46.6 | 47.6 | -1.1 | -273.59 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 1807-2047 | 46.9 | 47.9 | -1.0 | -265.15 | -6.9 |  |  | DROP: below break-even |
| pin_value | both | 772-745 | 50.9 | 48.7 | 2.2 | +20.86 | 1.4 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.0 | 15.6 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 688-733 | 48.4 | 50.6 | -2.2 | -97.28 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 242-208 | 53.8 | 52.8 | 1.0 | -15.2 | -3.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 287-382 | 42.9 | 47.6 | -4.7 | -45.26 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 173-154 | 52.9 | 51.7 | 1.2 | +14.07 | 4.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-61 | 39.6 | 39.4 | 0.2 | +5.85 | 5.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 242-246 | 49.6 | 47.0 | 2.6 | +18.58 | 3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 47-64 | 42.3 | 40.6 | 1.7 | -0.58 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 286-390 | 42.3 | 47.1 | -4.8 | -49.12 | -7.3 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 942-1027 | 47.8 | 48.4 | -0.5 | -118.11 | -6.0 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 802-806 | 49.9 | 49.6 | 0.3 | -43.34 | -2.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 241-270 | 47.2 | 42.7 | 4.4 | +23.92 | 4.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 274-240 | 53.3 | 49.5 | 3.8 | +14.03 | 2.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 430-523 | 45.1 | 43.0 | 2.1 | -8.04 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 942-1026 | 47.9 | 48.2 | -0.3 | -110.8 | -5.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 615-674 | 47.7 | 48.1 | -0.4 | -39.54 | -3.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 290-352 | 45.2 | 41.7 | 3.5 | +33.25 | 5.2 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 348-370 | 48.5 | 48.1 | 0.4 | -12.64 | -1.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 419-509 | 45.2 | 43.0 | 2.1 | -5.53 | -0.6 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1746-1994 | 46.7 | 47.7 | -1.0 | -249.49 | -6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 279-297 | 48.4 | 43.4 | 5.1 | +48.93 | 8.5 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 341-332 | 50.7 | 49.6 | 1.1 | -17.54 | -2.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 250-257 | 49.3 | 44.2 | 5.1 | +37.41 | 7.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 617-681 | 47.5 | 48.0 | -0.4 | -42.73 | -3.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 77-75 | 50.7 | 46.7 | 4.0 | +12.31 | 8.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 241-270 | 47.2 | 42.7 | 4.4 | +23.92 | 4.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 297-363 | 45.0 | 41.7 | 3.3 | +29.17 | 4.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 74-59 | 55.6 | 48.8 | 6.9 | +8.56 | 6.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 348-375 | 48.1 | 48.1 | 0.0 | -17.66 | -2.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 430-523 | 45.1 | 43.0 | 2.1 | -8.04 | -0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 316-394 | 44.5 | 44.5 | -0.0 | -50.37 | -7.1 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1201-1091 | 52.4 | 52.3 | 0.1 | -130.57 | -5.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1181-1083 | 52.2 | 52.2 | 0.0 | -130.07 | -5.7 |  |  | no edge shown yet |
| follow_move+money_level | both | 1026-768 | 57.2 | 55.8 | 1.3 | -90.46 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 157-145 | 52.0 | 47.4 | 4.6 | +5.45 | 1.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 449-306 | 59.5 | 59.2 | 0.3 | -25.6 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 579-528 | 52.3 | 53.2 | -0.9 | -58.68 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 376-352 | 51.6 | 50.0 | 1.7 | -25.02 | -3.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-81 | 33.1 | 39.0 | -6.0 | -22.2 | -18.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 502-700 | 41.8 | 41.9 | -0.2 | -74.83 | -6.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 279-403 | 40.9 | 41.4 | -0.5 | -32.83 | -4.8 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 467-643 | 42.1 | 42.4 | -0.3 | -55.71 | -5.0 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 74-141 | 34.4 | 38.7 | -4.3 | -12.67 | -5.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 189-185 | 50.5 | 47.0 | 3.6 | +8.13 | 2.2 |  |  | no edge shown yet |
| money_delta+pin_value | both | 139-120 | 53.7 | 47.2 | 6.5 | +23.61 | 9.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 464-637 | 42.1 | 42.4 | -0.2 | -52.88 | -4.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 226-340 | 39.9 | 40.1 | -0.2 | -19.94 | -3.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 272-398 | 40.6 | 41.3 | -0.7 | -32.93 | -4.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 147-239 | 38.1 | 41.3 | -3.3 | -55.49 | -14.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 253-304 | 45.4 | 43.4 | 2.0 | +8.38 | 1.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 128-183 | 41.2 | 39.9 | 1.2 | +0.98 | 0.3 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.0 | 15.6 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 226-272 | 45.4 | 45.5 | -0.1 | -18.43 | -3.7 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 100-80 | 55.6 | 46.7 | 8.8 | +17.21 | 9.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 162-208 | 43.8 | 41.4 | 2.4 | +0.1 | 0.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 222-273 | 44.8 | 42.7 | 2.1 | -16.48 | -3.3 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 71-79 | 47.3 | 48.4 | -1.1 | -3.8 | -2.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 152-332 | 31.4 | 29.6 | 1.8 | -30.15 | -6.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 110-104 | 51.4 | 51.2 | 0.2 | -1.87 | -0.9 |  |  | no edge shown yet |
| rlm_quiet | total | 240-264 | 47.6 | 49.9 | -2.3 | -42.82 | -8.5 |  |  | DROP: below break-even |
| pin_move | moneyline | 263-265 | 49.8 | 47.7 | 2.1 | +31.45 | 6.0 |  |  | no edge shown yet |
| pin_move | spread | 417-416 | 50.1 | 50.4 | -0.3 | -35.75 | -4.3 |  |  | no edge shown yet |
| pin_move | total | 422-416 | 50.4 | 50.0 | 0.4 | -30.96 | -3.7 |  |  | no edge shown yet |
| money_delta | moneyline | 132-338 | 28.1 | 30.6 | -2.5 | -54.66 | -11.6 |  |  | DROP: below break-even |
| money_delta | spread | 210-217 | 49.2 | 50.8 | -1.6 | -25.93 | -6.1 |  |  | no edge shown yet |
| money_delta | total | 297-253 | 54.0 | 49.9 | 4.1 | +19.18 | 3.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 88-193 | 31.3 | 30.3 | 1.0 | +7.81 | 2.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 52-41 | 55.9 | 50.7 | 5.2 | +6.24 | 6.7 |  |  | no edge shown yet |
| pin_rlm | total | 157-129 | 54.9 | 49.9 | 5.0 | +15.11 | 5.3 |  |  | no edge shown yet |
| follow_move | moneyline | 634-549 | 53.6 | 51.4 | 2.2 | -72.96 | -6.2 |  |  | no edge shown yet |
| follow_move | spread | 517-524 | 49.7 | 49.9 | -0.3 | -51.45 | -4.9 |  |  | DROP: below break-even |
| follow_move | total | 632-631 | 50.0 | 50.0 | 0.1 | -54.05 | -4.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 104-239 | 30.3 | 30.6 | -0.2 | -22.44 | -6.5 |  |  | DROP: below break-even |
| rlm_ratio | spread | 75-73 | 50.7 | 50.2 | 0.5 | -4.79 | -3.2 |  |  | no edge shown yet |
| rlm_ratio | total | 251-211 | 54.3 | 49.9 | 4.4 | +19.19 | 4.2 |  |  | no edge shown yet |
| money_level | moneyline | 895-396 | 69.3 | 66.9 | 2.4 | -72.74 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 644-644 | 50.0 | 49.2 | 0.8 | -63.86 | -5.0 |  |  | DROP: below break-even |
| money_level | total | 723-713 | 50.3 | 50.1 | 0.3 | -59.81 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 469-721 | 39.4 | 42.9 | -3.5 | -139.07 | -11.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 637-637 | 50.0 | 49.5 | 0.5 | -62.82 | -4.9 |  |  | DROP: below break-even |
| sharp_gap | total | 687-698 | 49.6 | 50.0 | -0.4 | -71.7 | -5.2 |  |  | DROP: below break-even |
| money_moving | moneyline | 485-700 | 40.9 | 43.7 | -2.7 | -116.41 | -9.8 |  |  | DROP: below break-even |
| money_moving | spread | 634-640 | 49.8 | 49.5 | 0.3 | -68.69 | -5.4 |  |  | DROP: below break-even |
| money_moving | total | 688-707 | 49.3 | 50.0 | -0.7 | -80.05 | -5.7 |  |  | DROP: below break-even |
| pin_value | moneyline | 37-93 | 28.5 | 35.4 | -7.0 | +21.96 | 16.9 |  |  | DROP: below break-even |
| pin_value | spread | 346-308 | 52.9 | 49.8 | 3.1 | -6.94 | -1.1 |  |  | no edge shown yet |
| pin_value | total | 389-344 | 53.1 | 50.0 | 3.0 | +5.84 | 0.8 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.1 | 46.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 338-425 | 44.3 | 51.4 | -7.1 | -95.5 | -12.5 |  |  | DROP: below break-even |
| consensus_gap | spread | 154-134 | 53.5 | 49.3 | 4.2 | -2.15 | -0.7 |  |  | no edge shown yet |
| consensus_gap | total | 196-174 | 53.0 | 50.1 | 2.9 | +0.37 | 0.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 320-207 | 60.7 | 61.5 | -0.8 | -41.64 | -7.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 304-208 | 59.4 | 61.1 | -1.7 | -46.74 | -9.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 447-679 | 39.7 | 42.9 | -3.2 | -111.96 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 114-115 | 49.8 | 56.0 | -6.2 | -34.2 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-58 | 17.1 | 30.8 | -13.6 | -24.16 | -34.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 152-332 | 31.4 | 29.6 | 1.8 | -30.15 | -6.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 255-137 | 65.1 | 68.1 | -3.1 | -25.67 | -6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 119-229 | 34.2 | 45.8 | -11.6 | -39.16 | -11.3 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 437-184 | 70.4 | 67.4 | 2.9 | -40.77 | -6.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 242-316 | 43.4 | 44.7 | -1.4 | -44.35 | -7.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 121-310 | 28.1 | 30.2 | -2.2 | -38.03 | -8.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 119-309 | 27.8 | 30.2 | -2.4 | -39.22 | -9.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 117-237 | 33.1 | 44.9 | -11.8 | -43.9 | -12.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 233-316 | 42.4 | 44.1 | -1.6 | -46.52 | -8.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 80-204 | 28.2 | 29.4 | -1.2 | -15.26 | -5.4 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 81-205 | 28.3 | 29.4 | -1.1 | -16.66 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 69-59 | 53.9 | 54.6 | -0.7 | +18.01 | 14.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-41 | 28.1 | 31.2 | -3.1 | +4.71 | 8.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-45 | 16.7 | 30.5 | -13.9 | -15.08 | -27.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 211-200 | 51.3 | 48.2 | 3.1 | +22.37 | 5.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 67-126 | 34.7 | 30.7 | 4.0 | +8.12 | 4.2 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 104-239 | 30.3 | 30.6 | -0.2 | -22.44 | -6.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 115-163 | 41.4 | 41.4 | -0.0 | +17.23 | 6.2 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 87-186 | 31.9 | 30.4 | 1.5 | +13.41 | 4.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 102-231 | 30.6 | 30.6 | 0.0 | -17.56 | -5.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 70-127 | 35.5 | 30.5 | 5.1 | +27.57 | 14.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 77-114 | 40.3 | 29.8 | 10.5 | +35.78 | 18.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 58-98 | 37.2 | 31.1 | 6.1 | +20.54 | 13.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 112-168 | 40.0 | 40.7 | -0.7 | +11.4 | 4.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 47-106 | 30.7 | 29.5 | 1.2 | +3.58 | 2.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 67-126 | 34.7 | 30.7 | 4.0 | +8.12 | 4.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 88-193 | 31.3 | 30.3 | 1.0 | +7.81 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 74-196 | 27.4 | 29.3 | -1.9 | -15.64 | -5.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 104-239 | 30.3 | 30.6 | -0.2 | -22.44 | -6.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 23-104 | 18.1 | 30.6 | -12.5 | -20.34 | -16.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 23-61 | 27.4 | 34.0 | -6.6 | +12.55 | 14.9 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 44-87 | 33.6 | 31.9 | 1.7 | +0.31 | 0.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 50-117 | 29.9 | 30.7 | -0.8 | -11.45 | -6.9 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 7-30 | 18.9 | 29.0 | -10.0 | -4.2 | -11.4 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 18-53 | 25.4 | 33.7 | -8.4 | +13.07 | 18.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-22 | 35.3 | 40.1 | -4.8 | -0.12 | -0.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-19 | 24.0 | 29.0 | -5.0 | +4.45 | 17.8 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | moneyline | 18-57 | 24.0 | 34.6 | -10.6 | +9.07 | 12.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 70-150 | 31.8 | 32.0 | -0.2 | -31.32 | -14.2 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 31-42 | 42.5 | 34.7 | 7.7 | +7.81 | 10.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 58-133 | 30.4 | 31.2 | -0.8 | -26.32 | -13.8 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 145-94 | 60.7 | 65.2 | -4.6 | -17.21 | -7.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 20-22 | 47.6 | 36.0 | 11.6 | +2.11 | 5.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 25-33 | 43.1 | 36.9 | 6.2 | -2.67 | -4.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 50-120 | 29.4 | 30.0 | -0.5 | -25.89 | -15.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-12 | 47.8 | 61.9 | -14.1 | -5.68 | -24.7 |  |  | keep collecting (23/30) |
| follow_move+pin_value | moneyline | 6-12 | 33.3 | 40.7 | -7.3 | +3.52 | 19.6 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | moneyline | 3-9 | 25.0 | 29.0 | -4.0 | +4.5 | 37.5 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 2-5 | 28.6 | 29.0 | -0.4 | -2.1 | -30.0 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 51-36 | 58.6 | 48.8 | 9.9 | +7.66 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 75-72 | 51.0 | 49.0 | 2.0 | -7.9 | -5.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 46-50 | 47.9 | 49.6 | -1.7 | -10.49 | -10.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-7 | 53.3 | 50.2 | 3.1 | -0.15 | -1.0 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 109-88 | 55.3 | 49.3 | 6.0 | +5.23 | 2.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.7 | 10.8 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 74-72 | 50.7 | 49.1 | 1.6 | -8.79 | -6.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 284-284 | 50.0 | 49.5 | 0.5 | -26.3 | -4.6 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 270-279 | 49.2 | 50.3 | -1.1 | -31.89 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 38-31 | 55.1 | 50.5 | 4.6 | +3.72 | 5.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 113-88 | 56.2 | 49.6 | 6.6 | +10.84 | 5.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 75-73 | 50.7 | 50.2 | 0.5 | -4.79 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 285-283 | 50.2 | 49.6 | 0.6 | -24.17 | -4.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 228-233 | 49.5 | 49.9 | -0.5 | -27.01 | -5.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 50-41 | 54.9 | 50.6 | 4.3 | +4.42 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 160-162 | 49.7 | 49.3 | 0.4 | -23.81 | -7.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 73-72 | 50.3 | 50.1 | 0.2 | -5.72 | -3.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 629-632 | 49.9 | 49.5 | 0.4 | -65.19 | -5.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 52-41 | 55.9 | 50.7 | 5.2 | +6.24 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 155-150 | 50.8 | 50.2 | 0.6 | -14.2 | -4.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 46-42 | 52.3 | 50.3 | 1.9 | -0.12 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 231-233 | 49.8 | 49.9 | -0.1 | -24.27 | -5.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 19-16 | 54.3 | 50.8 | 3.5 | +0.7 | 2.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 38-31 | 55.1 | 50.5 | 4.6 | +3.72 | 5.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 52-41 | 55.9 | 50.7 | 5.2 | +6.24 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-11 | 57.7 | 49.8 | 7.9 | +2.02 | 7.8 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | spread | 160-162 | 49.7 | 49.4 | 0.3 | -23.87 | -7.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 75-73 | 50.7 | 50.2 | 0.5 | -4.79 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 271-270 | 50.1 | 49.3 | 0.8 | -23.9 | -4.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 42-46 | 47.7 | 49.9 | -2.1 | -7.93 | -9.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 491-487 | 50.2 | 49.2 | 1.0 | -45.17 | -4.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 87-75 | 53.7 | 48.7 | 5.0 | -0.54 | -0.3 |  |  | no edge shown yet |
| money_level+money_moving | spread | 490-488 | 50.1 | 49.1 | 1.0 | -47.08 | -4.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 212-217 | 49.4 | 49.7 | -0.3 | -25.74 | -6.0 |  |  | no edge shown yet |
| money_level+pin_value | spread | 169-162 | 51.1 | 49.0 | 2.0 | -16.24 | -4.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 21-19 | 52.5 | 50.8 | 1.7 | -0.96 | -2.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 76-88 | 46.3 | 50.6 | -4.2 | -18.77 | -11.4 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 68-64 | 51.5 | 49.9 | 1.6 | -2.75 | -2.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 123-133 | 48.0 | 50.4 | -2.3 | -21.91 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 61-43 | 58.7 | 50.5 | 8.1 | +10.55 | 10.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 122-131 | 48.2 | 50.4 | -2.1 | -20.89 | -8.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 110-104 | 51.4 | 51.2 | 0.2 | -1.87 | -0.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-11 | 66.7 | 51.0 | 15.6 | +9.02 | 27.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 41-32 | 56.2 | 51.1 | 5.0 | +5.47 | 7.5 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 28-21 | 57.1 | 50.2 | 7.0 | +4.3 | 8.8 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 66-76 | 46.5 | 51.0 | -4.5 | -15.99 | -11.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 28-38 | 42.4 | 50.2 | -7.8 | -12.79 | -19.4 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.1 | 46.9 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 26-25 | 51.0 | 50.9 | 0.1 | -1.43 | -2.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 29-39 | 42.6 | 51.3 | -8.6 | -12.1 | -17.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 40-32 | 55.6 | 51.1 | 4.4 | +4.51 | 6.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 61-59 | 50.8 | 51.6 | -0.8 | -2.27 | -1.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-5 | 70.6 | 51.3 | 19.3 | +6.04 | 35.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_quiet | spread | 6-5 | 54.5 | 52.0 | 2.6 | +0.18 | 1.6 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 15-13 | 53.6 | 51.1 | 2.5 | +0.24 | 0.8 |  |  | keep collecting (28/30) |
| follow_move+money_delta | total | 170-156 | 52.1 | 49.9 | 2.2 | -0.27 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 391-396 | 49.7 | 50.0 | -0.4 | -41.84 | -5.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 386-388 | 49.9 | 50.0 | -0.2 | -38.17 | -4.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 670-683 | 49.5 | 50.0 | -0.5 | -72.35 | -5.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 107-94 | 53.2 | 50.1 | 3.1 | +0.61 | 0.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 58-45 | 56.3 | 50.0 | 6.3 | +6.55 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 110-97 | 53.1 | 50.1 | 3.1 | +0.8 | 0.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 416-427 | 49.3 | 50.0 | -0.6 | -47.46 | -5.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 424-427 | 49.8 | 50.0 | -0.1 | -40.11 | -4.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 222-217 | 50.6 | 50.0 | 0.5 | -15.73 | -3.6 |  |  | no edge shown yet |
| money_level+pin_value | total | 196-178 | 52.4 | 50.1 | 2.3 | -3.1 | -0.8 |  |  | no edge shown yet |
| pin_move+pin_value | total | 174-160 | 52.1 | 50.0 | 2.1 | -3.21 | -1.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 240-264 | 47.6 | 49.9 | -2.3 | -42.82 | -8.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 272-278 | 49.5 | 50.0 | -0.5 | -29.76 | -5.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 157-166 | 48.6 | 49.9 | -1.3 | -21.64 | -6.7 |  |  | no edge shown yet |
| money_delta+money_moving | total | 223-200 | 52.7 | 49.9 | 2.8 | +4.23 | 1.0 |  |  | no edge shown yet |
| follow_move+money_level | total | 318-314 | 50.3 | 50.0 | 0.3 | -25.8 | -4.1 |  |  | no edge shown yet |
| follow_move+pin_value | total | 155-140 | 52.5 | 50.0 | 2.5 | -0.34 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 170-155 | 52.3 | 50.0 | 2.3 | -1.9 | -0.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 170-156 | 52.1 | 50.0 | 2.1 | -2.86 | -0.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 93-81 | 53.4 | 50.0 | 3.4 | +1.79 | 1.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 95-81 | 54.0 | 50.0 | 3.9 | +3.58 | 2.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 77-57 | 57.5 | 50.1 | 7.4 | +11.34 | 8.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 30-18 | 62.5 | 50.0 | 12.5 | +8.63 | 18.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 49.9 | 5.1 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 68-80 | 45.9 | 49.9 | -3.9 | -17.51 | -11.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 223-197 | 53.1 | 49.9 | 3.2 | +7.23 | 1.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 152-162 | 48.4 | 49.9 | -1.5 | -22.18 | -7.1 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 90-79 | 53.3 | 49.9 | 3.3 | +3.07 | 1.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 116-109 | 51.6 | 49.9 | 1.7 | -2.75 | -1.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 274-280 | 49.5 | 50.0 | -0.5 | -29.85 | -5.4 |  |  | no edge shown yet |
| follow_move+pin_move | total | 321-327 | 49.5 | 50.0 | -0.4 | -33.83 | -5.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 53-57 | 48.2 | 49.9 | -1.7 | -8.53 | -7.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 50.0 | 5.2 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 30-14 | 68.2 | 50.0 | 18.2 | +12.74 | 28.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 136-113 | 54.6 | 49.9 | 4.7 | +12.08 | 4.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 251-211 | 54.3 | 49.9 | 4.4 | +19.19 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 52-37 | 58.4 | 49.9 | 8.5 | +10.81 | 12.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 90-66 | 57.7 | 49.9 | 7.8 | +16.05 | 10.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 153-125 | 55.0 | 49.9 | 5.1 | +15.43 | 5.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 244-206 | 54.2 | 49.9 | 4.3 | +17.74 | 3.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 157-129 | 54.9 | 49.9 | 5.0 | +15.11 | 5.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 146-117 | 55.5 | 49.9 | 5.6 | +16.99 | 6.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 52-40 | 56.5 | 49.9 | 6.6 | +7.16 | 7.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 136-113 | 54.6 | 49.9 | 4.7 | +12.08 | 4.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 157-129 | 54.9 | 49.9 | 5.0 | +15.11 | 5.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 57-43 | 57.0 | 49.9 | 7.1 | +8.63 | 8.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 251-211 | 54.3 | 49.9 | 4.4 | +19.19 | 4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 86-66 | 56.6 | 49.9 | 6.7 | +12.98 | 8.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 136-102 | 57.1 | 49.9 | 7.2 | +22.63 | 9.5 |  |  | no edge shown yet |
| money_delta+pin_value | total | 71-47 | 60.2 | 49.9 | 10.2 | +17.26 | 14.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 115-131 | 46.7 | 49.9 | -3.2 | -25.13 | -10.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 69-72 | 48.9 | 49.9 | -0.9 | -8.64 | -6.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 130-133 | 49.4 | 49.9 | -0.5 | -13.32 | -5.1 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 295-427 | 40.9 | -1.0 | -7.2 |  |
| rlm_quiet | close | 3k+ bets | 129-172 | 42.9 | 0.6 | -6.8 |  |
| rlm_quiet | close | <1k bets | 78-101 | 43.6 | 1.7 | -1.3 |  |
| rlm_quiet | close | pin $1-2k | 156-213 | 42.3 | -1.8 | -6.4 |  |
| rlm_quiet | close | pin $2k+ | 148-192 | 43.5 | 5.8 | 3.3 |  |
| rlm_quiet | close | pin limit <$1k | 85-77 | 52.5 | 2.8 | 0.9 |  |
| pin_move | close | 1-3k bets | 678-650 | 51.1 | 1.7 | -0.1 |  |
| pin_move | close | 3k+ bets | 268-294 | 47.7 | -2.1 | -7.1 |  |
| pin_move | close | <1k bets | 156-150 | 51.0 | 0.8 | 2.8 |  |
| pin_move | close | pin $1-2k | 507-493 | 50.7 | 0.8 | 0.2 |  |
| pin_move | close | pin $2k+ | 428-438 | 49.4 | 0.3 | -3.3 |  |
| pin_move | close | pin limit <$1k | 167-166 | 50.2 | 0.4 | -2.8 |  |
| money_delta | close | 1-3k bets | 388-475 | 45.0 | 0.7 | -5.5 |  |
| money_delta | close | 3k+ bets | 168-208 | 44.7 | 1.0 | -1.3 |  |
| money_delta | close | <1k bets | 83-125 | 39.9 | -2.8 | -4.6 |  |
| money_delta | close | pin $1-2k | 230-238 | 49.1 | 3.5 | 5.0 |  |
| money_delta | close | pin $2k+ | 181-241 | 42.9 | 1.8 | -5.4 |  |
| money_delta | close | pin limit <$1k | 92-89 | 50.8 | 1.2 | -0.1 |  |
| pin_rlm | close | 1-3k bets | 180-212 | 45.9 | 4.2 | 6.1 |  |
| pin_rlm | close | 3k+ bets | 74-104 | 41.6 | 0.0 | -7.6 |  |
| pin_rlm | close | <1k bets | 43-47 | 47.8 | 6.2 | 20.6 |  |
| pin_rlm | close | pin $1-2k | 136-146 | 48.2 | 4.1 | 10.0 |  |
| pin_rlm | close | pin $2k+ | 97-163 | 37.3 | 1.7 | -4.9 |  |
| pin_rlm | close | pin limit <$1k | 64-54 | 54.2 | 5.0 | 11.6 |  |
| follow_move | close | 1-3k bets | 1089-1032 | 51.3 | 1.1 | -4.4 |  |
| follow_move | close | 3k+ bets | 404-409 | 49.7 | -0.8 | -7.0 |  |
| follow_move | close | <1k bets | 290-260 | 52.7 | 1.5 | -4.5 |  |
| follow_move | close | pin $1-2k | 569-588 | 49.2 | -1.0 | -6.3 |  |
| follow_move | close | pin $2k+ | 516-473 | 52.2 | 1.7 | -2.1 |  |
| follow_move | close | pin limit <$1k | 213-203 | 51.2 | 1.3 | -2.3 |  |
| rlm_ratio | close | 1-3k bets | 265-334 | 44.2 | 1.2 | -2.8 |  |
| rlm_ratio | close | 3k+ bets | 99-123 | 44.6 | 1.6 | -4.7 |  |
| rlm_ratio | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| rlm_ratio | close | pin $1-2k | 165-166 | 49.8 | 4.6 | 7.6 |  |
| rlm_ratio | close | pin $2k+ | 92-141 | 39.5 | 2.4 | -6.8 |  |
| rlm_ratio | close | pin limit <$1k | 83-65 | 56.1 | 6.6 | 8.1 |  |
| money_level | close | 1-3k bets | 1393-1038 | 57.3 | 2.1 | -3.3 |  |
| money_level | close | 3k+ bets | 514-448 | 53.4 | -1.4 | -7.0 |  |
| money_level | close | <1k bets | 355-263 | 57.4 | 1.6 | -7.0 |  |
| money_level | close | pin $1-2k | 669-620 | 51.9 | -1.7 | -8.1 |  |
| money_level | close | pin $2k+ | 644-518 | 55.4 | -1.7 | -8.0 |  |
| money_level | close | pin limit <$1k | 237-233 | 50.4 | 0.2 | -4.3 |  |
| sharp_gap | close | 1-3k bets | 1079-1247 | 46.4 | -1.2 | -8.1 |  |
| sharp_gap | close | 3k+ bets | 429-505 | 45.9 | -1.5 | -5.8 |  |
| sharp_gap | close | <1k bets | 285-300 | 48.7 | 0.6 | -4.6 |  |
| sharp_gap | close | pin $1-2k | 588-651 | 47.5 | -0.8 | -4.3 |  |
| sharp_gap | close | pin $2k+ | 505-614 | 45.1 | -1.2 | -6.7 |  |
| sharp_gap | close | pin limit <$1k | 223-227 | 49.6 | -0.1 | -3.1 |  |
| money_moving | close | 1-3k bets | 1092-1241 | 46.8 | -1.1 | -7.8 |  |
| money_moving | close | 3k+ bets | 432-504 | 46.2 | -1.6 | -6.2 |  |
| money_moving | close | <1k bets | 283-298 | 48.7 | 0.8 | -3.5 |  |
| money_moving | close | pin $1-2k | 588-654 | 47.3 | -1.1 | -4.6 |  |
| money_moving | close | pin $2k+ | 512-607 | 45.8 | -0.7 | -6.0 |  |
| money_moving | close | pin limit <$1k | 223-233 | 48.9 | -0.8 | -4.4 |  |
| pin_value | close | 1-3k bets | 485-455 | 51.6 | 2.9 | 3.2 |  |
| pin_value | close | 3k+ bets | 166-186 | 47.2 | -1.9 | -9.0 |  |
| pin_value | close | <1k bets | 119-103 | 53.6 | 5.4 | 9.4 |  |
| pin_value | close | pin $1-2k | 353-371 | 48.8 | -0.1 | -3.0 |  |
| pin_value | close | pin $2k+ | 236-239 | 49.7 | 2.1 | 1.8 |  |
| pin_value | close | pin limit <$1k | 183-135 | 57.5 | 7.7 | 10.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.9 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.9 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 415-427 | 49.3 | -1.3 | -6.7 |  |
| consensus_gap | close | 3k+ bets | 168-177 | 48.7 | -3.2 | -3.1 |  |
| consensus_gap | close | <1k bets | 104-127 | 45.0 | -3.8 | -12.5 |  |
| consensus_gap | close | pin $1-2k | 204-198 | 50.7 | -0.2 | 3.9 |  |
| consensus_gap | close | pin $2k+ | 220-200 | 52.4 | -1.8 | -1.8 |  |
| consensus_gap | close | pin limit <$1k | 75-64 | 54.0 | 4.0 | 4.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 151-126 | 54.5 | 2.5 | -0.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 279-166 | 62.7 | 3.4 | 2.8 |  |
| consensus_gap+money_moving | close | 1-3k bets | 175-222 | 44.1 | -3.2 | -6.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 107-87 | 55.2 | 4.3 | 11.0 |  |
| consensus_gap+pin_value | close | 1-3k bets | 152-154 | 49.7 | 2.7 | 3.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 174-227 | 43.4 | -3.4 | -7.6 |  |
| follow_move+money_level | close | 1-3k bets | 648-470 | 58.0 | 2.5 | -3.2 |  |
| follow_move+money_moving | close | 1-3k bets | 590-640 | 48.0 | -0.3 | -5.8 |  |
| follow_move+pin_move | close | 1-3k bets | 490-485 | 50.3 | 0.9 | -2.8 |  |
| follow_move+pin_value | close | 1-3k bets | 167-147 | 53.2 | 3.8 | 3.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 591-640 | 48.0 | -0.1 | -5.3 |  |
| money_level+money_moving | close | 1-3k bets | 750-662 | 53.1 | 0.9 | -4.1 |  |
| money_level+pin_move | close | 1-3k bets | 375-318 | 54.1 | 1.4 | -1.5 |  |
| money_level+pin_value | close | 1-3k bets | 245-209 | 54.0 | 4.1 | 0.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 731-655 | 52.7 | 0.7 | -4.3 |  |
| money_moving+pin_move | close | 1-3k bets | 391-400 | 49.4 | 1.3 | -0.9 |  |
| money_moving+pin_value | close | 1-3k bets | 219-228 | 49.0 | 1.0 | -1.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1050-1205 | 46.6 | -1.1 | -7.6 |  |
| pin_move+pin_value | close | 1-3k bets | 210-196 | 51.7 | 2.2 | -0.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 395-405 | 49.4 | 1.4 | -0.8 |  |
| pin_value+sharp_gap | close | 1-3k bets | 220-234 | 48.5 | 0.5 | -2.5 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 295-427 | 40.9 | -1.0 | -7.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 159-255 | 38.4 | -2.8 | -8.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 40-82 | 32.8 | -6.1 | -15.5 |  |
| follow_move+money_delta | close | 1-3k bets | 196-236 | 45.4 | 0.4 | -7.6 |  |
| money_delta+money_level | close | 1-3k bets | 122-110 | 52.6 | 4.9 | 6.8 |  |
| money_delta+money_moving | close | 1-3k bets | 277-387 | 41.7 | -0.9 | -9.2 |  |
| money_delta+pin_value | close | 1-3k bets | 85-70 | 54.8 | 7.7 | 11.1 |  |
| money_delta+sharp_gap | close | 1-3k bets | 276-384 | 41.8 | -0.8 | -9.0 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 141-155 | 47.6 | 2.1 | -1.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-39 | 40.9 | 1.8 | 10.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 68-48 | 58.6 | 11.2 | 13.5 |  |
| pin_move+pin_rlm | close | 1-3k bets | 169-173 | 49.4 | 6.1 | 8.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 51-44 | 53.7 | 7.4 | 17.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 180-212 | 45.9 | 4.2 | 6.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 97-122 | 44.3 | 2.7 | -2.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 175-204 | 46.2 | 4.3 | 7.2 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 33-44 | 42.9 | 2.3 | 3.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 265-334 | 44.2 | 1.2 | -2.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 135-177 | 43.3 | 0.2 | -9.5 |  |
| money_level+rlm_ratio | close | 1-3k bets | 106-94 | 53.0 | 5.0 | 2.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 258-323 | 44.4 | 1.3 | -2.1 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 151-151 | 50.0 | 5.8 | 6.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 48-38 | 55.8 | 7.7 | 7.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 265-334 | 44.2 | 1.2 | -2.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-51 | 30.1 | -7.4 | -17.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 142-161 | 46.9 | 4.1 | 1.4 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 153-251 | 37.9 | -3.2 | -9.5 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 144-180 | 44.4 | 1.1 | -2.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 69-112 | 38.1 | -1.6 | -8.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 142-161 | 46.9 | 4.1 | 1.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 128-219 | 36.9 | -2.9 | -8.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 85-145 | 37.0 | -4.7 | -19.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-44 | 47.0 | -0.4 | 2.5 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 63-56 | 52.9 | -1.1 | -4.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 70-98 | 41.7 | -6.9 | -1.7 |  |
| consensus_gap+pin_move | close | 3k+ bets | 51-46 | 52.6 | -0.3 | -1.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -5.0 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 59-61 | 49.2 | 1.6 | -1.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 2.8 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 69-99 | 41.1 | -7.1 | -0.8 |  |
| follow_move+money_moving | close | 3k+ bets | 212-255 | 45.4 | -2.9 | -11.2 |  |
| follow_move+pin_move | close | 3k+ bets | 205-217 | 48.6 | -1.2 | -5.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 65-77 | 45.8 | 3.2 | -0.2 |  |
| follow_move+pin_value | close | 3k+ bets | 66-67 | 49.6 | -0.4 | -6.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 99-123 | 44.6 | 1.6 | -4.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 211-254 | 45.4 | -2.5 | -10.0 |  |
| money_moving+pin_move | close | 3k+ bets | 143-187 | 43.3 | -4.7 | -13.2 |  |
| money_moving+pin_rlm | close | 3k+ bets | 72-101 | 41.6 | 0.2 | -7.2 |  |
| money_moving+pin_value | close | 3k+ bets | 80-100 | 44.4 | -4.0 | -11.9 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 95-120 | 44.2 | 1.3 | -5.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 419-491 | 46.0 | -1.5 | -5.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 69-88 | 43.9 | 0.7 | -3.3 |  |
| pin_move+pin_value | close | 3k+ bets | 79-88 | 47.3 | -2.4 | -10.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 65-76 | 46.1 | 2.1 | -1.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 141-188 | 42.9 | -4.9 | -13.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-25 | 39.0 | -8.9 | -25.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 65-77 | 45.8 | 3.2 | -0.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 74-104 | 41.6 | 0.0 | -7.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-18 | 48.6 | -1.6 | -7.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 80-100 | 44.4 | -4.2 | -11.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 99-123 | 44.6 | 1.6 | -4.7 |  |
| follow_move+money_delta | close | 3k+ bets | 78-104 | 42.9 | -1.3 | -10.4 |  |
| money_level+money_moving | close | 3k+ bets | 265-268 | 49.7 | -2.4 | -8.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 259-265 | 49.4 | -2.4 | -7.7 |  |
| follow_move+money_level | close | 3k+ bets | 216-189 | 53.3 | -2.5 | -9.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 30-29 | 50.8 | 4.0 | 3.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 105-93 | 53.0 | -5.7 | -11.6 |  |
| money_level+pin_move | close | 3k+ bets | 123-131 | 48.4 | -5.7 | -13.2 |  |
| money_level+pin_value | close | 3k+ bets | 80-93 | 46.2 | -4.0 | -13.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.4 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 129-172 | 42.9 | 0.6 | -6.8 |  |
| money_delta+money_moving | close | 3k+ bets | 129-160 | 44.6 | 2.0 | 2.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-83 | 41.1 | 0.4 | -8.4 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 73-105 | 41.0 | -1.0 | -11.2 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 70-104 | 40.2 | -1.8 | -12.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-32 | 41.8 | 1.6 | 17.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 38-61 | 38.4 | -3.0 | -15.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 127-157 | 44.7 | 2.1 | 2.4 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-93 | 44.3 | 1.4 | -3.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 37-54 | 40.7 | 0.4 | -7.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-27 | 41.3 | -8.5 | -21.4 |  |
| money_delta+money_level | close | 3k+ bets | 49-48 | 50.5 | 4.1 | 1.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 19-19 | 50.0 | 4.5 | 5.5 |  |
| money_delta+pin_value | close | 3k+ bets | 37-38 | 49.3 | 1.7 | -5.2 |  |
| money_delta+pin_move | close | 3k+ bets | 63-81 | 43.8 | -1.9 | -7.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 45-54 | 45.5 | 3.8 | 2.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 54-57 | 48.6 | 6.2 | 4.5 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.9 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 186-157 | 54.2 | 1.4 | -7.3 |  |
| money_level+sharp_gap | close | <1k bets | 191-159 | 54.6 | 1.5 | -7.6 |  |
| money_moving+sharp_gap | close | <1k bets | 277-294 | 48.5 | 0.6 | -4.0 |  |
| consensus_gap+money_level | close | <1k bets | 65-47 | 58.0 | -1.4 | -13.6 |  |
| consensus_gap+money_moving | close | <1k bets | 42-62 | 40.4 | -6.5 | -15.2 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.2 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-31 | 49.2 | 3.4 | 15.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 43-64 | 40.2 | -6.6 | -16.2 |  |
| money_level+pin_move | close | <1k bets | 81-76 | 51.6 | -2.1 | -7.7 |  |
| money_level+pin_value | close | <1k bets | 51-49 | 51.0 | 1.0 | -4.3 |  |
| money_moving+pin_move | close | <1k bets | 81-84 | 49.1 | 1.2 | 8.5 |  |
| money_moving+pin_value | close | <1k bets | 49-41 | 54.4 | 6.7 | 17.5 |  |
| pin_move+pin_value | close | <1k bets | 52-47 | 52.5 | 3.1 | 3.0 |  |
| pin_move+sharp_gap | close | <1k bets | 81-85 | 48.8 | 0.7 | 5.9 |  |
| pin_value+sharp_gap | close | <1k bets | 48-40 | 54.5 | 6.6 | 18.0 |  |
| follow_move+money_delta | close | <1k bets | 42-54 | 43.8 | 0.4 | 1.4 |  |
| follow_move+money_moving | close | <1k bets | 140-129 | 52.0 | 3.4 | 3.2 |  |
| follow_move+pin_move | close | <1k bets | 107-101 | 51.4 | 1.0 | 5.2 |  |
| follow_move+sharp_gap | close | <1k bets | 140-129 | 52.0 | 3.0 | 1.4 |  |
| money_delta+money_moving | close | <1k bets | 61-96 | 38.9 | -1.9 | -0.4 |  |
| money_delta+pin_move | close | <1k bets | 22-36 | 37.9 | -6.6 | -4.1 |  |
| money_delta+sharp_gap | close | <1k bets | 61-96 | 38.9 | -1.9 | -0.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 78-101 | 43.6 | 1.7 | -1.3 |  |
| follow_move+rlm_ratio | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| money_delta+rlm_quiet | close | <1k bets | 24-33 | 42.1 | 2.0 | 10.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 33-39 | 45.8 | 4.3 | 11.4 |  |
| money_moving+rlm_quiet | close | <1k bets | 49-43 | 53.3 | 12.0 | 30.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 40-38 | 51.3 | 11.0 | 28.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 47-43 | 52.2 | 10.7 | 26.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| follow_move+money_level | close | <1k bets | 162-106 | 60.4 | 3.0 | -4.7 |  |
| consensus_gap+money_delta | close | <1k bets | 11-27 | 28.9 | -7.0 | -9.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 1.9 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-32 | 38.5 | -1.6 | 4.6 |  |
| money_moving+pin_rlm | close | <1k bets | 43-47 | 47.8 | 6.2 | 20.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-47 | 47.8 | 6.2 | 20.6 |  |
| money_delta+pin_value | close | <1k bets | 17-12 | 58.6 | 12.3 | 35.8 |  |
| consensus_gap+follow_move | close | <1k bets | 28-26 | 51.9 | -2.6 | -18.3 |  |
| follow_move+pin_rlm | close | <1k bets | 34-32 | 51.5 | 8.7 | 30.3 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.8 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-36 | 53.2 | 9.5 | 32.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-31 | 53.0 | 8.2 | 36.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-30 | 53.1 | 8.6 | 33.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.9 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-17 | 56.4 | 16.1 | 60.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-32 | 51.5 | 8.7 | 30.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.1 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.6 | 43.4 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -4.1 | -36.2 |  |
| money_delta+money_level | close | <1k bets | 18-27 | 40.0 | -4.6 | -20.8 |  |
| money_level+rlm_ratio | close | <1k bets | 21-22 | 48.8 | 3.3 | -4.6 |  |
| money_level+pin_rlm | close | <1k bets | 13-13 | 50.0 | 4.5 | -2.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -17.0 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 80-67 | 54.4 | 1.4 | -0.4 |  |
| consensus_gap+money_moving | close | pin $1-2k | 88-103 | 46.1 | -2.8 | 3.4 |  |
| consensus_gap+pin_move | close | pin $1-2k | 77-71 | 52.0 | -0.0 | 6.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-21 | 47.5 | 4.8 | 27.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 106-116 | 47.7 | 0.5 | -1.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 22-18 | 55.0 | 9.9 | 15.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 86-101 | 46.0 | -2.2 | 4.3 |  |
| follow_move+money_moving | close | pin $1-2k | 333-360 | 48.1 | -0.7 | -4.1 |  |
| follow_move+pin_move | close | pin $1-2k | 361-375 | 49.0 | -0.8 | -3.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 117-116 | 50.2 | 4.9 | 11.3 |  |
| follow_move+pin_value | close | pin $1-2k | 128-130 | 49.6 | -0.1 | -6.2 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 165-166 | 49.8 | 4.6 | 7.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 337-359 | 48.4 | -0.4 | -3.6 |  |
| money_moving+pin_move | close | pin $1-2k | 289-309 | 48.3 | -0.5 | -0.8 |  |
| money_moving+pin_rlm | close | pin $1-2k | 132-139 | 48.7 | 4.3 | 11.5 |  |
| money_moving+pin_value | close | pin $1-2k | 147-176 | 45.5 | -2.8 | -8.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 162-159 | 50.5 | 5.0 | 9.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 571-634 | 47.4 | -0.9 | -4.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 133-129 | 50.8 | 5.5 | 14.6 |  |
| pin_move+pin_value | close | pin $1-2k | 152-172 | 46.9 | -3.0 | -10.4 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 128-116 | 52.5 | 6.2 | 14.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 292-314 | 48.2 | -0.4 | -1.2 |  |
| pin_rlm+pin_value | close | pin $1-2k | 33-38 | 46.5 | -2.1 | -7.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 117-116 | 50.2 | 4.9 | 11.3 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 136-146 | 48.2 | 4.1 | 10.0 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 37-34 | 52.1 | 3.0 | -0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 146-172 | 45.9 | -2.4 | -8.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 165-166 | 49.8 | 4.6 | 7.6 |  |
| follow_move+money_level | close | pin $1-2k | 330-296 | 52.7 | -1.2 | -7.2 |  |
| money_level+rlm_ratio | close | pin $1-2k | 65-53 | 55.1 | 7.2 | 7.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 372-384 | 49.2 | -2.1 | -9.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-18 | 37.9 | -4.4 | -12.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 156-213 | 42.3 | -1.8 | -6.4 |  |
| money_level+money_moving | close | pin $1-2k | 374-387 | 49.1 | -2.3 | -9.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 124-100 | 55.4 | -1.5 | -5.5 |  |
| money_level+pin_value | close | pin $1-2k | 171-169 | 50.3 | 0.4 | -6.1 |  |
| money_level+pin_move | close | pin $1-2k | 264-258 | 50.6 | -1.9 | -7.4 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 96-117 | 45.1 | 1.1 | 5.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 110-131 | 45.6 | 0.2 | 3.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 59-77 | 43.4 | -0.4 | 7.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 78-99 | 44.1 | 0.9 | 5.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 96-118 | 44.9 | 0.9 | 3.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 45-38 | 54.2 | 7.5 | 6.6 |  |
| follow_move+money_delta | close | pin $1-2k | 121-133 | 47.6 | 1.8 | -1.0 |  |
| money_delta+money_moving | close | pin $1-2k | 162-187 | 46.4 | 2.3 | 3.4 |  |
| money_delta+pin_move | close | pin $1-2k | 112-114 | 49.6 | 2.8 | 5.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 77-86 | 47.2 | 3.9 | 6.0 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 89-94 | 48.6 | 4.0 | 3.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 162-185 | 46.7 | 2.6 | 4.0 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.9 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 68-61 | 52.7 | 4.7 | 2.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 26-31 | 45.6 | 4.4 | 30.7 |  |
| money_delta+pin_value | close | pin $1-2k | 66-60 | 52.4 | 4.4 | 6.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 50-79 | 38.8 | -4.4 | -12.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-48 | 38.5 | -10.7 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 71-55 | 56.3 | -0.1 | -6.8 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-39 | 31.6 | -5.5 | -35.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 148-105 | 58.5 | -4.6 | -9.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 80-115 | 41.0 | -7.4 | -10.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 70-63 | 52.6 | 0.4 | -1.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 80-82 | 49.4 | 4.3 | 9.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-18 | 25.0 | -10.5 | -45.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 81-119 | 40.5 | -7.8 | -9.9 |  |
| follow_move+money_delta | close | pin $2k+ | 75-104 | 41.9 | 1.2 | -8.8 |  |
| follow_move+money_level | close | pin $2k+ | 282-203 | 58.1 | -0.5 | -5.9 |  |
| follow_move+money_moving | close | pin $2k+ | 241-274 | 46.8 | 0.0 | -6.6 |  |
| follow_move+pin_move | close | pin $2k+ | 327-313 | 51.1 | 1.8 | -0.9 |  |
| follow_move+pin_value | close | pin $2k+ | 74-59 | 55.6 | 6.8 | 12.2 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 92-141 | 39.5 | 2.4 | -6.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 236-274 | 46.3 | -0.3 | -7.0 |  |
| money_delta+money_level | close | pin $2k+ | 48-44 | 52.2 | 7.4 | 6.2 |  |
| money_delta+money_moving | close | pin $2k+ | 132-190 | 41.0 | 2.0 | -5.6 |  |
| money_delta+pin_move | close | pin $2k+ | 73-108 | 40.3 | -1.6 | -12.0 |  |
| money_delta+pin_value | close | pin $2k+ | 42-46 | 47.7 | 2.9 | -3.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 46-72 | 39.0 | 1.9 | -9.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 130-189 | 40.8 | 1.8 | -6.0 |  |
| money_level+money_moving | close | pin $2k+ | 339-329 | 50.7 | -1.9 | -7.7 |  |
| money_level+pin_move | close | pin $2k+ | 221-181 | 55.0 | -0.6 | -4.0 |  |
| money_level+pin_value | close | pin $2k+ | 109-107 | 50.5 | 0.3 | -6.4 |  |
| money_level+rlm_ratio | close | pin $2k+ | 30-33 | 47.6 | 2.6 | -3.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 334-332 | 50.2 | -2.4 | -8.3 |  |
| money_moving+pin_move | close | pin $2k+ | 221-254 | 46.5 | 0.0 | -5.1 |  |
| money_moving+pin_value | close | pin $2k+ | 117-131 | 47.2 | 0.4 | -0.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 92-139 | 39.8 | 2.8 | -6.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 499-601 | 45.4 | -0.9 | -6.2 |  |
| pin_move+pin_value | close | pin $2k+ | 109-100 | 52.2 | 3.3 | -0.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 72-97 | 42.6 | 4.4 | -0.2 |  |
| pin_move+sharp_gap | close | pin $2k+ | 219-256 | 46.1 | -0.3 | -5.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-12 | 50.0 | 4.0 | -3.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 117-135 | 46.4 | -0.5 | -2.1 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 92-141 | 39.5 | 2.4 | -6.8 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-35 | 27.1 | -7.6 | -24.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -3.1 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 74-111 | 40.0 | 4.0 | -3.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 148-192 | 43.5 | 5.8 | 3.3 |  |
| money_moving+pin_rlm | close | pin $2k+ | 97-161 | 37.6 | 2.0 | -4.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 72-111 | 39.3 | 4.0 | -4.0 |  |
| pin_move+pin_rlm | close | pin $2k+ | 83-114 | 42.1 | 4.9 | 1.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 103-129 | 44.4 | 5.4 | 2.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 46-84 | 35.4 | 2.6 | -6.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 74-111 | 40.0 | 4.0 | -3.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 97-163 | 37.3 | 1.7 | -4.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 54-96 | 36.0 | 3.1 | -6.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 71-112 | 38.8 | 3.4 | -5.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 51-91 | 35.9 | 0.3 | -10.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 30-23 | 56.6 | 12.5 | 14.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 18-26 | 40.9 | -0.4 | 0.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 42-68 | 38.2 | 1.0 | -12.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-16 | 50.0 | 5.1 | 26.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 51-58 | 46.8 | -2.8 | -10.1 |  |
| money_level+money_moving | close | pin limit <$1k | 128-134 | 48.9 | -1.0 | -6.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 123-128 | 49.0 | -0.9 | -6.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 211-215 | 49.5 | -0.1 | -3.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 40-36 | 52.6 | 2.2 | -2.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 26-20 | 56.5 | 7.5 | 16.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 56-48 | 53.8 | 4.4 | 5.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 132-137 | 49.1 | -0.6 | -5.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 136-136 | 50.0 | 0.3 | -4.1 |  |
| money_level+pin_move | close | pin limit <$1k | 94-89 | 51.4 | 1.4 | -2.1 |  |
| money_level+pin_value | close | pin limit <$1k | 96-76 | 55.8 | 5.8 | 5.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 80-60 | 57.1 | 7.3 | 11.8 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 29-17 | 63.0 | 13.5 | 17.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 35-33 | 51.5 | 2.5 | 4.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 37-35 | 51.4 | 2.3 | 3.4 |  |
| follow_move+money_level | close | pin limit <$1k | 106-106 | 50.0 | -0.2 | -5.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 114-118 | 49.1 | -0.6 | -5.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 72-51 | 58.5 | 8.7 | 11.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 105-111 | 48.6 | -1.0 | -5.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 84-63 | 57.1 | 7.5 | 11.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 106-111 | 48.8 | -0.8 | -4.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 85-68 | 55.6 | 5.8 | 8.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 85-77 | 52.5 | 2.8 | 0.9 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 55-48 | 53.4 | 3.9 | 2.6 |  |
| money_delta+money_moving | close | pin limit <$1k | 74-74 | 50.0 | 0.5 | -1.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-9 | 57.1 | 9.3 | 29.4 |  |
| money_delta+money_level | close | pin limit <$1k | 28-31 | 47.5 | -2.4 | -9.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-14 | 68.9 | 19.4 | 40.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 73-72 | 50.3 | 0.9 | -0.5 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 41-50 | 45.1 | -4.3 | -8.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.8 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 34-31 | 52.3 | 3.3 | 7.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 61-52 | 54.0 | 4.8 | 11.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 63-54 | 53.8 | 4.5 | 7.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-11 | 70.3 | 20.9 | 46.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 64-54 | 54.2 | 5.0 | 11.6 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.5 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-15 | 62.5 | 12.6 | 19.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 23-24 | 48.9 | -0.2 | -5.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 40-44 | 47.6 | -1.9 | -8.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 50-43 | 53.8 | 4.3 | 3.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 83-65 | 56.1 | 6.6 | 8.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 42-38 | 52.5 | 3.1 | 1.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 49-47 | 51.0 | 1.5 | -1.7 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 78-62 | 55.7 | 6.2 | 7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 50-44 | 53.2 | 3.7 | 2.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 23-22 | 51.1 | 2.1 | -1.6 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 50-43 | 53.8 | 4.3 | 3.4 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 48-37 | 56.5 | 7.0 | 8.6 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 83-65 | 56.1 | 6.6 | 8.1 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 6.9 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-24 | 54.7 | 5.2 | 6.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 15.9 | 26.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 63-76 | 45.3 | 8.1 | 21.1 | 0.46 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.1 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-31 | 40.4 | -9.8 | -22.1 | 0.19 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.6 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-21 | 41.7 | -8.8 | -22.0 | 0.32 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.2 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.7 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -19.3 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.5 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.6 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 1006-866 | 53.7 | 3.1 | -0.8 | 0.12 |
| follow_move | early | pin $1-2k | 47-39 | 54.7 | 5.5 | 5.1 | -0.41 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 70-65 | 51.9 | 2.0 | -1.8 | -0.15 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.1 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.6 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.1 | 59.7 | 0.33 |
| money_level | early | <1k bets | 249-168 | 59.7 | 1.0 | -6.2 | -0.24 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 3.2 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.0 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.7 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 203-177 | 53.4 | 4.4 | 7.0 | 0.27 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 149-124 | 54.6 | 4.2 | 6.1 | 0.17 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.7 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.3 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.1 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 68-71 | 48.9 | -0.2 | -7.5 | 0.13 |
| pin_value | early | pin $1-2k | 22-33 | 40.0 | -7.5 | -24.9 | 0.23 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 60-49 | 55.0 | 5.3 | 4.2 | 0.06 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.3 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.1 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 495-528 | 48.4 | -2.0 | -8.4 | 0.44 |
| consensus_gap | early | pin $1-2k | 29-30 | 49.2 | -0.4 | -8.5 | 0.44 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-42 | 40.8 | -9.3 | -18.1 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.1 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.6 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.8 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.2 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.2 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.2 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 18.9 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.7 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.7 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.4 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.6 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.8 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.7 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.7 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -19.9 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -3.2 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 3.6 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.2 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.7 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.3 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.2 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.5 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.8 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.7 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.7 | 97.0 | -0.3 |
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
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.6 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.1 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 79-67 | 54.1 | 0.5 | 1.3 | 1.0 |
| consensus_gap+money_level | early | <1k bets | 64-43 | 59.8 | -3.8 | -7.8 | -0.06 |
| consensus_gap+sharp_gap | early | <1k bets | 45-59 | 43.3 | -7.4 | -9.8 | 0.54 |
| follow_move+money_level | early | <1k bets | 120-56 | 68.2 | 8.3 | 0.9 | 0.0 |
| follow_move+sharp_gap | early | <1k bets | 102-59 | 63.4 | 14.0 | 25.6 | 0.46 |
| money_level+sharp_gap | early | <1k bets | 140-91 | 60.6 | 4.7 | -1.2 | 0.01 |
| follow_move+money_moving | early | <1k bets | 73-49 | 59.8 | 8.7 | 22.8 | 0.41 |
| money_level+money_moving | early | <1k bets | 86-55 | 61.0 | 3.8 | -2.2 | -0.12 |
| money_moving+sharp_gap | early | <1k bets | 92-75 | 55.1 | 6.8 | 16.6 | 0.33 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.6 | -4.6 | 0.59 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 63-76 | 45.3 | 8.1 | 21.1 | 0.46 |
| money_moving+rlm_quiet | early | <1k bets | 23-24 | 48.9 | 9.8 | 54.9 | 0.65 |
| rlm_quiet+sharp_gap | early | <1k bets | 29-27 | 51.8 | 14.3 | 52.1 | 0.28 |
| follow_move+rlm_ratio | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| rlm_quiet+rlm_ratio | early | <1k bets | 26-21 | 55.3 | 18.4 | 69.1 | 0.13 |
| rlm_ratio+sharp_gap | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| pin_move+pin_value | early | <1k bets | 8-15 | 34.8 | -15.5 | -33.6 | 0.23 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.3 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-30 | 47.4 | -0.0 | -11.2 | 0.28 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.4 | -52.3 | -0.45 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.5 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.9 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -17.9 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.8 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.6 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.1 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.4 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -29.0 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.4 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -19.3 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.8 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.2 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.6 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.5 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.6 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.5 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-14 | 58.8 | 19.4 | 91.1 | 1.05 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 7.9 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.5 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.7 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 4.4 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 4.4 | -35.8 | -1.27 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.1 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.6 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.7 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.1 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 1.4 | 6.2 | 0.21 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -17.8 | -20.5 | 0.3 |
| consensus_gap+pin_value | early | pin $1-2k | 10-12 | 45.5 | 1.8 | -16.2 | 0.26 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.1 | 5.0 | -0.46 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| follow_move+sharp_gap | early | pin $1-2k | 9-7 | 56.2 | 1.0 | 11.7 | -0.85 |
| money_level+money_moving | early | pin $1-2k | 9-8 | 52.9 | -7.8 | -22.9 | 0.11 |
| money_level+pin_value | early | pin $1-2k | 2-4 | 33.3 | -18.6 | -37.6 | 0.78 |
| money_moving+pin_value | early | pin $1-2k | 1-4 | 20.0 | -34.8 | -63.3 | 0.94 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -13.8 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -13.8 | 16.0 | -2.38 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -41.0 | -100.0 | 1.25 |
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
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -28.2 | -63.3 | 0.4 |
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
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.1 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.1 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.0 | -100.0 | 0.65 |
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
| consensus_gap+follow_move | early | pin limit <$1k | 7-10 | 41.2 | -10.1 | -23.2 | 0.41 |
| consensus_gap+money_level | early | pin limit <$1k | 6-7 | 46.2 | -8.2 | -19.0 | 0.31 |
| consensus_gap+pin_value | early | pin limit <$1k | 23-23 | 50.0 | 1.2 | -5.9 | 0.31 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 7-4 | 63.6 | 18.0 | 56.6 | 0.91 |
| follow_move+money_level | early | pin limit <$1k | 16-14 | 53.3 | 2.3 | 0.9 | 0.03 |
| follow_move+pin_value | early | pin limit <$1k | 22-17 | 56.4 | 6.9 | 6.8 | -0.26 |
| follow_move+sharp_gap | early | pin limit <$1k | 18-10 | 64.3 | 16.9 | 24.0 | 0.05 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| money_level+rlm_ratio | early | pin limit <$1k | 9-1 | 90.0 | 46.4 | 76.0 | 0.52 |
| pin_value+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.1 | 43.2 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.0 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.6 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.0 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.6 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.1 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.9 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.9 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.4 | 32.0 | -0.1 |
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
| rlm_quiet | close | 1-3k bets | 179-259 | 40.9 | -1.2 | -6.8 |  |
| rlm_quiet | close | 3k+ bets | 85-112 | 43.1 | 0.8 | -6.1 |  |
| rlm_quiet | close | <1k bets | 56-73 | 43.4 | 1.0 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 110-132 | 45.5 | 0.8 | -0.6 |  |
| rlm_quiet | close | pin $2k+ | 95-129 | 42.4 | 4.1 | 5.8 |  |
| rlm_quiet | close | pin limit <$1k | 49-41 | 54.4 | 5.1 | 5.1 |  |
| pin_move | close | 1-3k bets | 370-344 | 51.8 | 2.8 | 1.8 |  |
| pin_move | close | 3k+ bets | 147-168 | 46.7 | -3.3 | -8.4 |  |
| pin_move | close | <1k bets | 89-82 | 52.0 | 2.2 | 8.7 |  |
| pin_move | close | pin $1-2k | 275-264 | 51.0 | 1.4 | 1.6 |  |
| pin_move | close | pin $2k+ | 252-251 | 50.1 | 1.1 | -0.1 |  |
| pin_move | close | pin limit <$1k | 79-82 | 49.1 | -0.8 | -6.2 |  |
| money_delta | close | 1-3k bets | 189-224 | 45.8 | 2.2 | -4.6 |  |
| money_delta | close | 3k+ bets | 89-99 | 47.3 | 3.4 | 0.7 |  |
| money_delta | close | <1k bets | 45-63 | 41.7 | -1.6 | 12.4 |  |
| money_delta | close | pin $1-2k | 118-123 | 49.0 | 3.5 | 6.5 |  |
| money_delta | close | pin $2k+ | 99-129 | 43.4 | 2.6 | -1.7 |  |
| money_delta | close | pin limit <$1k | 42-35 | 54.5 | 5.3 | 4.7 |  |
| pin_rlm | close | 1-3k bets | 93-118 | 44.1 | 2.9 | -3.1 |  |
| pin_rlm | close | 3k+ bets | 42-58 | 42.0 | 0.8 | -5.4 |  |
| pin_rlm | close | <1k bets | 22-26 | 45.8 | 3.4 | 29.1 |  |
| pin_rlm | close | pin $1-2k | 75-80 | 48.4 | 4.2 | 9.4 |  |
| pin_rlm | close | pin $2k+ | 59-97 | 37.8 | 1.7 | -5.7 |  |
| pin_rlm | close | pin limit <$1k | 23-25 | 47.9 | -1.2 | -7.8 |  |
| follow_move | close | 1-3k bets | 543-554 | 49.5 | 0.3 | -4.4 |  |
| follow_move | close | 3k+ bets | 214-232 | 48.0 | -1.6 | -8.5 |  |
| follow_move | close | <1k bets | 170-152 | 52.8 | 2.7 | 0.2 |  |
| follow_move | close | pin $1-2k | 312-305 | 50.6 | 0.9 | -2.1 |  |
| follow_move | close | pin $2k+ | 296-290 | 50.5 | 0.9 | -1.1 |  |
| follow_move | close | pin limit <$1k | 107-99 | 51.9 | 2.0 | -0.9 |  |
| rlm_ratio | close | 1-3k bets | 139-179 | 43.7 | 1.8 | -2.0 |  |
| rlm_ratio | close | 3k+ bets | 51-79 | 39.2 | -2.8 | -16.3 |  |
| rlm_ratio | close | <1k bets | 40-40 | 50.0 | 7.5 | 23.1 |  |
| rlm_ratio | close | pin $1-2k | 95-93 | 50.5 | 6.0 | 11.4 |  |
| rlm_ratio | close | pin $2k+ | 54-88 | 38.0 | 1.4 | -6.3 |  |
| rlm_ratio | close | pin limit <$1k | 39-31 | 55.7 | 6.4 | 7.1 |  |
| money_level | close | 1-3k bets | 700-546 | 56.2 | 1.2 | -4.7 |  |
| money_level | close | 3k+ bets | 270-255 | 51.4 | -3.2 | -10.3 |  |
| money_level | close | <1k bets | 210-145 | 59.2 | 3.4 | -3.7 |  |
| money_level | close | pin $1-2k | 351-343 | 50.6 | -2.8 | -11.0 |  |
| money_level | close | pin $2k+ | 365-302 | 54.7 | -2.1 | -8.8 |  |
| money_level | close | pin limit <$1k | 112-113 | 49.8 | -0.7 | -5.8 |  |
| sharp_gap | close | 1-3k bets | 558-628 | 47.0 | -0.7 | -7.9 |  |
| sharp_gap | close | 3k+ bets | 219-287 | 43.3 | -4.2 | -13.5 |  |
| sharp_gap | close | <1k bets | 171-163 | 51.2 | 2.9 | 3.0 |  |
| sharp_gap | close | pin $1-2k | 313-347 | 47.4 | -0.5 | -3.6 |  |
| sharp_gap | close | pin $2k+ | 282-359 | 44.0 | -2.4 | -9.7 |  |
| sharp_gap | close | pin limit <$1k | 108-105 | 50.7 | 1.0 | -3.1 |  |
| money_moving | close | 1-3k bets | 567-624 | 47.6 | -0.3 | -7.0 |  |
| money_moving | close | 3k+ bets | 223-284 | 44.0 | -3.8 | -13.0 |  |
| money_moving | close | <1k bets | 171-161 | 51.5 | 3.2 | 4.1 |  |
| money_moving | close | pin $1-2k | 317-345 | 47.9 | -0.2 | -3.0 |  |
| money_moving | close | pin $2k+ | 288-354 | 44.9 | -1.7 | -8.5 |  |
| money_moving | close | pin limit <$1k | 112-106 | 51.4 | 1.6 | -1.8 |  |
| pin_value | close | 1-3k bets | 265-225 | 54.1 | 4.7 | 5.8 |  |
| pin_value | close | 3k+ bets | 85-100 | 45.9 | -3.8 | -12.5 |  |
| pin_value | close | <1k bets | 65-59 | 52.4 | 3.5 | 8.4 |  |
| pin_value | close | pin $1-2k | 190-187 | 50.4 | 1.0 | -1.3 |  |
| pin_value | close | pin $2k+ | 137-126 | 52.1 | 3.1 | 4.9 |  |
| pin_value | close | pin limit <$1k | 90-72 | 55.6 | 5.5 | 5.6 |  |
| consensus_gap | close | 1-3k bets | 206-153 | 57.4 | 3.7 | 0.8 |  |
| consensus_gap | close | 3k+ bets | 87-82 | 51.5 | -4.3 | -11.6 |  |
| consensus_gap | close | <1k bets | 64-49 | 56.6 | 3.4 | 6.4 |  |
| consensus_gap | close | pin $1-2k | 96-79 | 54.9 | 1.9 | 10.4 |  |
| consensus_gap | close | pin $2k+ | 137-95 | 59.1 | 1.3 | 2.1 |  |
| consensus_gap | close | pin limit <$1k | 25-21 | 54.3 | 5.1 | 3.3 |  |
| follow_move+pin_move | close | 1-3k bets | 267-261 | 50.6 | 1.6 | -0.7 |  |
| money_delta+money_moving | close | 1-3k bets | 138-186 | 42.6 | 0.5 | -8.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 138-185 | 42.7 | 0.7 | -8.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 551-614 | 47.3 | -0.6 | -7.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 139-72 | 65.9 | 5.8 | 3.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 179-259 | 40.9 | -1.2 | -6.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 92-112 | 45.1 | 2.0 | -0.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 63-46 | 57.8 | 5.4 | 1.8 |  |
| follow_move+money_level | close | 1-3k bets | 278-218 | 56.0 | 1.1 | -3.6 |  |
| money_level+money_moving | close | 1-3k bets | 372-330 | 53.0 | 0.8 | -5.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 364-329 | 52.5 | 0.4 | -5.6 |  |
| consensus_gap+money_moving | close | 1-3k bets | 78-73 | 51.7 | 1.4 | -1.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 54-34 | 61.4 | 10.7 | 21.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 66-54 | 55.0 | 6.4 | 10.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 79-75 | 51.3 | 1.3 | -2.1 |  |
| follow_move+money_moving | close | 1-3k bets | 288-323 | 47.1 | -0.4 | -4.8 |  |
| follow_move+pin_value | close | 1-3k bets | 93-71 | 56.7 | 6.5 | 13.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 288-325 | 47.0 | -0.5 | -5.2 |  |
| money_level+pin_move | close | 1-3k bets | 182-145 | 55.7 | 2.8 | 1.1 |  |
| money_level+pin_value | close | 1-3k bets | 134-110 | 54.9 | 4.6 | 2.4 |  |
| money_moving+pin_move | close | 1-3k bets | 199-193 | 50.8 | 3.3 | 1.3 |  |
| money_moving+pin_value | close | 1-3k bets | 119-107 | 52.7 | 4.0 | 3.1 |  |
| pin_move+pin_value | close | 1-3k bets | 111-99 | 52.9 | 2.7 | -0.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 196-198 | 49.7 | 2.5 | -0.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 118-110 | 51.8 | 3.0 | 1.4 |  |
| follow_move+money_delta | close | 1-3k bets | 101-127 | 44.3 | 0.9 | -7.7 |  |
| money_delta+pin_move | close | 1-3k bets | 71-75 | 48.6 | 5.0 | -3.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 54-92 | 37.0 | -3.9 | -18.7 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 139-179 | 43.7 | 1.8 | -2.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 98-148 | 39.8 | -1.1 | -5.6 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 138-173 | 44.4 | 2.4 | -0.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 78-131 | 37.3 | -2.5 | -8.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 97-151 | 39.1 | -1.9 | -7.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 139-179 | 43.7 | 1.8 | -2.0 |  |
| money_delta+money_level | close | 1-3k bets | 48-38 | 55.8 | 8.8 | 9.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-21 | 32.3 | -6.8 | -32.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 14-14 | 50.0 | 10.1 | 3.2 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 69-100 | 40.8 | -0.3 | -11.8 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-12 | 45.5 | 5.2 | -1.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 29-19 | 60.4 | 14.2 | 17.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 93-113 | 45.1 | 3.8 | -0.8 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 93-118 | 44.1 | 2.9 | -3.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 47-38 | 55.3 | 9.0 | 8.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 15-18 | 45.5 | 5.3 | 5.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 80-89 | 47.3 | 5.6 | 5.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 48-68 | 41.4 | 1.2 | -16.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 90-95 | 48.6 | 6.2 | 5.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 84-83 | 50.3 | 7.2 | 9.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 45-70 | 39.1 | -0.7 | -4.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 80-89 | 47.3 | 5.6 | 5.6 |  |
| money_delta+pin_value | close | 1-3k bets | 41-25 | 62.1 | 15.8 | 27.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 25-24 | 51.0 | 2.5 | 18.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 23-16 | 59.0 | 10.6 | 12.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 22-20 | 52.4 | 6.0 | 0.4 |  |
| money_level+money_moving | close | 3k+ bets | 123-147 | 45.6 | -6.6 | -16.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 118-147 | 44.5 | -7.3 | -16.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 217-281 | 43.6 | -4.0 | -13.0 |  |
| follow_move+money_delta | close | 3k+ bets | 40-57 | 41.2 | -2.3 | -13.3 |  |
| follow_move+money_level | close | 3k+ bets | 97-99 | 49.5 | -6.2 | -16.5 |  |
| follow_move+money_moving | close | 3k+ bets | 111-149 | 42.7 | -5.1 | -16.9 |  |
| follow_move+pin_move | close | 3k+ bets | 113-127 | 47.1 | -2.5 | -8.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 35-46 | 43.2 | 1.9 | -6.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 51-79 | 39.2 | -2.8 | -16.3 |  |
| follow_move+sharp_gap | close | 3k+ bets | 108-149 | 42.0 | -5.3 | -16.5 |  |
| money_delta+money_level | close | 3k+ bets | 18-26 | 40.9 | -5.9 | -18.1 |  |
| money_delta+money_moving | close | 3k+ bets | 69-77 | 47.3 | 4.2 | 2.8 |  |
| money_delta+pin_move | close | 3k+ bets | 28-39 | 41.8 | -4.2 | -8.6 |  |
| money_delta+pin_rlm | close | 3k+ bets | 24-27 | 47.1 | 5.5 | 10.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 26-33 | 44.1 | 3.1 | -4.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 69-77 | 47.3 | 4.2 | 2.8 |  |
| money_level+pin_move | close | 3k+ bets | 57-70 | 44.9 | -10.2 | -21.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 4-10 | 28.6 | -17.7 | -44.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 7-17 | 29.2 | -17.0 | -43.8 |  |
| money_moving+pin_move | close | 3k+ bets | 72-104 | 40.9 | -7.3 | -17.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 41-56 | 42.3 | 1.2 | -4.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 49-78 | 38.6 | -3.4 | -18.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 38-48 | 44.2 | 1.3 | -2.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 32-44 | 42.1 | -0.7 | -12.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 70-105 | 40.0 | -7.9 | -18.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 35-46 | 43.2 | 1.9 | -6.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 42-58 | 42.0 | 0.8 | -5.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 51-79 | 39.2 | -2.8 | -16.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 61-49 | 55.5 | -4.6 | -10.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 37-46 | 44.6 | -8.0 | -18.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-47 | 42.7 | -9.2 | -20.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 85-112 | 43.1 | 0.8 | -6.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 48-63 | 43.2 | 0.5 | -5.8 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 28-37 | 43.1 | 1.8 | -5.9 |  |
| money_level+pin_value | close | 3k+ bets | 35-50 | 41.2 | -9.5 | -22.7 |  |
| money_moving+pin_value | close | 3k+ bets | 40-51 | 44.0 | -5.6 | -15.8 |  |
| pin_value+sharp_gap | close | 3k+ bets | 40-52 | 43.5 | -6.2 | -16.8 |  |
| consensus_gap+follow_move | close | 3k+ bets | 33-29 | 53.2 | -4.1 | -11.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 24-28 | 46.2 | -2.9 | -9.8 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 49-73 | 40.2 | -2.1 | -15.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 50-73 | 40.7 | -1.6 | -13.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 26-37 | 41.3 | 1.3 | -8.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 39-59 | 39.8 | -1.0 | -13.0 |  |
| pin_move+pin_value | close | 3k+ bets | 46-48 | 48.9 | -1.2 | -7.5 |  |
| follow_move+pin_value | close | 3k+ bets | 33-34 | 49.3 | -1.1 | -6.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 11-9 | 55.0 | 12.9 | 16.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 29-27 | 51.8 | -2.8 | -8.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 1.0 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 19-19 | 50.0 | 0.8 | -2.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | -5.6 | -15.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -4.0 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.2 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-10 | 50.0 | 0.8 | -5.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-8 | 50.0 | 0.3 | -4.7 |  |
| consensus_gap+money_level | close | <1k bets | 47-20 | 70.1 | 9.1 | 3.7 |  |
| consensus_gap+money_moving | close | <1k bets | 25-22 | 53.2 | 1.0 | 8.8 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | 0.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 26-23 | 53.1 | 1.0 | 7.2 |  |
| follow_move+pin_move | close | <1k bets | 65-59 | 52.4 | 2.4 | 13.7 |  |
| follow_move+rlm_quiet | close | <1k bets | 56-73 | 43.4 | 1.0 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 110-80 | 57.9 | 4.7 | -1.7 |  |
| money_level+pin_value | close | <1k bets | 33-32 | 50.8 | 0.9 | -4.4 |  |
| money_level+sharp_gap | close | <1k bets | 112-82 | 57.7 | 4.4 | -2.5 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.3 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 167-159 | 51.2 | 3.0 | 4.1 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-21 | 54.3 | 9.3 | 47.9 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.5 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 86-66 | 56.6 | 8.4 | 16.2 |  |
| follow_move+sharp_gap | close | <1k bets | 84-66 | 56.0 | 7.7 | 15.3 |  |
| money_level+pin_move | close | <1k bets | 47-41 | 53.4 | 0.2 | -3.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 35-31 | 53.0 | 11.4 | 34.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 34-30 | 53.1 | 11.4 | 35.7 |  |
| follow_move+money_delta | close | <1k bets | 24-34 | 41.4 | -2.7 | 4.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-21 | 46.2 | 3.2 | 39.3 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 14.1 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 40-40 | 50.0 | 7.5 | 23.1 |  |
| money_delta+money_moving | close | <1k bets | 34-50 | 40.5 | -0.9 | 19.4 |  |
| money_delta+pin_move | close | <1k bets | 9-19 | 32.1 | -12.9 | 8.2 |  |
| money_delta+pin_rlm | close | <1k bets | 8-18 | 30.8 | -10.7 | 9.3 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.9 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 16-23 | 41.0 | 0.2 | 16.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 17-24 | 41.5 | -0.1 | 15.2 |  |
| money_delta+sharp_gap | close | <1k bets | 34-50 | 40.5 | -0.9 | 19.4 |  |
| money_moving+pin_move | close | <1k bets | 45-43 | 51.1 | 3.3 | 19.5 |  |
| money_moving+pin_rlm | close | <1k bets | 22-26 | 45.8 | 3.4 | 29.1 |  |
| money_moving+rlm_ratio | close | <1k bets | 40-40 | 50.0 | 7.5 | 23.1 |  |
| pin_move+pin_rlm | close | <1k bets | 22-20 | 52.4 | 8.3 | 47.5 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.2 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-17 | 51.4 | 7.1 | 55.3 |  |
| pin_move+sharp_gap | close | <1k bets | 45-43 | 51.1 | 3.3 | 19.5 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 13.4 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-12 | 55.6 | 15.5 | 79.9 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 3.2 | 39.3 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-26 | 45.8 | 3.4 | 29.1 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.6 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.9 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 30-28 | 51.7 | 10.8 | 36.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 40-40 | 50.0 | 7.5 | 23.1 |  |
| consensus_gap+follow_move | close | <1k bets | 19-6 | 76.0 | 17.0 | 20.1 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -2.7 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 87-47 | 64.9 | 7.9 | 5.6 |  |
| money_delta+money_level | close | <1k bets | 6-10 | 37.5 | -8.7 | -24.3 |  |
| money_level+pin_rlm | close | <1k bets | 4-7 | 36.4 | -12.5 | -31.3 |  |
| money_level+rlm_ratio | close | <1k bets | 8-9 | 47.1 | 1.3 | -8.8 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 16.7 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.4 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 1.7 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 53.9 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 85-95 | 47.2 | 3.5 | 7.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 85-95 | 47.2 | 3.5 | 7.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 308-338 | 47.7 | -0.3 | -2.8 |  |
| consensus_gap+follow_move | close | pin $1-2k | 39-21 | 65.0 | 10.6 | 13.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 61-44 | 58.1 | 0.9 | -4.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 35-39 | 47.3 | -2.1 | 14.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 35-28 | 55.6 | 3.8 | 8.1 |  |
| consensus_gap+pin_value | close | pin $1-2k | 41-46 | 47.1 | -1.7 | 2.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 35-39 | 47.3 | -2.1 | 14.5 |  |
| follow_move+money_level | close | pin $1-2k | 152-127 | 54.5 | 0.8 | -3.7 |  |
| follow_move+money_moving | close | pin $1-2k | 181-173 | 51.1 | 3.1 | 3.5 |  |
| follow_move+pin_move | close | pin $1-2k | 197-203 | 49.2 | -0.1 | -0.6 |  |
| follow_move+pin_value | close | pin $1-2k | 72-63 | 53.3 | 3.3 | 1.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 182-175 | 51.0 | 2.9 | 3.2 |  |
| money_level+money_moving | close | pin $1-2k | 178-191 | 48.2 | -2.9 | -11.6 |  |
| money_level+pin_move | close | pin $1-2k | 122-125 | 49.4 | -2.9 | -9.3 |  |
| money_level+pin_value | close | pin $1-2k | 97-92 | 51.3 | 1.3 | -4.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 175-192 | 47.7 | -3.3 | -12.2 |  |
| money_moving+pin_move | close | pin $1-2k | 145-146 | 49.8 | 1.5 | 3.1 |  |
| money_moving+pin_value | close | pin $1-2k | 82-79 | 50.9 | 2.1 | 3.8 |  |
| pin_move+pin_value | close | pin $1-2k | 82-85 | 49.1 | -1.2 | -7.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 145-152 | 48.8 | 0.7 | 1.3 |  |
| pin_value+sharp_gap | close | pin $1-2k | 81-78 | 50.9 | 2.1 | 3.9 |  |
| follow_move+money_delta | close | pin $1-2k | 67-76 | 46.9 | 1.3 | -2.2 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 110-132 | 45.5 | 0.8 | -0.6 |  |
| money_delta+pin_move | close | pin $1-2k | 54-51 | 51.4 | 5.6 | 8.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 38-54 | 41.3 | -2.3 | -9.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 77-85 | 47.5 | 1.9 | 7.7 |  |
| follow_move+pin_rlm | close | pin $1-2k | 68-66 | 50.7 | 5.9 | 16.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 95-93 | 50.5 | 6.0 | 11.4 |  |
| pin_move+pin_rlm | close | pin $1-2k | 75-69 | 52.1 | 6.9 | 17.7 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 71-62 | 53.4 | 7.7 | 21.5 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 44-51 | 46.3 | 2.6 | 15.0 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 68-66 | 50.7 | 5.9 | 16.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 75-80 | 48.4 | 4.2 | 9.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 58-67 | 46.4 | 3.1 | 10.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 72-78 | 48.0 | 3.9 | 9.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 95-93 | 50.5 | 6.0 | 11.4 |  |
| money_delta+money_level | close | pin $1-2k | 26-24 | 52.0 | 4.2 | 1.1 |  |
| money_delta+pin_rlm | close | pin $1-2k | 40-44 | 47.6 | 4.6 | 3.7 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 47-53 | 47.0 | 3.4 | 1.4 |  |
| money_level+pin_rlm | close | pin $1-2k | 16-15 | 51.6 | 5.0 | 1.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 25-20 | 55.6 | 8.8 | 7.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 74-75 | 49.7 | 5.2 | 12.4 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 94-89 | 51.4 | 6.7 | 13.4 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 73-78 | 48.3 | 4.3 | 10.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-7 | 53.3 | 10.6 | 4.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-26 | 45.8 | -3.2 | -11.5 |  |
| money_delta+pin_value | close | pin $1-2k | 29-18 | 61.7 | 14.8 | 37.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 10-6 | 62.5 | 22.4 | 129.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 8-4 | 66.7 | 22.9 | 31.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 18-13 | 58.1 | 9.3 | 11.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 19-13 | 59.4 | 10.8 | 13.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-3 | 66.7 | 20.2 | 33.6 |  |
| follow_move+pin_move | close | pin $2k+ | 194-189 | 50.7 | 1.6 | 0.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 94-59 | 61.4 | -1.6 | -5.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 95-129 | 42.4 | 4.1 | 5.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 68-88 | 43.6 | 4.4 | 4.2 |  |
| money_level+money_moving | close | pin $2k+ | 189-196 | 49.1 | -3.4 | -10.7 |  |
| money_level+sharp_gap | close | pin $2k+ | 184-198 | 48.2 | -4.2 | -11.7 |  |
| money_moving+sharp_gap | close | pin $2k+ | 281-352 | 44.4 | -2.0 | -9.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 46-36 | 56.1 | 8.0 | 12.1 |  |
| follow_move+money_level | close | pin $2k+ | 143-115 | 55.4 | -2.8 | -9.2 |  |
| follow_move+money_moving | close | pin $2k+ | 134-170 | 44.1 | -2.2 | -9.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 128-169 | 43.1 | -2.8 | -10.2 |  |
| money_level+pin_move | close | pin $2k+ | 120-92 | 56.6 | 0.6 | -2.2 |  |
| money_moving+pin_move | close | pin $2k+ | 125-147 | 46.0 | -0.4 | -4.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 123-148 | 45.4 | -0.8 | -5.2 |  |
| money_delta+money_level | close | pin $2k+ | 24-23 | 51.1 | 5.7 | 4.3 |  |
| money_delta+money_moving | close | pin $2k+ | 76-110 | 40.9 | 1.6 | -3.7 |  |
| money_delta+sharp_gap | close | pin $2k+ | 76-110 | 40.9 | 1.6 | -3.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 49-54 | 47.6 | -4.9 | -11.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 48-55 | 46.6 | -5.5 | -11.6 |  |
| money_level+pin_value | close | pin $2k+ | 55-57 | 49.1 | -1.6 | -8.6 |  |
| money_moving+pin_value | close | pin $2k+ | 61-67 | 47.7 | -0.7 | -7.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 61-70 | 46.6 | -2.1 | -9.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-15 | 37.5 | -1.9 | -21.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 15-14 | 51.7 | 6.5 | -0.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 59-95 | 38.3 | 2.3 | -4.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 59-97 | 37.8 | 1.7 | -5.7 |  |
| follow_move+money_delta | close | pin $2k+ | 44-66 | 40.0 | -0.2 | -10.2 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 54-88 | 38.0 | 1.4 | -6.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 27-48 | 36.0 | -0.7 | -12.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 54-87 | 38.3 | 1.7 | -5.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 54-88 | 38.0 | 1.4 | -6.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 16-20 | 44.4 | 0.3 | -12.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 44-27 | 62.0 | 2.1 | 1.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 46-31 | 59.7 | 5.6 | 10.3 |  |
| follow_move+pin_value | close | pin $2k+ | 41-28 | 59.4 | 8.8 | 25.8 |  |
| pin_move+pin_value | close | pin $2k+ | 63-55 | 53.4 | 3.4 | 0.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 47-69 | 40.5 | 4.8 | 1.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 47-69 | 40.5 | 4.8 | 1.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-9 | 57.1 | 8.0 | 54.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 46-75 | 38.0 | 2.1 | -3.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 45-75 | 37.5 | 1.4 | -4.4 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 26-48 | 35.1 | -2.0 | -14.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 34-63 | 35.1 | 1.4 | -4.3 |  |
| money_delta+pin_move | close | pin $2k+ | 42-62 | 40.4 | -1.2 | -8.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 30-55 | 35.3 | -0.9 | -11.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 52-69 | 43.0 | 5.7 | 4.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 45-60 | 42.9 | 5.2 | 1.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 33-56 | 37.1 | 3.3 | 0.9 |  |
| consensus_gap+money_delta | close | pin $2k+ | 11-13 | 45.8 | 4.0 | -3.3 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | 0.0 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 24-24 | 50.0 | 3.6 | 4.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-5 | 54.5 | 14.7 | 18.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-5 | 61.5 | 12.9 | 16.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 12-13 | 48.0 | 3.3 | -9.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-7 | 61.1 | 12.1 | 16.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 12-11 | 52.2 | 1.7 | -1.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 13-16 | 44.8 | -3.9 | -14.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 20-17 | 54.1 | 4.5 | 2.5 |  |
| follow_move+money_level | close | pin limit <$1k | 52-52 | 50.0 | -0.4 | -5.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 67-64 | 51.1 | 1.4 | -2.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 36-28 | 56.2 | 6.1 | 6.9 |  |
| money_level+money_moving | close | pin limit <$1k | 59-58 | 50.4 | 0.2 | -4.1 |  |
| money_level+pin_value | close | pin limit <$1k | 50-44 | 53.2 | 2.7 | 0.7 |  |
| money_moving+pin_value | close | pin limit <$1k | 48-38 | 55.8 | 5.9 | 6.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 54-58 | 48.2 | -1.5 | -7.7 |  |
| money_level+pin_move | close | pin limit <$1k | 44-42 | 51.2 | 0.9 | -2.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 107-102 | 51.2 | 1.5 | -2.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 39-35 | 52.7 | 2.6 | 0.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 49-41 | 54.4 | 5.1 | 5.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 46-50 | 47.9 | -1.8 | -8.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 5-3 | 62.5 | 15.2 | 20.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 11-10 | 52.4 | 3.2 | -0.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.8 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.3 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 3.6 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 13-17 | 43.3 | -5.4 | -17.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 20-21 | 48.8 | -0.3 | -6.1 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 18-21 | 46.2 | -2.9 | -11.3 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 39-31 | 55.7 | 6.4 | 7.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 66-63 | 51.2 | 1.4 | -2.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 31-29 | 51.7 | 2.4 | -0.8 |  |
| money_delta+pin_move | close | pin limit <$1k | 12-20 | 37.5 | -11.5 | -28.0 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 10-14 | 41.7 | -7.0 | -19.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 14-7 | 66.7 | 18.1 | 28.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 17-17 | 50.0 | 1.0 | -3.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 31-29 | 51.7 | 2.4 | -0.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 23-25 | 47.9 | -1.2 | -7.8 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 30-22 | 57.7 | 8.5 | 11.3 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 38-30 | 55.9 | 6.6 | 7.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 23-25 | 47.9 | -1.2 | -7.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 20-23 | 46.5 | -2.6 | -10.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 18-22 | 45.0 | -4.1 | -13.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 43-49 | 46.7 | -2.9 | -10.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 9-12 | 42.9 | -5.8 | -17.2 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 18-21 | 46.2 | -2.9 | -11.3 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 23-25 | 47.9 | -1.2 | -7.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 27-19 | 58.7 | 9.6 | 13.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 30-22 | 57.7 | 8.5 | 11.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 39-31 | 55.7 | 6.4 | 7.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 18-6 | 75.0 | 25.4 | 43.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 13-8 | 61.9 | 12.4 | 18.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 9-8 | 52.9 | 3.4 | 1.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 47-40 | 54.0 | 4.2 | 2.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 55-57 | 49.1 | -1.1 | -6.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-7 | 50.0 | 0.5 | -4.3 |  |
| money_delta+money_level | close | pin limit <$1k | 3-12 | 20.0 | -29.5 | -61.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -3.5 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-10 | 44.4 | -5.2 | -14.7 |  |
| rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.2 | 20.8 | 0.61 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.8 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.5 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-23 | 41.0 | -9.7 | -19.0 | 0.15 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.2 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-15 | 40.0 | -10.0 | -23.3 | 0.37 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.4 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 612-543 | 53.0 | 3.2 | 1.6 | 0.07 |
| follow_move | early | pin $1-2k | 20-22 | 47.6 | 2.7 | 0.7 | -0.49 |
| follow_move | early | pin limit <$1k | 23-26 | 46.9 | -2.3 | -8.1 | -0.21 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.2 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.8 | 51.0 | 0.68 |
| money_level | early | <1k bets | 109-79 | 58.0 | 0.1 | -8.4 | -0.34 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.2 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 10.8 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 87-79 | 52.4 | 2.8 | 10.1 | 0.16 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.6 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 16.9 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 71-55 | 56.3 | 7.2 | 22.3 | 0.35 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 35.9 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-32 | 50.0 | 0.2 | -5.6 | 0.13 |
| pin_value | early | pin $1-2k | 9-14 | 39.1 | -10.0 | -26.8 | 0.38 |
| pin_value | early | pin limit <$1k | 24-19 | 55.8 | 5.7 | 5.7 | 0.02 |
| consensus_gap | early | <1k bets | 320-292 | 52.3 | 0.2 | -4.1 | 0.49 |
| consensus_gap | early | pin $1-2k | 17-10 | 63.0 | 9.4 | 14.8 | 0.36 |
| consensus_gap | early | pin limit <$1k | 11-8 | 57.9 | 7.6 | 9.5 | 0.14 |
| follow_move+money_level | early | <1k bets | 44-23 | 65.7 | 7.3 | -2.0 | 0.02 |
| follow_move+sharp_gap | early | <1k bets | 39-32 | 54.9 | 6.8 | 28.1 | 0.42 |
| money_level+sharp_gap | early | <1k bets | 61-44 | 58.1 | 2.6 | -5.1 | -0.17 |
| follow_move+money_moving | early | <1k bets | 32-26 | 55.2 | 6.8 | 36.8 | 0.49 |
| money_level+money_moving | early | <1k bets | 37-21 | 63.8 | 8.3 | 4.9 | 0.13 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | 0.3 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.2 | 20.8 | 0.61 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.2 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.1 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-17 | 43.3 | 4.4 | 63.4 | 0.54 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.2 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 53-34 | 60.9 | 6.4 | 15.4 | 1.11 |
| money_moving+rlm_quiet | early | <1k bets | 14-16 | 46.7 | 5.8 | 69.5 | 0.77 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 16.4 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 46-35 | 56.8 | 9.5 | 38.4 | 0.5 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 12.0 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 23-21 | 52.3 | -3.0 | 2.1 | -0.1 |
| money_level+rlm_ratio | early | <1k bets | 4-7 | 36.4 | -8.5 | -27.4 | 1.05 |
| follow_move+pin_move | early | <1k bets | 7-12 | 36.8 | -10.9 | -20.6 | 0.47 |
| follow_move+money_delta | early | <1k bets | 3-2 | 60.0 | 21.7 | 71.2 | 2.74 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -15.2 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 4-5 | 44.4 | 7.4 | 16.3 | 3.02 |
| money_delta+rlm_ratio | early | <1k bets | 3-2 | 60.0 | 21.7 | 71.2 | 2.74 |
| money_delta+sharp_gap | early | <1k bets | 4-5 | 44.4 | 7.4 | 16.3 | 3.02 |
| follow_move+pin_value | early | <1k bets | 8-7 | 53.3 | 3.3 | 2.1 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 1.6 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 14-7 | 66.7 | 18.4 | 25.1 | 0.07 |
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.2 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.5 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-11 | 38.9 | -11.6 | -25.7 | 0.23 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.2 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 59.8 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -40.7 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.8 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 34.6 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.5 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -30.8 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -30.8 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -27.7 | -63.3 | 0.4 |
| follow_move+rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.8 | 13.4 | 0.03 |
| money_level+money_moving | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -46.5 | 0.23 |
| money_level+pin_value | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 1.7 |
| money_level+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.1 | -43.4 | -0.4 |
| money_moving+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.5 | -100.0 | 1.35 |
| money_moving+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| pin_value+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -61.5 | -100.0 | 1.35 |
| consensus_gap+pin_value | early | pin $1-2k | 5-2 | 71.4 | 24.2 | 32.0 | 0.14 |
| follow_move+money_level | early | pin $1-2k | 1-2 | 33.3 | -28.1 | -35.2 | 0.17 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -56.4 | -100.0 | -0.93 |
| money_level+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 1.5 |
| money_level+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 1.5 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| consensus_gap+follow_move | early | pin $1-2k | 3-1 | 75.0 | 25.0 | 63.6 | 0.45 |
| follow_move+pin_move | early | pin $1-2k | 2-6 | 25.0 | -22.1 | -31.3 | 0.13 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 18.5 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 15.4 | 27.3 | -1.95 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 1-1 | 50.0 | 0.0 | 7.0 | -1.15 |
| follow_move+money_moving | early | pin $1-2k | 0-1 | 0.0 | -69.2 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.9 | 94.3 | -1.0 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 2-1 | 66.7 | 5.2 | 16.7 | 0.3 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -30.8 | -100.0 | -4.3 |
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.6 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.8 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -1.1 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 15.5 | 21.7 | 0.04 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.7 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.5 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.4 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.6 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.3 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.2 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 40.0 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-8 | 42.9 | -8.4 | -17.6 | 0.3 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.5 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.3 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.8 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.1 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.8 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 19.7 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.3 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 59.8 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.3 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 34.8 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -44.0 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.5 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.8 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 0.0 |
