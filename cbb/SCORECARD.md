# CBB scorecard

Generated 2026-12-19 19:21 UTC. 1766 graded games (29 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1067 on or after it (forward).**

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
sample ran **47.9% favourites** (n=1763) and **50.3% overs** (n=1766) and **72.5% moneyline favourites** (n=1574).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1067 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 44-63 | 41.1 | 38.5 | 2.6 | +12.3 | 11.5 | 0.49 | 42.1 | DROP: below break-even |
| pin_move | both | 22-35 | 38.6 | 51.0 | -12.4 | -13.94 | -24.5 | 0.38 | 43.9 | DROP: below break-even |
| money_delta | both | 8-8 | 50.0 | 37.6 | 12.4 | +6.54 | 40.9 | 1.67 | 68.8 | keep collecting (16/30) |
| pin_rlm | both | 1-8 | 11.1 | 40.0 | -28.9 | -7.0 | -77.8 | 0.08 | 44.4 | keep collecting (9/30) |
| follow_move | both | 916-827 | 52.6 | 49.7 | 2.8 | -16.46 | -0.9 | 0.08 | 38.8 | no edge shown yet |
| rlm_ratio | both | 23-29 | 44.2 | 38.5 | 5.8 | +19.77 | 38.0 | 0.43 | 51.9 | no edge shown yet |
| money_level | both | 162-106 | 60.4 | 57.7 | 2.7 | -2.9 | -1.1 | -0.15 | 37.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 124-120 | 50.8 | 48.7 | 2.1 | +11.39 | 4.7 | 0.15 | 41.8 | no edge shown yet |
| money_moving | both | 108-79 | 57.8 | 49.3 | 8.5 | +37.42 | 20.0 | 0.32 | 44.4 | no edge shown yet |
| pin_value | both | 43-51 | 45.7 | 50.1 | -4.3 | -12.84 | -13.7 | 0.1 | 36.2 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.2 | -49.2 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 459-425 | 51.9 | 52.9 | -1.0 | -64.71 | -7.3 | 0.46 | 45.8 | no edge shown yet |
| follow_move+money_level | both | 73-34 | 68.2 | 57.9 | 10.4 | +7.24 | 6.8 | 0.27 | 43.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 59-50 | 54.1 | 47.7 | 6.4 | +20.57 | 18.9 | 0.48 | 45.0 | no edge shown yet |
| money_level+sharp_gap | both | 90-63 | 58.8 | 54.7 | 4.2 | +0.79 | 0.5 | -0.02 | 38.6 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | both | 51-37 | 58.0 | 48.7 | 9.2 | +25.08 | 28.5 | 0.55 | 45.5 | no edge shown yet |
| money_level+money_moving | both | 64-34 | 65.3 | 54.6 | 10.7 | +13.22 | 13.5 | 0.27 | 44.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 48-27 | 64.0 | 63.5 | 0.5 | -2.5 | -3.3 | -0.13 | 33.3 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 44-63 | 41.1 | 38.5 | 2.6 | +12.3 | 11.5 | 0.49 | 42.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 23-29 | 44.2 | 38.5 | 5.8 | +19.77 | 38.0 | 0.43 | 51.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 15-18 | 45.5 | 36.5 | 9.0 | +22.27 | 67.5 | 0.14 | 45.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-24 | 41.5 | 38.6 | 2.9 | +18.13 | 44.2 | 0.39 | 43.9 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 23-29 | 44.2 | 38.5 | 5.8 | +19.77 | 38.0 | 0.43 | 51.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 74-45 | 62.2 | 56.5 | 5.7 | +14.7 | 12.4 | 1.05 | 55.5 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 16-21 | 43.2 | 39.8 | 3.4 | +17.71 | 47.9 | 0.68 | 43.2 | no edge shown yet |
| money_moving+rlm_ratio | both | 14-13 | 51.9 | 36.0 | 15.8 | +23.91 | 88.5 | 1.37 | 63.0 | keep collecting (27/30) |
| money_moving+sharp_gap | both | 65-50 | 56.5 | 46.7 | 9.8 | +36.77 | 32.0 | 0.46 | 47.8 | no edge shown yet |
| consensus_gap+money_moving | both | 22-11 | 66.7 | 53.8 | 12.9 | +11.57 | 35.1 | 0.72 | 51.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+sharp_gap | both | 30-26 | 53.6 | 54.6 | -1.0 | +0.12 | 0.2 | -0.08 | 33.9 | no edge shown yet |
| money_level+rlm_ratio | both | 8-11 | 42.1 | 41.9 | 0.2 | -2.5 | -13.2 | 0.94 | 63.2 | keep collecting (19/30) |
| follow_move+pin_move | both | 12-16 | 42.9 | 49.1 | -6.2 | -3.33 | -11.9 | 0.32 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 6-4 | 60.0 | 41.2 | 18.8 | +4.43 | 44.3 | 1.48 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 3-3 | 50.0 | 38.4 | 11.6 | +4.11 | 68.5 | 1.3 | 83.3 | keep collecting (6/30) |
| money_delta+money_moving | both | 8-8 | 50.0 | 37.6 | 12.4 | +6.54 | 40.9 | 1.67 | 68.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-4 | 50.0 | 38.5 | 11.5 | +2.56 | 32.0 | 1.85 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 6-8 | 42.9 | 35.5 | 7.3 | +4.67 | 33.3 | 1.91 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 12-9 | 57.1 | 50.2 | 7.0 | +1.85 | 8.8 | -0.57 | 14.3 | keep collecting (21/30) |
| consensus_gap+pin_move | both | 6-3 | 66.7 | 57.1 | 9.5 | +2.09 | 23.3 | -0.02 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 19-17 | 52.8 | 48.8 | 4.0 | -0.4 | -1.1 | 0.15 | 30.6 | no edge shown yet |
| money_level+pin_move | both | 5-8 | 38.5 | 50.1 | -11.6 | -3.35 | -25.8 | 0.05 | 30.8 | keep collecting (13/30) |
| money_level+pin_value | both | 10-8 | 55.6 | 51.5 | 4.0 | +0.92 | 5.1 | 0.37 | 33.3 | keep collecting (18/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.7 | -17.3 | -8.78 | -36.6 | 0.34 | 41.7 | keep collecting (24/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.0 | 11.6 | +2.31 | 21.0 | 0.79 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | both | 4-9 | 30.8 | 51.8 | -21.0 | -5.5 | -42.3 | 0.52 | 38.5 | keep collecting (13/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 38.7 | 11.3 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 4-0 | 100.0 | 39.1 | 60.9 | +12.04 | 301.0 | 0.15 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.2 | 50.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.0 | -60.0 | -0.34 | 40.0 | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 54.9 | -29.9 | -2.0 | -50.0 | 0.8 | 50.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.0 | -60.0 | -0.34 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-8 | 11.1 | 40.0 | -28.9 | -7.0 | -77.8 | 0.08 | 44.4 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 2-11 | 15.4 | 45.1 | -29.7 | -9.15 | -70.4 | 0.45 | 38.5 | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 3-3 | 50.0 | 35.7 | 14.3 | +2.56 | 42.6 | 1.97 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.6 | 34.4 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 6-5 | 54.5 | 52.0 | 2.6 | +0.54 | 4.9 | 0.15 | 45.5 | keep collecting (11/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 38.7 | -22.0 | -4.0 | -66.7 | 0.13 | 33.3 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 34.6 | -1.3 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 2-3 | 40.0 | 50.5 | -10.5 | -1.21 | -24.1 | -0.28 | 40.0 | keep collecting (5/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.1 | -28.1 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.2 | -49.2 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.1 | -28.1 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 37.9 | 12.1 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 49.2 | -15.9 | -1.0 | -33.3 | -0.33 | 33.3 | keep collecting (3/30) |
| money_delta+pin_move | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 23-44 | 34.3 | 32.0 | 2.3 | +11.94 | 17.8 | 0.56 | 40.3 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.82 | 16.4 | 0.2 | 40.0 | keep collecting (5/30) |
| rlm_quiet | total | 18-17 | 51.4 | 49.3 | 2.1 | -0.46 | -1.3 | 0.4 | 45.7 | no edge shown yet |
| pin_move | moneyline | 4-9 | 30.8 | 55.1 | -24.3 | -4.38 | -33.7 | 1.03 | 61.5 | keep collecting (13/30) |
| pin_move | spread | 7-11 | 38.9 | 49.5 | -10.6 | -4.68 | -26.0 | 0.22 | 27.8 | keep collecting (18/30) |
| pin_move | total | 11-15 | 42.3 | 50.1 | -7.8 | -4.87 | -18.7 | 0.15 | 46.2 | keep collecting (26/30) |
| money_delta | moneyline | 3-6 | 33.3 | 28.1 | 5.2 | +3.85 | 42.8 | 1.74 | 88.9 | keep collecting (9/30) |
| money_delta | spread | 3-0 | 100.0 | 50.8 | 49.2 | +2.87 | 95.7 | 0.0 | 0.0 | keep collecting (3/30) |
| money_delta | total | 2-2 | 50.0 | 49.2 | 0.8 | -0.18 | -4.5 | 2.75 | 75.0 | keep collecting (4/30) |
| pin_rlm | moneyline | 0-8 | 0.0 | 39.1 | -39.1 | -8.0 | -100.0 | 0.09 | 50.0 | keep collecting (8/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 340-293 | 53.7 | 49.0 | 4.7 | -14.28 | -2.3 | -0.0 | 40.8 | no edge shown yet |
| follow_move | spread | 257-231 | 52.7 | 50.3 | 2.3 | +9.37 | 1.9 | 0.0 | 31.6 | no edge shown yet |
| follow_move | total | 319-303 | 51.3 | 50.0 | 1.3 | -11.54 | -1.9 | 0.22 | 42.6 | no edge shown yet |
| rlm_ratio | moneyline | 11-20 | 35.5 | 30.9 | 4.6 | +17.72 | 57.2 | 0.14 | 45.2 | DROP: below break-even |
| rlm_ratio | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.0 | -33.3 | 1.67 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 11-7 | 61.1 | 49.4 | 11.7 | +3.05 | 16.9 | 0.72 | 66.7 | keep collecting (18/30) |
| money_level | moneyline | 91-49 | 65.0 | 64.4 | 0.6 | -10.49 | -7.5 | -0.19 | 38.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 10-10 | 50.0 | 49.0 | 1.0 | -0.81 | -4.1 | 0.25 | 30.0 | keep collecting (20/30) |
| money_level | total | 61-47 | 56.5 | 50.6 | 5.8 | +8.41 | 7.8 | -0.17 | 37.0 | no edge shown yet |
| sharp_gap | moneyline | 63-63 | 50.0 | 47.6 | 2.4 | +12.88 | 10.2 | -0.11 | 40.5 | no edge shown yet |
| sharp_gap | spread | 7-13 | 35.0 | 49.3 | -14.3 | -6.65 | -33.2 | 0.65 | 45.0 | keep collecting (20/30) |
| sharp_gap | total | 54-44 | 55.1 | 50.0 | 5.1 | +5.16 | 5.3 | 0.37 | 42.9 | no edge shown yet |
| money_moving | moneyline | 52-40 | 56.5 | 48.6 | 7.9 | +25.13 | 27.3 | 0.3 | 48.9 | no edge shown yet |
| money_moving | spread | 7-8 | 46.7 | 50.2 | -3.5 | -1.59 | -10.6 | 0.6 | 33.3 | keep collecting (15/30) |
| money_moving | total | 49-31 | 61.3 | 49.9 | 11.3 | +13.88 | 17.3 | 0.29 | 41.2 | PROMOTE: beats break-even and its own base rate |
| pin_value | moneyline | 0-3 | 0.0 | 57.3 | -57.3 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 18-26 | 40.9 | 49.3 | -8.4 | -10.38 | -23.6 | 0.2 | 34.1 | DROP: below break-even |
| pin_value | total | 25-22 | 53.2 | 50.3 | 2.9 | +0.54 | 1.2 | -0.17 | 34.0 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.2 | -49.2 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 220-212 | 50.9 | 56.3 | -5.4 | -62.89 | -14.6 | 0.48 | 47.5 | no edge shown yet |
| consensus_gap | spread | 102-80 | 56.0 | 49.1 | 6.9 | +7.77 | 4.3 | 0.3 | 39.6 | no edge shown yet |
| consensus_gap | total | 137-133 | 50.7 | 50.1 | 0.7 | -9.59 | -3.6 | 0.52 | 47.4 | no edge shown yet |
| consensus_gap+money_level | moneyline | 39-19 | 67.2 | 67.4 | -0.1 | -2.46 | -4.2 | -0.17 | 37.9 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 23-44 | 34.3 | 32.0 | 2.3 | +11.94 | 17.8 | 0.56 | 40.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 11-20 | 35.5 | 30.9 | 4.6 | +17.72 | 57.2 | 0.14 | 45.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 26-23 | 53.1 | 45.1 | 8.0 | +17.43 | 35.6 | 0.23 | 38.8 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-14 | 36.4 | 30.1 | 6.3 | +19.86 | 90.3 | 0.07 | 40.9 | keep collecting (22/30) |
| rlm_quiet+sharp_gap | moneyline | 8-15 | 34.8 | 30.0 | 4.8 | +18.86 | 82.0 | 0.3 | 43.5 | keep collecting (23/30) |
| rlm_ratio+sharp_gap | moneyline | 11-20 | 35.5 | 30.9 | 4.6 | +17.72 | 57.2 | 0.14 | 45.2 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 46-26 | 63.9 | 60.9 | 2.9 | +8.57 | 11.9 | 0.98 | 51.4 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 15-7 | 68.2 | 56.0 | 12.2 | +9.27 | 42.1 | 0.66 | 50.0 | keep collecting (22/30) |
| consensus_gap+sharp_gap | moneyline | 22-16 | 57.9 | 56.9 | 1.0 | +3.03 | 8.0 | -0.17 | 36.8 | no edge shown yet |
| money_level+money_moving | moneyline | 33-15 | 68.8 | 59.1 | 9.6 | +3.93 | 8.2 | 0.35 | 47.9 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 48-30 | 61.5 | 59.0 | 2.6 | -4.32 | -5.5 | -0.25 | 35.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 31-28 | 52.5 | 43.7 | 8.9 | +27.78 | 47.1 | 0.48 | 52.5 | no edge shown yet |
| follow_move+money_level | moneyline | 40-14 | 74.1 | 65.4 | 8.7 | -2.89 | -5.3 | 0.18 | 40.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 27-20 | 57.4 | 47.7 | 9.8 | +20.02 | 42.6 | 0.47 | 44.7 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 8-15 | 34.8 | 33.8 | 1.0 | +16.35 | 71.1 | 0.87 | 47.8 | keep collecting (23/30) |
| money_moving+rlm_ratio | moneyline | 9-10 | 47.4 | 30.4 | 17.0 | +22.27 | 117.2 | 1.36 | 63.2 | keep collecting (19/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.9 | -71.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.1 | -39.1 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.3 | -57.3 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 3-6 | 33.3 | 33.0 | 0.4 | -2.14 | -23.8 | 0.31 | 55.6 | keep collecting (9/30) |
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
| follow_move+money_level | spread | 7-4 | 63.6 | 48.9 | 14.7 | +2.43 | 22.1 | 0.45 | 27.3 | keep collecting (11/30) |
| follow_move+money_moving | spread | 4-3 | 57.1 | 50.3 | 6.8 | +0.72 | 10.3 | 1.0 | 28.6 | keep collecting (7/30) |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 5-5 | 50.0 | 49.0 | 1.0 | -0.47 | -4.7 | 0.9 | 40.0 | keep collecting (10/30) |
| money_level+money_moving | spread | 4-5 | 44.4 | 49.2 | -4.8 | -1.33 | -14.8 | 0.67 | 33.3 | keep collecting (9/30) |
| money_level+rlm_ratio | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.0 | -7.8 | -3.65 | -21.5 | 0.53 | 35.3 | keep collecting (17/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| money_moving+sharp_gap | spread | 4-7 | 36.4 | 49.8 | -13.4 | -3.33 | -30.3 | 0.82 | 45.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.29 | -4.9 | -0.5 | 0.0 | keep collecting (6/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 48.8 | -23.8 | -4.32 | -54.0 | 0.5 | 37.5 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 9-7 | 56.2 | 48.2 | 8.0 | +0.58 | 3.7 | 0.19 | 25.0 | keep collecting (16/30) |
| follow_move+pin_move | spread | 4-4 | 50.0 | 49.4 | 0.6 | -0.3 | -3.8 | 0.0 | 12.5 | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.68 | 22.7 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-4 | 42.9 | 49.0 | -6.1 | -1.41 | -20.2 | 1.29 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.8 | 26.2 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 50.8 | -17.5 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.5 | -29.5 | -3.15 | -63.1 | 0.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.82 | 16.4 | 0.2 | 40.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-2 | 33.3 | 47.6 | -14.3 | -1.15 | -38.4 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 47.6 | 52.4 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-2 | 33.3 | 47.6 | -14.3 | -1.15 | -38.4 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.5 | -9.5 | -1.2 | -24.0 | 0.0 | 20.0 | keep collecting (5/30) |
| money_moving+pin_move | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | spread | 3-0 | 100.0 | 50.8 | 49.2 | +2.87 | 95.7 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 3-0 | 100.0 | 50.8 | 49.2 | +2.87 | 95.7 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.6 | 52.4 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.4 | -2.4 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.4 | 47.6 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.4 | -52.4 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 26-16 | 61.9 | 50.5 | 11.4 | +7.7 | 18.3 | 0.33 | 50.0 | no edge shown yet |
| follow_move+sharp_gap | total | 28-22 | 56.0 | 50.0 | 6.0 | +3.61 | 7.2 | 0.64 | 52.0 | no edge shown yet |
| money_level+sharp_gap | total | 35-23 | 60.3 | 50.5 | 9.8 | +8.76 | 15.1 | 0.14 | 43.1 | no edge shown yet |
| follow_move+money_moving | total | 20-14 | 58.8 | 49.9 | 9.0 | +4.35 | 12.8 | 0.56 | 50.0 | no edge shown yet |
| money_level+money_moving | total | 27-14 | 65.9 | 50.5 | 15.3 | +10.62 | 25.9 | 0.07 | 43.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_quiet | total | 18-17 | 51.4 | 49.3 | 2.1 | -0.46 | -1.3 | 0.4 | 45.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 11-7 | 61.1 | 49.4 | 11.7 | +3.05 | 16.9 | 0.72 | 66.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 7-4 | 63.6 | 49.2 | 14.4 | +2.41 | 21.9 | 0.27 | 54.5 | keep collecting (11/30) |
| rlm_quiet+sharp_gap | total | 9-8 | 52.9 | 49.3 | 3.6 | +0.27 | 1.6 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_ratio+sharp_gap | total | 11-7 | 61.1 | 49.4 | 11.7 | +3.05 | 16.9 | 0.72 | 66.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.2 | 9.1 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.2 | 17.5 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 30-15 | 66.7 | 50.0 | 16.7 | +12.32 | 27.4 | 0.36 | 42.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 6-9 | 40.0 | 50.1 | -10.1 | -3.46 | -23.1 | 0.4 | 46.7 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 25-15 | 62.5 | 49.8 | 12.7 | +7.54 | 18.9 | 1.12 | 62.5 | no edge shown yet |
| consensus_gap+money_level | total | 8-6 | 57.1 | 50.7 | 6.5 | +1.12 | 8.0 | 0.0 | 21.4 | keep collecting (14/30) |
| consensus_gap+sharp_gap | total | 7-8 | 46.7 | 50.2 | -3.5 | -1.75 | -11.7 | 0.13 | 33.3 | keep collecting (15/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.2 | -15.9 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.2 | 0.8 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-2 | 50.0 | 49.2 | 0.8 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.2 | -15.9 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 2-2 | 50.0 | 49.2 | 0.8 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 49.7 | 7.5 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 9-6 | 60.0 | 50.3 | 9.7 | +2.15 | 14.3 | -0.6 | 20.0 | keep collecting (15/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.3 | 16.4 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_value | total | 10-9 | 52.6 | 50.4 | 2.3 | +0.02 | 0.1 | -0.11 | 31.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.8 | -22.2 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| money_level+pin_value | total | 8-4 | 66.7 | 50.7 | 16.0 | +3.12 | 26.0 | 0.42 | 33.3 | keep collecting (12/30) |
| pin_move+pin_value | total | 6-9 | 40.0 | 50.3 | -10.3 | -3.46 | -23.1 | 0.13 | 40.0 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.2 | 50.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-4 | 60.0 | 49.7 | 10.3 | +1.46 | 14.6 | 0.9 | 60.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.2 | 50.8 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.7 | 36.1 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 50.6 | -7.7 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 50.8 | -50.8 | -5.0 | -100.0 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.2 | -49.2 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.2 | -49.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 415-595 | 41.1 | 41.0 | 0.1 | -74.97 | -7.4 |  |  | DROP: below break-even |
| pin_move | both | 822-815 | 50.2 | 49.4 | 0.9 | -21.52 | -1.3 |  |  | DROP: below break-even |
| money_delta | both | 447-557 | 44.5 | 43.3 | 1.2 | -36.98 | -3.7 |  |  | DROP: below break-even |
| pin_rlm | both | 207-274 | 43.0 | 40.5 | 2.5 | -13.82 | -2.9 |  |  | DROP: below break-even |
| follow_move | both | 1282-1267 | 50.3 | 49.6 | 0.7 | -119.27 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 300-390 | 43.5 | 41.3 | 2.2 | -25.36 | -3.7 |  |  | DROP: below break-even |
| money_level | both | 1686-1282 | 56.8 | 55.9 | 0.9 | -129.0 | -4.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1342-1482 | 47.5 | 48.0 | -0.5 | -214.18 | -7.6 |  |  | DROP: below break-even |
| money_moving | both | 1355-1475 | 47.9 | 48.3 | -0.4 | -207.02 | -7.3 |  |  | DROP: below break-even |
| pin_value | both | 571-534 | 51.7 | 49.2 | 2.4 | +11.84 | 1.1 |  |  | no edge shown yet |
| consensus_gap | both | 492-392 | 55.7 | 54.0 | 1.7 | -26.18 | -3.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 615-597 | 50.7 | 49.3 | 1.4 | +0.78 | 0.1 |  |  | no edge shown yet |
| money_delta+money_moving | both | 335-458 | 42.2 | 42.0 | 0.3 | -42.8 | -5.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 332-452 | 42.3 | 41.9 | 0.4 | -39.48 | -5.0 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1309-1441 | 47.6 | 48.1 | -0.5 | -201.29 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 343-186 | 64.8 | 61.6 | 3.3 | +1.07 | 0.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 415-595 | 41.1 | 41.0 | 0.1 | -74.97 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 216-249 | 46.5 | 42.4 | 4.1 | +23.34 | 5.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 160-116 | 58.0 | 55.1 | 2.8 | -5.14 | -1.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 682-504 | 57.5 | 56.4 | 1.1 | -39.59 | -3.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 864-750 | 53.5 | 53.3 | 0.2 | -93.29 | -5.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 852-750 | 53.2 | 53.1 | 0.0 | -98.59 | -6.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 205-190 | 51.9 | 51.8 | 0.1 | -14.97 | -3.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 123-96 | 56.2 | 53.3 | 2.9 | +10.36 | 4.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 149-136 | 52.3 | 48.4 | 3.9 | +15.85 | 5.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 206-193 | 51.6 | 51.3 | 0.4 | -14.78 | -3.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 656-707 | 48.1 | 47.9 | 0.2 | -72.63 | -5.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 209-164 | 56.0 | 49.9 | 6.2 | +32.04 | 8.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 651-713 | 47.7 | 47.7 | 0.0 | -78.22 | -5.7 |  |  | DROP: below break-even |
| money_level+pin_move | both | 410-364 | 53.0 | 53.7 | -0.8 | -36.52 | -4.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 284-264 | 51.8 | 50.5 | 1.3 | -16.33 | -3.0 |  |  | no edge shown yet |
| money_moving+pin_move | both | 428-465 | 47.9 | 47.6 | 0.3 | -25.67 | -2.9 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 254-261 | 49.3 | 48.7 | 0.6 | -10.41 | -2.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 261-244 | 51.7 | 49.9 | 1.7 | -11.41 | -2.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 421-475 | 47.0 | 47.4 | -0.4 | -38.83 | -4.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 258-269 | 49.0 | 48.8 | 0.2 | -14.97 | -2.8 |  |  | DROP: below break-even |
| follow_move+money_delta | both | 223-297 | 42.9 | 43.0 | -0.2 | -45.27 | -8.7 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 147-178 | 45.2 | 44.1 | 1.2 | -10.92 | -3.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 130-201 | 39.3 | 40.0 | -0.8 | -35.89 | -10.8 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 300-390 | 43.5 | 41.3 | 2.2 | -25.36 | -3.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 231-324 | 41.6 | 40.3 | 1.3 | -25.32 | -4.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 294-380 | 43.6 | 41.3 | 2.3 | -22.02 | -3.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 191-283 | 40.3 | 39.2 | 1.1 | -21.54 | -4.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 230-328 | 41.2 | 40.3 | 0.9 | -29.74 | -5.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 300-390 | 43.5 | 41.3 | 2.2 | -25.36 | -3.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 105-118 | 47.1 | 46.8 | 0.3 | -16.53 | -7.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 29-49 | 37.2 | 39.0 | -1.8 | -20.28 | -26.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 29-28 | 50.9 | 39.2 | 11.7 | +1.03 | 1.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 146-215 | 40.4 | 40.6 | -0.2 | -34.89 | -9.7 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 24-29 | 45.3 | 40.4 | 4.9 | -4.15 | -7.8 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 51-47 | 52.0 | 45.8 | 6.2 | +0.78 | 0.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 204-263 | 43.7 | 40.6 | 3.1 | -5.98 | -1.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 207-274 | 43.0 | 40.5 | 2.5 | -13.82 | -2.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 84-85 | 49.7 | 46.2 | 3.5 | -6.1 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 51-45 | 53.1 | 40.0 | 13.2 | +28.06 | 29.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 173-199 | 46.5 | 41.1 | 5.4 | +22.73 | 6.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 102-151 | 40.3 | 39.7 | 0.6 | -22.15 | -8.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 200-221 | 47.5 | 42.2 | 5.3 | +25.73 | 6.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 177-187 | 48.6 | 42.6 | 6.0 | +31.31 | 8.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 112-149 | 42.9 | 39.1 | 3.8 | +15.02 | 5.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 173-199 | 46.5 | 41.1 | 5.4 | +22.73 | 6.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 98-81 | 54.7 | 46.8 | 7.9 | +28.82 | 16.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 62-59 | 51.2 | 48.1 | 3.1 | +7.24 | 6.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 53-38 | 58.2 | 47.8 | 10.4 | +10.11 | 11.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 54-50 | 51.9 | 46.4 | 5.6 | -0.23 | -0.2 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 120-307 | 28.1 | 28.8 | -0.7 | -59.83 | -14.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 96-89 | 51.9 | 51.2 | 0.7 | +0.18 | 0.1 |  |  | no edge shown yet |
| rlm_quiet | total | 199-199 | 50.0 | 49.3 | 0.7 | -15.32 | -3.8 |  |  | no edge shown yet |
| pin_move | moneyline | 204-210 | 49.3 | 47.0 | 2.2 | +20.42 | 4.9 |  |  | no edge shown yet |
| pin_move | spread | 305-292 | 51.1 | 50.4 | 0.7 | -13.65 | -2.3 |  |  | no edge shown yet |
| pin_move | total | 313-313 | 50.0 | 49.9 | 0.1 | -28.29 | -4.5 |  |  | no edge shown yet |
| money_delta | moneyline | 102-229 | 30.8 | 29.8 | 1.0 | -24.18 | -7.3 |  |  | DROP: below break-even |
| money_delta | spread | 142-147 | 49.1 | 50.7 | -1.6 | -18.02 | -6.2 |  |  | no edge shown yet |
| money_delta | total | 203-181 | 52.9 | 49.4 | 3.5 | +5.22 | 1.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 59-157 | 27.3 | 29.3 | -2.0 | -32.45 | -15.0 |  |  | DROP: below break-even |
| pin_rlm | spread | 42-27 | 60.9 | 50.6 | 10.3 | +11.09 | 16.1 |  |  | no edge shown yet |
| pin_rlm | total | 106-90 | 54.1 | 49.3 | 4.8 | +7.54 | 3.8 |  |  | no edge shown yet |
| follow_move | moneyline | 438-461 | 48.7 | 48.8 | -0.1 | -85.78 | -9.5 |  |  | DROP: below break-even |
| follow_move | spread | 379-361 | 51.2 | 50.3 | 0.9 | -12.35 | -1.7 |  |  | no edge shown yet |
| follow_move | total | 465-445 | 51.1 | 49.9 | 1.2 | -21.15 | -2.3 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 79-199 | 28.4 | 28.9 | -0.5 | -36.96 | -13.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 52-44 | 54.2 | 50.6 | 3.5 | +3.45 | 3.6 |  |  | no edge shown yet |
| rlm_ratio | total | 169-147 | 53.5 | 49.3 | 4.1 | +8.15 | 2.6 |  |  | no edge shown yet |
| money_level | moneyline | 678-295 | 69.7 | 67.8 | 1.9 | -48.59 | -5.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 488-451 | 52.0 | 49.5 | 2.5 | -11.29 | -1.2 |  |  | no edge shown yet |
| money_level | total | 520-536 | 49.2 | 50.6 | -1.3 | -69.12 | -6.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 381-513 | 42.6 | 44.1 | -1.5 | -116.87 | -13.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 458-465 | 49.6 | 49.8 | -0.2 | -51.71 | -5.6 |  |  | DROP: below break-even |
| sharp_gap | total | 503-504 | 50.0 | 49.9 | 0.1 | -45.6 | -4.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 389-504 | 43.6 | 44.8 | -1.3 | -112.39 | -12.6 |  |  | DROP: below break-even |
| money_moving | spread | 462-461 | 50.1 | 49.8 | 0.2 | -44.03 | -4.8 |  |  | no edge shown yet |
| money_moving | total | 504-510 | 49.7 | 49.9 | -0.1 | -50.6 | -5.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 24-55 | 30.4 | 37.5 | -7.1 | +7.36 | 9.3 |  |  | DROP: below break-even |
| pin_value | spread | 249-228 | 52.2 | 50.1 | 2.1 | -11.6 | -2.4 |  |  | no edge shown yet |
| pin_value | total | 298-251 | 54.3 | 50.2 | 4.1 | +16.09 | 2.9 |  |  | no edge shown yet |
| consensus_gap | moneyline | 270-211 | 56.1 | 57.2 | -1.1 | -40.46 | -8.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap | spread | 92-78 | 54.1 | 49.7 | 4.4 | +1.32 | 0.8 |  |  | no edge shown yet |
| consensus_gap | total | 130-103 | 55.8 | 50.3 | 5.5 | +12.97 | 5.6 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 223-86 | 72.2 | 69.6 | 2.5 | -3.68 | -1.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 167-167 | 50.0 | 47.1 | 2.9 | +21.16 | 6.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 120-307 | 28.1 | 28.8 | -0.7 | -59.83 | -14.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 67-101 | 39.9 | 28.9 | 11.0 | +33.53 | 20.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 86-68 | 55.8 | 59.1 | -3.3 | -22.51 | -14.6 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 282-131 | 68.3 | 67.9 | 0.4 | -29.35 | -7.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 364-489 | 42.7 | 44.1 | -1.4 | -106.56 | -12.5 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 189-265 | 41.6 | 43.7 | -2.1 | -56.84 | -12.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 182-263 | 40.9 | 43.1 | -2.2 | -56.24 | -12.6 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 265-156 | 62.9 | 63.1 | -0.1 | -38.77 | -9.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 256-156 | 62.1 | 62.5 | -0.4 | -41.34 | -10.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 79-199 | 28.4 | 28.9 | -0.5 | -36.96 | -13.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 66-178 | 27.0 | 28.5 | -1.4 | -31.18 | -12.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 77-193 | 28.5 | 28.9 | -0.4 | -33.98 | -12.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 61-166 | 26.9 | 28.1 | -1.2 | -24.26 | -10.7 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 67-176 | 27.6 | 28.3 | -0.7 | -27.74 | -11.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 79-199 | 28.4 | 28.9 | -0.5 | -36.96 | -13.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 100-105 | 48.8 | 53.5 | -4.7 | -22.71 | -11.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 6-35 | 14.6 | 29.2 | -14.5 | -26.97 | -65.8 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 6-22 | 21.4 | 28.1 | -6.7 | -13.49 | -48.2 |  |  | keep collecting (28/30) |
| consensus_gap+sharp_gap | moneyline | 98-106 | 48.0 | 52.6 | -4.5 | -23.13 | -11.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 7-18 | 28.0 | 29.9 | -1.9 | -8.3 | -33.2 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | moneyline | 10-18 | 35.7 | 35.9 | -0.2 | -7.58 | -27.1 |  |  | keep collecting (28/30) |
| money_moving+pin_rlm | moneyline | 58-149 | 28.0 | 29.2 | -1.1 | -25.75 | -12.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 59-157 | 27.3 | 29.3 | -2.0 | -32.45 | -15.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 13-23 | 36.1 | 36.6 | -0.5 | +9.49 | 26.4 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-26 | 33.3 | 33.7 | -0.4 | -11.69 | -30.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 52-30 | 63.4 | 58.5 | 4.9 | +13.78 | 16.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | moneyline | 106-66 | 61.6 | 66.0 | -4.4 | -12.47 | -7.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 17-31 | 35.4 | 29.9 | 5.5 | +11.66 | 24.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 54-135 | 28.6 | 30.9 | -2.3 | -38.36 | -20.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 51-104 | 32.9 | 29.2 | 3.7 | +5.73 | 3.7 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 91-214 | 29.8 | 29.4 | 0.4 | -21.43 | -7.0 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 32-66 | 32.7 | 30.3 | 2.3 | -3.73 | -3.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 32-93 | 25.6 | 29.5 | -3.9 | -28.28 | -22.6 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 42-113 | 27.1 | 29.0 | -1.9 | -29.06 | -18.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 43-119 | 26.5 | 29.5 | -2.9 | -33.39 | -20.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 91-211 | 30.1 | 29.3 | 0.9 | -18.43 | -6.1 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 87-130 | 40.1 | 40.2 | -0.1 | -0.17 | -0.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 52-104 | 33.3 | 29.5 | 3.8 | +7.1 | 4.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 45-82 | 35.4 | 29.5 | 5.9 | +15.34 | 12.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 84-135 | 38.4 | 39.5 | -1.1 | -4.73 | -2.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 40-87 | 31.5 | 28.1 | 3.4 | +10.76 | 8.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 51-104 | 32.9 | 29.2 | 3.7 | +5.73 | 3.7 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 4-12 | 25.0 | 41.8 | -16.8 | +1.32 | 8.2 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | moneyline | 2-8 | 20.0 | 28.1 | -8.1 | +3.98 | 39.8 |  |  | keep collecting (10/30) |
| money_delta+money_level | moneyline | 20-27 | 42.6 | 34.6 | 7.9 | -2.49 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 7-12 | 36.8 | 60.4 | -23.5 | -7.52 | -39.6 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 7-16 | 30.4 | 43.3 | -12.9 | -8.75 | -38.1 |  |  | keep collecting (23/30) |
| money_delta+pin_value | moneyline | 7-19 | 26.9 | 28.1 | -1.2 | +9.38 | 36.1 |  |  | keep collecting (26/30) |
| money_moving+pin_value | moneyline | 12-32 | 27.3 | 35.1 | -7.8 | +4.52 | 10.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 12-34 | 26.1 | 36.7 | -10.6 | +2.52 | 5.5 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-14 | 12.5 | 28.1 | -15.6 | -10.98 | -68.6 |  |  | keep collecting (16/30) |
| pin_value+rlm_ratio | moneyline | 1-7 | 12.5 | 28.1 | -15.6 | -5.62 | -70.2 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 208-188 | 52.5 | 50.5 | 2.1 | +2.95 | 0.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 456-459 | 49.8 | 49.8 | 0.0 | -47.45 | -5.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 96-89 | 51.9 | 51.2 | 0.7 | +0.18 | 0.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 355-338 | 51.2 | 49.5 | 1.7 | -18.15 | -2.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 356-343 | 50.9 | 49.5 | 1.4 | -22.32 | -3.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 53-53 | 50.0 | 51.3 | -1.3 | -3.73 | -3.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 65-57 | 53.3 | 49.9 | 3.4 | -0.87 | -0.7 |  |  | no edge shown yet |
| follow_move+money_level | spread | 172-149 | 53.6 | 49.9 | 3.7 | +8.27 | 2.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 183-163 | 52.9 | 50.2 | 2.7 | +4.15 | 1.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 181-167 | 52.0 | 50.2 | 1.8 | -1.67 | -0.5 |  |  | no edge shown yet |
| money_level+pin_move | spread | 148-133 | 52.7 | 49.9 | 2.8 | +0.77 | 0.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 157-145 | 52.0 | 50.2 | 1.8 | -3.15 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 155-146 | 51.5 | 50.2 | 1.3 | -5.97 | -2.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 45-45 | 50.0 | 50.3 | -0.3 | -4.43 | -4.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 90-99 | 47.6 | 50.6 | -3.0 | -17.71 | -9.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 87-97 | 47.3 | 50.6 | -3.3 | -18.4 | -10.0 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 43-35 | 55.1 | 49.3 | 5.9 | +1.94 | 2.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 41-39 | 51.2 | 49.7 | 1.5 | -3.62 | -4.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 42-39 | 51.9 | 49.7 | 2.2 | -2.79 | -3.4 |  |  | no edge shown yet |
| money_level+pin_value | spread | 114-107 | 51.6 | 49.5 | 2.1 | -8.56 | -3.9 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 113-115 | 49.6 | 49.9 | -0.3 | -17.0 | -7.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 114-116 | 49.6 | 49.8 | -0.3 | -17.17 | -7.5 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 61-59 | 50.8 | 51.0 | -0.2 | -2.92 | -2.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 52-44 | 54.2 | 50.6 | 3.5 | +3.45 | 3.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 20-22 | 47.6 | 51.0 | -3.4 | -3.78 | -9.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 52-44 | 54.2 | 50.6 | 3.5 | +3.45 | 3.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 52-44 | 54.2 | 50.6 | 3.5 | +3.45 | 3.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 74-50 | 59.7 | 50.5 | 9.2 | +15.0 | 12.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 110-99 | 52.6 | 50.4 | 2.2 | -2.88 | -1.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 31-30 | 50.8 | 50.1 | 0.7 | -3.04 | -5.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 24-13 | 64.9 | 49.9 | 14.9 | +7.82 | 21.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | spread | 6-4 | 60.0 | 51.4 | 8.6 | +1.22 | 12.2 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | spread | 15-15 | 50.0 | 51.6 | -1.6 | -1.76 | -5.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 25-28 | 47.2 | 51.1 | -4.0 | -4.88 | -9.2 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 30-28 | 51.7 | 51.2 | 0.6 | -0.56 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 14-12 | 53.8 | 51.5 | 2.4 | +0.78 | 3.0 |  |  | keep collecting (26/30) |
| rlm_quiet+sharp_gap | spread | 28-29 | 49.1 | 51.1 | -2.0 | -3.38 | -5.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 10-7 | 58.8 | 50.7 | 8.1 | +1.69 | 9.9 |  |  | keep collecting (17/30) |
| money_delta+pin_move | spread | 45-44 | 50.6 | 50.9 | -0.3 | -3.33 | -3.7 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 40-29 | 58.0 | 50.6 | 7.4 | +6.24 | 9.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 42-27 | 60.9 | 50.6 | 10.3 | +11.09 | 16.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 42-27 | 60.9 | 50.6 | 10.3 | +11.09 | 16.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 16-10 | 61.5 | 50.6 | 11.0 | +4.11 | 15.8 |  |  | keep collecting (26/30) |
| pin_rlm+sharp_gap | spread | 42-27 | 60.9 | 50.6 | 10.3 | +11.09 | 16.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-1 | 83.3 | 51.6 | 31.7 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 31-25 | 55.4 | 50.3 | 5.1 | +3.31 | 5.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 39-24 | 61.9 | 50.6 | 11.3 | +11.46 | 18.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_ratio | spread | 13-6 | 68.4 | 50.6 | 17.8 | +5.47 | 28.8 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 32-19 | 62.7 | 50.6 | 12.1 | +10.19 | 20.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 20-13 | 60.6 | 51.1 | 9.5 | +5.16 | 15.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-7 | 63.2 | 51.4 | 11.8 | +4.02 | 21.2 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_ratio | spread | 32-19 | 62.7 | 50.6 | 12.1 | +10.19 | 20.0 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 22-12 | 64.7 | 50.1 | 14.6 | +7.95 | 23.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 154-145 | 51.5 | 49.4 | 2.1 | -3.66 | -1.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 154-144 | 51.7 | 49.4 | 2.3 | -2.66 | -0.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 489-493 | 49.8 | 49.8 | -0.1 | -47.29 | -4.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 199-199 | 50.0 | 49.3 | 0.7 | -15.32 | -3.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 50-35 | 58.8 | 50.2 | 8.6 | +9.54 | 11.2 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 77-65 | 54.2 | 50.7 | 3.5 | +2.8 | 2.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 64-46 | 58.2 | 50.1 | 8.1 | +11.36 | 10.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 40-36 | 52.6 | 50.2 | 2.4 | -0.38 | -0.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 71-56 | 55.9 | 50.2 | 5.7 | +7.23 | 5.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 66-48 | 57.9 | 50.1 | 7.8 | +11.14 | 9.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 228-224 | 50.4 | 50.5 | -0.0 | -18.51 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 284-279 | 50.4 | 49.8 | 0.6 | -19.94 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 240-242 | 49.8 | 49.9 | -0.1 | -23.33 | -4.8 |  |  | no edge shown yet |
| follow_move+pin_value | total | 131-102 | 56.2 | 50.1 | 6.1 | +15.72 | 6.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 288-283 | 50.4 | 49.8 | 0.6 | -20.31 | -3.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 244-256 | 48.8 | 50.4 | -1.6 | -36.37 | -7.3 |  |  | DROP: below break-even |
| money_level+pin_move | total | 156-165 | 48.6 | 50.5 | -1.9 | -24.83 | -7.7 |  |  | no edge shown yet |
| money_level+pin_value | total | 163-145 | 52.9 | 50.7 | 2.3 | -0.25 | -0.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 240-251 | 48.9 | 50.4 | -1.6 | -34.93 | -7.1 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 184-190 | 49.2 | 49.8 | -0.6 | -22.34 | -6.0 |  |  | no edge shown yet |
| money_moving+pin_value | total | 129-114 | 53.1 | 50.1 | 3.0 | +2.07 | 0.9 |  |  | no edge shown yet |
| pin_move+pin_value | total | 144-129 | 52.7 | 50.1 | 2.6 | +0.23 | 0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 182-194 | 48.4 | 49.8 | -1.4 | -28.12 | -7.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | total | 132-119 | 52.6 | 50.1 | 2.5 | -0.32 | -0.1 |  |  | no edge shown yet |
| follow_move+money_delta | total | 108-103 | 51.2 | 49.4 | 1.8 | -3.99 | -1.9 |  |  | no edge shown yet |
| money_delta+pin_move | total | 70-68 | 50.7 | 49.4 | 1.3 | -3.87 | -2.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 63-60 | 51.2 | 49.2 | 2.0 | -1.94 | -1.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 96-95 | 50.3 | 49.3 | 1.0 | -6.46 | -3.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 169-147 | 53.5 | 49.3 | 4.1 | +8.15 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 83-74 | 52.9 | 49.3 | 3.6 | +2.28 | 1.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 135-118 | 53.4 | 49.2 | 4.1 | +6.42 | 2.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 165-143 | 53.6 | 49.3 | 4.2 | +8.51 | 2.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 116-105 | 52.5 | 49.2 | 3.2 | +1.94 | 0.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 135-123 | 52.3 | 49.3 | 3.1 | +1.38 | 0.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 169-147 | 53.5 | 49.3 | 4.1 | +8.15 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 24-7 | 77.4 | 49.6 | 27.8 | +14.71 | 47.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 17-10 | 63.0 | 49.3 | 13.6 | +5.47 | 20.3 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | total | 18-5 | 78.3 | 49.5 | 28.8 | +11.21 | 48.7 |  |  | keep collecting (23/30) |
| money_delta+pin_value | total | 51-33 | 60.7 | 49.5 | 11.2 | +13.2 | 15.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 45-36 | 55.6 | 49.3 | 6.3 | +5.02 | 6.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 39-25 | 60.9 | 49.4 | 11.5 | +10.26 | 16.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 90-76 | 54.2 | 49.3 | 4.9 | +6.82 | 4.1 |  |  | no edge shown yet |
| money_delta+money_level | total | 40-46 | 46.5 | 49.7 | -3.2 | -9.61 | -11.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 50-45 | 52.6 | 49.3 | 3.4 | +0.97 | 1.0 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 19-17 | 52.8 | 49.4 | 3.4 | +0.42 | 1.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 40-34 | 54.1 | 49.7 | 4.4 | +2.28 | 3.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 104-87 | 54.5 | 49.3 | 5.2 | +8.68 | 4.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 106-90 | 54.1 | 49.3 | 4.8 | +7.54 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 93-81 | 53.4 | 49.3 | 4.1 | +4.51 | 2.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 90-76 | 54.2 | 49.3 | 4.9 | +6.82 | 4.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 106-90 | 54.1 | 49.3 | 4.8 | +7.54 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 60-55 | 52.2 | 49.3 | 2.9 | +0.25 | 0.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-5 | 68.8 | 49.4 | 19.3 | +4.94 | 30.9 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 36-26 | 58.1 | 49.3 | 8.8 | +6.64 | 10.7 |  |  | no edge shown yet |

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
| rlm_quiet | both | 75-100 | 42.9 | 37.6 | 5.3 | +22.79 | 13.0 | 0.36 | 42.3 | DROP: below break-even |
| pin_move | both | 27-44 | 38.0 | 50.5 | -12.5 | -19.04 | -26.8 | 0.35 | 45.1 | DROP: below break-even |
| money_delta | both | 18-16 | 52.9 | 40.1 | 12.9 | +9.97 | 29.3 | 0.74 | 50.0 | no edge shown yet |
| pin_rlm | both | 2-10 | 16.7 | 36.7 | -20.0 | -8.07 | -67.3 | -0.19 | 50.0 | keep collecting (12/30) |
| follow_move | both | 1397-1242 | 52.9 | 50.6 | 2.3 | -69.72 | -2.6 | 0.11 | 39.9 | no edge shown yet |
| rlm_ratio | both | 53-47 | 53.0 | 38.5 | 14.5 | +40.21 | 40.2 | 0.4 | 51.0 | no edge shown yet |
| money_level | both | 335-218 | 60.6 | 58.3 | 2.3 | -15.89 | -2.9 | -0.12 | 38.7 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 271-243 | 52.7 | 48.5 | 4.2 | +30.2 | 5.9 | 0.22 | 42.4 | no edge shown yet |
| money_moving | both | 212-162 | 56.7 | 50.3 | 6.4 | +36.54 | 9.8 | 0.19 | 43.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | both | 94-100 | 48.5 | 49.2 | -0.7 | -16.53 | -8.5 | 0.1 | 36.6 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.0 | -34.3 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 684-718 | 48.8 | 50.9 | -2.1 | -125.16 | -8.9 | 0.43 | 45.6 | DROP: below break-even |
| consensus_gap+money_level | both | 81-55 | 59.6 | 63.5 | -4.0 | -12.11 | -8.9 | 0.08 | 40.4 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | both | 39-34 | 53.4 | 50.1 | 3.3 | +5.15 | 7.1 | 0.46 | 46.6 | no edge shown yet |
| consensus_gap+pin_value | both | 39-45 | 46.4 | 47.6 | -1.2 | -11.1 | -13.2 | 0.28 | 40.5 | no edge shown yet |
| follow_move+rlm_quiet | both | 75-100 | 42.9 | 37.6 | 5.3 | +22.79 | 13.0 | 0.36 | 42.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 53-47 | 53.0 | 38.5 | 14.5 | +40.21 | 40.2 | 0.4 | 51.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 136-89 | 60.4 | 48.9 | 11.6 | +44.81 | 19.9 | 0.42 | 46.2 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 130-75 | 63.4 | 56.3 | 7.1 | +12.28 | 6.0 | 0.06 | 46.3 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 21-17 | 55.3 | 50.4 | 4.9 | +1.72 | 4.5 | 0.39 | 39.5 | no edge shown yet |
| money_moving+pin_value | both | 16-10 | 61.5 | 50.7 | 10.8 | +4.18 | 16.1 | 0.49 | 46.2 | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | both | 32-29 | 52.5 | 36.3 | 16.2 | +36.42 | 59.7 | 0.02 | 45.9 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 36-38 | 48.6 | 37.5 | 11.2 | +31.1 | 42.0 | 0.16 | 44.6 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 53-47 | 53.0 | 38.5 | 14.5 | +40.21 | 40.2 | 0.4 | 51.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 189-124 | 60.4 | 55.1 | 5.3 | +4.89 | 1.6 | 0.07 | 41.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 127-99 | 56.2 | 47.7 | 8.4 | +41.7 | 18.5 | 0.34 | 46.5 | no edge shown yet |
| money_delta+money_level | both | 6-6 | 50.0 | 42.5 | 7.5 | +4.57 | 38.1 | 1.3 | 75.0 | keep collecting (12/30) |
| money_delta+money_moving | both | 17-16 | 51.5 | 39.8 | 11.7 | +9.06 | 27.5 | 0.76 | 51.5 | no edge shown yet |
| money_delta+pin_value | both | 4-1 | 80.0 | 49.9 | 30.1 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 13-14 | 48.1 | 38.3 | 9.9 | +7.45 | 27.6 | 0.93 | 63.0 | keep collecting (27/30) |
| pin_value+sharp_gap | both | 17-17 | 50.0 | 49.9 | 0.1 | -1.84 | -5.4 | 0.09 | 35.3 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 106-87 | 54.9 | 54.6 | 0.4 | -1.32 | -0.7 | 0.93 | 55.4 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.0 | 10.0 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 32-27 | 54.2 | 49.3 | 4.9 | +1.26 | 2.1 | -0.28 | 23.7 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-6 | 25.0 | 44.4 | -19.4 | -4.26 | -53.2 | -0.47 | 25.0 | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 56-72 | 43.8 | 49.5 | -5.7 | -11.18 | -8.7 | 0.44 | 42.2 | DROP: below break-even |
| follow_move+money_level | both | 166-80 | 67.5 | 59.0 | 8.4 | +6.82 | 2.8 | 0.13 | 43.5 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 19-18 | 51.4 | 41.7 | 9.7 | +1.93 | 5.2 | 1.08 | 62.2 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.2 | 20.5 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 105-67 | 61.0 | 50.8 | 10.2 | +33.91 | 19.7 | 0.43 | 48.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.1 | 34.9 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 11-8 | 57.9 | 41.7 | 16.2 | +7.38 | 38.9 | 0.91 | 52.6 | keep collecting (19/30) |
| money_delta+rlm_quiet | both | 5-5 | 50.0 | 36.4 | 13.6 | +4.09 | 40.9 | 0.34 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | both | 27-32 | 45.8 | 38.5 | 7.3 | +21.58 | 36.6 | 0.52 | 42.4 | no edge shown yet |
| money_moving+rlm_ratio | both | 26-21 | 55.3 | 38.0 | 17.4 | +30.57 | 65.0 | 0.86 | 55.3 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 8-4 | 66.7 | 38.7 | 28.0 | +12.13 | 101.1 | 0.51 | 58.3 | keep collecting (12/30) |
| pin_move+pin_value | both | 9-20 | 31.0 | 50.4 | -19.4 | -11.87 | -40.9 | 0.32 | 37.9 | keep collecting (29/30) |
| follow_move+pin_move | both | 17-19 | 47.2 | 49.7 | -2.5 | -2.43 | -6.7 | 0.34 | 44.4 | no edge shown yet |
| consensus_gap+pin_move | both | 6-8 | 42.9 | 52.8 | -9.9 | -2.91 | -20.8 | 0.08 | 42.9 | keep collecting (14/30) |
| money_level+pin_move | both | 7-10 | 41.2 | 51.2 | -10.0 | -4.22 | -24.8 | 0.06 | 35.3 | keep collecting (17/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-5 | 28.6 | 36.8 | -8.3 | -3.07 | -43.9 | -0.86 | 42.9 | keep collecting (7/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.5 | -27.5 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 2-5 | 28.6 | 36.8 | -8.3 | -3.07 | -43.9 | -0.86 | 42.9 | keep collecting (7/30) |
| pin_rlm+sharp_gap | both | 2-10 | 16.7 | 36.7 | -20.0 | -8.07 | -67.3 | -0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 4-12 | 25.0 | 45.8 | -20.8 | -9.02 | -56.4 | 0.35 | 37.5 | keep collecting (16/30) |
| money_level+pin_rlm | both | 2-3 | 40.0 | 49.6 | -9.6 | -1.07 | -21.5 | 0.74 | 60.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 2-5 | 28.6 | 36.8 | -8.3 | -3.07 | -43.9 | 0.19 | 42.9 | keep collecting (7/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 32.6 | 17.4 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-5 | 54.5 | 37.4 | 17.1 | +5.9 | 53.6 | 1.58 | 72.7 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 1-3 | 25.0 | 43.8 | -18.8 | -2.0 | -50.0 | 0.07 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 6-5 | 54.5 | 52.0 | 2.5 | +0.54 | 4.9 | 0.15 | 45.5 | keep collecting (11/30) |
| pin_move+rlm_quiet | both | 2-3 | 40.0 | 50.4 | -10.4 | -1.21 | -24.1 | -0.28 | 40.0 | keep collecting (5/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 37.7 | 12.3 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 39-69 | 36.1 | 30.0 | 6.1 | +20.83 | 19.3 | 0.32 | 41.7 | DROP: below break-even |
| rlm_quiet | spread | 6-4 | 60.0 | 49.6 | 10.4 | +1.47 | 14.7 | -0.3 | 20.0 | keep collecting (10/30) |
| rlm_quiet | total | 30-27 | 52.6 | 49.8 | 2.9 | +0.49 | 0.9 | 0.54 | 47.4 | no edge shown yet |
| pin_move | moneyline | 6-12 | 33.3 | 52.5 | -19.2 | -6.25 | -34.7 | 0.75 | 61.1 | keep collecting (18/30) |
| pin_move | spread | 8-15 | 34.8 | 49.5 | -14.8 | -7.77 | -33.8 | 0.26 | 30.4 | keep collecting (23/30) |
| pin_move | total | 13-17 | 43.3 | 50.0 | -6.7 | -5.01 | -16.7 | 0.17 | 46.7 | no edge shown yet |
| money_delta | moneyline | 5-10 | 33.3 | 27.5 | 5.8 | +4.19 | 27.9 | 0.47 | 66.7 | keep collecting (15/30) |
| money_delta | spread | 4-1 | 80.0 | 50.4 | 29.6 | +2.7 | 54.1 | 0.2 | 20.0 | keep collecting (5/30) |
| money_delta | total | 9-5 | 64.3 | 49.8 | 14.4 | +3.08 | 22.0 | 1.21 | 42.9 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-10 | 9.1 | 35.7 | -26.6 | -9.07 | -82.5 | -0.21 | 54.5 | keep collecting (11/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 538-421 | 56.1 | 51.6 | 4.5 | -39.9 | -4.2 | 0.06 | 42.4 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 388-375 | 50.9 | 50.1 | 0.8 | -14.01 | -1.8 | 0.0 | 32.5 | no edge shown yet |
| follow_move | total | 471-446 | 51.4 | 50.0 | 1.4 | -15.81 | -1.7 | 0.25 | 43.3 | no edge shown yet |
| rlm_ratio | moneyline | 24-31 | 43.6 | 29.1 | 14.5 | +29.43 | 53.5 | 0.26 | 50.9 | no edge shown yet |
| rlm_ratio | spread | 4-4 | 50.0 | 51.1 | -1.1 | -0.16 | -2.0 | 0.25 | 12.5 | keep collecting (8/30) |
| rlm_ratio | total | 25-12 | 67.6 | 49.8 | 17.8 | +10.94 | 29.6 | 0.65 | 59.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 190-88 | 68.3 | 66.5 | 1.8 | -17.56 | -6.3 | -0.21 | 41.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 28-27 | 50.9 | 49.3 | 1.6 | -1.59 | -2.9 | 0.67 | 43.6 | no edge shown yet |
| money_level | total | 117-103 | 53.2 | 50.2 | 3.0 | +3.27 | 1.5 | -0.2 | 33.6 | no edge shown yet |
| sharp_gap | moneyline | 125-126 | 49.8 | 47.0 | 2.8 | +14.49 | 5.8 | 0.09 | 44.6 | no edge shown yet |
| sharp_gap | spread | 28-27 | 50.9 | 49.7 | 1.3 | -1.74 | -3.2 | 0.67 | 41.8 | no edge shown yet |
| sharp_gap | total | 118-90 | 56.7 | 50.0 | 6.8 | +17.44 | 8.4 | 0.25 | 39.9 | no edge shown yet |
| money_moving | moneyline | 97-82 | 54.2 | 50.6 | 3.6 | +11.75 | 6.6 | 0.08 | 47.5 | no edge shown yet |
| money_moving | spread | 26-13 | 66.7 | 49.6 | 17.0 | +10.5 | 26.9 | 0.46 | 41.0 | PROMOTE: beats break-even and its own base rate |
| money_moving | total | 89-67 | 57.1 | 50.0 | 7.1 | +14.29 | 9.2 | 0.25 | 39.1 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 39.8 | -21.6 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 43-46 | 48.3 | 49.5 | -1.1 | -8.39 | -9.4 | 0.22 | 36.0 | no edge shown yet |
| pin_value | total | 49-45 | 52.1 | 50.1 | 2.1 | -0.83 | -0.9 | -0.1 | 34.0 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.1 | -18.8 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 49.9 | -49.9 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 311-379 | 45.1 | 52.2 | -7.1 | -115.96 | -16.8 | 0.36 | 45.5 | DROP: below break-even |
| consensus_gap | spread | 168-141 | 54.4 | 49.2 | 5.2 | +4.43 | 1.4 | 0.33 | 40.5 | no edge shown yet |
| consensus_gap | total | 205-198 | 50.9 | 50.0 | 0.8 | -13.63 | -3.4 | 0.63 | 49.6 | no edge shown yet |
| money_level+sharp_gap | moneyline | 95-49 | 66.0 | 61.2 | 4.7 | -5.4 | -3.7 | -0.12 | 43.8 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 57-48 | 54.3 | 58.8 | -4.5 | -6.12 | -5.8 | 0.74 | 52.4 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 32.5 | -10.3 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 35.7 | 9.8 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.5 | -9.2 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 39-69 | 36.1 | 30.0 | 6.1 | +20.83 | 19.3 | 0.32 | 41.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 64-28 | 69.6 | 64.2 | 5.4 | -0.95 | -1.0 | -0.13 | 48.9 | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 37-53 | 41.1 | 49.5 | -8.4 | -9.0 | -10.0 | 0.43 | 44.4 | DROP: below break-even |
| follow_move+money_level | moneyline | 100-30 | 76.9 | 67.3 | 9.6 | -3.29 | -2.5 | -0.06 | 43.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 56-33 | 62.9 | 51.8 | 11.2 | +22.96 | 25.8 | 0.28 | 48.3 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 63-38 | 62.4 | 68.5 | -6.1 | -10.91 | -10.8 | -0.05 | 42.6 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 63-41 | 60.6 | 47.8 | 12.7 | +26.26 | 25.3 | 0.22 | 46.2 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 54-54 | 50.0 | 45.4 | 4.6 | +20.27 | 18.8 | 0.27 | 51.9 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 23-28 | 45.1 | 50.4 | -5.3 | -3.0 | -5.9 | 0.42 | 49.0 | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 24-31 | 43.6 | 29.1 | 14.5 | +29.43 | 53.5 | 0.26 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 17-22 | 43.6 | 28.7 | 14.9 | +29.7 | 76.2 | -0.07 | 43.6 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 17-26 | 39.5 | 28.6 | 11.0 | +25.7 | 59.8 | -0.03 | 44.2 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 24-31 | 43.6 | 29.1 | 14.5 | +29.43 | 53.5 | 0.26 | 50.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 3-3 | 50.0 | 27.5 | 22.5 | +8.58 | 143.0 | 0.68 | 66.7 | keep collecting (6/30) |
| money_moving+rlm_quiet | moneyline | 13-23 | 36.1 | 31.3 | 4.9 | +17.84 | 49.6 | 0.69 | 47.2 | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 13-14 | 48.1 | 29.2 | 19.0 | +25.49 | 94.4 | 1.01 | 59.3 | keep collecting (27/30) |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 27.5 | 5.8 | +4.19 | 27.9 | 0.47 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 27.5 | 8.2 | +5.19 | 37.1 | 0.5 | 71.4 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 2-4 | 33.3 | 57.5 | -24.2 | -2.45 | -40.8 | 0.52 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | moneyline | 4-4 | 50.0 | 50.0 | 0.0 | +0.56 | 7.1 | 0.41 | 62.5 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-3 | 40.0 | 54.5 | -14.5 | -1.87 | -37.4 | 0.42 | 60.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.5 | -27.5 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-10 | 9.1 | 35.7 | -26.6 | -9.07 | -82.5 | -0.21 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.4 | -11.8 | -3.87 | -55.3 | 0.09 | 42.9 | keep collecting (7/30) |
| money_level+rlm_ratio | moneyline | 7-9 | 43.8 | 30.3 | 13.4 | -0.27 | -1.7 | 1.05 | 68.8 | keep collecting (16/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.5 | 5.8 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.5 | 29.6 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.5 | 22.5 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.5 | 39.2 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 42.5 | -42.5 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 27.5 | 22.5 | +4.84 | 121.0 | 2.15 | 100.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-8 | 42.9 | 47.9 | -5.0 | -2.84 | -20.3 | 1.36 | 57.1 | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 47.9 | 37.8 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 20-15 | 57.1 | 48.6 | 8.5 | +2.02 | 5.8 | 0.34 | 37.1 | no edge shown yet |
| follow_move+rlm_quiet | spread | 6-4 | 60.0 | 49.6 | 10.4 | +1.47 | 14.7 | -0.3 | 20.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-4 | 50.0 | 51.1 | -1.1 | -0.16 | -2.0 | 0.25 | 12.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-11 | 57.7 | 49.0 | 8.7 | +2.62 | 10.1 | 0.73 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | spread | 15-10 | 60.0 | 49.1 | 10.9 | +3.69 | 14.8 | 0.88 | 56.0 | keep collecting (25/30) |
| money_level+pin_value | spread | 5-7 | 41.7 | 49.3 | -7.6 | -2.63 | -21.9 | 0.42 | 50.0 | keep collecting (12/30) |
| money_moving+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.25 | 2.8 | 0.56 | 55.6 | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.09 | -36.4 | -0.33 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 4-4 | 50.0 | 51.1 | -1.1 | -0.16 | -2.0 | 0.25 | 12.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 4-1 | 80.0 | 50.4 | 29.6 | +2.7 | 54.1 | 0.2 | 20.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 22-21 | 51.2 | 49.3 | 1.9 | -1.12 | -2.6 | 0.84 | 41.9 | no edge shown yet |
| money_moving+sharp_gap | spread | 15-10 | 60.0 | 49.6 | 10.4 | +3.61 | 14.4 | 0.72 | 48.0 | keep collecting (25/30) |
| pin_value+sharp_gap | spread | 3-5 | 37.5 | 49.5 | -12.0 | -2.41 | -30.1 | 0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 12-16 | 42.9 | 48.6 | -5.8 | -5.62 | -20.1 | 1.0 | 50.0 | keep collecting (28/30) |
| consensus_gap+sharp_gap | spread | 6-5 | 54.5 | 47.9 | 6.7 | +0.16 | 1.5 | 1.55 | 54.5 | keep collecting (11/30) |
| follow_move+money_level | spread | 18-13 | 58.1 | 48.8 | 9.2 | +3.46 | 11.2 | 0.61 | 38.7 | no edge shown yet |
| follow_move+pin_value | spread | 15-10 | 60.0 | 49.2 | 10.8 | +3.16 | 12.6 | 0.08 | 24.0 | keep collecting (25/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 4-0 | 100.0 | 50.0 | 50.0 | +3.7 | 92.6 | 0.0 | 0.0 | keep collecting (4/30) |
| follow_move+money_moving | spread | 13-5 | 72.2 | 49.1 | 23.2 | +6.94 | 38.6 | 0.61 | 38.9 | keep collecting (18/30) |
| money_delta+rlm_quiet | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.74 | 87.1 | 0.0 | 0.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.65 | 41.3 | 0.0 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-3 | 50.0 | 51.4 | -1.4 | -0.07 | -1.1 | 0.83 | 16.7 | keep collecting (6/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-9 | 25.0 | 48.9 | -23.9 | -6.41 | -53.4 | 0.42 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.32 | -26.4 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | spread | 5-6 | 45.5 | 49.0 | -3.6 | -1.39 | -12.7 | 0.09 | 18.2 | keep collecting (11/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.9 | 26.1 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 30-27 | 52.6 | 49.8 | 2.9 | +0.49 | 0.9 | 0.54 | 47.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 51-37 | 58.0 | 50.1 | 7.8 | +9.55 | 10.8 | 0.03 | 40.9 | no edge shown yet |
| money_level+sharp_gap | total | 72-54 | 57.1 | 50.1 | 7.0 | +11.41 | 9.1 | 0.03 | 38.1 | no edge shown yet |
| money_moving+sharp_gap | total | 58-35 | 62.4 | 50.0 | 12.4 | +17.82 | 19.2 | 0.32 | 39.8 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.3 | -50.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 16-9 | 64.0 | 50.1 | 13.9 | +5.35 | 21.4 | 0.32 | 32.0 | keep collecting (25/30) |
| money_moving+pin_value | total | 11-5 | 68.8 | 49.9 | 18.9 | +4.92 | 30.8 | 0.38 | 37.5 | keep collecting (16/30) |
| pin_value+sharp_gap | total | 14-10 | 58.3 | 50.0 | 8.3 | +2.57 | 10.7 | 0.08 | 29.2 | keep collecting (24/30) |
| follow_move+money_level | total | 48-37 | 56.5 | 50.1 | 6.3 | +6.65 | 7.8 | 0.26 | 44.7 | no edge shown yet |
| follow_move+pin_value | total | 16-15 | 51.6 | 50.1 | 1.5 | -0.61 | -2.0 | -0.45 | 22.6 | no edge shown yet |
| follow_move+rlm_ratio | total | 25-12 | 67.6 | 49.8 | 17.8 | +10.94 | 29.6 | 0.65 | 59.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 58-37 | 61.1 | 50.0 | 11.1 | +15.93 | 16.8 | 0.55 | 48.4 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 9-6 | 60.0 | 49.8 | 10.2 | +2.27 | 15.1 | 1.2 | 73.3 | keep collecting (15/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 49.9 | 30.1 | +2.6 | 51.9 | -0.2 | 40.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 25-12 | 67.6 | 49.8 | 17.8 | +10.94 | 29.6 | 0.65 | 59.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 36-29 | 55.4 | 50.0 | 5.4 | +4.0 | 6.2 | 0.58 | 50.8 | no edge shown yet |
| consensus_gap+money_level | total | 12-9 | 57.1 | 50.2 | 6.9 | +1.64 | 7.8 | -0.14 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 10-5 | 66.7 | 50.0 | 16.7 | +3.98 | 26.6 | 0.47 | 40.0 | keep collecting (15/30) |
| consensus_gap+pin_value | total | 17-23 | 42.5 | 50.1 | -7.6 | -7.82 | -19.5 | 0.2 | 40.0 | no edge shown yet |
| consensus_gap+sharp_gap | total | 13-14 | 48.1 | 50.0 | -1.8 | -2.33 | -8.6 | 0.04 | 29.6 | keep collecting (27/30) |
| money_moving+rlm_ratio | total | 10-6 | 62.5 | 49.8 | 12.7 | +3.22 | 20.1 | 0.62 | 56.2 | keep collecting (16/30) |
| consensus_gap+follow_move | total | 37-23 | 61.7 | 50.0 | 11.7 | +10.42 | 17.4 | 1.23 | 63.3 | no edge shown yet |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.1 | 49.9 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-5 | 37.5 | 49.9 | -12.4 | -2.31 | -28.9 | 1.25 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | total | 8-5 | 61.5 | 49.8 | 11.7 | +2.17 | 16.7 | 1.31 | 46.2 | keep collecting (13/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 49.9 | 50.1 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-4 | 63.6 | 49.9 | 13.8 | +2.26 | 20.6 | 1.55 | 54.5 | keep collecting (11/30) |
| money_moving+rlm_quiet | total | 11-8 | 57.9 | 49.7 | 8.1 | +2.09 | 11.0 | 0.32 | 36.8 | keep collecting (19/30) |
| pin_value+rlm_quiet | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 0.0 | 25.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 14-6 | 70.0 | 49.7 | 20.3 | +6.81 | 34.1 | 0.35 | 55.0 | keep collecting (20/30) |
| rlm_quiet+sharp_gap | total | 18-10 | 64.3 | 49.8 | 14.5 | +6.49 | 23.2 | 0.5 | 46.4 | keep collecting (28/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 49.9 | 0.1 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 8-9 | 47.1 | 50.0 | -2.9 | -1.6 | -9.4 | 0.47 | 52.9 | keep collecting (17/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.7 | -49.7 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.7 | 0.3 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 5-1 | 83.3 | 49.8 | 33.5 | +3.55 | 59.2 | 0.33 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | total | 2-6 | 25.0 | 50.3 | -25.3 | -4.14 | -51.7 | -0.12 | 25.0 | keep collecting (8/30) |
| pin_move+pin_value | total | 6-10 | 37.5 | 50.1 | -12.6 | -4.46 | -27.9 | 0.12 | 37.5 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-6 | 0.0 | 50.3 | -50.3 | -6.0 | -100.0 | 0.67 | 33.3 | keep collecting (6/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 49.7 | -49.7 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 49.7 | -24.7 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 2-1 | 66.7 | 50.1 | 16.6 | +0.86 | 28.7 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 604-860 | 41.3 | 41.3 | -0.1 | -108.22 | -7.4 |  |  | DROP: below break-even |
| pin_move | both | 1323-1332 | 49.8 | 49.5 | 0.3 | -66.61 | -2.5 |  |  | DROP: below break-even |
| money_delta | both | 769-989 | 43.7 | 43.6 | 0.1 | -96.44 | -5.5 |  |  | DROP: below break-even |
| pin_rlm | both | 348-441 | 44.1 | 41.1 | 3.0 | +9.3 | 1.2 |  |  | DROP: below break-even |
| follow_move | both | 2154-2043 | 51.3 | 50.5 | 0.8 | -208.8 | -5.0 |  |  | no edge shown yet |
| rlm_ratio | both | 503-618 | 44.9 | 42.5 | 2.3 | -21.26 | -1.9 |  |  | DROP: below break-even |
| money_level | both | 2787-2106 | 57.0 | 55.7 | 1.3 | -204.17 | -4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 2205-2476 | 47.1 | 47.8 | -0.7 | -334.48 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 2218-2470 | 47.3 | 48.1 | -0.8 | -336.84 | -7.2 |  |  | DROP: below break-even |
| pin_value | both | 933-900 | 50.9 | 48.7 | 2.2 | +15.8 | 0.9 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 826-848 | 49.3 | 50.8 | -1.5 | -118.73 | -7.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 289-243 | 54.3 | 53.3 | 1.0 | -18.59 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 355-435 | 44.9 | 48.1 | -3.2 | -48.16 | -6.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 207-184 | 52.9 | 52.1 | 0.8 | +11.08 | 2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 47-71 | 39.8 | 38.6 | 1.3 | +2.88 | 2.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 287-284 | 50.3 | 47.0 | 3.2 | +22.81 | 4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 54-71 | 43.2 | 39.6 | 3.6 | -0.63 | -0.5 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 355-442 | 44.5 | 47.6 | -3.1 | -48.96 | -6.1 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1124-1201 | 48.3 | 48.5 | -0.2 | -135.96 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 976-961 | 50.4 | 49.6 | 0.7 | -35.39 | -1.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 282-316 | 47.2 | 42.3 | 4.8 | +26.14 | 4.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 336-286 | 54.0 | 49.5 | 4.5 | +23.17 | 3.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 503-618 | 44.9 | 42.5 | 2.3 | -21.26 | -1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1124-1204 | 48.3 | 48.3 | -0.0 | -131.43 | -5.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 731-807 | 47.5 | 48.0 | -0.5 | -60.2 | -3.9 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 339-426 | 44.3 | 41.1 | 3.2 | +15.18 | 2.0 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 414-448 | 48.0 | 48.1 | -0.1 | -23.92 | -2.8 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 489-601 | 44.9 | 42.6 | 2.3 | -18.83 | -1.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 2136-2396 | 47.1 | 47.9 | -0.7 | -314.09 | -6.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 330-360 | 47.8 | 42.9 | 4.9 | +44.07 | 6.4 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 421-405 | 51.0 | 49.5 | 1.4 | -18.8 | -2.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 294-303 | 49.2 | 43.8 | 5.4 | +42.4 | 7.1 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 731-817 | 47.2 | 47.8 | -0.6 | -67.12 | -4.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 94-92 | 50.5 | 46.1 | 4.4 | +11.36 | 6.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 282-316 | 47.2 | 42.3 | 4.8 | +26.14 | 4.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 348-441 | 44.1 | 41.1 | 3.0 | +9.3 | 1.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 91-71 | 56.2 | 48.2 | 7.9 | +11.84 | 7.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 420-457 | 47.9 | 48.1 | -0.2 | -27.68 | -3.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 503-618 | 44.9 | 42.5 | 2.3 | -21.26 | -1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 376-478 | 44.0 | 44.2 | -0.1 | -68.63 | -8.0 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1468-1291 | 53.2 | 52.9 | 0.3 | -144.71 | -5.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1448-1282 | 53.0 | 52.7 | 0.3 | -141.64 | -5.2 |  |  | no edge shown yet |
| follow_move+money_level | both | 1253-909 | 58.0 | 56.4 | 1.5 | -85.82 | -4.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 179-167 | 51.7 | 47.3 | 4.4 | +3.58 | 1.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 549-356 | 60.7 | 60.0 | 0.6 | -24.51 | -2.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 705-641 | 52.4 | 53.4 | -1.0 | -71.58 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 462-426 | 52.0 | 50.2 | 1.9 | -23.59 | -2.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 48-96 | 33.3 | 37.9 | -4.5 | -29.35 | -20.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 604-860 | 41.3 | 41.3 | -0.1 | -108.22 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 333-482 | 40.9 | 40.9 | -0.0 | -47.67 | -5.8 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 566-798 | 41.5 | 42.2 | -0.7 | -94.16 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 93-157 | 37.2 | 38.1 | -0.9 | -4.71 | -1.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 223-233 | 48.9 | 46.8 | 2.1 | -8.06 | -1.8 |  |  | no edge shown yet |
| money_delta+pin_value | both | 168-154 | 52.2 | 46.9 | 5.2 | +23.07 | 7.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 560-787 | 41.6 | 42.2 | -0.6 | -89.02 | -6.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 273-407 | 40.1 | 39.6 | 0.5 | -29.23 | -4.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 326-476 | 40.6 | 40.8 | -0.2 | -47.15 | -5.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 180-291 | 38.2 | 40.8 | -2.6 | -66.48 | -14.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 306-362 | 45.8 | 42.9 | 2.9 | +14.88 | 2.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 155-215 | 41.9 | 39.6 | 2.3 | +4.38 | 1.2 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 266-323 | 45.2 | 45.1 | 0.1 | -25.94 | -4.4 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 114-93 | 55.1 | 46.2 | 8.9 | +17.03 | 8.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 184-251 | 42.3 | 40.7 | 1.6 | -15.72 | -3.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 257-334 | 43.5 | 42.3 | 1.2 | -34.79 | -5.9 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 86-96 | 47.3 | 47.9 | -0.7 | -7.34 | -4.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 174-417 | 29.4 | 28.3 | 1.2 | -62.25 | -10.5 |  |  | DROP: below break-even |
| rlm_quiet | spread | 143-136 | 51.3 | 50.9 | 0.3 | -3.29 | -1.2 |  |  | no edge shown yet |
| rlm_quiet | total | 287-307 | 48.3 | 49.8 | -1.5 | -42.68 | -7.2 |  |  | DROP: below break-even |
| pin_move | moneyline | 308-316 | 49.4 | 47.6 | 1.7 | +24.26 | 3.9 |  |  | DROP: below break-even |
| pin_move | spread | 500-508 | 49.6 | 50.3 | -0.7 | -51.97 | -5.2 |  |  | DROP: below break-even |
| pin_move | total | 515-508 | 50.3 | 50.0 | 0.4 | -38.9 | -3.8 |  |  | no edge shown yet |
| money_delta | moneyline | 152-398 | 27.6 | 29.1 | -1.5 | -68.9 | -12.5 |  |  | DROP: below break-even |
| money_delta | spread | 267-275 | 49.3 | 50.7 | -1.4 | -32.24 | -5.9 |  |  | no edge shown yet |
| money_delta | total | 350-316 | 52.6 | 49.8 | 2.7 | +4.7 | 0.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 98-234 | 29.5 | 28.9 | 0.7 | -12.64 | -3.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 67-51 | 56.8 | 50.7 | 6.1 | +9.88 | 8.4 |  |  | no edge shown yet |
| pin_rlm | total | 183-156 | 54.0 | 49.8 | 4.2 | +12.06 | 3.6 |  |  | no edge shown yet |
| follow_move | moneyline | 759-666 | 53.3 | 51.5 | 1.7 | -105.9 | -7.4 |  |  | no edge shown yet |
| follow_move | spread | 629-627 | 50.1 | 50.0 | 0.1 | -51.29 | -4.1 |  |  | DROP: below break-even |
| follow_move | total | 766-750 | 50.5 | 50.0 | 0.6 | -51.6 | -3.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 118-279 | 29.7 | 29.0 | 0.7 | -34.7 | -8.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 94-88 | 51.6 | 50.4 | 1.3 | -2.4 | -1.3 |  |  | no edge shown yet |
| rlm_ratio | total | 291-251 | 53.7 | 49.8 | 3.9 | +15.84 | 2.9 |  |  | no edge shown yet |
| money_level | moneyline | 1101-455 | 70.8 | 68.3 | 2.5 | -73.36 | -4.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 808-786 | 50.7 | 49.4 | 1.2 | -57.73 | -3.6 |  |  | no edge shown yet |
| money_level | total | 878-865 | 50.4 | 50.1 | 0.2 | -73.08 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 587-844 | 41.0 | 43.2 | -2.2 | -170.52 | -11.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 787-783 | 50.1 | 49.7 | 0.4 | -72.84 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | total | 831-849 | 49.5 | 49.9 | -0.5 | -91.12 | -5.4 |  |  | DROP: below break-even |
| money_moving | moneyline | 603-825 | 42.2 | 44.0 | -1.8 | -156.99 | -11.0 |  |  | DROP: below break-even |
| money_moving | spread | 788-782 | 50.2 | 49.7 | 0.4 | -71.04 | -4.5 |  |  | DROP: below break-even |
| money_moving | total | 827-863 | 48.9 | 49.9 | -1.0 | -108.81 | -6.4 |  |  | DROP: below break-even |
| pin_value | moneyline | 42-110 | 27.6 | 34.3 | -6.7 | +17.23 | 11.3 |  |  | DROP: below break-even |
| pin_value | spread | 412-378 | 52.2 | 49.9 | 2.3 | -19.33 | -2.4 |  |  | no edge shown yet |
| pin_value | total | 479-412 | 53.8 | 50.1 | 3.7 | +17.9 | 2.0 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 411-490 | 45.6 | 51.7 | -6.1 | -124.4 | -13.8 |  |  | DROP: below break-even |
| consensus_gap | spread | 178-153 | 53.8 | 49.5 | 4.3 | -0.38 | -0.1 |  |  | no edge shown yet |
| consensus_gap | total | 237-205 | 53.6 | 50.1 | 3.5 | +6.06 | 1.4 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 413-240 | 63.2 | 63.1 | 0.1 | -46.01 | -7.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 395-238 | 62.4 | 62.6 | -0.2 | -48.2 | -7.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 556-796 | 41.1 | 43.2 | -2.1 | -147.44 | -10.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 138-135 | 50.5 | 56.7 | -6.1 | -42.93 | -15.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-71 | 15.5 | 29.1 | -13.6 | -35.61 | -42.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 174-417 | 29.4 | 28.3 | 1.2 | -62.25 | -10.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 319-154 | 67.4 | 69.4 | -2.0 | -23.05 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 155-262 | 37.2 | 46.7 | -9.5 | -50.46 | -12.1 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 532-210 | 71.7 | 69.0 | 2.7 | -40.56 | -5.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 295-374 | 44.1 | 45.1 | -1.0 | -63.99 | -9.6 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 138-366 | 27.4 | 28.8 | -1.4 | -52.12 | -10.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 136-362 | 27.3 | 28.7 | -1.4 | -50.31 | -10.1 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 151-268 | 36.0 | 45.7 | -9.6 | -53.76 | -12.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 285-371 | 43.4 | 44.4 | -0.9 | -62.81 | -9.6 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 91-245 | 27.1 | 28.0 | -1.0 | -32.06 | -9.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 93-244 | 27.6 | 27.9 | -0.3 | -30.16 | -8.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 80-68 | 54.1 | 55.8 | -1.7 | +15.71 | 10.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-49 | 25.8 | 29.6 | -3.8 | -1.65 | -2.5 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 10-52 | 16.1 | 29.0 | -12.8 | -20.53 | -33.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 251-235 | 51.6 | 48.3 | 3.3 | +28.36 | 5.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 76-144 | 34.5 | 29.1 | 5.4 | +9.03 | 4.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 118-279 | 29.7 | 29.0 | 0.7 | -34.7 | -8.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 134-196 | 40.6 | 40.7 | -0.1 | +8.36 | 2.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 96-224 | 30.0 | 28.8 | 1.2 | -5.34 | -1.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 115-269 | 29.9 | 29.0 | 0.9 | -29.12 | -7.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 80-153 | 34.3 | 29.1 | 5.3 | +22.12 | 9.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 91-134 | 40.4 | 28.5 | 11.9 | +44.24 | 19.7 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 67-113 | 37.2 | 29.5 | 7.7 | +24.45 | 13.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 131-202 | 39.3 | 40.1 | -0.7 | +2.62 | 0.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 55-120 | 31.4 | 28.0 | 3.4 | +7.41 | 4.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 76-144 | 34.5 | 29.1 | 5.4 | +9.03 | 4.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 98-234 | 29.5 | 28.9 | 0.7 | -12.64 | -3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 86-231 | 27.1 | 27.8 | -0.7 | -25.14 | -7.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 118-279 | 29.7 | 29.0 | 0.7 | -34.7 | -8.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 28-115 | 19.6 | 29.1 | -9.5 | -19.95 | -14.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 26-68 | 27.7 | 32.8 | -5.1 | +10.87 | 11.6 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 48-103 | 31.8 | 30.2 | 1.6 | -4.89 | -3.2 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 54-140 | 27.8 | 29.1 | -1.3 | -23.65 | -12.2 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-37 | 19.6 | 27.5 | -7.9 | -1.8 | -3.9 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 22-65 | 25.3 | 32.7 | -7.4 | +12.96 | 14.9 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 13-26 | 33.3 | 39.0 | -5.7 | -2.48 | -6.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 7-25 | 21.9 | 27.5 | -5.6 | +0.09 | 0.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 22-69 | 24.2 | 33.4 | -9.3 | +8.96 | 9.8 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 78-182 | 30.0 | 30.6 | -0.6 | -45.25 | -17.4 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 34-51 | 40.0 | 32.8 | 7.2 | +2.61 | 3.1 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 65-157 | 29.3 | 29.5 | -0.3 | -33.19 | -15.0 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 173-109 | 61.3 | 66.3 | -4.9 | -20.23 | -7.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-28 | 42.9 | 33.9 | 8.9 | -2.81 | -5.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-37 | 41.3 | 35.4 | 5.9 | -5.59 | -8.9 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 58-148 | 28.2 | 28.8 | -0.7 | -35.82 | -17.4 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 12-14 | 46.2 | 62.1 | -16.0 | -6.83 | -26.3 |  |  | keep collecting (26/30) |
| follow_move+pin_value | moneyline | 6-19 | 24.0 | 38.3 | -14.3 | -3.48 | -13.9 |  |  | keep collecting (25/30) |
| pin_value+rlm_quiet | moneyline | 3-14 | 17.6 | 27.5 | -9.9 | -0.5 | -2.9 |  |  | keep collecting (17/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 27.5 | -10.8 | -7.1 | -59.2 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 58-40 | 59.2 | 49.1 | 10.1 | +9.72 | 9.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 89-81 | 52.4 | 49.4 | 3.0 | -4.76 | -2.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 56-58 | 49.1 | 49.7 | -0.6 | -9.77 | -8.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 126-102 | 55.3 | 49.6 | 5.7 | +5.91 | 2.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-5 | 64.3 | 50.6 | 13.7 | +2.65 | 18.9 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 89-81 | 52.4 | 49.4 | 2.9 | -4.82 | -2.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 343-326 | 51.3 | 49.8 | 1.5 | -14.15 | -2.1 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 331-329 | 50.2 | 50.2 | -0.1 | -26.0 | -3.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 51-39 | 56.7 | 50.6 | 6.1 | +7.54 | 8.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 130-101 | 56.3 | 49.8 | 6.5 | +12.77 | 5.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 94-88 | 51.6 | 50.4 | 1.3 | -2.4 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 342-329 | 51.0 | 49.8 | 1.2 | -17.84 | -2.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 274-276 | 49.8 | 50.0 | -0.2 | -28.15 | -5.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 65-51 | 56.0 | 50.7 | 5.4 | +8.05 | 6.9 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 193-195 | 49.7 | 49.6 | 0.1 | -28.0 | -7.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 92-87 | 51.4 | 50.4 | 1.0 | -3.33 | -1.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 777-772 | 50.2 | 49.7 | 0.4 | -70.95 | -4.6 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 67-51 | 56.8 | 50.7 | 6.1 | +9.88 | 8.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 183-180 | 50.4 | 50.1 | 0.3 | -19.59 | -5.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 61-51 | 54.5 | 50.5 | 3.9 | +4.52 | 4.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 275-277 | 49.8 | 50.0 | -0.2 | -28.24 | -5.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 23-20 | 53.5 | 50.5 | 2.9 | +0.23 | 0.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 51-39 | 56.7 | 50.6 | 6.1 | +7.54 | 8.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 67-51 | 56.8 | 50.7 | 6.1 | +9.88 | 8.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-14 | 58.8 | 50.1 | 8.7 | +3.46 | 10.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 194-196 | 49.7 | 49.7 | 0.1 | -28.23 | -7.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 94-88 | 51.6 | 50.4 | 1.3 | -2.4 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 325-315 | 50.8 | 49.5 | 1.3 | -19.46 | -3.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 52-53 | 49.5 | 50.1 | -0.5 | -5.82 | -5.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 607-592 | 50.6 | 49.5 | 1.2 | -45.22 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 100-82 | 54.9 | 49.1 | 5.9 | +3.66 | 2.0 |  |  | no edge shown yet |
| money_level+money_moving | spread | 605-588 | 50.7 | 49.5 | 1.2 | -42.97 | -3.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 255-263 | 49.2 | 49.8 | -0.5 | -32.72 | -6.3 |  |  | no edge shown yet |
| money_level+pin_value | spread | 201-195 | 50.8 | 49.4 | 1.4 | -21.48 | -5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 24-21 | 53.3 | 50.5 | 2.8 | -0.4 | -0.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 99-108 | 47.8 | 50.6 | -2.8 | -17.54 | -8.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 86-86 | 50.0 | 50.1 | -0.1 | -8.51 | -4.9 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 160-176 | 47.6 | 50.5 | -2.9 | -31.56 | -9.4 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 73-56 | 56.6 | 50.5 | 6.1 | +8.03 | 6.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 156-172 | 47.6 | 50.5 | -2.9 | -31.23 | -9.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 143-136 | 51.3 | 50.9 | 0.3 | -3.29 | -1.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 29-17 | 63.0 | 51.1 | 11.9 | +9.47 | 20.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 51-41 | 55.4 | 51.0 | 4.5 | +5.69 | 6.2 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 36-23 | 61.0 | 50.3 | 10.8 | +9.52 | 16.1 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 81-91 | 47.1 | 50.8 | -3.7 | -17.41 | -10.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 36-49 | 42.4 | 50.5 | -8.1 | -16.55 | -19.5 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 33-30 | 52.4 | 50.8 | 1.5 | -0.14 | -0.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 39-47 | 45.3 | 51.0 | -5.6 | -10.95 | -12.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 52-40 | 56.5 | 51.0 | 5.6 | +7.56 | 8.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 79-76 | 51.0 | 51.1 | -0.1 | -2.57 | -1.7 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 18-10 | 64.3 | 51.4 | 12.9 | +6.58 | 23.5 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | spread | 8-7 | 53.3 | 51.0 | 2.3 | -0.11 | -0.7 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | spread | 19-19 | 50.0 | 50.9 | -0.9 | -2.28 | -6.0 |  |  | no edge shown yet |
| follow_move+money_delta | total | 199-188 | 51.4 | 49.8 | 1.6 | -5.84 | -1.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 450-463 | 49.3 | 50.1 | -0.8 | -55.73 | -6.1 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 446-452 | 49.7 | 50.1 | -0.4 | -48.23 | -5.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 803-828 | 49.2 | 49.9 | -0.7 | -95.69 | -5.9 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 130-120 | 52.0 | 50.2 | 1.8 | -5.12 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 71-58 | 55.0 | 50.1 | 4.9 | +5.14 | 4.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 135-114 | 54.2 | 50.1 | 4.1 | +6.03 | 2.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 486-501 | 49.2 | 49.9 | -0.7 | -57.81 | -5.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 497-504 | 49.7 | 49.9 | -0.3 | -50.78 | -5.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 277-269 | 50.7 | 50.1 | 0.6 | -18.63 | -3.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 249-217 | 53.4 | 50.2 | 3.2 | +4.72 | 1.0 |  |  | no edge shown yet |
| pin_move+pin_value | total | 225-199 | 53.1 | 50.0 | 3.0 | +3.27 | 0.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 287-307 | 48.3 | 49.8 | -1.5 | -42.68 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 323-335 | 49.1 | 49.9 | -0.8 | -40.41 | -6.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | total | 189-197 | 49.0 | 49.8 | -0.8 | -23.2 | -6.0 |  |  | no edge shown yet |
| money_delta+money_moving | total | 268-256 | 51.1 | 49.8 | 1.3 | -10.48 | -2.0 |  |  | no edge shown yet |
| follow_move+money_level | total | 396-384 | 50.8 | 50.1 | 0.7 | -25.8 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 200-166 | 54.6 | 50.0 | 4.6 | +13.87 | 3.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 199-188 | 51.4 | 50.0 | 1.4 | -8.88 | -2.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 204-192 | 51.5 | 50.0 | 1.5 | -8.41 | -2.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 111-92 | 54.7 | 50.1 | 4.6 | +7.05 | 3.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 115-93 | 55.3 | 50.1 | 5.2 | +9.62 | 4.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 93-68 | 57.8 | 50.1 | 7.6 | +14.62 | 9.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 41-21 | 66.1 | 49.9 | 16.2 | +15.65 | 25.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 27-18 | 60.0 | 49.8 | 10.2 | +6.37 | 14.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 83-96 | 46.4 | 49.7 | -3.4 | -19.71 | -11.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | total | 268-253 | 51.4 | 49.8 | 1.6 | -7.48 | -1.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 183-191 | 48.9 | 49.8 | -0.8 | -22.65 | -6.1 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 103-96 | 51.8 | 49.9 | 1.9 | -2.17 | -1.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 137-129 | 51.5 | 49.8 | 1.7 | -3.64 | -1.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 325-338 | 49.0 | 49.9 | -0.9 | -41.5 | -6.3 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 394-397 | 49.8 | 50.0 | -0.2 | -37.75 | -4.8 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 64-63 | 50.4 | 49.8 | 0.6 | -4.56 | -3.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-13 | 61.8 | 49.9 | 11.8 | +5.81 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 35-14 | 71.4 | 50.0 | 21.5 | +17.25 | 35.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 155-133 | 53.8 | 49.8 | 4.0 | +9.58 | 3.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 291-251 | 53.7 | 49.8 | 3.9 | +15.84 | 2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 57-42 | 57.6 | 49.8 | 7.8 | +10.32 | 10.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 101-77 | 56.7 | 49.9 | 6.9 | +14.99 | 8.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 178-151 | 54.1 | 49.8 | 4.3 | +12.47 | 3.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 282-245 | 53.5 | 49.8 | 3.7 | +13.62 | 2.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 183-156 | 54.0 | 49.8 | 4.2 | +12.06 | 3.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 166-139 | 54.4 | 49.8 | 4.6 | +13.43 | 4.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 64-47 | 57.7 | 49.8 | 7.9 | +11.04 | 9.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 155-133 | 53.8 | 49.8 | 4.0 | +9.58 | 3.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 183-156 | 54.0 | 49.8 | 4.2 | +12.06 | 3.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 69-47 | 59.5 | 49.8 | 9.6 | +15.49 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 291-251 | 53.7 | 49.8 | 3.9 | +15.84 | 2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 97-81 | 54.5 | 49.8 | 4.7 | +8.08 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 156-128 | 54.9 | 49.8 | 5.1 | +14.96 | 5.3 |  |  | no edge shown yet |
| money_delta+pin_value | total | 86-61 | 58.5 | 49.9 | 8.6 | +16.84 | 11.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 136-152 | 47.2 | 49.8 | -2.6 | -26.78 | -9.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | total | 82-85 | 49.1 | 49.8 | -0.7 | -9.61 | -5.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 158-159 | 49.8 | 49.7 | 0.1 | -13.56 | -4.3 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 360-535 | 40.2 | -1.0 | -9.3 |  |
| rlm_quiet | close | 3k+ bets | 160-218 | 42.3 | 0.9 | -6.1 |  |
| rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.5 | -1.1 |  |
| rlm_quiet | close | pin $1-2k | 186-259 | 41.8 | -1.9 | -8.5 |  |
| rlm_quiet | close | pin $2k+ | 175-227 | 43.5 | 6.6 | 4.0 |  |
| rlm_quiet | close | pin limit <$1k | 103-93 | 52.6 | 3.0 | 1.0 |  |
| pin_move | close | 1-3k bets | 815-780 | 51.1 | 1.9 | -0.5 |  |
| pin_move | close | 3k+ bets | 346-391 | 46.9 | -3.0 | -8.5 |  |
| pin_move | close | <1k bets | 162-158 | 50.6 | 0.5 | 2.2 |  |
| pin_move | close | pin $1-2k | 614-611 | 50.1 | 0.2 | -1.9 |  |
| pin_move | close | pin $2k+ | 499-519 | 49.0 | 0.1 | -3.7 |  |
| pin_move | close | pin limit <$1k | 210-202 | 51.0 | 1.1 | -1.5 |  |
| money_delta | close | 1-3k bets | 468-584 | 44.5 | 0.5 | -6.8 |  |
| money_delta | close | 3k+ bets | 213-272 | 43.9 | 0.7 | -2.4 |  |
| money_delta | close | <1k bets | 88-133 | 39.8 | -2.7 | -5.8 |  |
| money_delta | close | pin $1-2k | 278-301 | 48.0 | 2.5 | 0.9 |  |
| money_delta | close | pin $2k+ | 207-291 | 41.6 | 1.3 | -6.3 |  |
| money_delta | close | pin limit <$1k | 114-104 | 52.3 | 2.8 | 2.3 |  |
| pin_rlm | close | 1-3k bets | 216-258 | 45.6 | 4.3 | 3.3 |  |
| pin_rlm | close | 3k+ bets | 88-132 | 40.0 | -0.9 | -9.9 |  |
| pin_rlm | close | <1k bets | 44-51 | 46.3 | 5.3 | 16.3 |  |
| pin_rlm | close | pin $1-2k | 155-185 | 45.6 | 2.0 | 2.4 |  |
| pin_rlm | close | pin $2k+ | 111-193 | 36.5 | 2.0 | -6.6 |  |
| pin_rlm | close | pin limit <$1k | 82-63 | 56.6 | 7.4 | 14.7 |  |
| follow_move | close | 1-3k bets | 1318-1237 | 51.6 | 1.4 | -4.4 |  |
| follow_move | close | 3k+ bets | 528-531 | 49.9 | -0.9 | -6.4 |  |
| follow_move | close | <1k bets | 308-272 | 53.1 | 1.6 | -4.5 |  |
| follow_move | close | pin $1-2k | 685-701 | 49.4 | -0.9 | -6.4 |  |
| follow_move | close | pin $2k+ | 620-538 | 53.5 | 2.9 | 0.3 |  |
| follow_move | close | pin limit <$1k | 260-241 | 51.9 | 1.9 | -1.0 |  |
| rlm_ratio | close | 1-3k bets | 317-389 | 44.9 | 2.2 | -2.7 |  |
| rlm_ratio | close | 3k+ bets | 119-159 | 42.8 | 0.5 | -6.4 |  |
| rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.7 | 11.5 |  |
| rlm_ratio | close | pin $1-2k | 187-200 | 48.3 | 3.6 | 3.3 |  |
| rlm_ratio | close | pin $2k+ | 109-159 | 40.7 | 4.4 | -2.9 |  |
| rlm_ratio | close | pin limit <$1k | 101-77 | 56.7 | 7.3 | 9.2 |  |
| money_level | close | 1-3k bets | 1734-1238 | 58.3 | 2.6 | -2.1 |  |
| money_level | close | 3k+ bets | 677-580 | 53.9 | -1.5 | -6.6 |  |
| money_level | close | <1k bets | 376-283 | 57.1 | 0.7 | -8.1 |  |
| money_level | close | pin $1-2k | 830-739 | 52.9 | -0.9 | -6.4 |  |
| money_level | close | pin $2k+ | 775-604 | 56.2 | -1.7 | -6.8 |  |
| money_level | close | pin limit <$1k | 288-288 | 50.0 | -0.3 | -5.2 |  |
| sharp_gap | close | 1-3k bets | 1351-1485 | 47.6 | -0.2 | -7.1 |  |
| sharp_gap | close | 3k+ bets | 553-667 | 45.3 | -2.1 | -7.4 |  |
| sharp_gap | close | <1k bets | 301-320 | 48.5 | 0.0 | -6.2 |  |
| sharp_gap | close | pin $1-2k | 706-796 | 47.0 | -1.2 | -6.1 |  |
| sharp_gap | close | pin $2k+ | 595-734 | 44.8 | -1.3 | -7.2 |  |
| sharp_gap | close | pin limit <$1k | 281-270 | 51.0 | 1.3 | -0.7 |  |
| money_moving | close | 1-3k bets | 1363-1480 | 47.9 | -0.1 | -6.9 |  |
| money_moving | close | 3k+ bets | 556-668 | 45.4 | -2.5 | -8.5 |  |
| money_moving | close | <1k bets | 299-318 | 48.5 | 0.2 | -5.1 |  |
| money_moving | close | pin $1-2k | 708-799 | 47.0 | -1.5 | -6.3 |  |
| money_moving | close | pin $2k+ | 606-724 | 45.6 | -0.6 | -6.1 |  |
| money_moving | close | pin limit <$1k | 277-280 | 49.7 | 0.0 | -3.2 |  |
| pin_value | close | 1-3k bets | 590-546 | 51.9 | 3.4 | 3.3 |  |
| pin_value | close | 3k+ bets | 216-246 | 46.8 | -2.4 | -9.9 |  |
| pin_value | close | <1k bets | 125-107 | 53.9 | 5.5 | 9.6 |  |
| pin_value | close | pin $1-2k | 444-443 | 50.1 | 1.2 | -1.5 |  |
| pin_value | close | pin $2k+ | 264-292 | 47.5 | -0.0 | -2.2 |  |
| pin_value | close | pin limit <$1k | 225-165 | 57.7 | 7.7 | 10.5 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 494-502 | 49.6 | -1.1 | -8.5 |  |
| consensus_gap | close | 3k+ bets | 225-209 | 51.8 | -0.7 | 1.0 |  |
| consensus_gap | close | <1k bets | 106-134 | 44.2 | -4.6 | -15.0 |  |
| consensus_gap | close | pin $1-2k | 250-229 | 52.2 | 1.2 | 4.1 |  |
| consensus_gap | close | pin $2k+ | 256-227 | 53.0 | -1.5 | -1.4 |  |
| consensus_gap | close | pin limit <$1k | 87-75 | 53.7 | 3.7 | 3.6 |  |
| consensus_gap+follow_move | close | 1-3k bets | 171-150 | 53.3 | 1.6 | -2.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 340-192 | 63.9 | 3.8 | 3.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 214-255 | 45.6 | -2.1 | -7.8 |  |
| consensus_gap+pin_move | close | 1-3k bets | 125-106 | 54.1 | 3.4 | 7.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 179-180 | 49.9 | 3.0 | 2.3 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 214-260 | 45.1 | -2.1 | -8.3 |  |
| follow_move+money_level | close | 1-3k bets | 786-543 | 59.1 | 3.1 | -1.6 |  |
| follow_move+money_moving | close | 1-3k bets | 708-733 | 49.1 | 0.8 | -4.5 |  |
| follow_move+pin_move | close | 1-3k bets | 594-573 | 50.9 | 1.6 | -1.9 |  |
| follow_move+pin_value | close | 1-3k bets | 212-173 | 55.1 | 5.7 | 6.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 710-736 | 49.1 | 0.9 | -4.3 |  |
| money_level+money_moving | close | 1-3k bets | 927-764 | 54.8 | 2.0 | -2.3 |  |
| money_level+pin_move | close | 1-3k bets | 448-377 | 54.3 | 1.5 | -1.3 |  |
| money_level+pin_value | close | 1-3k bets | 301-246 | 55.0 | 5.0 | 3.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 911-759 | 54.6 | 1.9 | -2.3 |  |
| money_moving+pin_move | close | 1-3k bets | 468-473 | 49.7 | 1.9 | -0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 264-268 | 49.6 | 1.7 | -0.1 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1312-1436 | 47.7 | -0.2 | -6.7 |  |
| pin_move+pin_value | close | 1-3k bets | 268-237 | 53.1 | 3.5 | 1.9 |  |
| pin_move+sharp_gap | close | 1-3k bets | 471-478 | 49.6 | 1.9 | -0.8 |  |
| pin_value+sharp_gap | close | 1-3k bets | 269-277 | 49.3 | 1.3 | -0.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 360-535 | 40.2 | -1.0 | -9.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 195-304 | 39.1 | -1.6 | -9.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 49-95 | 34.0 | -4.3 | -16.6 |  |
| follow_move+money_delta | close | 1-3k bets | 242-285 | 45.9 | 1.2 | -7.2 |  |
| money_delta+money_level | close | 1-3k bets | 147-134 | 52.3 | 4.6 | 5.3 |  |
| money_delta+money_moving | close | 1-3k bets | 343-477 | 41.8 | -0.6 | -9.7 |  |
| money_delta+pin_value | close | 1-3k bets | 104-88 | 54.2 | 7.2 | 11.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 341-473 | 41.9 | -0.6 | -9.5 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 171-186 | 47.9 | 2.6 | -2.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 32-47 | 40.5 | 2.2 | 5.2 |  |
| money_level+pin_rlm | close | 1-3k bets | 76-54 | 58.5 | 11.3 | 13.1 |  |
| pin_move+pin_rlm | close | 1-3k bets | 205-211 | 49.3 | 6.3 | 6.8 |  |
| pin_rlm+pin_value | close | 1-3k bets | 61-56 | 52.1 | 6.4 | 12.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 216-258 | 45.6 | 4.3 | 3.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 113-148 | 43.3 | 2.3 | -5.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 211-250 | 45.8 | 4.4 | 4.0 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 37-50 | 42.5 | 3.1 | 0.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 317-389 | 44.9 | 2.2 | -2.7 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 161-210 | 43.4 | 0.7 | -10.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 122-105 | 53.7 | 5.7 | 4.1 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 309-378 | 45.0 | 2.2 | -2.3 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 182-178 | 50.6 | 6.7 | 6.5 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 60-44 | 57.7 | 9.7 | 10.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 317-389 | 44.9 | 2.2 | -2.7 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 27-64 | 29.7 | -6.8 | -23.5 |  |
| follow_move+pin_rlm | close | 1-3k bets | 170-188 | 47.5 | 5.1 | 1.8 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 190-300 | 38.8 | -1.7 | -10.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 180-219 | 45.1 | 2.2 | -2.5 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 89-132 | 40.3 | 1.0 | -6.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 170-188 | 47.5 | 5.1 | 1.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 161-259 | 38.3 | -1.0 | -8.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 108-178 | 37.8 | -3.5 | -19.6 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 50-57 | 46.7 | -0.4 | -0.9 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.3 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 89-66 | 57.4 | 1.6 | 1.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 97-116 | 45.5 | -3.9 | 2.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 67-57 | 54.0 | -0.4 | -0.7 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -2.2 | -11.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 77-72 | 51.7 | 3.7 | 3.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 13-13 | 50.0 | 8.4 | 12.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 97-116 | 45.5 | -3.1 | 4.6 |  |
| follow_move+money_moving | close | 3k+ bets | 267-328 | 44.9 | -3.7 | -12.1 |  |
| follow_move+pin_move | close | 3k+ bets | 272-278 | 49.5 | -0.6 | -3.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 78-93 | 45.6 | 3.5 | 1.5 |  |
| follow_move+pin_value | close | 3k+ bets | 82-87 | 48.5 | -1.2 | -8.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 119-159 | 42.8 | 0.5 | -6.4 |  |
| follow_move+sharp_gap | close | 3k+ bets | 265-328 | 44.7 | -3.3 | -11.1 |  |
| money_moving+pin_move | close | 3k+ bets | 180-242 | 42.7 | -5.7 | -14.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 84-125 | 40.2 | -0.5 | -9.0 |  |
| money_moving+pin_value | close | 3k+ bets | 100-136 | 42.4 | -6.2 | -15.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 113-153 | 42.5 | 0.1 | -7.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 532-642 | 45.3 | -2.3 | -7.8 |  |
| pin_move+pin_rlm | close | 3k+ bets | 83-110 | 43.0 | 0.3 | -3.8 |  |
| pin_move+pin_value | close | 3k+ bets | 99-120 | 45.2 | -4.4 | -14.7 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 78-92 | 45.9 | 2.3 | 0.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 177-246 | 41.8 | -6.1 | -15.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 22-30 | 42.3 | -4.9 | -19.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 78-93 | 45.6 | 3.5 | 1.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 88-132 | 40.0 | -0.9 | -9.9 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 22-24 | 47.8 | -0.7 | -9.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 102-137 | 42.7 | -6.0 | -15.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 119-159 | 42.8 | 0.5 | -6.4 |  |
| follow_move+money_delta | close | 3k+ bets | 91-134 | 40.4 | -2.9 | -12.3 |  |
| money_level+money_moving | close | 3k+ bets | 345-354 | 49.4 | -3.4 | -9.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 336-348 | 49.1 | -3.1 | -9.2 |  |
| follow_move+money_level | close | 3k+ bets | 294-252 | 53.8 | -2.6 | -8.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-39 | 48.0 | 1.6 | -3.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 141-112 | 55.7 | -4.2 | -8.5 |  |
| money_level+pin_move | close | 3k+ bets | 174-180 | 49.2 | -5.2 | -12.0 |  |
| money_level+pin_value | close | 3k+ bets | 108-126 | 46.2 | -4.3 | -13.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | 3.0 | -4.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 160-218 | 42.3 | 0.9 | -6.1 |  |
| money_delta+money_moving | close | 3k+ bets | 160-217 | 42.4 | 0.2 | -2.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 71-107 | 39.9 | -0.1 | -7.9 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 89-131 | 40.5 | -0.7 | -9.7 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 85-129 | 39.7 | -1.6 | -11.3 |  |
| consensus_gap+money_delta | close | 3k+ bets | 33-36 | 47.8 | 8.6 | 31.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 47-77 | 37.9 | -2.4 | -11.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 156-210 | 42.6 | 0.5 | -1.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 90-110 | 45.0 | 2.5 | 0.7 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 44-65 | 40.4 | 0.3 | -4.4 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 23-31 | 42.6 | -6.3 | -19.1 |  |
| money_delta+money_level | close | 3k+ bets | 58-68 | 46.0 | 0.2 | -7.7 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-24 | 51.0 | 6.8 | 5.4 |  |
| money_delta+pin_value | close | 3k+ bets | 46-53 | 46.5 | -0.6 | -8.4 |  |
| money_delta+pin_move | close | 3k+ bets | 73-98 | 42.7 | -2.4 | -7.4 |  |
| money_delta+pin_rlm | close | 3k+ bets | 51-68 | 42.9 | 2.3 | 0.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 62-80 | 43.7 | 2.0 | -0.9 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 196-169 | 53.7 | 0.2 | -9.4 |  |
| money_level+sharp_gap | close | <1k bets | 201-171 | 54.0 | 0.3 | -9.6 |  |
| money_moving+sharp_gap | close | <1k bets | 292-314 | 48.2 | -0.0 | -5.6 |  |
| consensus_gap+money_level | close | <1k bets | 68-51 | 57.1 | -3.0 | -15.4 |  |
| consensus_gap+money_moving | close | <1k bets | 44-64 | 40.7 | -6.9 | -16.4 |  |
| consensus_gap+pin_move | close | <1k bets | 15-21 | 41.7 | -11.7 | -16.8 |  |
| consensus_gap+pin_value | close | <1k bets | 30-32 | 48.4 | 2.6 | 13.2 |  |
| consensus_gap+sharp_gap | close | <1k bets | 44-66 | 40.0 | -7.2 | -17.6 |  |
| money_level+pin_move | close | <1k bets | 83-81 | 50.6 | -3.2 | -9.3 |  |
| money_level+pin_value | close | <1k bets | 53-53 | 50.0 | -0.3 | -6.2 |  |
| money_moving+pin_move | close | <1k bets | 83-89 | 48.3 | 0.5 | 6.3 |  |
| money_moving+pin_value | close | <1k bets | 50-43 | 53.8 | 5.9 | 15.8 |  |
| pin_move+pin_value | close | <1k bets | 54-47 | 53.5 | 3.9 | 4.7 |  |
| pin_move+sharp_gap | close | <1k bets | 83-90 | 48.0 | -0.0 | 3.8 |  |
| pin_value+sharp_gap | close | <1k bets | 49-42 | 53.8 | 5.8 | 16.2 |  |
| follow_move+money_delta | close | <1k bets | 43-59 | 42.2 | -0.9 | -2.7 |  |
| follow_move+money_moving | close | <1k bets | 149-137 | 52.1 | 3.0 | 1.5 |  |
| follow_move+pin_move | close | <1k bets | 110-107 | 50.7 | 0.4 | 3.9 |  |
| follow_move+sharp_gap | close | <1k bets | 149-137 | 52.1 | 2.6 | -0.2 |  |
| money_delta+money_moving | close | <1k bets | 63-104 | 37.7 | -2.9 | -4.0 |  |
| money_delta+pin_move | close | <1k bets | 22-39 | 36.1 | -7.9 | -8.8 |  |
| money_delta+sharp_gap | close | <1k bets | 63-104 | 37.7 | -2.9 | -4.0 |  |
| follow_move+rlm_quiet | close | <1k bets | 84-107 | 44.0 | 2.5 | -1.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.7 | 11.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-36 | 41.0 | 1.0 | 5.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 34-44 | 43.6 | 2.2 | 5.3 |  |
| money_moving+rlm_quiet | close | <1k bets | 51-47 | 52.0 | 10.9 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 67-70 | 48.9 | 6.7 | 11.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 41-41 | 50.0 | 10.0 | 24.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-47 | 51.0 | 9.6 | 22.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 67-70 | 48.9 | 6.7 | 11.5 |  |
| follow_move+money_level | close | <1k bets | 173-111 | 60.9 | 2.7 | -4.9 |  |
| consensus_gap+money_delta | close | <1k bets | 11-26 | 29.7 | -5.5 | -6.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.9 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 20-35 | 36.4 | -3.2 | -1.1 |  |
| money_moving+pin_rlm | close | <1k bets | 44-51 | 46.3 | 5.3 | 16.3 |  |
| pin_rlm+sharp_gap | close | <1k bets | 44-51 | 46.3 | 5.3 | 16.3 |  |
| money_delta+pin_value | close | <1k bets | 18-13 | 58.1 | 11.5 | 33.2 |  |
| consensus_gap+follow_move | close | <1k bets | 29-27 | 51.8 | -3.9 | -19.4 |  |
| follow_move+pin_rlm | close | <1k bets | 34-35 | 49.3 | 7.0 | 24.7 |  |
| follow_move+pin_value | close | <1k bets | 42-25 | 62.7 | 13.3 | 19.1 |  |
| pin_move+pin_rlm | close | <1k bets | 42-39 | 51.9 | 8.5 | 28.5 |  |
| pin_move+rlm_quiet | close | <1k bets | 36-33 | 52.2 | 8.0 | 34.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 34-33 | 50.7 | 6.7 | 27.8 |  |
| pin_rlm+pin_value | close | <1k bets | 11-6 | 64.7 | 19.1 | 43.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-18 | 55.0 | 15.2 | 56.2 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 34-35 | 49.3 | 7.0 | 24.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 13-8 | 61.9 | 12.2 | 18.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 25.6 | 43.4 |  |
| money_delta+money_level | close | <1k bets | 18-31 | 36.7 | -7.5 | -27.3 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.6 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-23 | 47.7 | 2.8 | -6.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.3 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.2 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 95-78 | 54.9 | 1.7 | -0.3 |  |
| consensus_gap+money_moving | close | pin $1-2k | 110-115 | 48.9 | -0.0 | 5.6 |  |
| consensus_gap+pin_move | close | pin $1-2k | 94-85 | 52.5 | 0.2 | 5.2 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-24 | 46.7 | 5.2 | 23.4 |  |
| consensus_gap+pin_value | close | pin $1-2k | 135-135 | 50.0 | 2.6 | 1.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.2 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 109-113 | 49.1 | 0.9 | 7.0 |  |
| follow_move+money_moving | close | pin $1-2k | 388-425 | 47.7 | -1.1 | -5.7 |  |
| follow_move+pin_move | close | pin $1-2k | 443-461 | 49.0 | -0.9 | -4.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 131-145 | 47.5 | 2.7 | 3.9 |  |
| follow_move+pin_value | close | pin $1-2k | 161-156 | 50.8 | 1.1 | -4.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 187-200 | 48.3 | 3.6 | 3.3 |  |
| follow_move+sharp_gap | close | pin $1-2k | 390-424 | 47.9 | -0.9 | -5.3 |  |
| money_moving+pin_move | close | pin $1-2k | 342-377 | 47.6 | -1.2 | -3.6 |  |
| money_moving+pin_rlm | close | pin $1-2k | 150-176 | 46.0 | 2.0 | 3.5 |  |
| money_moving+pin_value | close | pin $1-2k | 187-214 | 46.6 | -1.8 | -7.6 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 183-192 | 48.8 | 3.7 | 4.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 685-773 | 47.0 | -1.3 | -5.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 152-163 | 48.3 | 3.4 | 7.3 |  |
| pin_move+pin_value | close | pin $1-2k | 196-206 | 48.8 | -1.0 | -6.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 143-144 | 49.8 | 4.0 | 7.7 |  |
| pin_move+sharp_gap | close | pin $1-2k | 345-382 | 47.5 | -1.1 | -3.8 |  |
| pin_rlm+pin_value | close | pin $1-2k | 40-47 | 46.0 | -1.9 | -8.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 131-145 | 47.5 | 2.7 | 3.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 155-185 | 45.6 | 2.0 | 2.4 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 42-40 | 51.2 | 2.2 | -2.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 189-212 | 47.1 | -1.3 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 187-200 | 48.3 | 3.6 | 3.3 |  |
| follow_move+money_level | close | pin $1-2k | 402-348 | 53.6 | -0.5 | -5.8 |  |
| money_level+rlm_ratio | close | pin $1-2k | 72-61 | 54.1 | 6.6 | 5.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 444-455 | 49.4 | -2.0 | -8.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-22 | 37.1 | -4.6 | -17.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 186-259 | 41.8 | -1.9 | -8.5 |  |
| money_level+money_moving | close | pin $1-2k | 448-458 | 49.4 | -2.2 | -8.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 155-117 | 57.0 | 0.2 | -2.9 |  |
| money_level+pin_value | close | pin $1-2k | 222-205 | 52.0 | 1.9 | -2.8 |  |
| money_level+pin_move | close | pin $1-2k | 331-315 | 51.2 | -1.4 | -6.5 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 112-143 | 43.9 | 0.3 | 0.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 128-160 | 44.4 | -0.7 | -0.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 68-97 | 41.2 | -2.1 | -0.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 91-123 | 42.5 | -0.2 | -0.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 111-145 | 43.4 | -0.2 | -1.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 51-46 | 52.6 | 6.5 | 3.1 |  |
| follow_move+money_delta | close | pin $1-2k | 144-164 | 46.8 | 1.2 | -4.1 |  |
| money_delta+money_moving | close | pin $1-2k | 200-243 | 45.1 | 1.0 | -1.9 |  |
| money_delta+pin_move | close | pin $1-2k | 134-140 | 48.9 | 2.5 | 1.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 88-106 | 45.4 | 2.4 | -0.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 99-114 | 46.5 | 2.4 | -1.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 198-239 | 45.3 | 1.2 | -1.5 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 85-79 | 51.8 | 4.2 | 0.8 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-34 | 49.3 | 8.0 | 30.9 |  |
| money_delta+pin_value | close | pin $1-2k | 85-77 | 52.5 | 4.4 | 5.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 60-98 | 38.0 | -4.8 | -16.2 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 35-58 | 37.6 | -11.1 | -27.7 |  |
| consensus_gap+follow_move | close | pin $2k+ | 86-60 | 58.9 | 1.1 | -2.8 |  |
| consensus_gap+money_delta | close | pin $2k+ | 21-48 | 30.4 | -4.8 | -30.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 173-114 | 60.3 | -4.4 | -7.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 92-134 | 40.7 | -7.5 | -10.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 80-73 | 52.3 | -0.7 | -3.9 |  |
| consensus_gap+pin_value | close | pin $2k+ | 87-93 | 48.3 | 3.5 | 6.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.6 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 92-138 | 40.0 | -8.1 | -10.6 |  |
| follow_move+money_delta | close | pin $2k+ | 87-120 | 42.0 | 2.0 | -6.3 |  |
| follow_move+money_level | close | pin $2k+ | 345-229 | 60.1 | 0.4 | -2.9 |  |
| follow_move+money_moving | close | pin $2k+ | 284-310 | 47.8 | 1.2 | -4.0 |  |
| follow_move+pin_move | close | pin $2k+ | 388-357 | 52.1 | 2.9 | 1.9 |  |
| follow_move+pin_value | close | pin $2k+ | 80-71 | 53.0 | 4.6 | 6.3 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 109-159 | 40.7 | 4.4 | -2.9 |  |
| follow_move+sharp_gap | close | pin $2k+ | 278-312 | 47.1 | 0.7 | -4.7 |  |
| money_delta+money_level | close | pin $2k+ | 56-54 | 50.9 | 6.2 | 3.0 |  |
| money_delta+money_moving | close | pin $2k+ | 150-233 | 39.2 | 1.2 | -7.0 |  |
| money_delta+pin_move | close | pin $2k+ | 80-128 | 38.5 | -2.6 | -13.6 |  |
| money_delta+pin_value | close | pin $2k+ | 46-60 | 43.4 | -0.5 | -5.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 52-85 | 38.0 | 1.8 | -8.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 148-230 | 39.2 | 1.1 | -6.9 |  |
| money_level+money_moving | close | pin $2k+ | 405-384 | 51.3 | -1.8 | -6.7 |  |
| money_level+pin_move | close | pin $2k+ | 258-214 | 54.7 | -1.3 | -4.8 |  |
| money_level+pin_value | close | pin $2k+ | 119-129 | 48.0 | -2.2 | -10.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 37-37 | 50.0 | 5.0 | 0.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 399-389 | 50.6 | -2.3 | -7.3 |  |
| money_moving+pin_move | close | pin $2k+ | 254-299 | 45.9 | -0.1 | -5.7 |  |
| money_moving+pin_value | close | pin $2k+ | 128-159 | 44.6 | -1.9 | -4.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 109-157 | 41.0 | 4.7 | -2.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 587-716 | 45.0 | -1.0 | -6.5 |  |
| pin_move+pin_value | close | pin $2k+ | 120-123 | 49.4 | 0.6 | -5.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 87-108 | 44.6 | 7.1 | 6.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 250-303 | 45.2 | -0.8 | -6.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 14-17 | 45.2 | 1.5 | -12.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 128-163 | 44.0 | -2.6 | -5.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 109-159 | 40.7 | 4.4 | -2.9 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-42 | 25.0 | -8.6 | -32.0 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-23 | 34.3 | 0.1 | -26.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 88-122 | 41.9 | 6.7 | 3.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 175-227 | 43.5 | 6.6 | 4.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 111-190 | 36.9 | 2.5 | -5.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 84-130 | 39.3 | 5.2 | -2.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 97-134 | 42.0 | 5.6 | 2.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 125-151 | 45.3 | 7.1 | 7.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 54-93 | 36.7 | 5.0 | 0.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 88-122 | 41.9 | 6.7 | 3.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 111-193 | 36.5 | 2.0 | -6.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 64-110 | 36.8 | 4.9 | -2.6 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 83-131 | 38.8 | 4.5 | -3.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 55-109 | 33.5 | -0.6 | -13.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 36-26 | 58.1 | 14.5 | 16.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 20-31 | 39.2 | -0.9 | -5.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 49-80 | 38.0 | 1.8 | -8.9 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 17-21 | 44.7 | 1.2 | 11.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 62-65 | 48.8 | -0.6 | -6.2 |  |
| money_level+money_moving | close | pin limit <$1k | 149-156 | 48.9 | -1.2 | -6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 145-148 | 49.5 | -0.5 | -5.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 262-255 | 50.7 | 1.0 | -1.2 |  |
| consensus_gap+money_level | close | pin limit <$1k | 46-45 | 50.5 | 0.0 | -6.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 33-26 | 55.9 | 6.7 | 13.1 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 65-56 | 53.7 | 4.1 | 5.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 161-157 | 50.6 | 0.9 | -2.9 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 168-158 | 51.5 | 1.8 | -1.2 |  |
| money_level+pin_move | close | pin limit <$1k | 116-112 | 50.9 | 0.7 | -3.2 |  |
| money_level+pin_value | close | pin limit <$1k | 121-92 | 56.8 | 6.6 | 7.4 |  |
| pin_move+pin_value | close | pin limit <$1k | 105-76 | 58.0 | 8.0 | 12.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 37-20 | 64.9 | 15.1 | 21.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 42-40 | 51.2 | 2.1 | 2.5 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 45-43 | 51.1 | 1.9 | 2.0 |  |
| follow_move+money_level | close | pin limit <$1k | 131-127 | 50.8 | 0.4 | -3.7 |  |
| follow_move+pin_move | close | pin limit <$1k | 145-143 | 50.3 | 0.5 | -3.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 95-59 | 61.7 | 11.6 | 17.1 |  |
| money_moving+pin_move | close | pin limit <$1k | 135-131 | 50.8 | 1.0 | -1.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 99-75 | 56.9 | 7.0 | 10.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 136-132 | 50.7 | 1.0 | -1.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 103-82 | 55.7 | 5.8 | 8.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 103-93 | 52.6 | 3.0 | 1.0 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 69-57 | 54.8 | 5.3 | 5.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 93-88 | 51.4 | 1.9 | 1.0 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 16-11 | 59.3 | 11.1 | 29.1 |  |
| money_delta+money_level | close | pin limit <$1k | 32-34 | 48.5 | -1.3 | -7.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 37-17 | 68.5 | 19.0 | 38.6 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 91-86 | 51.4 | 2.0 | 1.1 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 52-55 | 48.6 | -0.6 | -2.7 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-5 | 70.6 | 23.3 | 60.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 41-36 | 53.2 | 4.3 | 8.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 78-60 | 56.5 | 7.4 | 14.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 81-63 | 56.2 | 6.9 | 11.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 34-14 | 70.8 | 21.5 | 44.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 82-63 | 56.6 | 7.4 | 14.7 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 11-4 | 73.3 | 25.0 | 40.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 34-17 | 66.7 | 16.9 | 27.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 30-29 | 50.8 | 1.8 | -2.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 53-51 | 51.0 | 1.6 | -2.0 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 63-49 | 56.2 | 6.8 | 8.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 101-77 | 56.7 | 7.3 | 9.2 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 51-45 | 53.1 | 3.8 | 2.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 62-55 | 53.0 | 3.6 | 1.9 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 94-73 | 56.3 | 6.9 | 8.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 64-51 | 55.7 | 6.2 | 6.9 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 33-25 | 56.9 | 7.9 | 9.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 63-49 | 56.2 | 6.8 | 8.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 60-45 | 57.1 | 7.8 | 9.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 101-77 | 56.7 | 7.3 | 9.2 |  |
| money_level+pin_rlm | close | pin limit <$1k | 27-21 | 56.2 | 6.5 | 7.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 34-27 | 55.7 | 6.3 | 7.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 35-14 | 71.4 | 21.6 | 36.6 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-6 | 66.7 | 18.0 | 27.4 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.3 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 5-11 | 31.2 | -10.0 | -14.9 | 0.06 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.7 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 68-86 | 44.2 | 7.5 | 17.1 | 0.4 |
| rlm_quiet | early | pin $1-2k | 5-11 | 31.2 | -3.3 | -8.7 | -0.41 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 10-12 | 45.5 | -0.5 | -10.1 | 0.24 |
| pin_move | early | 1-3k bets | 1-6 | 14.3 | -36.1 | -73.6 | 0.19 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.8 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 24-34 | 41.4 | -8.5 | -20.3 | 0.2 |
| pin_move | early | pin $1-2k | 8-19 | 29.6 | -20.9 | -40.2 | 0.5 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.8 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 17-25 | 40.5 | -9.5 | -24.0 | 0.22 |
| money_delta | early | 1-3k bets | 2-3 | 40.0 | -5.5 | -25.9 | -0.34 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 15-13 | 53.6 | 14.7 | 36.7 | 0.95 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -35.7 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 7-1 | 87.5 | 37.3 | 66.3 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-4 | 0.0 | -38.8 | -100.0 | -0.08 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.6 | -72.5 | -0.29 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.5 | -100.0 | -0.13 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.5 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 40-26 | 60.6 | 10.1 | 10.1 | 0.12 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.5 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1161-1016 | 53.3 | 2.7 | -1.9 | 0.11 |
| follow_move | early | pin $1-2k | 55-46 | 54.5 | 5.3 | 3.9 | -0.43 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.4 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 99-77 | 56.2 | 6.9 | 6.7 | -0.08 |
| rlm_ratio | early | 1-3k bets | 9-5 | 64.3 | 21.9 | 53.4 | -0.09 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.8 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 43-40 | 51.8 | 14.3 | 40.7 | 0.5 |
| rlm_ratio | early | pin $1-2k | 2-6 | 25.0 | -17.4 | -2.8 | -1.3 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 14-6 | 70.0 | 29.1 | 40.1 | 0.23 |
| money_level | early | 1-3k bets | 46-24 | 65.7 | 10.4 | 10.0 | 0.16 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.3 | -7.7 | -0.39 |
| money_level | early | <1k bets | 282-190 | 59.7 | 0.9 | -5.1 | -0.15 |
| money_level | early | pin $1-2k | 32-18 | 64.0 | 2.0 | 1.1 | -0.01 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.6 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 51-43 | 54.3 | 3.1 | 0.4 | 0.21 |
| sharp_gap | early | 1-3k bets | 37-33 | 52.9 | 6.3 | 10.6 | -0.02 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.4 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 230-204 | 53.0 | 4.2 | 6.0 | 0.26 |
| sharp_gap | early | pin $1-2k | 23-25 | 47.9 | -5.6 | -13.1 | -0.22 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -5.8 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 46-41 | 52.9 | 5.8 | 6.9 | 0.2 |
| money_moving | early | 1-3k bets | 33-18 | 64.7 | 13.9 | 21.5 | 0.13 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.4 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 172-143 | 54.6 | 4.4 | 6.5 | 0.23 |
| money_moving | early | pin $1-2k | 15-16 | 48.4 | -6.5 | -22.2 | 0.26 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.6 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 47-21 | 69.1 | 19.4 | 36.6 | 0.34 |
| pin_value | early | 1-3k bets | 17-13 | 56.7 | 7.8 | 6.6 | -0.13 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 0.9 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 75-85 | 46.9 | -2.4 | -11.4 | 0.13 |
| pin_value | early | pin $1-2k | 23-39 | 37.1 | -10.9 | -30.4 | 0.22 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 70-61 | 53.4 | 3.7 | 1.2 | 0.04 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 16-20 | 44.4 | -3.7 | -13.0 | 0.11 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.2 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 568-606 | 48.4 | -2.6 | -10.1 | 0.44 |
| consensus_gap | early | pin $1-2k | 31-33 | 48.4 | -1.9 | -10.5 | 0.36 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.2 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 42-53 | 44.2 | -7.7 | -17.4 | 0.27 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-3 | 40.0 | -5.5 | -25.9 | -0.34 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -19.9 | -53.2 | -0.43 |
| money_level+money_moving | early | 1-3k bets | 24-8 | 75.0 | 19.4 | 26.4 | 0.22 |
| money_level+pin_value | early | 1-3k bets | 10-6 | 62.5 | 12.7 | 18.0 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 27-16 | 62.8 | 11.8 | 15.9 | 0.13 |
| money_moving+pin_value | early | 1-3k bets | 8-5 | 61.5 | 11.9 | 15.2 | 0.0 |
| money_moving+sharp_gap | early | 1-3k bets | 19-11 | 63.3 | 16.2 | 30.2 | 0.2 |
| pin_value+sharp_gap | early | 1-3k bets | 10-6 | 62.5 | 12.5 | 17.7 | -0.12 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 10-6 | 62.5 | 13.5 | 6.5 | 0.52 |
| consensus_gap+pin_value | early | 1-3k bets | 9-5 | 64.3 | 17.0 | 19.5 | 0.21 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.0 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 10-8 | 55.6 | 7.5 | 4.3 | -0.28 |
| follow_move+rlm_quiet | early | 1-3k bets | 5-11 | 31.2 | -10.0 | -14.9 | 0.06 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -19.0 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 11-7 | 61.1 | 4.3 | -2.3 | 0.23 |
| consensus_gap+sharp_gap | early | 1-3k bets | 7-9 | 43.8 | 4.1 | 10.3 | -0.09 |
| follow_move+money_level | early | 1-3k bets | 30-12 | 71.4 | 16.6 | 17.9 | 0.23 |
| follow_move+sharp_gap | early | 1-3k bets | 22-13 | 62.9 | 15.2 | 26.7 | 0.06 |
| follow_move+rlm_ratio | early | 1-3k bets | 9-5 | 64.3 | 21.9 | 53.4 | -0.09 |
| money_level+rlm_ratio | early | 1-3k bets | 6-1 | 85.7 | 38.1 | 66.9 | -0.31 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 9-5 | 64.3 | 21.9 | 53.4 | -0.09 |
| follow_move+money_moving | early | 1-3k bets | 19-6 | 76.0 | 24.6 | 29.9 | 0.19 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.8 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 10-6 | 62.5 | 17.3 | 38.1 | -0.13 |
| follow_move+money_delta | early | 1-3k bets | 2-1 | 66.7 | 17.4 | 23.4 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 1.2 | -8.4 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-3 | 40.0 | -0.6 | -21.7 | -0.24 |
| money_moving+rlm_ratio | early | 1-3k bets | 4-3 | 57.1 | 16.5 | 14.3 | -0.49 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 3-4 | 42.9 | 5.7 | 39.8 | 0.13 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 3-5 | 37.5 | -1.3 | 22.4 | 0.11 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.6 | 31.0 | -0.3 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 0.9 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.8 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-4 | 20.0 | -30.1 | -63.1 | 0.46 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-4 | 0.0 | -38.8 | -100.0 | -0.08 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.1 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.2 | -38.4 | 0.9 |
| money_moving+pin_move | early | 1-3k bets | 1-3 | 25.0 | -31.2 | -53.8 | 0.68 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.5 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.7 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.8 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -25.1 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.9 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 0.9 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.8 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.2 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 25.0 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.2 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 39.8 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.8 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.3 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -27.5 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 90-78 | 53.6 | -1.1 | -1.7 | 1.03 |
| consensus_gap+money_level | early | <1k bets | 69-48 | 59.0 | -5.7 | -10.7 | 0.05 |
| consensus_gap+sharp_gap | early | <1k bets | 49-62 | 44.1 | -6.9 | -10.7 | 0.49 |
| follow_move+money_level | early | <1k bets | 134-66 | 67.0 | 7.0 | -0.1 | 0.13 |
| follow_move+sharp_gap | early | <1k bets | 113-73 | 60.8 | 11.7 | 20.1 | 0.5 |
| money_level+sharp_gap | early | <1k bets | 158-104 | 60.3 | 4.4 | -0.3 | 0.07 |
| follow_move+money_moving | early | <1k bets | 84-61 | 57.9 | 7.4 | 17.2 | 0.5 |
| money_level+money_moving | early | <1k bets | 101-66 | 60.5 | 3.8 | 0.4 | 0.08 |
| money_moving+sharp_gap | early | <1k bets | 105-87 | 54.7 | 6.8 | 16.0 | 0.39 |
| consensus_gap+money_moving | early | <1k bets | 28-28 | 50.0 | -1.5 | -3.2 | 0.62 |
| follow_move+money_delta | early | <1k bets | 8-7 | 53.3 | 13.6 | 37.9 | 1.15 |
| money_delta+money_level | early | <1k bets | 5-5 | 50.0 | 9.1 | 45.7 | 1.46 |
| money_delta+money_moving | early | <1k bets | 14-13 | 51.9 | 13.4 | 34.7 | 0.99 |
| money_delta+sharp_gap | early | <1k bets | 11-11 | 50.0 | 13.4 | 39.0 | 1.21 |
| follow_move+pin_value | early | <1k bets | 22-18 | 55.0 | 5.1 | 3.7 | -0.28 |
| follow_move+rlm_quiet | early | <1k bets | 68-86 | 44.2 | 7.5 | 17.1 | 0.4 |
| money_moving+rlm_quiet | early | <1k bets | 25-29 | 46.3 | 8.0 | 42.0 | 0.59 |
| rlm_quiet+sharp_gap | early | <1k bets | 33-32 | 50.8 | 13.7 | 46.6 | 0.18 |
| follow_move+rlm_ratio | early | <1k bets | 43-40 | 51.8 | 14.3 | 40.7 | 0.5 |
| rlm_quiet+rlm_ratio | early | <1k bets | 29-24 | 54.7 | 18.9 | 65.3 | 0.03 |
| rlm_ratio+sharp_gap | early | <1k bets | 43-40 | 51.8 | 14.3 | 40.7 | 0.5 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.2 | -36.3 | 0.26 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.4 | -7.2 | 0.31 |
| consensus_gap+pin_value | early | <1k bets | 29-40 | 42.0 | -5.6 | -21.3 | 0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -19.8 | -52.3 | -0.45 |
| consensus_gap+pin_move | early | <1k bets | 4-8 | 33.3 | -18.2 | -38.7 | -0.07 |
| money_level+pin_move | early | <1k bets | 5-7 | 41.7 | -8.3 | -25.5 | -0.13 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 11.3 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.8 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.5 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.5 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.5 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.6 | -72.5 | -0.29 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.4 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-10 | 37.5 | -12.3 | -28.4 | 0.37 |
| money_level+pin_value | early | <1k bets | 9-10 | 47.4 | -3.7 | -9.8 | 0.77 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.5 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 6-5 | 54.5 | 2.2 | 4.5 | 1.15 |
| money_level+rlm_ratio | early | <1k bets | 12-16 | 42.9 | 3.2 | -9.8 | 1.46 |
| money_moving+rlm_ratio | early | <1k bets | 21-18 | 53.8 | 16.6 | 73.3 | 1.12 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.4 | -65.2 | 0.37 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.2 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.5 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.8 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 4-4 | 50.0 | 16.6 | 53.2 | 0.42 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.6 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 10.2 | -4.5 | -2.15 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 11-5 | 68.8 | 5.2 | 13.5 | 0.18 |
| consensus_gap+money_moving | early | pin $1-2k | 4-3 | 57.1 | -1.9 | 3.9 | 0.21 |
| consensus_gap+pin_value | early | pin $1-2k | 11-13 | 45.8 | 1.7 | -15.5 | 0.2 |
| follow_move+rlm_quiet | early | pin $1-2k | 5-11 | 31.2 | -3.3 | -8.7 | -0.41 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-6 | 25.0 | -17.4 | -2.8 | -1.3 |
| follow_move+sharp_gap | early | pin $1-2k | 10-10 | 50.0 | -4.5 | -1.4 | -0.68 |
| money_level+money_moving | early | pin $1-2k | 13-10 | 56.5 | -3.9 | -11.8 | 0.2 |
| money_level+pin_value | early | pin $1-2k | 3-6 | 33.3 | -18.5 | -37.9 | 0.63 |
| money_moving+pin_value | early | pin $1-2k | 2-5 | 28.6 | -24.9 | -47.4 | 0.81 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -12.4 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -18.7 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -17.4 | -2.8 | -1.3 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -39.8 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -35.7 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -35.7 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 20-14 | 58.8 | -1.8 | -6.0 | -0.15 |
| money_moving+sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -15.5 | -36.0 | 0.27 |
| pin_value+sharp_gap | early | pin $1-2k | 2-7 | 22.2 | -28.1 | -58.3 | -0.01 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -4.0 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.5 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.1 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.1 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 14-8 | 63.6 | 0.7 | -2.6 | -0.18 |
| money_level+rlm_ratio | early | pin $1-2k | 1-2 | 33.3 | -25.6 | -34.0 | 0.5 |
| follow_move+money_moving | early | pin $1-2k | 5-4 | 55.6 | -3.9 | -20.1 | -0.1 |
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
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -38.9 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.6 | -73.6 | 0.31 |
| money_moving+pin_move | early | pin $1-2k | 2-2 | 50.0 | -5.1 | -6.9 | 0.68 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.0 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.2 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 5.1 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.2 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -27.5 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.5 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.2 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 39.8 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 27.5 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 10-12 | 45.5 | -0.5 | -10.1 | 0.24 |
| money_level+money_moving | early | pin limit <$1k | 28-14 | 66.7 | 16.2 | 22.1 | 0.36 |
| money_level+sharp_gap | early | pin limit <$1k | 33-27 | 55.0 | 6.7 | 3.0 | 0.25 |
| money_moving+sharp_gap | early | pin limit <$1k | 27-12 | 69.2 | 22.7 | 45.6 | 0.32 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.3 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 18-11 | 62.1 | 12.1 | 17.7 | 0.31 |
| money_moving+pin_value | early | pin limit <$1k | 13-5 | 72.2 | 22.4 | 37.0 | 0.39 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-10 | 60.0 | 10.3 | 13.6 | 0.12 |
| consensus_gap+follow_move | early | pin limit <$1k | 11-10 | 52.4 | -0.2 | -6.8 | 0.32 |
| consensus_gap+money_level | early | pin limit <$1k | 12-10 | 54.5 | -0.2 | -8.5 | 0.24 |
| consensus_gap+pin_value | early | pin limit <$1k | 27-32 | 45.8 | -3.2 | -13.9 | 0.33 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 9-7 | 56.2 | 11.0 | 32.2 | 0.55 |
| follow_move+money_level | early | pin limit <$1k | 28-19 | 59.6 | 9.3 | 10.8 | 0.05 |
| follow_move+pin_value | early | pin limit <$1k | 25-17 | 59.5 | 9.8 | 12.7 | -0.31 |
| follow_move+sharp_gap | early | pin limit <$1k | 25-18 | 58.1 | 12.1 | 12.1 | 0.14 |
| follow_move+rlm_ratio | early | pin limit <$1k | 14-6 | 70.0 | 29.1 | 40.1 | 0.23 |
| money_level+rlm_ratio | early | pin limit <$1k | 11-3 | 78.6 | 38.3 | 53.8 | 0.41 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 30.1 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 14-6 | 70.0 | 29.1 | 40.1 | 0.23 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 15-4 | 78.9 | 28.0 | 62.0 | 0.51 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.2 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 5-1 | 83.3 | 33.0 | 58.0 | 0.17 |
| follow_move+money_moving | early | pin limit <$1k | 24-11 | 68.6 | 19.9 | 29.2 | 0.35 |
| money_delta+money_moving | early | pin limit <$1k | 6-1 | 85.7 | 35.5 | 62.7 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.6 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 24.7 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 6-4 | 60.0 | 9.9 | 13.8 | 0.2 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-3 | 40.0 | -9.9 | -25.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 6-4 | 60.0 | 19.1 | 20.0 | -0.28 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 25.1 | 42.2 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-3 | 50.0 | 7.6 | 8.3 | -0.18 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -0.7 | -6.6 | 0.1 |
| pin_move+pin_value | early | pin limit <$1k | 7-13 | 35.0 | -15.9 | -32.8 | 0.31 |
| follow_move+pin_move | early | pin limit <$1k | 12-11 | 52.2 | 2.4 | -2.8 | 0.41 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -24.4 | -44.8 | -0.2 |
| money_level+pin_move | early | pin limit <$1k | 4-7 | 36.4 | -13.8 | -36.4 | -0.05 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.7 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-6 | 25.0 | -19.5 | -60.9 | 0.42 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.8 | -35.8 | 0.53 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.5 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.8 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.5 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 5.8 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.5 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.3 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 94.6 | -0.4 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.5 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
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
| rlm_quiet | close | 1-3k bets | 241-362 | 40.0 | -0.9 | -9.9 |  |
| rlm_quiet | close | 3k+ bets | 114-156 | 42.2 | 1.3 | -6.2 |  |
| rlm_quiet | close | <1k bets | 60-77 | 43.8 | 2.5 | 0.8 |  |
| rlm_quiet | close | pin $1-2k | 139-174 | 44.4 | 0.7 | -4.0 |  |
| rlm_quiet | close | pin $2k+ | 120-162 | 42.6 | 5.8 | 6.1 |  |
| rlm_quiet | close | pin limit <$1k | 66-56 | 54.1 | 5.0 | 4.2 |  |
| pin_move | close | 1-3k bets | 503-464 | 52.0 | 3.1 | 1.2 |  |
| pin_move | close | 3k+ bets | 224-262 | 46.1 | -4.0 | -9.7 |  |
| pin_move | close | <1k bets | 95-86 | 52.5 | 2.6 | 9.5 |  |
| pin_move | close | pin $1-2k | 379-373 | 50.4 | 0.7 | -1.4 |  |
| pin_move | close | pin $2k+ | 322-325 | 49.8 | 1.1 | -0.6 |  |
| pin_move | close | pin limit <$1k | 121-117 | 50.8 | 0.9 | -2.9 |  |
| money_delta | close | 1-3k bets | 266-324 | 45.1 | 1.6 | -6.4 |  |
| money_delta | close | 3k+ bets | 132-162 | 44.9 | 1.6 | -3.0 |  |
| money_delta | close | <1k bets | 49-71 | 40.8 | -1.7 | 7.7 |  |
| money_delta | close | pin $1-2k | 162-183 | 47.0 | 1.8 | -0.9 |  |
| money_delta | close | pin $2k+ | 124-174 | 41.6 | 1.8 | -2.8 |  |
| money_delta | close | pin limit <$1k | 64-50 | 56.1 | 7.0 | 7.7 |  |
| pin_rlm | close | 1-3k bets | 128-161 | 44.3 | 3.7 | -4.9 |  |
| pin_rlm | close | 3k+ bets | 56-84 | 40.0 | -0.1 | -8.3 |  |
| pin_rlm | close | <1k bets | 23-29 | 44.2 | 3.0 | 22.8 |  |
| pin_rlm | close | pin $1-2k | 94-117 | 44.5 | 1.4 | -1.8 |  |
| pin_rlm | close | pin $2k+ | 72-123 | 36.9 | 2.6 | -7.1 |  |
| pin_rlm | close | pin limit <$1k | 41-34 | 54.7 | 5.7 | 5.1 |  |
| follow_move | close | 1-3k bets | 763-752 | 50.4 | 1.1 | -4.4 |  |
| follow_move | close | 3k+ bets | 335-351 | 48.8 | -1.4 | -7.4 |  |
| follow_move | close | <1k bets | 184-161 | 53.3 | 3.1 | 0.2 |  |
| follow_move | close | pin $1-2k | 423-412 | 50.7 | 0.9 | -3.0 |  |
| follow_move | close | pin $2k+ | 396-352 | 52.9 | 3.0 | 2.5 |  |
| follow_move | close | pin limit <$1k | 152-136 | 52.8 | 2.8 | 0.6 |  |
| rlm_ratio | close | 1-3k bets | 189-233 | 44.8 | 3.5 | -2.6 |  |
| rlm_ratio | close | 3k+ bets | 70-113 | 38.3 | -2.9 | -16.4 |  |
| rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.7 | 18.1 |  |
| rlm_ratio | close | pin $1-2k | 117-125 | 48.3 | 4.7 | 4.6 |  |
| rlm_ratio | close | pin $2k+ | 69-105 | 39.7 | 4.5 | -1.4 |  |
| rlm_ratio | close | pin limit <$1k | 57-43 | 57.0 | 7.9 | 9.4 |  |
| money_level | close | 1-3k bets | 1029-735 | 58.3 | 2.5 | -2.1 |  |
| money_level | close | 3k+ bets | 430-384 | 52.8 | -2.8 | -8.5 |  |
| money_level | close | <1k bets | 227-159 | 58.8 | 2.1 | -4.9 |  |
| money_level | close | pin $1-2k | 505-456 | 52.5 | -1.2 | -7.4 |  |
| money_level | close | pin $2k+ | 490-382 | 56.2 | -1.9 | -6.4 |  |
| money_level | close | pin limit <$1k | 161-166 | 49.2 | -1.5 | -6.8 |  |
| sharp_gap | close | 1-3k bets | 819-855 | 48.9 | 0.8 | -6.3 |  |
| sharp_gap | close | 3k+ bets | 339-447 | 43.1 | -4.3 | -13.8 |  |
| sharp_gap | close | <1k bets | 184-177 | 51.0 | 2.3 | 0.9 |  |
| sharp_gap | close | pin $1-2k | 425-487 | 46.6 | -1.3 | -6.8 |  |
| sharp_gap | close | pin $2k+ | 368-471 | 43.9 | -2.1 | -9.3 |  |
| sharp_gap | close | pin limit <$1k | 162-148 | 52.3 | 2.5 | -0.1 |  |
| money_moving | close | 1-3k bets | 828-851 | 49.3 | 1.1 | -5.7 |  |
| money_moving | close | 3k+ bets | 343-446 | 43.5 | -4.6 | -14.7 |  |
| money_moving | close | <1k bets | 184-175 | 51.3 | 2.6 | 1.9 |  |
| money_moving | close | pin $1-2k | 431-485 | 47.1 | -1.1 | -6.3 |  |
| money_moving | close | pin $2k+ | 378-463 | 44.9 | -1.2 | -7.7 |  |
| money_moving | close | pin limit <$1k | 164-151 | 52.1 | 2.3 | -0.4 |  |
| pin_value | close | 1-3k bets | 368-311 | 54.2 | 5.0 | 5.8 |  |
| pin_value | close | 3k+ bets | 132-160 | 45.2 | -4.3 | -13.7 |  |
| pin_value | close | <1k bets | 69-62 | 52.7 | 3.6 | 8.4 |  |
| pin_value | close | pin $1-2k | 277-255 | 52.1 | 2.8 | 0.8 |  |
| pin_value | close | pin $2k+ | 163-178 | 47.8 | -0.7 | -2.5 |  |
| pin_value | close | pin limit <$1k | 131-101 | 56.5 | 6.2 | 7.1 |  |
| consensus_gap | close | 1-3k bets | 282-222 | 56.0 | 2.7 | -4.3 |  |
| consensus_gap | close | 3k+ bets | 143-112 | 56.1 | 0.3 | -1.4 |  |
| consensus_gap | close | <1k bets | 66-56 | 54.1 | 0.5 | 0.2 |  |
| consensus_gap | close | pin $1-2k | 139-108 | 56.3 | 3.5 | 8.8 |  |
| consensus_gap | close | pin $2k+ | 172-118 | 59.3 | 1.3 | 3.2 |  |
| consensus_gap | close | pin limit <$1k | 36-32 | 52.9 | 3.5 | 0.6 |  |
| follow_move+pin_move | close | 1-3k bets | 368-347 | 51.5 | 2.6 | 0.0 |  |
| money_delta+money_moving | close | 1-3k bets | 201-267 | 42.9 | 0.9 | -8.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 200-265 | 43.0 | 1.0 | -8.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 804-835 | 49.1 | 0.9 | -5.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 198-95 | 67.6 | 6.3 | 4.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 241-362 | 40.0 | -0.9 | -9.9 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 126-149 | 45.8 | 3.4 | -0.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 82-70 | 53.9 | 2.4 | -5.3 |  |
| follow_move+money_level | close | 1-3k bets | 412-289 | 58.8 | 2.9 | -0.4 |  |
| money_level+money_moving | close | 1-3k bets | 544-427 | 56.0 | 2.8 | -1.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 538-428 | 55.7 | 2.5 | -1.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 115-102 | 53.0 | 2.3 | -4.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 70-50 | 58.3 | 7.6 | 13.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 91-79 | 53.5 | 5.6 | 6.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 117-104 | 52.9 | 2.3 | -4.6 |  |
| follow_move+money_moving | close | 1-3k bets | 401-412 | 49.3 | 1.8 | -3.0 |  |
| follow_move+pin_value | close | 1-3k bets | 137-96 | 58.8 | 8.9 | 15.3 |  |
| follow_move+sharp_gap | close | 1-3k bets | 402-417 | 49.1 | 1.5 | -3.7 |  |
| money_level+pin_move | close | 1-3k bets | 254-200 | 55.9 | 2.9 | 1.4 |  |
| money_level+pin_value | close | 1-3k bets | 189-145 | 56.6 | 6.1 | 5.7 |  |
| money_moving+pin_move | close | 1-3k bets | 273-260 | 51.2 | 4.1 | 1.4 |  |
| money_moving+pin_value | close | 1-3k bets | 162-146 | 52.6 | 4.2 | 3.9 |  |
| pin_move+pin_value | close | 1-3k bets | 167-136 | 55.1 | 5.2 | 4.2 |  |
| pin_move+sharp_gap | close | 1-3k bets | 269-266 | 50.3 | 3.3 | -0.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 165-152 | 52.1 | 3.5 | 2.7 |  |
| follow_move+money_delta | close | 1-3k bets | 146-173 | 45.8 | 2.5 | -6.5 |  |
| money_delta+pin_move | close | 1-3k bets | 100-102 | 49.5 | 5.8 | -2.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 77-123 | 38.5 | -1.7 | -18.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 189-233 | 44.8 | 3.5 | -2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 133-194 | 40.7 | 0.8 | -7.3 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 187-227 | 45.2 | 3.8 | -1.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 109-171 | 38.9 | -0.0 | -8.7 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 131-198 | 39.8 | -0.2 | -9.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 189-233 | 44.8 | 3.5 | -2.6 |  |
| money_delta+money_level | close | 1-3k bets | 72-59 | 55.0 | 7.5 | 7.5 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 15-34 | 30.6 | -6.4 | -37.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 18-20 | 47.4 | 9.5 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 95-132 | 41.9 | 1.1 | -11.8 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 15-18 | 45.5 | 6.2 | -3.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 37-24 | 60.7 | 14.4 | 17.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 128-156 | 45.1 | 4.3 | -3.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 128-161 | 44.3 | 3.7 | -4.9 |  |
| money_level+rlm_ratio | close | 1-3k bets | 63-48 | 56.8 | 10.2 | 10.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 23-27 | 46.0 | 6.1 | -0.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 107-116 | 48.0 | 6.8 | 4.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 64-91 | 41.3 | 1.6 | -17.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 125-131 | 48.8 | 6.8 | 3.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 114-110 | 50.9 | 8.2 | 8.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 64-90 | 41.6 | 2.4 | -3.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 107-116 | 48.0 | 6.8 | 4.5 |  |
| money_delta+pin_value | close | 1-3k bets | 59-42 | 58.4 | 12.0 | 21.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 36-36 | 50.0 | 2.3 | 9.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 35-22 | 61.4 | 13.5 | 17.1 |  |
| pin_rlm+pin_value | close | 1-3k bets | 32-32 | 50.0 | 4.7 | -3.2 |  |
| money_level+money_moving | close | 3k+ bets | 202-233 | 46.4 | -6.7 | -15.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 194-230 | 45.8 | -6.7 | -16.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 326-430 | 43.1 | -4.5 | -14.4 |  |
| follow_move+money_delta | close | 3k+ bets | 52-86 | 37.7 | -4.7 | -17.3 |  |
| follow_move+money_level | close | 3k+ bets | 174-161 | 51.9 | -4.7 | -12.3 |  |
| follow_move+money_moving | close | 3k+ bets | 163-220 | 42.6 | -5.8 | -17.4 |  |
| follow_move+pin_move | close | 3k+ bets | 179-185 | 49.2 | -0.9 | -3.8 |  |
| follow_move+pin_rlm | close | 3k+ bets | 48-60 | 44.4 | 3.7 | -0.6 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 70-113 | 38.3 | -2.9 | -16.4 |  |
| follow_move+sharp_gap | close | 3k+ bets | 159-221 | 41.8 | -5.8 | -17.1 |  |
| money_delta+money_level | close | 3k+ bets | 27-46 | 37.0 | -8.8 | -26.7 |  |
| money_delta+money_moving | close | 3k+ bets | 98-133 | 42.4 | 0.1 | -5.5 |  |
| money_delta+pin_move | close | 3k+ bets | 38-55 | 40.9 | -4.0 | -6.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 30-40 | 42.9 | 3.2 | 5.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 33-55 | 37.5 | -2.6 | -12.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 96-129 | 42.7 | 0.6 | -4.7 |  |
| money_level+pin_move | close | 3k+ bets | 107-118 | 47.6 | -7.5 | -16.3 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-15 | 40.0 | -3.8 | -22.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-27 | 32.5 | -13.4 | -37.4 |  |
| money_moving+pin_move | close | 3k+ bets | 108-157 | 40.8 | -7.8 | -17.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 53-78 | 40.5 | 0.5 | -6.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 66-109 | 37.7 | -3.5 | -17.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 52-68 | 43.3 | 1.2 | -1.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 45-58 | 43.7 | 1.4 | -4.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 105-161 | 39.5 | -8.7 | -19.1 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 48-60 | 44.4 | 3.7 | -0.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 56-84 | 40.0 | -0.1 | -8.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 70-113 | 38.3 | -2.9 | -16.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 96-66 | 59.3 | -2.4 | -5.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 63-64 | 49.6 | -3.2 | -5.5 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 62-64 | 49.2 | -2.4 | -4.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 114-156 | 42.2 | 1.3 | -6.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 64-78 | 45.1 | 3.2 | 2.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 36-52 | 40.9 | 1.4 | -5.0 |  |
| money_level+pin_value | close | 3k+ bets | 60-83 | 42.0 | -8.8 | -21.1 |  |
| money_moving+pin_value | close | 3k+ bets | 59-87 | 40.4 | -8.8 | -21.3 |  |
| pin_value+sharp_gap | close | 3k+ bets | 61-89 | 40.7 | -8.7 | -20.9 |  |
| consensus_gap+follow_move | close | 3k+ bets | 58-39 | 59.8 | 0.7 | -1.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 41-39 | 51.2 | 2.2 | 0.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 62-96 | 39.2 | -1.7 | -14.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 64-97 | 39.8 | -1.0 | -12.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 33-46 | 41.8 | 2.6 | -1.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 51-81 | 38.6 | -0.8 | -12.3 |  |
| pin_move+pin_value | close | 3k+ bets | 65-80 | 44.8 | -4.9 | -15.3 |  |
| follow_move+pin_value | close | 3k+ bets | 48-54 | 47.1 | -2.7 | -11.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 21-13 | 61.8 | 21.9 | 45.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 44-38 | 53.7 | -2.7 | -6.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 12-12 | 50.0 | 6.4 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 28-34 | 45.2 | -2.6 | -8.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 16-19 | 45.7 | -2.6 | -13.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-11 | 42.1 | 0.0 | -20.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 9-7 | 56.2 | 14.4 | 10.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 16-15 | 51.6 | 3.9 | -2.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 13-14 | 48.1 | 1.0 | -8.4 |  |
| consensus_gap+money_level | close | <1k bets | 49-24 | 67.1 | 4.4 | -2.1 |  |
| consensus_gap+money_moving | close | <1k bets | 27-24 | 52.9 | -0.9 | 4.2 |  |
| consensus_gap+pin_value | close | <1k bets | 16-18 | 47.1 | -1.6 | 11.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 27-25 | 51.9 | -1.5 | 3.0 |  |
| follow_move+pin_move | close | <1k bets | 68-62 | 52.3 | 2.5 | 13.4 |  |
| follow_move+rlm_quiet | close | <1k bets | 60-77 | 43.8 | 2.5 | 0.8 |  |
| money_level+money_moving | close | <1k bets | 118-87 | 57.6 | 3.3 | -3.6 |  |
| money_level+pin_value | close | <1k bets | 35-35 | 50.0 | -0.4 | -5.8 |  |
| money_level+sharp_gap | close | <1k bets | 120-89 | 57.4 | 3.1 | -4.4 |  |
| money_moving+pin_value | close | <1k bets | 33-27 | 55.0 | 6.0 | 16.3 |  |
| money_moving+sharp_gap | close | <1k bets | 179-173 | 50.9 | 2.4 | 1.9 |  |
| pin_move+rlm_quiet | close | <1k bets | 26-22 | 54.2 | 10.5 | 47.2 |  |
| pin_value+sharp_gap | close | <1k bets | 32-27 | 54.2 | 5.2 | 15.0 |  |
| follow_move+money_moving | close | <1k bets | 92-72 | 56.1 | 7.6 | 13.1 |  |
| follow_move+sharp_gap | close | <1k bets | 90-72 | 55.6 | 7.0 | 12.2 |  |
| money_level+pin_move | close | <1k bets | 49-43 | 53.3 | -0.4 | -3.2 |  |
| money_moving+rlm_quiet | close | <1k bets | 36-34 | 51.4 | 10.6 | 29.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 35-33 | 51.5 | 10.6 | 30.5 |  |
| follow_move+money_delta | close | <1k bets | 25-38 | 39.7 | -3.5 | -0.9 |  |
| follow_move+pin_rlm | close | <1k bets | 18-23 | 43.9 | 2.2 | 32.5 |  |
| follow_move+pin_value | close | <1k bets | 24-13 | 64.9 | 15.0 | 23.5 |  |
| follow_move+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.7 | 18.1 |  |
| money_delta+money_moving | close | <1k bets | 36-58 | 38.3 | -2.5 | 10.8 |  |
| money_delta+pin_move | close | <1k bets | 9-21 | 30.0 | -13.8 | 1.0 |  |
| money_delta+pin_rlm | close | <1k bets | 8-20 | 28.6 | -11.6 | 1.5 |  |
| money_delta+pin_value | close | <1k bets | 11-5 | 68.8 | 22.5 | 75.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 17-26 | 39.5 | -0.6 | 10.2 |  |
| money_delta+rlm_ratio | close | <1k bets | 18-28 | 39.1 | -1.8 | 6.9 |  |
| money_delta+sharp_gap | close | <1k bets | 36-58 | 38.3 | -2.5 | 10.8 |  |
| money_moving+pin_move | close | <1k bets | 47-45 | 51.1 | 3.4 | 18.6 |  |
| money_moving+pin_rlm | close | <1k bets | 23-29 | 44.2 | 3.0 | 22.8 |  |
| money_moving+rlm_ratio | close | <1k bets | 41-44 | 48.2 | 6.7 | 18.1 |  |
| pin_move+pin_rlm | close | <1k bets | 23-22 | 51.1 | 7.9 | 41.9 |  |
| pin_move+pin_value | close | <1k bets | 29-27 | 51.8 | 1.3 | -1.9 |  |
| pin_move+rlm_ratio | close | <1k bets | 18-19 | 48.6 | 5.5 | 46.9 |  |
| pin_move+sharp_gap | close | <1k bets | 47-45 | 51.1 | 3.4 | 18.6 |  |
| pin_rlm+pin_value | close | <1k bets | 6-3 | 66.7 | 17.6 | 27.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 14.7 | 73.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 18-23 | 43.9 | 2.2 | 32.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 23-29 | 44.2 | 3.0 | 22.8 |  |
| pin_value+rlm_quiet | close | <1k bets | 10-4 | 71.4 | 22.0 | 37.0 |  |
| pin_value+rlm_ratio | close | <1k bets | 5-2 | 71.4 | 22.2 | 37.5 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 31-31 | 50.0 | 9.9 | 30.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 41-44 | 48.2 | 6.7 | 18.1 |  |
| consensus_gap+follow_move | close | <1k bets | 20-7 | 74.1 | 12.9 | 15.0 |  |
| consensus_gap+pin_move | close | <1k bets | 9-8 | 52.9 | -4.1 | -6.0 |  |
| follow_move+money_level | close | <1k bets | 96-51 | 65.3 | 7.1 | 4.9 |  |
| money_delta+money_level | close | <1k bets | 6-13 | 31.6 | -13.6 | -36.3 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.1 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-10 | 44.4 | -0.1 | -13.9 |  |
| consensus_gap+money_delta | close | <1k bets | 7-5 | 58.3 | 17.8 | 106.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.5 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 3.5 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.4 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 120-148 | 44.8 | 0.9 | -2.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 118-146 | 44.7 | 0.9 | -2.4 |  |
| money_moving+sharp_gap | close | pin $1-2k | 416-472 | 46.8 | -1.1 | -6.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 53-32 | 62.4 | 8.1 | 8.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 90-60 | 60.0 | 2.9 | -0.6 |  |
| consensus_gap+money_moving | close | pin $1-2k | 55-50 | 52.4 | 2.8 | 15.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 50-41 | 54.9 | 2.7 | 5.0 |  |
| consensus_gap+pin_value | close | pin $1-2k | 68-64 | 51.5 | 2.9 | 6.4 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 56-50 | 52.8 | 3.5 | 16.5 |  |
| follow_move+money_level | close | pin $1-2k | 221-177 | 55.5 | 1.5 | -2.1 |  |
| follow_move+money_moving | close | pin $1-2k | 233-235 | 49.8 | 1.7 | -1.0 |  |
| follow_move+pin_move | close | pin $1-2k | 277-284 | 49.4 | -0.2 | -2.7 |  |
| follow_move+pin_value | close | pin $1-2k | 104-88 | 54.2 | 4.2 | 2.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 232-237 | 49.5 | 1.5 | -1.3 |  |
| money_level+money_moving | close | pin $1-2k | 249-260 | 48.9 | -2.5 | -10.1 |  |
| money_level+pin_move | close | pin $1-2k | 188-178 | 51.4 | -1.2 | -6.2 |  |
| money_level+pin_value | close | pin $1-2k | 146-127 | 53.5 | 3.1 | -0.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 244-261 | 48.3 | -2.8 | -10.7 |  |
| money_moving+pin_move | close | pin $1-2k | 196-210 | 48.3 | -0.2 | -2.3 |  |
| money_moving+pin_value | close | pin $1-2k | 120-116 | 50.8 | 2.0 | 1.4 |  |
| pin_move+pin_value | close | pin $1-2k | 124-115 | 51.9 | 1.8 | -1.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 196-216 | 47.6 | -0.5 | -3.5 |  |
| pin_value+sharp_gap | close | pin $1-2k | 122-117 | 51.0 | 2.2 | 1.7 |  |
| follow_move+money_delta | close | pin $1-2k | 89-105 | 45.9 | 0.8 | -6.2 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 139-174 | 44.4 | 0.7 | -4.0 |  |
| money_delta+pin_move | close | pin $1-2k | 75-75 | 50.0 | 4.4 | 2.7 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 48-72 | 40.0 | -2.7 | -14.3 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 94-111 | 45.9 | 1.1 | 1.7 |  |
| follow_move+pin_rlm | close | pin $1-2k | 82-93 | 46.9 | 2.9 | 4.8 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 117-125 | 48.3 | 4.7 | 4.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 94-101 | 48.2 | 3.8 | 6.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 86-88 | 49.4 | 4.5 | 9.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 53-70 | 43.1 | 0.3 | 3.4 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 82-93 | 46.9 | 2.9 | 4.8 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 94-117 | 44.5 | 1.4 | -1.8 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 71-90 | 44.1 | 1.7 | 1.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 87-103 | 45.8 | 2.6 | 2.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 117-125 | 48.3 | 4.7 | 4.6 |  |
| money_delta+money_level | close | pin $1-2k | 43-41 | 51.2 | 3.9 | -0.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 51-63 | 44.7 | 2.3 | -5.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 57-72 | 44.2 | 1.4 | -6.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 22-22 | 50.0 | 4.7 | -2.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 32-27 | 54.2 | 8.2 | 5.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 92-110 | 45.5 | 1.9 | 0.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 115-120 | 48.9 | 5.1 | 5.9 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 89-102 | 46.6 | 3.3 | 3.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-11 | 47.6 | 6.1 | -7.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 27-35 | 43.5 | -4.8 | -16.3 |  |
| money_delta+pin_value | close | pin $1-2k | 46-34 | 57.5 | 10.0 | 20.9 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-8 | 66.7 | 25.3 | 100.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 22.2 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 25-22 | 53.2 | 5.8 | 3.5 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 24-19 | 55.8 | 7.5 | 6.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-6 | 57.1 | 15.0 | 18.1 |  |
| follow_move+pin_move | close | pin $2k+ | 254-230 | 52.5 | 3.6 | 4.6 |  |
| consensus_gap+money_level | close | pin $2k+ | 118-66 | 64.1 | -1.6 | -2.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 120-162 | 42.6 | 5.8 | 6.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 89-108 | 45.2 | 7.4 | 9.8 |  |
| money_level+money_moving | close | pin $2k+ | 253-247 | 50.6 | -2.7 | -7.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 247-251 | 49.6 | -3.4 | -8.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 365-459 | 44.3 | -1.7 | -8.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 53-47 | 53.0 | 5.7 | 7.4 |  |
| follow_move+money_level | close | pin $2k+ | 205-140 | 59.4 | -0.4 | -3.2 |  |
| follow_move+money_moving | close | pin $2k+ | 174-203 | 46.2 | 0.2 | -4.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 167-204 | 45.0 | -0.6 | -5.9 |  |
| money_level+pin_move | close | pin $2k+ | 157-122 | 56.3 | -0.4 | -2.9 |  |
| money_moving+pin_move | close | pin $2k+ | 157-186 | 45.8 | 0.1 | -4.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 153-189 | 44.7 | -0.9 | -6.0 |  |
| money_delta+money_level | close | pin $2k+ | 31-32 | 49.2 | 3.9 | -0.4 |  |
| money_delta+money_moving | close | pin $2k+ | 93-148 | 38.6 | 0.9 | -4.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 93-146 | 38.9 | 1.3 | -4.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 61-71 | 46.2 | -5.8 | -10.7 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 59-72 | 45.0 | -6.5 | -11.1 |  |
| money_level+pin_value | close | pin $2k+ | 64-78 | 45.1 | -5.5 | -16.1 |  |
| money_moving+pin_value | close | pin $2k+ | 72-95 | 43.1 | -4.4 | -11.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 72-98 | 42.4 | -5.5 | -13.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-20 | 33.3 | -4.3 | -30.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 21-16 | 56.8 | 12.0 | 9.6 |  |
| money_moving+pin_rlm | close | pin $2k+ | 72-120 | 37.5 | 3.4 | -5.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 72-123 | 36.9 | 2.6 | -7.1 |  |
| follow_move+money_delta | close | pin $2k+ | 56-80 | 41.2 | 2.3 | -4.8 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 69-105 | 39.7 | 4.5 | -1.4 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 33-60 | 35.5 | 0.6 | -9.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 69-104 | 39.9 | 4.8 | -0.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 69-105 | 39.7 | 4.5 | -1.4 |  |
| money_level+rlm_ratio | close | pin $2k+ | 23-24 | 48.9 | 4.8 | -3.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 59-32 | 64.8 | 3.2 | 5.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 56-39 | 58.9 | 3.3 | 6.8 |  |
| follow_move+pin_value | close | pin $2k+ | 47-40 | 54.0 | 4.8 | 12.7 |  |
| pin_move+pin_value | close | pin $2k+ | 74-78 | 48.7 | -0.7 | -8.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 60-79 | 43.2 | 8.9 | 9.2 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 60-79 | 43.2 | 8.9 | 9.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 13-14 | 48.1 | 1.9 | 26.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 56-92 | 37.8 | 4.3 | -1.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 55-92 | 37.4 | 3.5 | -2.4 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 33-58 | 36.3 | 1.1 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 42-76 | 35.6 | 4.2 | -0.1 |  |
| money_delta+pin_move | close | pin $2k+ | 49-78 | 38.6 | -1.8 | -8.8 |  |
| money_delta+pin_rlm | close | pin $2k+ | 34-69 | 33.0 | -0.6 | -12.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 65-86 | 43.0 | 7.2 | 6.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 59-70 | 45.7 | 9.2 | 10.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 40-64 | 38.5 | 6.8 | 8.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 14-20 | 41.2 | 3.0 | 0.5 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-10 | 44.4 | 4.8 | -4.7 |  |
| money_delta+pin_value | close | pin $2k+ | 28-38 | 42.4 | -2.3 | -1.0 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 16.3 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 10-10 | 50.0 | 5.4 | -5.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 14-18 | 43.8 | 1.3 | -17.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 18-10 | 64.3 | 14.9 | 22.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 17-20 | 45.9 | -4.7 | -13.6 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 19-23 | 45.2 | -3.7 | -13.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 28-25 | 52.8 | 3.1 | 0.1 |  |
| follow_move+money_level | close | pin limit <$1k | 76-73 | 51.0 | 0.3 | -3.5 |  |
| follow_move+money_moving | close | pin limit <$1k | 94-83 | 53.1 | 3.3 | 1.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 58-36 | 61.7 | 11.3 | 17.2 |  |
| money_level+money_moving | close | pin limit <$1k | 79-79 | 50.0 | -0.5 | -4.9 |  |
| money_level+pin_value | close | pin limit <$1k | 74-59 | 55.6 | 4.8 | 5.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 62-50 | 55.4 | 5.3 | 5.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 84-83 | 50.3 | 0.4 | -3.8 |  |
| money_level+pin_move | close | pin limit <$1k | 65-64 | 50.4 | -0.2 | -4.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 156-142 | 52.3 | 2.6 | 0.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 63-51 | 55.3 | 4.9 | 4.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 66-56 | 54.1 | 5.0 | 4.2 |  |
| money_moving+pin_move | close | pin limit <$1k | 75-69 | 52.1 | 2.3 | -0.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 9-5 | 64.3 | 16.2 | 23.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 17-16 | 51.5 | 2.1 | -2.0 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-3 | 66.7 | 19.6 | 28.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 7-3 | 70.0 | 22.9 | 35.0 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-3 | 70.0 | 22.7 | 34.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 20-25 | 44.4 | -4.6 | -15.2 |  |
| follow_move+money_delta | close | pin limit <$1k | 31-28 | 52.5 | 3.6 | 1.0 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 31-27 | 53.4 | 4.5 | 2.6 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 57-43 | 57.0 | 7.9 | 9.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 96-85 | 53.0 | 3.2 | 1.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 50-43 | 53.8 | 4.7 | 3.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 23-25 | 47.9 | -1.0 | -8.0 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 17-19 | 47.2 | -1.4 | -9.0 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 21-12 | 63.6 | 15.1 | 22.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 26-24 | 52.0 | 3.2 | 0.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 49-43 | 53.3 | 4.2 | 2.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 40-33 | 54.8 | 5.8 | 5.3 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 42-29 | 59.2 | 10.2 | 13.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 54-41 | 56.8 | 7.8 | 9.2 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 41-34 | 54.7 | 5.7 | 5.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 33-30 | 52.4 | 3.4 | 0.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 32-29 | 52.5 | 3.5 | 0.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 72-70 | 50.7 | 0.9 | -3.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 19-15 | 55.9 | 7.3 | 7.5 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 31-27 | 53.4 | 4.5 | 2.6 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 41-34 | 54.7 | 5.7 | 5.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 39-27 | 59.1 | 10.2 | 13.6 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 43-31 | 58.1 | 9.1 | 11.7 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 57-43 | 57.0 | 7.9 | 9.4 |  |
| money_delta+pin_value | close | pin limit <$1k | 24-9 | 72.7 | 23.2 | 38.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 22-10 | 68.8 | 19.4 | 31.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 19-9 | 67.9 | 18.5 | 29.4 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 64-54 | 54.2 | 4.2 | 3.1 |  |
| money_level+sharp_gap | close | pin limit <$1k | 75-77 | 49.3 | -1.2 | -6.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 15-10 | 60.0 | 10.7 | 14.7 |  |
| money_delta+money_level | close | pin limit <$1k | 7-15 | 31.8 | -17.6 | -38.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 8-9 | 47.1 | -2.4 | -10.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 13-13 | 50.0 | 0.5 | -4.4 |  |
| rlm_quiet | early | 1-3k bets | 2-5 | 28.6 | -17.6 | -44.2 | 0.16 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.2 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 40-57 | 41.2 | 3.8 | 15.0 | 0.51 |
| rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 3.3 | -11.9 | -0.08 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.8 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 5-5 | 50.0 | 2.3 | -4.1 | 0.21 |
| pin_move | early | 1-3k bets | 1-5 | 16.7 | -33.9 | -69.2 | 0.38 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.9 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 19-26 | 42.2 | -8.2 | -17.0 | 0.17 |
| pin_move | early | pin $1-2k | 8-16 | 33.3 | -19.0 | -32.7 | 0.53 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.2 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 12-19 | 38.7 | -10.8 | -25.7 | 0.22 |
| money_delta | early | 1-3k bets | 0-2 | 0.0 | -38.7 | -100.0 | -1.35 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 7-6 | 53.8 | 17.1 | 58.0 | 2.26 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-4 | 0.0 | -39.1 | -100.0 | -0.08 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.1 | -100.0 | 0.25 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -28.1 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 18-6 | 75.0 | 23.6 | 29.5 | 0.33 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 9.9 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 762-681 | 52.8 | 2.9 | 0.0 | 0.08 |
| follow_move | early | pin $1-2k | 28-28 | 50.0 | 4.5 | 1.5 | -0.54 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 15.2 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 52-37 | 58.4 | 10.0 | 12.5 | -0.04 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.9 | 16.8 | -0.02 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.8 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 19-26 | 42.2 | 4.5 | 42.1 | 0.48 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.8 | -100.0 | -0.93 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 7-5 | 58.3 | 19.5 | 15.2 | 0.19 |
| money_level | early | 1-3k bets | 20-4 | 83.3 | 27.9 | 42.2 | 0.37 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.9 | -41.4 | -0.75 |
| money_level | early | <1k bets | 138-98 | 58.5 | 0.3 | -5.2 | -0.18 |
| money_level | early | pin $1-2k | 11-10 | 52.4 | -5.8 | -7.1 | -0.05 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 27-17 | 61.4 | 12.2 | 13.8 | 0.2 |
| sharp_gap | early | 1-3k bets | 12-12 | 50.0 | 4.0 | -8.1 | -0.1 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.3 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 110-103 | 51.6 | 2.5 | 7.7 | 0.17 |
| sharp_gap | early | pin $1-2k | 7-14 | 33.3 | -21.0 | -42.6 | -0.02 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.9 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 17-23 | 42.5 | -2.8 | -17.8 | 0.29 |
| money_moving | early | 1-3k bets | 11-7 | 61.1 | 7.2 | 1.0 | 0.07 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.8 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 92-71 | 56.4 | 7.7 | 20.8 | 0.41 |
| money_moving | early | pin $1-2k | 7-7 | 50.0 | -1.3 | -6.2 | 0.33 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.9 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 24-12 | 66.7 | 16.4 | 23.0 | 0.27 |
| pin_value | early | 1-3k bets | 4-3 | 57.1 | 6.6 | 7.7 | -0.43 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 38-46 | 45.2 | -4.8 | -14.6 | 0.14 |
| pin_value | early | pin $1-2k | 10-20 | 33.3 | -16.7 | -37.7 | 0.32 |
| pin_value | early | pin limit <$1k | 33-31 | 51.6 | 1.5 | -2.4 | -0.0 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.2 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 7-4 | 63.6 | 13.9 | 6.0 | 0.26 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 388-368 | 51.3 | -1.5 | -7.8 | 0.48 |
| consensus_gap | early | pin $1-2k | 19-12 | 61.3 | 6.2 | 10.7 | 0.16 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 24-19 | 55.8 | 1.8 | -4.3 | 0.25 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-5 | 28.6 | -17.6 | -44.2 | 0.16 |
| money_level+money_moving | early | 1-3k bets | 11-3 | 78.6 | 22.1 | 29.8 | 0.14 |
| money_level+sharp_gap | early | 1-3k bets | 11-3 | 78.6 | 27.4 | 43.9 | 0.25 |
| money_moving+sharp_gap | early | 1-3k bets | 6-4 | 60.0 | 9.8 | 6.3 | 0.08 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 0.8 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 3-1 | 75.0 | 24.6 | 41.7 | -0.25 |
| follow_move+sharp_gap | early | 1-3k bets | 10-4 | 71.4 | 23.7 | 30.2 | 0.21 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.9 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-4 | 20.0 | -30.2 | -63.1 | 0.46 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | -0.4 | -7.1 | 0.25 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -19.3 | -52.3 | 0.53 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 4-2 | 66.7 | 17.2 | 8.0 | -0.6 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 19.2 | 15.5 | -0.78 |
| follow_move+money_level | early | 1-3k bets | 15-1 | 93.8 | 38.7 | 57.9 | 0.54 |
| money_delta+money_moving | early | 1-3k bets | 0-2 | 0.0 | -38.7 | -100.0 | -1.35 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -38.7 | -100.0 | -1.35 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-4 | 0.0 | -39.1 | -100.0 | -0.08 |
| consensus_gap+follow_move | early | 1-3k bets | 5-0 | 100.0 | 45.9 | 71.4 | 0.8 |
| consensus_gap+money_level | early | 1-3k bets | 7-0 | 100.0 | 43.9 | 66.6 | 0.37 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.4 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 3-0 | 100.0 | 50.3 | 86.2 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 7-1 | 87.5 | 32.2 | 39.8 | 0.2 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.0 | -38.4 | 0.9 |
| money_level+pin_value | early | 1-3k bets | 4-1 | 80.0 | 29.2 | 50.8 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 1-3 | 25.0 | -31.1 | -53.8 | 0.68 |
| money_moving+pin_value | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -7.7 | 0.5 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 2-0 | 100.0 | 60.5 | 96.5 | -1.1 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.9 | 16.8 | -0.02 |
| money_level+rlm_ratio | early | 1-3k bets | 2-0 | 100.0 | 60.5 | 96.5 | -1.1 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.2 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 18.9 | 16.8 | -0.02 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.9 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.2 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.2 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.2 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.2 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.3 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -8.8 | -36.4 | 0.7 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.3 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.2 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.9 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.8 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.4 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.5 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 0.8 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.8 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.9 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 12.1 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.8 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.8 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.2 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.1 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 56-31 | 64.4 | 5.9 | -1.8 | 0.26 |
| follow_move+sharp_gap | early | <1k bets | 48-44 | 52.2 | 4.6 | 18.8 | 0.52 |
| money_level+sharp_gap | early | <1k bets | 77-56 | 57.9 | 2.5 | -2.4 | -0.03 |
| follow_move+money_moving | early | <1k bets | 42-36 | 53.8 | 6.1 | 26.1 | 0.64 |
| money_level+money_moving | early | <1k bets | 50-30 | 62.5 | 8.0 | 9.6 | 0.4 |
| consensus_gap+money_level | early | <1k bets | 41-27 | 60.3 | -3.9 | -10.5 | -0.18 |
| follow_move+rlm_quiet | early | <1k bets | 40-57 | 41.2 | 3.8 | 15.0 | 0.51 |
| follow_move+rlm_ratio | early | <1k bets | 19-26 | 42.2 | 4.5 | 42.1 | 0.48 |
| rlm_quiet+rlm_ratio | early | <1k bets | 14-16 | 46.7 | 10.8 | 77.9 | 0.08 |
| rlm_quiet+sharp_gap | early | <1k bets | 16-21 | 43.2 | 5.3 | 54.6 | 0.37 |
| rlm_ratio+sharp_gap | early | <1k bets | 19-26 | 42.2 | 4.5 | 42.1 | 0.48 |
| consensus_gap+follow_move | early | <1k bets | 64-44 | 59.3 | 3.1 | 8.9 | 1.12 |
| money_moving+rlm_quiet | early | <1k bets | 16-20 | 44.4 | 4.9 | 52.0 | 0.7 |
| money_moving+rlm_ratio | early | <1k bets | 12-12 | 50.0 | 14.7 | 95.2 | 1.63 |
| money_moving+sharp_gap | early | <1k bets | 57-45 | 55.9 | 9.3 | 34.6 | 0.55 |
| consensus_gap+money_moving | early | <1k bets | 18-9 | 66.7 | 11.9 | 41.1 | 1.01 |
| consensus_gap+sharp_gap | early | <1k bets | 27-23 | 54.0 | -2.5 | 0.7 | -0.08 |
| money_level+rlm_ratio | early | <1k bets | 5-10 | 33.3 | -8.0 | -29.5 | 1.27 |
| follow_move+pin_move | early | <1k bets | 9-13 | 40.9 | -7.1 | -13.9 | 0.27 |
| follow_move+money_delta | early | <1k bets | 5-3 | 62.5 | 23.0 | 55.4 | 1.85 |
| money_delta+money_level | early | <1k bets | 2-3 | 40.0 | 3.5 | 62.2 | 1.56 |
| money_delta+money_moving | early | <1k bets | 7-6 | 53.8 | 17.1 | 58.0 | 2.26 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.9 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 5-6 | 45.5 | 11.6 | 51.5 | 2.67 |
| follow_move+pin_value | early | <1k bets | 9-7 | 56.2 | 6.2 | 7.4 | -0.69 |
| consensus_gap+pin_move | early | <1k bets | 4-3 | 57.1 | 0.8 | 5.2 | -0.3 |
| consensus_gap+pin_value | early | <1k bets | 16-17 | 48.5 | -0.2 | -9.0 | 0.17 |
| money_level+pin_move | early | <1k bets | 3-5 | 37.5 | -10.1 | -27.5 | -0.25 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.5 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 7-12 | 36.8 | -14.1 | -29.6 | 0.27 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.9 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.6 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.8 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.3 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.8 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.8 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.7 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.7 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.1 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 0-6 | 0.0 | -39.5 | -100.0 | 0.58 |
| money_delta+rlm_quiet | early | <1k bets | 3-2 | 60.0 | 27.0 | 71.2 | 2.36 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.9 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.1 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.1 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-0 | 100.0 | 50.8 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 9.8 | -4.5 | -2.15 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.2 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.6 | 90.9 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 2-7 | 22.2 | -27.2 | -59.1 | 0.33 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 3.3 | -11.9 | -0.08 |
| money_level+money_moving | early | pin $1-2k | 5-5 | 50.0 | -4.1 | -7.0 | 0.36 |
| money_level+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.7 | -53.8 | 0.68 |
| money_level+sharp_gap | early | pin $1-2k | 7-10 | 41.2 | -16.6 | -29.0 | -0.05 |
| money_moving+pin_value | early | pin $1-2k | 1-3 | 25.0 | -31.1 | -53.8 | 0.93 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -14.4 | -26.5 | 0.46 |
| pin_value+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -37.6 | -69.2 | 0.62 |
| consensus_gap+pin_value | early | pin $1-2k | 6-3 | 66.7 | 18.5 | 23.2 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 3-4 | 42.9 | -16.3 | -22.2 | -0.41 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.8 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -39.1 | -73.6 | -0.4 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.9 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.1 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.8 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.4 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -20.4 | -33.3 | 0.09 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.8 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 6-1 | 85.7 | 23.5 | 47.1 | -0.5 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-1 | 83.3 | 22.8 | 39.9 | -1.3 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 3-1 | 75.0 | 20.1 | 36.0 | -0.57 |
| follow_move+money_moving | early | pin $1-2k | 1-2 | 33.3 | -15.9 | -38.4 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-3 | 40.0 | -14.1 | -24.2 | 0.34 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-1 | 75.0 | 15.2 | 33.7 | 0.23 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.7 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-6 | 14.3 | -32.8 | -73.6 | 0.31 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -50.8 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 2-2 | 50.0 | -4.9 | -6.9 | 0.68 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.1 | -100.0 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.9 | -100.0 | 1.7 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.8 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.0 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 24.0 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.9 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.1 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 40.2 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.2 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.4 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.1 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 7-8 | 46.7 | -2.0 | -10.3 | 0.4 |
| follow_move+pin_value | early | pin limit <$1k | 11-5 | 68.8 | 18.5 | 31.3 | -0.75 |
| consensus_gap+money_level | early | pin limit <$1k | 9-3 | 75.0 | 21.5 | 27.8 | 0.11 |
| consensus_gap+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -0.8 | -3.5 | -0.75 |
| consensus_gap+pin_value | early | pin limit <$1k | 13-14 | 48.1 | -0.9 | -9.2 | 0.2 |
| follow_move+money_moving | early | pin limit <$1k | 15-8 | 65.2 | 16.9 | 21.9 | 0.35 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-5 | 50.0 | 2.3 | -4.1 | 0.21 |
| follow_move+sharp_gap | early | pin limit <$1k | 12-11 | 52.2 | 8.1 | 1.6 | 0.32 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -19.0 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 13.9 | 21.9 | 0.29 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.3 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-7 | 56.2 | 11.7 | 10.3 | 0.26 |
| pin_move+pin_value | early | pin limit <$1k | 6-9 | 40.0 | -11.5 | -23.1 | 0.35 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.9 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-1 | 83.3 | 29.6 | 40.4 | -0.22 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.8 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 8-1 | 88.9 | 34.3 | 50.5 | 0.48 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.3 | 94.6 | -0.4 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 3-3 | 50.0 | 4.6 | -2.7 | -0.03 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 17-8 | 68.0 | 20.6 | 26.9 | 0.12 |
| follow_move+rlm_ratio | early | pin limit <$1k | 7-5 | 58.3 | 19.5 | 15.2 | 0.19 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.8 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.8 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.8 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.8 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 15-7 | 68.2 | 18.9 | 23.9 | 0.26 |
| money_level+rlm_ratio | early | pin limit <$1k | 5-3 | 62.5 | 26.3 | 24.6 | 0.4 |
| money_level+sharp_gap | early | pin limit <$1k | 13-11 | 54.2 | 9.0 | 5.0 | 0.42 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 36.1 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-3 | 50.0 | 14.9 | 3.2 | -0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-4 | 42.9 | -6.8 | -19.3 | 0.43 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 7-5 | 58.3 | 19.5 | 15.2 | 0.19 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.7 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.8 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.1 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.1 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.1 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.1 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -28.1 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -28.1 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.8 | -4.5 | 0.5 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 50.8 | 90.9 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.8 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 6.1 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -28.1 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.6 | 90.9 | 0.0 |
