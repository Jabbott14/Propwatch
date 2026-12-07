# CBB scorecard

Generated 2026-12-07 00:42 UTC. 1447 graded games (42 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**684 games before 2026-11-21 (fit) · 763 on or after it (forward).**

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
sample ran **46.8% favourites** (n=1446) and **50.0% overs** (n=1447) and **71.0% moneyline favourites** (n=1301).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=763 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 36-49 | 42.4 | 38.9 | 3.5 | +16.48 | 19.4 | 0.62 | 44.7 | DROP: below break-even |
| pin_move | both | 16-26 | 38.1 | 51.0 | -12.9 | -10.41 | -24.8 | 0.37 | 45.2 | DROP: below break-even |
| money_delta | both | 4-5 | 44.4 | 37.1 | 7.3 | +1.47 | 16.3 | 3.02 | 100.0 | keep collecting (9/30) |
| pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | both | 700-632 | 52.6 | 49.7 | 2.9 | +4.01 | 0.3 | 0.06 | 38.1 | no edge shown yet |
| rlm_ratio | both | 16-21 | 43.2 | 40.2 | 3.1 | +18.09 | 48.9 | 0.47 | 54.1 | no edge shown yet |
| money_level | both | 111-79 | 58.4 | 57.8 | 0.7 | -13.99 | -7.4 | -0.34 | 35.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 88-79 | 52.7 | 49.6 | 3.1 | +17.67 | 10.6 | 0.15 | 43.1 | no edge shown yet |
| money_moving | both | 72-55 | 56.7 | 49.1 | 7.5 | +28.94 | 22.8 | 0.34 | 45.7 | no edge shown yet |
| pin_value | both | 33-33 | 50.0 | 49.7 | 0.3 | -3.71 | -5.6 | 0.14 | 39.4 | no edge shown yet |
| consensus_gap | both | 363-331 | 52.3 | 52.2 | 0.1 | -31.41 | -4.5 | 0.47 | 46.8 | no edge shown yet |
| follow_move+money_level | both | 44-23 | 65.7 | 58.3 | 7.3 | -1.34 | -2.0 | 0.02 | 37.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 39-32 | 54.9 | 48.1 | 6.8 | +19.97 | 28.1 | 0.42 | 43.7 | no edge shown yet |
| money_level+sharp_gap | both | 62-44 | 58.5 | 55.4 | 3.1 | -4.47 | -4.2 | -0.18 | 37.7 | no edge shown yet |
| follow_move+money_moving | both | 32-26 | 55.2 | 48.4 | 6.8 | +21.34 | 36.8 | 0.49 | 43.1 | no edge shown yet |
| money_level+money_moving | both | 38-21 | 64.4 | 55.4 | 9.1 | +3.69 | 6.3 | 0.11 | 40.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 37-22 | 62.7 | 62.4 | 0.3 | -2.88 | -4.9 | -0.39 | 32.2 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 36-49 | 42.4 | 38.9 | 3.5 | +16.48 | 19.4 | 0.62 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-21 | 43.2 | 40.2 | 3.1 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-14 | 46.2 | 38.1 | 8.0 | +21.11 | 81.2 | 0.22 | 46.2 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 13-17 | 43.3 | 39.0 | 4.3 | +19.01 | 63.4 | 0.54 | 46.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 16-21 | 43.2 | 40.2 | 3.1 | +18.09 | 48.9 | 0.47 | 54.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 56-35 | 61.5 | 54.7 | 6.8 | +14.01 | 15.4 | 1.03 | 54.9 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 14-16 | 46.7 | 41.0 | 5.7 | +20.85 | 69.5 | 0.77 | 46.7 | no edge shown yet |
| money_moving+rlm_ratio | both | 11-9 | 55.0 | 38.7 | 16.3 | +24.27 | 121.3 | 1.53 | 65.0 | keep collecting (20/30) |
| money_moving+sharp_gap | both | 47-35 | 57.3 | 47.3 | 10.0 | +31.95 | 39.0 | 0.48 | 47.6 | no edge shown yet |
| consensus_gap+money_moving | both | 15-8 | 65.2 | 53.3 | 11.9 | +10.5 | 45.6 | 1.0 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | both | 23-21 | 52.3 | 55.2 | -3.0 | +0.94 | 2.1 | -0.1 | 38.6 | no edge shown yet |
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
| money_level+pin_move | both | 2-4 | 33.3 | 46.3 | -13.0 | -2.15 | -35.8 | 0.17 | 16.7 | keep collecting (6/30) |
| money_level+pin_value | both | 4-3 | 57.1 | 52.9 | 4.2 | +0.6 | 8.5 | 0.53 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | both | 7-12 | 36.8 | 50.2 | -13.4 | -5.63 | -29.6 | 0.33 | 42.1 | keep collecting (19/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 53.2 | 18.2 | +2.55 | 36.4 | 0.67 | 71.4 | keep collecting (7/30) |
| pin_value+sharp_gap | both | 2-4 | 33.3 | 54.0 | -20.7 | -2.22 | -37.0 | 0.95 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 2-0 | 100.0 | 40.3 | 59.7 | +10.11 | 505.4 | 1.4 | 100.0 | keep collecting (2/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_ratio | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 0-4 | 0.0 | 40.6 | -40.6 | -4.0 | -100.0 | -0.32 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | both | 2-1 | 66.7 | 30.9 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 40.4 | 34.6 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 49.7 | 0.3 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 40.3 | -40.3 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 21-36 | 36.8 | 33.6 | 3.3 | +15.75 | 27.6 | 0.6 | 40.4 | DROP: below break-even |
| rlm_quiet | total | 15-13 | 53.6 | 49.7 | 3.9 | +0.72 | 2.6 | 0.64 | 53.6 | keep collecting (28/30) |
| pin_move | moneyline | 3-6 | 33.3 | 56.4 | -23.0 | -2.27 | -25.2 | 0.71 | 55.6 | keep collecting (9/30) |
| pin_move | spread | 3-9 | 25.0 | 48.6 | -23.6 | -6.32 | -52.6 | 0.25 | 33.3 | keep collecting (12/30) |
| pin_move | total | 10-11 | 47.6 | 50.0 | -2.4 | -1.82 | -8.7 | 0.29 | 47.6 | keep collecting (21/30) |
| money_delta | moneyline | 2-4 | 33.3 | 30.9 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | keep collecting (6/30) |
| money_delta | total | 2-1 | 66.7 | 49.7 | 17.0 | +0.82 | 27.3 | 3.67 | 100.0 | keep collecting (3/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | keep collecting (3/30) |
| follow_move | moneyline | 269-218 | 55.2 | 48.6 | 6.6 | +21.16 | 4.3 | -0.09 | 39.0 | no edge shown yet |
| follow_move | spread | 179-177 | 50.3 | 50.6 | -0.3 | -10.31 | -2.9 | 0.02 | 30.6 | no edge shown yet |
| follow_move | total | 252-237 | 51.5 | 50.0 | 1.5 | -6.84 | -1.4 | 0.24 | 42.7 | no edge shown yet |
| rlm_ratio | moneyline | 8-15 | 34.8 | 34.2 | 0.6 | +16.78 | 73.0 | -0.07 | 39.1 | keep collecting (23/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| rlm_ratio | total | 8-5 | 61.5 | 49.7 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | keep collecting (13/30) |
| money_level | moneyline | 66-42 | 61.1 | 63.5 | -2.3 | -17.85 | -16.5 | -0.42 | 35.2 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 2.0 | 50.0 | keep collecting (2/30) |
| money_level | total | 44-36 | 55.0 | 50.3 | 4.7 | +3.92 | 4.9 | -0.3 | 35.0 | no edge shown yet |
| sharp_gap | moneyline | 47-47 | 50.0 | 49.2 | 0.8 | +12.43 | 13.2 | -0.12 | 42.6 | no edge shown yet |
| sharp_gap | spread | 0-2 | 0.0 | 54.1 | -54.1 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| sharp_gap | total | 41-30 | 57.7 | 50.0 | 7.7 | +7.24 | 10.2 | 0.42 | 42.3 | no edge shown yet |
| money_moving | moneyline | 36-32 | 52.9 | 48.3 | 4.6 | +19.13 | 28.1 | 0.38 | 50.0 | no edge shown yet |
| money_moving | spread | 0-2 | 0.0 | 54.1 | -54.1 | -2.0 | -100.0 | 3.0 | 100.0 | keep collecting (2/30) |
| money_moving | total | 36-21 | 63.2 | 50.0 | 13.2 | +11.81 | 20.7 | 0.19 | 38.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 56.4 | -56.4 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 15-17 | 46.9 | 48.7 | -1.8 | -4.01 | -12.5 | 0.28 | 37.5 | no edge shown yet |
| pin_value | total | 18-13 | 58.1 | 50.1 | 7.9 | +3.3 | 10.6 | -0.26 | 35.5 | no edge shown yet |
| consensus_gap | moneyline | 172-171 | 50.1 | 55.0 | -4.8 | -40.42 | -11.8 | 0.45 | 47.2 | no edge shown yet |
| consensus_gap | spread | 80-58 | 58.0 | 48.7 | 9.2 | +10.94 | 7.9 | 0.33 | 41.3 | no edge shown yet |
| consensus_gap | total | 111-102 | 52.1 | 50.0 | 2.1 | -1.92 | -0.9 | 0.6 | 49.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 31-17 | 64.6 | 65.1 | -0.6 | -3.26 | -6.8 | -0.42 | 35.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 21-36 | 36.8 | 33.6 | 3.3 | +15.75 | 27.6 | 0.6 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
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
| money_level+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 69.1 | -69.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.75 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 38.5 | -18.5 | -2.78 | -55.6 | -0.48 | 40.0 | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 43.6 | -43.6 | -3.0 | -100.0 | -0.93 | 33.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 30.9 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-4 | 33.3 | 30.9 | 2.5 | +0.65 | 10.8 | 2.7 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 30.9 | -30.9 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 30.9 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-1 | 66.7 | 30.9 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 2-1 | 66.7 | 30.9 | 35.8 | +3.65 | 121.7 | 3.57 | 100.0 | keep collecting (3/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 40.4 | 34.6 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 1-3 | 25.0 | 40.4 | -15.4 | -0.45 | -11.3 | 0.25 | 50.0 | keep collecting (4/30) |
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
| pin_move+pin_value | spread | 1-5 | 16.7 | 47.2 | -30.6 | -4.17 | -69.5 | 0.5 | 33.3 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 7-2 | 77.8 | 47.7 | 30.1 | +3.91 | 43.4 | 0.22 | 33.3 | keep collecting (9/30) |
| follow_move+pin_move | spread | 1-4 | 20.0 | 49.2 | -29.2 | -3.06 | -61.1 | 0.0 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 2-3 | 40.0 | 49.2 | -9.2 | -1.26 | -25.2 | 1.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 45.9 | 54.1 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 0-1 | 0.0 | 54.1 | -54.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 17-11 | 60.7 | 50.1 | 10.6 | +4.46 | 15.9 | 0.36 | 50.0 | keep collecting (28/30) |
| follow_move+sharp_gap | total | 20-13 | 60.6 | 49.9 | 10.7 | +5.23 | 15.8 | 0.79 | 54.5 | no edge shown yet |
| money_level+sharp_gap | total | 28-18 | 60.9 | 50.2 | 10.7 | +7.38 | 16.0 | 0.07 | 39.1 | no edge shown yet |
| follow_move+money_moving | total | 14-10 | 58.3 | 49.9 | 8.5 | +2.77 | 11.6 | 0.54 | 45.8 | keep collecting (24/30) |
| money_level+money_moving | total | 19-9 | 67.9 | 50.2 | 17.6 | +8.23 | 29.4 | -0.21 | 35.7 | keep collecting (28/30) |
| follow_move+rlm_quiet | total | 15-13 | 53.6 | 49.7 | 3.9 | +0.72 | 2.6 | 0.64 | 53.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-5 | 61.5 | 49.7 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 49.7 | 12.8 | +1.55 | 19.3 | 0.62 | 62.5 | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 6-5 | 54.5 | 49.7 | 4.9 | +0.45 | 4.1 | 0.91 | 54.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 8-5 | 61.5 | 49.7 | 11.9 | +2.32 | 17.8 | 1.08 | 76.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 6-4 | 60.0 | 49.7 | 10.3 | +1.5 | 15.0 | 0.4 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.64 | 52.7 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 25-11 | 69.4 | 50.0 | 19.4 | +11.73 | 32.6 | 0.22 | 36.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 5-6 | 45.5 | 49.9 | -4.5 | -1.41 | -12.8 | 0.82 | 54.5 | keep collecting (11/30) |
| consensus_gap+follow_move | total | 21-14 | 60.0 | 49.9 | 10.1 | +4.98 | 14.2 | 1.37 | 68.6 | no edge shown yet |
| consensus_gap+money_level | total | 6-5 | 54.5 | 50.3 | 4.3 | +0.38 | 3.4 | -0.27 | 18.2 | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-7 | 41.7 | 50.1 | -8.4 | -2.53 | -21.1 | 0.08 | 33.3 | keep collecting (12/30) |
| follow_move+money_delta | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-1 | 66.7 | 49.7 | 17.0 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 2-1 | 66.7 | 49.7 | 17.0 | +0.82 | 27.3 | 3.67 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.7 | 10.3 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.41 | 21.9 | -0.64 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 7-4 | 63.6 | 50.1 | 13.5 | +2.37 | 21.5 | -0.45 | 36.4 | keep collecting (11/30) |
| money_level+pin_move | total | 1-3 | 25.0 | 50.3 | -25.3 | -2.09 | -52.3 | 0.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 4-2 | 66.7 | 50.2 | 16.4 | +1.6 | 26.6 | 0.33 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | total | 6-6 | 50.0 | 50.1 | -0.1 | -0.46 | -3.8 | 0.08 | 41.7 | keep collecting (12/30) |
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

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 320-442 | 42.0 | 42.3 | -0.3 | -38.92 | -5.1 |  |  | DROP: below break-even |
| pin_move | both | 601-592 | 50.4 | 49.4 | 1.0 | -0.59 | -0.0 |  |  | no edge shown yet |
| money_delta | both | 320-384 | 45.5 | 43.7 | 1.8 | -4.84 | -0.7 |  |  | DROP: below break-even |
| pin_rlm | both | 156-199 | 43.9 | 41.4 | 2.5 | +4.04 | 1.1 |  |  | DROP: below break-even |
| follow_move | both | 923-937 | 49.6 | 49.5 | 0.1 | -87.78 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 229-296 | 43.6 | 42.1 | 1.5 | -8.03 | -1.5 |  |  | DROP: below break-even |
| money_level | both | 1170-945 | 55.3 | 55.0 | 0.3 | -132.63 | -6.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 943-1072 | 46.8 | 47.8 | -1.0 | -150.53 | -7.5 |  |  | DROP: below break-even |
| money_moving | both | 956-1063 | 47.4 | 48.0 | -0.7 | -134.48 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 412-384 | 51.8 | 49.4 | 2.4 | +13.62 | 1.7 |  |  | no edge shown yet |
| consensus_gap | both | 358-284 | 55.8 | 54.0 | 1.7 | -8.67 | -1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 441-448 | 49.6 | 49.3 | 0.3 | -11.53 | -1.3 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 238-312 | 43.3 | 42.3 | 1.0 | -9.14 | -1.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 238-311 | 43.4 | 42.3 | 1.1 | -8.14 | -1.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 930-1048 | 47.0 | 47.9 | -0.8 | -134.8 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 247-140 | 63.8 | 60.1 | 3.7 | -1.02 | -0.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 320-442 | 42.0 | 42.3 | -0.3 | -38.92 | -5.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 165-194 | 46.0 | 43.4 | 2.6 | +16.63 | 4.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 115-80 | 59.0 | 54.7 | 4.3 | +1.03 | 0.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 459-365 | 55.7 | 55.4 | 0.3 | -45.82 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 603-559 | 51.9 | 52.3 | -0.4 | -85.05 | -7.3 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 592-560 | 51.4 | 52.2 | -0.8 | -92.01 | -8.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 140-140 | 50.0 | 51.2 | -1.2 | -12.46 | -4.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 92-69 | 57.1 | 52.6 | 4.6 | +12.96 | 8.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 107-99 | 51.9 | 48.7 | 3.3 | +13.23 | 6.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 140-144 | 49.3 | 50.8 | -1.5 | -15.33 | -5.4 |  |  | no edge shown yet |
| follow_move+money_moving | both | 483-538 | 47.3 | 47.7 | -0.4 | -50.62 | -5.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 148-119 | 55.4 | 50.2 | 5.2 | +22.73 | 8.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 478-540 | 47.0 | 47.6 | -0.6 | -53.42 | -5.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 282-259 | 52.1 | 53.4 | -1.3 | -32.77 | -6.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 199-193 | 50.8 | 50.2 | 0.6 | -20.0 | -5.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 314-339 | 48.1 | 47.8 | 0.3 | -9.39 | -1.4 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 189-184 | 50.7 | 48.9 | 1.8 | +0.73 | 0.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 182-174 | 51.1 | 50.2 | 1.0 | -12.39 | -3.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 309-345 | 47.2 | 47.6 | -0.3 | -17.81 | -2.7 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 187-188 | 49.9 | 49.0 | 0.9 | -5.09 | -1.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 164-218 | 42.9 | 43.6 | -0.7 | -28.75 | -7.5 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 107-132 | 44.8 | 44.5 | 0.3 | -8.35 | -3.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 98-152 | 39.2 | 41.1 | -1.9 | -24.7 | -9.9 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 229-296 | 43.6 | 42.1 | 1.5 | -8.03 | -1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 182-250 | 42.1 | 41.5 | 0.6 | -7.29 | -1.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 226-289 | 43.9 | 42.1 | 1.8 | -4.61 | -0.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 147-216 | 40.5 | 40.4 | 0.1 | -6.3 | -1.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 181-252 | 41.8 | 41.6 | 0.2 | -10.11 | -2.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 229-296 | 43.6 | 42.1 | 1.5 | -8.03 | -1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 71-74 | 49.0 | 46.9 | 2.1 | -4.31 | -3.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 21-34 | 38.2 | 41.6 | -3.5 | -13.13 | -23.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 22-21 | 51.2 | 41.3 | 9.9 | +1.09 | 2.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 111-157 | 41.4 | 41.2 | 0.2 | -17.23 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 17-21 | 44.7 | 42.0 | 2.8 | -3.18 | -8.4 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 36-36 | 50.0 | 46.7 | 3.3 | -1.88 | -2.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 155-192 | 44.7 | 41.5 | 3.1 | +10.09 | 2.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 156-199 | 43.9 | 41.4 | 2.5 | +4.04 | 1.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 61-64 | 48.8 | 46.3 | 2.5 | -6.08 | -4.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 33-32 | 50.8 | 41.1 | 9.7 | +18.0 | 27.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 132-154 | 46.2 | 41.8 | 4.3 | +20.5 | 7.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 79-113 | 41.1 | 40.8 | 0.4 | -12.18 | -6.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 149-160 | 48.2 | 42.9 | 5.3 | +29.59 | 9.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 133-142 | 48.4 | 43.2 | 5.1 | +26.31 | 9.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 86-117 | 42.4 | 40.0 | 2.4 | +13.47 | 6.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 132-154 | 46.2 | 41.8 | 4.3 | +20.5 | 7.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 69-47 | 59.5 | 47.2 | 12.3 | +29.42 | 25.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 47-43 | 52.2 | 49.4 | 2.9 | +9.78 | 10.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 36-26 | 58.1 | 49.0 | 9.1 | +6.82 | 11.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 37-33 | 52.9 | 47.6 | 5.3 | +0.72 | 1.0 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 100-221 | 31.2 | 31.4 | -0.2 | -21.69 | -6.8 |  |  | DROP: below break-even |
| rlm_quiet | spread | 65-60 | 52.0 | 51.8 | 0.2 | +0.46 | 0.4 |  |  | no edge shown yet |
| rlm_quiet | total | 155-161 | 49.1 | 49.7 | -0.6 | -17.69 | -5.6 |  |  | no edge shown yet |
| pin_move | moneyline | 159-160 | 49.8 | 46.9 | 2.9 | +28.31 | 8.9 |  |  | no edge shown yet |
| pin_move | spread | 221-206 | 51.8 | 50.7 | 1.0 | -4.43 | -1.0 |  |  | no edge shown yet |
| pin_move | total | 221-226 | 49.4 | 50.0 | -0.5 | -24.47 | -5.5 |  |  | no edge shown yet |
| money_delta | moneyline | 83-172 | 32.5 | 32.5 | 0.0 | -9.74 | -3.8 |  |  | DROP: below break-even |
| money_delta | spread | 86-91 | 48.6 | 50.4 | -1.8 | -12.72 | -7.2 |  |  | no edge shown yet |
| money_delta | total | 151-121 | 55.5 | 49.7 | 5.8 | +17.61 | 6.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 50-117 | 29.9 | 32.0 | -2.1 | -11.16 | -6.7 |  |  | DROP: below break-even |
| pin_rlm | spread | 26-18 | 59.1 | 50.2 | 8.9 | +5.61 | 12.8 |  |  | no edge shown yet |
| pin_rlm | total | 80-64 | 55.6 | 49.7 | 5.8 | +9.59 | 6.7 |  |  | no edge shown yet |
| follow_move | moneyline | 320-342 | 48.3 | 48.2 | 0.2 | -45.26 | -6.8 |  |  | DROP: below break-even |
| follow_move | spread | 268-262 | 50.6 | 50.7 | -0.1 | -15.52 | -2.9 |  |  | no edge shown yet |
| follow_move | total | 335-333 | 50.1 | 49.9 | 0.2 | -26.99 | -4.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 67-158 | 29.8 | 31.7 | -1.9 | -18.66 | -8.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 33-30 | 52.4 | 50.3 | 2.1 | +0.13 | 0.2 |  |  | no edge shown yet |
| rlm_ratio | total | 129-108 | 54.4 | 49.7 | 4.7 | +10.5 | 4.4 |  |  | no edge shown yet |
| money_level | moneyline | 476-238 | 66.7 | 65.2 | 1.5 | -49.75 | -7.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 326-316 | 50.8 | 49.2 | 1.6 | -22.68 | -3.5 |  |  | no edge shown yet |
| money_level | total | 368-391 | 48.5 | 50.2 | -1.7 | -60.2 | -7.9 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 268-391 | 40.7 | 43.9 | -3.3 | -80.92 | -12.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 310-326 | 48.7 | 49.4 | -0.7 | -46.88 | -7.4 |  |  | DROP: below break-even |
| sharp_gap | total | 365-355 | 50.7 | 50.0 | 0.7 | -22.73 | -3.2 |  |  | no edge shown yet |
| money_moving | moneyline | 276-380 | 42.1 | 44.5 | -2.4 | -67.31 | -10.3 |  |  | DROP: below break-even |
| money_moving | spread | 310-326 | 48.7 | 49.4 | -0.7 | -46.88 | -7.4 |  |  | DROP: below break-even |
| money_moving | total | 370-357 | 50.9 | 50.0 | 0.9 | -20.3 | -2.8 |  |  | no edge shown yet |
| pin_value | moneyline | 19-39 | 32.8 | 40.1 | -7.3 | +11.09 | 19.1 |  |  | DROP: below break-even |
| pin_value | spread | 186-159 | 53.9 | 50.1 | 3.8 | +2.48 | 0.7 |  |  | no edge shown yet |
| pin_value | total | 207-186 | 52.7 | 50.1 | 2.6 | +0.04 | 0.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 198-152 | 56.6 | 57.5 | -1.0 | -17.16 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 69-59 | 53.9 | 49.5 | 4.4 | +0.39 | 0.3 |  |  | no edge shown yet |
| consensus_gap | total | 91-73 | 55.5 | 50.1 | 5.4 | +8.1 | 4.9 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 160-71 | 69.3 | 67.1 | 2.1 | -7.9 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 127-131 | 49.2 | 46.7 | 2.5 | +17.87 | 6.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 100-221 | 31.2 | 31.4 | -0.2 | -21.69 | -6.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 54-80 | 40.3 | 31.4 | 8.9 | +27.91 | 20.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 62-47 | 56.9 | 58.2 | -1.4 | -12.77 | -11.7 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 191-104 | 64.7 | 64.8 | -0.1 | -28.18 | -9.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 260-373 | 41.1 | 43.9 | -2.9 | -66.57 | -10.5 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 141-205 | 40.8 | 43.1 | -2.4 | -29.7 | -8.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 135-206 | 39.6 | 42.7 | -3.1 | -32.45 | -9.5 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 175-123 | 58.7 | 60.3 | -1.5 | -33.94 | -11.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 168-126 | 57.1 | 59.9 | -2.7 | -39.42 | -13.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 67-158 | 29.8 | 31.7 | -1.9 | -18.66 | -8.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 57-136 | 29.5 | 31.1 | -1.5 | -8.34 | -4.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 66-154 | 30.0 | 31.7 | -1.7 | -16.38 | -7.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 51-130 | 28.2 | 30.9 | -2.7 | -8.72 | -4.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 57-136 | 29.5 | 31.1 | -1.5 | -8.2 | -4.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 67-158 | 29.8 | 31.7 | -1.9 | -18.66 | -8.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 64-75 | 46.0 | 52.6 | -6.6 | -14.41 | -10.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 5-22 | 18.5 | 32.3 | -13.8 | -15.52 | -57.5 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 5-15 | 25.0 | 30.9 | -5.9 | -8.04 | -40.2 |  |  | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 64-78 | 45.1 | 51.9 | -6.8 | -16.28 | -11.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 33.0 | 0.3 | -3.94 | -21.9 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 9-13 | 40.9 | 39.6 | 1.3 | -3.66 | -16.6 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | moneyline | 50-112 | 30.9 | 32.1 | -1.2 | -6.16 | -3.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 50-117 | 29.9 | 32.0 | -2.1 | -11.16 | -6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 10-16 | 38.5 | 39.7 | -1.2 | +11.17 | 43.0 |  |  | keep collecting (26/30) |
| money_level+rlm_ratio | moneyline | 12-22 | 35.3 | 36.5 | -1.2 | -8.77 | -25.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 41-23 | 64.1 | 56.0 | 8.1 | +14.08 | 22.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | moneyline | 77-52 | 59.7 | 63.8 | -4.1 | -10.6 | -8.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 12-23 | 34.3 | 33.1 | 1.2 | +8.27 | 23.6 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 47-103 | 31.3 | 33.4 | -2.1 | -21.23 | -14.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 43-85 | 33.6 | 32.1 | 1.5 | +7.65 | 6.0 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 75-161 | 31.8 | 32.2 | -0.4 | -7.14 | -3.0 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 28-52 | 35.0 | 33.3 | 1.7 | -0.53 | -0.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 28-73 | 27.7 | 32.4 | -4.7 | -19.08 | -18.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 35-85 | 29.2 | 31.2 | -2.0 | -15.94 | -13.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 37-95 | 28.0 | 32.3 | -4.3 | -23.32 | -17.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 75-161 | 31.8 | 32.2 | -0.4 | -7.14 | -3.0 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 69-97 | 41.6 | 41.2 | 0.3 | +10.53 | 6.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 43-78 | 35.5 | 32.1 | 3.4 | +14.39 | 11.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 37-66 | 35.9 | 32.4 | 3.6 | +14.27 | 13.8 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 66-101 | 39.5 | 40.5 | -1.0 | +5.89 | 3.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 33-72 | 31.4 | 30.9 | 0.6 | +9.77 | 9.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 43-85 | 33.6 | 32.1 | 1.5 | +7.65 | 6.0 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-5 | 44.4 | 47.9 | -3.4 | +8.32 | 92.4 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 2-3 | 40.0 | 30.9 | 9.1 | +8.98 | 179.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | moneyline | 17-19 | 47.2 | 38.3 | 8.9 | +1.7 | 4.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 6-10 | 37.5 | 59.6 | -22.1 | -6.36 | -39.8 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 6-13 | 31.6 | 45.0 | -13.4 | -7.39 | -38.9 |  |  | keep collecting (19/30) |
| money_delta+pin_value | moneyline | 5-12 | 29.4 | 30.9 | -1.5 | +6.98 | 41.1 |  |  | keep collecting (17/30) |
| money_moving+pin_value | moneyline | 8-20 | 28.6 | 37.7 | -9.1 | +4.63 | 16.5 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | moneyline | 8-22 | 26.7 | 39.8 | -13.1 | +2.63 | 8.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 30.9 | -19.8 | -6.62 | -73.6 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 1-2 | 33.3 | 30.9 | 2.5 | -0.62 | -20.7 |  |  | keep collecting (3/30) |
| follow_move+pin_move | spread | 145-142 | 50.5 | 50.9 | -0.4 | -8.77 | -3.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 310-326 | 48.7 | 49.4 | -0.7 | -46.88 | -7.4 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 65-60 | 52.0 | 51.8 | 0.2 | +0.46 | 0.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 241-244 | 49.7 | 49.1 | 0.6 | -27.4 | -5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 241-244 | 49.7 | 49.1 | 0.6 | -27.4 | -5.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 35-38 | 47.9 | 52.2 | -4.3 | -5.42 | -7.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 49-43 | 53.3 | 49.8 | 3.4 | -0.72 | -0.8 |  |  | no edge shown yet |
| follow_move+money_level | spread | 118-105 | 52.9 | 50.2 | 2.7 | +2.94 | 1.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 125-124 | 50.2 | 50.3 | -0.1 | -10.02 | -4.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 125-124 | 50.2 | 50.3 | -0.1 | -10.02 | -4.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 105-91 | 53.6 | 50.1 | 3.5 | +3.74 | 1.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 110-106 | 50.9 | 50.2 | 0.8 | -7.0 | -3.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 110-106 | 50.9 | 50.2 | 0.8 | -7.0 | -3.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 27-24 | 52.9 | 49.6 | 3.3 | +0.36 | 0.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 53-59 | 47.3 | 50.1 | -2.8 | -10.97 | -9.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 53-59 | 47.3 | 50.1 | -2.8 | -10.97 | -9.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 31-29 | 51.7 | 48.9 | 2.8 | -2.43 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 28-30 | 48.3 | 49.3 | -1.0 | -5.93 | -10.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 28-30 | 48.3 | 49.3 | -1.0 | -5.93 | -10.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 84-75 | 52.8 | 49.2 | 3.6 | -2.59 | -1.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 80-82 | 49.4 | 49.5 | -0.1 | -12.83 | -7.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 80-82 | 49.4 | 49.5 | -0.1 | -12.83 | -7.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 37-41 | 47.4 | 51.2 | -3.7 | -7.0 | -9.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 33-30 | 52.4 | 50.3 | 2.1 | +0.13 | 0.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 11-12 | 47.8 | 50.9 | -3.1 | -1.86 | -8.1 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | spread | 33-30 | 52.4 | 50.3 | 2.1 | +0.13 | 0.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 33-30 | 52.4 | 50.3 | 2.1 | +0.13 | 0.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 57-37 | 60.6 | 50.9 | 9.8 | +13.07 | 13.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 83-69 | 54.6 | 51.0 | 3.6 | +3.33 | 2.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 22-22 | 50.0 | 50.6 | -0.6 | -2.93 | -6.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 17-9 | 65.4 | 50.6 | 14.7 | +5.76 | 22.1 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | spread | 4-2 | 66.7 | 54.1 | 12.5 | +1.51 | 25.2 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | spread | 11-9 | 55.0 | 52.9 | 2.1 | +0.75 | 3.8 |  |  | keep collecting (20/30) |
| money_delta+rlm_quiet | spread | 15-22 | 40.5 | 51.5 | -10.9 | -8.03 | -21.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 20-22 | 47.6 | 51.4 | -3.8 | -3.75 | -8.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 8-7 | 53.3 | 51.4 | 2.0 | +0.24 | 1.6 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | spread | 20-22 | 47.6 | 51.4 | -3.8 | -3.75 | -8.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 7-5 | 58.3 | 51.4 | 7.0 | +1.13 | 9.4 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 29-30 | 49.2 | 50.8 | -1.6 | -3.75 | -6.4 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 28-15 | 65.1 | 50.3 | 14.8 | +9.82 | 22.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_rlm | spread | 26-18 | 59.1 | 50.2 | 8.9 | +5.61 | 12.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 26-18 | 59.1 | 50.2 | 8.9 | +5.61 | 12.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 12-6 | 66.7 | 50.9 | 15.7 | +4.58 | 25.5 |  |  | keep collecting (18/30) |
| pin_rlm+sharp_gap | spread | 26-18 | 59.1 | 50.2 | 8.9 | +5.61 | 12.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 4-1 | 80.0 | 52.5 | 27.5 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | spread | 20-18 | 52.6 | 50.0 | 2.6 | +0.35 | 0.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 23-16 | 59.0 | 49.9 | 9.1 | +4.98 | 12.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 8-3 | 72.7 | 50.4 | 22.4 | +4.03 | 36.7 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | spread | 18-12 | 60.0 | 50.0 | 10.0 | +4.52 | 15.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 12-9 | 57.1 | 51.4 | 5.8 | +2.03 | 9.7 |  |  | keep collecting (21/30) |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 50.5 | 16.2 | +2.48 | 27.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 18-12 | 60.0 | 50.0 | 10.0 | +4.52 | 15.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 13-10 | 56.5 | 49.8 | 6.7 | +1.88 | 8.2 |  |  | keep collecting (23/30) |
| consensus_gap+pin_rlm | spread | 5-4 | 55.6 | 50.5 | 5.1 | +0.34 | 3.7 |  |  | keep collecting (9/30) |
| money_delta+money_moving | total | 110-92 | 54.5 | 49.7 | 4.7 | +8.97 | 4.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 110-91 | 54.7 | 49.7 | 5.0 | +9.97 | 5.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 360-349 | 50.8 | 50.0 | 0.8 | -21.35 | -3.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 155-161 | 49.1 | 49.7 | -0.6 | -17.69 | -5.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 36-24 | 60.0 | 50.0 | 10.0 | +8.04 | 13.4 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 56-40 | 58.3 | 50.3 | 8.0 | +9.31 | 9.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 48-35 | 57.8 | 50.1 | 7.8 | +7.87 | 9.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 29-24 | 54.7 | 50.1 | 4.6 | +1.81 | 3.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 48-40 | 54.5 | 50.1 | 4.5 | +2.78 | 3.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 48-36 | 57.1 | 50.0 | 7.1 | +6.87 | 8.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 150-156 | 49.0 | 50.2 | -1.2 | -20.58 | -6.7 |  |  | no edge shown yet |
| follow_move+money_moving | total | 217-209 | 50.9 | 49.9 | 1.0 | -10.9 | -2.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 169-175 | 49.1 | 49.9 | -0.8 | -20.62 | -6.0 |  |  | no edge shown yet |
| follow_move+pin_value | total | 87-77 | 53.0 | 50.0 | 3.0 | +1.34 | 0.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 218-210 | 50.9 | 49.9 | 1.0 | -10.95 | -2.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 187-192 | 49.3 | 50.2 | -0.8 | -23.7 | -6.3 |  |  | no edge shown yet |
| money_level+pin_move | total | 100-116 | 46.3 | 50.2 | -3.9 | -25.91 | -12.0 |  |  | DROP: below break-even |
| money_level+pin_value | total | 109-108 | 50.2 | 50.3 | -0.0 | -11.05 | -5.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 183-190 | 49.1 | 50.2 | -1.1 | -25.19 | -6.8 |  |  | no edge shown yet |
| money_moving+pin_move | total | 135-136 | 49.8 | 49.9 | -0.1 | -12.92 | -4.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 101-82 | 55.2 | 50.0 | 5.2 | +8.92 | 4.9 |  |  | no edge shown yet |
| pin_move+pin_value | total | 93-92 | 50.3 | 50.0 | 0.3 | -8.33 | -4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 133-138 | 49.1 | 49.9 | -0.8 | -16.7 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 99-84 | 54.1 | 50.0 | 4.1 | +5.1 | 2.8 |  |  | no edge shown yet |
| follow_move+money_delta | total | 80-74 | 51.9 | 49.7 | 2.2 | -0.51 | -0.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 50-50 | 50.0 | 49.7 | 0.3 | -4.07 | -4.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 48-45 | 51.6 | 49.7 | 1.9 | -0.74 | -0.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 76-76 | 50.0 | 49.7 | 0.3 | -5.86 | -3.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 129-108 | 54.4 | 49.7 | 4.7 | +10.5 | 4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 63-50 | 55.8 | 49.7 | 6.0 | +7.95 | 7.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 105-92 | 53.3 | 49.7 | 3.6 | +4.8 | 2.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 127-105 | 54.7 | 49.7 | 5.0 | +11.64 | 5.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 88-79 | 52.7 | 49.7 | 3.0 | +2.18 | 1.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 104-94 | 52.5 | 49.7 | 2.8 | +1.85 | 0.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 129-108 | 54.4 | 49.7 | 4.7 | +10.5 | 4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 14-4 | 77.8 | 49.8 | 28.0 | +8.6 | 47.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | total | 12-10 | 54.5 | 49.7 | 4.8 | +0.88 | 4.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | total | 13-5 | 72.2 | 49.8 | 22.4 | +6.69 | 37.2 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 36-20 | 64.3 | 49.8 | 14.5 | +12.62 | 22.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 34-31 | 52.3 | 49.7 | 2.6 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 27-21 | 56.2 | 49.8 | 6.5 | +3.41 | 7.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 71-57 | 55.5 | 49.7 | 5.8 | +8.33 | 6.5 |  |  | no edge shown yet |
| money_delta+money_level | total | 27-31 | 46.6 | 49.8 | -3.3 | -6.37 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 39-31 | 55.7 | 49.7 | 6.0 | +4.87 | 7.0 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 14-13 | 51.9 | 49.7 | 2.1 | -0.1 | -0.4 |  |  | keep collecting (27/30) |
| money_level+rlm_ratio | total | 29-24 | 54.7 | 49.8 | 4.9 | +2.33 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 79-62 | 56.0 | 49.7 | 6.3 | +10.64 | 7.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 80-64 | 55.6 | 49.7 | 5.8 | +9.59 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 73-60 | 54.9 | 49.7 | 5.2 | +7.07 | 5.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 71-57 | 55.5 | 49.7 | 5.8 | +8.33 | 6.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 80-64 | 55.6 | 49.7 | 5.8 | +9.59 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 47-42 | 52.8 | 49.7 | 3.1 | +1.22 | 1.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 6-5 | 54.5 | 49.7 | 4.8 | +0.42 | 3.8 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 24-19 | 55.8 | 49.7 | 6.1 | +2.76 | 6.4 |  |  | no edge shown yet |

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
| rlm_quiet | both | 66-85 | 43.7 | 37.6 | 6.1 | +27.07 | 17.9 | 0.43 | 44.4 | DROP: below break-even |
| pin_move | both | 21-35 | 37.5 | 50.5 | -13.0 | -15.51 | -27.7 | 0.33 | 46.4 | DROP: below break-even |
| money_delta | both | 14-12 | 53.8 | 40.3 | 13.6 | +5.9 | 22.7 | 0.9 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | both | 1174-1034 | 53.2 | 50.6 | 2.6 | -40.46 | -1.8 | 0.11 | 39.7 | no edge shown yet |
| rlm_ratio | both | 45-38 | 54.2 | 39.5 | 14.7 | +38.63 | 46.5 | 0.44 | 53.0 | no edge shown yet |
| money_level | both | 280-188 | 59.8 | 58.2 | 1.6 | -25.32 | -5.4 | -0.21 | 37.6 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 231-199 | 53.7 | 48.9 | 4.8 | +36.76 | 8.5 | 0.23 | 43.3 | no edge shown yet |
| money_moving | both | 174-135 | 56.3 | 50.3 | 6.0 | +30.13 | 9.8 | 0.16 | 43.4 | no edge shown yet |
| pin_value | both | 83-82 | 50.3 | 49.0 | 1.3 | -8.32 | -5.0 | 0.11 | 38.2 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.9 | -31.9 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 582-621 | 48.4 | 50.3 | -1.9 | -92.87 | -7.7 | 0.44 | 46.1 | DROP: below break-even |
| consensus_gap+money_level | both | 69-50 | 58.0 | 62.8 | -4.8 | -12.59 | -10.6 | -0.03 | 40.3 | no edge shown yet |
| consensus_gap+money_moving | both | 32-31 | 50.8 | 49.4 | 1.4 | +4.07 | 6.5 | 0.52 | 47.6 | no edge shown yet |
| consensus_gap+pin_value | both | 34-35 | 49.3 | 47.1 | 2.1 | -5.43 | -7.9 | 0.29 | 44.9 | no edge shown yet |
| follow_move+rlm_quiet | both | 66-85 | 43.7 | 37.6 | 6.1 | +27.07 | 17.9 | 0.43 | 44.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 45-38 | 54.2 | 39.5 | 14.7 | +38.63 | 46.5 | 0.44 | 53.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 114-69 | 62.3 | 49.2 | 13.1 | +45.28 | 24.7 | 0.39 | 46.4 | !! CHECK: follow_move+sharp_gap early both all sits +13.1 pts from its base (49.2%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 102-60 | 63.0 | 56.7 | 6.2 | +3.82 | 2.4 | -0.07 | 44.4 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 15-12 | 55.6 | 50.4 | 5.1 | +1.41 | 5.2 | 0.43 | 44.4 | keep collecting (27/30) |
| money_moving+pin_value | both | 14-8 | 63.6 | 50.8 | 12.8 | +4.42 | 20.1 | 0.4 | 45.5 | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | both | 28-24 | 53.8 | 37.1 | 16.8 | +35.35 | 68.0 | 0.08 | 48.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 31-30 | 50.8 | 37.6 | 13.2 | +32.08 | 52.6 | 0.22 | 47.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 45-38 | 54.2 | 39.5 | 14.7 | +38.63 | 46.5 | 0.44 | 53.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 159-104 | 60.5 | 55.3 | 5.1 | -0.31 | -0.1 | 0.01 | 41.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 107-82 | 56.6 | 48.1 | 8.6 | +37.95 | 20.1 | 0.32 | 46.0 | no edge shown yet |
| money_delta+money_level | both | 4-5 | 44.4 | 43.3 | 1.1 | -0.63 | -7.0 | 1.39 | 77.8 | keep collecting (9/30) |
| money_delta+money_moving | both | 13-12 | 52.0 | 39.9 | 12.1 | +4.99 | 20.0 | 0.94 | 56.0 | keep collecting (25/30) |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 11-10 | 52.4 | 39.1 | 13.2 | +5.25 | 25.0 | 1.12 | 66.7 | keep collecting (21/30) |
| pin_value+sharp_gap | both | 15-12 | 55.6 | 50.0 | 5.6 | +1.44 | 5.3 | 0.07 | 40.7 | keep collecting (27/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 88-76 | 53.7 | 53.3 | 0.4 | -1.01 | -0.6 | 0.89 | 54.9 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 7-8 | 46.7 | 38.6 | 8.1 | +7.7 | 51.3 | 0.96 | 73.3 | keep collecting (15/30) |
| follow_move+pin_value | both | 28-25 | 52.8 | 49.1 | 3.8 | -0.27 | -0.5 | -0.25 | 26.4 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-5 | 28.6 | 44.0 | -15.4 | -3.26 | -46.5 | -0.54 | 28.6 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 49-66 | 42.6 | 49.6 | -7.0 | -9.35 | -8.1 | 0.51 | 45.2 | DROP: below break-even |
| follow_move+money_level | both | 135-67 | 66.8 | 59.1 | 7.8 | -0.1 | -0.0 | 0.01 | 41.6 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 15-14 | 51.7 | 43.2 | 8.5 | +1.42 | 4.9 | 1.16 | 65.5 | keep collecting (29/30) |
| pin_value+rlm_ratio | both | 3-2 | 60.0 | 45.8 | 14.2 | +0.73 | 14.5 | -1.16 | 40.0 | keep collecting (5/30) |
| follow_move+money_moving | both | 85-54 | 61.2 | 50.9 | 10.3 | +32.14 | 23.1 | 0.38 | 48.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-0 | 100.0 | 49.2 | 50.8 | +3.52 | 88.0 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+money_delta | both | 8-5 | 61.5 | 40.0 | 21.5 | +7.51 | 57.8 | 1.08 | 61.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 4-3 | 57.1 | 34.5 | 22.6 | +5.18 | 74.0 | 0.33 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 25-26 | 49.0 | 39.1 | 9.9 | +25.71 | 50.4 | 0.57 | 45.1 | no edge shown yet |
| money_moving+rlm_ratio | both | 23-16 | 59.0 | 39.8 | 19.1 | +31.93 | 81.9 | 0.88 | 56.4 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 6-4 | 60.0 | 39.5 | 20.5 | +10.2 | 102.0 | 0.83 | 70.0 | keep collecting (10/30) |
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
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.6 | -51.6 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-5 | 28.6 | 44.0 | -15.4 | -3.87 | -55.3 | -0.21 | 28.6 | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-2 | 33.3 | 43.0 | -9.7 | -1.07 | -35.8 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 29.0 | 4.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 5-3 | 62.5 | 36.8 | 25.7 | +6.9 | 86.2 | 2.04 | 87.5 | keep collecting (8/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 39.5 | -39.5 | -2.0 | -100.0 | -1.65 | 50.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 37-60 | 38.1 | 30.7 | 7.4 | +25.65 | 26.4 | 0.33 | 42.3 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 26-23 | 53.1 | 50.0 | 3.1 | +0.77 | 1.6 | 0.73 | 53.1 | no edge shown yet |
| pin_move | moneyline | 5-9 | 35.7 | 53.0 | -17.3 | -4.14 | -29.6 | 0.46 | 57.1 | keep collecting (14/30) |
| pin_move | spread | 4-13 | 23.5 | 49.1 | -25.5 | -9.41 | -55.3 | 0.29 | 35.3 | keep collecting (17/30) |
| pin_move | total | 12-13 | 48.0 | 50.0 | -2.0 | -1.96 | -7.9 | 0.28 | 48.0 | keep collecting (25/30) |
| money_delta | moneyline | 4-8 | 33.3 | 29.0 | 4.4 | +0.99 | 8.2 | 0.62 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.08 | 42.3 | 1.25 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-5 | 16.7 | 36.0 | -19.3 | -4.07 | -67.9 | -0.97 | 50.0 | keep collecting (6/30) |
| follow_move | moneyline | 464-344 | 57.4 | 51.6 | 5.9 | -2.93 | -0.4 | 0.02 | 41.8 | PROMOTE: beats break-even and its own base rate |
| follow_move | spread | 307-317 | 49.2 | 50.1 | -0.9 | -32.52 | -5.2 | 0.02 | 32.2 | DROP: below break-even |
| follow_move | total | 403-373 | 51.9 | 50.0 | 1.9 | -5.02 | -0.6 | 0.28 | 43.4 | no edge shown yet |
| rlm_ratio | moneyline | 21-25 | 45.7 | 30.8 | 14.8 | +29.49 | 64.1 | 0.19 | 50.0 | no edge shown yet |
| rlm_ratio | spread | 3-3 | 50.0 | 52.1 | -2.1 | -0.16 | -2.7 | 0.33 | 16.7 | keep collecting (6/30) |
| rlm_ratio | total | 21-10 | 67.7 | 50.0 | 17.8 | +9.3 | 30.0 | 0.84 | 64.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 162-81 | 66.7 | 66.0 | 0.7 | -25.36 | -10.4 | -0.32 | 40.3 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-18 | 50.0 | 48.9 | 1.1 | -1.75 | -4.8 | 0.94 | 50.0 | no edge shown yet |
| money_level | total | 100-89 | 52.9 | 50.0 | 2.9 | +1.79 | 0.9 | -0.29 | 31.7 | no edge shown yet |
| sharp_gap | moneyline | 108-108 | 50.0 | 47.9 | 2.1 | +16.02 | 7.4 | 0.13 | 46.8 | no edge shown yet |
| sharp_gap | spread | 20-16 | 55.6 | 49.8 | 5.7 | +2.0 | 5.6 | 0.78 | 41.7 | no edge shown yet |
| sharp_gap | total | 103-75 | 57.9 | 50.0 | 7.9 | +18.73 | 10.5 | 0.25 | 39.3 | no edge shown yet |
| money_moving | moneyline | 80-73 | 52.3 | 50.7 | 1.6 | +6.73 | 4.4 | 0.09 | 48.4 | no edge shown yet |
| money_moving | spread | 18-7 | 72.0 | 49.1 | 22.9 | +9.18 | 36.7 | 0.52 | 48.0 | keep collecting (25/30) |
| money_moving | total | 76-55 | 58.0 | 50.0 | 8.0 | +14.22 | 10.9 | 0.18 | 36.6 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 40.4 | -22.3 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 40-37 | 51.9 | 49.1 | 2.8 | -2.03 | -2.6 | 0.26 | 37.7 | no edge shown yet |
| pin_value | total | 41-36 | 53.2 | 50.0 | 3.2 | +1.01 | 1.3 | -0.12 | 35.1 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 53.2 | -19.8 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 261-335 | 43.8 | 51.1 | -7.3 | -91.02 | -15.3 | 0.32 | 45.1 | DROP: below break-even |
| consensus_gap | spread | 144-119 | 54.8 | 48.9 | 5.8 | +5.85 | 2.2 | 0.34 | 40.7 | no edge shown yet |
| consensus_gap | total | 177-167 | 51.5 | 50.0 | 1.5 | -7.7 | -2.2 | 0.72 | 51.7 | no edge shown yet |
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
| follow_move+rlm_ratio | moneyline | 21-25 | 45.7 | 30.8 | 14.8 | +29.49 | 64.1 | 0.19 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 16-18 | 47.1 | 30.2 | 16.8 | +30.4 | 89.4 | -0.09 | 44.1 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 16-22 | 42.1 | 30.1 | 12.0 | +26.4 | 69.5 | -0.04 | 44.7 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 21-25 | 45.7 | 30.8 | 14.8 | +29.49 | 64.1 | 0.19 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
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
| consensus_gap+money_level | spread | 5-6 | 45.5 | 46.8 | -1.4 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 46.8 | 36.5 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 18-10 | 64.3 | 48.2 | 16.1 | +5.34 | 19.1 | 0.39 | 42.9 | keep collecting (28/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.4 | 10.6 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 52.1 | -2.1 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-7 | 58.8 | 48.7 | 10.1 | +2.09 | 12.3 | 0.88 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | spread | 10-6 | 62.5 | 48.4 | 14.1 | +3.12 | 19.5 | 1.19 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 48.6 | -5.8 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.6 | +0.41 | 5.8 | 0.57 | 57.1 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 52.1 | -2.1 | -0.16 | -2.7 | 0.33 | 16.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-12 | 53.8 | 49.0 | 4.8 | +0.62 | 2.4 | 1.15 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 10-5 | 66.7 | 49.4 | 17.3 | +4.04 | 26.9 | 0.87 | 53.3 | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.26 | -6.5 | 0.75 | 75.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 11-14 | 44.0 | 48.1 | -4.1 | -4.46 | -17.8 | 0.96 | 48.0 | keep collecting (25/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 46.8 | 15.7 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 12-10 | 54.5 | 48.3 | 6.3 | +0.98 | 4.5 | 0.82 | 45.5 | keep collecting (22/30) |
| follow_move+pin_value | spread | 13-10 | 56.5 | 48.8 | 7.8 | +1.36 | 5.9 | 0.13 | 26.1 | keep collecting (23/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-3 | 75.0 | 47.9 | 27.1 | +5.22 | 43.5 | 0.75 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 46.8 | 53.2 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-2 | 50.0 | 53.2 | -3.2 | -0.07 | -1.7 | 1.25 | 25.0 | keep collecting (4/30) |
| money_moving+rlm_ratio | spread | 2-1 | 66.7 | 51.1 | 15.6 | +0.86 | 28.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 48.1 | -28.1 | -6.26 | -62.6 | 0.4 | 30.0 | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 48.4 | -23.4 | -2.17 | -54.2 | 0.25 | 25.0 | keep collecting (4/30) |
| follow_move+pin_move | spread | 2-6 | 25.0 | 48.4 | -23.4 | -4.15 | -51.8 | 0.12 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 1-0 | 100.0 | 46.8 | 53.2 | +0.94 | 94.3 | -1.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 26-23 | 53.1 | 50.0 | 3.1 | +0.77 | 1.6 | 0.73 | 53.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 43-30 | 58.9 | 50.0 | 8.9 | +9.16 | 12.5 | -0.12 | 35.6 | no edge shown yet |
| money_level+sharp_gap | total | 65-48 | 57.5 | 50.0 | 7.5 | +11.02 | 9.8 | -0.03 | 35.4 | no edge shown yet |
| money_moving+sharp_gap | total | 53-30 | 63.9 | 50.0 | 13.9 | +18.23 | 22.0 | 0.24 | 36.1 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 12-7 | 63.2 | 50.0 | 13.2 | +3.83 | 20.2 | 0.26 | 31.6 | keep collecting (19/30) |
| money_moving+pin_value | total | 10-4 | 71.4 | 50.0 | 21.4 | +5.02 | 35.8 | 0.21 | 35.7 | keep collecting (14/30) |
| pin_value+sharp_gap | total | 13-8 | 61.9 | 50.0 | 11.9 | +3.7 | 17.6 | 0.1 | 33.3 | keep collecting (21/30) |
| follow_move+money_level | total | 39-30 | 56.5 | 50.0 | 6.5 | +5.41 | 7.8 | 0.23 | 43.5 | no edge shown yet |
| follow_move+pin_value | total | 14-13 | 51.9 | 50.0 | 1.8 | -0.35 | -1.3 | -0.44 | 25.9 | keep collecting (27/30) |
| follow_move+rlm_ratio | total | 21-10 | 67.7 | 50.0 | 17.8 | +9.3 | 30.0 | 0.84 | 64.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 49-27 | 64.5 | 50.0 | 14.5 | +17.64 | 23.2 | 0.59 | 48.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 8-5 | 61.5 | 50.0 | 11.6 | +2.4 | 18.5 | 1.31 | 76.9 | keep collecting (13/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.2 | -0.25 | 50.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 21-10 | 67.7 | 50.0 | 17.8 | +9.3 | 30.0 | 0.84 | 64.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 30-24 | 55.6 | 50.0 | 5.6 | +3.42 | 6.3 | 0.56 | 48.1 | no edge shown yet |
| consensus_gap+money_level | total | 10-8 | 55.6 | 50.0 | 5.5 | +0.9 | 5.0 | -0.33 | 16.7 | keep collecting (18/30) |
| consensus_gap+money_moving | total | 9-3 | 75.0 | 50.0 | 25.0 | +5.07 | 42.3 | 0.17 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_value | total | 14-18 | 43.8 | 50.0 | -6.3 | -5.47 | -17.1 | 0.16 | 43.8 | no edge shown yet |
| consensus_gap+sharp_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.11 | -13.0 | 0.0 | 29.2 | keep collecting (24/30) |
| money_moving+rlm_ratio | total | 10-5 | 66.7 | 50.0 | 16.7 | +4.22 | 28.1 | 0.67 | 60.0 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 33-22 | 60.0 | 50.0 | 10.0 | +7.85 | 14.3 | 1.4 | 67.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-3 | 50.0 | 50.0 | 0.0 | -0.31 | -5.2 | 1.33 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | total | 8-3 | 72.7 | 50.0 | 22.7 | +4.17 | 37.9 | 1.36 | 45.5 | keep collecting (11/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-2 | 77.8 | 50.0 | 27.8 | +4.26 | 47.4 | 1.67 | 55.6 | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 10-7 | 58.8 | 50.0 | 8.9 | +2.13 | 12.5 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.0 | -16.7 | -1.09 | -36.4 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 11-5 | 68.8 | 50.0 | 18.8 | +5.04 | 31.5 | 0.62 | 62.5 | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 14-7 | 66.7 | 50.0 | 16.7 | +5.77 | 27.5 | 0.86 | 57.1 | keep collecting (21/30) |
| follow_move+pin_move | total | 7-6 | 53.8 | 50.0 | 3.9 | +0.45 | 3.5 | 0.85 | 61.5 | keep collecting (13/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | total | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 60.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.68 | 53.6 | 0.4 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | total | 1-4 | 20.0 | 50.0 | -30.0 | -3.09 | -61.8 | 0.4 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | total | 6-7 | 46.2 | 50.0 | -3.9 | -1.46 | -11.2 | 0.08 | 38.5 | keep collecting (13/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 1.0 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 50.0 | -16.6 | -1.09 | -36.4 | 1.67 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.05 | -2.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 502-698 | 41.8 | 42.0 | -0.2 | -72.83 | -6.1 |  |  | DROP: below break-even |
| pin_move | both | 1097-1092 | 50.1 | 49.6 | 0.5 | -34.09 | -1.6 |  |  | DROP: below break-even |
| money_delta | both | 636-806 | 44.1 | 43.9 | 0.2 | -62.01 | -4.3 |  |  | DROP: below break-even |
| pin_rlm | both | 296-360 | 45.1 | 41.7 | 3.4 | +31.32 | 4.8 |  |  | DROP: below break-even |
| follow_move | both | 1779-1700 | 51.1 | 50.5 | 0.7 | -177.38 | -5.1 |  |  | no edge shown yet |
| rlm_ratio | both | 429-521 | 45.2 | 43.0 | 2.1 | -6.88 | -0.7 |  |  | DROP: below break-even |
| money_level | both | 2252-1749 | 56.3 | 55.2 | 1.1 | -199.46 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1788-2047 | 46.6 | 47.6 | -1.0 | -269.12 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 1802-2038 | 46.9 | 47.9 | -1.0 | -260.68 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 767-744 | 50.8 | 48.7 | 2.1 | +17.38 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 51.1 | 15.6 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 688-732 | 48.5 | 50.6 | -2.1 | -96.28 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 242-207 | 53.9 | 52.8 | 1.1 | -14.2 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 287-381 | 43.0 | 47.5 | -4.6 | -44.26 | -6.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 173-154 | 52.9 | 51.7 | 1.2 | +14.07 | 4.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 40-61 | 39.6 | 39.4 | 0.2 | +5.85 | 5.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 242-246 | 49.6 | 47.0 | 2.6 | +18.58 | 3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 47-64 | 42.3 | 40.6 | 1.7 | -0.58 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 286-389 | 42.4 | 47.1 | -4.7 | -48.12 | -7.1 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 940-1024 | 47.9 | 48.4 | -0.5 | -116.94 | -6.0 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 798-804 | 49.8 | 49.6 | 0.2 | -44.27 | -2.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 240-268 | 47.2 | 42.8 | 4.5 | +25.07 | 4.9 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 273-240 | 53.2 | 49.5 | 3.7 | +13.08 | 2.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 429-521 | 45.2 | 43.0 | 2.1 | -6.88 | -0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 940-1023 | 47.9 | 48.2 | -0.3 | -109.63 | -5.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 613-670 | 47.8 | 48.1 | -0.4 | -37.37 | -2.9 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 289-349 | 45.3 | 41.8 | 3.5 | +35.41 | 5.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 346-370 | 48.3 | 48.1 | 0.3 | -14.4 | -2.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 418-507 | 45.2 | 43.1 | 2.1 | -4.38 | -0.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1741-1985 | 46.7 | 47.7 | -1.0 | -245.02 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 278-294 | 48.6 | 43.5 | 5.1 | +51.09 | 8.9 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 339-331 | 50.6 | 49.6 | 1.0 | -18.39 | -2.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 249-255 | 49.4 | 44.3 | 5.1 | +38.56 | 7.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 615-677 | 47.6 | 48.0 | -0.4 | -40.55 | -3.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 77-75 | 50.7 | 46.7 | 3.9 | +12.31 | 8.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 240-268 | 47.2 | 42.8 | 4.5 | +25.07 | 4.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 296-360 | 45.1 | 41.7 | 3.4 | +31.32 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 74-59 | 55.6 | 48.8 | 6.8 | +8.56 | 6.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 346-375 | 48.0 | 48.1 | -0.1 | -19.42 | -2.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 429-521 | 45.2 | 43.0 | 2.1 | -6.88 | -0.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 315-394 | 44.4 | 44.6 | -0.1 | -51.21 | -7.2 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1199-1090 | 52.4 | 52.3 | 0.1 | -131.36 | -5.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1179-1082 | 52.1 | 52.1 | 0.0 | -130.86 | -5.8 |  |  | no edge shown yet |
| follow_move+money_level | both | 1023-766 | 57.2 | 55.8 | 1.4 | -90.41 | -5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 156-145 | 51.8 | 47.4 | 4.4 | +4.6 | 1.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 449-305 | 59.5 | 59.1 | 0.4 | -24.6 | -3.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 575-528 | 52.1 | 53.2 | -1.0 | -61.54 | -5.6 |  |  | no edge shown yet |
| money_level+pin_value | both | 373-352 | 51.4 | 49.9 | 1.5 | -27.74 | -3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 40-81 | 33.1 | 39.1 | -6.0 | -22.2 | -18.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 502-698 | 41.8 | 42.0 | -0.2 | -72.83 | -6.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 279-401 | 41.0 | 41.5 | -0.5 | -30.83 | -4.5 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 464-642 | 42.0 | 42.4 | -0.5 | -57.31 | -5.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 74-141 | 34.4 | 38.7 | -4.3 | -12.67 | -5.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 188-185 | 50.4 | 47.0 | 3.4 | +7.28 | 2.0 |  |  | no edge shown yet |
| money_delta+pin_value | both | 137-119 | 53.5 | 47.2 | 6.4 | +22.85 | 8.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 461-636 | 42.0 | 42.4 | -0.4 | -54.48 | -5.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 226-338 | 40.1 | 40.2 | -0.1 | -17.94 | -3.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 272-396 | 40.7 | 41.4 | -0.7 | -30.93 | -4.6 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 147-239 | 38.1 | 41.4 | -3.3 | -55.49 | -14.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 253-302 | 45.6 | 43.5 | 2.1 | +10.38 | 1.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 128-181 | 41.4 | 40.0 | 1.4 | +2.98 | 1.0 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 51.1 | 15.6 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 225-271 | 45.4 | 45.5 | -0.1 | -18.28 | -3.7 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 99-80 | 55.3 | 46.8 | 8.5 | +16.36 | 9.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 161-208 | 43.6 | 41.4 | 2.2 | -0.74 | -0.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 221-273 | 44.7 | 42.7 | 2.0 | -17.33 | -3.5 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 71-79 | 47.3 | 48.5 | -1.2 | -3.8 | -2.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 152-331 | 31.5 | 29.6 | 1.9 | -29.15 | -6.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 110-104 | 51.4 | 51.2 | 0.2 | -1.87 | -0.9 |  |  | no edge shown yet |
| rlm_quiet | total | 240-263 | 47.7 | 50.0 | -2.3 | -41.82 | -8.3 |  |  | DROP: below break-even |
| pin_move | moneyline | 262-263 | 49.9 | 47.7 | 2.2 | +33.3 | 6.3 |  |  | no edge shown yet |
| pin_move | spread | 415-414 | 50.1 | 50.4 | -0.3 | -35.58 | -4.3 |  |  | no edge shown yet |
| pin_move | total | 420-415 | 50.3 | 50.0 | 0.3 | -31.81 | -3.8 |  |  | no edge shown yet |
| money_delta | moneyline | 132-337 | 28.1 | 30.6 | -2.4 | -53.66 | -11.4 |  |  | DROP: below break-even |
| money_delta | spread | 208-216 | 49.1 | 50.8 | -1.7 | -26.63 | -6.3 |  |  | no edge shown yet |
| money_delta | total | 296-253 | 53.9 | 50.0 | 3.9 | +18.28 | 3.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 88-191 | 31.5 | 30.3 | 1.2 | +9.81 | 3.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 51-41 | 55.4 | 50.8 | 4.7 | +5.4 | 5.9 |  |  | no edge shown yet |
| pin_rlm | total | 157-128 | 55.1 | 50.0 | 5.1 | +16.11 | 5.7 |  |  | no edge shown yet |
| follow_move | moneyline | 633-547 | 53.6 | 51.4 | 2.3 | -71.11 | -6.0 |  |  | no edge shown yet |
| follow_move | spread | 515-523 | 49.6 | 50.0 | -0.3 | -52.27 | -5.0 |  |  | DROP: below break-even |
| follow_move | total | 631-630 | 50.0 | 50.0 | 0.0 | -54.0 | -4.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 104-238 | 30.4 | 30.6 | -0.2 | -21.44 | -6.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 74-73 | 50.3 | 50.2 | 0.1 | -5.63 | -3.8 |  |  | no edge shown yet |
| rlm_ratio | total | 251-210 | 54.4 | 50.0 | 4.5 | +20.19 | 4.4 |  |  | no edge shown yet |
| money_level | moneyline | 892-395 | 69.3 | 66.9 | 2.4 | -72.54 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 641-642 | 50.0 | 49.2 | 0.8 | -64.52 | -5.0 |  |  | DROP: below break-even |
| money_level | total | 719-712 | 50.2 | 50.0 | 0.2 | -62.4 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 469-717 | 39.5 | 42.9 | -3.4 | -135.07 | -11.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 633-636 | 49.9 | 49.5 | 0.4 | -65.43 | -5.2 |  |  | DROP: below break-even |
| sharp_gap | total | 686-694 | 49.7 | 50.0 | -0.3 | -68.61 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 485-696 | 41.1 | 43.7 | -2.6 | -112.41 | -9.5 |  |  | DROP: below break-even |
| money_moving | spread | 630-639 | 49.6 | 49.5 | 0.2 | -71.3 | -5.6 |  |  | DROP: below break-even |
| money_moving | total | 687-703 | 49.4 | 50.0 | -0.6 | -76.96 | -5.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 37-93 | 28.5 | 35.4 | -7.0 | +21.96 | 16.9 |  |  | DROP: below break-even |
| pin_value | spread | 345-307 | 52.9 | 49.8 | 3.1 | -6.79 | -1.0 |  |  | no edge shown yet |
| pin_value | total | 385-344 | 52.8 | 50.0 | 2.8 | +2.21 | 0.3 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 53.2 | 46.8 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 338-424 | 44.4 | 51.3 | -7.0 | -94.5 | -12.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 154-134 | 53.5 | 49.2 | 4.2 | -2.15 | -0.7 |  |  | no edge shown yet |
| consensus_gap | total | 196-174 | 53.0 | 50.0 | 3.0 | +0.37 | 0.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 320-206 | 60.8 | 61.5 | -0.7 | -40.64 | -7.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 304-207 | 59.5 | 61.1 | -1.6 | -45.74 | -9.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 447-675 | 39.8 | 42.9 | -3.1 | -107.96 | -9.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 114-114 | 50.0 | 55.9 | -5.9 | -33.2 | -14.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-58 | 17.1 | 30.8 | -13.6 | -24.16 | -34.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 152-331 | 31.5 | 29.6 | 1.9 | -29.15 | -6.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 255-136 | 65.2 | 68.1 | -2.9 | -24.67 | -6.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 119-228 | 34.3 | 45.7 | -11.4 | -38.16 | -11.0 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 436-183 | 70.4 | 67.4 | 3.0 | -39.92 | -6.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 242-314 | 43.5 | 44.7 | -1.2 | -42.35 | -7.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 121-309 | 28.1 | 30.2 | -2.1 | -37.03 | -8.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 119-308 | 27.9 | 30.3 | -2.4 | -38.22 | -9.0 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 117-236 | 33.1 | 44.8 | -11.7 | -42.9 | -12.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 233-314 | 42.6 | 44.0 | -1.4 | -44.52 | -8.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 80-203 | 28.3 | 29.4 | -1.2 | -14.26 | -5.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 81-204 | 28.4 | 29.4 | -1.0 | -15.66 | -5.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 69-59 | 53.9 | 54.6 | -0.7 | +18.01 | 14.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 16-41 | 28.1 | 31.2 | -3.1 | +4.71 | 8.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-45 | 16.7 | 30.5 | -13.9 | -15.08 | -27.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 210-199 | 51.3 | 48.2 | 3.1 | +23.22 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 67-125 | 34.9 | 30.7 | 4.2 | +9.12 | 4.7 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 104-238 | 30.4 | 30.6 | -0.2 | -21.44 | -6.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 115-161 | 41.7 | 41.5 | 0.2 | +19.23 | 7.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 87-184 | 32.1 | 30.4 | 1.7 | +15.41 | 5.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 102-230 | 30.7 | 30.6 | 0.1 | -16.56 | -5.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 70-125 | 35.9 | 30.5 | 5.4 | +29.57 | 15.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 77-113 | 40.5 | 29.9 | 10.7 | +36.78 | 19.4 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 58-97 | 37.4 | 31.1 | 6.3 | +21.54 | 13.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 112-166 | 40.3 | 40.8 | -0.5 | +13.4 | 4.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 47-105 | 30.9 | 29.5 | 1.4 | +4.58 | 3.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 67-125 | 34.9 | 30.7 | 4.2 | +9.12 | 4.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 88-191 | 31.5 | 30.3 | 1.2 | +9.81 | 3.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 74-195 | 27.5 | 29.3 | -1.8 | -14.64 | -5.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 104-238 | 30.4 | 30.6 | -0.2 | -21.44 | -6.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 23-104 | 18.1 | 30.6 | -12.5 | -20.34 | -16.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 23-61 | 27.4 | 34.0 | -6.6 | +12.55 | 14.9 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 44-87 | 33.6 | 31.9 | 1.7 | +0.31 | 0.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 50-117 | 29.9 | 30.7 | -0.8 | -11.45 | -6.9 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 7-30 | 18.9 | 29.0 | -10.1 | -4.2 | -11.4 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 18-53 | 25.4 | 33.7 | -8.4 | +13.07 | 18.4 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 12-22 | 35.3 | 40.1 | -4.8 | -0.12 | -0.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 6-19 | 24.0 | 29.0 | -5.0 | +4.45 | 17.8 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | moneyline | 18-57 | 24.0 | 34.6 | -10.6 | +9.07 | 12.1 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 70-150 | 31.8 | 32.0 | -0.2 | -31.32 | -14.2 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 31-42 | 42.5 | 34.7 | 7.7 | +7.81 | 10.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 58-133 | 30.4 | 31.2 | -0.8 | -26.32 | -13.8 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 144-94 | 60.5 | 65.2 | -4.7 | -17.37 | -7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 20-22 | 47.6 | 36.0 | 11.6 | +2.11 | 5.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 25-33 | 43.1 | 37.0 | 6.2 | -2.67 | -4.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 50-120 | 29.4 | 30.0 | -0.6 | -25.89 | -15.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 11-12 | 47.8 | 61.9 | -14.1 | -5.68 | -24.7 |  |  | keep collecting (23/30) |
| follow_move+pin_value | moneyline | 6-12 | 33.3 | 40.7 | -7.3 | +3.52 | 19.6 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | moneyline | 3-9 | 25.0 | 29.0 | -4.0 | +4.5 | 37.5 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 2-5 | 28.6 | 29.0 | -0.4 | -2.1 | -30.0 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 51-36 | 58.6 | 48.7 | 9.9 | +7.66 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 75-72 | 51.0 | 48.9 | 2.1 | -7.9 | -5.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 46-50 | 47.9 | 49.6 | -1.7 | -10.49 | -10.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 8-7 | 53.3 | 50.2 | 3.1 | -0.15 | -1.0 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 109-88 | 55.3 | 49.3 | 6.1 | +5.23 | 2.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 8-5 | 61.5 | 50.7 | 10.8 | +1.77 | 13.6 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 74-72 | 50.7 | 49.1 | 1.6 | -8.79 | -6.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 282-284 | 49.8 | 49.5 | 0.3 | -28.13 | -5.0 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 268-279 | 49.0 | 50.3 | -1.3 | -33.72 | -6.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 37-31 | 54.4 | 50.6 | 3.9 | +2.88 | 4.2 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 113-88 | 56.2 | 49.6 | 6.6 | +10.84 | 5.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 74-73 | 50.3 | 50.2 | 0.1 | -5.63 | -3.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 283-283 | 50.0 | 49.6 | 0.4 | -25.99 | -4.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 226-232 | 49.3 | 49.9 | -0.6 | -27.83 | -6.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 49-41 | 54.4 | 50.7 | 3.7 | +3.57 | 4.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 159-162 | 49.5 | 49.3 | 0.3 | -24.66 | -7.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 72-72 | 50.0 | 50.2 | -0.2 | -6.56 | -4.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 625-631 | 49.8 | 49.5 | 0.3 | -67.8 | -5.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 51-41 | 55.4 | 50.8 | 4.7 | +5.4 | 5.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 155-149 | 51.0 | 50.2 | 0.8 | -13.2 | -4.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 45-42 | 51.7 | 50.4 | 1.3 | -0.97 | -1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 229-232 | 49.7 | 49.9 | -0.3 | -25.1 | -5.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 19-16 | 54.3 | 50.8 | 3.5 | +0.7 | 2.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 37-31 | 54.4 | 50.6 | 3.9 | +2.88 | 4.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 51-41 | 55.4 | 50.8 | 4.7 | +5.4 | 5.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 15-11 | 57.7 | 49.8 | 7.9 | +2.02 | 7.8 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | spread | 159-162 | 49.5 | 49.3 | 0.2 | -24.72 | -7.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 74-73 | 50.3 | 50.2 | 0.1 | -5.63 | -3.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 270-269 | 50.1 | 49.3 | 0.8 | -23.75 | -4.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 41-46 | 47.1 | 49.9 | -2.8 | -8.78 | -10.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 489-487 | 50.1 | 49.1 | 1.0 | -46.96 | -4.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 87-75 | 53.7 | 48.6 | 5.1 | -0.54 | -0.3 |  |  | no edge shown yet |
| money_level+money_moving | spread | 488-488 | 50.0 | 49.1 | 0.9 | -48.87 | -5.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 211-217 | 49.3 | 49.7 | -0.4 | -26.58 | -6.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 169-162 | 51.1 | 49.0 | 2.0 | -16.24 | -4.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 21-19 | 52.5 | 50.8 | 1.7 | -0.96 | -2.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 75-88 | 46.0 | 50.6 | -4.6 | -19.62 | -12.0 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 67-64 | 51.1 | 49.9 | 1.2 | -3.6 | -2.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 121-133 | 47.6 | 50.4 | -2.8 | -23.61 | -9.3 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 60-42 | 58.8 | 50.5 | 8.3 | +10.7 | 10.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 120-131 | 47.8 | 50.4 | -2.6 | -22.59 | -9.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 110-104 | 51.4 | 51.2 | 0.2 | -1.87 | -0.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 22-11 | 66.7 | 51.1 | 15.6 | +9.02 | 27.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | spread | 41-32 | 56.2 | 51.2 | 5.0 | +5.47 | 7.5 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 27-21 | 56.2 | 50.3 | 6.0 | +3.45 | 7.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 65-75 | 46.4 | 51.0 | -4.6 | -15.84 | -11.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 27-38 | 41.5 | 50.2 | -8.7 | -13.64 | -21.0 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 53.2 | 46.8 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 25-25 | 50.0 | 51.0 | -1.0 | -2.27 | -4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 29-39 | 42.6 | 51.3 | -8.7 | -12.1 | -17.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | spread | 40-32 | 55.6 | 51.1 | 4.4 | +4.51 | 6.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 61-59 | 50.8 | 51.6 | -0.8 | -2.27 | -1.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-5 | 70.6 | 51.3 | 19.3 | +6.04 | 35.5 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_quiet | spread | 6-5 | 54.5 | 52.0 | 2.5 | +0.18 | 1.6 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 15-13 | 53.6 | 51.1 | 2.4 | +0.24 | 0.8 |  |  | keep collecting (28/30) |
| follow_move+money_delta | total | 170-156 | 52.1 | 50.0 | 2.2 | -0.27 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 391-396 | 49.7 | 50.0 | -0.3 | -41.84 | -5.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 386-388 | 49.9 | 50.0 | -0.1 | -38.17 | -4.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 669-679 | 49.6 | 50.0 | -0.4 | -69.26 | -5.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 107-94 | 53.2 | 50.0 | 3.2 | +0.61 | 0.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 58-45 | 56.3 | 50.0 | 6.3 | +6.55 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 110-97 | 53.1 | 50.0 | 3.1 | +0.8 | 0.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 416-426 | 49.4 | 50.0 | -0.6 | -46.46 | -5.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 424-426 | 49.9 | 50.0 | -0.1 | -39.11 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 220-217 | 50.3 | 50.0 | 0.3 | -17.58 | -4.0 |  |  | no edge shown yet |
| money_level+pin_value | total | 193-178 | 52.0 | 50.0 | 2.0 | -5.82 | -1.6 |  |  | no edge shown yet |
| pin_move+pin_value | total | 172-160 | 51.8 | 50.0 | 1.8 | -5.06 | -1.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 240-263 | 47.7 | 50.0 | -2.3 | -41.82 | -8.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 272-277 | 49.5 | 50.0 | -0.4 | -28.76 | -5.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 157-165 | 48.8 | 50.0 | -1.2 | -20.64 | -6.4 |  |  | no edge shown yet |
| money_delta+money_moving | total | 222-200 | 52.6 | 50.0 | 2.6 | +3.32 | 0.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 317-314 | 50.2 | 50.0 | 0.2 | -26.74 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_value | total | 154-140 | 52.4 | 50.0 | 2.4 | -1.28 | -0.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 169-155 | 52.2 | 50.0 | 2.2 | -2.81 | -0.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 169-156 | 52.0 | 50.0 | 2.0 | -3.77 | -1.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 93-81 | 53.4 | 50.0 | 3.4 | +1.79 | 1.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 95-81 | 54.0 | 50.0 | 4.0 | +3.58 | 2.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 77-57 | 57.5 | 50.0 | 7.4 | +11.34 | 8.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 30-18 | 62.5 | 50.0 | 12.5 | +8.63 | 18.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | total | 22-18 | 55.0 | 50.0 | 5.0 | +1.78 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 68-80 | 45.9 | 50.0 | -4.0 | -17.51 | -11.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 222-197 | 53.0 | 50.0 | 3.0 | +6.33 | 1.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 152-161 | 48.6 | 50.0 | -1.4 | -21.18 | -6.8 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 90-79 | 53.3 | 50.0 | 3.3 | +3.07 | 1.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 116-109 | 51.6 | 50.0 | 1.6 | -2.75 | -1.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 274-279 | 49.5 | 50.0 | -0.4 | -28.85 | -5.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 320-326 | 49.5 | 50.0 | -0.5 | -33.77 | -5.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 53-57 | 48.2 | 50.0 | -1.8 | -8.53 | -7.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 16-13 | 55.2 | 50.0 | 5.2 | +1.29 | 4.5 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 30-14 | 68.2 | 50.0 | 18.2 | +12.74 | 28.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 136-112 | 54.8 | 50.0 | 4.9 | +13.08 | 5.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 251-210 | 54.4 | 50.0 | 4.5 | +20.19 | 4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 52-37 | 58.4 | 50.0 | 8.5 | +10.81 | 12.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 90-66 | 57.7 | 50.0 | 7.7 | +16.05 | 10.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 153-124 | 55.2 | 50.0 | 5.3 | +16.43 | 5.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 244-205 | 54.3 | 50.0 | 4.4 | +18.74 | 4.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 157-128 | 55.1 | 50.0 | 5.1 | +16.11 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 146-116 | 55.7 | 50.0 | 5.7 | +17.99 | 6.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 52-40 | 56.5 | 50.0 | 6.5 | +7.16 | 7.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 136-112 | 54.8 | 50.0 | 4.9 | +13.08 | 5.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 157-128 | 55.1 | 50.0 | 5.1 | +16.11 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 57-43 | 57.0 | 50.0 | 7.0 | +8.63 | 8.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 251-210 | 54.4 | 50.0 | 4.5 | +20.19 | 4.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 86-66 | 56.6 | 50.0 | 6.6 | +12.98 | 8.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 136-102 | 57.1 | 50.0 | 7.2 | +22.63 | 9.5 |  |  | no edge shown yet |
| money_delta+pin_value | total | 70-47 | 59.8 | 50.0 | 9.8 | +16.35 | 14.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 115-130 | 46.9 | 50.0 | -3.0 | -24.13 | -9.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 69-71 | 49.3 | 50.0 | -0.7 | -7.64 | -5.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 130-132 | 49.6 | 50.0 | -0.4 | -12.32 | -4.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 295-427 | 40.9 | -1.0 | -7.2 |  |
| rlm_quiet | close | 3k+ bets | 129-170 | 43.1 | 0.9 | -6.2 |  |
| rlm_quiet | close | <1k bets | 78-101 | 43.6 | 1.6 | -1.3 |  |
| rlm_quiet | close | pin $1-2k | 156-212 | 42.4 | -1.7 | -6.1 |  |
| rlm_quiet | close | pin $2k+ | 148-191 | 43.7 | 5.9 | 3.6 |  |
| rlm_quiet | close | pin limit <$1k | 85-77 | 52.5 | 2.7 | 0.9 |  |
| pin_move | close | 1-3k bets | 675-650 | 50.9 | 1.6 | -0.2 |  |
| pin_move | close | 3k+ bets | 266-289 | 47.9 | -1.9 | -6.6 |  |
| pin_move | close | <1k bets | 156-150 | 51.0 | 0.8 | 2.8 |  |
| pin_move | close | pin $1-2k | 503-492 | 50.6 | 0.6 | 0.0 |  |
| pin_move | close | pin $2k+ | 427-434 | 49.6 | 0.4 | -2.9 |  |
| pin_move | close | pin limit <$1k | 167-166 | 50.2 | 0.4 | -2.8 |  |
| money_delta | close | 1-3k bets | 386-474 | 44.9 | 0.6 | -5.6 |  |
| money_delta | close | 3k+ bets | 167-207 | 44.7 | 1.0 | -1.2 |  |
| money_delta | close | <1k bets | 83-125 | 39.9 | -2.9 | -4.6 |  |
| money_delta | close | pin $1-2k | 230-237 | 49.3 | 3.5 | 5.2 |  |
| money_delta | close | pin $2k+ | 179-240 | 42.7 | 1.7 | -5.6 |  |
| money_delta | close | pin limit <$1k | 91-89 | 50.6 | 0.9 | -0.6 |  |
| pin_rlm | close | 1-3k bets | 179-212 | 45.8 | 4.0 | 5.9 |  |
| pin_rlm | close | 3k+ bets | 74-101 | 42.3 | 0.6 | -6.0 |  |
| pin_rlm | close | <1k bets | 43-47 | 47.8 | 6.1 | 20.6 |  |
| pin_rlm | close | pin $1-2k | 136-145 | 48.4 | 4.2 | 10.4 |  |
| pin_rlm | close | pin $2k+ | 96-161 | 37.4 | 1.7 | -4.5 |  |
| pin_rlm | close | pin limit <$1k | 64-54 | 54.2 | 4.9 | 11.6 |  |
| follow_move | close | 1-3k bets | 1086-1032 | 51.3 | 1.1 | -4.5 |  |
| follow_move | close | 3k+ bets | 403-405 | 49.9 | -0.7 | -6.7 |  |
| follow_move | close | <1k bets | 290-260 | 52.7 | 1.5 | -4.5 |  |
| follow_move | close | pin $1-2k | 566-587 | 49.1 | -1.1 | -6.4 |  |
| follow_move | close | pin $2k+ | 515-470 | 52.3 | 1.8 | -1.9 |  |
| follow_move | close | pin limit <$1k | 213-203 | 51.2 | 1.2 | -2.3 |  |
| rlm_ratio | close | 1-3k bets | 264-334 | 44.1 | 1.0 | -2.9 |  |
| rlm_ratio | close | 3k+ bets | 99-121 | 45.0 | 1.9 | -3.8 |  |
| rlm_ratio | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| rlm_ratio | close | pin $1-2k | 165-165 | 50.0 | 4.7 | 7.9 |  |
| rlm_ratio | close | pin $2k+ | 91-140 | 39.4 | 2.3 | -6.8 |  |
| rlm_ratio | close | pin limit <$1k | 83-65 | 56.1 | 6.5 | 8.1 |  |
| money_level | close | 1-3k bets | 1390-1036 | 57.3 | 2.1 | -3.3 |  |
| money_level | close | 3k+ bets | 507-446 | 53.2 | -1.6 | -7.4 |  |
| money_level | close | <1k bets | 355-263 | 57.4 | 1.6 | -7.0 |  |
| money_level | close | pin $1-2k | 664-619 | 51.8 | -1.8 | -8.4 |  |
| money_level | close | pin $2k+ | 639-516 | 55.3 | -1.8 | -8.2 |  |
| money_level | close | pin limit <$1k | 237-232 | 50.5 | 0.4 | -4.1 |  |
| sharp_gap | close | 1-3k bets | 1076-1245 | 46.4 | -1.3 | -8.2 |  |
| sharp_gap | close | 3k+ bets | 427-498 | 46.2 | -1.3 | -5.2 |  |
| sharp_gap | close | <1k bets | 285-300 | 48.7 | 0.6 | -4.6 |  |
| sharp_gap | close | pin $1-2k | 587-646 | 47.6 | -0.7 | -4.0 |  |
| sharp_gap | close | pin $2k+ | 502-610 | 45.1 | -1.2 | -6.7 |  |
| sharp_gap | close | pin limit <$1k | 222-227 | 49.4 | -0.3 | -3.3 |  |
| money_moving | close | 1-3k bets | 1089-1239 | 46.8 | -1.1 | -7.9 |  |
| money_moving | close | 3k+ bets | 430-497 | 46.4 | -1.4 | -5.7 |  |
| money_moving | close | <1k bets | 283-298 | 48.7 | 0.8 | -3.5 |  |
| money_moving | close | pin $1-2k | 587-649 | 47.5 | -1.0 | -4.3 |  |
| money_moving | close | pin $2k+ | 509-603 | 45.8 | -0.7 | -5.9 |  |
| money_moving | close | pin limit <$1k | 222-233 | 48.8 | -0.9 | -4.6 |  |
| pin_value | close | 1-3k bets | 484-455 | 51.5 | 2.9 | 3.1 |  |
| pin_value | close | 3k+ bets | 162-185 | 46.7 | -2.4 | -9.8 |  |
| pin_value | close | <1k bets | 119-103 | 53.6 | 5.4 | 9.4 |  |
| pin_value | close | pin $1-2k | 350-371 | 48.5 | -0.3 | -3.4 |  |
| pin_value | close | pin $2k+ | 235-238 | 49.7 | 2.1 | 1.9 |  |
| pin_value | close | pin limit <$1k | 182-135 | 57.4 | 7.6 | 10.4 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 46.8 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 46.8 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 415-427 | 49.3 | -1.3 | -6.7 |  |
| consensus_gap | close | 3k+ bets | 168-176 | 48.8 | -3.0 | -2.8 |  |
| consensus_gap | close | <1k bets | 104-127 | 45.0 | -3.8 | -12.5 |  |
| consensus_gap | close | pin $1-2k | 204-198 | 50.7 | -0.2 | 3.9 |  |
| consensus_gap | close | pin $2k+ | 220-199 | 52.5 | -1.6 | -1.5 |  |
| consensus_gap | close | pin limit <$1k | 75-64 | 54.0 | 4.1 | 4.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 151-126 | 54.5 | 2.6 | -0.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 279-166 | 62.7 | 3.4 | 2.8 |  |
| consensus_gap+money_moving | close | 1-3k bets | 175-222 | 44.1 | -3.2 | -6.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 107-87 | 55.2 | 4.3 | 11.0 |  |
| consensus_gap+pin_value | close | 1-3k bets | 152-154 | 49.7 | 2.7 | 3.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 174-227 | 43.4 | -3.4 | -7.6 |  |
| follow_move+money_level | close | 1-3k bets | 646-470 | 57.9 | 2.5 | -3.2 |  |
| follow_move+money_moving | close | 1-3k bets | 588-640 | 47.9 | -0.4 | -5.9 |  |
| follow_move+pin_move | close | 1-3k bets | 487-485 | 50.1 | 0.7 | -3.0 |  |
| follow_move+pin_value | close | 1-3k bets | 167-147 | 53.2 | 3.8 | 3.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 589-640 | 47.9 | -0.2 | -5.4 |  |
| money_level+money_moving | close | 1-3k bets | 749-662 | 53.1 | 0.8 | -4.2 |  |
| money_level+pin_move | close | 1-3k bets | 373-318 | 54.0 | 1.3 | -1.6 |  |
| money_level+pin_value | close | 1-3k bets | 245-209 | 54.0 | 4.2 | 0.9 |  |
| money_level+sharp_gap | close | 1-3k bets | 730-655 | 52.7 | 0.7 | -4.3 |  |
| money_moving+pin_move | close | 1-3k bets | 389-400 | 49.3 | 1.2 | -1.1 |  |
| money_moving+pin_value | close | 1-3k bets | 218-228 | 48.9 | 0.9 | -1.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1047-1203 | 46.5 | -1.2 | -7.6 |  |
| pin_move+pin_value | close | 1-3k bets | 210-196 | 51.7 | 2.2 | -0.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 393-405 | 49.2 | 1.3 | -1.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 219-234 | 48.3 | 0.4 | -2.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 295-427 | 40.9 | -1.0 | -7.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 159-255 | 38.4 | -2.8 | -8.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 40-82 | 32.8 | -6.1 | -15.5 |  |
| follow_move+money_delta | close | 1-3k bets | 195-236 | 45.2 | 0.3 | -7.8 |  |
| money_delta+money_level | close | 1-3k bets | 121-110 | 52.4 | 4.7 | 6.4 |  |
| money_delta+money_moving | close | 1-3k bets | 275-386 | 41.6 | -1.1 | -9.4 |  |
| money_delta+pin_value | close | 1-3k bets | 84-70 | 54.5 | 7.4 | 10.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 274-383 | 41.7 | -1.0 | -9.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 140-155 | 47.5 | 1.9 | -2.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 27-39 | 40.9 | 1.8 | 10.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 67-48 | 58.3 | 10.8 | 12.9 |  |
| pin_move+pin_rlm | close | 1-3k bets | 168-173 | 49.3 | 5.9 | 8.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 51-44 | 53.7 | 7.3 | 17.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 179-212 | 45.8 | 4.0 | 5.9 |  |
| money_delta+pin_rlm | close | 1-3k bets | 96-122 | 44.0 | 2.4 | -2.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 174-204 | 46.0 | 4.2 | 6.9 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 33-44 | 42.9 | 2.3 | 3.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 264-334 | 44.1 | 1.0 | -2.9 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 134-177 | 43.1 | -0.0 | -9.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 105-94 | 52.8 | 4.7 | 2.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 257-323 | 44.3 | 1.1 | -2.3 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 150-151 | 49.8 | 5.6 | 5.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 48-38 | 55.8 | 7.6 | 7.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 264-334 | 44.1 | 1.0 | -2.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 22-51 | 30.1 | -7.4 | -17.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 141-161 | 46.7 | 3.9 | 1.1 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 153-251 | 37.9 | -3.3 | -9.5 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 144-180 | 44.4 | 1.1 | -2.9 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 69-112 | 38.1 | -1.6 | -8.4 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 141-161 | 46.7 | 3.9 | 1.1 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 128-219 | 36.9 | -3.0 | -8.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 85-145 | 37.0 | -4.7 | -19.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-44 | 47.0 | -0.4 | 2.5 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 63-55 | 53.4 | -0.5 | -3.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 70-97 | 41.9 | -6.6 | -1.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 51-46 | 52.6 | -0.3 | -1.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 9-15 | 37.5 | -5.0 | -12.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 59-61 | 49.2 | 1.6 | -1.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-12 | 45.5 | 2.8 | 4.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 69-98 | 41.3 | -6.7 | -0.2 |  |
| follow_move+money_moving | close | 3k+ bets | 212-252 | 45.7 | -2.6 | -10.7 |  |
| follow_move+pin_move | close | 3k+ bets | 204-215 | 48.7 | -1.1 | -5.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 65-75 | 46.4 | 3.8 | 1.2 |  |
| follow_move+pin_value | close | 3k+ bets | 65-67 | 49.2 | -0.7 | -7.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 99-121 | 45.0 | 1.9 | -3.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 211-251 | 45.7 | -2.2 | -9.4 |  |
| money_moving+pin_move | close | 3k+ bets | 143-183 | 43.9 | -4.3 | -12.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 72-98 | 42.4 | 0.8 | -5.5 |  |
| money_moving+pin_value | close | 3k+ bets | 79-100 | 44.1 | -4.3 | -12.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 95-118 | 44.6 | 1.6 | -4.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 417-484 | 46.3 | -1.2 | -5.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 69-85 | 44.8 | 1.4 | -1.4 |  |
| pin_move+pin_value | close | 3k+ bets | 77-87 | 47.0 | -2.7 | -11.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 65-74 | 46.8 | 2.6 | -0.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 141-184 | 43.4 | -4.5 | -12.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-25 | 39.0 | -8.9 | -25.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 65-75 | 46.4 | 3.8 | 1.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 74-101 | 42.3 | 0.6 | -6.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 17-18 | 48.6 | -1.6 | -7.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 79-100 | 44.1 | -4.5 | -12.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 99-121 | 45.0 | 1.9 | -3.8 |  |
| follow_move+money_delta | close | 3k+ bets | 78-104 | 42.9 | -1.3 | -10.4 |  |
| money_level+money_moving | close | 3k+ bets | 264-267 | 49.7 | -2.3 | -8.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 258-264 | 49.4 | -2.3 | -7.7 |  |
| follow_move+money_level | close | 3k+ bets | 215-187 | 53.5 | -2.4 | -9.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 30-29 | 50.8 | 4.0 | 3.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 105-92 | 53.3 | -5.3 | -11.1 |  |
| money_level+pin_move | close | 3k+ bets | 121-131 | 48.0 | -6.2 | -14.0 |  |
| money_level+pin_value | close | 3k+ bets | 77-93 | 45.3 | -4.9 | -15.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 16-22 | 42.1 | -0.4 | -7.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 129-170 | 43.1 | 0.9 | -6.2 |  |
| money_delta+money_moving | close | 3k+ bets | 128-160 | 44.4 | 1.8 | 1.8 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-81 | 41.7 | 0.9 | -7.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 73-103 | 41.5 | -0.6 | -10.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 70-102 | 40.7 | -1.4 | -11.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-32 | 41.8 | 1.6 | 17.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 38-61 | 38.4 | -3.1 | -15.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 126-157 | 44.5 | 1.9 | 2.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-91 | 44.8 | 1.8 | -2.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 37-52 | 41.6 | 1.2 | -5.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-27 | 41.3 | -8.6 | -21.4 |  |
| money_delta+money_level | close | 3k+ bets | 49-48 | 50.5 | 4.1 | 1.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 19-19 | 50.0 | 4.4 | 5.5 |  |
| money_delta+pin_value | close | 3k+ bets | 36-37 | 49.3 | 1.8 | -5.1 |  |
| money_delta+pin_move | close | 3k+ bets | 63-80 | 44.1 | -1.6 | -7.1 |  |
| money_delta+pin_rlm | close | 3k+ bets | 45-54 | 45.5 | 3.8 | 2.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 54-57 | 48.6 | 6.1 | 4.5 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 46.8 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 186-157 | 54.2 | 1.4 | -7.3 |  |
| money_level+sharp_gap | close | <1k bets | 191-159 | 54.6 | 1.5 | -7.6 |  |
| money_moving+sharp_gap | close | <1k bets | 277-294 | 48.5 | 0.6 | -4.0 |  |
| consensus_gap+money_level | close | <1k bets | 65-47 | 58.0 | -1.3 | -13.6 |  |
| consensus_gap+money_moving | close | <1k bets | 42-62 | 40.4 | -6.5 | -15.2 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.2 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-31 | 49.2 | 3.5 | 15.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 43-64 | 40.2 | -6.6 | -16.2 |  |
| money_level+pin_move | close | <1k bets | 81-76 | 51.6 | -2.1 | -7.7 |  |
| money_level+pin_value | close | <1k bets | 51-49 | 51.0 | 1.0 | -4.3 |  |
| money_moving+pin_move | close | <1k bets | 81-84 | 49.1 | 1.2 | 8.5 |  |
| money_moving+pin_value | close | <1k bets | 49-41 | 54.4 | 6.7 | 17.5 |  |
| pin_move+pin_value | close | <1k bets | 52-47 | 52.5 | 3.1 | 3.0 |  |
| pin_move+sharp_gap | close | <1k bets | 81-85 | 48.8 | 0.6 | 5.9 |  |
| pin_value+sharp_gap | close | <1k bets | 48-40 | 54.5 | 6.6 | 18.0 |  |
| follow_move+money_delta | close | <1k bets | 42-54 | 43.8 | 0.4 | 1.4 |  |
| follow_move+money_moving | close | <1k bets | 140-129 | 52.0 | 3.4 | 3.2 |  |
| follow_move+pin_move | close | <1k bets | 107-101 | 51.4 | 1.0 | 5.2 |  |
| follow_move+sharp_gap | close | <1k bets | 140-129 | 52.0 | 3.0 | 1.4 |  |
| money_delta+money_moving | close | <1k bets | 61-96 | 38.9 | -1.9 | -0.4 |  |
| money_delta+pin_move | close | <1k bets | 22-36 | 37.9 | -6.6 | -4.1 |  |
| money_delta+sharp_gap | close | <1k bets | 61-96 | 38.9 | -1.9 | -0.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 78-101 | 43.6 | 1.6 | -1.3 |  |
| follow_move+rlm_ratio | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| money_delta+rlm_quiet | close | <1k bets | 24-33 | 42.1 | 2.0 | 10.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 33-39 | 45.8 | 4.2 | 11.4 |  |
| money_moving+rlm_quiet | close | <1k bets | 49-43 | 53.3 | 12.0 | 30.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 40-38 | 51.3 | 11.0 | 28.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 47-43 | 52.2 | 10.7 | 26.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 66-66 | 50.0 | 7.4 | 14.3 |  |
| follow_move+money_level | close | <1k bets | 162-106 | 60.4 | 3.0 | -4.7 |  |
| consensus_gap+money_delta | close | <1k bets | 11-27 | 28.9 | -7.0 | -9.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 1.9 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-32 | 38.5 | -1.6 | 4.6 |  |
| money_moving+pin_rlm | close | <1k bets | 43-47 | 47.8 | 6.1 | 20.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 43-47 | 47.8 | 6.1 | 20.6 |  |
| money_delta+pin_value | close | <1k bets | 17-12 | 58.6 | 12.3 | 35.8 |  |
| consensus_gap+follow_move | close | <1k bets | 28-26 | 51.9 | -2.6 | -18.3 |  |
| follow_move+pin_rlm | close | <1k bets | 34-32 | 51.5 | 8.6 | 30.3 |  |
| follow_move+pin_value | close | <1k bets | 41-25 | 62.1 | 12.8 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 41-36 | 53.2 | 9.4 | 32.7 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-31 | 53.0 | 8.2 | 36.3 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-30 | 53.1 | 8.5 | 33.8 |  |
| pin_rlm+pin_value | close | <1k bets | 10-6 | 62.5 | 16.9 | 40.1 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-17 | 56.4 | 16.0 | 60.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-32 | 51.5 | 8.6 | 30.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.1 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.6 | 43.4 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -4.1 | -36.2 |  |
| money_delta+money_level | close | <1k bets | 18-27 | 40.0 | -4.6 | -20.8 |  |
| money_level+rlm_ratio | close | <1k bets | 21-22 | 48.8 | 3.3 | -4.6 |  |
| money_level+pin_rlm | close | <1k bets | 13-13 | 50.0 | 4.4 | -2.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -17.1 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 80-67 | 54.4 | 1.4 | -0.4 |  |
| consensus_gap+money_moving | close | pin $1-2k | 88-103 | 46.1 | -2.7 | 3.4 |  |
| consensus_gap+pin_move | close | pin $1-2k | 77-71 | 52.0 | -0.0 | 6.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 19-21 | 47.5 | 4.8 | 27.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 106-116 | 47.7 | 0.5 | -1.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 22-18 | 55.0 | 9.9 | 15.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 86-101 | 46.0 | -2.2 | 4.3 |  |
| follow_move+money_moving | close | pin $1-2k | 332-359 | 48.0 | -0.7 | -4.1 |  |
| follow_move+pin_move | close | pin $1-2k | 358-374 | 48.9 | -0.9 | -3.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 117-115 | 50.4 | 5.1 | 11.8 |  |
| follow_move+pin_value | close | pin $1-2k | 127-130 | 49.4 | -0.3 | -6.6 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 165-165 | 50.0 | 4.7 | 7.9 |  |
| follow_move+sharp_gap | close | pin $1-2k | 336-358 | 48.4 | -0.4 | -3.6 |  |
| money_moving+pin_move | close | pin $1-2k | 288-308 | 48.3 | -0.5 | -0.8 |  |
| money_moving+pin_rlm | close | pin $1-2k | 132-138 | 48.9 | 4.5 | 11.9 |  |
| money_moving+pin_value | close | pin $1-2k | 147-176 | 45.5 | -2.8 | -8.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 162-158 | 50.6 | 5.1 | 9.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 570-629 | 47.5 | -0.8 | -3.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 133-128 | 51.0 | 5.6 | 15.1 |  |
| pin_move+pin_value | close | pin $1-2k | 150-172 | 46.6 | -3.3 | -11.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 128-115 | 52.7 | 6.4 | 15.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 291-313 | 48.2 | -0.4 | -1.2 |  |
| pin_rlm+pin_value | close | pin $1-2k | 33-38 | 46.5 | -2.2 | -7.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 117-115 | 50.4 | 5.1 | 11.8 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 136-145 | 48.4 | 4.2 | 10.4 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 37-34 | 52.1 | 2.9 | -0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 146-172 | 45.9 | -2.4 | -8.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 165-165 | 50.0 | 4.7 | 7.9 |  |
| follow_move+money_level | close | pin $1-2k | 328-296 | 52.6 | -1.3 | -7.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 65-53 | 55.1 | 7.2 | 7.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 372-384 | 49.2 | -2.1 | -9.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-18 | 37.9 | -4.4 | -12.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 156-212 | 42.4 | -1.7 | -6.1 |  |
| money_level+money_moving | close | pin $1-2k | 374-387 | 49.1 | -2.3 | -9.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 124-100 | 55.4 | -1.5 | -5.5 |  |
| money_level+pin_value | close | pin $1-2k | 168-169 | 49.9 | 0.0 | -7.0 |  |
| money_level+pin_move | close | pin $1-2k | 261-258 | 50.3 | -2.1 | -7.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 96-116 | 45.3 | 1.3 | 5.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 110-130 | 45.8 | 0.3 | 4.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 59-76 | 43.7 | -0.1 | 8.1 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 78-98 | 44.3 | 1.1 | 6.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 96-117 | 45.1 | 1.1 | 4.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 45-38 | 54.2 | 7.4 | 6.6 |  |
| follow_move+money_delta | close | pin $1-2k | 121-133 | 47.6 | 1.8 | -1.0 |  |
| money_delta+money_moving | close | pin $1-2k | 162-186 | 46.6 | 2.4 | 3.7 |  |
| money_delta+pin_move | close | pin $1-2k | 112-114 | 49.6 | 2.8 | 5.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 77-86 | 47.2 | 3.9 | 6.0 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 89-94 | 48.6 | 4.0 | 3.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 162-184 | 46.8 | 2.6 | 4.3 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 46.8 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 68-61 | 52.7 | 4.7 | 2.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 26-31 | 45.6 | 4.4 | 30.7 |  |
| money_delta+pin_value | close | pin $1-2k | 66-60 | 52.4 | 4.4 | 6.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 50-79 | 38.8 | -4.5 | -12.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-48 | 38.5 | -10.7 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 71-54 | 56.8 | 0.5 | -6.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-39 | 31.6 | -5.5 | -35.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 148-104 | 58.7 | -4.3 | -9.2 |  |
| consensus_gap+money_moving | close | pin $2k+ | 80-114 | 41.2 | -7.0 | -9.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 70-63 | 52.6 | 0.4 | -1.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 80-82 | 49.4 | 4.4 | 9.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-18 | 25.0 | -10.5 | -45.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 81-118 | 40.7 | -7.5 | -9.5 |  |
| follow_move+money_delta | close | pin $2k+ | 74-104 | 41.6 | 0.9 | -9.3 |  |
| follow_move+money_level | close | pin $2k+ | 281-201 | 58.3 | -0.4 | -5.7 |  |
| follow_move+money_moving | close | pin $2k+ | 240-272 | 46.9 | 0.1 | -6.4 |  |
| follow_move+pin_move | close | pin $2k+ | 326-312 | 51.1 | 1.7 | -0.9 |  |
| follow_move+pin_value | close | pin $2k+ | 74-59 | 55.6 | 6.8 | 12.2 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 91-140 | 39.4 | 2.3 | -6.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 235-272 | 46.4 | -0.2 | -6.9 |  |
| money_delta+money_level | close | pin $2k+ | 47-44 | 51.6 | 6.9 | 5.3 |  |
| money_delta+money_moving | close | pin $2k+ | 130-190 | 40.6 | 1.7 | -6.2 |  |
| money_delta+pin_move | close | pin $2k+ | 72-107 | 40.2 | -1.7 | -12.0 |  |
| money_delta+pin_value | close | pin $2k+ | 41-45 | 47.7 | 3.0 | -3.8 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 45-72 | 38.5 | 1.4 | -10.4 |  |
| money_delta+sharp_gap | close | pin $2k+ | 128-189 | 40.4 | 1.5 | -6.6 |  |
| money_level+money_moving | close | pin $2k+ | 337-328 | 50.7 | -1.9 | -7.9 |  |
| money_level+pin_move | close | pin $2k+ | 220-181 | 54.9 | -0.7 | -4.2 |  |
| money_level+pin_value | close | pin $2k+ | 109-107 | 50.5 | 0.4 | -6.4 |  |
| money_level+rlm_ratio | close | pin $2k+ | 29-33 | 46.8 | 1.8 | -4.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 332-331 | 50.1 | -2.4 | -8.5 |  |
| money_moving+pin_move | close | pin $2k+ | 220-251 | 46.7 | 0.1 | -4.7 |  |
| money_moving+pin_value | close | pin $2k+ | 116-131 | 47.0 | 0.2 | -0.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 91-138 | 39.7 | 2.7 | -6.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 496-597 | 45.4 | -0.9 | -6.2 |  |
| pin_move+pin_value | close | pin $2k+ | 109-99 | 52.4 | 3.5 | 0.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 71-96 | 42.5 | 4.2 | -0.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 218-253 | 46.3 | -0.2 | -5.0 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-12 | 50.0 | 4.0 | -3.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 116-135 | 46.2 | -0.7 | -2.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 91-140 | 39.4 | 2.3 | -6.8 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 13-35 | 27.1 | -7.6 | -24.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-21 | 32.3 | -3.1 | -31.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 73-110 | 39.9 | 3.8 | -2.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 148-191 | 43.7 | 5.9 | 3.6 |  |
| money_moving+pin_rlm | close | pin $2k+ | 96-159 | 37.6 | 2.1 | -3.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 72-110 | 39.6 | 4.2 | -3.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 82-112 | 42.3 | 4.9 | 1.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 103-128 | 44.6 | 5.5 | 3.3 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 46-83 | 35.7 | 2.8 | -5.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 73-110 | 39.9 | 3.8 | -2.9 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 96-161 | 37.4 | 1.7 | -4.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 54-95 | 36.2 | 3.3 | -6.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 71-111 | 39.0 | 3.5 | -4.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 50-91 | 35.5 | -0.1 | -10.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 29-23 | 55.8 | 11.7 | 13.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 18-26 | 40.9 | -0.4 | 0.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 42-68 | 38.2 | 1.0 | -12.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-16 | 50.0 | 5.0 | 26.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 51-58 | 46.8 | -2.8 | -10.1 |  |
| money_level+money_moving | close | pin limit <$1k | 128-134 | 48.9 | -1.0 | -6.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 123-128 | 49.0 | -0.8 | -6.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 210-215 | 49.4 | -0.3 | -3.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 40-36 | 52.6 | 2.3 | -2.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 26-20 | 56.5 | 7.6 | 16.2 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 56-48 | 53.8 | 4.4 | 5.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 132-137 | 49.1 | -0.6 | -5.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 136-136 | 50.0 | 0.3 | -4.1 |  |
| money_level+pin_move | close | pin limit <$1k | 94-89 | 51.4 | 1.4 | -2.1 |  |
| money_level+pin_value | close | pin limit <$1k | 96-76 | 55.8 | 5.9 | 5.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 80-60 | 57.1 | 7.3 | 11.8 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 29-17 | 63.0 | 13.5 | 17.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 35-33 | 51.5 | 2.6 | 4.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 37-35 | 51.4 | 2.3 | 3.4 |  |
| follow_move+money_level | close | pin limit <$1k | 106-106 | 50.0 | -0.2 | -5.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 114-118 | 49.1 | -0.6 | -5.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 72-51 | 58.5 | 8.7 | 11.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 105-111 | 48.6 | -1.1 | -5.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 83-63 | 56.8 | 7.2 | 11.0 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 106-111 | 48.8 | -0.8 | -4.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 84-68 | 55.3 | 5.6 | 7.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 85-77 | 52.5 | 2.7 | 0.9 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 55-48 | 53.4 | 3.8 | 2.6 |  |
| money_delta+money_moving | close | pin limit <$1k | 73-74 | 49.7 | 0.1 | -1.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-9 | 57.1 | 9.3 | 29.4 |  |
| money_delta+money_level | close | pin limit <$1k | 28-31 | 47.5 | -2.5 | -9.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 30-14 | 68.2 | 18.7 | 39.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 72-72 | 50.0 | 0.4 | -1.1 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 41-50 | 45.1 | -4.3 | -8.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 8-5 | 61.5 | 14.8 | 51.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 34-31 | 52.3 | 3.3 | 7.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 61-52 | 54.0 | 4.7 | 11.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 63-54 | 53.8 | 4.4 | 7.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 26-11 | 70.3 | 20.9 | 46.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 64-54 | 54.2 | 4.9 | 11.6 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-4 | 66.7 | 18.4 | 27.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-15 | 62.5 | 12.5 | 19.6 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 23-24 | 48.9 | -0.3 | -5.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 40-44 | 47.6 | -1.9 | -8.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 50-43 | 53.8 | 4.2 | 3.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 83-65 | 56.1 | 6.5 | 8.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 42-38 | 52.5 | 3.0 | 1.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 49-47 | 51.0 | 1.4 | -1.7 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 78-62 | 55.7 | 6.2 | 7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 50-44 | 53.2 | 3.6 | 2.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 23-22 | 51.1 | 2.0 | -1.6 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 50-43 | 53.8 | 4.2 | 3.4 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 48-37 | 56.5 | 7.0 | 8.6 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 83-65 | 56.1 | 6.5 | 8.1 |  |
| money_level+pin_rlm | close | pin limit <$1k | 25-19 | 56.8 | 6.8 | 9.0 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 29-24 | 54.7 | 5.1 | 6.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 15.8 | 26.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-6 | 57.1 | 8.7 | 9.2 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.0 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.6 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 63-76 | 45.3 | 8.1 | 21.1 | 0.46 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | -1.2 | 5.0 | -0.46 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 7-9 | 43.8 | -2.1 | -12.4 | 0.26 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 21-31 | 40.4 | -9.8 | -22.1 | 0.19 |
| pin_move | early | pin $1-2k | 6-14 | 30.0 | -20.6 | -37.9 | 0.35 |
| pin_move | early | pin limit <$1k | 15-21 | 41.7 | -8.7 | -22.0 | 0.32 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 12-11 | 52.2 | 13.2 | 22.6 | 0.98 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_delta | early | pin limit <$1k | 5-0 | 100.0 | 50.7 | 88.6 | 0.0 |
| pin_rlm | early | <1k bets | 1-5 | 16.7 | -19.3 | -67.9 | -0.97 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -39.5 | -100.0 | -1.57 |
| pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.6 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 1003-863 | 53.8 | 3.1 | -0.8 | 0.12 |
| follow_move | early | pin $1-2k | 47-39 | 54.7 | 5.5 | 5.1 | -0.41 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 70-65 | 51.9 | 2.1 | -1.8 | -0.15 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 22.6 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| rlm_ratio | early | pin $1-2k | 2-5 | 28.6 | -13.3 | 11.1 | -1.49 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 10-2 | 83.3 | 40.4 | 68.6 | 0.42 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 1.6 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 44.1 | 59.7 | 0.33 |
| money_level | early | <1k bets | 249-168 | 59.7 | 1.1 | -6.2 | -0.24 |
| money_level | early | pin $1-2k | 26-14 | 65.0 | 3.2 | -0.0 | 0.0 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.1 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 34-33 | 50.7 | -0.8 | -4.9 | 0.25 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.0 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.6 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 203-177 | 53.4 | 4.4 | 7.0 | 0.27 |
| sharp_gap | early | pin $1-2k | 19-19 | 50.0 | -3.1 | -8.6 | -0.45 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 38-23 | 62.3 | 14.0 | 27.2 | 0.19 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.5 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 149-124 | 54.6 | 4.2 | 6.1 | 0.17 |
| money_moving | early | pin $1-2k | 9-13 | 40.9 | -14.7 | -40.4 | 0.24 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 35-11 | 76.1 | 26.7 | 55.7 | 0.31 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 8.3 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 68-71 | 48.9 | -0.2 | -7.5 | 0.13 |
| pin_value | early | pin $1-2k | 22-33 | 40.0 | -7.4 | -24.9 | 0.23 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 60-49 | 55.0 | 5.3 | 4.2 | 0.06 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -27.4 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.0 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 493-527 | 48.3 | -2.1 | -8.5 | 0.44 |
| consensus_gap | early | pin $1-2k | 29-30 | 49.2 | -0.4 | -8.5 | 0.44 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 29-42 | 40.8 | -9.2 | -18.1 | 0.24 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -53.2 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -1.6 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.7 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 5.1 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.1 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 14.2 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 18.9 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.7 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -0.6 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 8.5 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.6 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.9 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -4.6 | 7.9 | -0.02 |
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
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.6 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.3 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.6 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 17.8 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 15.8 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 51.6 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 53.2 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -53.2 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 39.5 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 50.0 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 79-67 | 54.1 | 0.5 | 1.3 | 1.0 |
| consensus_gap+money_level | early | <1k bets | 64-43 | 59.8 | -3.8 | -7.8 | -0.06 |
| consensus_gap+sharp_gap | early | <1k bets | 45-59 | 43.3 | -7.4 | -9.8 | 0.54 |
| follow_move+money_level | early | <1k bets | 120-56 | 68.2 | 8.4 | 0.9 | 0.0 |
| follow_move+sharp_gap | early | <1k bets | 102-59 | 63.4 | 14.0 | 25.6 | 0.46 |
| money_level+sharp_gap | early | <1k bets | 140-91 | 60.6 | 4.7 | -1.2 | 0.01 |
| follow_move+money_moving | early | <1k bets | 73-49 | 59.8 | 8.7 | 22.8 | 0.41 |
| money_level+money_moving | early | <1k bets | 86-55 | 61.0 | 3.8 | -2.2 | -0.12 |
| money_moving+sharp_gap | early | <1k bets | 92-75 | 55.1 | 6.8 | 16.6 | 0.33 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -2.6 | -4.6 | 0.59 |
| follow_move+pin_value | early | <1k bets | 21-18 | 53.8 | 4.1 | 1.6 | -0.24 |
| follow_move+rlm_quiet | early | <1k bets | 63-76 | 45.3 | 8.1 | 21.1 | 0.46 |
| money_moving+rlm_quiet | early | <1k bets | 23-24 | 48.9 | 9.8 | 54.9 | 0.65 |
| rlm_quiet+sharp_gap | early | <1k bets | 29-27 | 51.8 | 14.2 | 52.1 | 0.28 |
| follow_move+rlm_ratio | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| rlm_quiet+rlm_ratio | early | <1k bets | 26-21 | 55.3 | 18.4 | 69.1 | 0.13 |
| rlm_ratio+sharp_gap | early | <1k bets | 39-34 | 53.4 | 14.7 | 45.2 | 0.53 |
| pin_move+pin_value | early | <1k bets | 8-15 | 34.8 | -15.4 | -33.6 | 0.23 |
| follow_move+pin_move | early | <1k bets | 12-15 | 44.4 | -4.3 | -11.2 | 0.46 |
| consensus_gap+pin_value | early | <1k bets | 27-30 | 47.4 | 0.0 | -11.2 | 0.28 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -20.5 | -52.3 | -0.45 |
| money_delta+money_moving | early | <1k bets | 11-11 | 50.0 | 11.5 | 19.5 | 1.02 |
| money_delta+sharp_gap | early | <1k bets | 10-9 | 52.6 | 14.8 | 28.3 | 1.18 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -17.9 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 4-6 | 40.0 | -9.7 | -30.2 | 0.14 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 10.5 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.0 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -17.4 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -29.0 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -17.4 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-5 | 16.7 | -19.3 | -67.9 | -0.97 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 23.7 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-8 | 42.9 | -7.1 | -18.2 | 0.42 |
| money_level+pin_value | early | <1k bets | 7-7 | 50.0 | -1.5 | -4.5 | 0.84 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.6 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.5 | 6.5 | 1.08 |
| money_level+rlm_ratio | early | <1k bets | 11-13 | 45.8 | 4.5 | -5.5 | 1.4 |
| money_moving+rlm_ratio | early | <1k bets | 20-14 | 58.8 | 19.3 | 91.1 | 1.05 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| money_delta+money_level | early | <1k bets | 4-4 | 50.0 | 7.9 | 4.6 | 1.44 |
| pin_move+sharp_gap | early | <1k bets | 2-5 | 28.6 | -15.4 | -55.3 | -0.21 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.7 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-2 | 33.3 | 4.4 | -35.8 | -1.27 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 4.4 | -35.8 | -1.27 |
| follow_move+money_delta | early | <1k bets | 6-5 | 54.5 | 16.0 | 52.8 | 1.28 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.5 | 72.5 | 0.38 |
| money_delta+rlm_ratio | early | <1k bets | 5-3 | 62.5 | 25.7 | 86.2 | 2.04 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.0 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| consensus_gap+money_level | early | pin $1-2k | 9-5 | 64.3 | 1.5 | 6.2 | 0.21 |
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
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -53.2 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -37.0 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 16-10 | 61.5 | 1.0 | -3.9 | -0.3 |
| money_moving+sharp_gap | early | pin $1-2k | 5-10 | 33.3 | -20.9 | -49.3 | 0.18 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.6 | -61.8 | -0.22 |
| consensus_gap+follow_move | early | pin $1-2k | 7-7 | 50.0 | 0.0 | -4.2 | 0.37 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 2.6 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.2 | -20.8 | -0.24 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -29.0 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 12-6 | 66.7 | 3.4 | -0.4 | -0.03 |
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
| money_level+pin_move | early | pin $1-2k | 1-0 | 100.0 | 53.2 | 94.3 | -1.0 |
| pin_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -29.0 | -100.0 | -4.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -53.2 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -41.1 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -53.2 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -53.2 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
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
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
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
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 10-3 | 76.9 | 29.0 | 76.9 | 0.65 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.6 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 51.1 | 87.1 | 0.33 |
| follow_move+money_moving | early | pin limit <$1k | 15-5 | 75.0 | 26.5 | 45.0 | 0.24 |
| money_delta+money_moving | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.8 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 53.2 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-2 | 71.4 | 21.9 | 35.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -10.0 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 5-1 | 83.3 | 36.8 | 65.7 | -0.55 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-0 | 100.0 | 50.0 | 89.6 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 10.5 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | 5.3 | 13.7 | -0.05 |
| pin_move+pin_value | early | pin limit <$1k | 7-12 | 36.8 | -13.8 | -29.2 | 0.27 |
| follow_move+pin_move | early | pin limit <$1k | 10-10 | 50.0 | 0.5 | -7.6 | 0.62 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.0 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -16.7 | -44.0 | 0.27 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -47.8 | 0.47 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 21.0 | -3.7 | 0.25 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -2.4 | 1.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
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
| rlm_quiet | close | 1-3k bets | 179-259 | 40.9 | -1.3 | -6.8 |  |
| rlm_quiet | close | 3k+ bets | 85-110 | 43.6 | 1.2 | -5.1 |  |
| rlm_quiet | close | <1k bets | 56-73 | 43.4 | 0.8 | 0.5 |  |
| rlm_quiet | close | pin $1-2k | 110-131 | 45.6 | 0.9 | -0.2 |  |
| rlm_quiet | close | pin $2k+ | 95-128 | 42.6 | 4.2 | 6.3 |  |
| rlm_quiet | close | pin limit <$1k | 49-41 | 54.4 | 4.9 | 5.1 |  |
| pin_move | close | 1-3k bets | 367-344 | 51.6 | 2.6 | 1.5 |  |
| pin_move | close | 3k+ bets | 145-163 | 47.1 | -3.0 | -7.6 |  |
| pin_move | close | <1k bets | 89-82 | 52.0 | 2.2 | 8.7 |  |
| pin_move | close | pin $1-2k | 271-263 | 50.7 | 1.1 | 1.2 |  |
| pin_move | close | pin $2k+ | 251-247 | 50.4 | 1.3 | 0.5 |  |
| pin_move | close | pin limit <$1k | 79-82 | 49.1 | -0.8 | -6.2 |  |
| money_delta | close | 1-3k bets | 187-223 | 45.6 | 2.0 | -4.8 |  |
| money_delta | close | 3k+ bets | 88-98 | 47.3 | 3.4 | 0.8 |  |
| money_delta | close | <1k bets | 45-63 | 41.7 | -1.7 | 12.4 |  |
| money_delta | close | pin $1-2k | 118-122 | 49.2 | 3.6 | 7.0 |  |
| money_delta | close | pin $2k+ | 97-128 | 43.1 | 2.4 | -2.1 |  |
| money_delta | close | pin limit <$1k | 41-35 | 53.9 | 4.5 | 3.6 |  |
| pin_rlm | close | 1-3k bets | 92-118 | 43.8 | 2.6 | -3.6 |  |
| pin_rlm | close | 3k+ bets | 42-55 | 43.3 | 1.9 | -2.5 |  |
| pin_rlm | close | <1k bets | 22-26 | 45.8 | 3.3 | 29.1 |  |
| pin_rlm | close | pin $1-2k | 75-79 | 48.7 | 4.4 | 10.1 |  |
| pin_rlm | close | pin $2k+ | 58-95 | 37.9 | 1.8 | -5.0 |  |
| pin_rlm | close | pin limit <$1k | 23-25 | 47.9 | -1.4 | -7.8 |  |
| follow_move | close | 1-3k bets | 540-554 | 49.4 | 0.1 | -4.6 |  |
| follow_move | close | 3k+ bets | 213-228 | 48.3 | -1.4 | -7.9 |  |
| follow_move | close | <1k bets | 170-152 | 52.8 | 2.7 | 0.2 |  |
| follow_move | close | pin $1-2k | 309-304 | 50.4 | 0.8 | -2.3 |  |
| follow_move | close | pin $2k+ | 295-287 | 50.7 | 1.0 | -0.7 |  |
| follow_move | close | pin limit <$1k | 107-99 | 51.9 | 2.0 | -0.9 |  |
| rlm_ratio | close | 1-3k bets | 138-179 | 43.5 | 1.6 | -2.3 |  |
| rlm_ratio | close | 3k+ bets | 51-77 | 39.8 | -2.3 | -15.0 |  |
| rlm_ratio | close | <1k bets | 40-40 | 50.0 | 7.4 | 23.1 |  |
| rlm_ratio | close | pin $1-2k | 95-92 | 50.8 | 6.2 | 12.0 |  |
| rlm_ratio | close | pin $2k+ | 53-87 | 37.9 | 1.2 | -6.3 |  |
| rlm_ratio | close | pin limit <$1k | 39-31 | 55.7 | 6.3 | 7.1 |  |
| money_level | close | 1-3k bets | 697-544 | 56.2 | 1.2 | -4.8 |  |
| money_level | close | 3k+ bets | 263-253 | 51.0 | -3.6 | -11.1 |  |
| money_level | close | <1k bets | 210-145 | 59.2 | 3.5 | -3.7 |  |
| money_level | close | pin $1-2k | 346-342 | 50.3 | -3.0 | -11.5 |  |
| money_level | close | pin $2k+ | 360-300 | 54.5 | -2.3 | -9.1 |  |
| money_level | close | pin limit <$1k | 112-112 | 50.0 | -0.4 | -5.4 |  |
| sharp_gap | close | 1-3k bets | 555-626 | 47.0 | -0.8 | -8.0 |  |
| sharp_gap | close | 3k+ bets | 217-280 | 43.7 | -3.8 | -12.7 |  |
| sharp_gap | close | <1k bets | 171-163 | 51.2 | 2.9 | 3.0 |  |
| sharp_gap | close | pin $1-2k | 312-342 | 47.7 | -0.2 | -3.0 |  |
| sharp_gap | close | pin $2k+ | 279-355 | 44.0 | -2.4 | -9.6 |  |
| sharp_gap | close | pin limit <$1k | 107-105 | 50.5 | 0.7 | -3.5 |  |
| money_moving | close | 1-3k bets | 564-622 | 47.6 | -0.4 | -7.1 |  |
| money_moving | close | 3k+ bets | 221-277 | 44.4 | -3.5 | -12.2 |  |
| money_moving | close | <1k bets | 171-161 | 51.5 | 3.2 | 4.1 |  |
| money_moving | close | pin $1-2k | 316-340 | 48.2 | 0.1 | -2.4 |  |
| money_moving | close | pin $2k+ | 285-350 | 44.9 | -1.7 | -8.4 |  |
| money_moving | close | pin limit <$1k | 111-106 | 51.2 | 1.4 | -2.2 |  |
| pin_value | close | 1-3k bets | 264-225 | 54.0 | 4.6 | 5.6 |  |
| pin_value | close | 3k+ bets | 81-99 | 45.0 | -4.7 | -14.3 |  |
| pin_value | close | <1k bets | 65-59 | 52.4 | 3.5 | 8.4 |  |
| pin_value | close | pin $1-2k | 187-187 | 50.0 | 0.6 | -2.0 |  |
| pin_value | close | pin $2k+ | 136-125 | 52.1 | 3.1 | 5.0 |  |
| pin_value | close | pin limit <$1k | 89-72 | 55.3 | 5.3 | 5.0 |  |
| consensus_gap | close | 1-3k bets | 206-153 | 57.4 | 3.8 | 0.8 |  |
| consensus_gap | close | 3k+ bets | 87-81 | 51.8 | -3.9 | -11.1 |  |
| consensus_gap | close | <1k bets | 64-49 | 56.6 | 3.4 | 6.4 |  |
| consensus_gap | close | pin $1-2k | 96-79 | 54.9 | 1.9 | 10.4 |  |
| consensus_gap | close | pin $2k+ | 137-94 | 59.3 | 1.7 | 2.5 |  |
| consensus_gap | close | pin limit <$1k | 25-21 | 54.3 | 5.1 | 3.3 |  |
| follow_move+pin_move | close | 1-3k bets | 264-261 | 50.3 | 1.4 | -1.1 |  |
| money_delta+money_moving | close | 1-3k bets | 136-185 | 42.4 | 0.2 | -8.9 |  |
| money_delta+sharp_gap | close | 1-3k bets | 136-184 | 42.5 | 0.4 | -8.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 548-612 | 47.2 | -0.6 | -7.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 139-72 | 65.9 | 5.9 | 3.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 179-259 | 40.9 | -1.3 | -6.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 92-112 | 45.1 | 1.8 | -0.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 63-46 | 57.8 | 5.4 | 1.8 |  |
| follow_move+money_level | close | 1-3k bets | 276-218 | 55.9 | 0.9 | -3.8 |  |
| money_level+money_moving | close | 1-3k bets | 371-330 | 52.9 | 0.7 | -5.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 363-329 | 52.5 | 0.4 | -5.8 |  |
| consensus_gap+money_moving | close | 1-3k bets | 78-73 | 51.7 | 1.5 | -1.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 54-34 | 61.4 | 10.7 | 21.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 66-54 | 55.0 | 6.5 | 10.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 79-75 | 51.3 | 1.4 | -2.1 |  |
| follow_move+money_moving | close | 1-3k bets | 286-323 | 47.0 | -0.6 | -5.1 |  |
| follow_move+pin_value | close | 1-3k bets | 93-71 | 56.7 | 6.5 | 13.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 286-325 | 46.8 | -0.7 | -5.6 |  |
| money_level+pin_move | close | 1-3k bets | 180-145 | 55.4 | 2.6 | 0.8 |  |
| money_level+pin_value | close | 1-3k bets | 134-110 | 54.9 | 4.7 | 2.4 |  |
| money_moving+pin_move | close | 1-3k bets | 197-193 | 50.5 | 3.1 | 0.8 |  |
| money_moving+pin_value | close | 1-3k bets | 118-107 | 52.4 | 3.8 | 2.7 |  |
| pin_move+pin_value | close | 1-3k bets | 111-99 | 52.9 | 2.7 | -0.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 194-198 | 49.5 | 2.2 | -1.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 117-110 | 51.5 | 2.8 | 1.0 |  |
| follow_move+money_delta | close | 1-3k bets | 100-127 | 44.1 | 0.6 | -8.1 |  |
| money_delta+pin_move | close | 1-3k bets | 70-75 | 48.3 | 4.6 | -4.1 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 54-92 | 37.0 | -4.0 | -18.7 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 138-179 | 43.5 | 1.6 | -2.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 98-148 | 39.8 | -1.2 | -5.6 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 137-173 | 44.2 | 2.2 | -0.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 78-131 | 37.3 | -2.6 | -8.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 97-151 | 39.1 | -2.0 | -7.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 138-179 | 43.5 | 1.6 | -2.3 |  |
| money_delta+money_level | close | 1-3k bets | 47-38 | 55.3 | 8.3 | 8.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 10-21 | 32.3 | -6.9 | -32.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 14-14 | 50.0 | 10.0 | 3.2 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 68-100 | 40.5 | -0.7 | -12.4 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 10-12 | 45.5 | 5.1 | -1.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 28-19 | 59.6 | 13.3 | 16.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 92-113 | 44.9 | 3.5 | -1.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 92-118 | 43.8 | 2.6 | -3.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 46-38 | 54.8 | 8.4 | 7.1 |  |
| consensus_gap+money_delta | close | 1-3k bets | 15-18 | 45.5 | 5.3 | 5.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 79-89 | 47.0 | 5.3 | 5.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 47-68 | 40.9 | 0.7 | -17.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 89-95 | 48.4 | 5.9 | 4.8 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 83-83 | 50.0 | 6.9 | 8.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 45-70 | 39.1 | -0.8 | -4.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 79-89 | 47.0 | 5.3 | 5.2 |  |
| money_delta+pin_value | close | 1-3k bets | 40-25 | 61.5 | 15.2 | 26.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 25-24 | 51.0 | 2.3 | 18.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 23-16 | 59.0 | 10.5 | 12.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 22-20 | 52.4 | 5.9 | 0.4 |  |
| money_level+money_moving | close | 3k+ bets | 122-146 | 45.5 | -6.5 | -16.1 |  |
| money_level+sharp_gap | close | 3k+ bets | 117-146 | 44.5 | -7.2 | -16.8 |  |
| money_moving+sharp_gap | close | 3k+ bets | 215-274 | 44.0 | -3.6 | -12.2 |  |
| follow_move+money_delta | close | 3k+ bets | 40-57 | 41.2 | -2.3 | -13.3 |  |
| follow_move+money_level | close | 3k+ bets | 96-97 | 49.7 | -6.0 | -16.2 |  |
| follow_move+money_moving | close | 3k+ bets | 111-146 | 43.2 | -4.6 | -16.0 |  |
| follow_move+pin_move | close | 3k+ bets | 112-125 | 47.3 | -2.5 | -8.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 35-44 | 44.3 | 2.9 | -4.4 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 51-77 | 39.8 | -2.3 | -15.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 108-146 | 42.5 | -4.8 | -15.5 |  |
| money_delta+money_level | close | 3k+ bets | 18-26 | 40.9 | -6.0 | -18.1 |  |
| money_delta+money_moving | close | 3k+ bets | 68-77 | 46.9 | 3.9 | 2.2 |  |
| money_delta+pin_move | close | 3k+ bets | 28-38 | 42.4 | -3.6 | -7.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 24-27 | 47.1 | 5.4 | 10.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 26-33 | 44.1 | 3.0 | -4.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 68-77 | 46.9 | 3.9 | 2.2 |  |
| money_level+pin_move | close | 3k+ bets | 55-70 | 44.0 | -11.1 | -23.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 4-10 | 28.6 | -17.8 | -44.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 7-17 | 29.2 | -17.1 | -43.8 |  |
| money_moving+pin_move | close | 3k+ bets | 72-100 | 41.9 | -6.6 | -15.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 41-53 | 43.6 | 2.3 | -1.5 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 49-76 | 39.2 | -2.9 | -16.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 38-45 | 45.8 | 2.6 | 1.1 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 32-42 | 43.2 | 0.3 | -9.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 70-101 | 40.9 | -7.1 | -16.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 35-44 | 44.3 | 2.9 | -4.4 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 42-55 | 43.3 | 1.9 | -2.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 51-77 | 39.8 | -2.3 | -15.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 61-48 | 56.0 | -4.0 | -9.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 37-45 | 45.1 | -7.3 | -17.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-46 | 43.2 | -8.5 | -19.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 85-110 | 43.6 | 1.2 | -5.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 48-61 | 44.0 | 1.1 | -4.0 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 28-37 | 43.1 | 1.7 | -5.9 |  |
| money_level+pin_value | close | 3k+ bets | 32-50 | 39.0 | -11.6 | -26.8 |  |
| money_moving+pin_value | close | 3k+ bets | 39-51 | 43.3 | -6.2 | -17.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 39-52 | 42.9 | -6.9 | -17.9 |  |
| consensus_gap+follow_move | close | 3k+ bets | 33-28 | 54.1 | -3.0 | -9.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 24-28 | 46.2 | -2.9 | -9.8 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 49-71 | 40.8 | -1.6 | -13.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 50-71 | 41.3 | -1.0 | -12.0 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 26-35 | 42.6 | 2.6 | -5.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 39-57 | 40.6 | -0.3 | -11.2 |  |
| pin_move+pin_value | close | 3k+ bets | 44-47 | 48.4 | -1.8 | -8.7 |  |
| follow_move+pin_value | close | 3k+ bets | 32-34 | 48.5 | -2.0 | -8.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 11-9 | 55.0 | 12.8 | 16.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 29-27 | 51.8 | -2.8 | -8.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 9-10 | 47.4 | 0.9 | -10.3 |  |
| money_delta+pin_value | close | 3k+ bets | 18-18 | 50.0 | 0.9 | -1.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | -5.8 | -15.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 6-9 | 40.0 | -4.1 | -24.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 6-6 | 50.0 | 6.1 | -5.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 10-10 | 50.0 | 0.7 | -5.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 8-8 | 50.0 | 0.2 | -4.7 |  |
| consensus_gap+money_level | close | <1k bets | 47-20 | 70.1 | 9.1 | 3.7 |  |
| consensus_gap+money_moving | close | <1k bets | 25-22 | 53.2 | 1.0 | 8.8 |  |
| consensus_gap+pin_value | close | <1k bets | 16-17 | 48.5 | 0.2 | 14.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 26-23 | 53.1 | 1.0 | 7.2 |  |
| follow_move+pin_move | close | <1k bets | 65-59 | 52.4 | 2.4 | 13.7 |  |
| follow_move+rlm_quiet | close | <1k bets | 56-73 | 43.4 | 0.8 | 0.5 |  |
| money_level+money_moving | close | <1k bets | 110-80 | 57.9 | 4.8 | -1.7 |  |
| money_level+pin_value | close | <1k bets | 33-32 | 50.8 | 1.0 | -4.4 |  |
| money_level+sharp_gap | close | <1k bets | 112-82 | 57.7 | 4.5 | -2.5 |  |
| money_moving+pin_value | close | <1k bets | 32-25 | 56.1 | 7.3 | 19.0 |  |
| money_moving+sharp_gap | close | <1k bets | 167-159 | 51.2 | 3.0 | 4.1 |  |
| pin_move+rlm_quiet | close | <1k bets | 25-21 | 54.3 | 9.2 | 47.9 |  |
| pin_value+sharp_gap | close | <1k bets | 31-25 | 55.4 | 6.5 | 17.8 |  |
| follow_move+money_moving | close | <1k bets | 86-66 | 56.6 | 8.4 | 16.2 |  |
| follow_move+sharp_gap | close | <1k bets | 84-66 | 56.0 | 7.7 | 15.3 |  |
| money_level+pin_move | close | <1k bets | 47-41 | 53.4 | 0.3 | -3.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 35-31 | 53.0 | 11.3 | 34.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 34-30 | 53.1 | 11.3 | 35.7 |  |
| follow_move+money_delta | close | <1k bets | 24-34 | 41.4 | -2.8 | 4.3 |  |
| follow_move+pin_rlm | close | <1k bets | 18-21 | 46.2 | 3.1 | 39.3 |  |
| follow_move+pin_value | close | <1k bets | 23-13 | 63.9 | 14.0 | 21.7 |  |
| follow_move+rlm_ratio | close | <1k bets | 40-40 | 50.0 | 7.4 | 23.1 |  |
| money_delta+money_moving | close | <1k bets | 34-50 | 40.5 | -1.0 | 19.4 |  |
| money_delta+pin_move | close | <1k bets | 9-19 | 32.1 | -12.9 | 8.2 |  |
| money_delta+pin_rlm | close | <1k bets | 8-18 | 30.8 | -10.8 | 9.3 |  |
| money_delta+pin_value | close | <1k bets | 11-4 | 73.3 | 26.9 | 87.2 |  |
| money_delta+rlm_quiet | close | <1k bets | 16-23 | 41.0 | 0.1 | 16.6 |  |
| money_delta+rlm_ratio | close | <1k bets | 17-24 | 41.5 | -0.2 | 15.2 |  |
| money_delta+sharp_gap | close | <1k bets | 34-50 | 40.5 | -1.0 | 19.4 |  |
| money_moving+pin_move | close | <1k bets | 45-43 | 51.1 | 3.3 | 19.5 |  |
| money_moving+pin_rlm | close | <1k bets | 22-26 | 45.8 | 3.3 | 29.1 |  |
| money_moving+rlm_ratio | close | <1k bets | 40-40 | 50.0 | 7.4 | 23.1 |  |
| pin_move+pin_rlm | close | <1k bets | 22-20 | 52.4 | 8.2 | 47.5 |  |
| pin_move+pin_value | close | <1k bets | 27-27 | 50.0 | -0.2 | -5.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-17 | 51.4 | 7.0 | 55.3 |  |
| pin_move+sharp_gap | close | <1k bets | 45-43 | 51.1 | 3.3 | 19.5 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 13.3 | 19.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-12 | 55.6 | 15.4 | 79.9 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-21 | 46.2 | 3.1 | 39.3 |  |
| pin_rlm+sharp_gap | close | <1k bets | 22-26 | 45.8 | 3.3 | 29.1 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.4 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.8 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 30-28 | 51.7 | 10.7 | 36.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 40-40 | 50.0 | 7.4 | 23.1 |  |
| consensus_gap+follow_move | close | <1k bets | 19-6 | 76.0 | 17.0 | 20.1 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -2.6 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 87-47 | 64.9 | 8.0 | 5.6 |  |
| money_delta+money_level | close | <1k bets | 6-10 | 37.5 | -8.8 | -24.3 |  |
| money_level+pin_rlm | close | <1k bets | 4-7 | 36.4 | -12.5 | -31.3 |  |
| money_level+rlm_ratio | close | <1k bets | 8-9 | 47.1 | 1.3 | -8.8 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 16.7 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 23.3 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 1.6 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 54.1 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 85-94 | 47.5 | 3.6 | 8.1 |  |
| money_delta+sharp_gap | close | pin $1-2k | 85-94 | 47.5 | 3.6 | 8.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 307-333 | 48.0 | -0.0 | -2.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 39-21 | 65.0 | 10.7 | 13.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 61-44 | 58.1 | 1.0 | -4.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 35-39 | 47.3 | -2.1 | 14.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 35-28 | 55.6 | 3.8 | 8.1 |  |
| consensus_gap+pin_value | close | pin $1-2k | 41-46 | 47.1 | -1.6 | 2.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 35-39 | 47.3 | -2.1 | 14.5 |  |
| follow_move+money_level | close | pin $1-2k | 150-127 | 54.2 | 0.6 | -4.1 |  |
| follow_move+money_moving | close | pin $1-2k | 180-172 | 51.1 | 3.1 | 3.5 |  |
| follow_move+pin_move | close | pin $1-2k | 194-202 | 49.0 | -0.3 | -0.9 |  |
| follow_move+pin_value | close | pin $1-2k | 71-63 | 53.0 | 2.9 | 0.4 |  |
| follow_move+sharp_gap | close | pin $1-2k | 181-174 | 51.0 | 2.9 | 3.2 |  |
| money_level+money_moving | close | pin $1-2k | 178-191 | 48.2 | -2.8 | -11.6 |  |
| money_level+pin_move | close | pin $1-2k | 119-125 | 48.8 | -3.4 | -10.2 |  |
| money_level+pin_value | close | pin $1-2k | 94-92 | 50.5 | 0.7 | -5.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 175-192 | 47.7 | -3.2 | -12.2 |  |
| money_moving+pin_move | close | pin $1-2k | 144-145 | 49.8 | 1.4 | 3.2 |  |
| money_moving+pin_value | close | pin $1-2k | 82-79 | 50.9 | 2.1 | 3.8 |  |
| pin_move+pin_value | close | pin $1-2k | 80-85 | 48.5 | -1.8 | -8.3 |  |
| pin_move+sharp_gap | close | pin $1-2k | 144-151 | 48.8 | 0.7 | 1.3 |  |
| pin_value+sharp_gap | close | pin $1-2k | 81-78 | 50.9 | 2.2 | 3.9 |  |
| follow_move+money_delta | close | pin $1-2k | 67-76 | 46.9 | 1.2 | -2.2 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 110-131 | 45.6 | 0.9 | -0.2 |  |
| money_delta+pin_move | close | pin $1-2k | 54-51 | 51.4 | 5.5 | 8.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 38-54 | 41.3 | -2.4 | -9.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 77-84 | 47.8 | 2.1 | 8.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 68-65 | 51.1 | 6.2 | 17.3 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 95-92 | 50.8 | 6.2 | 12.0 |  |
| pin_move+pin_rlm | close | pin $1-2k | 75-68 | 52.4 | 7.1 | 18.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 71-61 | 53.8 | 8.1 | 22.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 44-50 | 46.8 | 3.0 | 16.2 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 68-65 | 51.1 | 6.2 | 17.3 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 75-79 | 48.7 | 4.4 | 10.1 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 58-66 | 46.8 | 3.3 | 11.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 72-77 | 48.3 | 4.1 | 10.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 95-92 | 50.8 | 6.2 | 12.0 |  |
| money_delta+money_level | close | pin $1-2k | 26-24 | 52.0 | 4.2 | 1.1 |  |
| money_delta+pin_rlm | close | pin $1-2k | 40-44 | 47.6 | 4.5 | 3.7 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 47-53 | 47.0 | 3.3 | 1.4 |  |
| money_level+pin_rlm | close | pin $1-2k | 16-15 | 51.6 | 4.9 | 1.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 25-20 | 55.6 | 8.8 | 7.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 74-74 | 50.0 | 5.4 | 13.2 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 94-88 | 51.6 | 6.9 | 14.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 73-77 | 48.7 | 4.5 | 11.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 8-7 | 53.3 | 10.5 | 4.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 22-26 | 45.8 | -3.4 | -11.5 |  |
| money_delta+pin_value | close | pin $1-2k | 29-18 | 61.7 | 14.7 | 37.6 |  |
| consensus_gap+money_delta | close | pin $1-2k | 10-6 | 62.5 | 22.4 | 129.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 8-4 | 66.7 | 22.8 | 31.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 18-13 | 58.1 | 9.1 | 11.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 19-13 | 59.4 | 10.7 | 13.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 6-3 | 66.7 | 20.1 | 33.6 |  |
| follow_move+pin_move | close | pin $2k+ | 193-188 | 50.7 | 1.5 | 0.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 94-58 | 61.8 | -1.1 | -5.1 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 95-128 | 42.6 | 4.2 | 6.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 68-87 | 43.9 | 4.5 | 4.9 |  |
| money_level+money_moving | close | pin $2k+ | 187-195 | 49.0 | -3.5 | -10.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 182-197 | 48.0 | -4.3 | -12.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 278-348 | 44.4 | -2.0 | -8.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 46-36 | 56.1 | 8.0 | 12.1 |  |
| follow_move+money_level | close | pin $2k+ | 142-113 | 55.7 | -2.6 | -8.9 |  |
| follow_move+money_moving | close | pin $2k+ | 133-168 | 44.2 | -2.1 | -8.9 |  |
| follow_move+sharp_gap | close | pin $2k+ | 127-167 | 43.2 | -2.7 | -9.9 |  |
| money_level+pin_move | close | pin $2k+ | 119-92 | 56.4 | 0.3 | -2.6 |  |
| money_moving+pin_move | close | pin $2k+ | 124-144 | 46.3 | -0.2 | -3.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 122-145 | 45.7 | -0.6 | -4.5 |  |
| money_delta+money_level | close | pin $2k+ | 23-23 | 50.0 | 4.6 | 2.6 |  |
| money_delta+money_moving | close | pin $2k+ | 74-110 | 40.2 | 1.0 | -4.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 74-110 | 40.2 | 1.0 | -4.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 49-53 | 48.0 | -4.2 | -10.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 48-54 | 47.1 | -4.8 | -10.8 |  |
| money_level+pin_value | close | pin $2k+ | 55-57 | 49.1 | -1.6 | -8.6 |  |
| money_moving+pin_value | close | pin $2k+ | 60-67 | 47.2 | -1.1 | -7.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 60-70 | 46.2 | -2.5 | -9.8 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 9-15 | 37.5 | -1.9 | -21.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 14-14 | 50.0 | 4.8 | -3.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 58-93 | 38.4 | 2.3 | -3.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 58-95 | 37.9 | 1.8 | -5.0 |  |
| follow_move+money_delta | close | pin $2k+ | 43-66 | 39.4 | -0.7 | -11.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 53-87 | 37.9 | 1.2 | -6.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 26-48 | 35.1 | -1.4 | -14.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 53-86 | 38.1 | 1.5 | -5.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 53-87 | 37.9 | 1.2 | -6.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 15-20 | 42.9 | -1.2 | -14.7 |  |
| consensus_gap+follow_move | close | pin $2k+ | 44-26 | 62.9 | 3.1 | 2.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 46-31 | 59.7 | 5.6 | 10.3 |  |
| follow_move+pin_value | close | pin $2k+ | 41-28 | 59.4 | 8.8 | 25.8 |  |
| pin_move+pin_value | close | pin $2k+ | 63-54 | 53.8 | 3.9 | 1.0 |  |
| follow_move+pin_rlm | close | pin $2k+ | 46-68 | 40.4 | 4.6 | 1.7 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 46-68 | 40.4 | 4.6 | 1.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 12-9 | 57.1 | 7.8 | 54.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 46-74 | 38.3 | 2.3 | -2.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 45-74 | 37.8 | 1.6 | -3.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 26-48 | 35.1 | -2.1 | -14.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 34-62 | 35.4 | 1.7 | -3.3 |  |
| money_delta+pin_move | close | pin $2k+ | 41-61 | 40.2 | -1.3 | -8.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 29-55 | 34.5 | -1.6 | -12.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 51-67 | 43.2 | 5.8 | 5.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 44-59 | 42.7 | 5.0 | 2.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 33-55 | 37.5 | 3.7 | 2.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 11-13 | 45.8 | 3.9 | -3.3 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 6-8 | 42.9 | -0.1 | -9.1 |  |
| money_delta+pin_value | close | pin $2k+ | 23-23 | 50.0 | 3.9 | 5.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 6-5 | 54.5 | 14.7 | 18.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 8-5 | 61.5 | 12.8 | 16.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 12-13 | 48.0 | 3.3 | -9.2 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 11-7 | 61.1 | 12.1 | 16.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 12-11 | 52.2 | 1.9 | -1.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 13-16 | 44.8 | -3.9 | -14.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 20-17 | 54.1 | 4.5 | 2.5 |  |
| follow_move+money_level | close | pin limit <$1k | 52-52 | 50.0 | -0.4 | -5.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 67-64 | 51.1 | 1.4 | -2.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 36-28 | 56.2 | 6.1 | 6.9 |  |
| money_level+money_moving | close | pin limit <$1k | 59-58 | 50.4 | 0.3 | -4.1 |  |
| money_level+pin_value | close | pin limit <$1k | 50-44 | 53.2 | 2.9 | 0.7 |  |
| money_moving+pin_value | close | pin limit <$1k | 47-38 | 55.3 | 5.5 | 5.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 54-58 | 48.2 | -1.6 | -7.7 |  |
| money_level+pin_move | close | pin limit <$1k | 44-42 | 51.2 | 1.0 | -2.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 106-102 | 51.0 | 1.2 | -2.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 39-35 | 52.7 | 2.6 | 0.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 49-41 | 54.4 | 4.9 | 5.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 46-50 | 47.9 | -1.8 | -8.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 5-3 | 62.5 | 15.1 | 20.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 11-10 | 52.4 | 3.3 | -0.4 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 2-3 | 40.0 | -5.9 | -21.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-3 | 57.1 | 10.2 | 10.4 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 3-3 | 50.0 | 3.5 | -3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 13-17 | 43.3 | -5.4 | -17.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 20-21 | 48.8 | -0.5 | -6.1 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 18-21 | 46.2 | -3.1 | -11.3 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 39-31 | 55.7 | 6.3 | 7.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 66-63 | 51.2 | 1.4 | -2.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 30-29 | 50.8 | 1.4 | -2.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 12-20 | 37.5 | -11.6 | -28.0 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 10-14 | 41.7 | -7.2 | -19.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 14-7 | 66.7 | 17.9 | 28.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 17-17 | 50.0 | 0.9 | -3.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 30-29 | 50.8 | 1.4 | -2.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 23-25 | 47.9 | -1.4 | -7.8 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 30-22 | 57.7 | 8.4 | 11.3 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 38-30 | 55.9 | 6.4 | 7.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 23-25 | 47.9 | -1.4 | -7.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 20-23 | 46.5 | -2.8 | -10.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 18-22 | 45.0 | -4.3 | -13.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 43-49 | 46.7 | -2.9 | -10.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 9-12 | 42.9 | -6.0 | -17.2 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 18-21 | 46.2 | -3.1 | -11.3 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 23-25 | 47.9 | -1.4 | -7.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 27-19 | 58.7 | 9.4 | 13.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 30-22 | 57.7 | 8.4 | 11.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 39-31 | 55.7 | 6.3 | 7.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 17-6 | 73.9 | 24.2 | 41.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 13-8 | 61.9 | 12.2 | 18.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 9-8 | 52.9 | 3.2 | 1.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 46-40 | 53.5 | 3.7 | 1.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 55-57 | 49.1 | -1.0 | -6.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 7-7 | 50.0 | 0.3 | -4.3 |  |
| money_delta+money_level | close | pin limit <$1k | 3-12 | 20.0 | -29.7 | -61.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 6-7 | 46.2 | -3.6 | -11.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 8-10 | 44.4 | -5.3 | -14.7 |  |
| rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.1 | 20.8 | 0.61 |
| rlm_quiet | early | pin $1-2k | 3-3 | 50.0 | 12.7 | 13.4 | 0.03 |
| rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.3 | -4.5 | 0.25 |
| pin_move | early | <1k bets | 16-23 | 41.0 | -9.7 | -19.0 | 0.15 |
| pin_move | early | pin $1-2k | 6-11 | 35.3 | -17.1 | -27.0 | 0.36 |
| pin_move | early | pin limit <$1k | 10-15 | 40.0 | -10.0 | -23.3 | 0.37 |
| money_delta | early | <1k bets | 4-5 | 44.4 | 7.3 | 16.3 | 3.02 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -30.9 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| follow_move | early | <1k bets | 609-540 | 53.0 | 3.2 | 1.6 | 0.07 |
| follow_move | early | pin $1-2k | 20-22 | 47.6 | 2.7 | 0.7 | -0.49 |
| follow_move | early | pin limit <$1k | 23-26 | 46.9 | -2.3 | -8.1 | -0.21 |
| rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.1 | 48.9 | 0.47 |
| rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| money_level | early | <1k bets | 109-79 | 58.0 | 0.1 | -8.4 | -0.34 |
| money_level | early | pin $1-2k | 5-6 | 45.5 | -11.1 | -18.8 | -0.03 |
| money_level | early | pin limit <$1k | 10-7 | 58.8 | 10.9 | 14.1 | 0.34 |
| sharp_gap | early | <1k bets | 87-79 | 52.4 | 2.8 | 10.1 | 0.16 |
| sharp_gap | early | pin $1-2k | 3-8 | 27.3 | -26.6 | -53.7 | -0.63 |
| sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.0 | 25.0 | 0.41 |
| money_moving | early | <1k bets | 71-55 | 56.3 | 7.2 | 22.3 | 0.35 |
| money_moving | early | pin $1-2k | 1-4 | 20.0 | -30.8 | -57.2 | 0.38 |
| money_moving | early | pin limit <$1k | 12-2 | 85.7 | 35.9 | 64.3 | 0.05 |
| pin_value | early | <1k bets | 32-32 | 50.0 | 0.2 | -5.6 | 0.13 |
| pin_value | early | pin $1-2k | 9-14 | 39.1 | -9.9 | -26.8 | 0.38 |
| pin_value | early | pin limit <$1k | 24-19 | 55.8 | 5.7 | 5.7 | 0.02 |
| consensus_gap | early | <1k bets | 318-291 | 52.2 | 0.2 | -4.2 | 0.5 |
| consensus_gap | early | pin $1-2k | 17-10 | 63.0 | 9.5 | 14.8 | 0.36 |
| consensus_gap | early | pin limit <$1k | 11-8 | 57.9 | 7.6 | 9.5 | 0.14 |
| follow_move+money_level | early | <1k bets | 44-23 | 65.7 | 7.3 | -2.0 | 0.02 |
| follow_move+sharp_gap | early | <1k bets | 39-32 | 54.9 | 6.8 | 28.1 | 0.42 |
| money_level+sharp_gap | early | <1k bets | 61-44 | 58.1 | 2.7 | -5.1 | -0.17 |
| follow_move+money_moving | early | <1k bets | 32-26 | 55.2 | 6.8 | 36.8 | 0.49 |
| money_level+money_moving | early | <1k bets | 37-21 | 63.8 | 8.4 | 4.9 | 0.13 |
| consensus_gap+money_level | early | <1k bets | 37-22 | 62.7 | 0.3 | -4.9 | -0.39 |
| follow_move+rlm_quiet | early | <1k bets | 36-48 | 42.9 | 4.1 | 20.8 | 0.61 |
| follow_move+rlm_ratio | early | <1k bets | 16-21 | 43.2 | 3.1 | 48.9 | 0.47 |
| rlm_quiet+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 8.0 | 81.2 | 0.22 |
| rlm_quiet+sharp_gap | early | <1k bets | 13-17 | 43.3 | 4.3 | 63.4 | 0.54 |
| rlm_ratio+sharp_gap | early | <1k bets | 16-21 | 43.2 | 3.1 | 48.9 | 0.47 |
| consensus_gap+follow_move | early | <1k bets | 53-34 | 60.9 | 6.3 | 15.4 | 1.11 |
| money_moving+rlm_quiet | early | <1k bets | 14-16 | 46.7 | 5.7 | 69.5 | 0.77 |
| money_moving+rlm_ratio | early | <1k bets | 11-9 | 55.0 | 16.3 | 121.3 | 1.53 |
| money_moving+sharp_gap | early | <1k bets | 46-35 | 56.8 | 9.5 | 38.4 | 0.5 |
| consensus_gap+money_moving | early | <1k bets | 15-8 | 65.2 | 11.9 | 45.6 | 1.0 |
| consensus_gap+sharp_gap | early | <1k bets | 23-21 | 52.3 | -3.0 | 2.1 | -0.1 |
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
| money_level+pin_move | early | <1k bets | 2-4 | 33.3 | -13.0 | -35.8 | 0.17 |
| money_level+pin_value | early | <1k bets | 3-3 | 50.0 | -3.4 | -4.5 | 0.78 |
| pin_move+pin_value | early | <1k bets | 7-11 | 38.9 | -11.6 | -25.7 | 0.23 |
| money_moving+pin_value | early | <1k bets | 4-2 | 66.7 | 13.0 | 28.0 | 0.95 |
| pin_value+sharp_gap | early | <1k bets | 1-4 | 20.0 | -34.7 | -61.8 | 1.34 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 59.7 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-3 | 0.0 | -43.6 | -100.0 | -0.93 |
| pin_move+sharp_gap | early | <1k bets | 0-4 | 0.0 | -40.6 | -100.0 | -0.32 |
| money_delta+rlm_quiet | early | <1k bets | 2-1 | 66.7 | 35.8 | 121.7 | 3.57 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 34.6 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| pin_move+pin_rlm | early | <1k bets | 0-2 | 0.0 | -30.9 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -30.9 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 0.0 |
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
| consensus_gap+pin_value | early | pin $1-2k | 5-2 | 71.4 | 24.4 | 32.0 | 0.14 |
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
| consensus_gap+money_level | early | pin $1-2k | 4-1 | 80.0 | 18.5 | 39.9 | -0.7 |
| consensus_gap+sharp_gap | early | pin $1-2k | 3-1 | 75.0 | 15.4 | 27.3 | -1.95 |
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
| follow_move+pin_move | early | pin limit <$1k | 5-7 | 41.7 | -6.7 | -20.1 | 0.75 |
| follow_move+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 17.8 | -0.69 |
| consensus_gap+money_level | early | pin limit <$1k | 3-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -1.1 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 15.5 | 21.7 | 0.04 |
| follow_move+money_moving | early | pin limit <$1k | 6-2 | 75.0 | 27.6 | 47.6 | 0.09 |
| follow_move+rlm_quiet | early | pin limit <$1k | 2-2 | 50.0 | 0.3 | -4.5 | 0.25 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-3 | 62.5 | 17.4 | 23.7 | 0.34 |
| money_level+pin_move | early | pin limit <$1k | 1-4 | 20.0 | -26.4 | -61.8 | 0.4 |
| money_level+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.4 | 26.6 | 0.33 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 17.0 | 27.3 | 0.0 |
| money_moving+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 39.9 | 71.0 | -0.29 |
| pin_move+pin_value | early | pin limit <$1k | 6-8 | 42.9 | -8.3 | -17.6 | 0.3 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.3 | 92.3 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 5-3 | 62.5 | 17.3 | 23.7 | 0.21 |
| follow_move+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_level+money_moving | early | pin limit <$1k | 6-0 | 100.0 | 53.1 | 96.1 | -0.22 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| money_level+sharp_gap | early | pin limit <$1k | 8-4 | 66.7 | 19.7 | 29.9 | 0.56 |
| money_moving+pin_value | early | pin limit <$1k | 5-0 | 100.0 | 50.2 | 91.0 | 0.4 |
| money_moving+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 59.7 | 106.5 | -0.65 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-2 | 50.0 | -0.2 | -5.5 | 0.75 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 34.7 | 51.0 | 0.68 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -43.8 | -100.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -2.4 | 1.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -30.9 | -100.0 | 0.0 |
| pin_move+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 0.0 |
