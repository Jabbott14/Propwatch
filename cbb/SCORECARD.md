# CBB scorecard

Generated 2026-12-30 15:44 UTC. 2080 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1381 on or after it (forward).**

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
last number before tip. Break-even at -110 is 52.4%; PROMOTE/DROP z is against the
break-even of the prices actually taken (`breakeven_pct` in summary.json), so
moneyline favourites and dogs are not judged as if they were -110. EARLY rows
count only games whose opening line the collector saw (`caught`); the rest are
the `first seen late` slice. CLV = points of closing-line
value; positive means the number you would have taken beat the close.

`expected %` is the base rate of the sides that signal actually picked, measured
on this sample. `edge` is hit% minus that. A signal that is structurally long
favourites or overs beats 50% whenever those run, which is not an edge -- this
sample ran **48.1% favourites** (n=2077) and **50.0% overs** (n=2080) and **72.9% moneyline favourites** (n=1841).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1381 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-77 | 40.3 | 37.3 | 3.0 | +9.83 | 7.6 | 0.33 | 39.5 | no edge shown yet |
| pin_move | both | 24-37 | 39.3 | 51.4 | -12.0 | -14.43 | -23.7 | 0.31 | 44.3 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.2 | 3.0 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1114-1011 | 52.4 | 49.7 | 2.7 | -28.72 | -1.4 | 0.03 | 37.9 | no edge shown yet |
| rlm_ratio | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | no edge shown yet |
| money_level | both | 198-122 | 61.9 | 58.6 | 3.2 | -4.22 | -1.3 | -0.07 | 38.1 | no edge shown yet |
| sharp_gap | both | 156-134 | 53.8 | 49.6 | 4.2 | +16.38 | 5.6 | 0.1 | 40.0 | no edge shown yet |
| money_moving | both | 114-98 | 53.8 | 49.3 | 4.5 | +23.36 | 11.0 | 0.34 | 43.9 | no edge shown yet |
| pin_value | both | 40-47 | 46.0 | 50.1 | -4.1 | -11.35 | -13.1 | 0.14 | 37.9 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 538-509 | 51.4 | 52.8 | -1.4 | -76.64 | -7.3 | 0.52 | 47.9 | DROP: below break-even |
| follow_move+money_level | both | 91-36 | 71.7 | 58.9 | 12.7 | +16.49 | 13.0 | 0.25 | 42.5 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 79-57 | 58.1 | 48.3 | 9.8 | +31.22 | 23.0 | 0.33 | 42.6 | no edge shown yet |
| money_level+sharp_gap | both | 112-67 | 62.6 | 56.3 | 6.3 | +3.13 | 1.7 | 0.01 | 38.5 | no edge shown yet |
| follow_move+money_moving | both | 53-41 | 56.4 | 47.9 | 8.5 | +30.37 | 32.3 | 0.6 | 45.7 | no edge shown yet |
| money_level+money_moving | both | 69-41 | 62.7 | 55.4 | 7.4 | +8.0 | 7.3 | 0.34 | 45.5 | no edge shown yet |
| consensus_gap+money_level | both | 53-33 | 61.6 | 64.2 | -2.6 | -9.27 | -10.8 | -0.08 | 37.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 52-77 | 40.3 | 37.3 | 3.0 | +9.83 | 7.6 | 0.33 | 39.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-23 | 45.2 | 34.9 | 10.4 | +24.87 | 59.2 | -0.04 | 40.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-30 | 44.4 | 37.0 | 7.5 | +22.64 | 41.9 | 0.2 | 40.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 87-53 | 62.1 | 55.8 | 6.4 | +16.11 | 11.5 | 0.94 | 54.3 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 38.7 | 6.3 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 17-14 | 54.8 | 34.7 | 20.1 | +32.43 | 104.6 | 1.14 | 58.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 71-57 | 55.5 | 47.0 | 8.5 | +34.39 | 26.9 | 0.45 | 48.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 22-14 | 61.1 | 54.4 | 6.7 | +7.99 | 22.2 | 1.09 | 58.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-27 | 55.0 | 57.1 | -2.1 | -2.33 | -3.9 | -0.04 | 38.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 39.5 | 1.6 | +1.43 | 8.4 | 1.09 | 64.7 | keep collecting (17/30) |
| follow_move+pin_move | both | 11-17 | 39.3 | 49.9 | -10.6 | -6.02 | -21.5 | 0.16 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 39.0 | 11.0 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 38.6 | -13.6 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.2 | 3.0 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 35.8 | 1.7 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 35.4 | 0.3 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.1 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.6 | 3.4 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.8 | 6.1 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.2 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.6 | 1.7 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.6 | 7.4 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.6 | -30.3 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 34.9 | 65.1 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.7 | -35.7 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.1 | 8.7 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 53.0 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.4 | -36.4 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.9 | -19.9 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-56 | 31.7 | 30.1 | 1.6 | +6.79 | 8.3 | 0.29 | 35.4 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-20 | 54.5 | 49.8 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 55.7 | -18.2 | -3.88 | -24.3 | 0.58 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.4 | -5.2 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 52.1 | 47.9 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 405-342 | 54.2 | 49.0 | 5.2 | -14.32 | -1.9 | -0.05 | 40.3 | no edge shown yet |
| follow_move | spread | 309-298 | 50.9 | 50.3 | 0.6 | -9.11 | -1.5 | -0.04 | 29.0 | no edge shown yet |
| follow_move | total | 400-371 | 51.9 | 50.0 | 1.9 | -5.28 | -0.7 | 0.17 | 42.7 | no edge shown yet |
| rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 13-6 | 68.4 | 49.8 | 18.6 | +5.95 | 31.3 | 0.58 | 57.9 | keep collecting (19/30) |
| money_level | moneyline | 118-52 | 69.4 | 66.2 | 3.2 | -6.78 | -4.0 | -0.09 | 39.4 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.0 | -9.0 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 74-61 | 54.8 | 50.1 | 4.7 | +6.03 | 4.5 | -0.1 | 37.8 | no edge shown yet |
| sharp_gap | moneyline | 85-68 | 55.6 | 49.3 | 6.3 | +17.67 | 11.6 | -0.14 | 39.2 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.3 | -29.3 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 68-54 | 55.7 | 50.0 | 5.7 | +8.02 | 6.6 | 0.3 | 40.2 | no edge shown yet |
| money_moving | moneyline | 58-47 | 55.2 | 48.5 | 6.7 | +23.3 | 22.2 | 0.37 | 46.7 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.3 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 52-43 | 54.7 | 50.0 | 4.7 | +4.4 | 4.6 | 0.24 | 41.1 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.6 | -9.1 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-19 | 54.8 | 50.1 | 4.7 | +1.73 | 4.1 | -0.12 | 38.1 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 244-242 | 50.2 | 56.3 | -6.1 | -69.61 | -14.3 | 0.58 | 50.4 | DROP: below break-even |
| consensus_gap | spread | 128-106 | 54.7 | 49.4 | 5.3 | +4.52 | 1.9 | 0.29 | 40.2 | no edge shown yet |
| consensus_gap | total | 166-161 | 50.8 | 50.0 | 0.7 | -11.54 | -3.5 | 0.58 | 49.5 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.5 | 1.2 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-56 | 31.7 | 30.1 | 1.6 | +6.79 | 8.3 | 0.29 | 35.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 43-29 | 59.7 | 46.9 | 12.9 | +26.26 | 36.5 | 0.07 | 36.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 28.9 | 7.8 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 28.8 | 7.6 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 51-25 | 67.1 | 60.7 | 6.4 | +11.8 | 15.5 | 0.94 | 52.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.9 | 12.7 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.5 | 5.4 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 38-16 | 70.4 | 60.9 | 9.5 | +4.9 | 9.1 | 0.55 | 46.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 67-29 | 69.8 | 61.8 | 8.0 | +0.35 | 0.4 | -0.14 | 37.5 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 37-30 | 55.2 | 44.3 | 11.0 | +30.48 | 45.5 | 0.48 | 50.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 54-14 | 79.4 | 66.6 | 12.8 | +4.78 | 7.0 | 0.16 | 36.8 | no edge shown yet |
| follow_move+money_moving | moneyline | 29-22 | 56.9 | 46.0 | 10.9 | +27.37 | 53.7 | 0.52 | 41.2 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 32.6 | 5.9 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 12-11 | 52.2 | 29.3 | 22.8 | +30.89 | 134.3 | 1.06 | 56.5 | keep collecting (23/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-6 | 40.0 | 31.9 | 8.1 | +2.66 | 26.6 | 0.46 | 50.0 | keep collecting (10/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-7 | 22.2 | 27.4 | -5.2 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-7 | 22.2 | 27.4 | -5.2 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-3 | 40.0 | 27.4 | 12.6 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 27.4 | 12.6 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 2-3 | 40.0 | 27.4 | 12.6 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-4 | 33.3 | 50.0 | -16.7 | -1.28 | -21.3 | -0.58 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.5 | -24.2 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 36.4 | -36.4 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.5 | -25.8 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 72.6 | -6.0 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 27.4 | 72.6 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.4 | -27.4 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 27.4 | -27.4 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-4 | 50.0 | 49.5 | 0.5 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | spread | 2-3 | 40.0 | 51.2 | -11.2 | -1.13 | -22.6 | 1.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.3 | -32.6 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 49.0 | -24.0 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.3 | -27.1 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.8 | 1.2 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 5-8 | 38.5 | 49.5 | -11.1 | -3.64 | -28.0 | 0.38 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.0 | -1.0 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 47.9 | -47.9 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 47.9 | -47.9 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 52.1 | 47.9 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 52.1 | 47.9 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.1 | -2.1 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 33-18 | 64.7 | 50.1 | 14.6 | +12.03 | 23.6 | 0.33 | 52.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 34-23 | 59.6 | 50.0 | 9.7 | +8.19 | 14.4 | 0.56 | 50.9 | no edge shown yet |
| money_level+sharp_gap | total | 42-29 | 59.2 | 50.1 | 9.0 | +9.09 | 12.8 | 0.11 | 40.8 | no edge shown yet |
| follow_move+money_moving | total | 22-16 | 57.9 | 50.0 | 7.9 | +4.13 | 10.9 | 0.61 | 52.6 | no edge shown yet |
| money_level+money_moving | total | 30-20 | 60.0 | 50.1 | 9.9 | +7.19 | 14.4 | 0.02 | 44.0 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-20 | 54.5 | 49.8 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-6 | 68.4 | 49.8 | 18.6 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.8 | 16.8 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.8 | 10.2 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 13-6 | 68.4 | 49.8 | 18.6 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.8 | 8.5 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 49.8 | 21.6 | +2.54 | 36.4 | 0.86 | 57.1 | keep collecting (7/30) |
| money_moving+sharp_gap | total | 33-20 | 62.3 | 50.0 | 12.3 | +10.0 | 18.9 | 0.3 | 43.4 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 31-20 | 60.8 | 50.0 | 10.8 | +7.95 | 15.6 | 1.08 | 62.7 | no edge shown yet |
| consensus_gap+money_level | total | 7-11 | 38.9 | 50.2 | -11.3 | -4.75 | -26.4 | 0.0 | 22.2 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 6-11 | 35.3 | 50.1 | -14.8 | -5.62 | -33.1 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.8 | -16.5 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.8 | 0.2 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.8 | -16.5 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.1 | 24.9 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-6 | 62.5 | 50.1 | 12.4 | +3.02 | 18.9 | 0.06 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.2 | -16.8 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-3 | 70.0 | 50.1 | 19.9 | +3.25 | 32.5 | 0.5 | 40.0 | keep collecting (10/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.1 | -3.4 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.54 | -11.9 | 1.0 | 61.5 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.9 | 35.8 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.1 | -0.1 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.2 | -50.2 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 528-762 | 40.9 | 40.9 | 0.1 | -90.07 | -7.0 |  |  | no edge shown yet |
| pin_move | both | 1067-1037 | 50.7 | 49.4 | 1.3 | +4.37 | 0.2 |  |  | no edge shown yet |
| money_delta | both | 592-724 | 45.0 | 43.5 | 1.5 | -40.31 | -3.1 |  |  | no edge shown yet |
| pin_rlm | both | 270-350 | 43.5 | 40.5 | 3.0 | +4.27 | 0.7 |  |  | no edge shown yet |
| follow_move | both | 1660-1626 | 50.5 | 49.7 | 0.8 | -147.11 | -4.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 374-505 | 42.5 | 41.5 | 1.1 | -43.0 | -4.9 |  |  | no edge shown yet |
| money_level | both | 2183-1660 | 56.8 | 55.9 | 0.9 | -181.67 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | both | 1743-1923 | 47.5 | 48.2 | -0.6 | -287.96 | -7.9 |  |  | DROP: below break-even |
| money_moving | both | 1749-1920 | 47.7 | 48.3 | -0.7 | -287.64 | -7.8 |  |  | DROP: below break-even |
| pin_value | both | 736-671 | 52.3 | 49.2 | 3.1 | +24.06 | 1.7 |  |  | no edge shown yet |
| book_lag | both | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | both | 619-521 | 54.3 | 53.9 | 0.4 | -72.1 | -6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 780-755 | 50.8 | 49.3 | 1.5 | +10.96 | 0.7 |  |  | no edge shown yet |
| money_delta+money_moving | both | 441-596 | 42.5 | 42.3 | 0.2 | -53.83 | -5.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 438-590 | 42.6 | 42.2 | 0.4 | -50.39 | -4.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1690-1871 | 47.5 | 48.2 | -0.7 | -274.09 | -7.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 433-251 | 63.3 | 61.7 | 1.6 | -15.69 | -2.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 528-762 | 40.9 | 40.9 | 0.1 | -90.07 | -7.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 272-313 | 46.5 | 42.2 | 4.3 | +37.1 | 6.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 203-150 | 57.5 | 55.2 | 2.3 | -8.74 | -2.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 898-657 | 57.7 | 56.4 | 1.3 | -56.92 | -3.7 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1120-980 | 53.3 | 53.5 | -0.1 | -140.71 | -6.7 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1115-979 | 53.2 | 53.3 | -0.1 | -142.19 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 260-247 | 51.3 | 52.2 | -0.9 | -31.95 | -6.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 156-118 | 56.9 | 53.8 | 3.1 | +13.31 | 4.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 189-168 | 52.9 | 48.5 | 4.5 | +21.34 | 6.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 257-248 | 50.9 | 51.6 | -0.7 | -32.49 | -6.4 |  |  | no edge shown yet |
| follow_move+money_moving | both | 837-907 | 48.0 | 48.0 | -0.0 | -101.12 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 271-208 | 56.6 | 49.9 | 6.7 | +43.98 | 9.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 840-918 | 47.8 | 47.9 | -0.1 | -108.65 | -6.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 538-466 | 53.6 | 53.7 | -0.1 | -32.31 | -3.2 |  |  | no edge shown yet |
| money_level+pin_value | both | 375-338 | 52.6 | 50.3 | 2.3 | -10.31 | -1.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 560-591 | 48.7 | 47.7 | 0.9 | -0.63 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 339-321 | 51.4 | 48.6 | 2.8 | +8.5 | 1.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 348-301 | 53.6 | 49.9 | 3.7 | +9.66 | 1.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 554-600 | 48.0 | 47.6 | 0.4 | -11.83 | -1.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 341-329 | 50.9 | 48.6 | 2.3 | +2.2 | 0.3 |  |  | no edge shown yet |
| follow_move+money_delta | both | 289-369 | 43.9 | 43.3 | 0.6 | -41.98 | -6.4 |  |  | no edge shown yet |
| money_delta+pin_move | both | 202-221 | 47.8 | 44.5 | 3.2 | +11.51 | 2.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 170-244 | 41.1 | 40.1 | 1.0 | -27.06 | -6.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 374-505 | 42.5 | 41.5 | 1.1 | -43.0 | -4.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 289-413 | 41.2 | 40.4 | 0.8 | -31.49 | -4.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 367-490 | 42.8 | 41.6 | 1.2 | -35.61 | -4.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 236-361 | 39.5 | 39.2 | 0.4 | -28.59 | -4.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 289-422 | 40.6 | 40.3 | 0.3 | -39.84 | -5.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 374-505 | 42.5 | 41.5 | 1.1 | -43.0 | -4.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 141-160 | 46.8 | 47.3 | -0.5 | -25.65 | -8.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 34-61 | 35.8 | 38.7 | -2.9 | -27.83 | -29.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 33-33 | 50.0 | 39.4 | 10.6 | -0.11 | -0.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 188-270 | 41.0 | 41.3 | -0.2 | -37.18 | -8.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 25-33 | 43.1 | 40.3 | 2.8 | -7.26 | -12.5 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 70-60 | 53.8 | 46.8 | 7.0 | +5.07 | 3.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 266-338 | 44.0 | 40.6 | 3.5 | +12.16 | 2.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 270-350 | 43.5 | 40.5 | 3.0 | +4.27 | 0.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 107-112 | 48.9 | 46.7 | 2.2 | -12.0 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 64-58 | 52.5 | 40.3 | 12.2 | +27.0 | 22.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 224-257 | 46.6 | 41.2 | 5.3 | +37.53 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 135-193 | 41.2 | 40.1 | 1.0 | -17.52 | -5.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 259-276 | 48.4 | 42.5 | 5.9 | +58.15 | 10.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 226-237 | 48.8 | 43.0 | 5.8 | +49.24 | 10.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 144-189 | 43.2 | 38.7 | 4.6 | +30.68 | 9.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 224-257 | 46.6 | 41.2 | 5.3 | +37.53 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_value | both | 124-102 | 54.9 | 47.1 | 7.8 | +31.01 | 13.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 77-72 | 51.7 | 48.4 | 3.3 | +8.48 | 5.7 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 65-49 | 57.0 | 48.1 | 8.9 | +10.47 | 9.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | both | 71-63 | 53.0 | 46.2 | 6.8 | +2.69 | 2.0 |  |  | no edge shown yet |
| book_lag+money_delta | both | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | both | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | both | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 152-391 | 28.0 | 28.0 | 0.0 | -67.05 | -12.3 |  |  | no edge shown yet |
| rlm_quiet | spread | 122-123 | 49.8 | 51.1 | -1.3 | -9.61 | -3.9 |  |  | no edge shown yet |
| rlm_quiet | total | 254-248 | 50.6 | 49.8 | 0.8 | -13.41 | -2.7 |  |  | no edge shown yet |
| pin_move | moneyline | 247-270 | 47.8 | 47.1 | 0.7 | +25.22 | 4.9 |  |  | no edge shown yet |
| pin_move | spread | 398-382 | 51.0 | 50.3 | 0.7 | -19.5 | -2.5 |  |  | no edge shown yet |
| pin_move | total | 422-385 | 52.3 | 50.0 | 2.3 | -1.35 | -0.2 |  |  | no edge shown yet |
| money_delta | moneyline | 129-293 | 30.6 | 29.2 | 1.4 | -31.77 | -7.5 |  |  | no edge shown yet |
| money_delta | spread | 199-201 | 49.8 | 50.7 | -0.9 | -20.6 | -5.2 |  |  | no edge shown yet |
| money_delta | total | 264-230 | 53.4 | 49.9 | 3.6 | +12.06 | 2.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 75-203 | 27.0 | 28.8 | -1.9 | -27.19 | -9.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 59-41 | 59.0 | 50.5 | 8.5 | +12.35 | 12.4 |  |  | no edge shown yet |
| pin_rlm | total | 136-106 | 56.2 | 49.8 | 6.4 | +19.11 | 7.9 |  |  | no edge shown yet |
| follow_move | moneyline | 566-580 | 49.4 | 48.9 | 0.5 | -101.55 | -8.9 |  |  | DROP: below break-even |
| follow_move | spread | 490-474 | 50.8 | 50.3 | 0.5 | -24.05 | -2.5 |  |  | no edge shown yet |
| follow_move | total | 604-572 | 51.4 | 50.0 | 1.4 | -21.51 | -1.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 97-253 | 27.7 | 28.5 | -0.8 | -44.75 | -12.8 |  |  | DROP: below break-even |
| rlm_ratio | spread | 70-67 | 51.1 | 50.6 | 0.5 | -3.34 | -2.4 |  |  | no edge shown yet |
| rlm_ratio | total | 207-185 | 52.8 | 49.9 | 3.0 | +5.09 | 1.3 |  |  | no edge shown yet |
| money_level | moneyline | 872-367 | 70.4 | 68.7 | 1.7 | -68.03 | -5.5 |  |  | DROP: below break-even |
| money_level | spread | 639-598 | 51.7 | 49.5 | 2.1 | -22.18 | -1.8 |  |  | no edge shown yet |
| money_level | total | 672-695 | 49.2 | 50.1 | -1.0 | -91.46 | -6.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 498-650 | 43.4 | 44.4 | -1.0 | -144.22 | -12.6 |  |  | DROP: below break-even |
| sharp_gap | spread | 601-614 | 49.5 | 49.8 | -0.3 | -71.41 | -5.9 |  |  | DROP: below break-even |
| sharp_gap | total | 644-659 | 49.4 | 50.0 | -0.5 | -72.33 | -5.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 503-640 | 44.0 | 44.9 | -0.9 | -137.78 | -12.1 |  |  | DROP: below break-even |
| money_moving | spread | 605-610 | 49.8 | 49.8 | -0.0 | -63.73 | -5.2 |  |  | DROP: below break-even |
| money_moving | total | 641-670 | 48.9 | 50.0 | -1.1 | -86.13 | -6.6 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-67 | 28.7 | 37.5 | -8.8 | +1.28 | 1.4 |  |  | no edge shown yet |
| pin_value | spread | 326-285 | 53.4 | 50.0 | 3.3 | -1.71 | -0.3 |  |  | no edge shown yet |
| pin_value | total | 383-319 | 54.6 | 50.0 | 4.5 | +24.49 | 3.5 |  |  | no edge shown yet |
| book_lag | spread | 0-2 | 0.0 | 52.1 | -52.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 336-279 | 54.6 | 57.2 | -2.6 | -78.91 | -12.8 |  |  | no edge shown yet |
| consensus_gap | spread | 115-105 | 52.3 | 49.6 | 2.6 | -5.97 | -2.7 |  |  | no edge shown yet |
| consensus_gap | total | 168-137 | 55.1 | 50.1 | 5.0 | +12.77 | 4.2 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 284-110 | 72.1 | 70.4 | 1.6 | -4.89 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 197-215 | 47.8 | 46.8 | 1.0 | +18.66 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 152-391 | 28.0 | 28.0 | 0.0 | -67.05 | -12.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 80-133 | 37.6 | 28.0 | 9.5 | +39.7 | 18.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 106-85 | 55.5 | 59.6 | -4.1 | -29.48 | -15.4 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 371-161 | 69.7 | 68.8 | 0.9 | -38.11 | -7.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 470-620 | 43.1 | 44.2 | -1.1 | -129.64 | -11.9 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 240-324 | 42.6 | 43.7 | -1.2 | -62.32 | -11.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 239-327 | 42.2 | 43.4 | -1.1 | -65.55 | -11.6 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 344-193 | 64.1 | 64.2 | -0.1 | -52.99 | -9.9 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 338-193 | 63.7 | 63.8 | -0.2 | -56.5 | -10.6 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 97-253 | 27.7 | 28.5 | -0.8 | -44.75 | -12.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 82-221 | 27.1 | 27.7 | -0.6 | -30.04 | -9.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 95-243 | 28.1 | 28.6 | -0.5 | -37.77 | -11.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 76-210 | 26.6 | 27.4 | -0.8 | -25.08 | -8.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 84-223 | 27.4 | 27.5 | -0.2 | -29.56 | -9.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 97-253 | 27.7 | 28.5 | -0.8 | -44.75 | -12.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 126-131 | 49.0 | 54.5 | -5.5 | -34.27 | -13.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-44 | 12.0 | 28.3 | -16.3 | -35.97 | -71.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 8-25 | 24.2 | 28.8 | -4.5 | -14.41 | -43.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 122-132 | 48.0 | 53.4 | -5.4 | -35.68 | -14.0 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 8-21 | 27.6 | 30.5 | -2.9 | -10.42 | -35.9 |  |  | keep collecting (29/30) |
| money_level+pin_rlm | moneyline | 12-20 | 37.5 | 37.3 | 0.2 | -7.75 | -24.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 74-194 | 27.6 | 28.7 | -1.1 | -19.5 | -7.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 75-203 | 27.0 | 28.8 | -1.9 | -27.19 | -9.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-28 | 34.9 | 37.9 | -3.0 | +8.79 | 20.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 16-33 | 32.7 | 34.8 | -2.1 | -15.66 | -32.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 65-39 | 62.5 | 60.0 | 2.5 | +12.2 | 11.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 126-84 | 60.0 | 67.4 | -7.4 | -21.6 | -10.3 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 19-40 | 32.2 | 29.7 | 2.5 | +4.8 | 8.1 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 66-165 | 28.6 | 30.5 | -1.9 | -42.34 | -18.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 65-136 | 32.3 | 29.0 | 3.4 | +12.78 | 6.4 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 111-271 | 29.1 | 28.9 | 0.1 | -29.55 | -7.7 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 38-84 | 31.1 | 30.3 | 0.8 | -0.9 | -0.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 38-120 | 24.1 | 29.4 | -5.3 | -33.2 | -21.0 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 53-137 | 27.9 | 28.1 | -0.2 | -27.93 | -14.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 50-146 | 25.5 | 29.5 | -3.9 | -39.46 | -20.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 112-268 | 29.5 | 28.8 | 0.7 | -25.51 | -6.7 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 106-164 | 39.3 | 40.3 | -1.0 | +14.46 | 5.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 64-129 | 33.2 | 29.3 | 3.9 | +26.68 | 13.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 55-103 | 34.8 | 29.4 | 5.4 | +26.72 | 16.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 103-171 | 37.6 | 39.8 | -2.2 | +7.9 | 2.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 52-115 | 31.1 | 27.4 | 3.8 | +19.99 | 12.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 65-136 | 32.3 | 29.0 | 3.4 | +12.78 | 6.4 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-15 | 25.0 | 43.2 | -18.2 | -0.06 | -0.3 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | moneyline | 3-9 | 25.0 | 27.4 | -2.4 | +4.6 | 38.3 |  |  | keep collecting (12/30) |
| money_delta+money_level | moneyline | 22-35 | 38.6 | 35.3 | 3.3 | -8.33 | -14.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.3 | -26.0 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-19 | 29.6 | 44.1 | -14.5 | -10.13 | -37.5 |  |  | keep collecting (27/30) |
| money_delta+pin_value | moneyline | 7-24 | 22.6 | 27.4 | -4.8 | +4.38 | 14.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 14-40 | 25.9 | 33.2 | -7.3 | +1.99 | 3.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-42 | 25.0 | 34.7 | -9.7 | -0.01 | -0.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-20 | 13.0 | 27.4 | -14.3 | -15.36 | -66.8 |  |  | keep collecting (23/30) |
| pin_value+rlm_ratio | moneyline | 2-8 | 20.0 | 27.4 | -7.4 | -5.0 | -50.0 |  |  | keep collecting (10/30) |
| follow_move+pin_move | spread | 266-243 | 52.3 | 50.4 | 1.9 | +0.58 | 0.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 597-606 | 49.6 | 49.8 | -0.2 | -67.02 | -5.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 122-123 | 49.8 | 51.1 | -1.3 | -9.61 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 465-450 | 50.8 | 49.6 | 1.3 | -30.56 | -3.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 468-457 | 50.6 | 49.6 | 1.0 | -34.87 | -3.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 65-68 | 48.9 | 51.1 | -2.2 | -7.77 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 82-67 | 55.0 | 49.8 | 5.3 | +3.73 | 2.5 |  |  | no edge shown yet |
| follow_move+money_level | spread | 223-202 | 52.5 | 49.9 | 2.6 | +1.25 | 0.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 237-222 | 51.6 | 50.2 | 1.5 | -5.94 | -1.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 234-225 | 51.0 | 50.1 | 0.8 | -11.72 | -2.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 196-174 | 53.0 | 49.9 | 3.1 | +3.17 | 0.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 209-190 | 52.4 | 50.1 | 2.3 | -1.08 | -0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 207-190 | 52.1 | 50.1 | 2.0 | -2.9 | -0.7 |  |  | no edge shown yet |
| money_delta+money_level | spread | 64-67 | 48.9 | 50.3 | -1.5 | -9.32 | -7.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 128-137 | 48.3 | 50.5 | -2.2 | -21.54 | -8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 124-135 | 47.9 | 50.5 | -2.6 | -23.14 | -8.9 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 51-48 | 51.5 | 49.2 | 2.3 | -4.07 | -4.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 52-52 | 50.0 | 49.5 | 0.5 | -7.09 | -6.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 53-53 | 50.0 | 49.5 | 0.5 | -7.26 | -6.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 151-130 | 53.7 | 49.5 | 4.2 | +0.64 | 0.2 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 150-137 | 52.3 | 49.8 | 2.4 | -6.93 | -2.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 151-138 | 52.2 | 49.8 | 2.4 | -7.1 | -2.5 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 83-77 | 51.9 | 50.9 | 0.9 | -0.96 | -0.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 70-67 | 51.1 | 50.6 | 0.5 | -3.34 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 30-31 | 49.2 | 50.8 | -1.7 | -3.9 | -6.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 70-67 | 51.1 | 50.6 | 0.5 | -3.34 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 70-67 | 51.1 | 50.6 | 0.5 | -3.34 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 99-67 | 59.6 | 50.3 | 9.3 | +19.96 | 12.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 149-126 | 54.2 | 50.3 | 3.9 | +4.37 | 1.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 39-36 | 52.0 | 50.1 | 1.9 | -2.15 | -2.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 29-20 | 59.2 | 50.0 | 9.2 | +5.2 | 10.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 7-7 | 50.0 | 51.2 | -1.2 | -0.91 | -6.5 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.2 | -5.9 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 36-32 | 52.9 | 51.1 | 1.8 | +1.2 | 1.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 41-39 | 51.2 | 51.0 | 0.2 | -1.47 | -1.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 20-18 | 52.6 | 51.1 | 1.5 | +0.31 | 0.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 37-40 | 48.1 | 51.0 | -2.9 | -6.15 | -8.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-10 | 54.5 | 50.6 | 4.0 | +0.47 | 2.1 |  |  | keep collecting (22/30) |
| money_delta+pin_move | spread | 63-58 | 52.1 | 50.9 | 1.2 | -1.09 | -0.9 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 51-37 | 58.0 | 50.7 | 7.3 | +7.82 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 59-41 | 59.0 | 50.5 | 8.5 | +12.35 | 12.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 59-41 | 59.0 | 50.5 | 8.5 | +12.35 | 12.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 22-13 | 62.9 | 50.6 | 12.2 | +6.34 | 18.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 59-41 | 59.0 | 50.5 | 8.5 | +12.35 | 12.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.9 | 20.5 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 41-37 | 52.6 | 50.3 | 2.3 | +0.33 | 0.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 53-38 | 58.2 | 50.5 | 7.7 | +9.99 | 11.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 17-10 | 63.0 | 50.8 | 12.1 | +4.92 | 18.2 |  |  | keep collecting (27/30) |
| follow_move+pin_rlm | spread | 45-31 | 59.2 | 50.5 | 8.7 | +9.81 | 12.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 26-20 | 56.5 | 50.9 | 5.6 | +3.44 | 7.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 16-11 | 59.3 | 51.1 | 8.1 | +3.61 | 13.4 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_ratio | spread | 45-31 | 59.2 | 50.5 | 8.7 | +9.81 | 12.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 32-19 | 62.7 | 50.0 | 12.7 | +10.0 | 19.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| book_lag+money_delta | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 202-188 | 51.8 | 49.9 | 1.9 | -2.74 | -0.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 202-187 | 51.9 | 49.9 | 2.1 | -1.74 | -0.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 623-645 | 49.1 | 50.0 | -0.8 | -77.43 | -6.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 254-248 | 50.6 | 49.8 | 0.8 | -13.41 | -2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 68-45 | 60.2 | 50.1 | 10.1 | +15.54 | 13.8 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | total | 98-93 | 51.3 | 50.2 | 1.1 | -6.74 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 82-64 | 56.2 | 50.0 | 6.1 | +9.41 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 52-43 | 54.7 | 50.1 | 4.7 | +3.26 | 3.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 92-73 | 55.8 | 50.1 | 5.7 | +8.82 | 5.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 82-63 | 56.6 | 50.0 | 6.5 | +10.45 | 7.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 304-294 | 50.8 | 50.1 | 0.7 | -20.06 | -3.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 360-361 | 49.9 | 50.0 | -0.0 | -32.87 | -4.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 317-297 | 51.6 | 50.0 | 1.6 | -8.28 | -1.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 167-126 | 57.0 | 50.0 | 7.0 | +24.09 | 8.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 367-366 | 50.1 | 50.0 | 0.1 | -31.38 | -4.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 311-337 | 48.0 | 50.1 | -2.1 | -57.16 | -8.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 216-208 | 50.9 | 50.1 | 0.8 | -13.88 | -3.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 216-194 | 52.7 | 50.1 | 2.5 | -1.89 | -0.5 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 309-329 | 48.4 | 50.1 | -1.7 | -50.83 | -8.0 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 245-237 | 50.8 | 50.0 | 0.9 | -14.01 | -2.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 175-144 | 54.9 | 50.0 | 4.8 | +13.44 | 4.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 191-156 | 55.0 | 50.0 | 5.0 | +15.43 | 4.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 244-239 | 50.5 | 50.0 | 0.5 | -16.84 | -3.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 176-149 | 54.2 | 50.0 | 4.1 | +9.31 | 2.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 140-127 | 52.4 | 49.9 | 2.6 | +1.32 | 0.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 101-79 | 56.1 | 49.9 | 6.2 | +13.5 | 7.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 81-75 | 51.9 | 49.8 | 2.1 | -0.32 | -0.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 127-112 | 53.1 | 49.8 | 3.3 | +5.18 | 2.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 207-185 | 52.8 | 49.9 | 3.0 | +5.09 | 1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 108-93 | 53.7 | 49.9 | 3.9 | +6.18 | 3.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 166-153 | 52.0 | 49.8 | 2.2 | +0.02 | 0.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 202-180 | 52.9 | 49.9 | 3.0 | +5.5 | 1.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 140-133 | 51.3 | 49.8 | 1.5 | -3.81 | -1.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 168-159 | 51.4 | 49.8 | 1.5 | -4.12 | -1.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 207-185 | 52.8 | 49.9 | 3.0 | +5.09 | 1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 33-8 | 80.5 | 49.9 | 30.6 | +21.73 | 53.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.8 | 17.9 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 20-6 | 76.9 | 49.9 | 27.0 | +11.99 | 46.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | total | 66-41 | 61.7 | 49.9 | 11.8 | +18.81 | 17.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 55-40 | 57.9 | 49.8 | 8.1 | +10.11 | 10.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 46-31 | 59.7 | 49.9 | 9.9 | +10.55 | 13.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 114-90 | 55.9 | 49.8 | 6.0 | +14.93 | 7.3 |  |  | no edge shown yet |
| money_delta+money_level | total | 55-58 | 48.7 | 49.9 | -1.3 | -8.0 | -7.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 71-53 | 57.3 | 49.8 | 7.4 | +12.24 | 9.9 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 26-21 | 55.3 | 49.9 | 5.4 | +2.82 | 6.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 50-42 | 54.3 | 49.9 | 4.4 | +3.33 | 3.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 133-103 | 56.4 | 49.8 | 6.5 | +19.3 | 8.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 136-106 | 56.2 | 49.8 | 6.4 | +19.11 | 7.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 118-96 | 55.1 | 49.9 | 5.3 | +12.53 | 5.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 114-90 | 55.9 | 49.8 | 6.0 | +14.93 | 7.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 136-106 | 56.2 | 49.8 | 6.4 | +19.11 | 7.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 76-63 | 54.7 | 49.8 | 4.8 | +7.08 | 5.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-6 | 64.7 | 49.9 | 14.8 | +3.94 | 23.2 |  |  | keep collecting (17/30) |
| pin_rlm+pin_value | total | 46-30 | 60.5 | 49.8 | 10.7 | +11.71 | 15.4 |  |  | no edge shown yet |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The engine was built by looking at these, so a strong record here is expected and proves nothing. n=699 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 23-20 | 53.5 | 34.3 | 19.2 | +14.44 | 33.6 | 0.43 | 48.8 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| pin_move | both | 3-5 | 37.5 | 41.7 | -4.2 | -2.21 | -27.7 | 0.4 | 62.5 | keep collecting (8/30) |
| money_delta | both | 7-6 | 53.8 | 41.2 | 12.6 | +2.82 | 21.7 | -0.52 | 30.8 | keep collecting (13/30) |
| pin_rlm | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | both | 360-313 | 53.5 | 52.2 | 1.2 | -37.92 | -5.6 | 0.2 | 42.6 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | both | 23-10 | 69.7 | 37.3 | 32.4 | +16.84 | 51.0 | 0.69 | 60.6 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level | both | 98-70 | 58.3 | 59.5 | -1.2 | -16.17 | -9.6 | -0.43 | 37.5 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | both | 87-75 | 53.7 | 48.0 | 5.7 | -0.75 | -0.5 | 0.19 | 45.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 58-57 | 50.4 | 51.6 | -1.2 | -12.59 | -10.9 | 0.24 | 45.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | both | 21-18 | 53.8 | 49.3 | 4.6 | +0.7 | 1.8 | -0.06 | 35.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 1-3 | 25.0 | 51.4 | -26.4 | -2.09 | -52.3 | -1.0 | 25.0 | keep collecting (4/30) |
| consensus_gap | both | 174-221 | 44.1 | 47.4 | -3.4 | -47.8 | -12.1 | 0.39 | 45.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | both | 19-27 | 41.3 | 50.3 | -9.0 | -10.24 | -22.3 | 0.73 | 56.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 18-15 | 54.5 | 66.9 | -12.4 | -4.32 | -13.1 | -0.22 | 42.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 6-14 | 30.0 | 52.1 | -22.1 | -10.47 | -52.4 | 0.38 | 45.0 | keep collecting (20/30) |
| consensus_gap+sharp_gap | both | 14-27 | 34.1 | 47.1 | -12.9 | -17.26 | -42.1 | 0.69 | 46.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+money_moving | both | 32-27 | 54.2 | 59.4 | -5.1 | -8.32 | -14.1 | -0.06 | 52.5 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+sharp_gap | both | 54-36 | 60.0 | 56.4 | 3.6 | -2.97 | -3.3 | -0.2 | 43.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | both | 33-33 | 50.0 | 48.9 | 1.1 | -5.53 | -8.4 | 0.3 | 48.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | both | 55-25 | 68.8 | 60.7 | 8.0 | +1.7 | 2.1 | -0.09 | 45.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_delta | both | 3-4 | 42.9 | 40.1 | 2.8 | +1.25 | 17.8 | 0.34 | 57.1 | keep collecting (7/30) |
| follow_move+money_moving | both | 34-22 | 60.7 | 52.4 | 8.3 | +5.1 | 9.1 | 0.72 | 58.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+sharp_gap | both | 49-22 | 69.0 | 49.0 | 20.1 | +18.14 | 25.6 | 0.48 | 52.1 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 2-2 | 50.0 | 44.3 | 5.7 | +0.55 | 13.7 | 1.7 | 75.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 6-6 | 50.0 | 40.4 | 9.6 | +1.91 | 15.9 | -0.56 | 33.3 | keep collecting (12/30) |
| money_delta+sharp_gap | both | 5-4 | 55.6 | 39.7 | 15.8 | +3.0 | 33.4 | -0.74 | 44.4 | keep collecting (9/30) |
| follow_move+pin_value | both | 7-3 | 70.0 | 49.6 | 20.4 | +3.07 | 30.7 | -0.33 | 40.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | both | 23-20 | 53.5 | 34.3 | 19.2 | +14.44 | 33.6 | 0.43 | 48.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 10-9 | 52.6 | 35.2 | 17.4 | +5.04 | 26.5 | 0.39 | 42.1 | keep collecting (19/30) |
| rlm_quiet+sharp_gap | both | 16-8 | 66.7 | 35.4 | 31.2 | +11.16 | 46.5 | -0.02 | 45.8 | keep collecting (24/30) |
| follow_move+rlm_ratio | both | 23-10 | 69.7 | 37.3 | 32.4 | +16.84 | 51.0 | 0.69 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 15-5 | 75.0 | 36.0 | 39.0 | +13.26 | 66.3 | 0.17 | 50.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | both | 23-10 | 69.7 | 37.3 | 32.4 | +16.84 | 51.0 | 0.69 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 9-5 | 64.3 | 40.0 | 24.3 | +6.85 | 48.9 | 0.23 | 50.0 | keep collecting (14/30) |
| pin_move+pin_value | both | 0-2 | 0.0 | 50.6 | -50.6 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | both | 3-0 | 100.0 | 42.5 | 57.5 | +2.79 | 92.9 | 0.83 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_value | both | 6-10 | 37.5 | 48.2 | -10.7 | -4.86 | -30.4 | 0.29 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 3-3 | 50.0 | 34.5 | 15.5 | +0.18 | 3.0 | 0.68 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_ratio | both | 4-2 | 66.7 | 38.5 | 28.2 | +2.09 | 34.8 | 0.53 | 50.0 | keep collecting (6/30) |
| follow_move+pin_rlm | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-1 | 50.0 | 38.5 | 11.5 | -0.09 | -4.5 | -1.9 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | both | 3-2 | 60.0 | 45.1 | 14.9 | +0.73 | 14.5 | -0.96 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | both | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | -0.15 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | both | 3-1 | 75.0 | 49.7 | 25.3 | +1.73 | 43.2 | 0.0 | 25.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.1 | -51.1 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 6-5 | 54.5 | 37.3 | 17.2 | +1.73 | 15.7 | 1.84 | 90.9 | keep collecting (11/30) |
| money_level+pin_move | both | 1-1 | 50.0 | 38.0 | 12.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_level+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 1-1 | 50.0 | 38.0 | 12.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_quiet | both | 1-2 | 33.3 | 34.5 | -1.2 | +0.7 | 23.3 | -2.8 | 0.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 2-1 | 66.7 | 34.5 | 32.2 | +3.34 | 111.3 | 0.87 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-17 | 41.4 | 26.5 | 14.9 | +7.39 | 25.5 | 0.25 | 48.3 | keep collecting (29/30) |
| rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | total | 10-3 | 76.9 | 50.5 | 26.4 | +6.13 | 47.2 | 1.0 | 53.8 | keep collecting (13/30) |
| pin_move | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | 0.07 | 66.7 | keep collecting (3/30) |
| pin_move | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.86 | 28.7 | 0.67 | 66.7 | keep collecting (3/30) |
| money_delta | moneyline | 2-3 | 40.0 | 26.5 | 13.5 | +1.34 | 26.8 | -2.54 | 20.0 | keep collecting (5/30) |
| money_delta | total | 5-3 | 62.5 | 50.4 | 12.1 | +1.48 | 18.5 | 0.75 | 37.5 | keep collecting (8/30) |
| pin_rlm | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | moneyline | 151-104 | 59.2 | 56.0 | 3.2 | -21.12 | -8.3 | 0.25 | 46.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | spread | 92-104 | 46.9 | 49.9 | -3.0 | -18.49 | -9.4 | -0.09 | 33.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | total | 117-105 | 52.7 | 50.0 | 2.7 | +1.7 | 0.8 | 0.39 | 46.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 11-7 | 61.1 | 26.5 | 34.6 | +8.81 | 48.9 | 0.65 | 61.1 | keep collecting (18/30) |
| rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio | total | 11-3 | 78.6 | 50.4 | 28.1 | +7.13 | 50.9 | 0.93 | 64.3 | keep collecting (14/30) |
| money_level | moneyline | 64-25 | 71.9 | 68.2 | 3.7 | -1.98 | -2.2 | -0.6 | 40.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | spread | 4-4 | 50.0 | 49.6 | 0.4 | -0.33 | -4.1 | 1.0 | 75.0 | keep collecting (8/30) |
| money_level | total | 30-41 | 42.3 | 49.7 | -7.5 | -13.86 | -19.5 | -0.38 | 29.6 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | moneyline | 39-45 | 46.4 | 46.1 | 0.3 | -14.39 | -17.1 | 0.12 | 46.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 6-1 | 85.7 | 48.8 | 36.9 | +4.41 | 63.0 | 0.86 | 71.4 | keep collecting (7/30) |
| sharp_gap | total | 42-29 | 59.2 | 50.1 | 9.0 | +9.23 | 13.0 | 0.2 | 40.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 29-29 | 50.0 | 53.2 | -3.2 | -11.03 | -19.0 | 0.01 | 43.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 4-2 | 66.7 | 48.9 | 17.8 | +1.67 | 27.8 | 1.0 | 83.3 | keep collecting (6/30) |
| money_moving | total | 25-26 | 49.0 | 50.0 | -1.0 | -3.23 | -6.3 | 0.41 | 43.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.8 | -1.29 | -42.9 | -1.77 | 0.0 | keep collecting (3/30) |
| pin_value | spread | 9-9 | 50.0 | 49.8 | 0.2 | -0.85 | -4.7 | 0.22 | 38.9 | keep collecting (18/30) |
| pin_value | total | 11-7 | 61.1 | 49.9 | 11.2 | +2.84 | 15.8 | -0.06 | 38.9 | keep collecting (18/30) |
| book_lag | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 71-127 | 35.9 | 45.3 | -9.4 | -45.41 | -22.9 | 0.16 | 42.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | spread | 47-46 | 50.5 | 49.4 | 1.2 | -4.7 | -5.1 | 0.27 | 39.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 56-48 | 53.8 | 49.9 | 3.9 | +2.3 | 2.2 | 0.93 | 55.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | moneyline | 8-17 | 32.0 | 50.9 | -18.9 | -10.32 | -41.3 | 0.23 | 52.0 | keep collecting (25/30) |
| follow_move+money_level | moneyline | 40-9 | 81.6 | 67.7 | 13.9 | +4.13 | 8.4 | -0.43 | 42.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | moneyline | 15-13 | 53.6 | 70.1 | -16.6 | -4.98 | -17.8 | -0.26 | 42.9 | keep collecting (28/30) |
| consensus_gap+money_moving | moneyline | 4-12 | 25.0 | 52.9 | -27.9 | -10.26 | -64.1 | 0.35 | 43.8 | keep collecting (16/30) |
| follow_move+rlm_quiet | moneyline | 12-17 | 41.4 | 26.5 | 14.9 | +7.39 | 25.5 | 0.25 | 48.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 11-7 | 61.1 | 26.5 | 34.6 | +8.81 | 48.9 | 0.65 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 25-14 | 64.1 | 48.2 | 15.9 | +4.24 | 10.9 | 0.19 | 48.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 18-8 | 69.2 | 71.7 | -2.4 | -2.14 | -8.2 | -0.49 | 50.0 | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | moneyline | 7-5 | 58.3 | 26.5 | 31.8 | +5.94 | 49.5 | -0.04 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | moneyline | 7-8 | 46.7 | 26.5 | 20.1 | +2.94 | 19.6 | -0.29 | 46.7 | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 11-7 | 61.1 | 26.5 | 34.6 | +8.81 | 48.9 | 0.65 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 21-11 | 65.6 | 54.4 | 11.2 | +4.14 | 12.9 | 0.39 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 5-7 | 41.7 | 26.5 | 15.1 | +2.49 | 20.8 | 0.28 | 41.7 | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 4-2 | 66.7 | 26.5 | 40.1 | +5.22 | 87.0 | -0.3 | 33.3 | keep collecting (6/30) |
| money_moving+sharp_gap | moneyline | 12-17 | 41.4 | 47.6 | -6.2 | -8.69 | -30.0 | -0.08 | 44.8 | keep collecting (29/30) |
| consensus_gap+sharp_gap | moneyline | 9-26 | 25.7 | 46.6 | -20.9 | -20.77 | -59.4 | 0.69 | 45.7 | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| money_level+sharp_gap | moneyline | 30-15 | 66.7 | 63.0 | 3.6 | -3.78 | -8.4 | -0.37 | 44.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.8 | -1.29 | -42.9 | -1.77 | 0.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -1.68 | -42.0 | 1.03 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -0.68 | -22.7 | 1.07 | 66.7 | keep collecting (3/30) |
| follow_move+pin_rlm | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | -0.15 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 4-2 | 66.7 | 26.5 | 40.1 | +2.87 | 47.8 | 2.03 | 83.3 | keep collecting (6/30) |
| pin_move+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 26.5 | 40.1 | +3.34 | 111.3 | -1.53 | 33.3 | keep collecting (3/30) |
| money_delta+money_moving | moneyline | 2-3 | 40.0 | 26.5 | 13.5 | +1.34 | 26.8 | -2.54 | 20.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | +1.7 | 85.0 | -4.2 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | moneyline | 2-0 | 100.0 | 26.5 | 73.5 | +4.34 | 217.0 | 0.3 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +2.34 | 58.5 | -3.17 | 25.0 | keep collecting (4/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.64 | 164.0 | 3.8 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 49.1 | 25.9 | +1.71 | 42.8 | 0.25 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.15 | -23.0 | 0.4 | 60.0 | keep collecting (5/30) |
| follow_move+money_moving | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.15 | -3.7 | 0.5 | 75.0 | keep collecting (4/30) |
| follow_move+sharp_gap | spread | 3-1 | 75.0 | 48.3 | 26.7 | +1.76 | 44.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 3-2 | 60.0 | 49.0 | 11.0 | +0.76 | 15.2 | 1.6 | 100.0 | keep collecting (5/30) |
| money_level+sharp_gap | spread | 4-1 | 80.0 | 49.0 | 31.0 | +2.67 | 53.4 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | spread | 4-1 | 80.0 | 49.0 | 31.0 | +2.67 | 53.4 | 0.8 | 80.0 | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 1-6 | 14.3 | 48.8 | -34.5 | -5.02 | -71.7 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 1-3 | 25.0 | 49.1 | -24.1 | -2.09 | -52.3 | 1.0 | 75.0 | keep collecting (4/30) |
| money_level+pin_value | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.74 | 87.1 | 2.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_level | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_level | total | 2-1 | 66.7 | 49.5 | 17.2 | +0.75 | 24.9 | -1.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+money_moving | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.12 | -6.2 | -1.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | total | 3-1 | 75.0 | 50.3 | 24.7 | +1.77 | 44.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_level+money_moving | total | 11-17 | 39.3 | 49.8 | -10.5 | -6.94 | -24.8 | 0.04 | 46.4 | keep collecting (28/30) |
| money_level+sharp_gap | total | 20-20 | 50.0 | 49.9 | 0.1 | -1.85 | -4.6 | -0.17 | 37.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 17-15 | 53.1 | 50.2 | 3.0 | +0.49 | 1.5 | 0.56 | 46.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_delta | total | 1-3 | 25.0 | 50.3 | -25.3 | -2.09 | -52.3 | 1.75 | 75.0 | keep collecting (4/30) |
| follow_move+money_level | total | 13-13 | 50.0 | 49.7 | 0.3 | -1.28 | -4.9 | 0.46 | 46.2 | keep collecting (26/30) |
| follow_move+money_moving | total | 11-9 | 55.0 | 50.1 | 4.9 | +1.1 | 5.5 | 1.3 | 70.0 | keep collecting (20/30) |
| follow_move+sharp_gap | total | 21-7 | 75.0 | 50.1 | 24.9 | +12.14 | 43.4 | 0.96 | 57.1 | keep collecting (28/30) |
| money_delta+money_level | total | 1-2 | 33.3 | 50.2 | -16.8 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_moving | total | 4-3 | 57.1 | 50.4 | 6.8 | +0.57 | 8.2 | 0.86 | 42.9 | keep collecting (7/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 50.3 | 9.7 | +0.67 | 13.3 | 1.2 | 60.0 | keep collecting (5/30) |
| follow_move+rlm_quiet | total | 10-3 | 76.9 | 50.5 | 26.4 | +6.13 | 47.2 | 1.0 | 53.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 4-2 | 66.7 | 50.5 | 16.2 | +1.64 | 27.3 | 1.0 | 50.0 | keep collecting (6/30) |
| rlm_quiet+sharp_gap | total | 8-0 | 100.0 | 50.5 | 49.5 | +7.31 | 91.4 | 0.75 | 50.0 | keep collecting (8/30) |
| follow_move+pin_move | total | 2-0 | 100.0 | 50.5 | 49.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 4-5 | 44.4 | 49.7 | -5.3 | -1.48 | -16.5 | 0.67 | 55.6 | keep collecting (9/30) |
| consensus_gap+follow_move | total | 10-4 | 71.4 | 49.9 | 21.5 | +5.1 | 36.4 | 1.57 | 64.3 | keep collecting (14/30) |
| follow_move+pin_value | total | 3-1 | 75.0 | 49.7 | 25.3 | +1.65 | 41.2 | 0.25 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| follow_move+rlm_ratio | total | 11-3 | 78.6 | 50.4 | 28.1 | +7.13 | 50.9 | 0.93 | 64.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | total | 2-3 | 40.0 | 50.3 | -10.3 | -1.14 | -22.8 | 1.6 | 100.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | total | 11-3 | 78.6 | 50.4 | 28.1 | +7.13 | 50.9 | 0.93 | 64.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 4-3 | 57.1 | 50.4 | 6.8 | +0.72 | 10.3 | 1.0 | 71.4 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 3-0 | 100.0 | 50.5 | 49.5 | +2.77 | 92.3 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 7-0 | 100.0 | 50.5 | 49.5 | +6.41 | 91.5 | 0.86 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 50.5 | 49.5 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | both | 501-517 | 49.2 | 49.9 | -0.7 | -45.09 | -4.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | both | 322-432 | 42.7 | 43.9 | -1.2 | -59.46 | -7.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | both | 872-776 | 52.9 | 52.0 | 0.9 | -89.52 | -5.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | both | 1101-824 | 57.2 | 55.6 | 1.6 | -75.17 | -3.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | both | 863-994 | 46.5 | 47.5 | -1.0 | -120.3 | -6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | both | 863-995 | 46.4 | 47.8 | -1.3 | -129.82 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | both | 362-366 | 49.7 | 47.9 | 1.9 | +3.96 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 334-456 | 42.3 | 47.1 | -4.8 | -92.55 | -11.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | both | 129-127 | 50.4 | 51.2 | -0.8 | -13.45 | -5.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 150-245 | 38.0 | 44.2 | -6.2 | -33.19 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | both | 84-88 | 48.8 | 50.6 | -1.7 | +0.72 | 0.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | both | 23-42 | 35.4 | 36.6 | -1.2 | +7.03 | 10.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | both | 138-148 | 48.3 | 45.5 | 2.7 | +6.96 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | both | 25-43 | 36.8 | 39.6 | -2.8 | -1.66 | -2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | both | 149-249 | 37.4 | 43.6 | -6.2 | -34.18 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_moving | both | 468-494 | 48.6 | 49.5 | -0.8 | -63.33 | -6.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_move | both | 361-364 | 49.8 | 50.3 | -0.5 | -36.17 | -5.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_rlm | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | both | 127-122 | 51.0 | 49.0 | 2.0 | -8.87 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 473-491 | 49.1 | 49.3 | -0.2 | -53.21 | -5.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_move | both | 303-342 | 47.0 | 48.6 | -1.6 | -34.53 | -5.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | both | 135-163 | 45.3 | 42.0 | 3.3 | +21.16 | 7.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | both | 160-187 | 46.1 | 47.2 | -1.1 | -13.51 | -3.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | both | 195-221 | 46.9 | 44.6 | 2.2 | +3.18 | 0.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | both | 827-955 | 46.4 | 47.5 | -1.1 | -112.79 | -6.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | both | 130-139 | 48.3 | 44.1 | 4.2 | +18.34 | 6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | both | 160-161 | 49.8 | 49.0 | 0.8 | -7.39 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | both | 117-116 | 50.2 | 45.7 | 4.5 | +11.09 | 4.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | both | 310-342 | 47.5 | 48.5 | -1.0 | -28.29 | -4.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+pin_value | both | 40-42 | 48.8 | 45.7 | 3.1 | +11.58 | 14.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 38-33 | 53.5 | 48.7 | 4.8 | +1.73 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | both | 162-188 | 46.3 | 47.2 | -0.9 | -12.71 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 153-181 | 45.8 | 46.0 | -0.2 | -23.36 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | both | 604-541 | 52.8 | 52.4 | 0.3 | -51.41 | -4.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+sharp_gap | both | 596-532 | 52.8 | 52.2 | 0.6 | -43.04 | -3.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | both | 571-405 | 58.5 | 56.7 | 1.8 | -46.23 | -4.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+rlm_ratio | both | 95-82 | 53.7 | 48.5 | 5.2 | +9.68 | 5.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 206-170 | 54.8 | 57.9 | -3.1 | -25.57 | -6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | both | 295-277 | 51.6 | 53.1 | -1.5 | -35.06 | -6.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | both | 178-162 | 52.4 | 49.9 | 2.5 | -7.27 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-47 | 28.8 | 36.2 | -7.4 | -9.07 | -13.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 103-154 | 40.1 | 42.0 | -2.0 | -17.93 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | both | 231-340 | 40.5 | 42.4 | -2.0 | -51.37 | -9.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | both | 42-112 | 27.3 | 36.5 | -9.2 | -32.77 | -21.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | both | 118-115 | 50.6 | 46.9 | 3.7 | +8.47 | 3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | both | 70-73 | 49.0 | 47.0 | 2.0 | -5.75 | -4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | both | 228-335 | 40.5 | 42.4 | -1.9 | -49.54 | -8.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+rlm_ratio | both | 82-124 | 39.8 | 40.4 | -0.6 | -7.69 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | both | 95-152 | 38.5 | 41.9 | -3.4 | -21.83 | -8.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_quiet | both | 50-90 | 35.7 | 42.8 | -7.1 | -30.59 | -21.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | both | 90-113 | 44.3 | 44.2 | 0.2 | -8.46 | -4.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | both | 43-66 | 39.4 | 40.8 | -1.4 | -10.64 | -9.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 119-145 | 45.1 | 46.4 | -1.3 | -15.02 | -5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_rlm | both | 63-46 | 57.8 | 46.6 | 11.2 | +16.25 | 14.9 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_delta+pin_rlm | both | 82-100 | 45.1 | 42.1 | 2.9 | +6.43 | 3.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | both | 111-119 | 48.3 | 45.1 | 3.2 | +0.1 | 0.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 24-37 | 39.3 | 47.4 | -8.0 | -14.58 | -23.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | spread | 47-47 | 50.0 | 50.6 | -0.6 | -3.47 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | total | 88-108 | 44.9 | 50.2 | -5.3 | -27.36 | -14.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | moneyline | 104-106 | 49.5 | 48.9 | 0.6 | +3.83 | 1.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | spread | 195-216 | 47.4 | 50.1 | -2.7 | -38.32 | -9.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | total | 202-195 | 50.9 | 50.1 | 0.8 | -10.61 | -2.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | moneyline | 50-169 | 22.8 | 28.0 | -5.2 | -44.72 | -20.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | spread | 125-128 | 49.4 | 50.6 | -1.2 | -14.21 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | total | 147-135 | 52.1 | 50.3 | 1.9 | -0.52 | -0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | moneyline | 321-205 | 61.0 | 56.5 | 4.5 | -20.13 | -3.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | spread | 250-266 | 48.4 | 49.7 | -1.2 | -38.95 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 301-305 | 49.7 | 50.0 | -0.4 | -30.45 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | moneyline | 423-160 | 72.6 | 69.1 | 3.4 | -24.77 | -4.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | spread | 320-335 | 48.9 | 49.4 | -0.6 | -46.44 | -7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | total | 358-329 | 52.1 | 49.9 | 2.2 | -3.96 | -0.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 206-331 | 38.4 | 41.6 | -3.2 | -53.65 | -10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 329-318 | 50.9 | 49.7 | 1.1 | -21.13 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 328-345 | 48.7 | 50.1 | -1.4 | -45.52 | -6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | moneyline | 214-321 | 40.0 | 42.6 | -2.6 | -44.6 | -8.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 326-321 | 50.4 | 49.7 | 0.7 | -27.01 | -4.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | total | 323-353 | 47.8 | 50.1 | -2.3 | -58.21 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | moneyline | 18-55 | 24.7 | 30.4 | -5.7 | +9.87 | 13.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | spread | 163-150 | 52.1 | 49.7 | 2.4 | -7.73 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 181-161 | 52.9 | 49.9 | 3.0 | +1.82 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 141-279 | 33.6 | 44.9 | -11.3 | -83.94 | -20.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 86-75 | 53.4 | 49.4 | 4.0 | -1.7 | -1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 107-102 | 51.2 | 49.8 | 1.4 | -6.91 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 148-84 | 63.8 | 63.2 | 0.6 | -7.24 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | moneyline | 139-82 | 62.9 | 62.6 | 0.3 | -6.86 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | moneyline | 192-307 | 38.5 | 41.5 | -3.0 | -40.89 | -8.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | moneyline | 52-67 | 43.7 | 53.4 | -9.7 | -20.43 | -17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-36 | 16.3 | 28.7 | -12.4 | -8.64 | -20.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 96-68 | 58.5 | 68.9 | -10.4 | -19.37 | -11.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_moving | moneyline | 55-157 | 25.9 | 39.6 | -13.6 | -27.75 | -13.1 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.6 pts from its base (39.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 250-79 | 76.0 | 70.6 | 5.4 | -11.21 | -3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | moneyline | 106-109 | 49.3 | 48.4 | 0.9 | -7.16 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | moneyline | 47-152 | 23.6 | 27.7 | -4.1 | -30.69 | -15.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | moneyline | 45-151 | 23.0 | 27.7 | -4.8 | -31.88 | -16.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 53-162 | 24.7 | 38.5 | -13.9 | -30.63 | -14.2 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.9 pts from its base (38.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | moneyline | 103-108 | 48.8 | 47.4 | 1.4 | -6.58 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 25-67 | 27.2 | 27.5 | -0.4 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 26-68 | 27.7 | 27.5 | 0.1 | -2.41 | -2.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | moneyline | 28-38 | 42.4 | 52.1 | -9.7 | +1.93 | 2.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 10-31 | 24.4 | 28.8 | -4.4 | +6.65 | 16.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 4-30 | 11.8 | 29.3 | -17.5 | -7.04 | -20.7 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | moneyline | 84-68 | 55.3 | 51.2 | 4.0 | +7.19 | 4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 47-66 | 41.6 | 41.9 | -0.3 | +8.53 | 7.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_rlm | moneyline | 38-75 | 33.6 | 28.2 | 5.4 | +20.41 | 18.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | moneyline | 38-76 | 33.3 | 29.8 | 3.5 | +4.86 | 4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | moneyline | 28-49 | 36.4 | 28.3 | 8.0 | +15.03 | 19.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | moneyline | 24-33 | 42.1 | 28.2 | 13.9 | +10.71 | 18.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | moneyline | 22-31 | 41.5 | 30.1 | 11.4 | +9.12 | 17.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | moneyline | 47-67 | 41.2 | 41.3 | -0.1 | +7.35 | 6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 15-33 | 31.2 | 28.5 | 2.8 | -3.34 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 25-65 | 27.8 | 27.6 | 0.2 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 11-84 | 11.6 | 28.0 | -16.4 | -31.62 | -33.3 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 13-45 | 22.4 | 29.8 | -7.3 | +1.38 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_move | moneyline | 16-37 | 30.2 | 30.1 | 0.1 | -1.16 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_rlm | moneyline | 22-47 | 31.9 | 28.6 | 3.3 | +4.63 | 6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | moneyline | 2-18 | 10.0 | 26.5 | -16.5 | -11.18 | -55.9 |  |  | keep collecting (20/30) |
| money_moving+pin_value | moneyline | 10-33 | 23.3 | 29.8 | -6.5 | +8.44 | 19.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | moneyline | 6-10 | 37.5 | 32.4 | 5.1 | +6.27 | 39.2 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | moneyline | 5-11 | 31.2 | 26.5 | 4.7 | +11.07 | 69.2 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | moneyline | 10-35 | 22.2 | 29.7 | -7.4 | +6.44 | 14.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_delta | moneyline | 24-47 | 33.8 | 30.5 | 3.3 | -6.89 | -9.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_level | moneyline | 14-24 | 36.8 | 30.2 | 6.6 | +5.11 | 13.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | moneyline | 22-38 | 36.7 | 30.4 | 6.2 | +0.2 | 0.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | moneyline | 67-43 | 60.9 | 66.6 | -5.7 | -7.77 | -7.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_rlm | moneyline | 11-10 | 52.4 | 31.0 | 21.4 | +4.77 | 22.7 |  |  | keep collecting (21/30) |
| money_level+rlm_ratio | moneyline | 13-11 | 54.2 | 38.3 | 15.9 | +6.1 | 25.4 |  |  | keep collecting (24/30) |
| money_delta+rlm_quiet | moneyline | 16-35 | 31.4 | 29.3 | 2.1 | -6.75 | -13.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| pin_move+sharp_gap | spread | 120-131 | 47.8 | 49.9 | -2.1 | -22.27 | -8.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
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
| pin_value+rlm_quiet | total | 19-27 | 41.3 | 50.2 | -8.9 | -9.58 | -20.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| rlm_quiet | both | 75-97 | 43.6 | 36.6 | 7.0 | +24.26 | 14.1 | 0.36 | 41.9 | no edge shown yet |
| pin_move | both | 27-42 | 39.1 | 50.3 | -11.2 | -16.65 | -24.1 | 0.32 | 46.4 | DROP: below break-even |
| money_delta | both | 14-16 | 46.7 | 39.5 | 7.2 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1474-1324 | 52.7 | 50.3 | 2.4 | -66.63 | -2.4 | 0.07 | 39.1 | no edge shown yet |
| rlm_ratio | both | 51-43 | 54.3 | 36.9 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 296-192 | 60.7 | 58.9 | 1.7 | -20.4 | -4.2 | -0.2 | 37.9 | no edge shown yet |
| sharp_gap | both | 243-209 | 53.8 | 49.0 | 4.8 | +15.64 | 3.5 | 0.13 | 41.8 | no edge shown yet |
| money_moving | both | 172-155 | 52.6 | 50.1 | 2.5 | +10.77 | 3.3 | 0.3 | 44.3 | no edge shown yet |
| pin_value | both | 61-65 | 48.4 | 49.8 | -1.4 | -10.65 | -8.5 | 0.08 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.2 | -31.2 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 712-730 | 49.4 | 51.4 | -2.0 | -124.44 | -8.6 | 0.48 | 47.2 | DROP: below break-even |
| consensus_gap+follow_move | both | 106-80 | 57.0 | 54.5 | 2.5 | +5.87 | 3.2 | 0.89 | 54.8 | no edge shown yet |
| consensus_gap+money_level | both | 71-48 | 59.7 | 64.9 | -5.3 | -13.59 | -11.4 | -0.12 | 38.7 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-28 | 50.0 | 53.6 | -3.6 | -2.48 | -4.4 | 0.83 | 53.6 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-54 | 46.5 | 53.1 | -6.6 | -19.59 | -19.4 | 0.26 | 41.6 | DROP: below break-even |
| money_level+money_moving | both | 101-68 | 59.8 | 56.7 | 3.1 | -0.31 | -0.2 | 0.2 | 47.9 | no edge shown yet |
| money_level+sharp_gap | both | 166-103 | 61.7 | 56.3 | 5.4 | +0.16 | 0.1 | -0.06 | 40.1 | no edge shown yet |
| money_moving+sharp_gap | both | 104-90 | 53.6 | 47.6 | 6.0 | +28.87 | 14.9 | 0.4 | 48.5 | no edge shown yet |
| follow_move+money_level | both | 146-61 | 70.5 | 59.6 | 11.0 | +18.19 | 8.8 | 0.12 | 43.5 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.5 | 7.6 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 87-63 | 58.0 | 49.5 | 8.5 | +35.47 | 23.6 | 0.65 | 50.7 | no edge shown yet |
| follow_move+sharp_gap | both | 128-79 | 61.8 | 48.5 | 13.3 | +49.37 | 23.8 | 0.38 | 45.9 | !! CHECK: follow_move+sharp_gap early both all sits +13.3 pts from its base (48.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.4 | -3.9 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.1 | 5.7 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.1 | 6.4 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 49.9 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 75-97 | 43.6 | 36.6 | 7.0 | +24.26 | 14.1 | 0.36 | 41.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 37.6 | 9.8 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-38 | 51.3 | 36.5 | 14.8 | +33.8 | 43.3 | 0.13 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 51-43 | 54.3 | 36.9 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-28 | 54.8 | 35.2 | 19.6 | +38.13 | 61.5 | 0.03 | 43.5 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 51-43 | 54.3 | 36.9 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 26-19 | 57.8 | 36.3 | 21.5 | +39.29 | 87.3 | 0.86 | 55.6 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-17 | 45.2 | 49.2 | -4.0 | -3.23 | -10.4 | 0.23 | 45.2 | no edge shown yet |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 48.6 | 0.3 | -3.94 | -8.4 | 0.24 | 38.3 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.3 | 23.7 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.3 | 40.5 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.1 | -27.1 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.4 | -9.0 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.4 | 24.3 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-9 | 35.7 | 49.9 | -14.1 | -4.49 | -32.1 | 0.14 | 42.9 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-8 | 57.9 | 51.1 | 6.8 | +1.92 | 10.1 | 0.35 | 36.8 | keep collecting (19/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-15 | 46.4 | 38.7 | 7.7 | +3.16 | 11.3 | 1.39 | 75.0 | keep collecting (28/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.5 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.1 | 6.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.4 | -27.8 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.2 | 5.8 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.4 | 10.0 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.5 | 11.2 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 53.0 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.8 | -19.8 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-73 | 34.2 | 29.2 | 5.1 | +14.19 | 12.8 | 0.28 | 38.7 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-23 | 59.6 | 50.0 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | no edge shown yet |
| pin_move | moneyline | 7-12 | 36.8 | 51.2 | -14.4 | -4.96 | -26.1 | 0.49 | 57.9 | keep collecting (19/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 50.0 | 7.1 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 556-446 | 55.5 | 50.7 | 4.8 | -35.44 | -3.5 | 0.02 | 41.8 | no edge shown yet |
| follow_move | spread | 401-402 | 49.9 | 50.2 | -0.3 | -27.6 | -3.4 | -0.05 | 30.0 | no edge shown yet |
| follow_move | total | 517-476 | 52.1 | 50.0 | 2.1 | -3.59 | -0.4 | 0.22 | 43.6 | no edge shown yet |
| rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 24-9 | 72.7 | 50.0 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-77 | 70.3 | 66.9 | 3.4 | -8.77 | -3.4 | -0.26 | 39.8 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.2 | -5.8 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 104-102 | 50.5 | 50.0 | 0.5 | -7.83 | -3.8 | -0.19 | 35.0 | no edge shown yet |
| sharp_gap | moneyline | 124-113 | 52.3 | 48.2 | 4.2 | +3.28 | 1.4 | -0.05 | 41.8 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.1 | -8.2 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 110-83 | 57.0 | 50.0 | 7.0 | +17.26 | 8.9 | 0.26 | 40.4 | no edge shown yet |
| money_moving | moneyline | 87-76 | 53.4 | 50.1 | 3.2 | +12.28 | 7.5 | 0.24 | 45.4 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.3 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 77-69 | 52.7 | 50.0 | 2.7 | +1.17 | 0.8 | 0.3 | 41.8 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.3 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-26 | 56.7 | 50.0 | 6.7 | +4.57 | 7.6 | -0.1 | 38.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 315-369 | 46.1 | 53.2 | -7.2 | -115.02 | -16.8 | 0.46 | 48.1 | DROP: below break-even |
| consensus_gap | spread | 175-152 | 53.5 | 49.4 | 4.2 | -0.18 | -0.1 | 0.28 | 40.1 | no edge shown yet |
| consensus_gap | total | 222-209 | 51.5 | 50.0 | 1.5 | -9.24 | -2.1 | 0.67 | 51.0 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 59-42 | 58.4 | 58.4 | 0.0 | +1.48 | 1.5 | 0.76 | 52.5 | no edge shown yet |
| follow_move+money_level | moneyline | 94-23 | 80.3 | 67.0 | 13.3 | +8.91 | 7.6 | -0.09 | 39.3 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 69.0 | -4.1 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.3 | -4.0 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-73 | 34.2 | 29.2 | 5.1 | +14.19 | 12.8 | 0.28 | 38.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 68-43 | 61.3 | 47.3 | 13.9 | +30.5 | 27.5 | 0.11 | 40.5 | no edge shown yet |
| money_level+money_moving | moneyline | 56-24 | 70.0 | 64.3 | 5.7 | +2.77 | 3.5 | 0.21 | 47.5 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-24 | 42.9 | 28.2 | 14.7 | +27.5 | 65.5 | -0.12 | 40.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.1 | 11.5 | +23.54 | 49.0 | -0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-32 | 44.8 | 28.7 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 50-33 | 60.2 | 49.2 | 11.1 | +31.52 | 38.0 | 0.47 | 44.6 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 30.7 | 8.8 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-13 | 55.2 | 28.7 | 26.5 | +36.11 | 124.5 | 0.78 | 51.7 | keep collecting (29/30) |
| money_moving+sharp_gap | moneyline | 49-47 | 51.0 | 45.2 | 5.8 | +21.79 | 22.7 | 0.31 | 49.0 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.2 | -6.8 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 97-44 | 68.8 | 62.2 | 6.6 | -3.43 | -2.4 | -0.22 | 39.7 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.6 | -13.6 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 32.8 | 17.2 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.1 | 32.9 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.1 | -27.1 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.6 | -14.6 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.7 | -3.9 | -0.35 | -5.0 | -0.43 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-8 | 50.0 | 30.0 | 20.0 | +5.53 | 34.5 | 1.05 | 62.5 | keep collecting (16/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.1 | 6.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.2 | -11.6 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.1 | 22.9 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.1 | 15.8 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.1 | 30.0 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.1 | 3.7 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.1 | 6.2 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.6 | -29.6 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.3 | -3.1 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.3 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.1 | -3.7 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.1 | -12.8 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.0 | -7.8 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 6-14 | 30.0 | 49.2 | -19.2 | -8.66 | -43.3 | 0.55 | 40.0 | keep collecting (20/30) |
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 48.9 | -4.5 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.6 | -29.6 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.0 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.1 | 51.9 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-2 | 50.0 | 48.1 | 1.9 | -0.26 | -6.5 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 1-3 | 25.0 | 48.1 | -23.1 | -2.09 | -52.3 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.1 | 1.9 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.2 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.4 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.0 | -1.0 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | total | 9-12 | 42.9 | 50.0 | -7.1 | -4.01 | -19.1 | -0.19 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.67 | -11.1 | 0.73 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | total | 9-12 | 42.9 | 50.0 | -7.1 | -3.85 | -18.4 | 0.1 | 33.3 | keep collecting (21/30) |
| money_level+money_moving | total | 41-37 | 52.6 | 50.0 | 2.6 | +0.25 | 0.3 | 0.03 | 44.9 | no edge shown yet |
| money_level+sharp_gap | total | 62-49 | 55.9 | 50.0 | 5.9 | +7.23 | 6.5 | 0.01 | 39.6 | no edge shown yet |
| money_moving+sharp_gap | total | 50-35 | 58.8 | 50.0 | 8.8 | +10.5 | 12.4 | 0.4 | 44.7 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.0 | -21.5 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.0 | 9.8 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 33-25 | 56.9 | 50.0 | 6.9 | +5.23 | 9.0 | 0.84 | 58.6 | no edge shown yet |
| follow_move+sharp_gap | total | 55-30 | 64.7 | 50.0 | 14.7 | +20.33 | 23.9 | 0.69 | 52.9 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 50.0 | 3.8 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 50.0 | 10.0 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-23 | 59.6 | 50.0 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.0 | 11.1 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 50.0 | 21.4 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 41-24 | 63.1 | 50.0 | 13.1 | +13.05 | 20.1 | 1.18 | 63.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.7 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 24-9 | 72.7 | 50.0 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.0 | 19.3 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 50.0 | -0.0 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 24-9 | 72.7 | 50.0 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 9-5 | 64.3 | 50.0 | 14.2 | +3.27 | 23.3 | 0.93 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 50.0 | 50.0 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 50.0 | 28.9 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.0 | -21.4 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.2 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-1 | 87.5 | 50.0 | 37.5 | +5.37 | 67.1 | 0.5 | 50.0 | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 717-1027 | 41.1 | 41.2 | -0.1 | -123.32 | -7.1 |  |  | DROP: below break-even |
| pin_move | both | 1568-1554 | 50.2 | 49.5 | 0.7 | -40.72 | -1.3 |  |  | DROP: below break-even |
| money_delta | both | 914-1156 | 44.2 | 43.7 | 0.5 | -99.77 | -4.8 |  |  | no edge shown yet |
| pin_rlm | both | 411-517 | 44.3 | 41.0 | 3.3 | +27.39 | 3.0 |  |  | no edge shown yet |
| follow_move | both | 2532-2402 | 51.3 | 50.4 | 0.9 | -236.64 | -4.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 577-733 | 44.0 | 42.5 | 1.6 | -38.9 | -3.0 |  |  | no edge shown yet |
| money_level | both | 3284-2484 | 56.9 | 55.8 | 1.2 | -256.84 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | both | 2606-2917 | 47.2 | 47.9 | -0.8 | -408.26 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 2612-2915 | 47.3 | 48.2 | -0.9 | -417.46 | -7.6 |  |  | DROP: below break-even |
| pin_value | both | 1098-1037 | 51.4 | 48.7 | 2.7 | +28.02 | 1.3 |  |  | no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 51.2 | -11.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| consensus_gap | both | 953-977 | 49.4 | 51.1 | -1.8 | -164.66 | -8.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 332-277 | 54.5 | 53.5 | 1.0 | -22.19 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 410-492 | 45.5 | 48.8 | -3.3 | -65.14 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 240-206 | 53.8 | 52.6 | 1.2 | +14.03 | 3.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 48-75 | 39.0 | 38.5 | 0.5 | -0.23 | -0.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 327-316 | 50.9 | 47.2 | 3.6 | +28.31 | 4.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 58-76 | 43.3 | 39.6 | 3.7 | -1.77 | -1.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 406-497 | 45.0 | 48.2 | -3.2 | -66.67 | -7.4 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1305-1401 | 48.2 | 48.5 | -0.3 | -164.45 | -6.1 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1141-1119 | 50.5 | 49.6 | 0.9 | -25.21 | -1.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 333-374 | 47.1 | 42.2 | 4.9 | +40.93 | 5.8 |  |  | no edge shown yet |
| follow_move+pin_value | both | 398-330 | 54.7 | 49.5 | 5.1 | +35.11 | 4.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 577-733 | 44.0 | 42.5 | 1.6 | -38.9 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1313-1409 | 48.2 | 48.4 | -0.1 | -161.87 | -5.9 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 863-933 | 48.1 | 48.0 | 0.0 | -35.16 | -2.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 401-501 | 44.5 | 41.0 | 3.4 | +33.32 | 3.7 |  |  | no edge shown yet |
| money_moving+pin_value | both | 499-508 | 49.6 | 48.1 | 1.5 | -5.01 | -0.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 562-711 | 44.1 | 42.6 | 1.6 | -32.42 | -2.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2517-2826 | 47.1 | 48.0 | -0.8 | -386.88 | -7.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 389-415 | 48.4 | 43.1 | 5.3 | +76.48 | 9.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 508-462 | 52.4 | 49.6 | 2.8 | +2.27 | 0.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 343-353 | 49.3 | 43.9 | 5.4 | +60.34 | 8.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 864-942 | 47.8 | 47.9 | -0.1 | -40.12 | -2.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 111-105 | 51.4 | 46.0 | 5.4 | +14.27 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 333-374 | 47.1 | 42.2 | 4.9 | +40.93 | 5.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 411-517 | 44.3 | 41.0 | 3.3 | +27.39 | 3.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 103-82 | 55.7 | 48.4 | 7.3 | +12.2 | 6.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 503-517 | 49.3 | 48.1 | 1.2 | -10.51 | -1.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 577-733 | 44.0 | 42.5 | 1.6 | -38.9 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 442-550 | 44.6 | 44.2 | 0.3 | -65.34 | -6.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1724-1521 | 53.1 | 53.1 | 0.1 | -192.13 | -5.9 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1711-1511 | 53.1 | 52.9 | 0.2 | -185.23 | -5.7 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1469-1062 | 58.0 | 56.5 | 1.6 | -103.15 | -4.1 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 202-194 | 51.0 | 47.4 | 3.6 | -2.31 | -0.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 639-421 | 60.3 | 60.4 | -0.1 | -41.27 | -3.9 |  |  | DROP: below break-even |
| money_level+pin_move | both | 833-743 | 52.9 | 53.4 | -0.5 | -67.37 | -4.3 |  |  | DROP: below break-even |
| money_level+pin_value | both | 553-500 | 52.5 | 50.1 | 2.4 | -17.58 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 53-108 | 32.9 | 37.7 | -4.8 | -36.9 | -22.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 717-1027 | 41.1 | 41.2 | -0.1 | -123.32 | -7.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 392-576 | 40.5 | 40.8 | -0.3 | -57.77 | -6.0 |  |  | no edge shown yet |
| money_delta+money_moving | both | 672-936 | 41.8 | 42.4 | -0.6 | -105.2 | -6.5 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 106-170 | 38.4 | 38.3 | 0.1 | -5.77 | -2.1 |  |  | no edge shown yet |
| money_delta+money_level | both | 259-275 | 48.5 | 47.1 | 1.4 | -17.19 | -3.2 |  |  | no edge shown yet |
| money_delta+pin_value | both | 194-175 | 52.6 | 47.1 | 5.5 | +25.25 | 6.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+sharp_gap | both | 666-925 | 41.9 | 42.3 | -0.5 | -99.93 | -6.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 318-485 | 39.6 | 39.5 | 0.1 | -36.27 | -4.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 384-565 | 40.5 | 40.8 | -0.3 | -53.32 | -5.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 220-334 | 39.7 | 40.7 | -1.0 | -57.64 | -10.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 362-426 | 45.9 | 42.7 | 3.2 | +28.64 | 3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 187-255 | 42.3 | 39.2 | 3.1 | +20.04 | 4.5 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| book_lag+sharp_gap | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_delta+pin_move | both | 321-366 | 46.7 | 45.2 | 1.5 | -3.51 | -0.5 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 133-106 | 55.6 | 46.7 | 8.9 | +21.32 | 8.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_rlm | both | 217-293 | 42.5 | 40.8 | 1.7 | -11.09 | -2.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 299-389 | 43.5 | 42.5 | 1.0 | -37.08 | -5.4 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 101-109 | 48.1 | 48.1 | -0.0 | -6.09 | -2.9 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 206-501 | 29.1 | 27.8 | 1.4 | -69.47 | -9.8 |  |  | no edge shown yet |
| rlm_quiet | spread | 169-170 | 49.9 | 50.9 | -1.1 | -13.08 | -3.9 |  |  | no edge shown yet |
| rlm_quiet | total | 342-356 | 49.0 | 50.0 | -1.0 | -40.77 | -5.8 |  |  | DROP: below break-even |
| pin_move | moneyline | 351-376 | 48.3 | 47.6 | 0.7 | +29.06 | 4.0 |  |  | no edge shown yet |
| pin_move | spread | 593-598 | 49.8 | 50.2 | -0.4 | -57.82 | -4.9 |  |  | DROP: below break-even |
| pin_move | total | 624-580 | 51.8 | 50.0 | 1.8 | -11.96 | -1.0 |  |  | no edge shown yet |
| money_delta | moneyline | 179-462 | 27.9 | 28.8 | -0.9 | -76.49 | -11.9 |  |  | DROP: below break-even |
| money_delta | spread | 324-329 | 49.6 | 50.6 | -1.0 | -34.81 | -5.3 |  |  | no edge shown yet |
| money_delta | total | 411-365 | 53.0 | 50.0 | 2.9 | +11.54 | 1.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 114-280 | 28.9 | 28.6 | 0.3 | -7.38 | -1.9 |  |  | no edge shown yet |
| pin_rlm | spread | 84-65 | 56.4 | 50.6 | 5.8 | +11.14 | 7.5 |  |  | no edge shown yet |
| pin_rlm | total | 213-172 | 55.3 | 50.0 | 5.3 | +23.64 | 6.1 |  |  | no edge shown yet |
| follow_move | moneyline | 887-785 | 53.1 | 51.3 | 1.8 | -121.68 | -7.3 |  |  | DROP: below break-even |
| follow_move | spread | 740-740 | 50.0 | 50.0 | -0.0 | -62.99 | -4.3 |  |  | DROP: below break-even |
| follow_move | total | 905-877 | 50.8 | 50.0 | 0.8 | -51.97 | -2.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 136-333 | 29.0 | 28.8 | 0.2 | -42.49 | -9.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 112-111 | 50.2 | 50.4 | -0.2 | -9.19 | -4.1 |  |  | no edge shown yet |
| rlm_ratio | total | 329-289 | 53.2 | 50.0 | 3.2 | +12.78 | 2.1 |  |  | no edge shown yet |
| money_level | moneyline | 1295-527 | 71.1 | 68.8 | 2.2 | -92.8 | -5.1 |  |  | DROP: below break-even |
| money_level | spread | 959-933 | 50.7 | 49.5 | 1.2 | -68.62 | -3.6 |  |  | DROP: below break-even |
| money_level | total | 1030-1024 | 50.1 | 50.0 | 0.2 | -95.42 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 704-981 | 41.8 | 43.5 | -1.7 | -197.87 | -11.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 930-932 | 49.9 | 49.8 | 0.2 | -92.55 | -5.0 |  |  | DROP: below break-even |
| sharp_gap | total | 972-1004 | 49.2 | 50.0 | -0.8 | -117.84 | -6.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 717-961 | 42.7 | 44.2 | -1.5 | -182.38 | -10.9 |  |  | DROP: below break-even |
| money_moving | spread | 931-931 | 50.0 | 49.8 | 0.2 | -90.74 | -4.9 |  |  | DROP: below break-even |
| money_moving | total | 964-1023 | 48.5 | 50.0 | -1.5 | -144.34 | -7.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 45-122 | 26.9 | 34.5 | -7.6 | +11.15 | 6.7 |  |  | no edge shown yet |
| pin_value | spread | 489-435 | 52.9 | 49.9 | 3.0 | -9.44 | -1.0 |  |  | no edge shown yet |
| pin_value | total | 564-480 | 54.0 | 50.0 | 4.0 | +26.31 | 2.5 |  |  | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 477-558 | 46.1 | 52.3 | -6.2 | -162.85 | -15.7 |  |  | DROP: below break-even |
| consensus_gap | spread | 201-180 | 52.8 | 49.5 | 3.2 | -7.67 | -2.0 |  |  | no edge shown yet |
| consensus_gap | total | 275-239 | 53.5 | 50.0 | 3.5 | +5.86 | 1.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 492-277 | 64.0 | 63.9 | 0.1 | -60.23 | -7.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 477-275 | 63.4 | 63.5 | -0.1 | -63.35 | -8.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 662-927 | 41.7 | 43.4 | -1.7 | -170.53 | -10.7 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 158-152 | 51.0 | 57.2 | -6.3 | -49.91 | -16.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-80 | 14.0 | 28.6 | -14.6 | -44.61 | -48.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 206-501 | 29.1 | 27.8 | 1.4 | -69.47 | -9.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 380-178 | 68.1 | 70.0 | -1.9 | -24.26 | -4.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 181-288 | 38.6 | 47.9 | -9.3 | -62.02 | -13.2 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 621-240 | 72.1 | 69.4 | 2.7 | -49.32 | -5.7 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 346-433 | 44.4 | 45.0 | -0.6 | -69.47 | -8.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 158-423 | 27.2 | 28.5 | -1.3 | -60.24 | -10.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 157-419 | 27.3 | 28.5 | -1.2 | -57.39 | -10.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 175-294 | 37.3 | 46.7 | -9.4 | -66.31 | -14.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 342-435 | 44.0 | 44.4 | -0.4 | -72.13 | -9.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 107-288 | 27.1 | 27.6 | -0.5 | -30.92 | -7.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 110-291 | 27.4 | 27.4 | -0.0 | -31.98 | -8.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 93-77 | 54.7 | 57.0 | -2.3 | +14.13 | 8.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 18-52 | 25.7 | 29.7 | -4.0 | -3.77 | -5.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 12-55 | 17.9 | 29.2 | -11.2 | -21.44 | -32.0 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 281-283 | 49.8 | 48.0 | 1.9 | +25.85 | 4.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 90-176 | 33.8 | 29.0 | 4.8 | +16.09 | 6.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 136-333 | 29.0 | 28.8 | 0.2 | -42.49 | -9.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 153-230 | 39.9 | 40.7 | -0.8 | +23.0 | 6.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 112-269 | 29.4 | 28.5 | 0.8 | +0.92 | 0.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 133-319 | 29.4 | 28.8 | 0.6 | -32.91 | -7.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 92-178 | 34.1 | 29.0 | 5.1 | +41.71 | 15.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 104-166 | 38.5 | 28.0 | 10.6 | +50.41 | 18.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 77-134 | 36.5 | 29.5 | 7.0 | +35.84 | 17.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 150-238 | 38.7 | 40.2 | -1.5 | +15.25 | 3.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 67-148 | 31.2 | 27.5 | 3.6 | +16.64 | 7.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 90-176 | 33.8 | 29.0 | 4.8 | +16.09 | 6.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 114-280 | 28.9 | 28.6 | 0.3 | -7.38 | -1.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 101-275 | 26.9 | 27.3 | -0.5 | -25.96 | -6.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 136-333 | 29.0 | 28.8 | 0.2 | -42.49 | -9.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 30-124 | 19.5 | 28.9 | -9.4 | -26.82 | -17.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-73 | 27.7 | 33.5 | -5.7 | +10.17 | 10.1 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 54-121 | 30.9 | 30.2 | 0.6 | -2.06 | -1.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 60-167 | 26.4 | 29.1 | -2.7 | -28.56 | -12.6 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-42 | 17.6 | 27.1 | -9.5 | -6.8 | -13.3 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-73 | 24.7 | 31.8 | -7.1 | +10.43 | 10.8 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-29 | 32.6 | 39.9 | -7.3 | -3.86 | -9.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-31 | 20.5 | 27.1 | -6.6 | -4.29 | -11.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-77 | 23.8 | 32.5 | -8.8 | +6.43 | 6.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 90-212 | 29.8 | 30.4 | -0.6 | -49.23 | -16.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 36-59 | 37.9 | 33.4 | 4.5 | -3.22 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 72-184 | 28.1 | 29.6 | -1.5 | -39.26 | -15.3 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 193-127 | 60.3 | 67.2 | -6.9 | -29.37 | -9.2 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-30 | 43.4 | 34.9 | 8.5 | -2.99 | -5.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 29-44 | 39.7 | 35.9 | 3.8 | -9.56 | -13.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 69-172 | 28.6 | 28.2 | 0.4 | -34.68 | -14.4 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.4 | -18.6 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-22 | 24.1 | 39.7 | -15.6 | -4.86 | -16.8 |  |  | keep collecting (29/30) |
| pin_value+rlm_quiet | moneyline | 4-15 | 21.1 | 27.1 | -6.1 | +0.12 | 0.6 |  |  | keep collecting (19/30) |
| pin_value+rlm_ratio | moneyline | 3-11 | 21.4 | 27.1 | -5.7 | -6.48 | -46.3 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | spread | 63-47 | 57.3 | 49.3 | 8.0 | +7.1 | 6.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 100-94 | 51.5 | 49.3 | 2.2 | -8.23 | -4.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 64-64 | 50.0 | 49.8 | 0.2 | -8.88 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 143-112 | 56.1 | 49.5 | 6.5 | +10.51 | 4.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 100-95 | 51.3 | 49.4 | 1.9 | -9.29 | -4.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 397-385 | 50.8 | 49.8 | 0.9 | -24.24 | -3.1 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 389-384 | 50.3 | 50.2 | 0.1 | -28.37 | -3.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 64-51 | 55.7 | 50.6 | 5.1 | +7.17 | 6.2 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 155-118 | 56.8 | 49.9 | 6.9 | +17.73 | 6.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 112-111 | 50.2 | 50.4 | -0.2 | -9.19 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 395-387 | 50.5 | 49.8 | 0.7 | -27.89 | -3.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 326-321 | 50.4 | 50.0 | 0.4 | -26.08 | -4.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 82-65 | 55.8 | 50.5 | 5.2 | +9.31 | 6.3 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 230-217 | 51.5 | 49.7 | 1.8 | -17.93 | -4.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 110-110 | 50.0 | 50.4 | -0.4 | -10.12 | -4.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 918-919 | 50.0 | 49.8 | 0.2 | -90.52 | -4.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 84-65 | 56.4 | 50.6 | 5.8 | +11.14 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 222-207 | 51.7 | 50.1 | 1.7 | -12.34 | -2.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 75-65 | 53.6 | 50.5 | 3.1 | +3.05 | 2.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 327-321 | 50.5 | 50.0 | 0.5 | -25.17 | -3.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 29-23 | 55.8 | 50.6 | 5.2 | +2.46 | 4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 64-51 | 55.7 | 50.6 | 5.1 | +7.17 | 6.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 84-65 | 56.4 | 50.6 | 5.8 | +11.14 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 24-18 | 57.1 | 50.4 | 6.8 | +2.91 | 6.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 231-218 | 51.4 | 49.7 | 1.8 | -18.16 | -4.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 112-111 | 50.2 | 50.4 | -0.2 | -9.19 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 376-368 | 50.5 | 49.6 | 1.0 | -26.48 | -3.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 62-65 | 48.8 | 50.1 | -1.3 | -8.8 | -6.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 719-706 | 50.5 | 49.5 | 0.9 | -57.76 | -4.1 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 108-95 | 53.2 | 49.1 | 4.1 | -2.35 | -1.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 715-700 | 50.5 | 49.5 | 1.0 | -55.37 | -3.9 |  |  | DROP: below break-even |
| money_level+pin_move | spread | 303-304 | 49.9 | 49.8 | 0.1 | -30.32 | -5.0 |  |  | no edge shown yet |
| money_level+pin_value | spread | 238-218 | 52.2 | 49.4 | 2.8 | -12.28 | -2.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-24 | 52.0 | 50.5 | 1.5 | -1.62 | -3.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 121-126 | 49.0 | 50.6 | -1.7 | -15.58 | -6.3 |  |  | no edge shown yet |
| money_delta+money_level | spread | 105-108 | 49.3 | 50.2 | -0.9 | -13.4 | -6.3 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 198-214 | 48.1 | 50.5 | -2.4 | -35.4 | -8.6 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 84-64 | 56.8 | 50.6 | 6.2 | +9.6 | 6.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 193-210 | 47.9 | 50.4 | -2.5 | -35.97 | -8.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 169-170 | 49.9 | 50.9 | -1.1 | -13.08 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 35-23 | 60.3 | 50.9 | 9.4 | +8.99 | 15.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 60-52 | 53.6 | 50.9 | 2.7 | +2.92 | 2.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 46-30 | 60.5 | 50.2 | 10.4 | +11.57 | 15.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 99-105 | 48.5 | 50.8 | -2.3 | -15.17 | -7.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 46-58 | 44.2 | 50.5 | -6.3 | -16.68 | -16.0 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 39-37 | 51.3 | 50.8 | 0.5 | -1.87 | -2.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 50-51 | 49.5 | 51.0 | -1.5 | -4.87 | -4.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 63-51 | 55.3 | 50.9 | 4.3 | +6.65 | 5.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 91-91 | 50.0 | 51.0 | -1.0 | -6.62 | -3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 22-14 | 61.1 | 51.2 | 9.9 | +6.17 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-10 | 47.4 | 50.9 | -3.6 | -2.24 | -11.8 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.8 | -4.8 | -6.74 | -13.5 |  |  | no edge shown yet |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_delta | total | 231-212 | 52.1 | 50.0 | 2.1 | -0.53 | -0.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 517-544 | 48.7 | 50.0 | -1.3 | -76.52 | -7.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 515-530 | 49.3 | 50.0 | -0.7 | -64.12 | -6.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 937-980 | 48.9 | 50.0 | -1.1 | -125.83 | -6.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 151-148 | 50.5 | 50.0 | 0.5 | -14.66 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 83-65 | 56.1 | 50.0 | 6.1 | +8.78 | 5.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 156-131 | 54.4 | 50.0 | 4.4 | +7.62 | 2.7 |  |  | no edge shown yet |
| follow_move+money_moving | total | 562-583 | 49.1 | 50.0 | -0.9 | -70.74 | -6.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 576-587 | 49.5 | 50.0 | -0.5 | -61.85 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_move | total | 337-312 | 51.9 | 50.0 | 1.9 | -7.68 | -1.2 |  |  | no edge shown yet |
| money_level+pin_value | total | 302-266 | 53.2 | 50.0 | 3.2 | +3.08 | 0.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 272-226 | 54.6 | 50.0 | 4.6 | +18.47 | 3.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 342-356 | 49.0 | 50.0 | -1.0 | -40.77 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 384-382 | 50.1 | 50.0 | 0.1 | -32.07 | -4.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 222-233 | 48.8 | 50.0 | -1.2 | -28.71 | -6.3 |  |  | no edge shown yet |
| money_delta+money_moving | total | 316-299 | 51.4 | 50.0 | 1.3 | -9.56 | -1.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 472-454 | 51.0 | 50.0 | 1.0 | -27.35 | -3.0 |  |  | no edge shown yet |
| follow_move+pin_value | total | 236-190 | 55.4 | 50.0 | 5.4 | +22.24 | 5.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 245-218 | 52.9 | 50.0 | 2.9 | +2.49 | 0.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 248-222 | 52.8 | 50.0 | 2.8 | +1.23 | 0.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 129-110 | 54.0 | 50.0 | 4.0 | +5.11 | 2.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 131-108 | 54.8 | 50.0 | 4.8 | +8.93 | 3.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 111-78 | 58.7 | 50.0 | 8.8 | +20.62 | 10.9 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | total | 50-22 | 69.4 | 50.0 | 19.4 | +22.67 | 31.5 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 50.0 | 13.2 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 101-111 | 47.6 | 50.0 | -2.4 | -18.08 | -8.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 316-296 | 51.6 | 50.0 | 1.6 | -6.56 | -1.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 214-226 | 48.6 | 50.0 | -1.4 | -29.06 | -6.6 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 118-108 | 52.2 | 50.0 | 2.2 | -0.56 | -0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 168-140 | 54.5 | 50.0 | 4.5 | +13.73 | 4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 387-383 | 50.3 | 50.0 | 0.2 | -30.21 | -3.9 |  |  | no edge shown yet |
| follow_move+pin_move | total | 471-452 | 51.0 | 50.0 | 1.0 | -22.69 | -2.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 74-67 | 52.5 | 50.0 | 2.4 | +0.53 | 0.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-14 | 60.0 | 50.0 | 10.0 | +4.81 | 13.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 37-15 | 71.2 | 50.0 | 21.1 | +18.03 | 34.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 179-147 | 54.9 | 50.0 | 4.9 | +17.68 | 5.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 329-289 | 53.2 | 50.0 | 3.2 | +12.78 | 2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 64-46 | 58.2 | 50.0 | 8.1 | +12.73 | 11.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 111-85 | 56.6 | 50.0 | 6.6 | +16.05 | 8.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 207-167 | 55.3 | 50.0 | 5.3 | +23.08 | 6.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 319-282 | 53.1 | 50.0 | 3.0 | +10.61 | 1.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 213-172 | 55.3 | 50.0 | 5.3 | +23.64 | 6.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 191-154 | 55.4 | 50.0 | 5.3 | +21.45 | 6.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 74-51 | 59.2 | 50.0 | 9.2 | +16.1 | 12.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 179-147 | 54.9 | 50.0 | 4.9 | +17.68 | 5.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 213-172 | 55.3 | 50.0 | 5.3 | +23.64 | 6.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 76-53 | 58.9 | 50.0 | 8.9 | +15.77 | 12.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 329-289 | 53.2 | 50.0 | 3.2 | +12.78 | 2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 118-89 | 57.0 | 50.0 | 7.0 | +19.34 | 9.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 181-147 | 55.2 | 50.0 | 5.1 | +18.86 | 5.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 101-69 | 59.4 | 50.0 | 9.4 | +22.45 | 13.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 167-169 | 49.7 | 50.0 | -0.3 | -15.14 | -4.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 98-93 | 51.3 | 50.0 | 1.3 | -2.78 | -1.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 182-187 | 49.3 | 50.0 | -0.7 | -19.31 | -5.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 430-637 | 40.3 | -0.6 | -8.3 |  |
| rlm_quiet | close | 3k+ bets | 177-260 | 40.5 | -0.9 | -11.1 |  |
| rlm_quiet | close | <1k bets | 110-130 | 45.8 | 4.2 | 5.6 |  |
| rlm_quiet | close | pin $1-2k | 232-311 | 42.7 | -0.8 | -4.9 |  |
| rlm_quiet | close | pin $2k+ | 195-272 | 41.8 | 5.5 | -0.5 |  |
| rlm_quiet | close | pin limit <$1k | 125-114 | 52.3 | 2.5 | 3.5 |  |
| pin_move | close | 1-3k bets | 976-932 | 51.2 | 1.9 | 0.7 |  |
| pin_move | close | 3k+ bets | 391-439 | 47.1 | -2.9 | -8.7 |  |
| pin_move | close | <1k bets | 201-180 | 52.8 | 2.8 | 5.4 |  |
| pin_move | close | pin $1-2k | 734-707 | 50.9 | 1.0 | 0.4 |  |
| pin_move | close | pin $2k+ | 570-606 | 48.5 | -0.4 | -4.9 |  |
| pin_move | close | pin limit <$1k | 264-241 | 52.3 | 2.4 | 2.1 |  |
| money_delta | close | 1-3k bets | 562-705 | 44.4 | 0.4 | -6.7 |  |
| money_delta | close | 3k+ bets | 242-305 | 44.2 | 1.0 | -2.8 |  |
| money_delta | close | <1k bets | 110-146 | 43.0 | 0.1 | -0.0 |  |
| money_delta | close | pin $1-2k | 333-354 | 48.5 | 3.0 | 2.6 |  |
| money_delta | close | pin $2k+ | 238-343 | 41.0 | 0.9 | -8.2 |  |
| money_delta | close | pin limit <$1k | 141-124 | 53.2 | 3.3 | 3.7 |  |
| pin_rlm | close | 1-3k bets | 257-315 | 44.9 | 3.9 | 5.1 |  |
| pin_rlm | close | 3k+ bets | 98-147 | 40.0 | -1.0 | -11.0 |  |
| pin_rlm | close | <1k bets | 56-55 | 50.5 | 9.4 | 22.7 |  |
| pin_rlm | close | pin $1-2k | 184-216 | 46.0 | 2.7 | 6.6 |  |
| pin_rlm | close | pin $2k+ | 128-228 | 36.0 | 1.6 | -9.3 |  |
| pin_rlm | close | pin limit <$1k | 99-73 | 57.6 | 8.1 | 19.8 |  |
| follow_move | close | 1-3k bets | 1573-1474 | 51.6 | 1.5 | -4.1 |  |
| follow_move | close | 3k+ bets | 579-610 | 48.7 | -2.1 | -8.9 |  |
| follow_move | close | <1k bets | 380-315 | 54.7 | 3.3 | -0.2 |  |
| follow_move | close | pin $1-2k | 816-821 | 49.8 | -0.2 | -4.8 |  |
| follow_move | close | pin $2k+ | 698-632 | 52.5 | 2.1 | -1.9 |  |
| follow_move | close | pin limit <$1k | 315-291 | 52.0 | 1.9 | 0.2 |  |
| rlm_ratio | close | 1-3k bets | 362-468 | 43.6 | 1.0 | -3.8 |  |
| rlm_ratio | close | 3k+ bets | 131-184 | 41.6 | -0.6 | -9.9 |  |
| rlm_ratio | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| rlm_ratio | close | pin $1-2k | 218-237 | 47.9 | 3.5 | 5.1 |  |
| rlm_ratio | close | pin $2k+ | 124-193 | 39.1 | 2.9 | -8.1 |  |
| rlm_ratio | close | pin limit <$1k | 118-95 | 55.4 | 5.7 | 9.9 |  |
| money_level | close | 1-3k bets | 2055-1498 | 57.8 | 2.0 | -3.3 |  |
| money_level | close | 3k+ bets | 769-638 | 54.7 | -0.8 | -5.4 |  |
| money_level | close | <1k bets | 460-343 | 57.3 | 1.0 | -7.4 |  |
| money_level | close | pin $1-2k | 979-879 | 52.7 | -1.2 | -6.9 |  |
| money_level | close | pin $2k+ | 901-683 | 56.9 | -1.3 | -5.8 |  |
| money_level | close | pin limit <$1k | 354-346 | 50.6 | 0.3 | -4.2 |  |
| sharp_gap | close | 1-3k bets | 1609-1789 | 47.4 | -0.6 | -7.8 |  |
| sharp_gap | close | 3k+ bets | 619-747 | 45.3 | -2.1 | -8.0 |  |
| sharp_gap | close | <1k bets | 378-377 | 50.1 | 1.4 | -4.0 |  |
| sharp_gap | close | pin $1-2k | 836-947 | 46.9 | -1.2 | -5.7 |  |
| sharp_gap | close | pin $2k+ | 683-844 | 44.7 | -1.3 | -7.8 |  |
| sharp_gap | close | pin limit <$1k | 343-326 | 51.3 | 1.4 | 0.4 |  |
| money_moving | close | 1-3k bets | 1616-1789 | 47.5 | -0.7 | -7.9 |  |
| money_moving | close | 3k+ bets | 626-745 | 45.7 | -2.3 | -8.6 |  |
| money_moving | close | <1k bets | 370-377 | 49.5 | 1.1 | -3.7 |  |
| money_moving | close | pin $1-2k | 840-948 | 47.0 | -1.4 | -5.7 |  |
| money_moving | close | pin $2k+ | 694-834 | 45.4 | -0.7 | -6.9 |  |
| money_moving | close | pin limit <$1k | 335-339 | 49.7 | -0.1 | -2.5 |  |
| pin_value | close | 1-3k bets | 695-639 | 52.1 | 3.5 | 2.8 |  |
| pin_value | close | 3k+ bets | 243-272 | 47.2 | -2.1 | -8.8 |  |
| pin_value | close | <1k bets | 158-125 | 55.8 | 7.4 | 12.1 |  |
| pin_value | close | pin $1-2k | 518-515 | 50.1 | 1.3 | -1.9 |  |
| pin_value | close | pin $2k+ | 308-320 | 49.0 | 1.4 | 0.2 |  |
| pin_value | close | pin limit <$1k | 272-202 | 57.4 | 7.5 | 9.7 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-2 | 33.3 | -18.6 | -37.4 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 579-583 | 49.8 | -1.2 | -9.8 |  |
| consensus_gap | close | 3k+ bets | 254-230 | 52.5 | -0.3 | 1.1 |  |
| consensus_gap | close | <1k bets | 119-161 | 42.5 | -6.7 | -19.2 |  |
| consensus_gap | close | pin $1-2k | 285-260 | 52.3 | 0.4 | 2.5 |  |
| consensus_gap | close | pin $2k+ | 293-248 | 54.2 | -0.8 | -0.5 |  |
| consensus_gap | close | pin limit <$1k | 104-89 | 53.9 | 4.0 | 3.6 |  |
| consensus_gap+follow_move | close | 1-3k bets | 193-170 | 53.2 | 1.2 | -3.8 |  |
| consensus_gap+money_level | close | 1-3k bets | 398-230 | 63.4 | 2.9 | 1.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 250-294 | 46.0 | -2.5 | -9.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 145-120 | 54.7 | 3.3 | 7.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 205-198 | 50.9 | 4.0 | 3.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 250-297 | 45.7 | -2.3 | -9.9 |  |
| follow_move+money_level | close | 1-3k bets | 933-654 | 58.8 | 2.8 | -2.5 |  |
| follow_move+money_moving | close | 1-3k bets | 826-874 | 48.6 | 0.3 | -5.1 |  |
| follow_move+pin_move | close | 1-3k bets | 707-682 | 50.9 | 1.7 | -0.6 |  |
| follow_move+pin_value | close | 1-3k bets | 250-203 | 55.2 | 5.8 | 6.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 834-878 | 48.7 | 0.5 | -4.8 |  |
| money_level+money_moving | close | 1-3k bets | 1092-932 | 54.0 | 0.9 | -4.4 |  |
| money_level+pin_move | close | 1-3k bets | 530-453 | 53.9 | 0.9 | -1.8 |  |
| money_level+pin_value | close | 1-3k bets | 357-298 | 54.5 | 4.5 | 2.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 1080-927 | 53.8 | 0.9 | -4.4 |  |
| money_moving+pin_move | close | 1-3k bets | 560-568 | 49.6 | 1.7 | 1.1 |  |
| money_moving+pin_value | close | 1-3k bets | 318-311 | 50.6 | 2.6 | 0.7 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1560-1736 | 47.3 | -0.7 | -7.5 |  |
| pin_move+pin_value | close | 1-3k bets | 318-275 | 53.6 | 4.0 | 2.7 |  |
| pin_move+sharp_gap | close | 1-3k bets | 564-571 | 49.7 | 1.9 | 1.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 322-320 | 50.2 | 2.2 | -0.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 430-637 | 40.3 | -0.6 | -8.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 233-360 | 39.3 | -1.2 | -7.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 58-102 | 36.2 | -2.2 | -14.1 |  |
| follow_move+money_delta | close | 1-3k bets | 282-336 | 45.6 | 1.1 | -6.3 |  |
| money_delta+money_level | close | 1-3k bets | 173-170 | 50.4 | 2.5 | 0.7 |  |
| money_delta+money_moving | close | 1-3k bets | 412-577 | 41.7 | -0.9 | -9.6 |  |
| money_delta+pin_value | close | 1-3k bets | 122-106 | 53.5 | 6.5 | 8.4 |  |
| money_delta+sharp_gap | close | 1-3k bets | 410-573 | 41.7 | -0.9 | -9.4 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 208-216 | 49.1 | 3.7 | 2.5 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 33-50 | 39.8 | 1.6 | 2.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 89-64 | 58.2 | 10.5 | 12.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 244-252 | 49.2 | 6.2 | 11.0 |  |
| pin_rlm+pin_value | close | 1-3k bets | 71-66 | 51.8 | 6.2 | 9.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 257-315 | 44.9 | 3.9 | 5.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 135-179 | 43.0 | 2.0 | -3.2 |  |
| money_moving+pin_rlm | close | 1-3k bets | 251-307 | 45.0 | 3.9 | 5.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 40-53 | 43.0 | 3.3 | 0.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 362-468 | 43.6 | 1.0 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 187-249 | 42.9 | 0.2 | -9.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 138-128 | 51.9 | 3.9 | 0.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 353-456 | 43.6 | 1.0 | -3.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 212-217 | 49.4 | 5.5 | 7.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 66-53 | 55.5 | 7.3 | 5.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 362-468 | 43.6 | 1.0 | -3.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 30-70 | 30.0 | -6.6 | -24.7 |  |
| follow_move+pin_rlm | close | 1-3k bets | 201-233 | 46.3 | 4.1 | 2.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 227-356 | 38.9 | -1.5 | -7.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 215-260 | 45.3 | 2.7 | 1.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 107-163 | 39.6 | 0.8 | -1.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 201-233 | 46.3 | 4.1 | 2.9 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 186-309 | 37.6 | -1.7 | -7.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 130-207 | 38.6 | -2.2 | -15.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 58-63 | 47.9 | 0.5 | 0.2 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 100-77 | 56.5 | 0.9 | -0.7 |  |
| consensus_gap+money_moving | close | 3k+ bets | 111-125 | 47.0 | -2.9 | 4.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 75-63 | 54.3 | -0.3 | -0.8 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-18 | 37.9 | -3.7 | -14.9 |  |
| consensus_gap+pin_value | close | 3k+ bets | 87-80 | 52.1 | 3.8 | 5.2 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 7.5 | 7.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 108-126 | 46.2 | -2.7 | 4.7 |  |
| follow_move+money_moving | close | 3k+ bets | 293-369 | 44.3 | -4.4 | -14.0 |  |
| follow_move+pin_move | close | 3k+ bets | 299-313 | 48.9 | -1.3 | -5.0 |  |
| follow_move+pin_rlm | close | 3k+ bets | 87-105 | 45.3 | 3.1 | -0.3 |  |
| follow_move+pin_value | close | 3k+ bets | 90-96 | 48.4 | -1.5 | -8.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 131-184 | 41.6 | -0.6 | -9.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 291-372 | 43.9 | -4.1 | -13.4 |  |
| money_moving+pin_move | close | 3k+ bets | 202-266 | 43.2 | -5.3 | -14.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 94-139 | 40.3 | -0.6 | -9.9 |  |
| money_moving+pin_value | close | 3k+ bets | 113-148 | 43.3 | -5.2 | -13.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 125-176 | 41.5 | -0.8 | -10.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 596-717 | 45.4 | -2.2 | -8.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 93-121 | 43.5 | 0.5 | -4.0 |  |
| pin_move+pin_value | close | 3k+ bets | 114-132 | 46.3 | -3.3 | -12.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 87-102 | 46.0 | 2.3 | -0.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 199-272 | 42.3 | -5.8 | -14.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 25-32 | 43.9 | -3.6 | -16.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 87-105 | 45.3 | 3.1 | -0.3 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 98-147 | 40.0 | -1.0 | -11.0 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 24-25 | 49.0 | 0.2 | -6.8 |  |
| pin_value+sharp_gap | close | 3k+ bets | 114-149 | 43.3 | -5.3 | -13.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 131-184 | 41.6 | -0.6 | -9.9 |  |
| follow_move+money_delta | close | 3k+ bets | 104-152 | 40.6 | -3.0 | -13.0 |  |
| money_level+money_moving | close | 3k+ bets | 392-387 | 50.3 | -2.6 | -8.5 |  |
| money_level+sharp_gap | close | 3k+ bets | 380-382 | 49.9 | -2.5 | -8.2 |  |
| follow_move+money_level | close | 3k+ bets | 322-279 | 53.6 | -3.2 | -9.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 39-42 | 48.1 | 1.5 | -3.6 |  |
| consensus_gap+money_level | close | 3k+ bets | 162-124 | 56.6 | -3.6 | -7.4 |  |
| money_level+pin_move | close | 3k+ bets | 197-197 | 50.0 | -4.4 | -10.7 |  |
| money_level+pin_value | close | 3k+ bets | 123-138 | 47.1 | -3.3 | -12.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 21-29 | 42.0 | 1.9 | -9.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 177-260 | 40.5 | -0.9 | -11.1 |  |
| money_delta+money_moving | close | 3k+ bets | 181-244 | 42.6 | 0.2 | -2.9 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 78-126 | 38.2 | -1.5 | -12.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 96-157 | 37.9 | -3.1 | -15.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 92-152 | 37.7 | -3.6 | -16.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 36-39 | 48.0 | 8.7 | 28.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 56-89 | 38.6 | -1.9 | -11.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 177-237 | 42.8 | 0.5 | -2.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 103-128 | 44.6 | 2.0 | -1.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-73 | 40.7 | 0.8 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 26-36 | 41.9 | -7.1 | -20.4 |  |
| money_delta+money_level | close | 3k+ bets | 64-72 | 47.1 | 1.2 | -5.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 27-26 | 50.9 | 6.3 | 4.7 |  |
| money_delta+pin_value | close | 3k+ bets | 50-56 | 47.2 | -0.1 | -7.4 |  |
| money_delta+pin_move | close | 3k+ bets | 85-111 | 43.4 | -1.8 | -7.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 58-79 | 42.3 | 1.5 | -3.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 70-94 | 42.7 | 0.7 | -4.5 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| money_level+money_moving | close | <1k bets | 240-198 | 54.8 | 1.1 | -7.5 |  |
| money_level+sharp_gap | close | <1k bets | 251-198 | 55.9 | 1.9 | -6.8 |  |
| money_moving+sharp_gap | close | <1k bets | 361-369 | 49.5 | 1.1 | -3.6 |  |
| consensus_gap+money_level | close | <1k bets | 79-66 | 54.5 | -5.7 | -18.1 |  |
| consensus_gap+money_moving | close | <1k bets | 49-73 | 40.2 | -7.9 | -18.5 |  |
| consensus_gap+pin_move | close | <1k bets | 20-23 | 46.5 | -6.9 | -9.4 |  |
| consensus_gap+pin_value | close | <1k bets | 34-38 | 47.2 | 0.9 | 8.0 |  |
| consensus_gap+sharp_gap | close | <1k bets | 48-74 | 39.3 | -8.1 | -19.5 |  |
| money_level+pin_move | close | <1k bets | 106-90 | 54.1 | 0.7 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 73-63 | 53.7 | 3.6 | 0.8 |  |
| money_moving+pin_move | close | <1k bets | 101-96 | 51.3 | 3.6 | 10.8 |  |
| money_moving+pin_value | close | <1k bets | 68-48 | 58.6 | 10.8 | 22.8 |  |
| pin_move+pin_value | close | <1k bets | 76-54 | 58.5 | 9.0 | 13.9 |  |
| pin_move+sharp_gap | close | <1k bets | 101-96 | 51.3 | 3.3 | 9.1 |  |
| pin_value+sharp_gap | close | <1k bets | 67-47 | 58.8 | 10.8 | 23.2 |  |
| follow_move+money_delta | close | <1k bets | 56-62 | 47.5 | 3.7 | 6.0 |  |
| follow_move+money_moving | close | <1k bets | 186-155 | 54.5 | 5.2 | 5.2 |  |
| follow_move+pin_move | close | <1k bets | 135-121 | 52.7 | 2.7 | 6.8 |  |
| follow_move+sharp_gap | close | <1k bets | 188-156 | 54.7 | 5.0 | 3.5 |  |
| money_delta+money_moving | close | <1k bets | 79-115 | 40.7 | -0.5 | 1.2 |  |
| money_delta+pin_move | close | <1k bets | 28-39 | 41.8 | -2.8 | 0.2 |  |
| money_delta+sharp_gap | close | <1k bets | 79-115 | 40.7 | -0.5 | 1.2 |  |
| follow_move+rlm_quiet | close | <1k bets | 110-130 | 45.8 | 4.2 | 5.6 |  |
| follow_move+rlm_ratio | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 34-38 | 47.2 | 6.4 | 15.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 42-46 | 47.7 | 5.4 | 11.6 |  |
| money_moving+rlm_quiet | close | <1k bets | 65-57 | 53.3 | 11.7 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 84-79 | 51.5 | 8.9 | 15.9 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 54-50 | 51.9 | 11.8 | 25.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 63-59 | 51.6 | 10.0 | 21.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| follow_move+money_level | close | <1k bets | 214-126 | 62.9 | 4.8 | -1.4 |  |
| consensus_gap+money_delta | close | <1k bets | 12-29 | 29.3 | -6.6 | -11.3 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 3.2 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 24-35 | 40.7 | 0.5 | 5.2 |  |
| money_moving+pin_rlm | close | <1k bets | 56-55 | 50.5 | 9.4 | 22.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 56-55 | 50.5 | 9.4 | 22.7 |  |
| money_delta+pin_value | close | <1k bets | 22-13 | 62.9 | 15.8 | 39.6 |  |
| consensus_gap+follow_move | close | <1k bets | 39-30 | 56.5 | 0.1 | -10.5 |  |
| follow_move+pin_rlm | close | <1k bets | 45-36 | 55.6 | 13.5 | 35.6 |  |
| follow_move+pin_value | close | <1k bets | 58-30 | 65.9 | 16.6 | 25.9 |  |
| pin_move+pin_rlm | close | <1k bets | 52-42 | 55.3 | 11.8 | 32.2 |  |
| pin_move+rlm_quiet | close | <1k bets | 44-38 | 53.7 | 9.9 | 33.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 44-34 | 56.4 | 12.3 | 35.7 |  |
| pin_rlm+pin_value | close | <1k bets | 15-7 | 68.2 | 23.5 | 48.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 30-19 | 61.2 | 21.9 | 64.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 45-36 | 55.6 | 13.5 | 35.6 |  |
| pin_value+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 13.9 | 23.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 13-4 | 76.5 | 27.9 | 50.1 |  |
| money_delta+money_level | close | <1k bets | 22-33 | 40.0 | -5.3 | -21.3 |  |
| money_level+pin_rlm | close | <1k bets | 17-16 | 51.5 | 6.1 | 0.0 |  |
| money_level+rlm_ratio | close | <1k bets | 25-24 | 51.0 | 5.1 | -0.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.2 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.3 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 110-86 | 56.1 | 1.9 | 1.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 121-130 | 48.2 | -1.5 | 2.2 |  |
| consensus_gap+pin_move | close | pin $1-2k | 110-93 | 54.2 | 1.0 | 6.7 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-25 | 46.8 | 5.1 | 22.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 147-148 | 49.8 | 2.4 | 0.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-19 | 55.8 | 10.7 | 16.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 117-128 | 47.8 | -0.9 | 3.0 |  |
| follow_move+money_moving | close | pin $1-2k | 456-496 | 47.9 | -0.8 | -4.0 |  |
| follow_move+pin_move | close | pin $1-2k | 525-531 | 49.7 | -0.2 | -2.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 154-170 | 47.5 | 3.0 | 7.2 |  |
| follow_move+pin_value | close | pin $1-2k | 190-178 | 51.6 | 1.8 | -2.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 218-237 | 47.9 | 3.5 | 5.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 459-498 | 48.0 | -0.6 | -4.0 |  |
| money_moving+pin_move | close | pin $1-2k | 402-432 | 48.2 | -0.6 | -0.8 |  |
| money_moving+pin_rlm | close | pin $1-2k | 179-206 | 46.5 | 2.8 | 8.0 |  |
| money_moving+pin_value | close | pin $1-2k | 221-244 | 47.5 | -0.9 | -6.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 214-226 | 48.6 | 3.8 | 6.7 |  |
| money_moving+sharp_gap | close | pin $1-2k | 810-918 | 46.9 | -1.3 | -5.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 178-185 | 49.0 | 4.1 | 12.3 |  |
| pin_move+pin_value | close | pin $1-2k | 239-235 | 50.4 | 0.5 | -3.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 165-165 | 50.0 | 4.1 | 10.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 405-438 | 48.0 | -0.5 | -1.2 |  |
| pin_rlm+pin_value | close | pin $1-2k | 45-54 | 45.5 | -1.9 | -9.5 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 154-170 | 47.5 | 3.0 | 7.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 184-216 | 46.0 | 2.7 | 6.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-45 | 48.9 | -0.4 | -7.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 223-242 | 48.0 | -0.4 | -5.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 218-237 | 47.9 | 3.5 | 5.1 |  |
| follow_move+money_level | close | pin $1-2k | 468-403 | 53.7 | -0.4 | -5.7 |  |
| money_level+rlm_ratio | close | pin $1-2k | 82-70 | 53.9 | 6.6 | 4.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 522-539 | 49.2 | -2.2 | -9.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-24 | 40.0 | -2.8 | -13.3 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 232-311 | 42.7 | -0.8 | -4.9 |  |
| money_level+money_moving | close | pin $1-2k | 527-541 | 49.3 | -2.3 | -9.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 178-139 | 56.2 | -1.5 | -5.0 |  |
| money_level+pin_value | close | pin $1-2k | 261-242 | 51.9 | 1.9 | -2.8 |  |
| money_level+pin_move | close | pin $1-2k | 392-361 | 52.1 | -0.6 | -4.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 139-172 | 44.7 | 1.3 | 4.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 153-190 | 44.6 | -0.2 | 1.5 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 82-113 | 42.1 | -0.6 | 6.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 110-146 | 43.0 | 0.7 | 5.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 137-177 | 43.6 | 0.5 | 2.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 61-52 | 54.0 | 7.4 | 5.4 |  |
| follow_move+money_delta | close | pin $1-2k | 172-185 | 48.2 | 2.8 | 1.5 |  |
| money_delta+money_moving | close | pin $1-2k | 240-289 | 45.4 | 1.1 | -0.5 |  |
| money_delta+pin_move | close | pin $1-2k | 157-158 | 49.8 | 3.3 | 5.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 102-124 | 45.1 | 2.1 | 2.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 117-132 | 47.0 | 2.9 | 3.1 |  |
| money_delta+sharp_gap | close | pin $1-2k | 238-285 | 45.5 | 1.3 | -0.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 102-93 | 52.3 | 4.5 | 1.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-36 | 50.0 | 8.3 | 29.7 |  |
| money_delta+pin_value | close | pin $1-2k | 95-85 | 52.8 | 4.7 | 5.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 77-110 | 41.2 | -1.3 | -4.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-65 | 38.7 | -10.4 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 94-67 | 58.4 | 0.6 | -4.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 23-54 | 29.9 | -4.9 | -32.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 199-123 | 61.8 | -3.5 | -5.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 105-144 | 42.2 | -6.7 | -9.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 90-81 | 52.6 | -0.6 | -4.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 100-100 | 50.0 | 4.8 | 9.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-21 | 27.6 | -6.1 | -39.7 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 105-148 | 41.5 | -7.2 | -9.0 |  |
| follow_move+money_delta | close | pin $2k+ | 99-143 | 40.9 | 0.9 | -10.1 |  |
| follow_move+money_level | close | pin $2k+ | 390-260 | 60.0 | 0.2 | -3.1 |  |
| follow_move+money_moving | close | pin $2k+ | 316-362 | 46.6 | 0.4 | -6.8 |  |
| follow_move+pin_move | close | pin $2k+ | 433-414 | 51.1 | 2.1 | -0.2 |  |
| follow_move+pin_value | close | pin $2k+ | 92-78 | 54.1 | 5.8 | 8.1 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 124-193 | 39.1 | 2.9 | -8.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 310-364 | 46.0 | -0.1 | -7.5 |  |
| money_delta+money_level | close | pin $2k+ | 64-65 | 49.6 | 4.5 | -0.1 |  |
| money_delta+money_moving | close | pin $2k+ | 171-273 | 38.5 | 0.6 | -9.2 |  |
| money_delta+pin_move | close | pin $2k+ | 94-148 | 38.8 | -2.2 | -12.8 |  |
| money_delta+pin_value | close | pin $2k+ | 52-68 | 43.3 | -0.7 | -7.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 59-101 | 36.9 | 0.5 | -12.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 169-270 | 38.5 | 0.6 | -9.1 |  |
| money_level+money_moving | close | pin $2k+ | 468-438 | 51.7 | -1.6 | -6.1 |  |
| money_level+pin_move | close | pin $2k+ | 296-247 | 54.5 | -1.7 | -5.1 |  |
| money_level+pin_value | close | pin $2k+ | 141-139 | 50.4 | 0.0 | -6.6 |  |
| money_level+rlm_ratio | close | pin $2k+ | 43-43 | 50.0 | 4.6 | 0.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 463-444 | 51.0 | -2.1 | -6.6 |  |
| money_moving+pin_move | close | pin $2k+ | 294-347 | 45.9 | -0.2 | -6.0 |  |
| money_moving+pin_value | close | pin $2k+ | 150-172 | 46.6 | 0.1 | -0.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 124-191 | 39.4 | 3.2 | -7.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 674-825 | 45.0 | -1.1 | -7.3 |  |
| pin_move+pin_value | close | pin $2k+ | 138-135 | 50.5 | 1.8 | -3.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 100-128 | 43.9 | 6.3 | 2.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 290-351 | 45.2 | -0.8 | -6.7 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 19-19 | 50.0 | 6.3 | -2.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 150-176 | 46.0 | -0.5 | -1.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 124-193 | 39.1 | 2.9 | -8.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-44 | 24.1 | -9.0 | -34.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-27 | 30.8 | -2.4 | -34.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 102-147 | 41.0 | 5.8 | -1.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 195-272 | 41.8 | 5.5 | -0.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 128-225 | 36.3 | 2.0 | -8.5 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 93-154 | 37.7 | 4.2 | -7.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 113-157 | 41.9 | 5.5 | 1.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 138-176 | 43.9 | 6.4 | 3.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 61-113 | 35.1 | 3.9 | -6.4 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 102-147 | 41.0 | 5.8 | -1.5 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 128-228 | 36.0 | 1.6 | -9.3 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 71-133 | 34.8 | 3.6 | -9.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 92-155 | 37.2 | 3.6 | -8.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 62-130 | 32.3 | -1.8 | -16.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 42-29 | 59.2 | 15.1 | 18.0 |  |
| pin_rlm+pin_value | close | pin $2k+ | 26-34 | 43.3 | 2.9 | -0.1 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 56-94 | 37.3 | 1.7 | -12.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 19-26 | 42.2 | -1.2 | 4.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 77-75 | 50.7 | 0.8 | -2.7 |  |
| money_level+money_moving | close | pin limit <$1k | 175-180 | 49.3 | -0.7 | -6.0 |  |
| money_level+sharp_gap | close | pin limit <$1k | 174-170 | 50.6 | 0.5 | -3.8 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 318-309 | 50.7 | 0.9 | -0.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 58-56 | 50.9 | 0.6 | -5.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 40-32 | 55.6 | 6.3 | 11.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 80-68 | 54.1 | 4.5 | 4.9 |  |
| follow_move+money_moving | close | pin limit <$1k | 191-185 | 50.8 | 0.9 | -0.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 201-186 | 51.9 | 2.0 | 1.1 |  |
| money_level+pin_move | close | pin limit <$1k | 145-135 | 51.8 | 1.7 | -1.5 |  |
| money_level+pin_value | close | pin limit <$1k | 151-119 | 55.9 | 5.9 | 5.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 131-92 | 58.7 | 8.8 | 13.5 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 45-25 | 64.3 | 14.5 | 20.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 52-47 | 52.5 | 3.3 | 4.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 53-48 | 52.5 | 3.2 | 3.8 |  |
| follow_move+money_level | close | pin limit <$1k | 163-152 | 51.7 | 1.4 | -2.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 183-174 | 51.3 | 1.3 | 0.0 |  |
| follow_move+pin_value | close | pin limit <$1k | 116-74 | 61.1 | 11.0 | 15.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 167-154 | 52.0 | 2.2 | 3.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 128-92 | 58.2 | 8.3 | 12.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 169-153 | 52.5 | 2.6 | 3.9 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 130-99 | 56.8 | 6.9 | 9.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 125-114 | 52.3 | 2.5 | 3.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 85-72 | 54.1 | 4.5 | 8.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 117-104 | 52.9 | 3.1 | 3.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 21-12 | 63.6 | 15.0 | 34.3 |  |
| money_delta+money_level | close | pin limit <$1k | 38-39 | 49.4 | -0.9 | -5.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 47-22 | 68.1 | 18.4 | 36.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 115-102 | 53.0 | 3.2 | 3.6 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 70-60 | 53.8 | 4.1 | 6.7 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-6 | 66.7 | 19.2 | 51.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 53-39 | 57.6 | 8.0 | 15.5 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 94-70 | 57.3 | 7.8 | 19.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 98-73 | 57.3 | 7.7 | 16.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 40-17 | 70.2 | 20.5 | 41.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 99-73 | 57.6 | 8.1 | 19.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 41-18 | 69.5 | 19.4 | 32.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 40-35 | 53.3 | 3.8 | 2.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 71-60 | 54.2 | 4.6 | 9.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 77-57 | 57.5 | 7.8 | 15.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 118-95 | 55.4 | 5.7 | 9.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 63-54 | 53.8 | 4.0 | 3.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 77-69 | 52.7 | 3.1 | 6.3 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 110-90 | 55.0 | 5.3 | 9.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 78-60 | 56.5 | 6.8 | 13.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 44-29 | 60.3 | 11.1 | 25.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 77-57 | 57.5 | 7.8 | 15.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 73-57 | 56.2 | 6.6 | 13.4 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 118-95 | 55.4 | 5.7 | 9.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 30-25 | 54.5 | 4.1 | 4.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.5 | 3.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 41-18 | 69.5 | 19.5 | 32.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 13-7 | 65.0 | 16.1 | 24.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.0 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 72-94 | 43.4 | 7.0 | 14.6 | 0.35 |
| rlm_quiet | early | first seen late | 16-31 | 34.0 | -7.2 | -22.8 | 0.43 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.2 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-35 | 43.5 | -6.4 | -15.6 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.9 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.8 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 14-15 | 48.3 | 9.2 | 10.6 | 0.6 |
| money_delta | early | first seen late | 7-4 | 63.6 | 19.9 | 60.7 | 0.58 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.7 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.4 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -0.8 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.1 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.1 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1242-1103 | 53.0 | 2.6 | -1.8 | 0.07 |
| follow_move | early | first seen late | 177-146 | 54.8 | 2.8 | -5.6 | 0.26 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.2 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.7 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.3 | 25.9 | 0.46 |
| money_level | early | <1k bets | 282-187 | 60.1 | 1.0 | -5.7 | -0.22 |
| money_level | early | first seen late | 115-63 | 64.6 | 7.4 | 5.6 | 0.14 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | -0.2 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.7 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.8 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 234-200 | 53.9 | 4.7 | 3.7 | 0.12 |
| sharp_gap | early | first seen late | 83-87 | 48.8 | 1.6 | 2.2 | 0.42 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.3 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.7 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 164-149 | 52.4 | 2.4 | 3.3 | 0.3 |
| money_moving | early | first seen late | 68-39 | 63.6 | 13.4 | 18.3 | -0.11 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.7 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-62 | 48.3 | -1.5 | -8.6 | 0.1 |
| pin_value | early | first seen late | 37-40 | 48.1 | -0.1 | -9.5 | 0.14 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-37 | 55.4 | 5.4 | 5.1 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.7 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 602-623 | 49.1 | -2.3 | -10.2 | 0.48 |
| consensus_gap | early | first seen late | 85-105 | 44.7 | -4.3 | -13.1 | 0.19 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-25 | 46.8 | -4.1 | -13.8 | 0.2 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.2 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 39.0 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.5 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.4 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.1 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 21.9 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.7 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.9 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.7 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.3 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.4 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.4 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.9 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.9 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.9 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.1 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.9 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.9 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 97-77 | 55.7 | 1.6 | 2.0 | 0.95 |
| consensus_gap+money_level | early | <1k bets | 66-47 | 58.4 | -6.7 | -13.7 | -0.14 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -5.4 | -6.0 | 0.92 |
| consensus_gap+sharp_gap | early | <1k bets | 46-53 | 46.5 | -6.9 | -19.9 | 0.27 |
| money_level+money_moving | early | <1k bets | 94-65 | 59.1 | 2.3 | -1.6 | 0.19 |
| money_level+sharp_gap | early | <1k bets | 159-100 | 61.4 | 4.8 | -1.3 | -0.08 |
| money_moving+sharp_gap | early | <1k bets | 99-87 | 53.2 | 5.6 | 14.5 | 0.38 |
| follow_move+money_level | early | <1k bets | 136-60 | 69.4 | 9.4 | 5.5 | 0.08 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 11.2 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 81-62 | 56.6 | 7.0 | 21.8 | 0.64 |
| follow_move+sharp_gap | early | <1k bets | 120-76 | 61.2 | 12.4 | 22.8 | 0.37 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -3.9 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.7 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 9.0 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.9 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 72-94 | 43.4 | 7.0 | 14.6 | 0.35 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.8 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-36 | 51.4 | 14.9 | 45.7 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-26 | 55.2 | 20.2 | 65.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.7 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.5 | -7.4 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 22-24 | 47.8 | -0.7 | -10.5 | 0.24 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.7 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.4 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.4 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.0 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.3 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.3 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.2 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.3 | 7.8 | 1.52 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.3 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.0 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.1 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.2 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.1 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 24-18 | 57.1 | 20.8 | 90.8 | 0.96 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 12.0 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 16.0 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 13.9 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.7 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 27-16 | 62.8 | 2.1 | -5.8 | 0.37 |
| consensus_gap+money_moving | early | first seen late | 14-13 | 51.9 | 8.2 | 5.0 | -0.01 |
| consensus_gap+pin_value | early | first seen late | 18-23 | 43.9 | -2.6 | -18.2 | 0.46 |
| follow_move+rlm_quiet | early | first seen late | 16-31 | 34.0 | -7.2 | -22.8 | 0.43 |
| follow_move+rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| follow_move+sharp_gap | early | first seen late | 42-34 | 55.3 | 6.2 | 0.0 | 0.54 |
| money_level+money_moving | early | first seen late | 47-21 | 69.1 | 14.0 | 18.1 | -0.13 |
| money_level+pin_value | early | first seen late | 11-9 | 55.0 | 5.4 | 3.2 | 0.45 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 5-16 | 23.8 | -13.2 | -30.7 | 1.02 |
| rlm_quiet+sharp_gap | early | first seen late | 7-17 | 29.2 | -9.5 | -23.3 | 1.06 |
| rlm_ratio+sharp_gap | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| money_level+sharp_gap | early | first seen late | 61-40 | 60.4 | 7.3 | 8.1 | 0.45 |
| money_moving+sharp_gap | early | first seen late | 40-25 | 61.5 | 14.5 | 24.0 | 0.17 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.7 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 6-4 | 60.0 | 16.9 | 57.2 | 0.54 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 6-3 | 66.7 | 24.3 | 76.0 | 0.71 |
| pin_value+sharp_gap | early | first seen late | 13-8 | 61.9 | 12.1 | 16.6 | 0.1 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 22-21 | 51.2 | -3.1 | -14.5 | 0.95 |
| consensus_gap+rlm_quiet | early | first seen late | 3-5 | 37.5 | -9.4 | -29.7 | 1.52 |
| follow_move+pin_value | early | first seen late | 17-18 | 48.6 | -0.3 | -9.2 | -0.09 |
| pin_value+rlm_quiet | early | first seen late | 2-6 | 25.0 | -22.1 | -53.2 | -0.25 |
| consensus_gap+sharp_gap | early | first seen late | 16-24 | 40.0 | -2.7 | 11.1 | 0.92 |
| follow_move+money_level | early | first seen late | 56-28 | 66.7 | 8.1 | 1.3 | 0.3 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.7 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 29-11 | 72.5 | 18.8 | 15.3 | -0.11 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.2 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 4-0 | 100.0 | 51.0 | 91.4 | 0.25 |
| money_delta+rlm_quiet | early | first seen late | 2-0 | 100.0 | 51.0 | 89.2 | 0.5 |
| money_moving+rlm_quiet | early | first seen late | 2-3 | 40.0 | -0.5 | -25.8 | 1.22 |
| money_moving+rlm_ratio | early | first seen late | 5-6 | 45.5 | 5.9 | -11.9 | 0.96 |
| consensus_gap+rlm_ratio | early | first seen late | 2-3 | 40.0 | -5.4 | -24.4 | 1.26 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -18.0 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.9 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.4 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.6 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.2 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.4 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.1 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.4 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.4 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -0.8 | -33.3 | -1.9 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.9 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.5 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.4 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -5.0 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.4 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.4 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -2.1 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.2 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.4 | -23.3 | 0.99 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 7.8 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.6 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.7 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.6 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.9 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.9 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.9 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.4 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.5 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.4 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-5 | 58.3 | 4.9 | 1.9 | -0.21 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 15.4 | 23.1 | 0.05 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.2 | -33.8 | -0.03 |
| money_level+money_moving | early | pin limit <$1k | 16-7 | 69.6 | 18.7 | 29.9 | -0.03 |
| money_level+sharp_gap | early | pin limit <$1k | 17-12 | 58.6 | 12.1 | 13.6 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 19.2 | 30.1 | 0.08 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.6 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.0 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.5 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 19.1 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.2 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 4.0 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 28.0 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.6 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.9 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.5 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -25.9 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.1 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.2 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.6 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.5 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.1 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.0 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | -0.0 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -1.0 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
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
| rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_quiet | early | <1k bets | 22-20 | 52.4 | 17.9 | 31.8 | 0.42 |
| rlm_quiet | early | first seen late | 8-17 | 32.0 | -6.7 | -15.8 | -0.32 |
| rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.95 |
| rlm_quiet | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 115.3 | 1.93 |
| pin_move | early | <1k bets | 3-5 | 37.5 | -4.2 | -27.7 | 0.4 |
| pin_move | early | first seen late | 2-4 | 33.3 | -23.5 | -48.1 | -0.02 |
| pin_move | early | pin $1-2k | 0-3 | 0.0 | -34.9 | -100.0 | 0.23 |
| pin_move | early | pin limit <$1k | 3-2 | 60.0 | 14.3 | 15.7 | 0.5 |
| money_delta | early | <1k bets | 7-6 | 53.8 | 12.6 | 21.7 | -0.52 |
| money_delta | early | first seen late | 3-2 | 60.0 | 14.9 | 12.2 | 1.0 |
| money_delta | early | pin limit <$1k | 2-0 | 100.0 | 49.5 | 90.9 | -0.5 |
| pin_rlm | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| follow_move | early | 1-3k bets | 3-0 | 100.0 | 57.1 | 98.9 | 1.17 |
| follow_move | early | <1k bets | 299-256 | 53.9 | 2.0 | -5.8 | 0.19 |
| follow_move | early | first seen late | 121-102 | 54.3 | 1.3 | -6.9 | 0.13 |
| follow_move | early | pin $1-2k | 12-8 | 60.0 | 2.2 | -6.2 | -0.2 |
| follow_move | early | pin limit <$1k | 20-10 | 66.7 | 17.4 | 27.4 | 0.24 |
| rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_ratio | early | <1k bets | 22-10 | 68.8 | 31.1 | 49.3 | 0.69 |
| rlm_ratio | early | first seen late | 7-8 | 46.7 | 5.5 | 24.0 | -0.33 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| rlm_ratio | early | pin limit <$1k | 4-0 | 100.0 | 61.7 | 110.7 | 1.32 |
| money_level | early | 1-3k bets | 1-1 | 50.0 | -12.0 | -3.7 | 1.8 |
| money_level | early | <1k bets | 97-69 | 58.4 | -1.0 | -9.7 | -0.46 |
| money_level | early | first seen late | 75-42 | 64.1 | 5.7 | 2.7 | 0.4 |
| money_level | early | pin $1-2k | 9-2 | 81.8 | 10.6 | 14.5 | 0.57 |
| money_level | early | pin limit <$1k | 4-5 | 44.4 | -5.4 | -14.5 | -0.46 |
| sharp_gap | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| sharp_gap | early | <1k bets | 85-75 | 53.1 | 5.0 | -1.7 | 0.16 |
| sharp_gap | early | first seen late | 60-48 | 55.6 | 6.6 | 18.1 | 0.42 |
| sharp_gap | early | pin $1-2k | 6-4 | 60.0 | 3.1 | -17.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 21.9 | 36.1 | 0.14 |
| money_moving | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| money_moving | early | <1k bets | 56-57 | 49.6 | -2.3 | -12.9 | 0.2 |
| money_moving | early | first seen late | 46-26 | 63.9 | 13.0 | 16.3 | -0.21 |
| money_moving | early | pin $1-2k | 3-3 | 50.0 | -7.8 | -38.2 | 1.13 |
| money_moving | early | pin limit <$1k | 4-2 | 66.7 | 12.7 | 28.0 | 0.07 |
| pin_value | early | <1k bets | 21-18 | 53.8 | 4.6 | 1.8 | -0.06 |
| pin_value | early | first seen late | 30-31 | 49.2 | 1.3 | -7.2 | 0.19 |
| pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -19.2 | -0.38 |
| pin_value | early | pin limit <$1k | 15-10 | 60.0 | 10.0 | 13.6 | 0.12 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -26.4 | -52.3 | -1.0 |
| book_lag | early | first seen late | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 0-3 | 0.0 | -57.1 | -100.0 | -1.13 |
| consensus_gap | early | <1k bets | 139-180 | 43.6 | -4.1 | -15.6 | 0.35 |
| consensus_gap | early | first seen late | 51-72 | 41.5 | -4.9 | -10.3 | 0.35 |
| consensus_gap | early | pin $1-2k | 4-11 | 26.7 | -15.3 | -37.8 | 0.38 |
| consensus_gap | early | pin limit <$1k | 5-12 | 29.4 | -21.7 | -44.5 | 0.14 |
| follow_move+money_level | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 92.6 | 4.0 |
| follow_move+money_moving | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| follow_move+sharp_gap | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| money_level+money_moving | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 92.6 | 4.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 92.6 | 4.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| consensus_gap+money_level | early | 1-3k bets | 0-1 | 0.0 | -73.5 | -100.0 | -0.4 |
| follow_move+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| follow_move+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| consensus_gap+follow_move | early | <1k bets | 18-25 | 41.9 | -7.9 | -21.4 | 0.81 |
| consensus_gap+money_level | early | <1k bets | 18-14 | 56.2 | -10.5 | -10.4 | -0.22 |
| consensus_gap+money_moving | early | <1k bets | 6-14 | 30.0 | -22.1 | -52.4 | 0.38 |
| consensus_gap+sharp_gap | early | <1k bets | 14-27 | 34.1 | -12.9 | -42.1 | 0.69 |
| money_level+money_moving | early | <1k bets | 31-27 | 53.4 | -6.1 | -15.9 | -0.13 |
| money_level+sharp_gap | early | <1k bets | 53-36 | 59.6 | 3.1 | -4.4 | -0.24 |
| money_moving+sharp_gap | early | <1k bets | 31-33 | 48.4 | -0.8 | -11.8 | 0.24 |
| follow_move+money_level | early | <1k bets | 54-25 | 68.4 | 7.5 | 1.0 | -0.14 |
| follow_move+money_delta | early | <1k bets | 3-4 | 42.9 | 2.8 | 17.8 | 0.34 |
| follow_move+money_moving | early | <1k bets | 32-22 | 59.3 | 6.3 | 5.7 | 0.67 |
| follow_move+sharp_gap | early | <1k bets | 47-22 | 68.1 | 18.9 | 23.4 | 0.43 |
| money_delta+money_level | early | <1k bets | 2-2 | 50.0 | 5.7 | 13.7 | 1.7 |
| money_delta+money_moving | early | <1k bets | 6-6 | 50.0 | 9.6 | 15.9 | -0.56 |
| money_delta+sharp_gap | early | <1k bets | 5-4 | 55.6 | 15.8 | 33.4 | -0.74 |
| follow_move+pin_value | early | <1k bets | 7-3 | 70.0 | 20.4 | 30.7 | -0.33 |
| follow_move+rlm_quiet | early | <1k bets | 22-20 | 52.4 | 17.9 | 31.8 | 0.42 |
| money_moving+rlm_quiet | early | <1k bets | 9-9 | 50.0 | 14.3 | 22.0 | 0.38 |
| rlm_quiet+sharp_gap | early | <1k bets | 15-8 | 65.2 | 29.4 | 43.8 | -0.04 |
| follow_move+rlm_ratio | early | <1k bets | 22-10 | 68.8 | 31.1 | 49.3 | 0.69 |
| rlm_quiet+rlm_ratio | early | <1k bets | 14-5 | 73.7 | 37.2 | 64.1 | 0.16 |
| rlm_ratio+sharp_gap | early | <1k bets | 22-10 | 68.8 | 31.1 | 49.3 | 0.69 |
| pin_move+pin_value | early | <1k bets | 0-2 | 0.0 | -50.6 | -100.0 | 0.0 |
| follow_move+pin_move | early | <1k bets | 3-0 | 100.0 | 57.5 | 92.9 | 0.83 |
| consensus_gap+pin_value | early | <1k bets | 6-10 | 37.5 | -10.7 | -30.4 | 0.29 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 15.5 | 3.0 | 0.68 |
| consensus_gap+rlm_ratio | early | <1k bets | 4-2 | 66.7 | 28.2 | 34.8 | 0.53 |
| follow_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_value+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 11.5 | -4.5 | -1.9 |
| pin_value+sharp_gap | early | <1k bets | 3-2 | 60.0 | 14.9 | 14.5 | -0.96 |
| consensus_gap+pin_move | early | <1k bets | 0-2 | 0.0 | -26.5 | -100.0 | -0.15 |
| money_level+pin_value | early | <1k bets | 3-1 | 75.0 | 25.3 | 43.2 | 0.0 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 6-5 | 54.5 | 17.2 | 15.7 | 1.84 |
| money_level+pin_move | early | <1k bets | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| money_level+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| money_moving+rlm_ratio | early | <1k bets | 8-5 | 61.5 | 20.5 | 44.4 | 0.21 |
| money_delta+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -1.2 | 23.3 | -2.8 |
| money_delta+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 32.2 | 111.3 | 0.87 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_value | early | <1k bets | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | first seen late | 15-13 | 53.6 | -6.8 | -18.9 | 1.01 |
| consensus_gap+money_moving | early | first seen late | 11-9 | 55.0 | 13.6 | 20.3 | 0.12 |
| consensus_gap+pin_value | early | first seen late | 14-18 | 43.8 | -2.1 | -18.3 | 0.43 |
| follow_move+rlm_quiet | early | first seen late | 8-17 | 32.0 | -6.7 | -15.8 | -0.32 |
| follow_move+rlm_ratio | early | first seen late | 7-8 | 46.7 | 5.5 | 24.0 | -0.33 |
| follow_move+sharp_gap | early | first seen late | 28-17 | 62.2 | 10.3 | 13.6 | 0.18 |
| money_level+money_moving | early | first seen late | 34-14 | 70.8 | 14.2 | 15.4 | -0.19 |
| money_level+pin_value | early | first seen late | 8-8 | 50.0 | 0.1 | -5.7 | 0.5 |
| money_moving+pin_value | early | first seen late | 8-6 | 57.1 | 7.3 | 6.9 | 0.36 |
| rlm_quiet+rlm_ratio | early | first seen late | 2-6 | 25.0 | -10.5 | 11.2 | -0.85 |
| rlm_quiet+sharp_gap | early | first seen late | 3-6 | 33.3 | -3.9 | 20.1 | -0.42 |
| rlm_ratio+sharp_gap | early | first seen late | 7-8 | 46.7 | 5.5 | 24.0 | -0.33 |
| money_level+sharp_gap | early | first seen late | 45-25 | 64.3 | 9.4 | 10.1 | 0.62 |
| money_moving+sharp_gap | early | first seen late | 29-16 | 64.4 | 15.5 | 23.3 | 0.09 |
| money_delta+money_level | early | first seen late | 1-1 | 50.0 | -0.6 | -4.5 | 0.5 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 14.9 | 12.2 | 1.0 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 2-2 | 50.0 | 5.7 | -5.5 | 1.25 |
| pin_value+sharp_gap | early | first seen late | 10-6 | 62.5 | 12.4 | 18.3 | 0.06 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 13-15 | 46.4 | -6.3 | -20.6 | 0.75 |
| consensus_gap+rlm_quiet | early | first seen late | 1-4 | 20.0 | -20.5 | -63.3 | 1.26 |
| follow_move+pin_value | early | first seen late | 13-15 | 46.4 | -2.3 | -13.1 | -0.04 |
| pin_value+rlm_quiet | early | first seen late | 1-4 | 20.0 | -25.3 | -63.3 | 0.2 |
| consensus_gap+sharp_gap | early | first seen late | 12-19 | 38.7 | -4.2 | 19.2 | 1.05 |
| follow_move+money_level | early | first seen late | 38-21 | 64.4 | 4.8 | -3.6 | 0.19 |
| money_level+rlm_ratio | early | first seen late | 5-2 | 71.4 | 23.8 | 38.6 | 0.26 |
| pin_value+rlm_ratio | early | first seen late | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| follow_move+money_moving | early | first seen late | 20-8 | 71.4 | 16.8 | 13.3 | -0.53 |
| consensus_gap+money_delta | early | first seen late | 3-0 | 100.0 | 50.9 | 87.1 | 0.0 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | first seen late | 1-2 | 33.3 | -8.1 | -38.9 | -0.57 |
| money_moving+rlm_ratio | early | first seen late | 3-3 | 50.0 | 7.5 | -3.1 | 0.02 |
| consensus_gap+rlm_ratio | early | first seen late | 0-2 | 0.0 | -38.5 | -100.0 | 1.15 |
| consensus_gap+pin_move | early | first seen late | 0-3 | 0.0 | -56.7 | -100.0 | 0.53 |
| follow_move+pin_move | early | first seen late | 2-3 | 40.0 | -18.4 | -37.7 | 0.18 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -14.9 | -36.4 | 0.33 |
| money_level+pin_move | early | first seen late | 1-1 | 50.0 | -23.5 | -39.8 | -0.05 |
| pin_move+sharp_gap | early | first seen late | 1-0 | 100.0 | 26.5 | 20.4 | -0.7 |
| follow_move+money_level | early | pin $1-2k | 6-2 | 75.0 | 4.7 | 4.0 | -0.05 |
| follow_move+sharp_gap | early | pin $1-2k | 4-2 | 66.7 | 5.2 | -8.9 | -0.77 |
| money_level+sharp_gap | early | pin $1-2k | 6-1 | 85.7 | 15.8 | 17.7 | 0.3 |
| consensus_gap+follow_move | early | pin $1-2k | 1-4 | 20.0 | -29.7 | -65.7 | 0.08 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 1-4 | 20.0 | -24.6 | -65.7 | -0.66 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.95 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -57.4 | 0.05 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| follow_move+pin_value | early | pin $1-2k | 3-1 | 75.0 | 25.9 | 37.9 | -1.57 |
| follow_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.95 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| money_level+money_moving | early | pin $1-2k | 3-1 | 75.0 | 1.5 | -7.4 | 2.07 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-1 | 50.0 | 12.6 | -4.5 | -2.4 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+money_level | early | pin $1-2k | 1-1 | 50.0 | -23.5 | -14.8 | 2.85 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -73.5 | -100.0 | 2.8 |
| follow_move+money_moving | early | pin $1-2k | 2-1 | 66.7 | -6.8 | -26.5 | 1.17 |
| money_moving+sharp_gap | early | pin $1-2k | 1-2 | 33.3 | -24.5 | -63.9 | 1.37 |
| consensus_gap+pin_move | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -0.15 |
| money_level+pin_value | early | pin $1-2k | 1-0 | 100.0 | 51.7 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | pin limit <$1k | 0-2 | 0.0 | -61.5 | -100.0 | -1.3 |
| consensus_gap+money_moving | early | pin limit <$1k | 0-2 | 0.0 | -61.5 | -100.0 | -1.3 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_level+money_moving | early | pin limit <$1k | 2-2 | 50.0 | -5.7 | -3.5 | -0.65 |
| money_level+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 10.6 | 9.9 | -0.21 |
| money_moving+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 44.2 | 0.0 |
| follow_move+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.8 | 26.0 | 0.5 |
| follow_move+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 49.8 | 92.3 | 1.33 |
| follow_move+rlm_quiet | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 115.3 | 1.93 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-0 | 100.0 | 59.3 | 106.7 | 1.06 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-0 | 100.0 | 49.5 | 90.9 | 1.5 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 61.5 | 127.5 | 1.4 |
| follow_move+rlm_ratio | early | pin limit <$1k | 4-0 | 100.0 | 61.7 | 110.7 | 1.32 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 164.0 | 2.8 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 4-0 | 100.0 | 61.7 | 110.7 | 1.32 |
| pin_move+pin_value | early | pin limit <$1k | 0-2 | 0.0 | -50.6 | -100.0 | 0.0 |
| follow_move+pin_move | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 92.9 | 0.83 |
| consensus_gap+pin_value | early | pin limit <$1k | 5-6 | 45.5 | -4.3 | -14.3 | 0.73 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.5 | -6.5 | 1.0 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 3-0 | 100.0 | 57.8 | 92.9 | 0.83 |
| money_level+pin_value | early | pin limit <$1k | 2-1 | 66.7 | 16.5 | 27.3 | 0.0 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.8 | 92.9 | 0.83 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.5 | 27.3 | 0.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_level+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 95.2 | 1.0 |
| rlm_quiet | close | 1-3k bets | 311-464 | 40.1 | -0.5 | -8.3 |  |
| rlm_quiet | close | 3k+ bets | 131-198 | 39.8 | -1.2 | -12.8 |  |
| rlm_quiet | close | <1k bets | 86-100 | 46.2 | 4.7 | 8.9 |  |
| rlm_quiet | close | pin $1-2k | 185-226 | 45.0 | 1.5 | -0.4 |  |
| rlm_quiet | close | pin $2k+ | 140-207 | 40.3 | 4.5 | -0.3 |  |
| rlm_quiet | close | pin limit <$1k | 88-77 | 53.3 | 3.7 | 7.0 |  |
| pin_move | close | 1-3k bets | 664-616 | 51.9 | 2.9 | 2.6 |  |
| pin_move | close | 3k+ bets | 269-310 | 46.5 | -3.7 | -9.9 |  |
| pin_move | close | <1k bets | 134-108 | 55.4 | 5.7 | 12.8 |  |
| pin_move | close | pin $1-2k | 499-469 | 51.5 | 1.8 | 2.0 |  |
| pin_move | close | pin $2k+ | 393-412 | 48.8 | 0.2 | -3.1 |  |
| pin_move | close | pin limit <$1k | 175-156 | 52.9 | 2.9 | 3.1 |  |
| money_delta | close | 1-3k bets | 360-445 | 44.7 | 1.1 | -6.2 |  |
| money_delta | close | 3k+ bets | 161-195 | 45.2 | 1.9 | -3.4 |  |
| money_delta | close | <1k bets | 71-84 | 45.8 | 2.7 | 14.1 |  |
| money_delta | close | pin $1-2k | 217-236 | 47.9 | 2.7 | 2.2 |  |
| money_delta | close | pin $2k+ | 155-226 | 40.7 | 1.1 | -6.5 |  |
| money_delta | close | pin limit <$1k | 91-70 | 56.5 | 6.6 | 8.4 |  |
| pin_rlm | close | 1-3k bets | 169-218 | 43.7 | 3.2 | -0.1 |  |
| pin_rlm | close | 3k+ bets | 66-99 | 40.0 | -0.4 | -10.3 |  |
| pin_rlm | close | <1k bets | 35-33 | 51.5 | 10.3 | 31.7 |  |
| pin_rlm | close | pin $1-2k | 123-148 | 45.4 | 2.5 | 5.4 |  |
| pin_rlm | close | pin $2k+ | 89-158 | 36.0 | 1.9 | -10.9 |  |
| pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.3 | 16.3 |  |
| follow_move | close | 1-3k bets | 1018-989 | 50.7 | 1.4 | -4.0 |  |
| follow_move | close | 3k+ bets | 386-430 | 47.3 | -3.0 | -10.9 |  |
| follow_move | close | <1k bets | 256-204 | 55.7 | 5.3 | 5.4 |  |
| follow_move | close | pin $1-2k | 554-532 | 51.0 | 1.5 | -1.5 |  |
| follow_move | close | pin $2k+ | 474-446 | 51.5 | 1.8 | -1.1 |  |
| follow_move | close | pin limit <$1k | 207-186 | 52.7 | 2.6 | 2.1 |  |
| rlm_ratio | close | 1-3k bets | 234-312 | 42.9 | 1.4 | -4.2 |  |
| rlm_ratio | close | 3k+ bets | 82-138 | 37.3 | -3.9 | -19.7 |  |
| rlm_ratio | close | <1k bets | 58-55 | 51.3 | 9.2 | 20.8 |  |
| rlm_ratio | close | pin $1-2k | 148-162 | 47.7 | 4.4 | 6.9 |  |
| rlm_ratio | close | pin $2k+ | 84-139 | 37.7 | 2.4 | -9.2 |  |
| rlm_ratio | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 10.5 |  |
| money_level | close | 1-3k bets | 1350-995 | 57.6 | 1.7 | -3.9 |  |
| money_level | close | 3k+ bets | 522-442 | 54.1 | -1.5 | -6.4 |  |
| money_level | close | <1k bets | 311-219 | 58.7 | 2.1 | -4.7 |  |
| money_level | close | pin $1-2k | 654-596 | 52.3 | -1.5 | -7.9 |  |
| money_level | close | pin $2k+ | 616-461 | 57.2 | -1.3 | -5.0 |  |
| money_level | close | pin limit <$1k | 227-224 | 50.3 | -0.1 | -4.8 |  |
| sharp_gap | close | 1-3k bets | 1077-1159 | 48.2 | -0.1 | -7.5 |  |
| sharp_gap | close | 3k+ bets | 405-527 | 43.5 | -4.0 | -13.7 |  |
| sharp_gap | close | <1k bets | 261-234 | 52.7 | 3.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 555-638 | 46.5 | -1.3 | -6.0 |  |
| sharp_gap | close | pin $2k+ | 456-581 | 44.0 | -2.0 | -9.8 |  |
| sharp_gap | close | pin limit <$1k | 224-204 | 52.3 | 2.4 | 1.5 |  |
| money_moving | close | 1-3k bets | 1081-1160 | 48.2 | -0.1 | -7.4 |  |
| money_moving | close | 3k+ bets | 413-523 | 44.1 | -4.0 | -13.9 |  |
| money_moving | close | <1k bets | 255-234 | 52.1 | 3.3 | 2.3 |  |
| money_moving | close | pin $1-2k | 563-634 | 47.0 | -1.1 | -5.4 |  |
| money_moving | close | pin $2k+ | 466-573 | 44.9 | -1.2 | -8.5 |  |
| money_moving | close | pin limit <$1k | 222-210 | 51.4 | 1.5 | -0.1 |  |
| pin_value | close | 1-3k bets | 473-404 | 53.9 | 4.9 | 4.4 |  |
| pin_value | close | 3k+ bets | 159-186 | 46.1 | -3.5 | -11.5 |  |
| pin_value | close | <1k bets | 102-80 | 56.0 | 7.0 | 12.7 |  |
| pin_value | close | pin $1-2k | 351-327 | 51.8 | 2.5 | -0.3 |  |
| pin_value | close | pin $2k+ | 207-206 | 50.1 | 1.7 | 1.1 |  |
| pin_value | close | pin limit <$1k | 178-138 | 56.3 | 6.3 | 6.8 |  |
| book_lag | close | 3k+ bets | 0-2 | 0.0 | -52.1 | -100.0 |  |
| consensus_gap | close | 1-3k bets | 367-303 | 54.8 | 1.5 | -7.6 |  |
| consensus_gap | close | 3k+ bets | 172-133 | 56.4 | 0.7 | -0.8 |  |
| consensus_gap | close | <1k bets | 79-83 | 48.8 | -4.4 | -10.9 |  |
| consensus_gap | close | pin $1-2k | 174-139 | 55.6 | 1.7 | 4.9 |  |
| consensus_gap | close | pin $2k+ | 209-139 | 60.1 | 1.9 | 3.8 |  |
| consensus_gap | close | pin limit <$1k | 53-46 | 53.5 | 3.9 | 1.5 |  |
| follow_move+pin_move | close | 1-3k bets | 481-456 | 51.3 | 2.5 | 1.4 |  |
| money_delta+money_moving | close | 1-3k bets | 270-367 | 42.4 | 0.0 | -8.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 269-365 | 42.4 | 0.1 | -8.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1052-1135 | 48.1 | -0.1 | -7.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 256-133 | 65.8 | 4.2 | 0.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 311-464 | 40.1 | -0.5 | -8.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 161-190 | 45.9 | 3.8 | 3.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 104-90 | 53.6 | 1.5 | -6.4 |  |
| follow_move+money_level | close | 1-3k bets | 559-400 | 58.3 | 2.4 | -2.2 |  |
| money_level+money_moving | close | 1-3k bets | 709-595 | 54.4 | 1.0 | -5.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 707-596 | 54.3 | 1.0 | -5.2 |  |
| consensus_gap+money_moving | close | 1-3k bets | 151-141 | 51.7 | 0.3 | -8.8 |  |
| consensus_gap+pin_move | close | 1-3k bets | 90-64 | 58.4 | 6.6 | 11.6 |  |
| consensus_gap+pin_value | close | 1-3k bets | 117-97 | 54.7 | 6.8 | 6.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 153-141 | 52.0 | 0.8 | -8.4 |  |
| follow_move+money_moving | close | 1-3k bets | 519-553 | 48.4 | 0.8 | -4.3 |  |
| follow_move+pin_value | close | 1-3k bets | 175-126 | 58.1 | 8.2 | 13.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 526-559 | 48.5 | 0.8 | -4.6 |  |
| money_level+pin_move | close | 1-3k bets | 336-276 | 54.9 | 1.7 | -0.2 |  |
| money_level+pin_value | close | 1-3k bets | 245-197 | 55.4 | 5.2 | 3.7 |  |
| money_moving+pin_move | close | 1-3k bets | 365-355 | 50.7 | 3.3 | 3.7 |  |
| money_moving+pin_value | close | 1-3k bets | 216-189 | 53.3 | 5.0 | 4.1 |  |
| pin_move+pin_value | close | 1-3k bets | 217-174 | 55.5 | 5.6 | 4.9 |  |
| pin_move+sharp_gap | close | 1-3k bets | 362-359 | 50.2 | 2.9 | 2.8 |  |
| pin_value+sharp_gap | close | 1-3k bets | 218-195 | 52.8 | 4.4 | 3.0 |  |
| follow_move+money_delta | close | 1-3k bets | 186-224 | 45.4 | 2.0 | -5.3 |  |
| money_delta+pin_move | close | 1-3k bets | 137-132 | 50.9 | 6.7 | 5.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 99-152 | 39.4 | -0.4 | -12.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 234-312 | 42.9 | 1.4 | -4.2 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 170-250 | 40.5 | 0.6 | -4.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 231-305 | 43.1 | 1.6 | -3.5 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 134-221 | 37.7 | -1.1 | -7.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 169-254 | 40.0 | -0.0 | -6.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 234-312 | 42.9 | 1.4 | -4.2 |  |
| money_delta+money_level | close | 1-3k bets | 98-95 | 50.8 | 2.8 | -1.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 18-40 | 31.0 | -6.2 | -37.4 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 21-23 | 47.7 | 9.0 | -3.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 121-171 | 41.4 | 0.3 | -10.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 16-21 | 43.2 | 4.3 | -8.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 50-34 | 59.5 | 12.1 | 15.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 168-213 | 44.1 | 3.5 | 1.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 169-218 | 43.7 | 3.2 | -0.1 |  |
| money_level+rlm_ratio | close | 1-3k bets | 79-71 | 52.7 | 6.0 | 2.1 |  |
| consensus_gap+money_delta | close | 1-3k bets | 32-34 | 48.5 | 8.4 | 2.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 138-161 | 46.2 | 4.9 | 5.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 86-122 | 41.3 | 1.4 | -10.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 164-172 | 48.8 | 6.5 | 10.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 144-149 | 49.1 | 6.1 | 9.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 82-121 | 40.4 | 1.8 | 1.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 138-161 | 46.2 | 4.9 | 5.4 |  |
| money_delta+pin_value | close | 1-3k bets | 77-60 | 56.2 | 9.6 | 14.6 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 44-42 | 51.2 | 3.0 | 9.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 41-31 | 56.9 | 8.6 | 8.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 42-42 | 50.0 | 4.7 | -3.8 |  |
| money_level+money_moving | close | 3k+ bets | 249-266 | 48.3 | -4.9 | -13.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 238-264 | 47.4 | -5.3 | -13.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 390-505 | 43.6 | -4.1 | -14.0 |  |
| follow_move+money_delta | close | 3k+ bets | 65-104 | 38.5 | -4.5 | -17.4 |  |
| follow_move+money_level | close | 3k+ bets | 202-188 | 51.8 | -5.2 | -12.6 |  |
| follow_move+money_moving | close | 3k+ bets | 189-261 | 42.0 | -6.4 | -19.3 |  |
| follow_move+pin_move | close | 3k+ bets | 206-220 | 48.4 | -1.8 | -6.0 |  |
| follow_move+pin_rlm | close | 3k+ bets | 57-72 | 44.2 | 3.0 | -2.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 82-138 | 37.3 | -3.9 | -19.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 185-265 | 41.1 | -6.6 | -19.6 |  |
| money_delta+money_level | close | 3k+ bets | 33-50 | 39.8 | -6.2 | -21.3 |  |
| money_delta+money_moving | close | 3k+ bets | 119-160 | 42.7 | 0.1 | -6.3 |  |
| money_delta+pin_move | close | 3k+ bets | 50-68 | 42.4 | -2.8 | -6.6 |  |
| money_delta+pin_rlm | close | 3k+ bets | 37-51 | 42.0 | 1.8 | 0.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 41-69 | 37.3 | -3.6 | -15.8 |  |
| money_delta+sharp_gap | close | 3k+ bets | 117-156 | 42.9 | 0.5 | -5.6 |  |
| money_level+pin_move | close | 3k+ bets | 130-135 | 49.1 | -5.9 | -13.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 12-17 | 41.4 | -3.3 | -20.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 16-30 | 34.8 | -11.7 | -33.1 |  |
| money_moving+pin_move | close | 3k+ bets | 130-181 | 41.8 | -6.8 | -16.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 63-92 | 40.6 | 0.3 | -8.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 78-132 | 37.1 | -4.3 | -20.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 62-79 | 44.0 | 1.4 | -2.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 54-68 | 44.3 | 1.6 | -4.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 127-187 | 40.4 | -7.8 | -18.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 57-72 | 44.2 | 3.0 | -2.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 66-99 | 40.0 | -0.4 | -10.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 82-138 | 37.3 | -3.9 | -19.7 |  |
| consensus_gap+money_level | close | 3k+ bets | 117-78 | 60.0 | -1.9 | -4.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 77-73 | 51.3 | -1.8 | -2.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 73-74 | 49.7 | -2.0 | -3.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 131-198 | 39.8 | -1.2 | -12.8 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 77-96 | 44.5 | 2.5 | -1.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 45-64 | 41.3 | 1.4 | -6.9 |  |
| money_level+pin_value | close | 3k+ bets | 75-95 | 44.1 | -6.5 | -17.2 |  |
| money_moving+pin_value | close | 3k+ bets | 72-99 | 42.1 | -7.0 | -16.8 |  |
| pin_value+sharp_gap | close | 3k+ bets | 73-101 | 42.0 | -7.2 | -17.1 |  |
| consensus_gap+follow_move | close | 3k+ bets | 69-50 | 58.0 | -0.4 | -3.4 |  |
| consensus_gap+pin_value | close | 3k+ bets | 51-47 | 52.0 | 2.5 | 4.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 69-119 | 36.7 | -4.3 | -20.3 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 71-123 | 36.6 | -4.0 | -20.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-54 | 41.9 | 2.9 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-100 | 36.7 | -2.5 | -17.8 |  |
| pin_move+pin_value | close | 3k+ bets | 80-92 | 46.5 | -3.3 | -12.2 |  |
| follow_move+pin_value | close | 3k+ bets | 56-63 | 47.1 | -2.8 | -11.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 24-16 | 60.0 | 19.9 | 37.4 |  |
| consensus_gap+pin_move | close | 3k+ bets | 52-44 | 54.2 | -2.3 | -5.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 14-17 | 45.2 | 3.8 | -12.7 |  |
| money_delta+pin_value | close | 3k+ bets | 32-37 | 46.4 | -1.6 | -6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | -4.5 | -16.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-12 | 40.0 | -2.3 | -24.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-9 | 52.6 | 12.0 | 3.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 19-17 | 52.8 | 4.6 | 0.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 15-15 | 50.0 | 2.3 | -4.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 |  |
| consensus_gap+money_level | close | <1k bets | 60-39 | 60.6 | -1.5 | -9.5 |  |
| consensus_gap+money_moving | close | <1k bets | 32-33 | 49.2 | -4.3 | -4.2 |  |
| consensus_gap+pin_value | close | <1k bets | 20-24 | 45.5 | -3.5 | 3.3 |  |
| consensus_gap+sharp_gap | close | <1k bets | 31-33 | 48.4 | -4.4 | -4.5 |  |
| follow_move+pin_move | close | <1k bets | 93-76 | 55.0 | 5.6 | 15.7 |  |
| follow_move+rlm_quiet | close | <1k bets | 86-100 | 46.2 | 4.7 | 8.9 |  |
| money_level+money_moving | close | <1k bets | 162-116 | 58.3 | 4.0 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 55-45 | 55.0 | 5.0 | 3.5 |  |
| money_level+sharp_gap | close | <1k bets | 170-116 | 59.4 | 4.8 | -1.4 |  |
| money_moving+pin_value | close | <1k bets | 51-32 | 61.4 | 12.7 | 25.9 |  |
| money_moving+sharp_gap | close | <1k bets | 248-228 | 52.1 | 3.5 | 3.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 34-27 | 55.7 | 12.5 | 42.9 |  |
| pin_value+sharp_gap | close | <1k bets | 50-32 | 61.0 | 12.2 | 25.1 |  |
| follow_move+money_moving | close | <1k bets | 129-90 | 58.9 | 10.0 | 15.9 |  |
| follow_move+sharp_gap | close | <1k bets | 129-91 | 58.6 | 9.6 | 14.7 |  |
| money_level+pin_move | close | <1k bets | 72-52 | 58.1 | 5.1 | 6.5 |  |
| money_moving+rlm_quiet | close | <1k bets | 50-44 | 53.2 | 11.6 | 28.8 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.8 | 26.8 |  |
| follow_move+money_delta | close | <1k bets | 38-41 | 48.1 | 3.8 | 11.8 |  |
| follow_move+pin_rlm | close | <1k bets | 29-24 | 54.7 | 13.4 | 47.5 |  |
| follow_move+pin_value | close | <1k bets | 40-18 | 69.0 | 19.4 | 32.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 58-55 | 51.3 | 9.2 | 20.8 |  |
| money_delta+money_moving | close | <1k bets | 52-69 | 43.0 | 1.3 | 15.8 |  |
| money_delta+pin_move | close | <1k bets | 15-21 | 41.7 | -3.2 | 16.1 |  |
| money_delta+pin_rlm | close | <1k bets | 12-20 | 37.5 | -3.8 | 12.8 |  |
| money_delta+pin_value | close | <1k bets | 15-5 | 75.0 | 27.7 | 78.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 26-28 | 48.1 | 6.9 | 21.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 26-30 | 46.4 | 3.9 | 16.5 |  |
| money_delta+sharp_gap | close | <1k bets | 52-69 | 43.0 | 1.3 | 15.8 |  |
| money_moving+pin_move | close | <1k bets | 65-52 | 55.6 | 8.0 | 23.4 |  |
| money_moving+pin_rlm | close | <1k bets | 35-33 | 51.5 | 10.3 | 31.7 |  |
| money_moving+rlm_ratio | close | <1k bets | 58-53 | 52.3 | 9.9 | 23.0 |  |
| pin_move+pin_rlm | close | <1k bets | 33-25 | 56.9 | 13.4 | 44.9 |  |
| pin_move+pin_value | close | <1k bets | 51-34 | 60.0 | 9.9 | 14.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 28-20 | 58.3 | 15.0 | 55.3 |  |
| pin_move+sharp_gap | close | <1k bets | 65-51 | 56.0 | 8.5 | 24.5 |  |
| pin_rlm+pin_value | close | <1k bets | 10-4 | 71.4 | 24.9 | 41.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 23-14 | 62.2 | 23.7 | 80.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 29-24 | 54.7 | 13.4 | 47.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 35-33 | 51.5 | 10.3 | 31.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-6 | 70.0 | 21.2 | 37.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 26.9 | 49.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 44-40 | 52.4 | 12.1 | 30.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 58-55 | 51.3 | 9.2 | 20.8 |  |
| consensus_gap+follow_move | close | <1k bets | 30-10 | 75.0 | 14.2 | 19.1 |  |
| consensus_gap+pin_move | close | <1k bets | 14-10 | 58.3 | 2.1 | 4.1 |  |
| follow_move+money_level | close | <1k bets | 137-66 | 67.5 | 9.4 | 8.1 |  |
| money_delta+money_level | close | <1k bets | 10-15 | 40.0 | -7.2 | -21.0 |  |
| money_level+pin_rlm | close | <1k bets | 8-9 | 47.1 | -0.7 | -10.9 |  |
| money_level+rlm_ratio | close | <1k bets | 12-11 | 52.2 | 5.5 | 0.4 |  |
| consensus_gap+money_delta | close | <1k bets | 8-8 | 50.0 | 8.6 | 67.1 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.3 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.6 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.1 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 160-194 | 45.2 | 1.1 | -0.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 158-192 | 45.1 | 1.1 | -0.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 541-617 | 46.7 | -1.2 | -5.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 68-40 | 63.0 | 7.2 | 9.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 113-82 | 57.9 | -0.4 | -4.6 |  |
| consensus_gap+money_moving | close | pin $1-2k | 66-65 | 50.4 | -0.6 | 6.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 66-49 | 57.4 | 3.6 | 7.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 80-77 | 51.0 | 2.4 | 3.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 64-65 | 49.6 | -0.5 | 7.3 |  |
| follow_move+money_level | close | pin $1-2k | 287-232 | 55.3 | 1.4 | -2.7 |  |
| follow_move+money_moving | close | pin $1-2k | 301-306 | 49.6 | 1.7 | 0.5 |  |
| follow_move+pin_move | close | pin $1-2k | 359-354 | 50.4 | 0.8 | 0.1 |  |
| follow_move+pin_value | close | pin $1-2k | 133-110 | 54.7 | 4.7 | 3.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 301-311 | 49.2 | 1.4 | -0.2 |  |
| money_level+money_moving | close | pin $1-2k | 328-343 | 48.9 | -2.6 | -10.3 |  |
| money_level+pin_move | close | pin $1-2k | 249-224 | 52.6 | 0.0 | -3.5 |  |
| money_level+pin_value | close | pin $1-2k | 185-164 | 53.0 | 2.9 | -0.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 322-345 | 48.3 | -2.9 | -10.9 |  |
| money_moving+pin_move | close | pin $1-2k | 256-265 | 49.1 | 0.6 | 1.8 |  |
| money_moving+pin_value | close | pin $1-2k | 154-146 | 51.3 | 2.6 | 1.2 |  |
| pin_move+pin_value | close | pin $1-2k | 167-144 | 53.7 | 3.6 | 1.9 |  |
| pin_move+sharp_gap | close | pin $1-2k | 256-272 | 48.5 | 0.3 | 0.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 156-147 | 51.5 | 2.8 | 1.4 |  |
| follow_move+money_delta | close | pin $1-2k | 117-126 | 48.1 | 3.2 | 2.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 185-226 | 45.0 | 1.5 | -0.4 |  |
| money_delta+pin_move | close | pin $1-2k | 98-93 | 51.3 | 5.3 | 9.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 65-84 | 43.6 | 1.3 | -0.1 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 119-141 | 45.8 | 1.2 | 4.1 |  |
| follow_move+pin_rlm | close | pin $1-2k | 105-118 | 47.1 | 3.4 | 9.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 148-162 | 47.7 | 4.4 | 6.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 120-123 | 49.4 | 4.7 | 13.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 108-109 | 49.8 | 4.6 | 13.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 67-86 | 43.8 | 1.7 | 11.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 105-118 | 47.1 | 3.4 | 9.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 123-148 | 45.4 | 2.5 | 5.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 90-113 | 44.3 | 2.4 | 8.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 113-135 | 45.6 | 2.7 | 6.3 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 148-162 | 47.7 | 4.4 | 6.9 |  |
| money_delta+money_level | close | pin $1-2k | 60-55 | 52.2 | 4.5 | 0.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 65-81 | 44.5 | 1.9 | 0.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 75-90 | 45.5 | 2.4 | 2.0 |  |
| money_level+pin_rlm | close | pin $1-2k | 32-28 | 53.3 | 6.9 | 3.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 42-36 | 53.8 | 7.7 | 3.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 121-140 | 46.4 | 3.0 | 7.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 146-154 | 48.7 | 4.9 | 9.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 116-131 | 47.0 | 3.8 | 8.9 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-13 | 50.0 | 6.8 | -3.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-42 | 44.0 | -4.9 | -15.6 |  |
| money_delta+pin_value | close | pin $1-2k | 56-42 | 57.1 | 9.5 | 18.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-10 | 65.5 | 22.9 | 85.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-5 | 66.7 | 22.6 | 30.4 |  |
| pin_rlm+pin_value | close | pin $1-2k | 30-29 | 50.8 | 4.2 | -1.3 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-24 | 51.0 | 2.2 | -2.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-7 | 56.2 | 13.2 | 15.1 |  |
| follow_move+pin_move | close | pin $2k+ | 299-287 | 51.0 | 2.4 | 1.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 144-75 | 65.8 | -0.8 | -0.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 140-207 | 40.3 | 4.5 | -0.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 102-133 | 43.4 | 6.6 | 4.7 |  |
| money_level+money_moving | close | pin $2k+ | 316-301 | 51.2 | -2.3 | -6.7 |  |
| money_level+sharp_gap | close | pin $2k+ | 311-306 | 50.4 | -2.9 | -7.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 452-568 | 44.3 | -1.6 | -9.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 66-54 | 55.0 | 7.5 | 11.7 |  |
| follow_move+money_level | close | pin $2k+ | 250-171 | 59.4 | -0.6 | -3.4 |  |
| follow_move+money_moving | close | pin $2k+ | 206-255 | 44.7 | -0.8 | -8.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 199-256 | 43.7 | -1.5 | -9.8 |  |
| money_level+pin_move | close | pin $2k+ | 195-155 | 55.7 | -1.1 | -3.8 |  |
| money_moving+pin_move | close | pin $2k+ | 197-234 | 45.7 | -0.1 | -5.3 |  |
| pin_move+sharp_gap | close | pin $2k+ | 193-237 | 44.9 | -0.9 | -6.3 |  |
| money_delta+money_level | close | pin $2k+ | 39-43 | 47.6 | 1.7 | -4.5 |  |
| money_delta+money_moving | close | pin $2k+ | 114-188 | 37.7 | 0.2 | -8.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 114-186 | 38.0 | 0.5 | -7.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 74-81 | 47.7 | -4.9 | -8.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 72-82 | 46.8 | -5.4 | -8.4 |  |
| money_level+pin_value | close | pin $2k+ | 86-88 | 49.4 | -1.2 | -8.2 |  |
| money_moving+pin_value | close | pin $2k+ | 94-108 | 46.5 | -0.7 | -4.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 94-111 | 45.9 | -1.6 | -6.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-22 | 31.2 | -5.4 | -35.1 |  |
| money_level+pin_rlm | close | pin $2k+ | 27-19 | 58.7 | 13.4 | 13.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 89-155 | 36.5 | 2.5 | -9.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 89-158 | 36.0 | 1.9 | -10.9 |  |
| follow_move+money_delta | close | pin $2k+ | 68-103 | 39.8 | 0.7 | -10.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 84-139 | 37.7 | 2.4 | -9.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 40-76 | 34.5 | -0.9 | -15.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 84-138 | 37.8 | 2.6 | -8.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 84-139 | 37.7 | 2.4 | -9.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 29-30 | 49.2 | 4.2 | -4.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 67-39 | 63.2 | 2.1 | 2.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 66-47 | 58.4 | 2.8 | 4.3 |  |
| follow_move+pin_value | close | pin $2k+ | 59-47 | 55.7 | 6.7 | 14.4 |  |
| pin_move+pin_value | close | pin $2k+ | 92-90 | 50.5 | 1.3 | -4.9 |  |
| follow_move+pin_rlm | close | pin $2k+ | 74-104 | 41.6 | 7.2 | 1.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 74-104 | 41.6 | 7.2 | 1.6 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-19 | 44.1 | -1.4 | 13.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 65-116 | 35.9 | 3.3 | -8.4 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 64-116 | 35.6 | 2.6 | -9.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 40-72 | 35.7 | 1.2 | -12.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 49-99 | 33.1 | 2.5 | -9.7 |  |
| money_delta+pin_move | close | pin $2k+ | 63-98 | 39.1 | -1.3 | -8.5 |  |
| money_delta+pin_rlm | close | pin $2k+ | 41-90 | 31.3 | -2.3 | -17.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 81-109 | 42.6 | 6.7 | 4.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 72-90 | 44.4 | 7.7 | 5.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 47-84 | 35.9 | 5.0 | -2.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 16-26 | 38.1 | 1.3 | -8.7 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-14 | 36.4 | -0.7 | -22.0 |  |
| money_delta+pin_value | close | pin $2k+ | 34-46 | 42.5 | -2.2 | -4.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-8 | 50.0 | 13.9 | 9.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 15-12 | 55.6 | 11.1 | 7.5 |  |
| pin_rlm+pin_value | close | pin $2k+ | 20-21 | 48.8 | 6.2 | -6.4 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 26-15 | 63.4 | 13.8 | 20.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 29-31 | 48.3 | -1.8 | -9.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 29-30 | 49.2 | -0.1 | -6.5 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 43-37 | 53.8 | 4.0 | 1.6 |  |
| follow_move+money_level | close | pin limit <$1k | 108-98 | 52.4 | 1.9 | -1.1 |  |
| follow_move+money_moving | close | pin limit <$1k | 124-111 | 52.8 | 2.8 | 3.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 79-51 | 60.8 | 10.5 | 15.3 |  |
| money_level+money_moving | close | pin limit <$1k | 105-103 | 50.5 | 0.2 | -4.1 |  |
| money_level+pin_value | close | pin limit <$1k | 104-86 | 54.7 | 4.5 | 3.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 91-67 | 57.6 | 7.6 | 9.3 |  |
| follow_move+pin_move | close | pin limit <$1k | 122-114 | 51.7 | 1.7 | 1.8 |  |
| money_level+pin_move | close | pin limit <$1k | 94-87 | 51.9 | 1.6 | -1.4 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 212-196 | 52.0 | 2.1 | 1.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 89-67 | 57.1 | 6.9 | 8.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 88-77 | 53.3 | 3.7 | 7.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 107-92 | 53.8 | 3.8 | 6.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-6 | 70.0 | 21.1 | 33.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 24-22 | 52.2 | 2.6 | -1.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.4 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.7 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.7 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 28-30 | 48.3 | -1.0 | -8.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 46-38 | 54.8 | 4.9 | 5.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 45-35 | 56.2 | 6.7 | 17.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 10.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 129-113 | 53.3 | 3.3 | 4.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 74-59 | 55.6 | 5.8 | 6.8 |  |
| money_delta+pin_move | close | pin limit <$1k | 41-30 | 57.7 | 7.8 | 10.9 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 29-22 | 56.9 | 7.0 | 9.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 31-18 | 63.3 | 13.9 | 22.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.7 | 3.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 73-59 | 55.3 | 5.4 | 6.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 56-43 | 56.6 | 7.0 | 15.9 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 57-43 | 57.0 | 7.6 | 16.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 70-58 | 54.7 | 5.0 | 10.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.3 | 16.3 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 51-39 | 56.7 | 7.3 | 17.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 46-38 | 54.8 | 5.2 | 13.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 105-91 | 53.6 | 3.6 | 6.1 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 30-19 | 61.2 | 12.3 | 32.5 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 45-35 | 56.2 | 6.7 | 17.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 58-44 | 56.9 | 7.3 | 16.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 52-39 | 57.1 | 7.8 | 17.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 59-46 | 56.2 | 6.8 | 14.9 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 10.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 34-14 | 70.8 | 20.9 | 35.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 29-11 | 72.5 | 22.6 | 38.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 15.9 | 25.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 91-71 | 56.2 | 6.2 | 6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 104-99 | 51.2 | 0.8 | -3.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 21-13 | 61.8 | 11.9 | 17.9 |  |
| money_delta+money_level | close | pin limit <$1k | 13-20 | 39.4 | -11.2 | -24.6 |  |
| money_level+pin_rlm | close | pin limit <$1k | 11-13 | 45.8 | -4.9 | -12.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 17-19 | 47.2 | -3.3 | -9.8 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.3 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.3 | 8.8 | 0.33 |
| rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.3 | -30.8 | 1.28 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.8 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-30 | 44.4 | -6.7 | -13.8 | 0.13 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.2 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -20.1 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.0 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 6.3 | 1.6 | 1.51 |
| money_delta | early | first seen late | 4-2 | 66.7 | 24.3 | 101.0 | 0.23 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -0.9 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -27.4 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.9 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 943-847 | 52.7 | 2.8 | -0.6 | 0.04 |
| follow_move | early | first seen late | 56-44 | 56.0 | 6.1 | -2.9 | 0.55 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.6 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.1 | 49.5 | 0.28 |
| rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.8 | -47.1 | 1.77 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.9 | 29.9 | 0.29 |
| money_level | early | <1k bets | 185-118 | 61.1 | 2.2 | -3.5 | -0.09 |
| money_level | early | first seen late | 40-21 | 65.6 | 10.3 | 11.3 | -0.35 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -6.3 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.1 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 149-125 | 54.4 | 4.6 | 6.9 | 0.1 |
| sharp_gap | early | first seen late | 23-39 | 37.1 | -7.1 | -25.6 | 0.42 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -17.0 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.7 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 108-92 | 54.0 | 5.0 | 12.5 | 0.35 |
| money_moving | early | first seen late | 22-13 | 62.9 | 14.2 | 22.5 | 0.1 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-44 | 45.7 | -4.4 | -13.6 | 0.18 |
| pin_value | early | first seen late | 7-9 | 43.8 | -5.8 | -18.1 | -0.06 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.2 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-27 | 53.4 | 3.4 | 1.4 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.0 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 463-443 | 51.1 | -1.6 | -8.4 | 0.53 |
| consensus_gap | early | first seen late | 34-33 | 50.7 | -3.0 | -18.3 | -0.1 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.1 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 5.9 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.1 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.4 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 13.0 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.4 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.5 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 40.9 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.3 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.5 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.2 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.9 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 30.0 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.6 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.6 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 47.9 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.0 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.0 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.6 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.6 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.4 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.4 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.4 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 82-35 | 70.1 | 10.6 | 8.6 | 0.24 |
| follow_move+sharp_gap | early | <1k bets | 73-54 | 57.5 | 8.9 | 22.5 | 0.34 |
| money_level+sharp_gap | early | <1k bets | 106-64 | 62.4 | 5.7 | 0.3 | 0.0 |
| follow_move+money_moving | early | <1k bets | 49-40 | 55.1 | 7.3 | 31.6 | 0.63 |
| money_level+money_moving | early | <1k bets | 63-38 | 62.4 | 7.0 | 6.6 | 0.38 |
| consensus_gap+money_level | early | <1k bets | 48-33 | 59.3 | -5.2 | -15.1 | -0.11 |
| follow_move+rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.3 | 8.8 | 0.33 |
| follow_move+rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.1 | 49.5 | 0.28 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-21 | 46.2 | 11.9 | 66.6 | -0.09 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-28 | 45.1 | 8.4 | 46.5 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 26-31 | 45.6 | 9.1 | 49.5 | 0.28 |
| consensus_gap+follow_move | early | <1k bets | 79-52 | 60.3 | 4.8 | 9.7 | 1.0 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.7 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 16-13 | 55.2 | 20.7 | 111.6 | 1.3 |
| money_moving+sharp_gap | early | <1k bets | 68-54 | 55.7 | 8.9 | 28.3 | 0.46 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.1 | 23.0 | 1.25 |
| consensus_gap+sharp_gap | early | <1k bets | 32-26 | 55.2 | -2.6 | -4.1 | -0.02 |
| money_level+rlm_ratio | early | <1k bets | 6-10 | 37.5 | -2.8 | 2.3 | 1.3 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.7 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -13.6 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 6.3 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 9.1 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 4.2 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.4 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-14 | 53.3 | 4.6 | 0.2 | 0.22 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.4 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.6 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.5 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.7 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.4 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.5 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.5 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.3 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.5 | 42.6 | 1.67 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 36.3 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -27.4 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -27.4 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.9 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.3 | -30.8 | 1.28 |
| money_level+money_moving | early | first seen late | 13-7 | 65.0 | 13.0 | 24.7 | 0.01 |
| money_level+sharp_gap | early | first seen late | 16-15 | 51.6 | 2.2 | 3.5 | 0.06 |
| money_moving+sharp_gap | early | first seen late | 11-9 | 55.0 | 12.1 | 25.6 | 0.35 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.2 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 4-3 | 57.1 | 7.7 | 6.6 | -0.29 |
| follow_move+sharp_gap | early | first seen late | 14-17 | 45.2 | 0.1 | -19.6 | 1.06 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.1 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.4 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.9 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 1-2 | 33.3 | -16.6 | -36.4 | -1.0 |
| pin_value+sharp_gap | early | first seen late | 3-2 | 60.0 | 10.7 | 11.0 | 0.2 |
| rlm_quiet+sharp_gap | early | first seen late | 4-11 | 26.7 | -12.7 | -49.3 | 1.95 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.4 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 3-4 | 42.9 | -6.6 | -38.5 | -0.37 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.4 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 4-5 | 44.4 | 2.7 | -17.1 | 0.5 |
| follow_move+money_level | early | first seen late | 18-7 | 72.0 | 15.5 | 12.9 | 0.55 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 19.1 | 102.2 | 0.08 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 4-1 | 80.0 | 39.5 | 141.2 | 0.28 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -0.9 | -33.3 | -1.9 |
| consensus_gap+follow_move | early | first seen late | 9-6 | 60.0 | 2.8 | -2.9 | 1.33 |
| consensus_gap+money_level | early | first seen late | 12-3 | 80.0 | 18.2 | 18.5 | -0.83 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.7 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 4-5 | 44.4 | -4.4 | -18.0 | 0.56 |
| follow_move+money_moving | early | first seen late | 9-3 | 75.0 | 23.5 | 20.0 | 0.85 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 18.0 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 3-1 | 75.0 | 25.9 | 38.8 | 0.25 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.1 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.1 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | 1.33 |
| follow_move+rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.8 | -47.1 | 1.77 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.6 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 5-13 | 27.8 | -10.8 | -47.1 | 1.77 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 97.6 | 0.5 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.3 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 2-3 | 40.0 | 4.0 | -22.5 | 2.1 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 2-1 | 66.7 | 9.2 | 26.5 | 1.97 |
| rlm_quiet+rlm_ratio | early | first seen late | 3-10 | 23.1 | -14.7 | -56.5 | 2.17 |
| money_moving+rlm_quiet | early | first seen late | 1-1 | 50.0 | 11.4 | -6.2 | 3.9 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 50.2 | 95.2 | 1.0 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.8 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.8 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -18.2 | -31.2 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 8-9 | 47.1 | -13.7 | -26.6 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.9 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -21.9 | -38.8 | 0.51 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.9 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.2 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -9.0 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -28.3 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.6 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.5 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 18.3 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 16.4 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.3 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.7 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.5 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.4 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.2 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -72.6 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.7 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-3 | 70.0 | 18.1 | 22.3 | 0.01 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.5 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-9 | 57.1 | 8.3 | 8.0 | 0.31 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.7 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.4 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.6 | 16.9 | 0.31 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.5 | 26.1 | 0.11 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.1 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 34.7 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.6 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.7 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.7 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.6 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.6 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.8 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.4 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.0 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.1 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.4 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.4 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.4 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.4 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.4 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.4 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.8 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.4 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
