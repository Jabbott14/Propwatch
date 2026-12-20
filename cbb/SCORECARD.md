# CBB scorecard

Generated 2026-12-20 00:05 UTC. 1808 graded games (35 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1109 on or after it (forward).**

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
sample ran **48.0% favourites** (n=1805) and **50.0% overs** (n=1808) and **72.5% moneyline favourites** (n=1616).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1109 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 49-69 | 41.5 | 38.4 | 3.1 | +12.17 | 10.3 | 0.39 | 40.7 | DROP: below break-even |
| pin_move | both | 22-36 | 37.9 | 51.0 | -13.1 | -14.94 | -25.8 | 0.33 | 43.1 | DROP: below break-even |
| money_delta | both | 8-8 | 50.0 | 37.7 | 12.3 | +6.54 | 40.9 | 1.67 | 68.8 | keep collecting (16/30) |
| pin_rlm | both | 1-8 | 11.1 | 40.0 | -28.9 | -7.0 | -77.8 | 0.08 | 44.4 | keep collecting (9/30) |
| follow_move | both | 953-851 | 52.8 | 49.7 | 3.1 | -9.8 | -0.5 | 0.08 | 38.9 | no edge shown yet |
| rlm_ratio | both | 24-32 | 42.9 | 37.8 | 5.0 | +18.79 | 33.5 | 0.32 | 50.0 | no edge shown yet |
| money_level | both | 180-116 | 60.8 | 57.9 | 2.9 | -4.86 | -1.6 | -0.07 | 38.5 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 138-131 | 51.3 | 48.9 | 2.4 | +9.0 | 3.3 | 0.11 | 40.5 | no edge shown yet |
| money_moving | both | 111-85 | 56.6 | 49.3 | 7.3 | +34.97 | 17.8 | 0.29 | 44.4 | no edge shown yet |
| pin_value | both | 43-52 | 45.3 | 50.0 | -4.8 | -13.84 | -14.6 | 0.08 | 35.8 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 468-440 | 51.5 | 52.9 | -1.4 | -74.96 | -8.3 | 0.46 | 45.8 | no edge shown yet |
| follow_move+money_level | both | 83-35 | 70.3 | 58.1 | 12.2 | +11.35 | 9.6 | 0.33 | 44.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 67-54 | 55.4 | 47.9 | 7.4 | +21.47 | 17.7 | 0.4 | 43.8 | no edge shown yet |
| money_level+sharp_gap | both | 100-68 | 59.5 | 55.1 | 4.5 | -0.56 | -0.3 | 0.02 | 38.7 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | both | 52-37 | 58.4 | 48.5 | 9.9 | +27.1 | 30.5 | 0.55 | 46.1 | no edge shown yet |
| money_level+money_moving | both | 65-36 | 64.4 | 54.8 | 9.6 | +11.8 | 11.7 | 0.28 | 45.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 53-32 | 62.4 | 63.4 | -1.0 | -6.9 | -8.1 | -0.1 | 34.1 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 49-69 | 41.5 | 38.4 | 3.1 | +12.17 | 10.3 | 0.39 | 40.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 24-32 | 42.9 | 37.8 | 5.0 | +18.79 | 33.5 | 0.32 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 16-21 | 43.2 | 35.7 | 7.5 | +21.29 | 57.5 | 0.0 | 43.2 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 19-27 | 41.3 | 37.6 | 3.7 | +18.19 | 39.5 | 0.25 | 41.3 | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 24-32 | 42.9 | 37.8 | 5.0 | +18.79 | 33.5 | 0.32 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 76-46 | 62.3 | 56.4 | 5.9 | +15.42 | 12.6 | 1.04 | 55.7 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 17-21 | 44.7 | 39.7 | 5.1 | +19.73 | 51.9 | 0.67 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | both | 15-13 | 53.6 | 35.9 | 17.7 | +25.93 | 92.6 | 1.33 | 64.3 | keep collecting (28/30) |
| money_moving+sharp_gap | both | 66-52 | 55.9 | 46.5 | 9.5 | +36.79 | 31.2 | 0.39 | 47.5 | no edge shown yet |
| consensus_gap+money_moving | both | 22-13 | 62.9 | 53.7 | 9.2 | +9.57 | 27.4 | 0.76 | 51.4 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-28 | 54.1 | 55.3 | -1.2 | -1.75 | -2.9 | -0.07 | 34.4 | no edge shown yet |
| money_level+rlm_ratio | both | 8-11 | 42.1 | 42.0 | 0.1 | -2.5 | -13.2 | 0.94 | 63.2 | keep collecting (19/30) |
| follow_move+pin_move | both | 12-17 | 41.4 | 49.1 | -7.7 | -4.33 | -14.9 | 0.24 | 37.9 | keep collecting (29/30) |
| follow_move+money_delta | both | 6-4 | 60.0 | 41.4 | 18.6 | +4.43 | 44.3 | 1.48 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 3-3 | 50.0 | 38.6 | 11.4 | +4.11 | 68.5 | 1.3 | 83.3 | keep collecting (6/30) |
| money_delta+money_moving | both | 8-8 | 50.0 | 37.7 | 12.3 | +6.54 | 40.9 | 1.67 | 68.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-4 | 50.0 | 38.7 | 11.3 | +2.56 | 32.0 | 1.85 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 6-8 | 42.9 | 35.7 | 7.2 | +4.67 | 33.3 | 1.91 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 12-10 | 54.5 | 50.1 | 4.5 | +0.85 | 3.9 | -0.64 | 13.6 | keep collecting (22/30) |
| consensus_gap+pin_move | both | 6-3 | 66.7 | 57.1 | 9.6 | +2.09 | 23.3 | -0.02 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 19-17 | 52.8 | 48.8 | 4.0 | -0.4 | -1.1 | 0.15 | 30.6 | no edge shown yet |
| money_level+pin_move | both | 5-8 | 38.5 | 49.8 | -11.4 | -3.35 | -25.8 | 0.05 | 30.8 | keep collecting (13/30) |
| money_level+pin_value | both | 10-8 | 55.6 | 51.3 | 4.3 | +0.92 | 5.1 | 0.37 | 33.3 | keep collecting (18/30) |
| pin_move+pin_value | both | 8-17 | 32.0 | 50.6 | -18.6 | -9.78 | -39.1 | 0.25 | 40.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.1 | 11.5 | +2.31 | 21.0 | 0.79 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | both | 4-9 | 30.8 | 51.6 | -20.9 | -5.5 | -42.3 | 0.52 | 38.5 | keep collecting (13/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 38.9 | 11.1 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 4-0 | 100.0 | 39.1 | 60.9 | +12.04 | 301.0 | 0.15 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.0 | -60.0 | -0.34 | 40.0 | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 54.9 | -29.9 | -2.0 | -50.0 | 0.8 | 50.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.0 | -60.0 | -0.34 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-8 | 11.1 | 40.0 | -28.9 | -7.0 | -77.8 | 0.08 | 44.4 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 2-11 | 15.4 | 44.9 | -29.5 | -9.15 | -70.4 | 0.45 | 38.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 3-3 | 50.0 | 35.7 | 14.3 | +2.56 | 42.6 | 1.97 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.6 | 34.4 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 6-5 | 54.5 | 52.0 | 2.6 | +0.54 | 4.9 | 0.15 | 45.5 | keep collecting (11/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 38.7 | -22.0 | -4.0 | -66.7 | 0.13 | 33.3 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 34.7 | -1.4 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 2-4 | 33.3 | 50.4 | -17.1 | -2.21 | -36.8 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 50.1 | -16.8 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.0 | 12.0 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 49.3 | -16.0 | -1.0 | -33.3 | -0.33 | 33.3 | keep collecting (3/30) |
| money_delta+pin_move | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 25-49 | 33.8 | 31.7 | 2.1 | +10.0 | 13.5 | 0.45 | 39.2 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.6 | 10.4 | +0.82 | 16.4 | 0.2 | 40.0 | keep collecting (5/30) |
| rlm_quiet | total | 21-18 | 53.8 | 49.7 | 4.1 | +1.35 | 3.5 | 0.28 | 43.6 | no edge shown yet |
| pin_move | moneyline | 4-9 | 30.8 | 55.0 | -24.3 | -4.38 | -33.7 | 1.03 | 61.5 | keep collecting (13/30) |
| pin_move | spread | 7-11 | 38.9 | 49.5 | -10.6 | -4.68 | -26.0 | 0.22 | 27.8 | keep collecting (18/30) |
| pin_move | total | 11-16 | 40.7 | 50.1 | -9.3 | -5.87 | -21.7 | 0.07 | 44.4 | keep collecting (27/30) |
| money_delta | moneyline | 3-6 | 33.3 | 28.1 | 5.2 | +3.85 | 42.8 | 1.74 | 88.9 | keep collecting (9/30) |
| money_delta | spread | 3-0 | 100.0 | 50.7 | 49.3 | +2.87 | 95.7 | 0.0 | 0.0 | keep collecting (3/30) |
| money_delta | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.18 | -4.5 | 2.75 | 75.0 | keep collecting (4/30) |
| pin_rlm | moneyline | 0-8 | 0.0 | 39.1 | -39.1 | -8.0 | -100.0 | 0.09 | 50.0 | keep collecting (8/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 353-300 | 54.1 | 49.0 | 5.1 | -12.98 | -2.0 | 0.02 | 41.0 | no edge shown yet |
| follow_move | spread | 265-238 | 52.7 | 50.3 | 2.4 | +9.96 | 2.0 | 0.0 | 31.4 | no edge shown yet |
| follow_move | total | 335-313 | 51.7 | 50.0 | 1.7 | -6.77 | -1.0 | 0.2 | 42.4 | no edge shown yet |
| rlm_ratio | moneyline | 12-23 | 34.3 | 30.6 | 3.7 | +16.74 | 47.8 | -0.0 | 42.9 | DROP: below break-even |
| rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 11-7 | 61.1 | 49.8 | 11.4 | +3.05 | 16.9 | 0.72 | 66.7 | keep collecting (18/30) |
| money_level | moneyline | 103-51 | 66.9 | 65.1 | 1.8 | -9.83 | -6.4 | -0.08 | 40.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 10-10 | 50.0 | 49.2 | 0.8 | -0.81 | -4.1 | 0.25 | 30.0 | keep collecting (20/30) |
| money_level | total | 67-55 | 54.9 | 50.2 | 4.7 | +5.79 | 4.7 | -0.1 | 36.9 | no edge shown yet |
| sharp_gap | moneyline | 72-67 | 51.8 | 48.0 | 3.8 | +12.86 | 9.3 | -0.14 | 40.3 | no edge shown yet |
| sharp_gap | spread | 7-13 | 35.0 | 49.4 | -14.4 | -6.65 | -33.2 | 0.65 | 45.0 | keep collecting (20/30) |
| sharp_gap | total | 59-51 | 53.6 | 50.0 | 3.6 | +2.8 | 2.5 | 0.33 | 40.0 | no edge shown yet |
| money_moving | moneyline | 54-42 | 56.2 | 48.6 | 7.6 | +25.73 | 26.8 | 0.25 | 50.0 | no edge shown yet |
| money_moving | spread | 7-8 | 46.7 | 50.1 | -3.5 | -1.59 | -10.6 | 0.6 | 33.3 | keep collecting (15/30) |
| money_moving | total | 50-35 | 58.8 | 50.0 | 8.9 | +10.83 | 12.7 | 0.27 | 40.0 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.3 | -57.3 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 18-26 | 40.9 | 49.4 | -8.5 | -10.38 | -23.6 | 0.2 | 34.1 | DROP: below break-even |
| pin_value | total | 25-23 | 52.1 | 50.1 | 2.0 | -0.46 | -0.9 | -0.21 | 33.3 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 227-216 | 51.2 | 56.3 | -5.0 | -63.81 | -14.4 | 0.49 | 47.9 | no edge shown yet |
| consensus_gap | spread | 104-86 | 54.7 | 49.2 | 5.5 | +3.44 | 1.8 | 0.29 | 39.5 | no edge shown yet |
| consensus_gap | total | 137-138 | 49.8 | 50.0 | -0.2 | -14.59 | -5.3 | 0.52 | 46.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 44-20 | 68.8 | 67.8 | 1.0 | -2.87 | -4.5 | -0.11 | 40.6 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 25-49 | 33.8 | 31.7 | 2.1 | +10.0 | 13.5 | 0.45 | 39.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-23 | 34.3 | 30.6 | 3.7 | +16.74 | 47.8 | -0.0 | 42.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 33-26 | 55.9 | 45.9 | 10.0 | +18.38 | 31.1 | 0.19 | 39.0 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-17 | 34.6 | 29.8 | 4.8 | +18.88 | 72.6 | -0.11 | 38.5 | keep collecting (26/30) |
| rlm_quiet+sharp_gap | moneyline | 10-18 | 35.7 | 29.7 | 6.0 | +18.92 | 67.6 | 0.09 | 39.3 | keep collecting (28/30) |
| rlm_ratio+sharp_gap | moneyline | 12-23 | 34.3 | 30.6 | 3.7 | +16.74 | 47.8 | -0.0 | 42.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 48-26 | 64.9 | 60.6 | 4.2 | +10.29 | 13.9 | 0.99 | 52.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 15-7 | 68.2 | 56.0 | 12.2 | +9.27 | 42.1 | 0.66 | 50.0 | keep collecting (22/30) |
| consensus_gap+sharp_gap | moneyline | 25-16 | 61.0 | 58.0 | 3.0 | +3.16 | 7.7 | -0.13 | 39.0 | no edge shown yet |
| money_level+money_moving | moneyline | 34-16 | 68.0 | 59.6 | 8.4 | +3.51 | 7.0 | 0.38 | 50.0 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 55-30 | 64.7 | 60.0 | 4.7 | -3.4 | -4.0 | -0.18 | 37.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 32-29 | 52.5 | 43.2 | 9.3 | +28.8 | 47.2 | 0.36 | 52.5 | no edge shown yet |
| follow_move+money_level | moneyline | 46-14 | 76.7 | 66.0 | 10.6 | -1.37 | -2.3 | 0.34 | 43.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 28-20 | 58.3 | 47.3 | 11.1 | +22.04 | 45.9 | 0.47 | 45.8 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 9-15 | 37.5 | 33.6 | 3.9 | +18.37 | 76.5 | 0.85 | 50.0 | keep collecting (24/30) |
| money_moving+rlm_ratio | moneyline | 10-10 | 50.0 | 30.3 | 19.7 | +24.29 | 121.5 | 1.31 | 65.0 | keep collecting (20/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.1 | -39.1 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.3 | -57.3 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 3-6 | 33.3 | 33.0 | 0.3 | -2.14 | -23.8 | 0.31 | 55.6 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 39.1 | -39.1 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-8 | 0.0 | 39.1 | -39.1 | -8.0 | -100.0 | 0.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-6 | 33.3 | 28.1 | 5.2 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 3-6 | 33.3 | 28.1 | 5.2 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.1 | 5.2 | +3.2 | 106.7 | 1.6 | 100.0 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 28.1 | 21.9 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 28.1 | 21.9 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 28.1 | 21.9 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-1 | 80.0 | 45.6 | 34.4 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 2-3 | 40.0 | 45.6 | -5.6 | +0.43 | 8.7 | 0.58 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.85 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 36.9 | -36.9 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-5 | 0.0 | 36.9 | -36.9 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 71.9 | -5.2 | +0.55 | 18.4 | 0.93 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 28.1 | 71.9 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 7-4 | 63.6 | 49.0 | 14.6 | +2.43 | 22.1 | 0.45 | 27.3 | keep collecting (11/30) |
| follow_move+money_moving | spread | 4-3 | 57.1 | 50.3 | 6.8 | +0.72 | 10.3 | 1.0 | 28.6 | keep collecting (7/30) |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 5-5 | 50.0 | 49.2 | 0.8 | -0.47 | -4.7 | 0.9 | 40.0 | keep collecting (10/30) |
| money_level+money_moving | spread | 4-5 | 44.4 | 49.3 | -4.8 | -1.33 | -14.8 | 0.67 | 33.3 | keep collecting (9/30) |
| money_level+rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.1 | -8.0 | -3.65 | -21.5 | 0.53 | 35.3 | keep collecting (17/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| money_moving+sharp_gap | spread | 4-7 | 36.4 | 49.8 | -13.4 | -3.33 | -30.3 | 0.82 | 45.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.29 | -4.9 | -0.5 | 0.0 | keep collecting (6/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 48.9 | -23.9 | -4.32 | -54.0 | 0.5 | 37.5 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 9-7 | 56.2 | 48.4 | 7.8 | +0.58 | 3.7 | 0.19 | 25.0 | keep collecting (16/30) |
| follow_move+pin_move | spread | 4-4 | 50.0 | 49.5 | 0.5 | -0.3 | -3.8 | 0.0 | 12.5 | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.68 | 22.7 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-5 | 37.5 | 49.5 | -12.0 | -2.41 | -30.1 | 1.12 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.9 | 26.1 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.6 | -29.6 | -3.15 | -63.1 | 0.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.6 | 10.4 | +0.82 | 16.4 | 0.2 | 40.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-2 | 33.3 | 47.9 | -14.5 | -1.15 | -38.4 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-2 | 33.3 | 47.9 | -14.5 | -1.15 | -38.4 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.2 | -24.0 | 0.0 | 20.0 | keep collecting (5/30) |
| money_moving+pin_move | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | spread | 3-0 | 100.0 | 50.7 | 49.3 | +2.87 | 95.7 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 3-0 | 100.0 | 50.7 | 49.3 | +2.87 | 95.7 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.1 | -2.1 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 30-17 | 63.8 | 50.2 | 13.6 | +10.3 | 21.9 | 0.28 | 48.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 29-23 | 55.8 | 50.0 | 5.8 | +3.56 | 6.8 | 0.54 | 50.0 | no edge shown yet |
| money_level+sharp_gap | total | 38-28 | 57.6 | 50.2 | 7.4 | +6.49 | 9.8 | 0.14 | 40.9 | no edge shown yet |
| follow_move+money_moving | total | 20-14 | 58.8 | 49.9 | 8.9 | +4.35 | 12.8 | 0.56 | 50.0 | no edge shown yet |
| money_level+money_moving | total | 27-15 | 64.3 | 50.2 | 14.1 | +9.62 | 22.9 | 0.07 | 42.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | total | 21-18 | 53.8 | 49.7 | 4.1 | +1.35 | 3.5 | 0.28 | 43.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 11-7 | 61.1 | 49.8 | 11.4 | +3.05 | 16.9 | 0.72 | 66.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 7-4 | 63.6 | 49.7 | 14.0 | +2.41 | 21.9 | 0.27 | 54.5 | keep collecting (11/30) |
| rlm_quiet+sharp_gap | total | 9-8 | 52.9 | 49.7 | 3.2 | +0.27 | 1.6 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_ratio+sharp_gap | total | 11-7 | 61.1 | 49.8 | 11.4 | +3.05 | 16.9 | 0.72 | 66.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.7 | 8.6 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.7 | 17.0 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 30-16 | 65.2 | 50.0 | 15.2 | +11.32 | 24.6 | 0.33 | 41.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 6-10 | 37.5 | 50.0 | -12.5 | -4.46 | -27.9 | 0.25 | 43.8 | keep collecting (16/30) |
| consensus_gap+follow_move | total | 25-15 | 62.5 | 49.9 | 12.6 | +7.54 | 18.9 | 1.12 | 62.5 | no edge shown yet |
| consensus_gap+money_level | total | 8-10 | 44.4 | 50.3 | -5.8 | -2.88 | -16.0 | -0.06 | 16.7 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 7-10 | 41.2 | 50.1 | -8.9 | -3.75 | -22.1 | 0.06 | 29.4 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.7 | -16.4 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.7 | -16.4 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 49.9 | 7.3 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 9-7 | 56.2 | 50.1 | 6.1 | +1.15 | 7.2 | -0.69 | 18.8 | keep collecting (16/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 10-9 | 52.6 | 50.1 | 2.5 | +0.02 | 0.1 | -0.11 | 31.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.3 | -21.7 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| money_level+pin_value | total | 8-4 | 66.7 | 50.3 | 16.4 | +3.12 | 26.0 | 0.42 | 33.3 | keep collecting (12/30) |
| pin_move+pin_value | total | 6-10 | 37.5 | 50.1 | -12.6 | -4.46 | -27.9 | 0.0 | 37.5 | keep collecting (16/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-6 | 50.0 | 49.9 | 0.1 | -0.54 | -4.5 | 1.0 | 58.3 | keep collecting (12/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.9 | 35.8 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 50.2 | -7.4 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 50.3 | -50.3 | -5.0 | -100.0 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | -0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.1 | -16.8 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 434-620 | 41.2 | 41.0 | 0.1 | -69.98 | -6.6 |  |  | DROP: below break-even |
| pin_move | both | 861-845 | 50.5 | 49.3 | 1.2 | -7.25 | -0.4 |  |  | DROP: below break-even |
| money_delta | both | 462-574 | 44.6 | 43.4 | 1.2 | -36.7 | -3.5 |  |  | DROP: below break-even |
| pin_rlm | both | 219-284 | 43.5 | 40.6 | 2.9 | -1.17 | -0.2 |  |  | DROP: below break-even |
| follow_move | both | 1342-1312 | 50.6 | 49.6 | 1.0 | -105.25 | -4.0 |  |  | DROP: below break-even |
| rlm_ratio | both | 312-404 | 43.6 | 41.4 | 2.2 | -16.67 | -2.3 |  |  | DROP: below break-even |
| money_level | both | 1760-1329 | 57.0 | 55.8 | 1.2 | -126.7 | -4.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1404-1535 | 47.8 | 48.1 | -0.3 | -204.99 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 1411-1531 | 48.0 | 48.3 | -0.3 | -204.13 | -6.9 |  |  | DROP: below break-even |
| pin_value | both | 599-559 | 51.7 | 49.2 | 2.5 | +11.61 | 1.0 |  |  | no edge shown yet |
| consensus_gap | both | 516-414 | 55.5 | 54.0 | 1.5 | -31.54 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 646-621 | 51.0 | 49.2 | 1.7 | +13.88 | 1.1 |  |  | no edge shown yet |
| money_delta+money_moving | both | 346-472 | 42.3 | 42.1 | 0.2 | -43.42 | -5.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 344-466 | 42.5 | 42.0 | 0.5 | -39.07 | -4.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1363-1492 | 47.7 | 48.1 | -0.3 | -194.09 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 361-199 | 64.5 | 61.5 | 3.0 | -0.63 | -0.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 434-620 | 41.2 | 41.0 | 0.1 | -69.98 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 228-263 | 46.4 | 42.4 | 4.0 | +30.96 | 6.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 167-119 | 58.4 | 55.0 | 3.4 | -2.49 | -0.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 715-516 | 58.1 | 56.3 | 1.8 | -29.86 | -2.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 898-772 | 53.8 | 53.3 | 0.5 | -88.23 | -5.3 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 891-772 | 53.6 | 53.1 | 0.4 | -91.28 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 215-200 | 51.8 | 51.9 | -0.0 | -17.88 | -4.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 129-99 | 56.6 | 53.3 | 3.2 | +12.18 | 5.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 158-145 | 52.1 | 48.4 | 3.8 | +14.77 | 4.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 215-202 | 51.6 | 51.3 | 0.3 | -17.22 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 686-729 | 48.5 | 47.9 | 0.6 | -57.66 | -4.1 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 221-169 | 56.7 | 49.9 | 6.8 | +37.71 | 9.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 683-736 | 48.1 | 47.7 | 0.4 | -62.34 | -4.4 |  |  | DROP: below break-even |
| money_level+pin_move | both | 430-374 | 53.5 | 53.6 | -0.1 | -30.28 | -3.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 299-277 | 51.9 | 50.3 | 1.6 | -16.16 | -2.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 454-481 | 48.6 | 47.6 | 0.9 | -7.42 | -0.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 271-270 | 50.1 | 48.7 | 1.4 | -4.11 | -0.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 277-251 | 52.5 | 49.9 | 2.5 | -4.07 | -0.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 447-490 | 47.7 | 47.4 | 0.3 | -19.58 | -2.1 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 275-278 | 49.7 | 48.8 | 1.0 | -8.66 | -1.6 |  |  | no edge shown yet |
| follow_move+money_delta | both | 232-302 | 43.4 | 43.2 | 0.3 | -38.83 | -7.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 157-183 | 46.2 | 44.2 | 2.0 | -3.75 | -1.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 138-204 | 40.4 | 40.2 | 0.1 | -28.35 | -8.3 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 312-404 | 43.6 | 41.4 | 2.2 | -16.67 | -2.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 245-337 | 42.1 | 40.5 | 1.6 | -13.76 | -2.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 306-393 | 43.8 | 41.5 | 2.3 | -12.33 | -1.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 202-294 | 40.7 | 39.3 | 1.4 | -10.76 | -2.2 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 245-342 | 41.7 | 40.4 | 1.3 | -18.15 | -3.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 312-404 | 43.6 | 41.4 | 2.2 | -16.67 | -2.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 107-122 | 46.7 | 46.8 | -0.1 | -18.35 | -8.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 30-50 | 37.5 | 39.2 | -1.7 | -20.41 | -25.5 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 29-28 | 50.9 | 39.3 | 11.6 | +1.03 | 1.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 152-220 | 40.9 | 40.8 | 0.0 | -31.33 | -8.4 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 24-30 | 44.4 | 40.3 | 4.2 | -5.15 | -9.5 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 51-48 | 51.5 | 46.0 | 5.5 | -0.22 | -0.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 216-273 | 44.2 | 40.7 | 3.5 | +6.67 | 1.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 219-284 | 43.5 | 40.6 | 2.9 | -1.17 | -0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 84-87 | 49.1 | 46.3 | 2.8 | -8.1 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 52-47 | 52.5 | 39.9 | 12.6 | +26.93 | 27.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 184-208 | 46.9 | 41.2 | 5.7 | +35.47 | 9.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 109-155 | 41.3 | 40.0 | 1.3 | -16.69 | -6.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 211-228 | 48.1 | 42.3 | 5.7 | +39.4 | 9.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 187-195 | 49.0 | 42.8 | 6.2 | +43.07 | 11.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 122-156 | 43.9 | 39.2 | 4.7 | +28.85 | 10.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 184-208 | 46.9 | 41.2 | 5.7 | +35.47 | 9.0 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 101-83 | 54.9 | 46.9 | 8.0 | +29.49 | 16.0 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 65-61 | 51.6 | 48.4 | 3.1 | +7.97 | 6.3 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 54-39 | 58.1 | 48.1 | 10.0 | +10.02 | 10.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 56-52 | 51.9 | 46.5 | 5.3 | -0.41 | -0.4 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 128-322 | 28.4 | 28.8 | -0.4 | -55.16 | -12.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 98-96 | 50.5 | 51.0 | -0.5 | -4.97 | -2.6 |  |  | no edge shown yet |
| rlm_quiet | total | 208-202 | 50.7 | 49.7 | 1.0 | -9.85 | -2.4 |  |  | no edge shown yet |
| pin_move | moneyline | 212-221 | 49.0 | 46.8 | 2.1 | +25.52 | 5.9 |  |  | no edge shown yet |
| pin_move | spread | 317-304 | 51.0 | 50.3 | 0.7 | -14.82 | -2.4 |  |  | no edge shown yet |
| pin_move | total | 332-320 | 50.9 | 50.0 | 0.9 | -17.95 | -2.8 |  |  | no edge shown yet |
| money_delta | moneyline | 107-236 | 31.2 | 29.8 | 1.4 | -23.12 | -6.7 |  |  | DROP: below break-even |
| money_delta | spread | 146-154 | 48.7 | 50.6 | -2.0 | -21.34 | -7.1 |  |  | no edge shown yet |
| money_delta | total | 209-184 | 53.2 | 49.8 | 3.4 | +7.75 | 2.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 64-163 | 28.2 | 29.3 | -1.1 | -22.32 | -9.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 42-30 | 58.3 | 50.6 | 7.7 | +8.09 | 11.2 |  |  | no edge shown yet |
| pin_rlm | total | 113-91 | 55.4 | 49.7 | 5.7 | +13.06 | 6.4 |  |  | no edge shown yet |
| follow_move | moneyline | 460-479 | 49.0 | 48.7 | 0.3 | -79.61 | -8.5 |  |  | DROP: below break-even |
| follow_move | spread | 395-376 | 51.2 | 50.3 | 0.9 | -12.67 | -1.6 |  |  | no edge shown yet |
| follow_move | total | 487-457 | 51.6 | 50.0 | 1.6 | -12.97 | -1.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 84-207 | 28.9 | 28.9 | -0.0 | -28.83 | -9.9 |  |  | DROP: below break-even |
| rlm_ratio | spread | 52-48 | 52.0 | 50.6 | 1.4 | -0.55 | -0.5 |  |  | no edge shown yet |
| rlm_ratio | total | 176-149 | 54.2 | 49.7 | 4.4 | +12.71 | 3.9 |  |  | no edge shown yet |
| money_level | moneyline | 710-305 | 70.0 | 67.9 | 2.1 | -47.19 | -4.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 512-464 | 52.5 | 49.6 | 2.9 | -2.49 | -0.3 |  |  | no edge shown yet |
| money_level | total | 538-560 | 49.0 | 50.2 | -1.2 | -77.02 | -7.0 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 399-534 | 42.8 | 44.1 | -1.3 | -116.05 | -12.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 479-481 | 49.9 | 49.8 | 0.1 | -48.46 | -5.0 |  |  | DROP: below break-even |
| sharp_gap | total | 526-520 | 50.3 | 49.9 | 0.3 | -40.48 | -3.9 |  |  | no edge shown yet |
| money_moving | moneyline | 404-526 | 43.4 | 44.8 | -1.3 | -113.13 | -12.2 |  |  | DROP: below break-even |
| money_moving | spread | 483-477 | 50.3 | 49.9 | 0.4 | -40.79 | -4.2 |  |  | no edge shown yet |
| money_moving | total | 524-528 | 49.8 | 49.9 | -0.1 | -50.21 | -4.8 |  |  | DROP: below break-even |
| pin_value | moneyline | 24-59 | 28.9 | 38.1 | -9.2 | +3.36 | 4.0 |  |  | DROP: below break-even |
| pin_value | spread | 265-237 | 52.8 | 50.0 | 2.8 | -6.72 | -1.3 |  |  | no edge shown yet |
| pin_value | total | 310-263 | 54.1 | 50.1 | 4.0 | +14.98 | 2.6 |  |  | no edge shown yet |
| consensus_gap | moneyline | 280-226 | 55.3 | 57.3 | -2.0 | -51.25 | -10.1 |  |  | no edge shown yet |
| consensus_gap | spread | 97-81 | 54.5 | 49.7 | 4.8 | +2.66 | 1.5 |  |  | no edge shown yet |
| consensus_gap | total | 139-107 | 56.5 | 50.1 | 6.4 | +17.05 | 6.9 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 233-93 | 71.5 | 69.7 | 1.7 | -6.46 | -2.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 174-177 | 49.6 | 46.8 | 2.8 | +26.31 | 7.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 128-322 | 28.4 | 28.8 | -0.4 | -55.16 | -12.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 71-109 | 39.4 | 28.9 | 10.6 | +39.68 | 22.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 87-70 | 55.4 | 59.1 | -3.6 | -24.06 | -15.3 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 295-132 | 69.1 | 68.0 | 1.1 | -26.8 | -6.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 377-509 | 42.6 | 44.0 | -1.5 | -105.98 | -12.0 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 197-274 | 41.8 | 43.5 | -1.7 | -49.12 | -10.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 191-273 | 41.2 | 42.8 | -1.7 | -48.57 | -10.5 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 275-161 | 63.1 | 63.1 | -0.1 | -38.64 | -8.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 268-160 | 62.6 | 62.7 | -0.1 | -40.69 | -9.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 84-207 | 28.9 | 28.9 | -0.0 | -28.83 | -9.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 71-186 | 27.6 | 28.5 | -0.8 | -23.05 | -9.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 82-200 | 29.1 | 28.9 | 0.2 | -24.85 | -8.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 66-174 | 27.5 | 28.1 | -0.6 | -16.13 | -6.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 73-185 | 28.3 | 28.3 | 0.0 | -19.57 | -7.6 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 84-207 | 28.9 | 28.9 | -0.0 | -28.83 | -9.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 104-112 | 48.1 | 53.6 | -5.5 | -28.0 | -13.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 6-36 | 14.3 | 29.2 | -14.9 | -27.97 | -66.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 6-22 | 21.4 | 28.1 | -6.7 | -13.49 | -48.2 |  |  | keep collecting (28/30) |
| consensus_gap+sharp_gap | moneyline | 101-112 | 47.4 | 52.6 | -5.1 | -27.96 | -13.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 7-19 | 26.9 | 29.8 | -2.9 | -9.3 | -35.8 |  |  | keep collecting (26/30) |
| money_level+pin_rlm | moneyline | 10-18 | 35.7 | 35.9 | -0.2 | -7.58 | -27.1 |  |  | keep collecting (28/30) |
| money_moving+pin_rlm | moneyline | 63-155 | 28.9 | 29.1 | -0.2 | -15.62 | -7.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 64-163 | 28.2 | 29.3 | -1.1 | -22.32 | -9.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-27 | 32.5 | 38.0 | -5.5 | +5.49 | 13.7 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-26 | 33.3 | 33.7 | -0.4 | -11.69 | -30.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 53-33 | 61.6 | 58.6 | 3.0 | +11.22 | 13.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | moneyline | 109-67 | 61.9 | 66.2 | -4.2 | -12.47 | -7.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 17-33 | 34.0 | 29.9 | 4.1 | +9.66 | 19.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 57-137 | 29.4 | 30.8 | -1.4 | -34.52 | -17.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 56-109 | 33.9 | 29.2 | 4.8 | +16.86 | 10.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 94-221 | 29.8 | 29.4 | 0.5 | -22.35 | -7.1 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 35-67 | 34.3 | 30.3 | 4.0 | +1.02 | 1.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 34-95 | 26.4 | 29.5 | -3.1 | -25.48 | -19.8 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 45-115 | 28.1 | 28.9 | -0.8 | -25.22 | -15.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 45-121 | 27.1 | 29.4 | -2.3 | -30.59 | -18.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 95-218 | 30.4 | 29.2 | 1.1 | -18.31 | -5.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 91-135 | 40.3 | 39.9 | 0.3 | +8.98 | 4.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 56-107 | 34.4 | 29.5 | 4.9 | +18.25 | 11.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 49-85 | 36.6 | 29.4 | 7.1 | +26.49 | 19.8 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 88-140 | 38.6 | 39.3 | -0.7 | +4.42 | 1.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 45-92 | 32.8 | 28.1 | 4.7 | +21.89 | 16.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 56-109 | 33.9 | 29.2 | 4.8 | +16.86 | 10.2 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-13 | 23.5 | 43.6 | -20.0 | +0.32 | 1.9 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | moneyline | 2-8 | 20.0 | 28.1 | -8.1 | +3.98 | 39.8 |  |  | keep collecting (10/30) |
| money_delta+money_level | moneyline | 21-27 | 43.8 | 34.5 | 9.2 | -1.21 | -2.5 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-13 | 35.0 | 60.9 | -25.9 | -8.52 | -42.6 |  |  | keep collecting (20/30) |
| pin_move+pin_value | moneyline | 7-17 | 29.2 | 44.5 | -15.4 | -9.75 | -40.6 |  |  | keep collecting (24/30) |
| money_delta+pin_value | moneyline | 7-20 | 25.9 | 28.1 | -2.2 | +8.38 | 31.0 |  |  | keep collecting (27/30) |
| money_moving+pin_value | moneyline | 12-34 | 26.1 | 34.8 | -8.7 | +2.52 | 5.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 12-36 | 25.0 | 36.3 | -11.3 | +0.52 | 1.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-15 | 11.8 | 28.1 | -16.4 | -11.98 | -70.5 |  |  | keep collecting (17/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 28.1 | -15.6 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 217-198 | 52.3 | 50.4 | 1.9 | +1.14 | 0.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 477-475 | 50.1 | 49.9 | 0.3 | -44.2 | -4.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 98-96 | 50.5 | 51.0 | -0.5 | -4.97 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 375-350 | 51.7 | 49.6 | 2.1 | -11.78 | -1.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 376-355 | 51.4 | 49.6 | 1.8 | -15.95 | -2.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 54-58 | 48.2 | 51.1 | -2.9 | -7.85 | -7.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 69-59 | 53.9 | 49.9 | 4.0 | +0.52 | 0.4 |  |  | no edge shown yet |
| follow_move+money_level | spread | 180-152 | 54.2 | 49.9 | 4.3 | +12.64 | 3.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 192-169 | 53.2 | 50.2 | 2.9 | +6.39 | 1.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 190-173 | 52.3 | 50.2 | 2.1 | +0.57 | 0.2 |  |  | no edge shown yet |
| money_level+pin_move | spread | 156-137 | 53.2 | 49.9 | 3.3 | +4.01 | 1.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 166-151 | 52.4 | 50.2 | 2.2 | -1.04 | -0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 164-152 | 51.9 | 50.2 | 1.7 | -3.85 | -1.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 46-49 | 48.4 | 50.2 | -1.8 | -7.53 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 92-104 | 46.9 | 50.6 | -3.6 | -20.95 | -10.7 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 89-102 | 46.6 | 50.5 | -3.9 | -21.63 | -11.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 45-37 | 54.9 | 49.3 | 5.5 | +1.73 | 2.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 44-41 | 51.8 | 49.7 | 2.0 | -2.96 | -3.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 45-41 | 52.3 | 49.7 | 2.6 | -2.13 | -2.5 |  |  | no edge shown yet |
| money_level+pin_value | spread | 124-110 | 53.0 | 49.5 | 3.4 | -2.82 | -1.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 121-118 | 50.6 | 49.9 | 0.7 | -12.92 | -5.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 122-119 | 50.6 | 49.9 | 0.8 | -13.09 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 63-62 | 50.4 | 50.9 | -0.5 | -4.07 | -3.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 52-48 | 52.0 | 50.6 | 1.4 | -0.55 | -0.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 20-25 | 44.4 | 51.0 | -6.5 | -6.78 | -15.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 52-48 | 52.0 | 50.6 | 1.4 | -0.55 | -0.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 52-48 | 52.0 | 50.6 | 1.4 | -0.55 | -0.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 81-52 | 60.9 | 50.4 | 10.5 | +19.13 | 14.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 118-102 | 53.6 | 50.4 | 3.3 | +1.2 | 0.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 33-30 | 52.4 | 50.2 | 2.2 | -1.32 | -2.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 27-13 | 67.5 | 50.0 | 17.5 | +10.38 | 26.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | spread | 7-4 | 63.6 | 51.3 | 12.3 | +2.09 | 19.0 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | spread | 16-16 | 50.0 | 51.5 | -1.5 | -1.89 | -5.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 27-29 | 48.2 | 51.1 | -2.8 | -4.03 | -7.2 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 31-30 | 50.8 | 51.1 | -0.3 | -1.69 | -2.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 14-13 | 51.9 | 51.3 | 0.5 | -0.22 | -0.8 |  |  | keep collecting (27/30) |
| rlm_quiet+sharp_gap | spread | 29-31 | 48.3 | 51.1 | -2.7 | -4.51 | -7.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 11-7 | 61.1 | 50.7 | 10.4 | +2.56 | 14.2 |  |  | keep collecting (18/30) |
| money_delta+pin_move | spread | 47-48 | 49.5 | 50.8 | -1.4 | -5.56 | -5.9 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 42-30 | 58.3 | 50.6 | 7.7 | +7.01 | 9.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 42-30 | 58.3 | 50.6 | 7.7 | +8.09 | 11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 42-30 | 58.3 | 50.6 | 7.7 | +8.09 | 11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 16-11 | 59.3 | 50.5 | 8.7 | +3.11 | 11.5 |  |  | keep collecting (27/30) |
| pin_rlm+sharp_gap | spread | 42-30 | 58.3 | 50.6 | 7.7 | +8.09 | 11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-1 | 83.3 | 51.4 | 31.9 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 31-27 | 53.4 | 50.3 | 3.2 | +1.31 | 2.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 39-28 | 58.2 | 50.6 | 7.6 | +7.46 | 11.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 13-7 | 65.0 | 50.6 | 14.4 | +4.47 | 22.3 |  |  | keep collecting (20/30) |
| follow_move+pin_rlm | spread | 32-22 | 59.3 | 50.6 | 8.6 | +7.19 | 13.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 20-15 | 57.1 | 51.0 | 6.1 | +3.16 | 9.0 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-8 | 60.0 | 51.3 | 8.7 | +3.02 | 15.1 |  |  | keep collecting (20/30) |
| pin_rlm+rlm_ratio | spread | 32-22 | 59.3 | 50.6 | 8.6 | +7.19 | 13.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 22-13 | 62.9 | 50.2 | 12.7 | +6.95 | 19.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 160-147 | 52.1 | 49.8 | 2.4 | -0.12 | -0.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 160-146 | 52.3 | 49.8 | 2.5 | +0.88 | 0.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 509-508 | 50.0 | 49.9 | 0.1 | -43.9 | -4.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 208-202 | 50.7 | 49.7 | 1.0 | -9.85 | -2.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 53-36 | 59.6 | 50.1 | 9.5 | +11.19 | 12.6 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 83-69 | 54.6 | 50.3 | 4.3 | +4.1 | 2.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 67-47 | 58.8 | 50.0 | 8.7 | +13.09 | 11.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 43-36 | 54.4 | 50.1 | 4.3 | +2.29 | 2.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 76-59 | 56.3 | 50.1 | 6.2 | +8.76 | 6.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 69-49 | 58.5 | 50.0 | 8.4 | +12.87 | 10.9 |  |  | no edge shown yet |
| follow_move+money_level | total | 240-232 | 50.8 | 50.2 | 0.7 | -15.71 | -3.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 297-286 | 50.9 | 49.9 | 1.0 | -14.92 | -2.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 255-246 | 50.9 | 50.0 | 0.9 | -13.57 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 136-104 | 56.7 | 50.0 | 6.6 | +18.27 | 7.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 302-290 | 51.0 | 49.9 | 1.1 | -14.34 | -2.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 248-261 | 48.7 | 50.2 | -1.5 | -37.81 | -7.4 |  |  | DROP: below break-even |
| money_level+pin_move | total | 165-170 | 49.3 | 50.2 | -0.9 | -21.83 | -6.5 |  |  | no edge shown yet |
| money_level+pin_value | total | 168-154 | 52.2 | 50.3 | 1.9 | -4.82 | -1.5 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 247-257 | 49.0 | 50.2 | -1.2 | -34.64 | -6.9 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 197-195 | 50.3 | 49.9 | 0.3 | -15.37 | -3.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 138-118 | 53.9 | 50.0 | 3.9 | +6.3 | 2.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 152-132 | 53.5 | 50.0 | 3.5 | +4.48 | 1.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 195-198 | 49.6 | 49.9 | -0.3 | -20.14 | -5.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 141-123 | 53.4 | 50.0 | 3.4 | +3.91 | 1.5 |  |  | no edge shown yet |
| follow_move+money_delta | total | 112-103 | 52.1 | 49.8 | 2.3 | -0.24 | -0.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 75-68 | 52.4 | 49.8 | 2.7 | +0.8 | 0.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 66-60 | 52.4 | 49.7 | 2.7 | +0.9 | 0.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 103-96 | 51.8 | 49.7 | 2.0 | -0.86 | -0.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 176-149 | 54.2 | 49.7 | 4.4 | +12.71 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 87-74 | 54.0 | 49.7 | 4.3 | +6.04 | 3.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 143-121 | 54.2 | 49.7 | 4.5 | +10.98 | 4.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 172-145 | 54.3 | 49.7 | 4.5 | +13.07 | 4.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 122-107 | 53.3 | 49.7 | 3.6 | +5.59 | 2.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 143-126 | 53.2 | 49.7 | 3.5 | +5.94 | 2.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 176-149 | 54.2 | 49.7 | 4.4 | +12.71 | 3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 24-7 | 77.4 | 49.8 | 27.6 | +14.71 | 47.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 17-10 | 63.0 | 49.7 | 13.2 | +5.47 | 20.3 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | total | 18-5 | 78.3 | 49.8 | 28.5 | +11.21 | 48.7 |  |  | keep collecting (23/30) |
| money_delta+pin_value | total | 52-33 | 61.2 | 49.8 | 11.4 | +14.11 | 16.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 47-37 | 56.0 | 49.7 | 6.2 | +5.88 | 7.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 40-25 | 61.5 | 49.8 | 11.8 | +11.17 | 17.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 96-77 | 55.5 | 49.7 | 5.8 | +11.43 | 6.6 |  |  | no edge shown yet |
| money_delta+money_level | total | 40-46 | 46.5 | 49.9 | -3.4 | -9.61 | -11.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 55-45 | 55.0 | 49.7 | 5.3 | +5.63 | 5.6 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 19-17 | 52.8 | 49.8 | 3.0 | +0.42 | 1.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 40-34 | 54.1 | 49.9 | 4.2 | +2.28 | 3.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 111-88 | 55.8 | 49.7 | 6.1 | +14.2 | 7.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 113-91 | 55.4 | 49.7 | 5.7 | +13.06 | 6.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 99-82 | 54.7 | 49.7 | 5.0 | +9.12 | 5.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 96-77 | 55.5 | 49.7 | 5.8 | +11.43 | 6.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 113-91 | 55.4 | 49.7 | 5.7 | +13.06 | 6.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 65-56 | 53.7 | 49.7 | 4.0 | +3.95 | 3.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-5 | 68.8 | 49.8 | 19.0 | +4.94 | 30.9 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 38-26 | 59.4 | 49.7 | 9.7 | +8.46 | 13.2 |  |  | no edge shown yet |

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
| rlm_quiet | both | 80-106 | 43.0 | 37.5 | 5.5 | +22.66 | 12.2 | 0.3 | 41.4 | DROP: below break-even |
| pin_move | both | 27-45 | 37.5 | 50.5 | -13.0 | -20.04 | -27.8 | 0.31 | 44.4 | DROP: below break-even |
| money_delta | both | 18-16 | 52.9 | 40.1 | 12.8 | +9.97 | 29.3 | 0.74 | 50.0 | no edge shown yet |
| pin_rlm | both | 2-10 | 16.7 | 36.7 | -20.1 | -8.07 | -67.3 | -0.19 | 50.0 | keep collecting (12/30) |
| follow_move | both | 1434-1266 | 53.1 | 50.6 | 2.5 | -63.06 | -2.3 | 0.11 | 39.9 | no edge shown yet |
| rlm_ratio | both | 54-50 | 51.9 | 38.2 | 13.7 | +39.23 | 37.7 | 0.34 | 50.0 | no edge shown yet |
| money_level | both | 353-228 | 60.8 | 58.4 | 2.4 | -17.85 | -3.1 | -0.08 | 39.2 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 285-254 | 52.9 | 48.6 | 4.2 | +27.82 | 5.2 | 0.19 | 41.7 | no edge shown yet |
| money_moving | both | 215-168 | 56.1 | 50.3 | 5.9 | +34.1 | 8.9 | 0.18 | 43.3 | no edge shown yet |
| pin_value | both | 94-101 | 48.2 | 49.2 | -1.0 | -17.53 | -9.0 | 0.09 | 36.4 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.0 | -34.3 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 693-733 | 48.6 | 50.9 | -2.3 | -135.41 | -9.5 | 0.43 | 45.6 | DROP: below break-even |
| consensus_gap+money_level | both | 86-60 | 58.9 | 63.5 | -4.6 | -16.52 | -11.3 | 0.09 | 40.4 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | both | 39-36 | 52.0 | 50.1 | 1.9 | +3.15 | 4.2 | 0.49 | 46.7 | no edge shown yet |
| consensus_gap+pin_value | both | 39-45 | 46.4 | 47.6 | -1.2 | -11.1 | -13.2 | 0.28 | 40.5 | no edge shown yet |
| follow_move+rlm_quiet | both | 80-106 | 43.0 | 37.5 | 5.5 | +22.66 | 12.2 | 0.3 | 41.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 54-50 | 51.9 | 38.2 | 13.7 | +39.23 | 37.7 | 0.34 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 144-93 | 60.8 | 49.0 | 11.8 | +45.71 | 19.3 | 0.38 | 45.6 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 131-77 | 63.0 | 56.4 | 6.6 | +10.87 | 5.2 | 0.07 | 46.6 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 21-17 | 55.3 | 50.4 | 4.9 | +1.72 | 4.5 | 0.39 | 39.5 | no edge shown yet |
| money_moving+pin_value | both | 16-10 | 61.5 | 50.8 | 10.8 | +4.18 | 16.1 | 0.49 | 46.2 | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | both | 33-32 | 50.8 | 35.8 | 14.9 | +35.44 | 54.5 | -0.05 | 44.6 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 38-41 | 48.1 | 36.9 | 11.2 | +31.16 | 39.4 | 0.09 | 43.0 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 54-50 | 51.9 | 38.2 | 13.7 | +39.23 | 37.7 | 0.34 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 199-129 | 60.7 | 55.3 | 5.4 | +3.54 | 1.1 | 0.09 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 128-101 | 55.9 | 47.6 | 8.3 | +41.72 | 18.2 | 0.31 | 46.3 | no edge shown yet |
| money_delta+money_level | both | 6-6 | 50.0 | 42.5 | 7.5 | +4.57 | 38.1 | 1.3 | 75.0 | keep collecting (12/30) |
| money_delta+money_moving | both | 17-16 | 51.5 | 39.8 | 11.7 | +9.06 | 27.5 | 0.76 | 51.5 | no edge shown yet |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 13-14 | 48.1 | 38.4 | 9.8 | +7.45 | 27.6 | 0.93 | 63.0 | keep collecting (27/30) |
| pin_value+sharp_gap | both | 17-17 | 50.0 | 49.9 | 0.1 | -1.84 | -5.4 | 0.09 | 35.3 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 108-88 | 55.1 | 54.5 | 0.6 | -0.6 | -0.3 | 0.93 | 55.6 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.0 | 10.0 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 32-28 | 53.3 | 49.3 | 4.0 | +0.26 | 0.4 | -0.3 | 23.3 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-7 | 22.2 | 45.0 | -22.8 | -5.26 | -58.4 | -0.64 | 22.2 | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 59-74 | 44.4 | 50.0 | -5.6 | -13.04 | -9.8 | 0.42 | 42.1 | DROP: below break-even |
| follow_move+money_level | both | 176-81 | 68.5 | 59.1 | 9.3 | +10.93 | 4.3 | 0.16 | 44.0 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 19-18 | 51.4 | 41.7 | 9.6 | +1.93 | 5.2 | 1.08 | 62.2 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.3 | 20.4 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 106-67 | 61.3 | 50.7 | 10.6 | +35.93 | 20.8 | 0.43 | 48.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.1 | 34.9 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 11-8 | 57.9 | 41.7 | 16.2 | +7.38 | 38.9 | 0.91 | 52.6 | keep collecting (19/30) |
| money_delta+rlm_quiet | both | 5-5 | 50.0 | 36.5 | 13.5 | +4.09 | 40.9 | 0.34 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | both | 28-32 | 46.7 | 38.4 | 8.3 | +23.6 | 39.3 | 0.52 | 43.3 | no edge shown yet |
| money_moving+rlm_ratio | both | 27-21 | 56.2 | 37.8 | 18.4 | +32.59 | 67.9 | 0.85 | 56.2 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 8-4 | 66.7 | 38.8 | 27.9 | +12.13 | 101.1 | 0.51 | 58.3 | keep collecting (12/30) |
| pin_move+pin_value | both | 9-21 | 30.0 | 50.4 | -20.4 | -12.87 | -42.9 | 0.24 | 36.7 | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | both | 17-20 | 45.9 | 49.7 | -3.8 | -3.43 | -9.3 | 0.28 | 43.2 | no edge shown yet |
| consensus_gap+pin_move | both | 6-8 | 42.9 | 52.8 | -9.9 | -2.91 | -20.8 | 0.08 | 42.9 | keep collecting (14/30) |
| money_level+pin_move | both | 7-10 | 41.2 | 51.1 | -9.9 | -4.22 | -24.8 | 0.06 | 35.3 | keep collecting (17/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-5 | 28.6 | 36.9 | -8.3 | -3.07 | -43.9 | -0.86 | 42.9 | keep collecting (7/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.5 | -27.5 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 2-5 | 28.6 | 36.9 | -8.3 | -3.07 | -43.9 | -0.86 | 42.9 | keep collecting (7/30) |
| pin_rlm+sharp_gap | both | 2-10 | 16.7 | 36.7 | -20.1 | -8.07 | -67.3 | -0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 4-12 | 25.0 | 45.7 | -20.7 | -9.02 | -56.4 | 0.35 | 37.5 | keep collecting (16/30) |
| money_level+pin_rlm | both | 2-3 | 40.0 | 49.6 | -9.6 | -1.07 | -21.5 | 0.74 | 60.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 2-5 | 28.6 | 36.9 | -8.3 | -3.07 | -43.9 | 0.19 | 42.9 | keep collecting (7/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 32.7 | 17.3 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-5 | 54.5 | 37.6 | 17.0 | +5.9 | 53.6 | 1.58 | 72.7 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 1-3 | 25.0 | 43.9 | -18.9 | -2.0 | -50.0 | 0.07 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 6-5 | 54.5 | 52.0 | 2.5 | +0.54 | 4.9 | 0.15 | 45.5 | keep collecting (11/30) |
| pin_move+rlm_quiet | both | 2-4 | 33.3 | 50.3 | -17.0 | -2.21 | -36.8 | -0.57 | 33.3 | keep collecting (6/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 37.8 | 12.2 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 41-74 | 35.7 | 29.9 | 5.8 | +18.89 | 16.4 | 0.27 | 40.9 | DROP: below break-even |
| rlm_quiet | spread | 6-4 | 60.0 | 49.6 | 10.4 | +1.47 | 14.7 | -0.3 | 20.0 | keep collecting (10/30) |
| rlm_quiet | total | 33-28 | 54.1 | 50.0 | 4.1 | +2.3 | 3.8 | 0.46 | 45.9 | no edge shown yet |
| pin_move | moneyline | 6-12 | 33.3 | 52.5 | -19.2 | -6.25 | -34.7 | 0.75 | 61.1 | keep collecting (18/30) |
| pin_move | spread | 8-15 | 34.8 | 49.6 | -14.8 | -7.77 | -33.8 | 0.26 | 30.4 | keep collecting (23/30) |
| pin_move | total | 13-18 | 41.9 | 50.0 | -8.1 | -6.01 | -19.4 | 0.1 | 45.2 | no edge shown yet |
| money_delta | moneyline | 5-10 | 33.3 | 27.5 | 5.8 | +4.19 | 27.9 | 0.47 | 66.7 | keep collecting (15/30) |
| money_delta | spread | 4-1 | 80.0 | 50.4 | 29.6 | +2.7 | 54.1 | 0.2 | 20.0 | keep collecting (5/30) |
| money_delta | total | 9-5 | 64.3 | 50.0 | 14.3 | +3.08 | 22.0 | 1.21 | 42.9 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-10 | 9.1 | 35.7 | -26.6 | -9.07 | -82.5 | -0.21 | 54.5 | keep collecting (11/30) |
| pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 551-428 | 56.3 | 51.5 | 4.8 | -38.6 | -3.9 | 0.08 | 42.6 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 396-382 | 50.9 | 50.1 | 0.8 | -13.42 | -1.7 | 0.0 | 32.4 | no edge shown yet |
| follow_move | total | 487-456 | 51.6 | 50.0 | 1.6 | -11.04 | -1.2 | 0.24 | 43.2 | no edge shown yet |
| rlm_ratio | moneyline | 25-34 | 42.4 | 29.1 | 13.3 | +28.45 | 48.2 | 0.16 | 49.2 | DROP: below break-even |
| rlm_ratio | spread | 4-4 | 50.0 | 51.0 | -1.0 | -0.16 | -2.0 | 0.25 | 12.5 | keep collecting (8/30) |
| rlm_ratio | total | 25-12 | 67.6 | 50.0 | 17.6 | +10.94 | 29.6 | 0.65 | 59.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 202-90 | 69.2 | 66.8 | 2.4 | -16.9 | -5.8 | -0.15 | 42.8 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 28-27 | 50.9 | 49.3 | 1.6 | -1.59 | -2.9 | 0.67 | 43.6 | no edge shown yet |
| money_level | total | 123-111 | 52.6 | 50.0 | 2.6 | +0.65 | 0.3 | -0.17 | 33.8 | no edge shown yet |
| sharp_gap | moneyline | 134-130 | 50.8 | 47.3 | 3.5 | +14.48 | 5.5 | 0.06 | 44.3 | no edge shown yet |
| sharp_gap | spread | 28-27 | 50.9 | 49.7 | 1.2 | -1.74 | -3.2 | 0.67 | 41.8 | no edge shown yet |
| sharp_gap | total | 123-97 | 55.9 | 50.0 | 5.9 | +15.08 | 6.9 | 0.23 | 38.6 | no edge shown yet |
| money_moving | moneyline | 99-84 | 54.1 | 50.6 | 3.5 | +12.36 | 6.8 | 0.06 | 48.1 | no edge shown yet |
| money_moving | spread | 26-13 | 66.7 | 49.6 | 17.0 | +10.5 | 26.9 | 0.46 | 41.0 | PROMOTE: beats break-even and its own base rate |
| money_moving | total | 90-71 | 55.9 | 50.0 | 5.9 | +11.24 | 7.0 | 0.24 | 38.5 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 39.8 | -21.6 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 43-46 | 48.3 | 49.5 | -1.2 | -8.39 | -9.4 | 0.22 | 36.0 | no edge shown yet |
| pin_value | total | 49-46 | 51.6 | 50.0 | 1.6 | -1.83 | -1.9 | -0.12 | 33.7 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.0 | -18.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 318-383 | 45.4 | 52.2 | -6.8 | -116.88 | -16.7 | 0.36 | 45.8 | DROP: below break-even |
| consensus_gap | spread | 170-147 | 53.6 | 49.2 | 4.4 | +0.09 | 0.0 | 0.32 | 40.4 | no edge shown yet |
| consensus_gap | total | 205-203 | 50.2 | 50.0 | 0.2 | -18.63 | -4.6 | 0.63 | 49.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 102-49 | 67.5 | 61.8 | 5.8 | -4.47 | -3.0 | -0.08 | 44.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+follow_move | moneyline | 59-48 | 55.1 | 58.6 | -3.5 | -4.4 | -4.1 | 0.75 | 53.3 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 32.5 | -10.3 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 35.7 | 9.7 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.5 | -9.2 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 41-74 | 35.7 | 29.9 | 5.8 | +18.89 | 16.4 | 0.27 | 40.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 65-29 | 69.1 | 64.3 | 4.8 | -1.37 | -1.5 | -0.1 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 40-53 | 43.0 | 50.2 | -7.2 | -8.87 | -9.5 | 0.42 | 45.2 | DROP: below break-even |
| follow_move+money_level | moneyline | 106-30 | 77.9 | 67.5 | 10.4 | -1.78 | -1.3 | 0.02 | 44.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 57-33 | 63.3 | 51.5 | 11.8 | +24.98 | 27.8 | 0.28 | 48.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 68-39 | 63.6 | 68.7 | -5.1 | -11.32 | -10.6 | -0.02 | 43.9 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 70-44 | 61.4 | 48.0 | 13.4 | +27.21 | 23.9 | 0.21 | 45.6 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 55-55 | 50.0 | 45.1 | 4.9 | +21.29 | 19.4 | 0.21 | 51.8 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 23-28 | 45.1 | 50.4 | -5.3 | -3.0 | -5.9 | 0.42 | 49.0 | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 25-34 | 42.4 | 29.1 | 13.3 | +28.45 | 48.2 | 0.16 | 49.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 18-25 | 41.9 | 28.6 | 13.3 | +28.72 | 66.8 | -0.17 | 41.9 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.5 | 11.1 | +25.76 | 53.7 | -0.12 | 41.7 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 25-34 | 42.4 | 29.1 | 13.3 | +28.45 | 48.2 | 0.16 | 49.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 3-3 | 50.0 | 27.5 | 22.5 | +8.58 | 143.0 | 0.68 | 66.7 | keep collecting (6/30) |
| money_moving+rlm_quiet | moneyline | 14-23 | 37.8 | 31.2 | 6.7 | +19.86 | 53.7 | 0.68 | 48.6 | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 14-14 | 50.0 | 29.1 | 20.9 | +27.51 | 98.2 | 0.99 | 60.7 | keep collecting (28/30) |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 27.5 | 5.8 | +4.19 | 27.9 | 0.47 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 27.5 | 8.2 | +5.19 | 37.1 | 0.5 | 71.4 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 2-4 | 33.3 | 57.5 | -24.2 | -2.45 | -40.8 | 0.52 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +0.56 | 7.1 | 0.41 | 62.5 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-3 | 40.0 | 54.5 | -14.5 | -1.87 | -37.4 | 0.42 | 60.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.0 | -18.4 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.5 | -27.5 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 35.0 | -18.4 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-10 | 9.1 | 35.7 | -26.6 | -9.07 | -82.5 | -0.21 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.4 | -11.8 | -3.87 | -55.3 | 0.09 | 42.9 | keep collecting (7/30) |
| money_level+rlm_ratio | moneyline | 7-9 | 43.8 | 30.3 | 13.4 | -0.27 | -1.7 | 1.05 | 68.8 | keep collecting (16/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.0 | -18.4 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.5 | 5.8 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.5 | 29.6 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.5 | 22.5 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.5 | 39.1 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 42.5 | -42.5 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 27.5 | 22.5 | +4.84 | 121.0 | 2.15 | 100.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-8 | 42.9 | 48.0 | -5.2 | -2.84 | -20.3 | 1.36 | 57.1 | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 48.0 | 37.7 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 20-15 | 57.1 | 48.7 | 8.4 | +2.02 | 5.8 | 0.34 | 37.1 | no edge shown yet |
| follow_move+rlm_quiet | spread | 6-4 | 60.0 | 49.6 | 10.4 | +1.47 | 14.7 | -0.3 | 20.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-4 | 50.0 | 51.0 | -1.0 | -0.16 | -2.0 | 0.25 | 12.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-11 | 57.7 | 49.1 | 8.6 | +2.62 | 10.1 | 0.73 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | spread | 15-10 | 60.0 | 49.1 | 10.9 | +3.69 | 14.8 | 0.88 | 56.0 | keep collecting (25/30) |
| money_level+pin_value | spread | 5-7 | 41.7 | 49.3 | -7.7 | -2.63 | -21.9 | 0.42 | 50.0 | keep collecting (12/30) |
| money_moving+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.25 | 2.8 | 0.56 | 55.6 | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | -0.33 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 4-4 | 50.0 | 51.0 | -1.0 | -0.16 | -2.0 | 0.25 | 12.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 4-1 | 80.0 | 50.4 | 29.6 | +2.7 | 54.1 | 0.2 | 20.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 22-21 | 51.2 | 49.3 | 1.8 | -1.12 | -2.6 | 0.84 | 41.9 | no edge shown yet |
| money_moving+sharp_gap | spread | 15-10 | 60.0 | 49.6 | 10.4 | +3.61 | 14.4 | 0.72 | 48.0 | keep collecting (25/30) |
| pin_value+sharp_gap | spread | 3-5 | 37.5 | 49.5 | -12.0 | -2.41 | -30.1 | 0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 12-17 | 41.4 | 48.8 | -7.5 | -6.62 | -22.8 | 0.97 | 48.3 | keep collecting (29/30) |
| consensus_gap+sharp_gap | spread | 6-5 | 54.5 | 48.0 | 6.5 | +0.16 | 1.5 | 1.55 | 54.5 | keep collecting (11/30) |
| follow_move+money_level | spread | 18-13 | 58.1 | 48.9 | 9.1 | +3.46 | 11.2 | 0.61 | 38.7 | no edge shown yet |
| follow_move+pin_value | spread | 15-10 | 60.0 | 49.3 | 10.7 | +3.16 | 12.6 | 0.08 | 24.0 | keep collecting (25/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 4-0 | 100.0 | 50.0 | 50.0 | +3.7 | 92.6 | 0.0 | 0.0 | keep collecting (4/30) |
| follow_move+money_moving | spread | 13-5 | 72.2 | 49.1 | 23.1 | +6.94 | 38.6 | 0.61 | 38.9 | keep collecting (18/30) |
| money_delta+rlm_quiet | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.74 | 87.1 | 0.0 | 0.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.65 | 41.3 | 0.0 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-3 | 50.0 | 51.3 | -1.3 | -0.07 | -1.1 | 0.83 | 16.7 | keep collecting (6/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-9 | 25.0 | 49.0 | -24.0 | -6.41 | -53.4 | 0.42 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.32 | -26.4 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 5-6 | 45.5 | 49.1 | -3.7 | -1.39 | -12.7 | 0.09 | 18.2 | keep collecting (11/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 49.0 | 26.0 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.3 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 48.0 | 52.0 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 33-28 | 54.1 | 50.0 | 4.1 | +2.3 | 3.8 | 0.46 | 45.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 51-38 | 57.3 | 50.0 | 7.3 | +8.55 | 9.6 | 0.03 | 40.4 | no edge shown yet |
| money_level+sharp_gap | total | 75-59 | 56.0 | 50.0 | 6.0 | +9.14 | 6.8 | 0.04 | 37.3 | no edge shown yet |
| money_moving+sharp_gap | total | 58-36 | 61.7 | 50.0 | 11.7 | +16.82 | 17.9 | 0.31 | 39.4 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 16-9 | 64.0 | 50.0 | 14.0 | +5.35 | 21.4 | 0.32 | 32.0 | keep collecting (25/30) |
| money_moving+pin_value | total | 11-5 | 68.8 | 50.0 | 18.8 | +4.92 | 30.8 | 0.38 | 37.5 | keep collecting (16/30) |
| pin_value+sharp_gap | total | 14-10 | 58.3 | 50.0 | 8.3 | +2.57 | 10.7 | 0.08 | 29.2 | keep collecting (24/30) |
| follow_move+money_level | total | 52-38 | 57.8 | 50.0 | 7.8 | +9.25 | 10.3 | 0.23 | 44.4 | no edge shown yet |
| follow_move+pin_value | total | 16-16 | 50.0 | 50.0 | 0.0 | -1.61 | -5.0 | -0.5 | 21.9 | no edge shown yet |
| follow_move+rlm_ratio | total | 25-12 | 67.6 | 50.0 | 17.6 | +10.94 | 29.6 | 0.65 | 59.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 59-38 | 60.8 | 50.0 | 10.8 | +15.88 | 16.4 | 0.49 | 47.4 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.27 | 15.1 | 1.2 | 73.3 | keep collecting (15/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.6 | 51.9 | -0.2 | 40.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 25-12 | 67.6 | 50.0 | 17.6 | +10.94 | 29.6 | 0.65 | 59.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 36-29 | 55.4 | 50.0 | 5.4 | +4.0 | 6.2 | 0.58 | 50.8 | no edge shown yet |
| consensus_gap+money_level | total | 12-13 | 48.0 | 50.0 | -2.0 | -2.36 | -9.4 | -0.16 | 16.0 | keep collecting (25/30) |
| consensus_gap+money_moving | total | 10-7 | 58.8 | 50.0 | 8.8 | +1.98 | 11.7 | 0.59 | 41.2 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 17-23 | 42.5 | 50.0 | -7.5 | -7.82 | -19.5 | 0.2 | 40.0 | no edge shown yet |
| consensus_gap+sharp_gap | total | 13-16 | 44.8 | 50.0 | -5.2 | -4.33 | -14.9 | 0.0 | 27.6 | keep collecting (29/30) |
| money_moving+rlm_ratio | total | 10-6 | 62.5 | 50.0 | 12.5 | +3.22 | 20.1 | 0.62 | 56.2 | keep collecting (16/30) |
| consensus_gap+follow_move | total | 37-23 | 61.7 | 50.0 | 11.7 | +10.42 | 17.4 | 1.23 | 63.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-5 | 37.5 | 50.0 | -12.5 | -2.31 | -28.9 | 1.25 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | total | 8-5 | 61.5 | 50.0 | 11.5 | +2.17 | 16.7 | 1.31 | 46.2 | keep collecting (13/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-4 | 63.6 | 50.0 | 13.6 | +2.26 | 20.6 | 1.55 | 54.5 | keep collecting (11/30) |
| money_moving+rlm_quiet | total | 11-8 | 57.9 | 50.0 | 7.9 | +2.09 | 11.0 | 0.32 | 36.8 | keep collecting (19/30) |
| pin_value+rlm_quiet | total | 1-4 | 20.0 | 50.0 | -30.0 | -3.09 | -61.8 | -0.4 | 20.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | total | 14-6 | 70.0 | 50.0 | 20.0 | +6.81 | 34.1 | 0.35 | 55.0 | keep collecting (20/30) |
| rlm_quiet+sharp_gap | total | 18-10 | 64.3 | 50.0 | 14.3 | +6.49 | 23.2 | 0.5 | 46.4 | keep collecting (28/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 8-10 | 44.4 | 50.0 | -5.6 | -2.6 | -14.4 | 0.33 | 50.0 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 5-1 | 83.3 | 50.0 | 33.3 | +3.55 | 59.2 | 0.33 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | total | 2-6 | 25.0 | 50.0 | -25.0 | -4.14 | -51.7 | -0.12 | 25.0 | keep collecting (8/30) |
| pin_move+pin_value | total | 6-11 | 35.3 | 50.0 | -14.7 | -5.46 | -32.1 | 0.0 | 35.3 | keep collecting (17/30) |
| pin_move+sharp_gap | total | 0-6 | 0.0 | 50.0 | -50.0 | -6.0 | -100.0 | 0.67 | 33.3 | keep collecting (6/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.0 | 16.7 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -0.33 | 33.3 | keep collecting (3/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 623-885 | 41.3 | 41.3 | -0.0 | -103.24 | -6.8 |  |  | DROP: below break-even |
| pin_move | both | 1362-1362 | 50.0 | 49.5 | 0.5 | -52.34 | -1.9 |  |  | DROP: below break-even |
| money_delta | both | 784-1006 | 43.8 | 43.6 | 0.2 | -96.16 | -5.4 |  |  | DROP: below break-even |
| pin_rlm | both | 360-451 | 44.4 | 41.2 | 3.2 | +21.95 | 2.7 |  |  | DROP: below break-even |
| follow_move | both | 2214-2088 | 51.5 | 50.5 | 1.0 | -194.77 | -4.5 |  |  | no edge shown yet |
| rlm_ratio | both | 515-632 | 44.9 | 42.5 | 2.4 | -12.57 | -1.1 |  |  | DROP: below break-even |
| money_level | both | 2861-2153 | 57.1 | 55.7 | 1.4 | -201.87 | -4.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 2267-2529 | 47.3 | 47.8 | -0.6 | -325.29 | -6.8 |  |  | DROP: below break-even |
| money_moving | both | 2274-2526 | 47.4 | 48.1 | -0.7 | -333.95 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 961-925 | 51.0 | 48.7 | 2.3 | +15.57 | 0.8 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 850-870 | 49.4 | 50.9 | -1.5 | -124.09 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 296-246 | 54.6 | 53.3 | 1.4 | -15.93 | -2.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 365-445 | 45.1 | 48.3 | -3.2 | -51.07 | -6.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 213-187 | 53.2 | 52.2 | 1.1 | +12.91 | 3.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 47-72 | 39.5 | 38.5 | 1.0 | +1.88 | 1.6 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 296-293 | 50.3 | 47.1 | 3.2 | +21.73 | 3.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 54-71 | 43.2 | 39.6 | 3.6 | -0.63 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 364-451 | 44.7 | 47.7 | -3.0 | -51.4 | -6.3 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1154-1223 | 48.5 | 48.5 | 0.1 | -120.98 | -5.1 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1007-985 | 50.6 | 49.6 | 1.0 | -22.29 | -1.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 293-325 | 47.4 | 42.3 | 5.1 | +38.88 | 6.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 348-291 | 54.5 | 49.5 | 5.0 | +28.84 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 515-632 | 44.9 | 42.5 | 2.4 | -12.57 | -1.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1156-1227 | 48.5 | 48.3 | 0.2 | -115.55 | -4.8 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 757-823 | 47.9 | 48.0 | -0.1 | -41.95 | -2.7 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 351-436 | 44.6 | 41.2 | 3.4 | +27.82 | 3.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 431-457 | 48.5 | 48.1 | 0.4 | -17.61 | -2.0 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 501-614 | 44.9 | 42.6 | 2.3 | -9.14 | -0.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 2190-2447 | 47.2 | 47.9 | -0.6 | -306.88 | -6.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 341-367 | 48.2 | 43.0 | 5.2 | +57.73 | 8.2 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 437-412 | 51.5 | 49.6 | 1.9 | -11.46 | -1.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 304-311 | 49.4 | 43.9 | 5.6 | +54.16 | 8.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 757-832 | 47.6 | 47.8 | -0.2 | -47.87 | -3.0 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 96-94 | 50.5 | 46.2 | 4.3 | +11.18 | 5.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 293-325 | 47.4 | 42.3 | 5.1 | +38.88 | 6.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 360-451 | 44.4 | 41.2 | 3.2 | +21.95 | 2.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 92-72 | 56.1 | 48.4 | 7.7 | +11.75 | 7.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 437-466 | 48.4 | 48.1 | 0.3 | -21.37 | -2.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 515-632 | 44.9 | 42.5 | 2.4 | -12.57 | -1.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 385-483 | 44.4 | 44.2 | 0.1 | -62.18 | -7.2 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1502-1313 | 53.4 | 52.9 | 0.4 | -139.64 | -5.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1487-1304 | 53.3 | 52.7 | 0.5 | -134.32 | -4.8 |  |  | no edge shown yet |
| follow_move+money_level | both | 1286-921 | 58.3 | 56.4 | 1.9 | -76.09 | -3.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 179-169 | 51.4 | 47.4 | 4.1 | +1.58 | 0.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 567-369 | 60.6 | 60.1 | 0.5 | -26.2 | -2.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 725-651 | 52.7 | 53.3 | -0.6 | -65.34 | -4.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 477-439 | 52.1 | 50.1 | 2.0 | -23.43 | -2.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 49-97 | 33.6 | 38.0 | -4.4 | -29.48 | -20.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 623-885 | 41.3 | 41.3 | -0.0 | -103.24 | -6.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 348-496 | 41.2 | 40.9 | 0.3 | -36.07 | -4.3 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 577-812 | 41.5 | 42.3 | -0.7 | -94.78 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 94-159 | 37.2 | 38.1 | -1.0 | -5.84 | -2.3 |  |  | DROP: below break-even |
| money_delta+money_level | both | 225-237 | 48.7 | 46.8 | 1.9 | -9.89 | -2.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 171-156 | 52.3 | 47.0 | 5.3 | +23.74 | 7.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 572-801 | 41.7 | 42.2 | -0.5 | -88.6 | -6.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 284-418 | 40.5 | 39.6 | 0.8 | -18.45 | -2.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 340-489 | 41.0 | 40.9 | 0.1 | -35.6 | -4.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 188-294 | 39.0 | 40.9 | -1.9 | -58.94 | -12.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 318-376 | 45.8 | 42.9 | 2.9 | +22.51 | 3.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 165-222 | 42.6 | 39.6 | 3.0 | +18.21 | 4.7 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 276-328 | 45.7 | 45.1 | 0.6 | -18.77 | -3.1 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 114-94 | 54.8 | 46.3 | 8.5 | +16.03 | 7.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 191-255 | 42.8 | 40.9 | 2.0 | -10.25 | -2.3 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 263-339 | 43.7 | 42.4 | 1.3 | -31.23 | -5.2 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 89-98 | 47.6 | 48.1 | -0.6 | -6.61 | -3.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 182-432 | 29.6 | 28.3 | 1.4 | -57.58 | -9.4 |  |  | DROP: below break-even |
| rlm_quiet | spread | 145-143 | 50.3 | 50.9 | -0.5 | -8.44 | -2.9 |  |  | no edge shown yet |
| rlm_quiet | total | 296-310 | 48.8 | 50.0 | -1.2 | -37.21 | -6.1 |  |  | DROP: below break-even |
| pin_move | moneyline | 316-327 | 49.1 | 47.4 | 1.7 | +29.35 | 4.6 |  |  | DROP: below break-even |
| pin_move | spread | 512-520 | 49.6 | 50.2 | -0.6 | -53.13 | -5.1 |  |  | DROP: below break-even |
| pin_move | total | 534-515 | 50.9 | 50.0 | 0.9 | -28.56 | -2.7 |  |  | no edge shown yet |
| money_delta | moneyline | 157-405 | 27.9 | 29.1 | -1.2 | -67.84 | -12.1 |  |  | DROP: below break-even |
| money_delta | spread | 271-282 | 49.0 | 50.6 | -1.6 | -35.55 | -6.4 |  |  | DROP: below break-even |
| money_delta | total | 356-319 | 52.7 | 50.0 | 2.7 | +7.23 | 1.1 |  |  | no edge shown yet |
| pin_rlm | moneyline | 103-240 | 30.0 | 28.8 | 1.2 | -2.51 | -0.7 |  |  | DROP: below break-even |
| pin_rlm | spread | 67-54 | 55.4 | 50.7 | 4.7 | +6.88 | 5.7 |  |  | no edge shown yet |
| pin_rlm | total | 190-157 | 54.8 | 50.0 | 4.8 | +17.58 | 5.1 |  |  | no edge shown yet |
| follow_move | moneyline | 781-684 | 53.3 | 51.4 | 1.9 | -99.73 | -6.8 |  |  | no edge shown yet |
| follow_move | spread | 645-642 | 50.1 | 50.0 | 0.1 | -51.61 | -4.0 |  |  | DROP: below break-even |
| follow_move | total | 788-762 | 50.8 | 50.0 | 0.8 | -43.43 | -2.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 123-287 | 30.0 | 29.0 | 1.0 | -26.57 | -6.5 |  |  | DROP: below break-even |
| rlm_ratio | spread | 94-92 | 50.5 | 50.4 | 0.1 | -6.4 | -3.4 |  |  | no edge shown yet |
| rlm_ratio | total | 298-253 | 54.1 | 50.0 | 4.1 | +20.4 | 3.7 |  |  | no edge shown yet |
| money_level | moneyline | 1133-465 | 70.9 | 68.3 | 2.6 | -71.96 | -4.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 832-799 | 51.0 | 49.5 | 1.5 | -48.94 | -3.0 |  |  | no edge shown yet |
| money_level | total | 896-889 | 50.2 | 50.0 | 0.2 | -80.98 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 605-865 | 41.2 | 43.2 | -2.1 | -169.7 | -11.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 808-799 | 50.3 | 49.8 | 0.5 | -69.59 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | total | 854-865 | 49.7 | 50.0 | -0.3 | -86.0 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 618-847 | 42.2 | 44.0 | -1.8 | -157.73 | -10.8 |  |  | DROP: below break-even |
| money_moving | spread | 809-798 | 50.3 | 49.8 | 0.6 | -67.79 | -4.2 |  |  | DROP: below break-even |
| money_moving | total | 847-881 | 49.0 | 50.0 | -1.0 | -108.42 | -6.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 42-114 | 26.9 | 34.7 | -7.8 | +13.23 | 8.5 |  |  | DROP: below break-even |
| pin_value | spread | 428-387 | 52.5 | 49.9 | 2.6 | -14.45 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 491-424 | 53.7 | 50.0 | 3.7 | +16.8 | 1.8 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 421-505 | 45.5 | 51.9 | -6.4 | -135.19 | -14.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 183-156 | 54.0 | 49.5 | 4.4 | +0.96 | 0.3 |  |  | no edge shown yet |
| consensus_gap | total | 246-209 | 54.1 | 50.0 | 4.1 | +10.14 | 2.2 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 423-245 | 63.3 | 63.2 | 0.1 | -45.88 | -6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 407-242 | 62.7 | 62.7 | 0.0 | -47.54 | -7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 569-816 | 41.1 | 43.1 | -2.1 | -146.87 | -10.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 139-137 | 50.4 | 56.7 | -6.3 | -44.49 | -16.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-72 | 15.3 | 29.1 | -13.8 | -36.61 | -43.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 182-432 | 29.6 | 28.3 | 1.4 | -57.58 | -9.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 329-161 | 67.1 | 69.5 | -2.4 | -25.83 | -5.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 159-269 | 37.1 | 47.0 | -9.8 | -55.75 | -13.0 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 545-211 | 72.1 | 69.0 | 3.1 | -38.0 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 303-383 | 44.2 | 45.0 | -0.8 | -56.28 | -8.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 141-373 | 27.4 | 28.8 | -1.3 | -53.04 | -10.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 140-369 | 27.5 | 28.7 | -1.2 | -50.19 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 154-274 | 36.0 | 45.8 | -9.8 | -58.59 | -13.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 294-381 | 43.6 | 44.2 | -0.6 | -55.15 | -8.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 96-253 | 27.5 | 28.1 | -0.5 | -23.93 | -6.9 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 99-253 | 28.1 | 27.9 | 0.2 | -21.99 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 81-71 | 53.3 | 55.9 | -2.6 | +13.15 | 8.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-50 | 25.4 | 29.5 | -4.2 | -2.65 | -4.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 10-52 | 16.1 | 29.0 | -12.9 | -20.53 | -33.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 258-245 | 51.3 | 48.1 | 3.2 | +33.51 | 6.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 81-149 | 35.2 | 29.1 | 6.1 | +20.16 | 8.8 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 123-287 | 30.0 | 29.0 | 1.0 | -26.57 | -6.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 138-201 | 40.7 | 40.5 | 0.2 | +17.51 | 5.2 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 101-230 | 30.5 | 28.8 | 1.8 | +4.79 | 1.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 120-276 | 30.3 | 29.0 | 1.3 | -19.99 | -5.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 84-156 | 35.0 | 29.0 | 6.0 | +33.27 | 13.9 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 95-142 | 40.1 | 28.5 | 11.6 | +50.39 | 21.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 71-116 | 38.0 | 29.5 | 8.5 | +35.6 | 19.0 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 135-207 | 39.5 | 39.9 | -0.4 | +11.77 | 3.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 60-125 | 32.4 | 28.0 | 4.4 | +18.54 | 10.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 81-149 | 35.2 | 29.1 | 6.1 | +20.16 | 8.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 103-240 | 30.0 | 28.8 | 1.2 | -2.51 | -0.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 91-239 | 27.6 | 27.8 | -0.2 | -17.01 | -5.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 123-287 | 30.0 | 29.0 | 1.0 | -26.57 | -6.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 28-117 | 19.3 | 29.1 | -9.8 | -21.95 | -15.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-72 | 26.5 | 33.5 | -7.0 | +6.87 | 7.0 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 51-104 | 32.9 | 30.1 | 2.8 | -0.15 | -0.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 56-142 | 28.3 | 29.1 | -0.8 | -20.85 | -10.5 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-38 | 19.1 | 27.5 | -8.4 | -2.8 | -6.0 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 22-67 | 24.7 | 32.6 | -7.9 | +10.96 | 12.3 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-27 | 32.5 | 39.9 | -7.4 | -3.48 | -8.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-26 | 21.2 | 27.5 | -6.3 | -0.91 | -2.8 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 22-71 | 23.7 | 33.3 | -9.7 | +6.96 | 7.5 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 81-184 | 30.6 | 30.6 | -0.0 | -41.41 | -15.6 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 35-51 | 40.7 | 32.8 | 7.9 | +3.89 | 4.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 67-159 | 29.6 | 29.5 | 0.1 | -30.39 | -13.4 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 176-110 | 61.5 | 66.3 | -4.8 | -20.23 | -7.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-28 | 42.9 | 34.0 | 8.9 | -2.81 | -5.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-37 | 41.3 | 35.4 | 5.9 | -5.59 | -8.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 61-150 | 28.9 | 28.8 | 0.1 | -31.98 | -15.2 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-15 | 44.4 | 62.5 | -18.0 | -7.83 | -29.0 |  |  | keep collecting (27/30) |
| follow_move+pin_value | moneyline | 6-20 | 23.1 | 39.6 | -16.6 | -4.48 | -17.2 |  |  | keep collecting (26/30) |
| pin_value+rlm_quiet | moneyline | 3-14 | 17.6 | 27.5 | -9.9 | -0.5 | -2.9 |  |  | keep collecting (17/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 27.5 | -10.9 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 61-40 | 60.4 | 49.2 | 11.2 | +12.29 | 12.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | spread | 92-83 | 52.6 | 49.4 | 3.1 | -4.1 | -2.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 58-58 | 50.0 | 49.8 | 0.2 | -8.05 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 130-104 | 55.6 | 49.6 | 6.0 | +7.3 | 3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-5 | 64.3 | 50.6 | 13.7 | +2.65 | 18.9 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 92-83 | 52.6 | 49.5 | 3.1 | -4.16 | -2.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 352-332 | 51.5 | 49.8 | 1.6 | -11.91 | -1.7 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 340-339 | 50.1 | 50.2 | -0.1 | -27.81 | -4.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 51-42 | 54.8 | 50.6 | 4.2 | +4.54 | 4.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 137-103 | 57.1 | 49.8 | 7.3 | +16.9 | 7.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 94-92 | 50.5 | 50.4 | 0.1 | -6.4 | -3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 351-335 | 51.2 | 49.8 | 1.3 | -15.6 | -2.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 283-282 | 50.1 | 50.0 | 0.1 | -26.03 | -4.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 65-54 | 54.6 | 50.6 | 4.0 | +5.05 | 4.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 201-198 | 50.4 | 49.7 | 0.7 | -23.92 | -6.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 92-91 | 50.3 | 50.4 | -0.1 | -7.33 | -4.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 798-788 | 50.3 | 49.8 | 0.5 | -67.71 | -4.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 67-54 | 55.4 | 50.7 | 4.7 | +6.88 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 191-183 | 51.1 | 50.1 | 1.0 | -15.51 | -4.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 61-55 | 52.6 | 50.5 | 2.0 | +0.52 | 0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 284-283 | 50.1 | 50.0 | 0.1 | -26.12 | -4.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 23-21 | 52.3 | 50.5 | 1.7 | -0.77 | -1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 51-42 | 54.8 | 50.6 | 4.2 | +4.54 | 4.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 67-54 | 55.4 | 50.7 | 4.7 | +6.88 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-15 | 57.1 | 50.2 | 7.0 | +2.46 | 7.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 202-199 | 50.4 | 49.7 | 0.7 | -24.15 | -6.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 94-92 | 50.5 | 50.4 | 0.1 | -6.4 | -3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 333-318 | 51.2 | 49.6 | 1.6 | -15.09 | -2.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 52-55 | 48.6 | 50.1 | -1.5 | -7.82 | -7.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 627-604 | 50.9 | 49.5 | 1.4 | -38.84 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 102-84 | 54.8 | 49.1 | 5.7 | +3.45 | 1.9 |  |  | no edge shown yet |
| money_level+money_moving | spread | 625-600 | 51.0 | 49.5 | 1.5 | -36.59 | -3.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 263-267 | 49.6 | 49.8 | -0.2 | -29.47 | -5.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 211-198 | 51.6 | 49.4 | 2.2 | -15.74 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 25-21 | 54.3 | 50.5 | 3.8 | +0.47 | 1.0 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 101-111 | 47.6 | 50.6 | -3.0 | -18.69 | -8.8 |  |  | no edge shown yet |
| money_delta+money_level | spread | 87-90 | 49.2 | 50.1 | -1.0 | -11.61 | -6.6 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 162-181 | 47.2 | 50.5 | -3.2 | -34.8 | -10.1 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 75-57 | 56.8 | 50.5 | 6.3 | +8.79 | 6.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 158-177 | 47.2 | 50.4 | -3.3 | -34.47 | -10.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 145-143 | 50.3 | 50.9 | -0.5 | -8.44 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 29-18 | 61.7 | 51.0 | 10.7 | +8.47 | 18.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 52-43 | 54.7 | 50.9 | 3.8 | +4.56 | 4.8 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 36-24 | 60.0 | 50.3 | 9.7 | +8.52 | 14.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 83-95 | 46.6 | 50.8 | -4.1 | -19.65 | -11.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 36-52 | 40.9 | 50.5 | -9.6 | -19.55 | -22.2 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 33-32 | 50.8 | 50.8 | -0.0 | -2.14 | -3.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 41-48 | 46.1 | 51.0 | -4.9 | -10.1 | -11.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 53-42 | 55.8 | 50.9 | 4.9 | +6.43 | 6.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 80-81 | 49.7 | 51.0 | -1.3 | -6.7 | -4.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 18-11 | 62.1 | 51.3 | 10.8 | +5.58 | 19.2 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_quiet | spread | 9-7 | 56.2 | 51.0 | 5.3 | +0.76 | 4.7 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | spread | 20-20 | 50.0 | 50.9 | -0.9 | -2.41 | -6.0 |  |  | no edge shown yet |
| follow_move+money_delta | total | 203-188 | 51.9 | 50.0 | 1.9 | -2.09 | -0.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 454-468 | 49.2 | 50.0 | -0.8 | -57.17 | -6.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 453-458 | 49.7 | 50.0 | -0.3 | -47.94 | -5.3 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 823-843 | 49.4 | 50.0 | -0.6 | -92.3 | -5.5 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 136-124 | 52.3 | 50.0 | 2.3 | -3.82 | -1.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 74-58 | 56.1 | 50.0 | 6.1 | +7.81 | 5.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 140-117 | 54.5 | 50.0 | 4.5 | +7.56 | 2.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 499-508 | 49.6 | 50.0 | -0.4 | -52.79 | -5.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 511-511 | 50.0 | 50.0 | 0.0 | -44.81 | -4.4 |  |  | DROP: below break-even |
| money_level+pin_move | total | 286-274 | 51.1 | 50.0 | 1.1 | -15.64 | -2.8 |  |  | no edge shown yet |
| money_level+pin_value | total | 254-226 | 52.9 | 50.0 | 2.9 | +0.14 | 0.0 |  |  | no edge shown yet |
| pin_move+pin_value | total | 233-202 | 53.6 | 50.0 | 3.6 | +7.53 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 296-310 | 48.8 | 50.0 | -1.2 | -37.21 | -6.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 336-340 | 49.7 | 50.0 | -0.3 | -33.43 | -4.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 197-200 | 49.6 | 50.0 | -0.4 | -18.65 | -4.7 |  |  | no edge shown yet |
| money_delta+money_moving | total | 274-258 | 51.5 | 50.0 | 1.5 | -6.95 | -1.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 408-392 | 51.0 | 50.0 | 1.0 | -23.0 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_value | total | 205-168 | 55.0 | 50.0 | 5.0 | +16.42 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 208-192 | 52.0 | 50.0 | 2.0 | -4.65 | -1.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 213-196 | 52.1 | 50.0 | 2.1 | -4.18 | -1.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 114-93 | 55.1 | 50.0 | 5.1 | +8.78 | 4.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 118-94 | 55.7 | 50.0 | 5.7 | +11.35 | 5.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 96-69 | 58.2 | 50.0 | 8.2 | +16.27 | 9.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 41-21 | 66.1 | 50.0 | 16.1 | +15.65 | 25.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 27-18 | 60.0 | 50.0 | 10.0 | +6.37 | 14.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 86-96 | 47.3 | 50.0 | -2.7 | -16.86 | -9.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 274-255 | 51.8 | 50.0 | 1.8 | -3.95 | -0.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 191-194 | 49.6 | 50.0 | -0.4 | -18.1 | -4.7 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 103-96 | 51.8 | 50.0 | 1.8 | -2.17 | -1.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 142-129 | 52.4 | 50.0 | 2.4 | +1.03 | 0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 338-342 | 49.7 | 50.0 | -0.3 | -33.52 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_move | total | 409-401 | 50.5 | 50.0 | 0.5 | -27.98 | -3.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 66-64 | 50.8 | 50.0 | 0.8 | -3.7 | -2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-13 | 61.8 | 50.0 | 11.8 | +5.81 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 35-14 | 71.4 | 50.0 | 21.4 | +17.25 | 35.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 161-134 | 54.6 | 50.0 | 4.6 | +14.18 | 4.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 298-253 | 54.1 | 50.0 | 4.1 | +20.4 | 3.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 57-42 | 57.6 | 50.0 | 7.6 | +10.32 | 10.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 101-77 | 56.7 | 50.0 | 6.7 | +14.99 | 8.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 185-152 | 54.9 | 50.0 | 4.9 | +17.98 | 5.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 289-247 | 53.9 | 50.0 | 3.9 | +18.18 | 3.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 190-157 | 54.8 | 50.0 | 4.8 | +17.58 | 5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 172-140 | 55.1 | 50.0 | 5.1 | +18.04 | 5.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 66-47 | 58.4 | 50.0 | 8.4 | +12.86 | 11.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 161-134 | 54.6 | 50.0 | 4.6 | +14.18 | 4.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 190-157 | 54.8 | 50.0 | 4.8 | +17.58 | 5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 70-47 | 59.8 | 50.0 | 9.8 | +16.4 | 14.0 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 298-253 | 54.1 | 50.0 | 4.1 | +20.4 | 3.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 102-81 | 55.7 | 50.0 | 5.7 | +12.74 | 7.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 160-128 | 55.6 | 50.0 | 5.6 | +18.71 | 6.5 |  |  | no edge shown yet |
| money_delta+pin_value | total | 87-61 | 58.8 | 50.0 | 8.8 | +17.75 | 12.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 143-153 | 48.3 | 50.0 | -1.7 | -21.18 | -7.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 87-86 | 50.3 | 50.0 | 0.3 | -5.91 | -3.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 164-161 | 50.5 | 50.0 | 0.5 | -9.91 | -3.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 372-548 | 40.4 | -0.8 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 162-224 | 42.0 | 0.5 | -6.9 |  |
| rlm_quiet | close | <1k bets | 89-113 | 44.1 | 2.6 | -0.9 |  |
| rlm_quiet | close | pin $1-2k | 195-272 | 41.8 | -1.8 | -8.2 |  |
| rlm_quiet | close | pin $2k+ | 177-234 | 43.1 | 6.2 | 2.9 |  |
| rlm_quiet | close | pin limit <$1k | 109-95 | 53.4 | 3.7 | 6.2 |  |
| pin_move | close | 1-3k bets | 844-799 | 51.4 | 2.2 | 0.5 |  |
| pin_move | close | 3k+ bets | 352-398 | 46.9 | -3.0 | -8.5 |  |
| pin_move | close | <1k bets | 166-162 | 50.6 | 0.5 | 1.9 |  |
| pin_move | close | pin $1-2k | 632-626 | 50.2 | 0.3 | -1.6 |  |
| pin_move | close | pin $2k+ | 508-530 | 48.9 | 0.1 | -3.8 |  |
| pin_move | close | pin limit <$1k | 222-206 | 51.9 | 2.0 | 1.8 |  |
| money_delta | close | 1-3k bets | 476-599 | 44.3 | 0.2 | -7.2 |  |
| money_delta | close | 3k+ bets | 217-273 | 44.3 | 1.1 | -1.7 |  |
| money_delta | close | <1k bets | 91-134 | 40.4 | -2.2 | -4.9 |  |
| money_delta | close | pin $1-2k | 283-310 | 47.7 | 2.3 | 0.5 |  |
| money_delta | close | pin $2k+ | 212-296 | 41.7 | 1.5 | -6.1 |  |
| money_delta | close | pin limit <$1k | 119-105 | 53.1 | 3.4 | 3.8 |  |
| pin_rlm | close | 1-3k bets | 224-268 | 45.5 | 4.3 | 4.6 |  |
| pin_rlm | close | 3k+ bets | 90-132 | 40.5 | -0.4 | -8.7 |  |
| pin_rlm | close | <1k bets | 46-51 | 47.4 | 6.3 | 19.0 |  |
| pin_rlm | close | pin $1-2k | 160-192 | 45.5 | 2.0 | 2.6 |  |
| pin_rlm | close | pin $2k+ | 113-195 | 36.7 | 2.2 | -6.2 |  |
| pin_rlm | close | pin limit <$1k | 87-64 | 57.6 | 8.3 | 21.2 |  |
| follow_move | close | 1-3k bets | 1360-1263 | 51.8 | 1.7 | -3.7 |  |
| follow_move | close | 3k+ bets | 533-541 | 49.6 | -1.1 | -6.8 |  |
| follow_move | close | <1k bets | 321-281 | 53.3 | 2.0 | -3.8 |  |
| follow_move | close | pin $1-2k | 711-721 | 49.7 | -0.5 | -5.8 |  |
| follow_move | close | pin $2k+ | 630-553 | 53.3 | 2.6 | -0.3 |  |
| follow_move | close | pin limit <$1k | 273-244 | 52.8 | 2.8 | 2.0 |  |
| rlm_ratio | close | 1-3k bets | 324-399 | 44.8 | 2.1 | -1.8 |  |
| rlm_ratio | close | 3k+ bets | 121-161 | 42.9 | 0.6 | -6.2 |  |
| rlm_ratio | close | <1k bets | 70-72 | 49.3 | 7.2 | 12.4 |  |
| rlm_ratio | close | pin $1-2k | 192-208 | 48.0 | 3.3 | 3.2 |  |
| rlm_ratio | close | pin $2k+ | 111-163 | 40.5 | 4.3 | -3.3 |  |
| rlm_ratio | close | pin limit <$1k | 105-78 | 57.4 | 7.9 | 14.4 |  |
| money_level | close | 1-3k bets | 1781-1269 | 58.4 | 2.7 | -2.1 |  |
| money_level | close | 3k+ bets | 690-585 | 54.1 | -1.2 | -6.0 |  |
| money_level | close | <1k bets | 390-294 | 57.0 | 0.7 | -8.4 |  |
| money_level | close | pin $1-2k | 855-758 | 53.0 | -0.8 | -6.4 |  |
| money_level | close | pin $2k+ | 796-612 | 56.5 | -1.4 | -6.1 |  |
| money_level | close | pin limit <$1k | 299-300 | 49.9 | -0.3 | -5.5 |  |
| sharp_gap | close | 1-3k bets | 1389-1521 | 47.7 | -0.2 | -6.7 |  |
| sharp_gap | close | 3k+ bets | 564-673 | 45.6 | -1.8 | -6.9 |  |
| sharp_gap | close | <1k bets | 314-331 | 48.7 | 0.1 | -6.2 |  |
| sharp_gap | close | pin $1-2k | 724-820 | 46.9 | -1.3 | -6.3 |  |
| sharp_gap | close | pin $2k+ | 610-746 | 45.0 | -1.1 | -6.8 |  |
| sharp_gap | close | pin limit <$1k | 298-276 | 51.9 | 2.1 | 2.1 |  |
| money_moving | close | 1-3k bets | 1399-1518 | 48.0 | -0.2 | -6.7 |  |
| money_moving | close | 3k+ bets | 567-674 | 45.7 | -2.2 | -8.0 |  |
| money_moving | close | <1k bets | 308-330 | 48.3 | 0.0 | -5.5 |  |
| money_moving | close | pin $1-2k | 725-823 | 46.8 | -1.6 | -6.5 |  |
| money_moving | close | pin $2k+ | 621-736 | 45.8 | -0.4 | -5.8 |  |
| money_moving | close | pin limit <$1k | 291-288 | 50.3 | 0.5 | -1.0 |  |
| pin_value | close | 1-3k bets | 612-558 | 52.3 | 3.8 | 3.8 |  |
| pin_value | close | 3k+ bets | 218-253 | 46.3 | -2.9 | -10.8 |  |
| pin_value | close | <1k bets | 129-113 | 53.3 | 5.0 | 8.2 |  |
| pin_value | close | pin $1-2k | 454-454 | 50.0 | 1.2 | -1.7 |  |
| pin_value | close | pin $2k+ | 272-299 | 47.6 | 0.0 | -2.1 |  |
| pin_value | close | pin limit <$1k | 235-172 | 57.7 | 7.8 | 10.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 508-514 | 49.7 | -1.0 | -8.6 |  |
| consensus_gap | close | 3k+ bets | 230-211 | 52.2 | -0.5 | 1.3 |  |
| consensus_gap | close | <1k bets | 111-142 | 43.9 | -5.2 | -15.9 |  |
| consensus_gap | close | pin $1-2k | 260-239 | 52.1 | 0.8 | 3.3 |  |
| consensus_gap | close | pin $2k+ | 262-232 | 53.0 | -1.6 | -1.7 |  |
| consensus_gap | close | pin limit <$1k | 92-77 | 54.4 | 4.5 | 5.0 |  |
| consensus_gap+follow_move | close | 1-3k bets | 174-152 | 53.4 | 1.8 | -2.7 |  |
| consensus_gap+money_level | close | 1-3k bets | 350-198 | 63.9 | 3.7 | 3.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 220-261 | 45.7 | -2.1 | -8.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 128-108 | 54.2 | 3.6 | 7.9 |  |
| consensus_gap+pin_value | close | 1-3k bets | 186-183 | 50.4 | 3.6 | 3.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 220-265 | 45.4 | -2.0 | -8.3 |  |
| follow_move+money_level | close | 1-3k bets | 811-553 | 59.5 | 3.5 | -1.0 |  |
| follow_move+money_moving | close | 1-3k bets | 731-749 | 49.4 | 1.0 | -3.5 |  |
| follow_move+pin_move | close | 1-3k bets | 619-589 | 51.2 | 2.1 | -0.5 |  |
| follow_move+pin_value | close | 1-3k bets | 223-175 | 56.0 | 6.7 | 8.4 |  |
| follow_move+sharp_gap | close | 1-3k bets | 734-753 | 49.4 | 1.2 | -3.2 |  |
| money_level+money_moving | close | 1-3k bets | 949-780 | 54.9 | 2.0 | -2.2 |  |
| money_level+pin_move | close | 1-3k bets | 463-385 | 54.6 | 1.8 | -0.8 |  |
| money_level+pin_value | close | 1-3k bets | 313-252 | 55.4 | 5.5 | 3.7 |  |
| money_level+sharp_gap | close | 1-3k bets | 934-775 | 54.7 | 1.9 | -2.2 |  |
| money_moving+pin_move | close | 1-3k bets | 488-486 | 50.1 | 2.3 | 0.9 |  |
| money_moving+pin_value | close | 1-3k bets | 278-273 | 50.5 | 2.5 | 1.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1347-1471 | 47.8 | -0.1 | -6.4 |  |
| pin_move+pin_value | close | 1-3k bets | 281-240 | 53.9 | 4.4 | 3.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 491-491 | 50.0 | 2.3 | 0.8 |  |
| pin_value+sharp_gap | close | 1-3k bets | 283-282 | 50.1 | 2.2 | 0.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 372-548 | 40.4 | -0.8 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 206-312 | 39.8 | -0.9 | -6.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 50-97 | 34.0 | -4.3 | -17.0 |  |
| follow_move+money_delta | close | 1-3k bets | 247-290 | 46.0 | 1.3 | -6.7 |  |
| money_delta+money_level | close | 1-3k bets | 148-138 | 51.7 | 4.0 | 4.1 |  |
| money_delta+money_moving | close | 1-3k bets | 349-489 | 41.6 | -0.9 | -10.0 |  |
| money_delta+pin_value | close | 1-3k bets | 107-90 | 54.3 | 7.3 | 11.1 |  |
| money_delta+sharp_gap | close | 1-3k bets | 348-485 | 41.8 | -0.8 | -9.7 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 178-191 | 48.2 | 2.9 | -1.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 32-48 | 40.0 | 1.8 | 3.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 76-55 | 58.0 | 10.7 | 12.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 213-218 | 49.4 | 6.4 | 9.0 |  |
| pin_rlm+pin_value | close | 1-3k bets | 63-58 | 52.1 | 6.2 | 11.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 224-268 | 45.5 | 4.3 | 4.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 117-152 | 43.5 | 2.3 | -4.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 219-260 | 45.7 | 4.4 | 5.4 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 37-50 | 42.5 | 3.1 | 0.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 324-399 | 44.8 | 2.1 | -1.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 164-215 | 43.3 | 0.5 | -9.9 |  |
| money_level+rlm_ratio | close | 1-3k bets | 122-107 | 53.3 | 5.2 | 3.1 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 316-388 | 44.9 | 2.1 | -1.3 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 189-186 | 50.4 | 6.5 | 8.5 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 61-45 | 57.5 | 9.4 | 10.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 324-399 | 44.8 | 2.1 | -1.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 28-65 | 30.1 | -6.5 | -23.2 |  |
| follow_move+pin_rlm | close | 1-3k bets | 177-197 | 47.3 | 5.0 | 3.7 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 200-308 | 39.4 | -1.2 | -7.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 190-229 | 45.3 | 2.5 | -0.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 96-139 | 40.9 | 1.5 | -1.6 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 177-197 | 47.3 | 5.0 | 3.7 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 168-266 | 38.7 | -0.7 | -6.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 113-181 | 38.4 | -2.8 | -17.7 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 53-57 | 48.2 | 0.8 | 1.6 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 90-67 | 57.3 | 1.5 | 0.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 99-116 | 46.0 | -3.5 | 3.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 69-58 | 54.3 | -0.1 | -0.1 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -2.2 | -11.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 78-74 | 51.3 | 3.1 | 2.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 13-13 | 50.0 | 8.4 | 12.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 99-116 | 46.0 | -2.7 | 5.2 |  |
| follow_move+money_moving | close | 3k+ bets | 270-331 | 44.9 | -3.6 | -12.0 |  |
| follow_move+pin_move | close | 3k+ bets | 275-283 | 49.3 | -0.8 | -3.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 80-93 | 46.2 | 4.0 | 2.9 |  |
| follow_move+pin_value | close | 3k+ bets | 82-90 | 47.7 | -2.2 | -10.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 121-161 | 42.9 | 0.6 | -6.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 268-331 | 44.7 | -3.2 | -11.0 |  |
| money_moving+pin_move | close | 3k+ bets | 184-243 | 43.1 | -5.2 | -13.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 86-125 | 40.8 | -0.0 | -7.8 |  |
| money_moving+pin_value | close | 3k+ bets | 101-138 | 42.3 | -6.3 | -16.0 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 115-155 | 42.6 | 0.2 | -6.8 |  |
| money_moving+sharp_gap | close | 3k+ bets | 543-648 | 45.6 | -1.9 | -7.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 85-110 | 43.6 | 0.8 | -2.5 |  |
| pin_move+pin_value | close | 3k+ bets | 100-123 | 44.8 | -4.8 | -15.4 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 80-92 | 46.5 | 2.9 | 1.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 181-247 | 42.3 | -5.7 | -14.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 22-30 | 42.3 | -4.9 | -19.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 80-93 | 46.2 | 4.0 | 2.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 90-132 | 40.5 | -0.4 | -8.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 22-24 | 47.8 | -0.8 | -9.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 103-139 | 42.6 | -6.1 | -15.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 121-161 | 42.9 | 0.6 | -6.2 |  |
| follow_move+money_delta | close | 3k+ bets | 93-134 | 41.0 | -2.4 | -11.1 |  |
| money_level+money_moving | close | 3k+ bets | 354-356 | 49.9 | -2.7 | -8.6 |  |
| money_level+sharp_gap | close | 3k+ bets | 345-350 | 49.6 | -2.5 | -8.1 |  |
| follow_move+money_level | close | 3k+ bets | 296-253 | 53.9 | -2.5 | -8.7 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-39 | 48.0 | 1.5 | -3.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 145-113 | 56.2 | -3.7 | -7.7 |  |
| money_level+pin_move | close | 3k+ bets | 177-181 | 49.4 | -4.8 | -11.5 |  |
| money_level+pin_value | close | 3k+ bets | 109-128 | 46.0 | -4.5 | -14.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | 2.9 | -4.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 162-224 | 42.0 | 0.5 | -6.9 |  |
| money_delta+money_moving | close | 3k+ bets | 163-218 | 42.8 | 0.6 | -1.3 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 72-109 | 39.8 | -0.2 | -8.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 90-134 | 40.2 | -1.0 | -10.2 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 86-132 | 39.4 | -1.9 | -11.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 33-36 | 47.8 | 8.6 | 31.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 48-77 | 38.4 | -1.9 | -10.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 159-211 | 43.0 | 0.9 | -0.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 91-113 | 44.6 | 2.1 | -0.0 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 45-65 | 40.9 | 0.8 | -3.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 23-33 | 41.1 | -8.0 | -22.0 |  |
| money_delta+money_level | close | 3k+ bets | 59-68 | 46.5 | 0.8 | -6.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-24 | 51.0 | 6.7 | 5.4 |  |
| money_delta+pin_value | close | 3k+ bets | 46-53 | 46.5 | -0.6 | -8.4 |  |
| money_delta+pin_move | close | 3k+ bets | 75-98 | 43.4 | -1.7 | -5.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 53-68 | 43.8 | 3.2 | 2.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 64-80 | 44.4 | 2.8 | 0.8 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 199-173 | 53.5 | -0.0 | -9.7 |  |
| money_level+sharp_gap | close | <1k bets | 208-175 | 54.3 | 0.4 | -9.6 |  |
| money_moving+sharp_gap | close | <1k bets | 300-324 | 48.1 | -0.1 | -5.7 |  |
| consensus_gap+money_level | close | <1k bets | 72-57 | 55.8 | -4.2 | -16.7 |  |
| consensus_gap+money_moving | close | <1k bets | 46-68 | 40.4 | -7.6 | -17.8 |  |
| consensus_gap+pin_move | close | <1k bets | 16-21 | 43.2 | -10.6 | -15.1 |  |
| consensus_gap+pin_value | close | <1k bets | 31-36 | 46.3 | 0.2 | 7.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 45-70 | 39.1 | -8.2 | -19.5 |  |
| money_level+pin_move | close | <1k bets | 85-82 | 50.9 | -2.9 | -8.9 |  |
| money_level+pin_value | close | <1k bets | 55-58 | 48.7 | -1.5 | -8.7 |  |
| money_moving+pin_move | close | <1k bets | 85-91 | 48.3 | 0.4 | 6.1 |  |
| money_moving+pin_value | close | <1k bets | 52-45 | 53.6 | 5.7 | 15.0 |  |
| pin_move+pin_value | close | <1k bets | 56-48 | 53.8 | 4.3 | 5.4 |  |
| pin_move+sharp_gap | close | <1k bets | 85-91 | 48.3 | 0.2 | 4.3 |  |
| pin_value+sharp_gap | close | <1k bets | 51-44 | 53.7 | 5.6 | 15.4 |  |
| follow_move+money_delta | close | <1k bets | 45-59 | 43.3 | -0.0 | -0.8 |  |
| follow_move+money_moving | close | <1k bets | 153-140 | 52.2 | 3.2 | 2.1 |  |
| follow_move+pin_move | close | <1k bets | 113-110 | 50.7 | 0.3 | 3.5 |  |
| follow_move+sharp_gap | close | <1k bets | 154-140 | 52.4 | 2.9 | 0.5 |  |
| money_delta+money_moving | close | <1k bets | 65-105 | 38.2 | -2.6 | -3.5 |  |
| money_delta+pin_move | close | <1k bets | 23-39 | 37.1 | -7.1 | -7.1 |  |
| money_delta+sharp_gap | close | <1k bets | 65-105 | 38.2 | -2.6 | -3.5 |  |
| follow_move+rlm_quiet | close | <1k bets | 89-113 | 44.1 | 2.6 | -0.9 |  |
| follow_move+rlm_ratio | close | <1k bets | 70-72 | 49.3 | 7.2 | 12.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 27-36 | 42.9 | 2.4 | 8.8 |  |
| money_delta+rlm_ratio | close | <1k bets | 35-44 | 44.3 | 2.7 | 6.4 |  |
| money_moving+rlm_quiet | close | <1k bets | 54-49 | 52.4 | 11.2 | 26.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 70-71 | 49.6 | 7.4 | 13.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 44-43 | 50.6 | 10.6 | 25.3 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 52-50 | 51.0 | 9.6 | 22.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 70-72 | 49.3 | 7.2 | 12.4 |  |
| follow_move+money_level | close | <1k bets | 179-112 | 61.5 | 3.3 | -3.9 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -5.5 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.9 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 21-35 | 37.5 | -2.4 | 0.6 |  |
| money_moving+pin_rlm | close | <1k bets | 46-51 | 47.4 | 6.3 | 19.0 |  |
| pin_rlm+sharp_gap | close | <1k bets | 46-51 | 47.4 | 6.3 | 19.0 |  |
| money_delta+pin_value | close | <1k bets | 18-13 | 58.1 | 11.4 | 33.2 |  |
| consensus_gap+follow_move | close | <1k bets | 32-27 | 54.2 | -1.5 | -14.6 |  |
| follow_move+pin_rlm | close | <1k bets | 36-35 | 50.7 | 8.4 | 28.1 |  |
| follow_move+pin_value | close | <1k bets | 43-25 | 63.2 | 13.8 | 20.2 |  |
| pin_move+pin_rlm | close | <1k bets | 43-39 | 52.4 | 8.8 | 29.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 37-34 | 52.1 | 8.0 | 33.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 35-33 | 51.5 | 7.2 | 28.8 |  |
| pin_rlm+pin_value | close | <1k bets | 11-6 | 64.7 | 18.9 | 43.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 24-18 | 57.1 | 17.3 | 60.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 36-35 | 50.7 | 8.4 | 28.1 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.0 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.3 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-31 | 36.7 | -7.6 | -27.3 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.5 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.6 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.4 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.3 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 98-78 | 55.7 | 2.4 | 1.0 |  |
| consensus_gap+money_moving | close | pin $1-2k | 114-121 | 48.5 | -0.6 | 4.2 |  |
| consensus_gap+pin_move | close | pin $1-2k | 98-86 | 53.3 | 0.8 | 6.2 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-25 | 45.7 | 4.4 | 20.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 138-139 | 49.8 | 2.5 | 1.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.2 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 112-118 | 48.7 | 0.4 | 5.7 |  |
| follow_move+money_moving | close | pin $1-2k | 400-437 | 47.8 | -1.0 | -5.2 |  |
| follow_move+pin_move | close | pin $1-2k | 459-473 | 49.2 | -0.6 | -3.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 136-151 | 47.4 | 2.7 | 4.5 |  |
| follow_move+pin_value | close | pin $1-2k | 166-159 | 51.1 | 1.4 | -3.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 192-208 | 48.0 | 3.3 | 3.2 |  |
| follow_move+sharp_gap | close | pin $1-2k | 403-437 | 48.0 | -0.6 | -4.9 |  |
| money_moving+pin_move | close | pin $1-2k | 352-387 | 47.6 | -1.2 | -3.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 155-183 | 45.9 | 2.0 | 3.7 |  |
| money_moving+pin_value | close | pin $1-2k | 192-219 | 46.7 | -1.8 | -7.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 188-199 | 48.6 | 3.6 | 4.4 |  |
| money_moving+sharp_gap | close | pin $1-2k | 701-796 | 46.8 | -1.4 | -6.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 156-167 | 48.3 | 3.4 | 7.8 |  |
| pin_move+pin_value | close | pin $1-2k | 202-208 | 49.3 | -0.5 | -5.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 147-148 | 49.8 | 4.0 | 8.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 355-392 | 47.5 | -1.0 | -3.5 |  |
| pin_rlm+pin_value | close | pin $1-2k | 40-49 | 44.9 | -2.9 | -10.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 136-151 | 47.4 | 2.7 | 4.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 160-192 | 45.5 | 2.0 | 2.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 42-41 | 50.6 | 1.4 | -3.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 194-217 | 47.2 | -1.2 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 192-208 | 48.0 | 3.3 | 3.2 |  |
| follow_move+money_level | close | pin $1-2k | 414-354 | 53.9 | -0.2 | -5.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 72-62 | 53.7 | 6.1 | 4.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 453-464 | 49.4 | -2.0 | -8.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-22 | 37.1 | -4.6 | -17.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 195-272 | 41.8 | -1.8 | -8.2 |  |
| money_level+money_moving | close | pin $1-2k | 457-468 | 49.4 | -2.3 | -8.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 163-124 | 56.8 | -0.4 | -3.4 |  |
| money_level+pin_value | close | pin $1-2k | 227-210 | 51.9 | 1.9 | -2.9 |  |
| money_level+pin_move | close | pin $1-2k | 341-322 | 51.4 | -1.2 | -6.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 117-152 | 43.5 | -0.0 | -0.3 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 132-167 | 44.1 | -0.9 | -1.0 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 72-102 | 41.4 | -1.6 | 0.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 95-130 | 42.2 | -0.3 | -0.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 117-155 | 43.0 | -0.3 | -1.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 51-47 | 52.0 | 5.8 | 2.0 |  |
| follow_move+money_delta | close | pin $1-2k | 149-168 | 47.0 | 1.5 | -3.0 |  |
| money_delta+money_moving | close | pin $1-2k | 203-251 | 44.7 | 0.6 | -2.5 |  |
| money_delta+pin_move | close | pin $1-2k | 137-144 | 48.8 | 2.3 | 2.3 |  |
| money_delta+pin_rlm | close | pin $1-2k | 91-110 | 45.3 | 2.2 | 0.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 102-118 | 46.4 | 2.2 | -1.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 202-247 | 45.0 | 0.9 | -1.8 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 85-81 | 51.2 | 3.5 | -0.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-35 | 48.5 | 7.5 | 29.0 |  |
| money_delta+pin_value | close | pin $1-2k | 85-78 | 52.1 | 4.0 | 4.6 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 64-101 | 38.8 | -3.9 | -13.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 35-59 | 37.2 | -11.7 | -28.5 |  |
| consensus_gap+follow_move | close | pin $2k+ | 87-62 | 58.4 | 0.7 | -3.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 21-49 | 30.0 | -5.1 | -31.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 177-116 | 60.4 | -4.4 | -7.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 94-135 | 41.0 | -7.3 | -10.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 80-75 | 51.6 | -1.4 | -5.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 89-96 | 48.1 | 3.0 | 5.9 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.7 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 94-139 | 40.3 | -7.9 | -10.5 |  |
| follow_move+money_delta | close | pin $2k+ | 88-121 | 42.1 | 2.1 | -6.0 |  |
| follow_move+money_level | close | pin $2k+ | 351-231 | 60.3 | 0.6 | -2.6 |  |
| follow_move+money_moving | close | pin $2k+ | 288-315 | 47.8 | 1.2 | -4.0 |  |
| follow_move+pin_move | close | pin $2k+ | 394-367 | 51.8 | 2.7 | 1.3 |  |
| follow_move+pin_value | close | pin $2k+ | 82-73 | 52.9 | 4.4 | 6.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 111-163 | 40.5 | 4.3 | -3.3 |  |
| follow_move+sharp_gap | close | pin $2k+ | 282-317 | 47.1 | 0.7 | -4.7 |  |
| money_delta+money_level | close | pin $2k+ | 58-56 | 50.9 | 6.1 | 3.0 |  |
| money_delta+money_moving | close | pin $2k+ | 153-238 | 39.1 | 1.2 | -7.2 |  |
| money_delta+pin_move | close | pin $2k+ | 83-129 | 39.2 | -1.9 | -12.2 |  |
| money_delta+pin_value | close | pin $2k+ | 47-61 | 43.5 | -0.3 | -5.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 53-86 | 38.1 | 1.9 | -7.7 |  |
| money_delta+sharp_gap | close | pin $2k+ | 151-235 | 39.1 | 1.1 | -7.1 |  |
| money_level+money_moving | close | pin $2k+ | 418-390 | 51.7 | -1.3 | -5.8 |  |
| money_level+pin_move | close | pin $2k+ | 263-215 | 55.0 | -0.9 | -4.1 |  |
| money_level+pin_value | close | pin $2k+ | 124-131 | 48.6 | -1.7 | -9.7 |  |
| money_level+rlm_ratio | close | pin $2k+ | 37-38 | 49.3 | 4.3 | -0.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 412-395 | 51.1 | -1.9 | -6.4 |  |
| money_moving+pin_move | close | pin $2k+ | 260-302 | 46.3 | 0.2 | -5.0 |  |
| money_moving+pin_value | close | pin $2k+ | 132-161 | 45.1 | -1.5 | -3.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 111-161 | 40.8 | 4.6 | -2.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 602-728 | 45.3 | -0.8 | -6.2 |  |
| pin_move+pin_value | close | pin $2k+ | 122-126 | 49.2 | 0.3 | -6.1 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 89-111 | 44.5 | 7.0 | 6.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 256-306 | 45.6 | -0.4 | -5.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 14-17 | 45.2 | 1.4 | -12.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 132-165 | 44.4 | -2.2 | -4.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 111-163 | 40.5 | 4.3 | -3.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-42 | 25.0 | -8.6 | -32.0 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-24 | 33.3 | -0.7 | -28.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 90-124 | 42.1 | 6.8 | 3.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 177-234 | 43.1 | 6.2 | 2.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 113-192 | 37.0 | 2.7 | -5.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 86-132 | 39.4 | 5.5 | -1.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 99-136 | 42.1 | 5.8 | 2.5 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 127-157 | 44.7 | 6.6 | 5.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 56-94 | 37.3 | 5.6 | 1.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 90-124 | 42.1 | 6.8 | 3.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 113-195 | 36.7 | 2.2 | -6.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 66-112 | 37.1 | 5.3 | -2.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 85-133 | 39.0 | 4.8 | -3.0 |  |
| money_delta+pin_rlm | close | pin $2k+ | 56-109 | 33.9 | -0.2 | -12.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 36-26 | 58.1 | 14.5 | 16.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 20-31 | 39.2 | -0.9 | -5.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 50-80 | 38.5 | 2.3 | -7.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 17-22 | 43.6 | -0.2 | 8.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 65-65 | 50.0 | 0.3 | -4.0 |  |
| money_level+money_moving | close | pin limit <$1k | 152-157 | 49.2 | -0.8 | -6.1 |  |
| money_level+sharp_gap | close | pin limit <$1k | 151-149 | 50.3 | 0.3 | -4.2 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 276-261 | 51.4 | 1.7 | 1.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 49-47 | 51.0 | 0.7 | -5.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 35-26 | 57.4 | 8.2 | 15.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 69-58 | 54.3 | 4.8 | 6.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 169-159 | 51.5 | 1.8 | 1.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 178-159 | 52.8 | 3.0 | 3.1 |  |
| money_level+pin_move | close | pin limit <$1k | 121-114 | 51.5 | 1.4 | -2.0 |  |
| money_level+pin_value | close | pin limit <$1k | 126-98 | 56.2 | 6.2 | 6.3 |  |
| pin_move+pin_value | close | pin limit <$1k | 113-78 | 59.2 | 9.2 | 14.7 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 39-20 | 66.1 | 16.3 | 23.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 44-40 | 52.4 | 3.3 | 4.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 47-43 | 52.2 | 3.0 | 3.9 |  |
| follow_move+money_level | close | pin limit <$1k | 138-127 | 52.1 | 1.7 | -1.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 154-145 | 51.5 | 1.7 | 0.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 100-59 | 62.9 | 12.8 | 19.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 145-134 | 52.0 | 2.2 | 3.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 107-77 | 58.2 | 8.3 | 12.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 146-134 | 52.1 | 2.4 | 3.9 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 111-84 | 56.9 | 7.1 | 10.4 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 109-95 | 53.4 | 3.7 | 6.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 75-58 | 56.4 | 6.9 | 13.7 |  |
| money_delta+money_moving | close | pin limit <$1k | 98-88 | 52.7 | 3.0 | 3.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 17-11 | 60.7 | 12.3 | 31.2 |  |
| money_delta+money_level | close | pin limit <$1k | 32-34 | 48.5 | -1.5 | -7.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 39-17 | 69.6 | 20.0 | 40.4 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 96-86 | 52.7 | 3.1 | 3.6 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 56-55 | 50.5 | 1.0 | 0.7 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-5 | 70.6 | 23.2 | 60.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 44-36 | 55.0 | 5.8 | 11.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 83-61 | 57.6 | 8.4 | 21.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 86-64 | 57.3 | 7.9 | 17.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 36-14 | 72.0 | 22.4 | 46.3 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 87-64 | 57.6 | 8.3 | 21.2 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 37-17 | 68.5 | 18.5 | 31.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 33-29 | 53.2 | 3.9 | 2.4 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 59-52 | 53.2 | 3.7 | 8.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 67-50 | 57.3 | 7.8 | 16.2 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 105-78 | 57.4 | 7.9 | 14.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 53-45 | 54.1 | 4.5 | 4.1 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 68-56 | 54.8 | 5.3 | 11.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 98-74 | 57.0 | 7.5 | 13.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 68-52 | 56.7 | 7.2 | 14.9 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 37-26 | 58.7 | 9.8 | 24.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 67-50 | 57.3 | 7.8 | 16.2 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 64-46 | 58.2 | 8.8 | 18.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 105-78 | 57.4 | 7.9 | 14.4 |  |
| money_level+pin_rlm | close | pin limit <$1k | 27-21 | 56.2 | 6.2 | 7.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 34-27 | 55.7 | 6.1 | 7.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 36-14 | 72.0 | 22.0 | 37.6 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-6 | 66.7 | 17.9 | 27.4 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.0 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 5-11 | 31.2 | -10.0 | -14.9 | 0.06 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.6 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 73-92 | 44.2 | 7.6 | 15.9 | 0.33 |
| rlm_quiet | early | pin $1-2k | 5-11 | 31.2 | -3.3 | -8.7 | -0.41 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 10-13 | 43.5 | -2.7 | -14.0 | 0.14 |
| pin_move | early | 1-3k bets | 1-6 | 14.3 | -36.0 | -73.6 | 0.19 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.8 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 24-35 | 40.7 | -9.2 | -21.6 | 0.16 |
| pin_move | early | pin $1-2k | 8-19 | 29.6 | -20.9 | -40.2 | 0.5 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.8 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 17-26 | 39.5 | -10.5 | -25.7 | 0.17 |
| money_delta | early | 1-3k bets | 2-3 | 40.0 | -5.5 | -25.9 | -0.34 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 15-13 | 53.6 | 14.7 | 36.7 | 0.95 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -35.7 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 7-1 | 87.5 | 37.3 | 66.3 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-4 | 0.0 | -38.8 | -100.0 | -0.08 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.7 | -72.5 | -0.29 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.5 | -100.0 | -0.13 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.5 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 40-26 | 60.6 | 10.1 | 10.1 | 0.12 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.4 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1194-1035 | 53.6 | 3.0 | -1.5 | 0.12 |
| follow_move | early | pin $1-2k | 57-46 | 55.3 | 6.0 | 4.8 | -0.42 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.4 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 99-78 | 55.9 | 6.6 | 6.1 | -0.09 |
| rlm_ratio | early | 1-3k bets | 9-5 | 64.3 | 21.9 | 53.4 | -0.09 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.7 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 44-43 | 50.6 | 13.5 | 37.7 | 0.42 |
| rlm_ratio | early | pin $1-2k | 2-6 | 25.0 | -17.3 | -2.8 | -1.3 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 14-6 | 70.0 | 29.0 | 40.1 | 0.23 |
| money_level | early | 1-3k bets | 46-24 | 65.7 | 10.3 | 10.0 | 0.16 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.3 | -7.7 | -0.39 |
| money_level | early | <1k bets | 300-200 | 60.0 | 1.1 | -5.2 | -0.1 |
| money_level | early | pin $1-2k | 33-18 | 64.7 | 2.5 | 1.3 | -0.0 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.6 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 52-43 | 54.7 | 3.7 | 1.4 | 0.23 |
| sharp_gap | early | 1-3k bets | 37-33 | 52.9 | 6.3 | 10.6 | -0.02 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.4 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 244-215 | 53.2 | 4.2 | 5.1 | 0.23 |
| sharp_gap | early | pin $1-2k | 24-25 | 49.0 | -4.8 | -12.7 | -0.21 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -5.8 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 47-41 | 53.4 | 6.3 | 7.8 | 0.22 |
| money_moving | early | 1-3k bets | 33-18 | 64.7 | 13.8 | 21.5 | 0.13 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.3 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 175-149 | 54.0 | 3.8 | 5.6 | 0.21 |
| money_moving | early | pin $1-2k | 15-16 | 48.4 | -6.5 | -22.2 | 0.26 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.6 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 47-21 | 69.1 | 19.4 | 36.6 | 0.34 |
| pin_value | early | 1-3k bets | 17-13 | 56.7 | 7.7 | 6.6 | -0.13 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 75-86 | 46.6 | -2.7 | -11.9 | 0.12 |
| pin_value | early | pin $1-2k | 23-39 | 37.1 | -10.9 | -30.4 | 0.22 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 70-62 | 53.0 | 3.3 | 0.4 | 0.03 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 16-20 | 44.4 | -3.7 | -13.0 | 0.11 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.1 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 577-621 | 48.2 | -2.8 | -10.8 | 0.44 |
| consensus_gap | early | pin $1-2k | 31-34 | 47.7 | -2.3 | -11.9 | 0.36 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.1 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 42-53 | 44.2 | -7.7 | -17.4 | 0.27 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-3 | 40.0 | -5.5 | -25.9 | -0.34 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -19.9 | -53.2 | -0.43 |
| money_level+money_moving | early | 1-3k bets | 24-8 | 75.0 | 19.4 | 26.4 | 0.22 |
| money_level+pin_value | early | 1-3k bets | 10-6 | 62.5 | 12.6 | 18.0 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 27-16 | 62.8 | 11.7 | 15.9 | 0.13 |
| money_moving+pin_value | early | 1-3k bets | 8-5 | 61.5 | 11.8 | 15.2 | 0.0 |
| money_moving+sharp_gap | early | 1-3k bets | 19-11 | 63.3 | 16.1 | 30.2 | 0.2 |
| pin_value+sharp_gap | early | 1-3k bets | 10-6 | 62.5 | 12.5 | 17.7 | -0.12 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 10-6 | 62.5 | 13.5 | 6.5 | 0.52 |
| consensus_gap+pin_value | early | 1-3k bets | 9-5 | 64.3 | 17.0 | 19.5 | 0.21 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.0 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 10-8 | 55.6 | 7.5 | 4.3 | -0.28 |
| follow_move+rlm_quiet | early | 1-3k bets | 5-11 | 31.2 | -10.0 | -14.9 | 0.06 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -18.9 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 11-7 | 61.1 | 4.3 | -2.3 | 0.23 |
| consensus_gap+sharp_gap | early | 1-3k bets | 7-9 | 43.8 | 4.1 | 10.3 | -0.09 |
| follow_move+money_level | early | 1-3k bets | 30-12 | 71.4 | 16.5 | 17.9 | 0.23 |
| follow_move+sharp_gap | early | 1-3k bets | 22-13 | 62.9 | 15.2 | 26.7 | 0.06 |
| follow_move+rlm_ratio | early | 1-3k bets | 9-5 | 64.3 | 21.9 | 53.4 | -0.09 |
| money_level+rlm_ratio | early | 1-3k bets | 6-1 | 85.7 | 38.1 | 66.9 | -0.31 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 9-5 | 64.3 | 21.9 | 53.4 | -0.09 |
| follow_move+money_moving | early | 1-3k bets | 19-6 | 76.0 | 24.6 | 29.9 | 0.19 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.8 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 10-6 | 62.5 | 17.2 | 38.1 | -0.13 |
| follow_move+money_delta | early | 1-3k bets | 2-1 | 66.7 | 17.3 | 23.4 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-3 | 40.0 | -0.6 | -21.7 | -0.24 |
| money_moving+rlm_ratio | early | 1-3k bets | 4-3 | 57.1 | 16.5 | 14.3 | -0.49 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 3-4 | 42.9 | 5.7 | 39.8 | 0.13 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 3-5 | 37.5 | -1.3 | 22.4 | 0.11 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.6 | 31.0 | -0.3 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.0 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.7 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-4 | 20.0 | -30.0 | -63.1 | 0.46 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-4 | 0.0 | -38.8 | -100.0 | -0.08 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.0 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.2 | -38.4 | 0.9 |
| money_moving+pin_move | early | 1-3k bets | 1-3 | 25.0 | -31.1 | -53.8 | 0.68 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.5 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.6 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.7 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -25.0 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.8 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.7 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.1 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 24.8 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.1 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 39.8 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.8 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -27.5 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 92-79 | 53.8 | -0.8 | -1.3 | 1.03 |
| consensus_gap+money_level | early | <1k bets | 74-53 | 58.3 | -6.3 | -13.3 | 0.06 |
| consensus_gap+sharp_gap | early | <1k bets | 52-64 | 44.8 | -6.8 | -11.8 | 0.46 |
| follow_move+money_level | early | <1k bets | 144-67 | 68.2 | 8.2 | 1.8 | 0.17 |
| follow_move+sharp_gap | early | <1k bets | 121-77 | 61.1 | 12.0 | 19.4 | 0.45 |
| money_level+sharp_gap | early | <1k bets | 168-109 | 60.6 | 4.5 | -0.8 | 0.09 |
| follow_move+money_moving | early | <1k bets | 85-61 | 58.2 | 7.8 | 18.4 | 0.5 |
| money_level+money_moving | early | <1k bets | 102-68 | 60.0 | 3.2 | -0.4 | 0.09 |
| money_moving+sharp_gap | early | <1k bets | 106-89 | 54.4 | 6.6 | 15.8 | 0.35 |
| consensus_gap+money_moving | early | <1k bets | 28-30 | 48.3 | -3.2 | -6.5 | 0.65 |
| follow_move+money_delta | early | <1k bets | 8-7 | 53.3 | 13.6 | 37.9 | 1.15 |
| money_delta+money_level | early | <1k bets | 5-5 | 50.0 | 9.0 | 45.7 | 1.46 |
| money_delta+money_moving | early | <1k bets | 14-13 | 51.9 | 13.4 | 34.7 | 0.99 |
| money_delta+sharp_gap | early | <1k bets | 11-11 | 50.0 | 13.3 | 39.0 | 1.21 |
| follow_move+pin_value | early | <1k bets | 22-19 | 53.7 | 3.8 | 1.2 | -0.32 |
| follow_move+rlm_quiet | early | <1k bets | 73-92 | 44.2 | 7.6 | 15.9 | 0.33 |
| money_moving+rlm_quiet | early | <1k bets | 26-29 | 47.3 | 9.1 | 44.9 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 35-35 | 50.0 | 13.5 | 43.4 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 44-43 | 50.6 | 13.5 | 37.7 | 0.42 |
| rlm_quiet+rlm_ratio | early | <1k bets | 30-27 | 52.6 | 17.2 | 59.0 | -0.05 |
| rlm_ratio+sharp_gap | early | <1k bets | 44-43 | 50.6 | 13.5 | 37.7 | 0.42 |
| pin_move+pin_value | early | <1k bets | 8-17 | 32.0 | -18.5 | -38.9 | 0.17 |
| follow_move+pin_move | early | <1k bets | 14-17 | 45.2 | -3.9 | -10.2 | 0.24 |
| consensus_gap+pin_value | early | <1k bets | 29-40 | 42.0 | -5.6 | -21.3 | 0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-4 | 20.0 | -25.9 | -61.8 | -0.76 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.2 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 5-7 | 41.7 | -8.2 | -25.5 | -0.13 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 11.2 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.7 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.5 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.5 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.5 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.7 | -72.5 | -0.29 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.2 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-10 | 37.5 | -12.3 | -28.4 | 0.37 |
| money_level+pin_value | early | <1k bets | 9-10 | 47.4 | -3.6 | -9.8 | 0.77 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 6-5 | 54.5 | 2.1 | 4.5 | 1.15 |
| money_level+rlm_ratio | early | <1k bets | 12-16 | 42.9 | 3.1 | -9.8 | 1.46 |
| money_moving+rlm_ratio | early | <1k bets | 22-18 | 55.0 | 17.9 | 76.5 | 1.1 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.3 | -65.2 | 0.37 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.2 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.5 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.8 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 4-4 | 50.0 | 16.6 | 53.2 | 0.42 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.5 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.8 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 11-5 | 68.8 | 5.2 | 13.5 | 0.18 |
| consensus_gap+money_moving | early | pin $1-2k | 4-3 | 57.1 | -1.9 | 3.9 | 0.21 |
| consensus_gap+pin_value | early | pin $1-2k | 11-13 | 45.8 | 1.6 | -15.5 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 5-11 | 31.2 | -3.3 | -8.7 | -0.41 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-6 | 25.0 | -17.3 | -2.8 | -1.3 |
| follow_move+sharp_gap | early | pin $1-2k | 11-10 | 52.4 | -3.0 | -0.9 | -0.63 |
| money_level+money_moving | early | pin $1-2k | 13-10 | 56.5 | -4.0 | -11.8 | 0.2 |
| money_level+pin_value | early | pin $1-2k | 3-6 | 33.3 | -18.5 | -37.9 | 0.63 |
| money_moving+pin_value | early | pin $1-2k | 2-5 | 28.6 | -24.9 | -47.4 | 0.81 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -12.4 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -18.7 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -17.3 | -2.8 | -1.3 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -39.8 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -35.7 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -35.7 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 21-14 | 60.0 | -0.9 | -5.5 | -0.13 |
| money_moving+sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -15.5 | -36.0 | 0.27 |
| pin_value+sharp_gap | early | pin $1-2k | 2-7 | 22.2 | -28.0 | -58.3 | -0.01 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -4.0 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.5 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.2 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.0 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 15-8 | 65.2 | 1.9 | -2.0 | -0.15 |
| money_level+rlm_ratio | early | pin $1-2k | 1-2 | 33.3 | -25.5 | -34.0 | 0.5 |
| follow_move+money_moving | early | pin $1-2k | 5-4 | 55.6 | -4.0 | -20.1 | -0.1 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 7-5 | 58.3 | 2.9 | -3.4 | -0.71 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.5 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.5 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.5 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.5 | -100.0 | -0.13 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 3-3 | 50.0 | 0.7 | -10.9 | 0.1 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.1 | -59.1 | 0.33 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.5 | -100.0 | 1.6 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.3 | -33.3 | 0.09 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -14.1 | -24.2 | 0.34 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.5 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -38.8 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.5 | -73.6 | 0.31 |
| money_moving+pin_move | early | pin $1-2k | 2-2 | 50.0 | -5.1 | -6.9 | 0.68 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.0 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.2 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 5.1 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -27.5 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.5 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.2 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.8 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 10-13 | 43.5 | -2.7 | -14.0 | 0.14 |
| money_level+money_moving | early | pin limit <$1k | 28-14 | 66.7 | 16.2 | 22.1 | 0.36 |
| money_level+sharp_gap | early | pin limit <$1k | 34-27 | 55.7 | 7.4 | 4.4 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 27-12 | 69.2 | 22.7 | 45.6 | 0.32 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 18-11 | 62.1 | 12.1 | 17.7 | 0.31 |
| money_moving+pin_value | early | pin limit <$1k | 13-5 | 72.2 | 22.3 | 37.0 | 0.39 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-10 | 60.0 | 10.2 | 13.6 | 0.12 |
| consensus_gap+follow_move | early | pin limit <$1k | 11-10 | 52.4 | -0.2 | -6.8 | 0.32 |
| consensus_gap+money_level | early | pin limit <$1k | 12-10 | 54.5 | -0.2 | -8.5 | 0.24 |
| consensus_gap+pin_value | early | pin limit <$1k | 27-32 | 45.8 | -3.2 | -13.9 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 9-7 | 56.2 | 11.0 | 32.2 | 0.55 |
| follow_move+money_level | early | pin limit <$1k | 28-19 | 59.6 | 9.3 | 10.8 | 0.05 |
| follow_move+pin_value | early | pin limit <$1k | 25-18 | 58.1 | 8.4 | 10.1 | -0.35 |
| follow_move+sharp_gap | early | pin limit <$1k | 25-18 | 58.1 | 12.0 | 12.1 | 0.14 |
| follow_move+rlm_ratio | early | pin limit <$1k | 14-6 | 70.0 | 29.0 | 40.1 | 0.23 |
| money_level+rlm_ratio | early | pin limit <$1k | 11-3 | 78.6 | 38.2 | 53.8 | 0.41 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 14-6 | 70.0 | 29.0 | 40.1 | 0.23 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 15-4 | 78.9 | 28.0 | 62.0 | 0.51 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.0 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 5-1 | 83.3 | 33.0 | 58.0 | 0.17 |
| follow_move+money_moving | early | pin limit <$1k | 24-11 | 68.6 | 19.9 | 29.2 | 0.35 |
| money_delta+money_moving | early | pin limit <$1k | 6-1 | 85.7 | 35.4 | 62.7 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 24.7 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 6-4 | 60.0 | 9.8 | 13.8 | 0.2 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-4 | 33.3 | -16.7 | -37.6 | -0.33 |
| money_moving+rlm_ratio | early | pin limit <$1k | 6-4 | 60.0 | 19.0 | 20.0 | -0.28 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 42.2 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-3 | 50.0 | 7.5 | 8.3 | -0.18 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -0.8 | -6.6 | 0.1 |
| pin_move+pin_value | early | pin limit <$1k | 7-14 | 33.3 | -17.5 | -36.0 | 0.2 |
| follow_move+pin_move | early | pin limit <$1k | 12-12 | 50.0 | 0.2 | -6.9 | 0.31 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.4 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 4-7 | 36.4 | -13.6 | -36.4 | -0.05 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-6 | 25.0 | -19.4 | -60.9 | 0.42 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.8 | -35.8 | 0.53 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.5 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.8 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.5 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 5.8 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.5 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 94.6 | -0.4 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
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
| rlm_quiet | close | 1-3k bets | 253-375 | 40.3 | -0.7 | -8.2 |  |
| rlm_quiet | close | 3k+ bets | 116-162 | 41.7 | 0.6 | -7.3 |  |
| rlm_quiet | close | <1k bets | 65-83 | 43.9 | 2.7 | 1.0 |  |
| rlm_quiet | close | pin $1-2k | 148-187 | 44.2 | 0.5 | -3.9 |  |
| rlm_quiet | close | pin $2k+ | 122-169 | 41.9 | 5.3 | 4.5 |  |
| rlm_quiet | close | pin limit <$1k | 72-58 | 55.4 | 6.0 | 12.2 |  |
| pin_move | close | 1-3k bets | 532-483 | 52.4 | 3.6 | 2.7 |  |
| pin_move | close | 3k+ bets | 230-269 | 46.1 | -4.0 | -9.6 |  |
| pin_move | close | <1k bets | 99-90 | 52.4 | 2.5 | 8.7 |  |
| pin_move | close | pin $1-2k | 397-388 | 50.6 | 0.9 | -1.0 |  |
| pin_move | close | pin $2k+ | 331-336 | 49.6 | 1.0 | -1.0 |  |
| pin_move | close | pin limit <$1k | 133-121 | 52.4 | 2.5 | 2.8 |  |
| money_delta | close | 1-3k bets | 274-339 | 44.7 | 1.1 | -7.0 |  |
| money_delta | close | 3k+ bets | 136-163 | 45.5 | 2.2 | -1.7 |  |
| money_delta | close | <1k bets | 52-72 | 41.9 | -0.8 | 8.9 |  |
| money_delta | close | pin $1-2k | 167-192 | 46.5 | 1.4 | -1.4 |  |
| money_delta | close | pin $2k+ | 129-179 | 41.9 | 2.2 | -2.5 |  |
| money_delta | close | pin limit <$1k | 69-51 | 57.5 | 7.9 | 10.3 |  |
| pin_rlm | close | 1-3k bets | 136-171 | 44.3 | 3.6 | -2.2 |  |
| pin_rlm | close | 3k+ bets | 58-84 | 40.8 | 0.6 | -6.5 |  |
| pin_rlm | close | <1k bets | 25-29 | 46.3 | 5.0 | 27.4 |  |
| pin_rlm | close | pin $1-2k | 99-124 | 44.4 | 1.3 | -1.2 |  |
| pin_rlm | close | pin $2k+ | 74-125 | 37.2 | 2.8 | -6.6 |  |
| pin_rlm | close | pin limit <$1k | 46-35 | 56.8 | 7.6 | 18.1 |  |
| follow_move | close | 1-3k bets | 805-778 | 50.9 | 1.6 | -3.2 |  |
| follow_move | close | 3k+ bets | 340-361 | 48.5 | -1.7 | -8.0 |  |
| follow_move | close | <1k bets | 197-170 | 53.7 | 3.5 | 1.0 |  |
| follow_move | close | pin $1-2k | 449-432 | 51.0 | 1.4 | -2.3 |  |
| follow_move | close | pin $2k+ | 406-367 | 52.5 | 2.6 | 1.5 |  |
| follow_move | close | pin limit <$1k | 165-139 | 54.3 | 4.2 | 5.6 |  |
| rlm_ratio | close | 1-3k bets | 196-243 | 44.6 | 3.2 | -1.0 |  |
| rlm_ratio | close | 3k+ bets | 72-115 | 38.5 | -2.7 | -15.8 |  |
| rlm_ratio | close | <1k bets | 44-46 | 48.9 | 7.3 | 19.2 |  |
| rlm_ratio | close | pin $1-2k | 122-133 | 47.8 | 4.3 | 4.4 |  |
| rlm_ratio | close | pin $2k+ | 71-109 | 39.4 | 4.2 | -2.1 |  |
| rlm_ratio | close | pin limit <$1k | 61-44 | 58.1 | 8.8 | 18.4 |  |
| money_level | close | 1-3k bets | 1076-766 | 58.4 | 2.6 | -2.0 |  |
| money_level | close | 3k+ bets | 443-389 | 53.2 | -2.2 | -7.6 |  |
| money_level | close | <1k bets | 241-170 | 58.6 | 1.9 | -5.6 |  |
| money_level | close | pin $1-2k | 530-475 | 52.7 | -1.1 | -7.3 |  |
| money_level | close | pin $2k+ | 511-390 | 56.7 | -1.4 | -5.4 |  |
| money_level | close | pin limit <$1k | 172-178 | 49.1 | -1.4 | -7.2 |  |
| sharp_gap | close | 1-3k bets | 857-891 | 49.0 | 0.8 | -5.7 |  |
| sharp_gap | close | 3k+ bets | 350-453 | 43.6 | -3.8 | -12.9 |  |
| sharp_gap | close | <1k bets | 197-188 | 51.2 | 2.4 | 0.5 |  |
| sharp_gap | close | pin $1-2k | 443-511 | 46.4 | -1.4 | -7.0 |  |
| sharp_gap | close | pin $2k+ | 383-483 | 44.2 | -1.8 | -8.7 |  |
| sharp_gap | close | pin limit <$1k | 179-154 | 53.8 | 3.9 | 4.7 |  |
| money_moving | close | 1-3k bets | 864-889 | 49.3 | 1.0 | -5.4 |  |
| money_moving | close | 3k+ bets | 354-452 | 43.9 | -4.1 | -13.7 |  |
| money_moving | close | <1k bets | 193-187 | 50.8 | 2.2 | 1.0 |  |
| money_moving | close | pin $1-2k | 448-509 | 46.8 | -1.3 | -6.6 |  |
| money_moving | close | pin $2k+ | 393-475 | 45.3 | -0.9 | -7.2 |  |
| money_moving | close | pin limit <$1k | 178-159 | 52.8 | 3.0 | 3.2 |  |
| pin_value | close | 1-3k bets | 390-323 | 54.7 | 5.6 | 6.5 |  |
| pin_value | close | 3k+ bets | 134-167 | 44.5 | -5.1 | -15.0 |  |
| pin_value | close | <1k bets | 73-68 | 51.8 | 2.7 | 6.1 |  |
| pin_value | close | pin $1-2k | 287-266 | 51.9 | 2.7 | 0.3 |  |
| pin_value | close | pin $2k+ | 171-185 | 48.0 | -0.5 | -2.5 |  |
| pin_value | close | pin limit <$1k | 141-108 | 56.6 | 6.5 | 7.4 |  |
| consensus_gap | close | 1-3k bets | 296-234 | 55.8 | 2.6 | -4.6 |  |
| consensus_gap | close | 3k+ bets | 148-114 | 56.5 | 0.6 | -0.8 |  |
| consensus_gap | close | <1k bets | 71-64 | 52.6 | -1.1 | -3.0 |  |
| consensus_gap | close | pin $1-2k | 149-118 | 55.8 | 2.6 | 6.9 |  |
| consensus_gap | close | pin $2k+ | 178-123 | 59.1 | 1.1 | 2.5 |  |
| consensus_gap | close | pin limit <$1k | 41-34 | 54.7 | 5.2 | 3.8 |  |
| follow_move+pin_move | close | 1-3k bets | 393-363 | 52.0 | 3.3 | 2.1 |  |
| money_delta+money_moving | close | 1-3k bets | 207-279 | 42.6 | 0.4 | -9.1 |  |
| money_delta+sharp_gap | close | 1-3k bets | 207-277 | 42.8 | 0.6 | -8.7 |  |
| money_moving+sharp_gap | close | 1-3k bets | 839-870 | 49.1 | 0.9 | -5.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 208-101 | 67.3 | 6.0 | 3.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 253-375 | 40.3 | -0.7 | -8.2 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 136-159 | 46.1 | 3.7 | 2.3 |  |
| consensus_gap+follow_move | close | 1-3k bets | 85-72 | 54.1 | 2.9 | -4.7 |  |
| follow_move+money_level | close | 1-3k bets | 437-299 | 59.4 | 3.6 | 0.5 |  |
| money_level+money_moving | close | 1-3k bets | 566-443 | 56.1 | 2.8 | -1.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 561-444 | 55.8 | 2.7 | -1.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 121-108 | 52.8 | 2.1 | -5.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 73-52 | 58.4 | 7.8 | 13.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 98-82 | 54.4 | 6.7 | 7.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 123-109 | 53.0 | 2.4 | -4.7 |  |
| follow_move+money_moving | close | 1-3k bets | 424-428 | 49.8 | 2.2 | -1.3 |  |
| follow_move+pin_value | close | 1-3k bets | 148-98 | 60.2 | 10.3 | 17.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 426-434 | 49.5 | 2.0 | -1.9 |  |
| money_level+pin_move | close | 1-3k bets | 269-208 | 56.4 | 3.4 | 2.2 |  |
| money_level+pin_value | close | 1-3k bets | 201-151 | 57.1 | 6.9 | 6.7 |  |
| money_moving+pin_move | close | 1-3k bets | 293-273 | 51.8 | 4.7 | 4.0 |  |
| money_moving+pin_value | close | 1-3k bets | 176-151 | 53.8 | 5.5 | 6.0 |  |
| pin_move+pin_value | close | 1-3k bets | 180-139 | 56.4 | 6.5 | 6.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 289-279 | 50.9 | 3.9 | 2.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 179-157 | 53.3 | 4.8 | 4.8 |  |
| follow_move+money_delta | close | 1-3k bets | 151-178 | 45.9 | 2.5 | -5.7 |  |
| money_delta+pin_move | close | 1-3k bets | 107-107 | 50.0 | 6.1 | -0.6 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 82-126 | 39.4 | -1.0 | -15.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 196-243 | 44.6 | 3.2 | -1.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 143-202 | 41.4 | 1.4 | -3.7 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 194-237 | 45.0 | 3.5 | -0.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 116-178 | 39.5 | 0.4 | -5.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 142-206 | 40.8 | 0.7 | -5.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 196-243 | 44.6 | 3.2 | -1.0 |  |
| money_delta+money_level | close | 1-3k bets | 73-63 | 53.7 | 6.0 | 4.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 16-35 | 31.4 | -5.8 | -36.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 18-20 | 47.4 | 9.4 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 98-137 | 41.7 | 0.7 | -11.4 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 15-19 | 44.1 | 5.1 | -6.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 37-25 | 59.7 | 13.2 | 15.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 136-166 | 45.0 | 4.2 | -0.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 136-171 | 44.3 | 3.6 | -2.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 63-50 | 55.8 | 9.0 | 8.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 24-29 | 45.3 | 5.6 | -2.3 |  |
| follow_move+pin_rlm | close | 1-3k bets | 114-125 | 47.7 | 6.5 | 7.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 68-95 | 41.7 | 1.7 | -15.1 |  |
| pin_move+pin_rlm | close | 1-3k bets | 133-138 | 49.1 | 6.9 | 7.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 121-118 | 50.6 | 7.8 | 11.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 71-97 | 42.3 | 3.1 | 2.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 114-125 | 47.7 | 6.5 | 7.3 |  |
| money_delta+pin_value | close | 1-3k bets | 62-44 | 58.5 | 12.0 | 21.4 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-36 | 52.0 | 3.9 | 12.7 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 36-23 | 61.0 | 12.8 | 16.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 34-34 | 50.0 | 4.5 | -3.3 |  |
| money_level+money_moving | close | 3k+ bets | 211-235 | 47.3 | -5.6 | -13.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 203-232 | 46.7 | -5.6 | -14.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 337-436 | 43.6 | -4.0 | -13.4 |  |
| follow_move+money_delta | close | 3k+ bets | 54-86 | 38.6 | -3.9 | -15.3 |  |
| follow_move+money_level | close | 3k+ bets | 176-162 | 52.1 | -4.5 | -11.9 |  |
| follow_move+money_moving | close | 3k+ bets | 166-223 | 42.7 | -5.6 | -17.1 |  |
| follow_move+pin_move | close | 3k+ bets | 182-190 | 48.9 | -1.2 | -4.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 50-60 | 45.5 | 4.5 | 1.6 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 72-115 | 38.5 | -2.7 | -15.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 162-224 | 42.0 | -5.6 | -16.7 |  |
| money_delta+money_level | close | 3k+ bets | 28-46 | 37.8 | -7.7 | -24.6 |  |
| money_delta+money_moving | close | 3k+ bets | 101-134 | 43.0 | 0.7 | -4.3 |  |
| money_delta+pin_move | close | 3k+ bets | 40-55 | 42.1 | -2.7 | -4.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 32-40 | 44.4 | 4.7 | 9.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 35-55 | 38.9 | -1.3 | -9.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 99-130 | 43.2 | 1.2 | -3.5 |  |
| money_level+pin_move | close | 3k+ bets | 110-119 | 48.0 | -6.8 | -15.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -3.9 | -22.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-27 | 32.5 | -13.5 | -37.4 |  |
| money_moving+pin_move | close | 3k+ bets | 112-158 | 41.5 | -7.0 | -16.4 |  |
| money_moving+pin_rlm | close | 3k+ bets | 55-78 | 41.4 | 1.3 | -4.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 68-111 | 38.0 | -3.3 | -17.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 54-68 | 44.3 | 2.1 | 0.1 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 47-58 | 44.8 | 2.4 | -1.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 109-162 | 40.2 | -7.9 | -17.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 50-60 | 45.5 | 4.5 | 1.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 58-84 | 40.8 | 0.6 | -6.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 72-115 | 38.5 | -2.7 | -15.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 100-67 | 59.9 | -1.7 | -4.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 65-64 | 50.4 | -2.5 | -4.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 64-64 | 50.0 | -1.7 | -3.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 116-162 | 41.7 | 0.6 | -7.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 65-81 | 44.5 | 2.6 | 1.1 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 37-52 | 41.6 | 2.1 | -3.2 |  |
| money_level+pin_value | close | 3k+ bets | 61-85 | 41.8 | -8.9 | -21.4 |  |
| money_moving+pin_value | close | 3k+ bets | 60-89 | 40.3 | -8.9 | -21.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 62-91 | 40.5 | -8.8 | -21.2 |  |
| consensus_gap+follow_move | close | 3k+ bets | 59-40 | 59.6 | 0.5 | -1.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 42-41 | 50.6 | 1.1 | -0.4 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 63-99 | 38.9 | -2.2 | -14.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 65-100 | 39.4 | -1.5 | -13.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 34-46 | 42.5 | 3.2 | 0.7 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 52-83 | 38.5 | -1.0 | -12.4 |  |
| pin_move+pin_value | close | 3k+ bets | 66-83 | 44.3 | -5.5 | -16.3 |  |
| follow_move+pin_value | close | 3k+ bets | 48-57 | 45.7 | -4.2 | -13.6 |  |
| consensus_gap+money_delta | close | 3k+ bets | 21-13 | 61.8 | 21.8 | 45.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 46-39 | 54.1 | -2.2 | -5.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 12-12 | 50.0 | 6.2 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 28-34 | 45.2 | -2.6 | -8.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 16-21 | 43.2 | -5.4 | -18.1 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-11 | 42.1 | -0.1 | -20.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 9-7 | 56.2 | 14.3 | 10.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-15 | 51.6 | 3.7 | -2.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 13-14 | 48.1 | 0.7 | -8.4 |  |
| consensus_gap+money_level | close | <1k bets | 53-30 | 63.9 | 1.7 | -5.7 |  |
| consensus_gap+money_moving | close | <1k bets | 29-28 | 50.9 | -2.9 | -0.7 |  |
| consensus_gap+pin_value | close | <1k bets | 17-22 | 43.6 | -5.2 | 2.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 28-29 | 49.1 | -3.9 | -2.6 |  |
| follow_move+pin_move | close | <1k bets | 71-65 | 52.2 | 2.4 | 12.3 |  |
| follow_move+rlm_quiet | close | <1k bets | 65-83 | 43.9 | 2.7 | 1.0 |  |
| money_level+money_moving | close | <1k bets | 121-91 | 57.1 | 2.9 | -4.3 |  |
| money_level+pin_value | close | <1k bets | 37-40 | 48.1 | -2.1 | -9.5 |  |
| money_level+sharp_gap | close | <1k bets | 127-93 | 57.7 | 3.2 | -4.6 |  |
| money_moving+pin_value | close | <1k bets | 35-29 | 54.7 | 5.6 | 15.0 |  |
| money_moving+sharp_gap | close | <1k bets | 187-183 | 50.5 | 2.2 | 1.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 27-23 | 54.0 | 10.3 | 45.2 |  |
| pin_value+sharp_gap | close | <1k bets | 34-29 | 54.0 | 4.8 | 13.8 |  |
| follow_move+money_moving | close | <1k bets | 96-75 | 56.1 | 7.7 | 13.5 |  |
| follow_move+sharp_gap | close | <1k bets | 95-75 | 55.9 | 7.4 | 12.7 |  |
| money_level+pin_move | close | <1k bets | 51-44 | 53.7 | -0.0 | -2.7 |  |
| money_moving+rlm_quiet | close | <1k bets | 39-36 | 52.0 | 10.9 | 30.1 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 38-36 | 51.4 | 10.3 | 29.2 |  |
| follow_move+money_delta | close | <1k bets | 27-38 | 41.5 | -2.1 | 2.1 |  |
| follow_move+pin_rlm | close | <1k bets | 20-23 | 46.5 | 4.8 | 37.8 |  |
| follow_move+pin_value | close | <1k bets | 25-13 | 65.8 | 15.9 | 25.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 44-46 | 48.9 | 7.3 | 19.2 |  |
| money_delta+money_moving | close | <1k bets | 38-59 | 39.2 | -1.9 | 11.3 |  |
| money_delta+pin_move | close | <1k bets | 10-21 | 32.3 | -12.0 | 4.0 |  |
| money_delta+pin_rlm | close | <1k bets | 9-20 | 31.0 | -9.7 | 4.7 |  |
| money_delta+pin_value | close | <1k bets | 11-5 | 68.8 | 22.2 | 75.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 19-26 | 42.2 | 1.4 | 14.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 19-28 | 40.4 | -0.9 | 8.7 |  |
| money_delta+sharp_gap | close | <1k bets | 38-59 | 39.2 | -1.9 | 11.3 |  |
| money_moving+pin_move | close | <1k bets | 49-47 | 51.0 | 3.2 | 17.7 |  |
| money_moving+pin_rlm | close | <1k bets | 25-29 | 46.3 | 5.0 | 27.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 44-45 | 49.4 | 7.7 | 20.5 |  |
| pin_move+pin_rlm | close | <1k bets | 24-22 | 52.2 | 8.6 | 43.0 |  |
| pin_move+pin_value | close | <1k bets | 31-28 | 52.5 | 2.1 | -0.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 19-19 | 50.0 | 6.5 | 48.1 |  |
| pin_move+sharp_gap | close | <1k bets | 49-46 | 51.6 | 3.7 | 18.9 |  |
| pin_rlm+pin_value | close | <1k bets | 6-3 | 66.7 | 17.2 | 27.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 17-13 | 56.7 | 17.7 | 78.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 20-23 | 46.5 | 4.8 | 37.8 |  |
| pin_rlm+sharp_gap | close | <1k bets | 25-29 | 46.3 | 5.0 | 27.4 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 21.6 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 21.7 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 10.7 | 31.2 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 44-46 | 48.9 | 7.3 | 19.2 |  |
| consensus_gap+follow_move | close | <1k bets | 23-7 | 76.7 | 15.8 | 20.9 |  |
| consensus_gap+pin_move | close | <1k bets | 10-8 | 55.6 | -2.4 | -3.2 |  |
| follow_move+money_level | close | <1k bets | 102-52 | 66.2 | 8.1 | 6.4 |  |
| money_delta+money_level | close | <1k bets | 6-13 | 31.6 | -13.7 | -36.3 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.3 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.3 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.7 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.2 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 3.3 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.1 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 123-156 | 44.1 | 0.2 | -3.4 |  |
| money_delta+sharp_gap | close | pin $1-2k | 122-154 | 44.2 | 0.5 | -3.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 432-495 | 46.6 | -1.3 | -6.3 |  |
| consensus_gap+follow_move | close | pin $1-2k | 56-32 | 63.6 | 9.4 | 10.4 |  |
| consensus_gap+money_level | close | pin $1-2k | 98-67 | 59.4 | 1.8 | -1.8 |  |
| consensus_gap+money_moving | close | pin $1-2k | 59-56 | 51.3 | 1.3 | 11.3 |  |
| consensus_gap+pin_move | close | pin $1-2k | 54-42 | 56.2 | 3.7 | 6.9 |  |
| consensus_gap+pin_value | close | pin $1-2k | 71-68 | 51.1 | 2.6 | 5.1 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 59-55 | 51.8 | 2.4 | 13.3 |  |
| follow_move+money_level | close | pin $1-2k | 233-183 | 56.0 | 2.1 | -1.4 |  |
| follow_move+money_moving | close | pin $1-2k | 245-247 | 49.8 | 1.9 | -0.4 |  |
| follow_move+pin_move | close | pin $1-2k | 293-296 | 49.7 | 0.3 | -1.9 |  |
| follow_move+pin_value | close | pin $1-2k | 109-91 | 54.5 | 4.6 | 3.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 245-250 | 49.5 | 1.7 | -0.8 |  |
| money_level+money_moving | close | pin $1-2k | 258-270 | 48.9 | -2.6 | -10.1 |  |
| money_level+pin_move | close | pin $1-2k | 198-185 | 51.7 | -0.8 | -5.7 |  |
| money_level+pin_value | close | pin $1-2k | 151-132 | 53.4 | 3.2 | -0.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 253-270 | 48.4 | -2.8 | -10.7 |  |
| money_moving+pin_move | close | pin $1-2k | 206-220 | 48.4 | -0.1 | -1.8 |  |
| money_moving+pin_value | close | pin $1-2k | 125-121 | 50.8 | 2.0 | 1.2 |  |
| pin_move+pin_value | close | pin $1-2k | 130-117 | 52.6 | 2.6 | -0.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 206-226 | 47.7 | -0.4 | -2.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 127-122 | 51.0 | 2.2 | 1.4 |  |
| follow_move+money_delta | close | pin $1-2k | 94-109 | 46.3 | 1.3 | -4.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 148-187 | 44.2 | 0.5 | -3.9 |  |
| money_delta+pin_move | close | pin $1-2k | 78-79 | 49.7 | 4.0 | 3.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 52-75 | 40.9 | -1.7 | -11.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 98-118 | 45.4 | 0.6 | 1.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 87-99 | 46.8 | 2.9 | 5.6 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 122-133 | 47.8 | 4.3 | 4.4 |  |
| pin_move+pin_rlm | close | pin $1-2k | 98-105 | 48.3 | 3.7 | 7.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 90-92 | 49.5 | 4.4 | 10.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 57-75 | 43.2 | 0.6 | 4.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 87-99 | 46.8 | 2.9 | 5.6 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 99-124 | 44.4 | 1.3 | -1.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 75-97 | 43.6 | 1.4 | 1.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 93-113 | 45.1 | 2.1 | 1.8 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 122-133 | 47.8 | 4.3 | 4.4 |  |
| money_delta+money_level | close | pin $1-2k | 43-43 | 50.0 | 2.6 | -2.8 |  |
| money_delta+pin_rlm | close | pin $1-2k | 54-67 | 44.6 | 2.0 | -3.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 60-76 | 44.1 | 1.2 | -5.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 22-23 | 48.9 | 3.3 | -4.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 32-28 | 53.3 | 7.1 | 3.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 97-117 | 45.3 | 1.8 | 0.9 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 120-127 | 48.6 | 4.7 | 6.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 94-111 | 45.9 | 2.6 | 3.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-11 | 47.6 | 5.9 | -7.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 27-36 | 42.9 | -5.8 | -17.6 |  |
| money_delta+pin_value | close | pin $1-2k | 46-35 | 56.8 | 9.1 | 19.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-9 | 64.0 | 23.1 | 92.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 22.0 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 25-24 | 51.0 | 3.7 | -0.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 24-20 | 54.5 | 6.0 | 4.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-7 | 53.3 | 12.0 | 10.3 |  |
| follow_move+pin_move | close | pin $2k+ | 260-240 | 52.0 | 3.2 | 3.6 |  |
| consensus_gap+money_level | close | pin $2k+ | 122-68 | 64.2 | -1.7 | -2.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 122-169 | 41.9 | 5.3 | 4.5 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 91-114 | 44.4 | 6.8 | 7.9 |  |
| money_level+money_moving | close | pin $2k+ | 266-253 | 51.3 | -1.9 | -6.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 260-257 | 50.3 | -2.7 | -7.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 380-471 | 44.7 | -1.3 | -7.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 55-50 | 52.4 | 4.8 | 5.8 |  |
| follow_move+money_level | close | pin $2k+ | 211-142 | 59.8 | -0.1 | -2.8 |  |
| follow_move+money_moving | close | pin $2k+ | 178-208 | 46.1 | 0.3 | -4.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 171-209 | 45.0 | -0.5 | -5.9 |  |
| money_level+pin_move | close | pin $2k+ | 162-123 | 56.8 | 0.3 | -1.9 |  |
| money_moving+pin_move | close | pin $2k+ | 163-189 | 46.3 | 0.7 | -3.5 |  |
| pin_move+sharp_gap | close | pin $2k+ | 159-192 | 45.3 | -0.3 | -4.8 |  |
| money_delta+money_level | close | pin $2k+ | 33-34 | 49.3 | 4.0 | -0.1 |  |
| money_delta+money_moving | close | pin $2k+ | 96-153 | 38.6 | 0.9 | -5.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 96-151 | 38.9 | 1.2 | -4.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 63-72 | 46.7 | -5.5 | -10.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 61-73 | 45.5 | -6.2 | -10.9 |  |
| money_level+pin_value | close | pin $2k+ | 69-80 | 46.3 | -4.3 | -13.7 |  |
| money_moving+pin_value | close | pin $2k+ | 76-97 | 43.9 | -3.5 | -10.4 |  |
| pin_value+sharp_gap | close | pin $2k+ | 76-100 | 43.2 | -4.6 | -12.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-20 | 33.3 | -4.3 | -30.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 21-16 | 56.8 | 12.0 | 9.6 |  |
| money_moving+pin_rlm | close | pin $2k+ | 74-122 | 37.8 | 3.6 | -5.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 74-125 | 37.2 | 2.8 | -6.6 |  |
| follow_move+money_delta | close | pin $2k+ | 57-81 | 41.3 | 2.4 | -4.3 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 71-109 | 39.4 | 4.2 | -2.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 34-61 | 35.8 | 0.8 | -8.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 71-108 | 39.7 | 4.5 | -1.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 71-109 | 39.4 | 4.2 | -2.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 23-25 | 47.9 | 3.6 | -5.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 60-34 | 63.8 | 2.6 | 4.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 56-41 | 57.7 | 2.2 | 4.6 |  |
| follow_move+pin_value | close | pin $2k+ | 49-42 | 53.8 | 4.4 | 11.9 |  |
| pin_move+pin_value | close | pin $2k+ | 76-81 | 48.4 | -1.1 | -9.2 |  |
| follow_move+pin_rlm | close | pin $2k+ | 62-81 | 43.4 | 9.1 | 9.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 62-81 | 43.4 | 9.1 | 9.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-15 | 46.4 | 0.0 | 22.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 58-94 | 38.2 | 4.7 | -0.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 57-94 | 37.7 | 4.0 | -1.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 34-58 | 37.0 | 1.9 | -5.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 44-78 | 36.1 | 4.7 | 0.5 |  |
| money_delta+pin_move | close | pin $2k+ | 52-79 | 39.7 | -0.6 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 35-69 | 33.7 | 0.1 | -11.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 67-88 | 43.2 | 7.4 | 6.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 61-73 | 45.5 | 9.0 | 10.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 42-65 | 39.3 | 7.6 | 9.4 |  |
| consensus_gap+money_delta | close | pin $2k+ | 14-21 | 40.0 | 2.1 | -2.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-11 | 42.1 | 3.1 | -9.7 |  |
| money_delta+pin_value | close | pin $2k+ | 29-39 | 42.6 | -1.9 | -1.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 16.2 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-10 | 50.0 | 5.3 | -5.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-18 | 43.8 | 1.2 | -17.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 20-10 | 66.7 | 17.2 | 26.5 |  |
| consensus_gap+money_level | close | pin limit <$1k | 20-22 | 47.6 | -2.6 | -10.4 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 21-23 | 47.7 | -1.3 | -9.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 32-27 | 54.2 | 4.5 | 2.7 |  |
| follow_move+money_level | close | pin limit <$1k | 83-73 | 53.2 | 2.6 | 0.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 102-85 | 54.5 | 4.7 | 8.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 63-36 | 63.6 | 13.3 | 20.9 |  |
| money_level+money_moving | close | pin limit <$1k | 82-80 | 50.6 | 0.4 | -3.7 |  |
| money_level+pin_value | close | pin limit <$1k | 79-65 | 54.9 | 4.5 | 3.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 70-52 | 57.4 | 7.4 | 9.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 93-85 | 52.2 | 2.4 | 4.0 |  |
| money_level+pin_move | close | pin limit <$1k | 70-66 | 51.5 | 1.2 | -2.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 170-148 | 53.5 | 3.7 | 4.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 71-53 | 57.3 | 7.0 | 8.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 72-58 | 55.4 | 6.0 | 12.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 85-72 | 54.1 | 4.4 | 8.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 10-5 | 66.7 | 18.1 | 27.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 19-16 | 54.3 | 4.8 | 3.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-3 | 66.7 | 19.3 | 28.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.8 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-3 | 70.0 | 22.4 | 34.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 22-25 | 46.8 | -2.3 | -10.7 |  |
| follow_move+money_delta | close | pin limit <$1k | 34-28 | 54.8 | 5.4 | 5.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 35-28 | 55.6 | 6.5 | 18.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 61-44 | 58.1 | 8.8 | 18.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 106-86 | 55.2 | 5.3 | 9.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 55-43 | 56.1 | 6.6 | 7.8 |  |
| money_delta+pin_move | close | pin limit <$1k | 27-25 | 51.9 | 2.5 | -0.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 20-19 | 51.3 | 2.1 | -1.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 24-12 | 66.7 | 17.5 | 28.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 28-24 | 53.8 | 4.6 | 3.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 54-43 | 55.7 | 6.1 | 6.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 45-34 | 57.0 | 7.8 | 18.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 48-30 | 61.5 | 12.4 | 27.6 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 58-42 | 58.0 | 8.7 | 18.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 46-35 | 56.8 | 7.6 | 18.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 39-31 | 55.7 | 6.6 | 17.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 36-30 | 54.5 | 5.5 | 15.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 82-72 | 53.2 | 3.5 | 6.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 23-16 | 59.0 | 10.4 | 32.0 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 35-28 | 55.6 | 6.5 | 18.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 46-35 | 56.8 | 7.6 | 18.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 43-28 | 60.6 | 11.5 | 26.6 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 49-32 | 60.5 | 11.3 | 25.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 61-44 | 58.1 | 8.8 | 18.4 |  |
| money_delta+pin_value | close | pin limit <$1k | 26-9 | 74.3 | 24.4 | 41.5 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-10 | 71.4 | 21.6 | 36.6 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 20-9 | 69.0 | 19.2 | 31.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 72-56 | 56.2 | 6.2 | 6.9 |  |
| money_level+sharp_gap | close | pin limit <$1k | 81-78 | 50.9 | 0.6 | -3.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 17-10 | 63.0 | 13.3 | 20.4 |  |
| money_delta+money_level | close | pin limit <$1k | 7-15 | 31.8 | -18.0 | -38.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 8-9 | 47.1 | -2.7 | -10.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 13-13 | 50.0 | 0.2 | -4.4 |  |
| rlm_quiet | early | 1-3k bets | 2-5 | 28.6 | -17.7 | -44.2 | 0.16 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.1 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 45-63 | 41.7 | 4.3 | 13.4 | 0.39 |
| rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 3.3 | -11.9 | -0.08 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.9 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 1-5 | 16.7 | -33.7 | -69.2 | 0.38 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.0 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 19-27 | 41.3 | -9.1 | -18.8 | 0.12 |
| pin_move | early | pin $1-2k | 8-16 | 33.3 | -19.0 | -32.7 | 0.53 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.1 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 12-20 | 37.5 | -12.0 | -28.0 | 0.15 |
| money_delta | early | 1-3k bets | 0-2 | 0.0 | -38.9 | -100.0 | -1.35 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 7-6 | 53.8 | 17.1 | 58.0 | 2.26 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-4 | 0.0 | -39.1 | -100.0 | -0.08 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.1 | -100.0 | 0.25 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -28.1 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 18-6 | 75.0 | 23.7 | 29.5 | 0.33 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 10.0 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 795-700 | 53.2 | 3.3 | 0.6 | 0.08 |
| follow_move | early | pin $1-2k | 30-28 | 51.7 | 5.8 | 3.2 | -0.52 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 15.1 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 52-38 | 57.8 | 9.3 | 11.3 | -0.07 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.8 | 16.8 | -0.02 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 20-29 | 40.8 | 3.8 | 36.6 | 0.35 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 7-5 | 58.3 | 19.4 | 15.2 | 0.19 |
| money_level | early | 1-3k bets | 20-4 | 83.3 | 28.0 | 42.2 | 0.37 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.8 | -41.4 | -0.75 |
| money_level | early | <1k bets | 156-108 | 59.1 | 0.7 | -5.4 | -0.08 |
| money_level | early | pin $1-2k | 12-10 | 54.5 | -4.3 | -6.3 | -0.03 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 28-17 | 62.2 | 13.3 | 15.5 | 0.24 |
| sharp_gap | early | 1-3k bets | 12-12 | 50.0 | 4.0 | -8.1 | -0.1 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.1 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 124-114 | 52.1 | 2.8 | 5.9 | 0.12 |
| sharp_gap | early | pin $1-2k | 8-14 | 36.4 | -18.7 | -40.2 | 0.0 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.9 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 18-23 | 43.9 | -1.5 | -15.1 | 0.33 |
| money_moving | early | 1-3k bets | 11-7 | 61.1 | 7.2 | 1.0 | 0.07 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.6 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 95-77 | 55.2 | 6.4 | 18.3 | 0.37 |
| money_moving | early | pin $1-2k | 7-7 | 50.0 | -1.4 | -6.2 | 0.33 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.9 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 24-12 | 66.7 | 16.5 | 23.0 | 0.27 |
| pin_value | early | 1-3k bets | 4-3 | 57.1 | 6.7 | 7.7 | -0.43 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 38-47 | 44.7 | -5.3 | -15.6 | 0.11 |
| pin_value | early | pin $1-2k | 10-20 | 33.3 | -16.8 | -37.7 | 0.32 |
| pin_value | early | pin limit <$1k | 33-32 | 50.8 | 0.8 | -3.9 | -0.04 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 7-4 | 63.6 | 13.8 | 6.0 | 0.26 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 397-383 | 50.9 | -1.9 | -8.9 | 0.48 |
| consensus_gap | early | pin $1-2k | 19-13 | 59.4 | 5.1 | 7.2 | 0.16 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 24-19 | 55.8 | 1.9 | -4.3 | 0.25 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-5 | 28.6 | -17.7 | -44.2 | 0.16 |
| money_level+money_moving | early | 1-3k bets | 11-3 | 78.6 | 22.1 | 29.8 | 0.14 |
| money_level+sharp_gap | early | 1-3k bets | 11-3 | 78.6 | 27.4 | 43.9 | 0.25 |
| money_moving+sharp_gap | early | 1-3k bets | 6-4 | 60.0 | 9.8 | 6.3 | 0.08 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 0.9 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 3-1 | 75.0 | 24.8 | 41.7 | -0.25 |
| follow_move+sharp_gap | early | 1-3k bets | 10-4 | 71.4 | 23.7 | 30.2 | 0.21 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.8 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-4 | 20.0 | -30.1 | -63.1 | 0.46 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | -0.2 | -7.1 | 0.25 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -19.5 | -52.3 | 0.53 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 4-2 | 66.7 | 17.1 | 8.0 | -0.6 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 19.2 | 15.5 | -0.78 |
| follow_move+money_level | early | 1-3k bets | 15-1 | 93.8 | 38.7 | 57.9 | 0.54 |
| money_delta+money_moving | early | 1-3k bets | 0-2 | 0.0 | -38.9 | -100.0 | -1.35 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -38.9 | -100.0 | -1.35 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-4 | 0.0 | -39.1 | -100.0 | -0.08 |
| consensus_gap+follow_move | early | 1-3k bets | 5-0 | 100.0 | 46.0 | 71.4 | 0.8 |
| consensus_gap+money_level | early | 1-3k bets | 7-0 | 100.0 | 44.0 | 66.6 | 0.37 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.1 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 3-0 | 100.0 | 50.5 | 86.2 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 7-1 | 87.5 | 32.3 | 39.8 | 0.2 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.0 | -38.4 | 0.9 |
| money_level+pin_value | early | 1-3k bets | 4-1 | 80.0 | 29.4 | 50.8 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 1-3 | 25.0 | -31.0 | -53.8 | 0.68 |
| money_moving+pin_value | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -7.7 | 0.5 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 2-0 | 100.0 | 60.8 | 96.5 | -1.1 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.8 | 16.8 | -0.02 |
| money_level+rlm_ratio | early | 1-3k bets | 2-0 | 100.0 | 60.8 | 96.5 | -1.1 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.7 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 18.8 | 16.8 | -0.02 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.9 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.2 | -36.4 | 0.7 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.1 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.1 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.0 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.2 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.4 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.8 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 12.0 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.1 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.1 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 66-32 | 67.3 | 8.6 | 2.6 | 0.33 |
| follow_move+sharp_gap | early | <1k bets | 56-48 | 53.8 | 5.9 | 17.5 | 0.43 |
| money_level+sharp_gap | early | <1k bets | 87-61 | 58.8 | 3.0 | -3.1 | 0.01 |
| follow_move+money_moving | early | <1k bets | 43-36 | 54.4 | 6.9 | 28.4 | 0.64 |
| money_level+money_moving | early | <1k bets | 51-32 | 61.4 | 6.7 | 7.5 | 0.41 |
| consensus_gap+money_level | early | <1k bets | 46-32 | 59.0 | -5.1 | -14.8 | -0.14 |
| follow_move+rlm_quiet | early | <1k bets | 45-63 | 41.7 | 4.3 | 13.4 | 0.39 |
| follow_move+rlm_ratio | early | <1k bets | 20-29 | 40.8 | 3.8 | 36.6 | 0.35 |
| rlm_quiet+rlm_ratio | early | <1k bets | 15-19 | 44.1 | 9.0 | 65.8 | -0.06 |
| rlm_quiet+sharp_gap | early | <1k bets | 18-24 | 42.9 | 5.9 | 48.3 | 0.22 |
| rlm_ratio+sharp_gap | early | <1k bets | 20-29 | 40.8 | 3.8 | 36.6 | 0.35 |
| consensus_gap+follow_move | early | <1k bets | 66-45 | 59.5 | 3.4 | 9.3 | 1.12 |
| money_moving+rlm_quiet | early | <1k bets | 17-20 | 45.9 | 6.6 | 56.0 | 0.69 |
| money_moving+rlm_ratio | early | <1k bets | 13-12 | 52.0 | 16.9 | 99.5 | 1.58 |
| money_moving+sharp_gap | early | <1k bets | 58-47 | 55.2 | 9.0 | 33.6 | 0.47 |
| consensus_gap+money_moving | early | <1k bets | 18-11 | 62.1 | 7.6 | 31.4 | 1.04 |
| consensus_gap+sharp_gap | early | <1k bets | 30-25 | 54.5 | -2.6 | -2.8 | -0.08 |
| money_level+rlm_ratio | early | <1k bets | 5-10 | 33.3 | -8.1 | -29.5 | 1.27 |
| follow_move+pin_move | early | <1k bets | 9-14 | 39.1 | -9.0 | -17.6 | 0.17 |
| follow_move+money_delta | early | <1k bets | 5-3 | 62.5 | 23.0 | 55.4 | 1.85 |
| money_delta+money_level | early | <1k bets | 2-3 | 40.0 | 3.3 | 62.2 | 1.56 |
| money_delta+money_moving | early | <1k bets | 7-6 | 53.8 | 17.1 | 58.0 | 2.26 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.7 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 5-6 | 45.5 | 11.4 | 51.5 | 2.67 |
| follow_move+pin_value | early | <1k bets | 9-8 | 52.9 | 2.9 | 1.1 | -0.76 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 0.8 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 16-17 | 48.5 | -0.2 | -9.0 | 0.17 |
| money_level+pin_move | early | <1k bets | 3-5 | 37.5 | -9.7 | -27.5 | -0.25 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 7-13 | 35.0 | -15.8 | -33.1 | 0.16 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.7 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.6 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.1 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.7 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.7 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.1 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 0-6 | 0.0 | -39.2 | -100.0 | 0.58 |
| money_delta+rlm_quiet | early | <1k bets | 3-2 | 60.0 | 27.1 | 71.2 | 2.36 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.9 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.1 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.1 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.2 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.1 | -59.1 | 0.33 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 3.3 | -11.9 | -0.08 |
| money_level+money_moving | early | pin $1-2k | 5-5 | 50.0 | -4.1 | -7.0 | 0.36 |
| money_level+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.5 | -53.8 | 0.68 |
| money_level+sharp_gap | early | pin $1-2k | 8-10 | 44.4 | -14.1 | -26.9 | -0.03 |
| money_moving+pin_value | early | pin $1-2k | 1-3 | 25.0 | -31.0 | -53.8 | 0.93 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -14.4 | -26.5 | 0.46 |
| pin_value+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -37.4 | -69.2 | 0.62 |
| consensus_gap+pin_value | early | pin $1-2k | 6-3 | 66.7 | 18.3 | 23.2 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-4 | 50.0 | -10.7 | -18.2 | -0.31 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -30.5 | -63.2 | -0.3 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.9 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.4 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.4 | -33.3 | 0.09 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.7 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 6-1 | 85.7 | 23.5 | 47.1 | -0.5 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-1 | 83.3 | 22.7 | 39.9 | -1.3 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 3-1 | 75.0 | 20.1 | 36.0 | -0.57 |
| follow_move+money_moving | early | pin $1-2k | 1-2 | 33.3 | -16.0 | -38.4 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -14.0 | -24.2 | 0.34 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-1 | 75.0 | 15.1 | 33.7 | 0.23 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.2 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.7 | -73.6 | 0.31 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.2 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 2-2 | 50.0 | -4.9 | -6.9 | 0.68 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.9 | -100.0 | 1.7 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.9 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.0 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 24.0 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.9 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 40.1 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.0 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.1 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 7-9 | 43.8 | -5.0 | -15.9 | 0.25 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.82 |
| consensus_gap+money_level | early | pin limit <$1k | 9-3 | 75.0 | 21.6 | 27.8 | 0.11 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.6 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 13-14 | 48.1 | -0.8 | -9.2 | 0.2 |
| follow_move+money_moving | early | pin limit <$1k | 15-8 | 65.2 | 16.9 | 21.9 | 0.35 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 12-11 | 52.2 | 8.1 | 1.6 | 0.32 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.6 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 14.2 | 21.9 | 0.29 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.5 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-7 | 56.2 | 11.7 | 10.3 | 0.26 |
| pin_move+pin_value | early | pin limit <$1k | 6-10 | 37.5 | -13.8 | -27.9 | 0.2 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-1 | 83.3 | 29.6 | 40.4 | -0.22 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 8-1 | 88.9 | 34.1 | 50.5 | 0.48 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.3 | 94.6 | -0.4 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 3-3 | 50.0 | 4.4 | -2.7 | -0.03 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 17-8 | 68.0 | 20.7 | 26.9 | 0.12 |
| follow_move+rlm_ratio | early | pin limit <$1k | 7-5 | 58.3 | 19.4 | 15.2 | 0.19 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 15-7 | 68.2 | 19.1 | 23.9 | 0.26 |
| money_level+rlm_ratio | early | pin limit <$1k | 5-3 | 62.5 | 26.2 | 24.6 | 0.4 |
| money_level+sharp_gap | early | pin limit <$1k | 14-11 | 56.0 | 10.7 | 8.4 | 0.49 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.8 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-3 | 50.0 | 14.7 | 3.2 | -0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-4 | 42.9 | -6.7 | -19.3 | 0.43 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 7-5 | 58.3 | 19.4 | 15.2 | 0.19 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.4 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.1 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.1 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.1 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.1 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -28.1 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -28.1 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.7 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
