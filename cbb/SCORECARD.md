# CBB scorecard

Generated 2026-12-30 05:02 UTC. 2073 graded games (11 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1374 on or after it (forward).**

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
sample ran **48.1% favourites** (n=2070) and **49.9% overs** (n=2073) and **72.9% moneyline favourites** (n=1834).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1374 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-77 | 40.3 | 37.3 | 3.0 | +9.83 | 7.6 | 0.33 | 39.5 | no edge shown yet |
| pin_move | both | 24-37 | 39.3 | 51.4 | -12.1 | -14.43 | -23.7 | 0.31 | 44.3 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.2 | 3.0 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1110-1006 | 52.5 | 49.7 | 2.7 | -26.47 | -1.3 | 0.04 | 38.0 | no edge shown yet |
| rlm_ratio | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | no edge shown yet |
| money_level | both | 198-122 | 61.9 | 58.6 | 3.2 | -4.22 | -1.3 | -0.07 | 38.1 | no edge shown yet |
| sharp_gap | both | 156-134 | 53.8 | 49.6 | 4.2 | +16.38 | 5.6 | 0.1 | 40.0 | no edge shown yet |
| money_moving | both | 114-98 | 53.8 | 49.3 | 4.5 | +23.36 | 11.0 | 0.34 | 43.9 | no edge shown yet |
| pin_value | both | 40-47 | 46.0 | 50.1 | -4.1 | -11.35 | -13.1 | 0.14 | 37.9 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 534-507 | 51.3 | 52.8 | -1.5 | -78.2 | -7.5 | 0.51 | 47.7 | DROP: below break-even |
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
| consensus_gap+follow_move | both | 86-53 | 61.9 | 55.8 | 6.1 | +15.21 | 10.9 | 0.93 | 54.0 | no edge shown yet |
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
| follow_move+pin_value | both | 11-8 | 57.9 | 50.1 | 7.8 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.6 | 3.4 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.8 | 6.0 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.1 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.6 | 1.7 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.6 | 7.4 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.5 | -30.3 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 34.9 | 65.1 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.7 | -35.7 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.1 | 8.8 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 53.0 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.4 | -36.4 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.8 | -19.8 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.4 | -27.4 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.6 | -72.6 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-56 | 31.7 | 30.1 | 1.6 | +6.79 | 8.3 | 0.29 | 35.4 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-20 | 54.5 | 49.9 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 55.7 | -18.2 | -3.88 | -24.3 | 0.58 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.4 | -5.2 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.9 | 0.1 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 404-342 | 54.2 | 49.0 | 5.2 | -14.35 | -1.9 | -0.05 | 40.3 | no edge shown yet |
| follow_move | spread | 307-297 | 50.8 | 50.3 | 0.5 | -9.93 | -1.6 | -0.04 | 29.0 | no edge shown yet |
| follow_move | total | 399-367 | 52.1 | 50.0 | 2.1 | -2.19 | -0.3 | 0.18 | 42.8 | no edge shown yet |
| rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 13-6 | 68.4 | 49.9 | 18.6 | +5.95 | 31.3 | 0.58 | 57.9 | keep collecting (19/30) |
| money_level | moneyline | 118-52 | 69.4 | 66.2 | 3.2 | -6.78 | -4.0 | -0.09 | 39.4 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.1 | -9.1 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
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
| book_lag | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 244-241 | 50.3 | 56.3 | -6.0 | -68.61 | -14.1 | 0.58 | 50.3 | DROP: below break-even |
| consensus_gap | spread | 127-106 | 54.5 | 49.4 | 5.1 | +3.68 | 1.6 | 0.29 | 40.3 | no edge shown yet |
| consensus_gap | total | 163-160 | 50.5 | 50.0 | 0.4 | -13.27 | -4.1 | 0.56 | 49.2 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.5 | 1.2 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-56 | 31.7 | 30.1 | 1.6 | +6.79 | 8.3 | 0.29 | 35.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 43-29 | 59.7 | 46.9 | 12.9 | +26.26 | 36.5 | 0.07 | 36.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 28.9 | 7.8 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 28.7 | 7.6 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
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
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.3 | -32.7 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 49.0 | -24.0 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.3 | -27.1 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.9 | 1.1 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 5-8 | 38.5 | 49.5 | -11.1 | -3.64 | -28.0 | 0.38 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.0 | -1.0 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 48.0 | -48.0 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 48.0 | -48.0 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.0 | -2.0 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 33-18 | 64.7 | 50.1 | 14.6 | +12.03 | 23.6 | 0.33 | 52.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 34-23 | 59.6 | 50.0 | 9.7 | +8.19 | 14.4 | 0.56 | 50.9 | no edge shown yet |
| money_level+sharp_gap | total | 42-29 | 59.2 | 50.1 | 9.1 | +9.09 | 12.8 | 0.11 | 40.8 | no edge shown yet |
| follow_move+money_moving | total | 22-16 | 57.9 | 50.0 | 7.9 | +4.13 | 10.9 | 0.61 | 52.6 | no edge shown yet |
| money_level+money_moving | total | 30-20 | 60.0 | 50.1 | 9.9 | +7.19 | 14.4 | 0.02 | 44.0 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-20 | 54.5 | 49.9 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-6 | 68.4 | 49.9 | 18.6 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.9 | 16.8 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.9 | 10.1 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 13-6 | 68.4 | 49.9 | 18.6 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.9 | 8.5 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 49.9 | 21.6 | +2.54 | 36.4 | 0.86 | 57.1 | keep collecting (7/30) |
| money_moving+sharp_gap | total | 33-20 | 62.3 | 50.0 | 12.3 | +10.0 | 18.9 | 0.3 | 43.4 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 30-20 | 60.0 | 50.0 | 10.0 | +7.04 | 14.1 | 1.06 | 62.0 | no edge shown yet |
| consensus_gap+money_level | total | 7-11 | 38.9 | 50.1 | -11.2 | -4.75 | -26.4 | 0.0 | 22.2 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 6-11 | 35.3 | 50.0 | -14.7 | -5.62 | -33.1 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.9 | -16.5 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.9 | 0.1 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.9 | 0.1 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.9 | -16.5 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.9 | 10.1 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.9 | 10.1 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.0 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.1 | 24.9 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-6 | 62.5 | 50.1 | 12.4 | +3.02 | 18.9 | 0.06 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.1 | -16.8 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-3 | 70.0 | 50.1 | 19.9 | +3.25 | 32.5 | 0.5 | 40.0 | keep collecting (10/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.54 | -11.9 | 1.0 | 61.5 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.9 | 35.8 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.1 | -0.1 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 528-759 | 41.0 | 40.9 | 0.1 | -87.07 | -6.8 |  |  | no edge shown yet |
| pin_move | both | 1060-1030 | 50.7 | 49.4 | 1.3 | +1.03 | 0.0 |  |  | no edge shown yet |
| money_delta | both | 587-719 | 44.9 | 43.5 | 1.5 | -44.29 | -3.4 |  |  | no edge shown yet |
| pin_rlm | both | 268-350 | 43.4 | 40.5 | 2.8 | -1.67 | -0.3 |  |  | no edge shown yet |
| follow_move | both | 1655-1615 | 50.6 | 49.7 | 0.9 | -140.73 | -4.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 372-504 | 42.5 | 41.5 | 1.0 | -43.85 | -5.0 |  |  | no edge shown yet |
| money_level | both | 2170-1652 | 56.8 | 55.9 | 0.9 | -181.72 | -4.8 |  |  | DROP: below break-even |
| sharp_gap | both | 1733-1912 | 47.5 | 48.2 | -0.6 | -287.78 | -7.9 |  |  | DROP: below break-even |
| money_moving | both | 1739-1909 | 47.7 | 48.3 | -0.7 | -287.46 | -7.9 |  |  | DROP: below break-even |
| pin_value | both | 732-670 | 52.2 | 49.2 | 3.0 | +21.51 | 1.5 |  |  | no edge shown yet |
| book_lag | both | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | both | 615-520 | 54.2 | 53.9 | 0.3 | -73.86 | -6.5 |  |  | no edge shown yet |
| follow_move+pin_move | both | 778-749 | 50.9 | 49.3 | 1.7 | +15.11 | 1.0 |  |  | no edge shown yet |
| money_delta+money_moving | both | 438-592 | 42.5 | 42.3 | 0.2 | -56.65 | -5.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 435-586 | 42.6 | 42.2 | 0.4 | -53.21 | -5.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1680-1860 | 47.5 | 48.1 | -0.7 | -273.91 | -7.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 431-251 | 63.2 | 61.7 | 1.5 | -16.36 | -2.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 528-759 | 41.0 | 40.9 | 0.1 | -87.07 | -6.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 272-311 | 46.7 | 42.2 | 4.5 | +39.1 | 6.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 203-149 | 57.7 | 55.3 | 2.4 | -7.74 | -2.2 |  |  | no edge shown yet |
| follow_move+money_level | both | 895-652 | 57.9 | 56.4 | 1.4 | -54.69 | -3.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1111-973 | 53.3 | 53.5 | -0.1 | -139.54 | -6.7 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1106-972 | 53.2 | 53.3 | -0.1 | -141.01 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 259-247 | 51.2 | 52.1 | -1.0 | -32.21 | -6.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 155-118 | 56.8 | 53.9 | 2.9 | +12.48 | 4.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 188-168 | 52.8 | 48.5 | 4.3 | +20.51 | 5.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 256-248 | 50.8 | 51.6 | -0.8 | -32.75 | -6.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 835-902 | 48.1 | 48.0 | 0.1 | -97.98 | -5.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 270-208 | 56.5 | 49.8 | 6.6 | +43.03 | 9.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 838-913 | 47.9 | 47.9 | -0.0 | -105.5 | -6.0 |  |  | DROP: below break-even |
| money_level+pin_move | both | 534-463 | 53.6 | 53.7 | -0.1 | -32.91 | -3.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 372-337 | 52.5 | 50.3 | 2.2 | -12.03 | -1.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 556-587 | 48.6 | 47.7 | 0.9 | -4.32 | -0.4 |  |  | no edge shown yet |
| money_moving+pin_value | both | 336-320 | 51.2 | 48.6 | 2.7 | +6.78 | 1.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 345-301 | 53.4 | 49.9 | 3.5 | +7.02 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 550-596 | 48.0 | 47.6 | 0.4 | -15.52 | -1.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 338-328 | 50.8 | 48.6 | 2.1 | +0.48 | 0.1 |  |  | no edge shown yet |
| follow_move+money_delta | both | 288-367 | 44.0 | 43.3 | 0.7 | -40.89 | -6.2 |  |  | no edge shown yet |
| money_delta+pin_move | both | 200-219 | 47.7 | 44.5 | 3.2 | +7.61 | 1.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 170-243 | 41.2 | 40.0 | 1.1 | -26.06 | -6.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 372-504 | 42.5 | 41.5 | 1.0 | -43.85 | -5.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 289-412 | 41.2 | 40.4 | 0.8 | -30.49 | -4.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 365-489 | 42.7 | 41.6 | 1.2 | -36.46 | -4.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 236-361 | 39.5 | 39.2 | 0.4 | -28.59 | -4.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 289-421 | 40.7 | 40.3 | 0.4 | -38.84 | -5.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 372-504 | 42.5 | 41.5 | 1.0 | -43.85 | -5.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 139-158 | 46.8 | 47.3 | -0.5 | -25.47 | -8.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 34-60 | 36.2 | 38.8 | -2.6 | -26.83 | -28.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 33-33 | 50.0 | 39.4 | 10.6 | -0.11 | -0.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 187-270 | 40.9 | 41.2 | -0.3 | -38.09 | -8.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 25-33 | 43.1 | 40.3 | 2.8 | -7.26 | -12.5 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 69-60 | 53.5 | 46.8 | 6.7 | +4.13 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 264-338 | 43.9 | 40.6 | 3.3 | +6.21 | 1.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 268-350 | 43.4 | 40.5 | 2.8 | -1.67 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 105-111 | 48.6 | 46.6 | 2.0 | -12.85 | -5.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 63-58 | 52.1 | 40.4 | 11.7 | +25.75 | 21.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 223-257 | 46.5 | 41.2 | 5.2 | +36.58 | 7.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 134-193 | 41.0 | 40.2 | 0.8 | -22.52 | -6.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 257-276 | 48.2 | 42.5 | 5.7 | +52.2 | 9.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 225-237 | 48.7 | 43.0 | 5.7 | +48.3 | 10.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 144-189 | 43.2 | 38.7 | 4.6 | +30.68 | 9.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 223-257 | 46.5 | 41.2 | 5.2 | +36.58 | 7.6 |  |  | no edge shown yet |
| money_delta+pin_value | both | 123-101 | 54.9 | 47.1 | 7.8 | +31.1 | 13.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 77-72 | 51.7 | 48.4 | 3.3 | +8.48 | 5.7 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 64-49 | 56.6 | 48.1 | 8.5 | +9.53 | 8.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 70-63 | 52.6 | 46.2 | 6.5 | +1.74 | 1.3 |  |  | no edge shown yet |
| book_lag+money_delta | both | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | both | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | both | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 152-389 | 28.1 | 28.0 | 0.1 | -65.05 | -12.0 |  |  | no edge shown yet |
| rlm_quiet | spread | 122-123 | 49.8 | 51.0 | -1.2 | -9.61 | -3.9 |  |  | no edge shown yet |
| rlm_quiet | total | 254-247 | 50.7 | 49.9 | 0.8 | -12.41 | -2.5 |  |  | no edge shown yet |
| pin_move | moneyline | 246-268 | 47.9 | 47.1 | 0.8 | +22.22 | 4.3 |  |  | no edge shown yet |
| pin_move | spread | 394-380 | 50.9 | 50.3 | 0.6 | -21.06 | -2.7 |  |  | no edge shown yet |
| pin_move | total | 420-382 | 52.4 | 50.0 | 2.4 | -0.13 | -0.0 |  |  | no edge shown yet |
| money_delta | moneyline | 127-292 | 30.3 | 29.2 | 1.1 | -37.02 | -8.8 |  |  | no edge shown yet |
| money_delta | spread | 198-199 | 49.9 | 50.6 | -0.8 | -19.51 | -4.9 |  |  | no edge shown yet |
| money_delta | total | 262-228 | 53.5 | 49.9 | 3.6 | +12.24 | 2.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 74-203 | 26.7 | 28.8 | -2.1 | -32.19 | -11.6 |  |  | DROP: below break-even |
| pin_rlm | spread | 58-41 | 58.6 | 50.4 | 8.2 | +11.41 | 11.5 |  |  | no edge shown yet |
| pin_rlm | total | 136-106 | 56.2 | 49.9 | 6.3 | +19.11 | 7.9 |  |  | no edge shown yet |
| follow_move | moneyline | 566-576 | 49.6 | 48.9 | 0.6 | -97.55 | -8.5 |  |  | DROP: below break-even |
| follow_move | spread | 486-471 | 50.8 | 50.3 | 0.5 | -24.72 | -2.6 |  |  | no edge shown yet |
| follow_move | total | 603-568 | 51.5 | 50.0 | 1.5 | -18.47 | -1.6 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 97-253 | 27.7 | 28.5 | -0.8 | -44.75 | -12.8 |  |  | DROP: below break-even |
| rlm_ratio | spread | 68-66 | 50.7 | 50.5 | 0.2 | -4.19 | -3.1 |  |  | no edge shown yet |
| rlm_ratio | total | 207-185 | 52.8 | 49.9 | 2.9 | +5.09 | 1.3 |  |  | no edge shown yet |
| money_level | moneyline | 867-365 | 70.4 | 68.7 | 1.7 | -66.83 | -5.4 |  |  | DROP: below break-even |
| money_level | spread | 634-596 | 51.5 | 49.6 | 2.0 | -24.77 | -2.0 |  |  | no edge shown yet |
| money_level | total | 669-691 | 49.2 | 50.1 | -0.9 | -90.11 | -6.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 494-647 | 43.3 | 44.3 | -1.1 | -146.58 | -12.8 |  |  | DROP: below break-even |
| sharp_gap | spread | 597-611 | 49.4 | 49.8 | -0.4 | -72.1 | -6.0 |  |  | DROP: below break-even |
| sharp_gap | total | 642-654 | 49.5 | 50.0 | -0.4 | -69.11 | -5.3 |  |  | DROP: below break-even |
| money_moving | moneyline | 499-637 | 43.9 | 44.9 | -0.9 | -140.14 | -12.3 |  |  | DROP: below break-even |
| money_moving | spread | 601-607 | 49.8 | 49.8 | -0.1 | -64.41 | -5.3 |  |  | DROP: below break-even |
| money_moving | total | 639-665 | 49.0 | 50.0 | -1.0 | -82.91 | -6.4 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-67 | 28.7 | 37.5 | -8.8 | +1.28 | 1.4 |  |  | no edge shown yet |
| pin_value | spread | 324-285 | 53.2 | 50.0 | 3.2 | -3.49 | -0.6 |  |  | no edge shown yet |
| pin_value | total | 381-318 | 54.5 | 50.0 | 4.5 | +23.71 | 3.4 |  |  | no edge shown yet |
| book_lag | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 333-278 | 54.5 | 57.3 | -2.8 | -79.83 | -13.1 |  |  | no edge shown yet |
| consensus_gap | spread | 114-105 | 52.1 | 49.7 | 2.4 | -6.8 | -3.1 |  |  | no edge shown yet |
| consensus_gap | total | 168-137 | 55.1 | 50.1 | 5.0 | +12.77 | 4.2 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 282-110 | 71.9 | 70.4 | 1.5 | -5.56 | -1.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 197-213 | 48.0 | 46.8 | 1.2 | +20.66 | 5.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 152-389 | 28.1 | 28.0 | 0.1 | -65.05 | -12.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 80-132 | 37.7 | 28.0 | 9.7 | +40.7 | 19.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 106-84 | 55.8 | 59.8 | -4.0 | -28.48 | -15.0 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 371-159 | 70.0 | 68.8 | 1.2 | -36.11 | -6.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 466-617 | 43.0 | 44.2 | -1.1 | -132.0 | -12.2 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 240-323 | 42.6 | 43.7 | -1.1 | -61.32 | -10.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 239-326 | 42.3 | 43.3 | -1.0 | -64.55 | -11.4 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 341-192 | 64.0 | 64.1 | -0.2 | -52.35 | -9.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 335-192 | 63.6 | 63.8 | -0.2 | -55.86 | -10.6 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 97-253 | 27.7 | 28.5 | -0.8 | -44.75 | -12.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 82-221 | 27.1 | 27.7 | -0.6 | -30.04 | -9.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 95-243 | 28.1 | 28.6 | -0.5 | -37.77 | -11.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 76-210 | 26.6 | 27.4 | -0.8 | -25.08 | -8.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 84-223 | 27.4 | 27.5 | -0.2 | -29.56 | -9.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 97-253 | 27.7 | 28.5 | -0.8 | -44.75 | -12.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 125-131 | 48.8 | 54.4 | -5.6 | -34.53 | -13.5 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-43 | 12.2 | 28.3 | -16.1 | -34.97 | -71.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 8-25 | 24.2 | 28.7 | -4.5 | -14.41 | -43.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 121-132 | 47.8 | 53.3 | -5.5 | -35.94 | -14.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 8-21 | 27.6 | 30.5 | -2.9 | -10.42 | -35.9 |  |  | keep collecting (29/30) |
| money_level+pin_rlm | moneyline | 12-20 | 37.5 | 37.3 | 0.2 | -7.75 | -24.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 73-194 | 27.3 | 28.7 | -1.4 | -24.5 | -9.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 74-203 | 26.7 | 28.8 | -2.1 | -32.19 | -11.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-28 | 34.9 | 37.9 | -3.0 | +8.79 | 20.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 16-33 | 32.7 | 34.8 | -2.1 | -15.66 | -32.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 65-39 | 62.5 | 60.0 | 2.5 | +12.2 | 11.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 126-83 | 60.3 | 67.4 | -7.1 | -20.6 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 18-40 | 31.0 | 29.7 | 1.3 | +3.55 | 6.1 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 66-165 | 28.6 | 30.5 | -1.9 | -42.34 | -18.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 65-136 | 32.3 | 29.0 | 3.4 | +12.78 | 6.4 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 110-270 | 28.9 | 28.9 | 0.0 | -33.55 | -8.8 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 37-84 | 30.6 | 30.4 | 0.2 | -5.9 | -4.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 37-120 | 23.6 | 29.4 | -5.8 | -38.2 | -24.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 53-137 | 27.9 | 28.1 | -0.2 | -27.93 | -14.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 50-146 | 25.5 | 29.5 | -3.9 | -39.46 | -20.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 111-267 | 29.4 | 28.8 | 0.6 | -29.51 | -7.8 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 105-163 | 39.2 | 40.2 | -1.0 | +10.46 | 3.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 63-129 | 32.8 | 29.3 | 3.6 | +21.68 | 11.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 55-103 | 34.8 | 29.4 | 5.4 | +26.72 | 16.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 102-170 | 37.5 | 39.7 | -2.2 | +3.9 | 1.4 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 52-115 | 31.1 | 27.4 | 3.8 | +19.99 | 12.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 65-136 | 32.3 | 29.0 | 3.4 | +12.78 | 6.4 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-15 | 25.0 | 43.2 | -18.2 | -0.06 | -0.3 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | moneyline | 3-9 | 25.0 | 27.4 | -2.4 | +4.6 | 38.3 |  |  | keep collecting (12/30) |
| money_delta+money_level | moneyline | 22-35 | 38.6 | 35.3 | 3.3 | -8.33 | -14.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.3 | -26.0 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-19 | 29.6 | 44.1 | -14.5 | -10.13 | -37.5 |  |  | keep collecting (27/30) |
| money_delta+pin_value | moneyline | 7-24 | 22.6 | 27.4 | -4.8 | +4.38 | 14.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 14-40 | 25.9 | 33.2 | -7.3 | +1.99 | 3.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-42 | 25.0 | 34.6 | -9.6 | -0.01 | -0.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-20 | 13.0 | 27.4 | -14.3 | -15.36 | -66.8 |  |  | keep collecting (23/30) |
| pin_value+rlm_ratio | moneyline | 2-8 | 20.0 | 27.4 | -7.4 | -5.0 | -50.0 |  |  | keep collecting (10/30) |
| follow_move+pin_move | spread | 264-242 | 52.2 | 50.3 | 1.8 | -0.28 | -0.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 593-603 | 49.6 | 49.8 | -0.2 | -67.7 | -5.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 122-123 | 49.8 | 51.0 | -1.2 | -9.61 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 461-448 | 50.7 | 49.6 | 1.1 | -32.24 | -3.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 464-455 | 50.5 | 49.6 | 0.9 | -36.55 | -4.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 65-68 | 48.9 | 51.0 | -2.1 | -7.77 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 81-67 | 54.7 | 49.8 | 4.9 | +2.9 | 2.0 |  |  | no edge shown yet |
| follow_move+money_level | spread | 220-201 | 52.3 | 49.9 | 2.4 | -0.51 | -0.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 235-221 | 51.5 | 50.1 | 1.4 | -6.79 | -1.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 232-224 | 50.9 | 50.1 | 0.8 | -12.57 | -2.8 |  |  | no edge shown yet |
| money_level+pin_move | spread | 193-173 | 52.7 | 49.9 | 2.8 | +1.44 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 207-189 | 52.3 | 50.1 | 2.2 | -1.9 | -0.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 205-189 | 52.0 | 50.1 | 1.9 | -3.72 | -0.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 63-66 | 48.8 | 50.3 | -1.5 | -9.23 | -7.2 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 127-136 | 48.3 | 50.5 | -2.2 | -21.45 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 123-134 | 47.9 | 50.5 | -2.6 | -23.05 | -9.0 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 51-48 | 51.5 | 49.2 | 2.3 | -4.07 | -4.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 52-52 | 50.0 | 49.5 | 0.5 | -7.09 | -6.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 53-53 | 50.0 | 49.5 | 0.5 | -7.26 | -6.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 150-130 | 53.6 | 49.6 | 4.0 | -0.3 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 149-137 | 52.1 | 49.8 | 2.3 | -7.88 | -2.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 150-138 | 52.1 | 49.8 | 2.3 | -8.04 | -2.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 82-76 | 51.9 | 50.9 | 1.0 | -0.87 | -0.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 68-66 | 50.7 | 50.5 | 0.2 | -4.19 | -3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 29-31 | 48.3 | 50.8 | -2.5 | -4.81 | -8.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 68-66 | 50.7 | 50.5 | 0.2 | -4.19 | -3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 68-66 | 50.7 | 50.5 | 0.2 | -4.19 | -3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 98-67 | 59.4 | 50.3 | 9.1 | +19.01 | 11.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 147-126 | 53.8 | 50.3 | 3.6 | +2.59 | 0.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 38-36 | 51.4 | 50.1 | 1.2 | -2.98 | -4.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 29-20 | 59.2 | 50.0 | 9.2 | +5.2 | 10.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 7-7 | 50.0 | 51.1 | -1.1 | -0.91 | -6.5 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.1 | -5.9 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 36-32 | 52.9 | 51.0 | 1.9 | +1.2 | 1.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 41-39 | 51.2 | 51.0 | 0.3 | -1.47 | -1.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 20-18 | 52.6 | 51.0 | 1.6 | +0.31 | 0.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 37-40 | 48.1 | 50.9 | -2.9 | -6.15 | -8.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-10 | 54.5 | 50.5 | 4.0 | +0.47 | 2.1 |  |  | keep collecting (22/30) |
| money_delta+pin_move | spread | 63-57 | 52.5 | 50.8 | 1.7 | -0.09 | -0.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 51-37 | 58.0 | 50.6 | 7.3 | +7.82 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 58-41 | 58.6 | 50.4 | 8.2 | +11.41 | 11.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 58-41 | 58.6 | 50.4 | 8.2 | +11.41 | 11.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 21-13 | 61.8 | 50.6 | 11.2 | +5.4 | 15.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 58-41 | 58.6 | 50.4 | 8.2 | +11.41 | 11.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.8 | 20.6 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 39-36 | 52.0 | 50.2 | 1.8 | -0.53 | -0.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 52-38 | 57.8 | 50.5 | 7.3 | +9.05 | 10.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 16-10 | 61.5 | 50.8 | 10.8 | +3.98 | 15.3 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | spread | 44-31 | 58.7 | 50.5 | 8.2 | +8.87 | 11.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 26-20 | 56.5 | 50.9 | 5.7 | +3.44 | 7.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 16-11 | 59.3 | 51.1 | 8.2 | +3.61 | 13.4 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_ratio | spread | 44-31 | 58.7 | 50.5 | 8.2 | +8.87 | 11.8 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 31-19 | 62.0 | 50.0 | 12.0 | +9.05 | 18.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| book_lag+money_delta | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 201-186 | 51.9 | 49.9 | 2.0 | -1.65 | -0.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 201-185 | 52.1 | 49.9 | 2.2 | -0.65 | -0.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 621-640 | 49.2 | 50.0 | -0.7 | -74.21 | -5.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 254-247 | 50.7 | 49.9 | 0.8 | -12.41 | -2.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 68-45 | 60.2 | 50.1 | 10.1 | +15.54 | 13.8 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | total | 98-93 | 51.3 | 50.1 | 1.2 | -6.74 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 82-64 | 56.2 | 50.0 | 6.1 | +9.41 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 52-43 | 54.7 | 50.0 | 4.7 | +3.26 | 3.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 92-73 | 55.8 | 50.0 | 5.7 | +8.82 | 5.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 82-63 | 56.6 | 50.0 | 6.5 | +10.45 | 7.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 304-292 | 51.0 | 50.1 | 0.9 | -18.06 | -3.0 |  |  | no edge shown yet |
| follow_move+money_moving | total | 360-358 | 50.1 | 50.0 | 0.2 | -29.87 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 317-294 | 51.9 | 50.0 | 1.9 | -5.28 | -0.9 |  |  | no edge shown yet |
| follow_move+pin_value | total | 167-126 | 57.0 | 50.0 | 7.0 | +24.09 | 8.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 367-363 | 50.3 | 50.0 | 0.3 | -28.38 | -3.9 |  |  | no edge shown yet |
| money_level+money_moving | total | 309-333 | 48.1 | 50.1 | -2.0 | -54.94 | -8.6 |  |  | DROP: below break-even |
| money_level+pin_move | total | 215-207 | 50.9 | 50.1 | 0.9 | -13.75 | -3.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 214-193 | 52.6 | 50.1 | 2.5 | -2.67 | -0.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 307-325 | 48.6 | 50.1 | -1.5 | -48.6 | -7.7 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 244-235 | 50.9 | 50.0 | 1.0 | -12.88 | -2.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 173-143 | 54.7 | 50.0 | 4.7 | +12.67 | 4.0 |  |  | no edge shown yet |
| pin_move+pin_value | total | 190-156 | 54.9 | 50.0 | 4.9 | +14.56 | 4.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 243-237 | 50.6 | 50.0 | 0.6 | -15.71 | -3.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 174-148 | 54.0 | 50.0 | 4.0 | +8.54 | 2.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 140-126 | 52.6 | 49.9 | 2.7 | +2.32 | 0.9 |  |  | no edge shown yet |
| money_delta+pin_move | total | 100-78 | 56.2 | 49.9 | 6.3 | +13.59 | 7.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 81-74 | 52.3 | 49.9 | 2.4 | +0.68 | 0.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 127-111 | 53.4 | 49.9 | 3.5 | +6.18 | 2.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 207-185 | 52.8 | 49.9 | 2.9 | +5.09 | 1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 108-93 | 53.7 | 49.9 | 3.8 | +6.18 | 3.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 166-152 | 52.2 | 49.9 | 2.3 | +1.02 | 0.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 202-180 | 52.9 | 49.9 | 3.0 | +5.5 | 1.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 140-133 | 51.3 | 49.9 | 1.4 | -3.81 | -1.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 168-158 | 51.5 | 49.9 | 1.7 | -3.12 | -1.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 207-185 | 52.8 | 49.9 | 2.9 | +5.09 | 1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 33-8 | 80.5 | 49.9 | 30.5 | +21.73 | 53.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.9 | 17.9 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 20-6 | 76.9 | 49.9 | 27.0 | +11.99 | 46.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | total | 65-40 | 61.9 | 49.9 | 12.0 | +18.9 | 18.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 55-40 | 57.9 | 49.9 | 8.0 | +10.11 | 10.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 46-31 | 59.7 | 49.9 | 9.8 | +10.55 | 13.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 114-90 | 55.9 | 49.9 | 6.0 | +14.93 | 7.3 |  |  | no edge shown yet |
| money_delta+money_level | total | 54-57 | 48.6 | 49.9 | -1.3 | -7.91 | -7.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 71-53 | 57.3 | 49.9 | 7.4 | +12.24 | 9.9 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 26-21 | 55.3 | 49.9 | 5.4 | +2.82 | 6.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 50-42 | 54.3 | 49.9 | 4.4 | +3.33 | 3.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 133-103 | 56.4 | 49.9 | 6.5 | +19.3 | 8.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 136-106 | 56.2 | 49.9 | 6.3 | +19.11 | 7.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 118-96 | 55.1 | 49.9 | 5.3 | +12.53 | 5.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 114-90 | 55.9 | 49.9 | 6.0 | +14.93 | 7.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 136-106 | 56.2 | 49.9 | 6.3 | +19.11 | 7.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 76-63 | 54.7 | 49.9 | 4.8 | +7.08 | 5.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-6 | 64.7 | 49.9 | 14.8 | +3.94 | 23.2 |  |  | keep collecting (17/30) |
| pin_rlm+pin_value | total | 46-30 | 60.5 | 49.9 | 10.6 | +11.71 | 15.4 |  |  | no edge shown yet |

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
| follow_move | both | 1470-1319 | 52.7 | 50.3 | 2.4 | -64.39 | -2.3 | 0.07 | 39.1 | no edge shown yet |
| rlm_ratio | both | 51-43 | 54.3 | 36.9 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 296-192 | 60.7 | 58.9 | 1.7 | -20.4 | -4.2 | -0.2 | 37.9 | no edge shown yet |
| sharp_gap | both | 243-209 | 53.8 | 49.0 | 4.8 | +15.64 | 3.5 | 0.13 | 41.8 | no edge shown yet |
| money_moving | both | 172-155 | 52.6 | 50.1 | 2.5 | +10.77 | 3.3 | 0.3 | 44.3 | no edge shown yet |
| pin_value | both | 61-65 | 48.4 | 49.8 | -1.4 | -10.65 | -8.5 | 0.08 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.2 | -31.2 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 708-728 | 49.3 | 51.4 | -2.1 | -126.0 | -8.8 | 0.47 | 47.1 | DROP: below break-even |
| consensus_gap+follow_move | both | 105-80 | 56.8 | 54.5 | 2.3 | +4.96 | 2.7 | 0.88 | 54.6 | no edge shown yet |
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
| book_lag+pin_value | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-15 | 46.4 | 38.7 | 7.7 | +3.16 | 11.3 | 1.39 | 75.0 | keep collecting (28/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.5 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.1 | 6.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.4 | -27.7 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.2 | 5.8 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.5 | 10.0 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 50.1 | 49.9 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.5 | 11.2 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 53.0 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.7 | -19.7 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-73 | 34.2 | 29.2 | 5.1 | +14.19 | 12.8 | 0.28 | 38.7 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-23 | 59.6 | 50.1 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | no edge shown yet |
| pin_move | moneyline | 7-12 | 36.8 | 51.2 | -14.4 | -4.96 | -26.1 | 0.49 | 57.9 | keep collecting (19/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 50.1 | 7.1 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 555-446 | 55.4 | 50.7 | 4.7 | -35.47 | -3.5 | 0.02 | 41.9 | no edge shown yet |
| follow_move | spread | 399-401 | 49.9 | 50.2 | -0.3 | -28.42 | -3.6 | -0.06 | 30.0 | no edge shown yet |
| follow_move | total | 516-472 | 52.2 | 50.0 | 2.2 | -0.5 | -0.1 | 0.23 | 43.7 | no edge shown yet |
| rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 24-9 | 72.7 | 50.1 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-77 | 70.3 | 66.9 | 3.4 | -8.77 | -3.4 | -0.26 | 39.8 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.3 | -5.8 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 104-102 | 50.5 | 49.9 | 0.5 | -7.83 | -3.8 | -0.19 | 35.0 | no edge shown yet |
| sharp_gap | moneyline | 124-113 | 52.3 | 48.2 | 4.2 | +3.28 | 1.4 | -0.05 | 41.8 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.1 | -8.2 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 110-83 | 57.0 | 50.0 | 7.0 | +17.26 | 8.9 | 0.26 | 40.4 | no edge shown yet |
| money_moving | moneyline | 87-76 | 53.4 | 50.1 | 3.2 | +12.28 | 7.5 | 0.24 | 45.4 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.3 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 77-69 | 52.7 | 50.0 | 2.7 | +1.17 | 0.8 | 0.3 | 41.8 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.4 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-26 | 56.7 | 50.0 | 6.7 | +4.57 | 7.6 | -0.1 | 38.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 315-368 | 46.1 | 53.2 | -7.1 | -114.02 | -16.7 | 0.46 | 48.0 | DROP: below break-even |
| consensus_gap | spread | 174-152 | 53.4 | 49.4 | 4.0 | -1.01 | -0.3 | 0.29 | 40.2 | no edge shown yet |
| consensus_gap | total | 219-208 | 51.3 | 50.0 | 1.3 | -10.96 | -2.6 | 0.65 | 50.8 | no edge shown yet |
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
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.2 | -6.9 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 97-44 | 68.8 | 62.2 | 6.6 | -3.43 | -2.4 | -0.22 | 39.7 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.5 | -13.5 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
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
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 49.0 | -4.5 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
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
| money_moving+pin_move | spread | 2-2 | 50.0 | 50.9 | -0.9 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | total | 9-12 | 42.9 | 49.9 | -7.1 | -4.01 | -19.1 | -0.19 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.67 | -11.1 | 0.73 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | total | 9-12 | 42.9 | 50.0 | -7.1 | -3.85 | -18.4 | 0.1 | 33.3 | keep collecting (21/30) |
| money_level+money_moving | total | 41-37 | 52.6 | 50.0 | 2.6 | +0.25 | 0.3 | 0.03 | 44.9 | no edge shown yet |
| money_level+sharp_gap | total | 62-49 | 55.9 | 50.0 | 5.9 | +7.23 | 6.5 | 0.01 | 39.6 | no edge shown yet |
| money_moving+sharp_gap | total | 50-35 | 58.8 | 50.0 | 8.8 | +10.5 | 12.4 | 0.4 | 44.7 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.1 | -21.5 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.0 | 9.8 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 33-25 | 56.9 | 50.0 | 6.9 | +5.23 | 9.0 | 0.84 | 58.6 | no edge shown yet |
| follow_move+sharp_gap | total | 55-30 | 64.7 | 50.0 | 14.7 | +20.33 | 23.9 | 0.69 | 52.9 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 50.1 | 3.8 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 50.1 | 9.9 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-23 | 59.6 | 50.1 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.1 | 11.0 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 50.1 | 21.4 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 40-24 | 62.5 | 50.0 | 12.5 | +12.14 | 19.0 | 1.17 | 62.5 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.7 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 24-9 | 72.7 | 50.1 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.0 | 19.3 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 50.1 | -0.1 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.1 | 49.9 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.2 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 24-9 | 72.7 | 50.1 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.27 | 23.3 | 0.93 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 50.1 | 49.9 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 50.1 | 28.9 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 49.9 | -21.4 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.2 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 49.9 | -49.9 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 50.1 | 49.9 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-1 | 87.5 | 50.0 | 37.5 | +5.37 | 67.1 | 0.5 | 50.0 | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 50.1 | 49.9 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 50.1 | -25.1 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 717-1024 | 41.2 | 41.2 | 0.0 | -120.32 | -6.9 |  |  | DROP: below break-even |
| pin_move | both | 1561-1547 | 50.2 | 49.5 | 0.7 | -44.06 | -1.4 |  |  | DROP: below break-even |
| money_delta | both | 909-1151 | 44.1 | 43.7 | 0.5 | -103.74 | -5.0 |  |  | no edge shown yet |
| pin_rlm | both | 409-517 | 44.2 | 41.0 | 3.1 | +21.45 | 2.3 |  |  | no edge shown yet |
| follow_move | both | 2527-2391 | 51.4 | 50.4 | 0.9 | -230.26 | -4.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 575-732 | 44.0 | 42.5 | 1.5 | -39.75 | -3.0 |  |  | no edge shown yet |
| money_level | both | 3271-2476 | 56.9 | 55.8 | 1.1 | -256.89 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | both | 2596-2906 | 47.2 | 47.9 | -0.8 | -408.08 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 2602-2904 | 47.3 | 48.1 | -0.9 | -417.28 | -7.6 |  |  | DROP: below break-even |
| pin_value | both | 1094-1036 | 51.4 | 48.7 | 2.6 | +25.47 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 51.1 | -11.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| consensus_gap | both | 949-976 | 49.3 | 51.1 | -1.9 | -166.41 | -8.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 332-276 | 54.6 | 53.6 | 1.0 | -21.19 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 409-492 | 45.4 | 48.7 | -3.3 | -65.4 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 239-206 | 53.7 | 52.6 | 1.1 | +13.2 | 3.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 48-75 | 39.0 | 38.5 | 0.5 | -0.23 | -0.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 326-316 | 50.8 | 47.2 | 3.6 | +27.47 | 4.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 58-76 | 43.3 | 39.6 | 3.7 | -1.77 | -1.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 405-497 | 44.9 | 48.1 | -3.2 | -66.93 | -7.4 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1303-1396 | 48.3 | 48.5 | -0.2 | -161.3 | -6.0 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1139-1113 | 50.6 | 49.6 | 1.0 | -21.06 | -0.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 332-374 | 47.0 | 42.2 | 4.8 | +39.99 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_value | both | 397-330 | 54.6 | 49.5 | 5.1 | +34.17 | 4.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 575-732 | 44.0 | 42.5 | 1.5 | -39.75 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1311-1404 | 48.3 | 48.4 | -0.1 | -158.72 | -5.8 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 859-929 | 48.0 | 48.0 | 0.0 | -38.85 | -2.2 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 399-501 | 44.3 | 41.0 | 3.3 | +27.37 | 3.0 |  |  | no edge shown yet |
| money_moving+pin_value | both | 496-507 | 49.5 | 48.1 | 1.4 | -6.73 | -0.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 560-710 | 44.1 | 42.5 | 1.5 | -33.28 | -2.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2507-2815 | 47.1 | 47.9 | -0.8 | -386.7 | -7.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 387-415 | 48.3 | 43.1 | 5.2 | +70.54 | 8.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 505-462 | 52.2 | 49.6 | 2.6 | -0.37 | -0.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 342-353 | 49.2 | 43.9 | 5.3 | +59.39 | 8.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 860-938 | 47.8 | 47.9 | -0.1 | -43.81 | -2.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 110-105 | 51.2 | 46.0 | 5.2 | +13.33 | 6.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 332-374 | 47.0 | 42.2 | 4.8 | +39.99 | 5.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 409-517 | 44.2 | 41.0 | 3.1 | +21.45 | 2.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 102-82 | 55.4 | 48.4 | 7.1 | +11.26 | 6.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 500-516 | 49.2 | 48.1 | 1.1 | -12.23 | -1.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 575-732 | 44.0 | 42.5 | 1.5 | -39.75 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 441-548 | 44.6 | 44.2 | 0.4 | -64.25 | -6.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 1715-1514 | 53.1 | 53.1 | 0.0 | -190.95 | -5.9 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1702-1504 | 53.1 | 52.9 | 0.2 | -184.05 | -5.7 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1466-1057 | 58.1 | 56.5 | 1.6 | -100.92 | -4.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 200-193 | 50.9 | 47.4 | 3.5 | -3.17 | -0.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 637-421 | 60.2 | 60.3 | -0.1 | -41.93 | -4.0 |  |  | DROP: below break-even |
| money_level+pin_move | both | 829-740 | 52.8 | 53.4 | -0.6 | -67.97 | -4.3 |  |  | DROP: below break-even |
| money_level+pin_value | both | 550-499 | 52.4 | 50.1 | 2.3 | -19.3 | -1.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 53-107 | 33.1 | 37.8 | -4.7 | -35.9 | -22.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 717-1024 | 41.2 | 41.2 | 0.0 | -120.32 | -6.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 392-575 | 40.5 | 40.8 | -0.2 | -56.77 | -5.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 669-932 | 41.8 | 42.4 | -0.6 | -108.02 | -6.7 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 105-170 | 38.2 | 38.3 | -0.2 | -7.02 | -2.6 |  |  | no edge shown yet |
| money_delta+money_level | both | 257-273 | 48.5 | 47.1 | 1.4 | -17.0 | -3.2 |  |  | no edge shown yet |
| money_delta+pin_value | both | 193-174 | 52.6 | 47.0 | 5.5 | +25.34 | 6.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+sharp_gap | both | 663-921 | 41.9 | 42.3 | -0.5 | -102.74 | -6.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 318-485 | 39.6 | 39.5 | 0.1 | -36.27 | -4.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 384-564 | 40.5 | 40.8 | -0.3 | -52.32 | -5.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 220-333 | 39.8 | 40.7 | -0.9 | -56.64 | -10.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 362-424 | 46.1 | 42.7 | 3.4 | +30.64 | 3.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 187-255 | 42.3 | 39.2 | 3.1 | +20.04 | 4.5 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| book_lag+sharp_gap | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_delta+pin_move | both | 319-364 | 46.7 | 45.2 | 1.5 | -7.42 | -1.1 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 132-106 | 55.5 | 46.7 | 8.8 | +20.37 | 8.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_rlm | both | 216-293 | 42.4 | 40.9 | 1.6 | -16.09 | -3.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 298-389 | 43.4 | 42.5 | 0.9 | -37.98 | -5.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 101-109 | 48.1 | 48.1 | -0.0 | -6.09 | -2.9 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 206-499 | 29.2 | 27.7 | 1.5 | -67.47 | -9.6 |  |  | no edge shown yet |
| rlm_quiet | spread | 169-170 | 49.9 | 50.9 | -1.0 | -13.08 | -3.9 |  |  | no edge shown yet |
| rlm_quiet | total | 342-355 | 49.1 | 50.1 | -1.0 | -39.77 | -5.7 |  |  | DROP: below break-even |
| pin_move | moneyline | 350-374 | 48.3 | 47.6 | 0.7 | +26.06 | 3.6 |  |  | no edge shown yet |
| pin_move | spread | 589-596 | 49.7 | 50.2 | -0.5 | -59.38 | -5.0 |  |  | DROP: below break-even |
| pin_move | total | 622-577 | 51.9 | 50.0 | 1.9 | -10.74 | -0.9 |  |  | no edge shown yet |
| money_delta | moneyline | 177-461 | 27.7 | 28.8 | -1.1 | -81.74 | -12.8 |  |  | DROP: below break-even |
| money_delta | spread | 323-327 | 49.7 | 50.6 | -0.9 | -33.72 | -5.2 |  |  | no edge shown yet |
| money_delta | total | 409-363 | 53.0 | 50.0 | 2.9 | +11.72 | 1.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 113-280 | 28.8 | 28.6 | 0.1 | -12.38 | -3.2 |  |  | no edge shown yet |
| pin_rlm | spread | 83-65 | 56.1 | 50.5 | 5.5 | +10.2 | 6.9 |  |  | no edge shown yet |
| pin_rlm | total | 213-172 | 55.3 | 50.1 | 5.3 | +23.64 | 6.1 |  |  | no edge shown yet |
| follow_move | moneyline | 887-781 | 53.2 | 51.3 | 1.9 | -117.68 | -7.1 |  |  | DROP: below break-even |
| follow_move | spread | 736-737 | 50.0 | 50.0 | -0.1 | -63.66 | -4.3 |  |  | DROP: below break-even |
| follow_move | total | 904-873 | 50.9 | 50.0 | 0.9 | -48.92 | -2.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 136-333 | 29.0 | 28.8 | 0.2 | -42.49 | -9.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 110-110 | 50.0 | 50.4 | -0.4 | -10.04 | -4.6 |  |  | no edge shown yet |
| rlm_ratio | total | 329-289 | 53.2 | 50.1 | 3.2 | +12.78 | 2.1 |  |  | no edge shown yet |
| money_level | moneyline | 1290-525 | 71.1 | 68.8 | 2.2 | -91.6 | -5.0 |  |  | DROP: below break-even |
| money_level | spread | 954-931 | 50.6 | 49.5 | 1.1 | -71.21 | -3.8 |  |  | DROP: below break-even |
| money_level | total | 1027-1020 | 50.2 | 50.0 | 0.2 | -94.07 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 700-978 | 41.7 | 43.5 | -1.8 | -200.23 | -11.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 926-929 | 49.9 | 49.8 | 0.2 | -93.23 | -5.0 |  |  | DROP: below break-even |
| sharp_gap | total | 970-999 | 49.3 | 50.0 | -0.8 | -114.62 | -5.8 |  |  | DROP: below break-even |
| money_moving | moneyline | 713-958 | 42.7 | 44.1 | -1.5 | -184.74 | -11.1 |  |  | DROP: below break-even |
| money_moving | spread | 927-928 | 50.0 | 49.8 | 0.2 | -91.42 | -4.9 |  |  | DROP: below break-even |
| money_moving | total | 962-1018 | 48.6 | 50.0 | -1.4 | -141.12 | -7.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 45-122 | 26.9 | 34.5 | -7.6 | +11.15 | 6.7 |  |  | no edge shown yet |
| pin_value | spread | 487-435 | 52.8 | 49.9 | 2.9 | -11.22 | -1.2 |  |  | no edge shown yet |
| pin_value | total | 562-479 | 54.0 | 50.0 | 4.0 | +25.53 | 2.5 |  |  | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 474-557 | 46.0 | 52.3 | -6.4 | -163.77 | -15.9 |  |  | DROP: below break-even |
| consensus_gap | spread | 200-180 | 52.6 | 49.5 | 3.1 | -8.5 | -2.2 |  |  | no edge shown yet |
| consensus_gap | total | 275-239 | 53.5 | 50.0 | 3.5 | +5.86 | 1.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 489-276 | 63.9 | 63.9 | 0.1 | -59.59 | -7.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 474-274 | 63.4 | 63.5 | -0.1 | -62.72 | -8.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 658-924 | 41.6 | 43.3 | -1.7 | -172.89 | -10.9 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 158-151 | 51.1 | 57.3 | -6.2 | -48.91 | -15.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-79 | 14.1 | 28.6 | -14.5 | -43.61 | -47.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 206-499 | 29.2 | 27.7 | 1.5 | -67.47 | -9.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 378-178 | 68.0 | 70.0 | -2.0 | -24.93 | -4.5 |  |  | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 180-288 | 38.5 | 47.8 | -9.4 | -62.28 | -13.3 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 621-238 | 72.3 | 69.4 | 2.9 | -47.32 | -5.5 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 346-432 | 44.5 | 44.9 | -0.5 | -68.47 | -8.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 157-422 | 27.1 | 28.5 | -1.4 | -64.24 | -11.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 156-418 | 27.2 | 28.5 | -1.3 | -61.39 | -10.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 174-294 | 37.2 | 46.7 | -9.5 | -66.57 | -14.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 342-434 | 44.1 | 44.4 | -0.3 | -71.13 | -9.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 107-288 | 27.1 | 27.6 | -0.5 | -30.92 | -7.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 110-291 | 27.4 | 27.4 | -0.0 | -31.98 | -8.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 93-77 | 54.7 | 57.0 | -2.3 | +14.13 | 8.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 18-52 | 25.7 | 29.7 | -4.0 | -3.77 | -5.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 12-55 | 17.9 | 29.2 | -11.2 | -21.44 | -32.0 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 281-281 | 50.0 | 48.0 | 2.0 | +27.85 | 5.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 90-176 | 33.8 | 29.0 | 4.8 | +16.09 | 6.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 136-333 | 29.0 | 28.8 | 0.2 | -42.49 | -9.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 152-229 | 39.9 | 40.7 | -0.8 | +19.0 | 5.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 111-269 | 29.2 | 28.5 | 0.7 | -4.08 | -1.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 133-319 | 29.4 | 28.8 | 0.6 | -32.91 | -7.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 91-178 | 33.8 | 29.0 | 4.9 | +36.71 | 13.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 104-165 | 38.7 | 28.0 | 10.7 | +51.41 | 19.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 77-134 | 36.5 | 29.5 | 7.0 | +35.84 | 17.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 149-237 | 38.6 | 40.2 | -1.6 | +11.25 | 2.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 67-148 | 31.2 | 27.5 | 3.6 | +16.64 | 7.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 90-176 | 33.8 | 29.0 | 4.8 | +16.09 | 6.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 113-280 | 28.8 | 28.6 | 0.1 | -12.38 | -3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 101-275 | 26.9 | 27.3 | -0.5 | -25.96 | -6.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 136-333 | 29.0 | 28.8 | 0.2 | -42.49 | -9.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 29-124 | 19.0 | 28.9 | -9.9 | -28.07 | -18.3 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-73 | 27.7 | 33.4 | -5.7 | +10.17 | 10.1 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 53-121 | 30.5 | 30.3 | 0.2 | -7.06 | -4.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 59-167 | 26.1 | 29.1 | -3.0 | -33.56 | -14.9 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-42 | 17.6 | 27.1 | -9.5 | -6.8 | -13.3 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-73 | 24.7 | 31.8 | -7.1 | +10.43 | 10.8 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-29 | 32.6 | 39.9 | -7.3 | -3.86 | -9.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-31 | 20.5 | 27.1 | -6.6 | -4.29 | -11.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-77 | 23.8 | 32.5 | -8.8 | +6.43 | 6.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 90-212 | 29.8 | 30.4 | -0.6 | -49.23 | -16.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 36-59 | 37.9 | 33.4 | 4.5 | -3.22 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 72-184 | 28.1 | 29.6 | -1.5 | -39.26 | -15.3 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 193-126 | 60.5 | 67.2 | -6.7 | -28.37 | -8.9 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-30 | 43.4 | 34.9 | 8.5 | -2.99 | -5.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 29-44 | 39.7 | 35.9 | 3.8 | -9.56 | -13.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 69-172 | 28.6 | 28.2 | 0.4 | -34.68 | -14.4 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.4 | -18.6 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-22 | 24.1 | 39.7 | -15.6 | -4.86 | -16.8 |  |  | keep collecting (29/30) |
| pin_value+rlm_quiet | moneyline | 4-15 | 21.1 | 27.1 | -6.0 | +0.12 | 0.6 |  |  | keep collecting (19/30) |
| pin_value+rlm_ratio | moneyline | 3-11 | 21.4 | 27.1 | -5.7 | -6.48 | -46.3 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | spread | 63-47 | 57.3 | 49.3 | 8.0 | +7.1 | 6.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 100-94 | 51.5 | 49.4 | 2.2 | -8.23 | -4.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 63-64 | 49.6 | 49.8 | -0.2 | -9.71 | -7.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 142-112 | 55.9 | 49.6 | 6.3 | +9.68 | 3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 100-95 | 51.3 | 49.4 | 1.9 | -9.29 | -4.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 395-384 | 50.7 | 49.8 | 0.9 | -25.09 | -3.2 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 387-383 | 50.3 | 50.2 | 0.1 | -29.23 | -3.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 63-51 | 55.3 | 50.5 | 4.7 | +6.22 | 5.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 154-118 | 56.6 | 49.8 | 6.8 | +16.78 | 6.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 110-110 | 50.0 | 50.4 | -0.4 | -10.04 | -4.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 393-386 | 50.4 | 49.8 | 0.6 | -28.74 | -3.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 324-320 | 50.3 | 50.0 | 0.3 | -26.9 | -4.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 81-65 | 55.5 | 50.5 | 5.0 | +8.37 | 5.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 229-217 | 51.3 | 49.7 | 1.7 | -18.88 | -4.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 108-109 | 49.8 | 50.4 | -0.6 | -10.98 | -5.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 914-916 | 49.9 | 49.8 | 0.2 | -91.2 | -5.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 83-65 | 56.1 | 50.5 | 5.5 | +10.2 | 6.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 220-207 | 51.5 | 50.1 | 1.4 | -14.11 | -3.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 74-65 | 53.2 | 50.5 | 2.8 | +2.11 | 1.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 325-320 | 50.4 | 50.0 | 0.4 | -25.99 | -4.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 28-23 | 54.9 | 50.6 | 4.3 | +1.51 | 3.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 63-51 | 55.3 | 50.5 | 4.7 | +6.22 | 5.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 83-65 | 56.1 | 50.5 | 5.5 | +10.2 | 6.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 23-18 | 56.1 | 50.3 | 5.8 | +1.97 | 4.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 230-218 | 51.3 | 49.7 | 1.7 | -19.11 | -4.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 110-110 | 50.0 | 50.4 | -0.4 | -10.04 | -4.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 373-367 | 50.4 | 49.6 | 0.8 | -28.25 | -3.8 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 60-64 | 48.4 | 50.1 | -1.7 | -9.65 | -7.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 715-704 | 50.4 | 49.5 | 0.9 | -59.44 | -4.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 108-95 | 53.2 | 49.1 | 4.1 | -2.35 | -1.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 711-698 | 50.5 | 49.5 | 0.9 | -57.05 | -4.0 |  |  | DROP: below break-even |
| money_level+pin_move | spread | 300-303 | 49.8 | 49.8 | -0.1 | -32.05 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | spread | 237-218 | 52.1 | 49.4 | 2.7 | -13.22 | -2.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-24 | 52.0 | 50.5 | 1.5 | -1.62 | -3.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 120-125 | 49.0 | 50.6 | -1.6 | -15.49 | -6.3 |  |  | no edge shown yet |
| money_delta+money_level | spread | 104-107 | 49.3 | 50.2 | -0.9 | -13.31 | -6.3 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 197-213 | 48.0 | 50.4 | -2.4 | -35.31 | -8.6 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 84-64 | 56.8 | 50.5 | 6.2 | +9.6 | 6.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 192-209 | 47.9 | 50.4 | -2.5 | -35.88 | -8.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 169-170 | 49.9 | 50.9 | -1.0 | -13.08 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 35-23 | 60.3 | 50.9 | 9.4 | +8.99 | 15.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 60-52 | 53.6 | 50.9 | 2.7 | +2.92 | 2.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 45-30 | 60.0 | 50.1 | 9.9 | +10.63 | 14.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 99-104 | 48.8 | 50.8 | -2.0 | -14.17 | -7.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 45-58 | 43.7 | 50.5 | -6.8 | -17.59 | -17.1 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 39-37 | 51.3 | 50.7 | 0.6 | -1.87 | -2.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 50-51 | 49.5 | 51.0 | -1.4 | -4.87 | -4.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 63-51 | 55.3 | 50.9 | 4.4 | +6.65 | 5.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 91-91 | 50.0 | 51.0 | -1.0 | -6.62 | -3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 22-14 | 61.1 | 51.2 | 10.0 | +6.17 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-10 | 47.4 | 50.9 | -3.5 | -2.24 | -11.8 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.8 | -4.8 | -6.74 | -13.5 |  |  | no edge shown yet |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_delta | total | 231-211 | 52.3 | 50.0 | 2.2 | +0.47 | 0.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 515-540 | 48.8 | 50.0 | -1.2 | -74.3 | -7.0 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 513-526 | 49.4 | 50.0 | -0.6 | -61.9 | -6.0 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 935-975 | 49.0 | 50.0 | -1.1 | -122.61 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 151-148 | 50.5 | 49.9 | 0.6 | -14.66 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 83-65 | 56.1 | 50.0 | 6.1 | +8.78 | 5.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 156-131 | 54.4 | 50.0 | 4.4 | +7.62 | 2.7 |  |  | no edge shown yet |
| follow_move+money_moving | total | 562-580 | 49.2 | 50.0 | -0.8 | -67.74 | -5.9 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 576-584 | 49.7 | 50.0 | -0.4 | -58.85 | -5.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 336-311 | 51.9 | 50.0 | 2.0 | -7.55 | -1.2 |  |  | no edge shown yet |
| money_level+pin_value | total | 300-265 | 53.1 | 49.9 | 3.1 | +2.3 | 0.4 |  |  | no edge shown yet |
| pin_move+pin_value | total | 271-226 | 54.5 | 50.0 | 4.5 | +17.6 | 3.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 342-355 | 49.1 | 50.1 | -1.0 | -39.77 | -5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 383-380 | 50.2 | 50.0 | 0.2 | -30.94 | -4.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 222-232 | 48.9 | 50.1 | -1.2 | -27.71 | -6.1 |  |  | no edge shown yet |
| money_delta+money_moving | total | 315-297 | 51.5 | 50.0 | 1.4 | -8.47 | -1.4 |  |  | no edge shown yet |
| follow_move+money_level | total | 472-452 | 51.1 | 50.0 | 1.1 | -25.35 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 236-190 | 55.4 | 50.0 | 5.4 | +22.24 | 5.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 243-217 | 52.8 | 50.0 | 2.8 | +1.72 | 0.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 246-221 | 52.7 | 50.0 | 2.7 | +0.45 | 0.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 129-110 | 54.0 | 50.0 | 4.0 | +5.11 | 2.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 131-108 | 54.8 | 50.0 | 4.8 | +8.93 | 3.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 111-78 | 58.7 | 50.0 | 8.8 | +20.62 | 10.9 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | total | 50-22 | 69.4 | 50.0 | 19.4 | +22.67 | 31.5 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 50.0 | 13.2 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 101-110 | 47.9 | 50.1 | -2.2 | -17.08 | -8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 315-294 | 51.7 | 50.0 | 1.7 | -5.47 | -0.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 214-225 | 48.7 | 50.1 | -1.3 | -28.06 | -6.4 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 117-107 | 52.2 | 50.0 | 2.2 | -0.47 | -0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 167-139 | 54.6 | 50.1 | 4.5 | +13.82 | 4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 386-381 | 50.3 | 50.0 | 0.3 | -29.08 | -3.8 |  |  | no edge shown yet |
| follow_move+pin_move | total | 471-449 | 51.2 | 50.0 | 1.2 | -19.69 | -2.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 74-67 | 52.5 | 50.1 | 2.4 | +0.53 | 0.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-14 | 60.0 | 50.0 | 10.0 | +4.81 | 13.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 37-15 | 71.2 | 50.0 | 21.1 | +18.03 | 34.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 179-147 | 54.9 | 50.1 | 4.9 | +17.68 | 5.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 329-289 | 53.2 | 50.1 | 3.2 | +12.78 | 2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 64-46 | 58.2 | 50.0 | 8.1 | +12.73 | 11.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 111-85 | 56.6 | 50.0 | 6.6 | +16.05 | 8.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 207-167 | 55.3 | 50.1 | 5.3 | +23.08 | 6.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 319-282 | 53.1 | 50.1 | 3.0 | +10.61 | 1.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 213-172 | 55.3 | 50.1 | 5.3 | +23.64 | 6.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 191-154 | 55.4 | 50.1 | 5.3 | +21.45 | 6.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 74-51 | 59.2 | 50.1 | 9.1 | +16.1 | 12.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 179-147 | 54.9 | 50.1 | 4.9 | +17.68 | 5.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 213-172 | 55.3 | 50.1 | 5.3 | +23.64 | 6.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 76-53 | 58.9 | 50.0 | 8.9 | +15.77 | 12.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 329-289 | 53.2 | 50.1 | 3.2 | +12.78 | 2.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 118-89 | 57.0 | 50.1 | 6.9 | +19.34 | 9.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 181-147 | 55.2 | 50.1 | 5.1 | +18.86 | 5.7 |  |  | no edge shown yet |
| money_delta+pin_value | total | 100-68 | 59.5 | 50.0 | 9.5 | +22.54 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 167-168 | 49.9 | 50.1 | -0.2 | -14.14 | -4.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 98-93 | 51.3 | 50.1 | 1.2 | -2.78 | -1.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 182-187 | 49.3 | 50.1 | -0.7 | -19.31 | -5.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 430-636 | 40.3 | -0.6 | -8.2 |  |
| rlm_quiet | close | 3k+ bets | 177-258 | 40.7 | -0.8 | -10.7 |  |
| rlm_quiet | close | <1k bets | 110-130 | 45.8 | 4.2 | 5.6 |  |
| rlm_quiet | close | pin $1-2k | 232-310 | 42.8 | -0.7 | -4.8 |  |
| rlm_quiet | close | pin $2k+ | 195-271 | 41.8 | 5.6 | -0.2 |  |
| rlm_quiet | close | pin limit <$1k | 125-114 | 52.3 | 2.5 | 3.5 |  |
| pin_move | close | 1-3k bets | 970-927 | 51.1 | 1.9 | 0.5 |  |
| pin_move | close | 3k+ bets | 390-437 | 47.2 | -2.8 | -8.7 |  |
| pin_move | close | <1k bets | 201-180 | 52.8 | 2.8 | 5.4 |  |
| pin_move | close | pin $1-2k | 732-704 | 51.0 | 1.0 | 0.5 |  |
| pin_move | close | pin $2k+ | 565-603 | 48.4 | -0.5 | -5.4 |  |
| pin_move | close | pin limit <$1k | 264-240 | 52.4 | 2.5 | 2.3 |  |
| money_delta | close | 1-3k bets | 557-701 | 44.3 | 0.3 | -7.1 |  |
| money_delta | close | 3k+ bets | 242-304 | 44.3 | 1.1 | -2.6 |  |
| money_delta | close | <1k bets | 110-146 | 43.0 | 0.1 | -0.0 |  |
| money_delta | close | pin $1-2k | 331-351 | 48.5 | 3.1 | 2.8 |  |
| money_delta | close | pin $2k+ | 236-341 | 40.9 | 0.7 | -9.0 |  |
| money_delta | close | pin limit <$1k | 141-124 | 53.2 | 3.3 | 3.7 |  |
| pin_rlm | close | 1-3k bets | 256-315 | 44.8 | 3.8 | 4.2 |  |
| pin_rlm | close | 3k+ bets | 97-147 | 39.8 | -1.2 | -11.4 |  |
| pin_rlm | close | <1k bets | 56-55 | 50.5 | 9.4 | 22.7 |  |
| pin_rlm | close | pin $1-2k | 184-216 | 46.0 | 2.7 | 6.6 |  |
| pin_rlm | close | pin $2k+ | 126-228 | 35.6 | 1.2 | -11.0 |  |
| pin_rlm | close | pin limit <$1k | 99-73 | 57.6 | 8.0 | 19.8 |  |
| follow_move | close | 1-3k bets | 1569-1465 | 51.7 | 1.6 | -4.0 |  |
| follow_move | close | 3k+ bets | 578-608 | 48.7 | -2.1 | -8.9 |  |
| follow_move | close | <1k bets | 380-315 | 54.7 | 3.3 | -0.2 |  |
| follow_move | close | pin $1-2k | 814-819 | 49.8 | -0.2 | -4.8 |  |
| follow_move | close | pin $2k+ | 696-626 | 52.6 | 2.2 | -1.6 |  |
| follow_move | close | pin limit <$1k | 315-290 | 52.1 | 2.0 | 0.4 |  |
| rlm_ratio | close | 1-3k bets | 361-467 | 43.6 | 1.0 | -3.8 |  |
| rlm_ratio | close | 3k+ bets | 130-184 | 41.4 | -0.8 | -10.3 |  |
| rlm_ratio | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| rlm_ratio | close | pin $1-2k | 218-237 | 47.9 | 3.5 | 5.1 |  |
| rlm_ratio | close | pin $2k+ | 123-192 | 39.0 | 3.0 | -8.2 |  |
| rlm_ratio | close | pin limit <$1k | 118-95 | 55.4 | 5.7 | 9.9 |  |
| money_level | close | 1-3k bets | 2045-1490 | 57.9 | 2.1 | -3.3 |  |
| money_level | close | 3k+ bets | 766-638 | 54.6 | -0.9 | -5.5 |  |
| money_level | close | <1k bets | 460-343 | 57.3 | 1.0 | -7.4 |  |
| money_level | close | pin $1-2k | 976-876 | 52.7 | -1.2 | -6.9 |  |
| money_level | close | pin $2k+ | 895-680 | 56.8 | -1.3 | -5.9 |  |
| money_level | close | pin limit <$1k | 354-345 | 50.6 | 0.4 | -4.1 |  |
| sharp_gap | close | 1-3k bets | 1601-1779 | 47.4 | -0.6 | -7.8 |  |
| sharp_gap | close | 3k+ bets | 617-746 | 45.3 | -2.1 | -8.0 |  |
| sharp_gap | close | <1k bets | 378-377 | 50.1 | 1.3 | -4.0 |  |
| sharp_gap | close | pin $1-2k | 834-943 | 46.9 | -1.2 | -5.6 |  |
| sharp_gap | close | pin $2k+ | 678-840 | 44.7 | -1.4 | -8.1 |  |
| sharp_gap | close | pin limit <$1k | 343-325 | 51.3 | 1.5 | 0.5 |  |
| money_moving | close | 1-3k bets | 1608-1779 | 47.5 | -0.7 | -7.9 |  |
| money_moving | close | 3k+ bets | 624-744 | 45.6 | -2.3 | -8.7 |  |
| money_moving | close | <1k bets | 370-377 | 49.5 | 1.0 | -3.7 |  |
| money_moving | close | pin $1-2k | 838-944 | 47.0 | -1.4 | -5.6 |  |
| money_moving | close | pin $2k+ | 689-830 | 45.4 | -0.8 | -7.2 |  |
| money_moving | close | pin limit <$1k | 335-338 | 49.8 | -0.0 | -2.4 |  |
| pin_value | close | 1-3k bets | 692-638 | 52.0 | 3.4 | 2.7 |  |
| pin_value | close | 3k+ bets | 242-272 | 47.1 | -2.2 | -9.0 |  |
| pin_value | close | <1k bets | 158-125 | 55.8 | 7.4 | 12.1 |  |
| pin_value | close | pin $1-2k | 516-514 | 50.1 | 1.2 | -1.9 |  |
| pin_value | close | pin $2k+ | 306-320 | 48.9 | 1.3 | -0.1 |  |
| pin_value | close | pin limit <$1k | 272-202 | 57.4 | 7.5 | 9.7 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-2 | 33.3 | -18.6 | -37.4 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 576-582 | 49.7 | -1.3 | -10.0 |  |
| consensus_gap | close | 3k+ bets | 253-230 | 52.4 | -0.3 | 1.1 |  |
| consensus_gap | close | <1k bets | 119-161 | 42.5 | -6.7 | -19.2 |  |
| consensus_gap | close | pin $1-2k | 285-260 | 52.3 | 0.4 | 2.5 |  |
| consensus_gap | close | pin $2k+ | 289-248 | 53.8 | -1.1 | -1.0 |  |
| consensus_gap | close | pin limit <$1k | 104-89 | 53.9 | 4.0 | 3.6 |  |
| consensus_gap+follow_move | close | 1-3k bets | 193-169 | 53.3 | 1.3 | -3.5 |  |
| consensus_gap+money_level | close | 1-3k bets | 397-230 | 63.3 | 2.8 | 1.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 250-294 | 46.0 | -2.5 | -9.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 144-120 | 54.5 | 3.1 | 7.0 |  |
| consensus_gap+pin_value | close | 1-3k bets | 204-198 | 50.7 | 3.8 | 3.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 250-297 | 45.7 | -2.3 | -9.9 |  |
| follow_move+money_level | close | 1-3k bets | 931-649 | 58.9 | 2.9 | -2.3 |  |
| follow_move+money_moving | close | 1-3k bets | 825-870 | 48.7 | 0.4 | -4.9 |  |
| follow_move+pin_move | close | 1-3k bets | 706-678 | 51.0 | 1.8 | -0.4 |  |
| follow_move+pin_value | close | 1-3k bets | 250-203 | 55.2 | 5.8 | 6.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 833-874 | 48.8 | 0.6 | -4.6 |  |
| money_level+money_moving | close | 1-3k bets | 1085-925 | 54.0 | 1.0 | -4.3 |  |
| money_level+pin_move | close | 1-3k bets | 527-450 | 53.9 | 1.0 | -1.8 |  |
| money_level+pin_value | close | 1-3k bets | 355-297 | 54.4 | 4.5 | 2.0 |  |
| money_level+sharp_gap | close | 1-3k bets | 1073-920 | 53.8 | 1.0 | -4.3 |  |
| money_moving+pin_move | close | 1-3k bets | 557-565 | 49.6 | 1.8 | 0.7 |  |
| money_moving+pin_value | close | 1-3k bets | 316-310 | 50.5 | 2.5 | 0.6 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1552-1726 | 47.3 | -0.6 | -7.6 |  |
| pin_move+pin_value | close | 1-3k bets | 316-275 | 53.5 | 3.9 | 2.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 561-568 | 49.7 | 1.9 | 1.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 320-319 | 50.1 | 2.1 | -0.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 430-636 | 40.3 | -0.6 | -8.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 233-360 | 39.3 | -1.2 | -7.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 57-102 | 35.8 | -2.7 | -14.9 |  |
| follow_move+money_delta | close | 1-3k bets | 281-335 | 45.6 | 1.1 | -6.3 |  |
| money_delta+money_level | close | 1-3k bets | 171-168 | 50.4 | 2.6 | 0.8 |  |
| money_delta+money_moving | close | 1-3k bets | 409-574 | 41.6 | -1.0 | -10.1 |  |
| money_delta+pin_value | close | 1-3k bets | 121-105 | 53.5 | 6.6 | 8.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 407-570 | 41.7 | -0.9 | -9.9 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 206-215 | 48.9 | 3.6 | 1.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 33-50 | 39.8 | 1.6 | 2.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 89-64 | 58.2 | 10.5 | 12.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 243-252 | 49.1 | 6.1 | 10.1 |  |
| pin_rlm+pin_value | close | 1-3k bets | 71-66 | 51.8 | 6.2 | 9.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 256-315 | 44.8 | 3.8 | 4.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 134-179 | 42.8 | 1.8 | -4.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 250-307 | 44.9 | 3.8 | 4.7 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 40-53 | 43.0 | 3.3 | 0.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 361-467 | 43.6 | 1.0 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 186-249 | 42.8 | 0.0 | -9.4 |  |
| money_level+rlm_ratio | close | 1-3k bets | 137-127 | 51.9 | 4.0 | 0.4 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 352-455 | 43.6 | 1.0 | -3.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 212-217 | 49.4 | 5.5 | 7.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 66-53 | 55.5 | 7.3 | 5.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 361-467 | 43.6 | 1.0 | -3.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 30-69 | 30.3 | -6.4 | -24.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 201-233 | 46.3 | 4.1 | 2.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 227-356 | 38.9 | -1.5 | -7.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 215-260 | 45.3 | 2.7 | 1.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 107-163 | 39.6 | 0.8 | -1.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 201-233 | 46.3 | 4.1 | 2.9 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 186-309 | 37.6 | -1.7 | -7.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 130-207 | 38.6 | -2.2 | -15.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 58-63 | 47.9 | 0.5 | 0.2 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 100-77 | 56.5 | 0.9 | -0.7 |  |
| consensus_gap+money_moving | close | 3k+ bets | 110-125 | 46.8 | -3.0 | 4.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 75-63 | 54.3 | -0.3 | -0.8 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-18 | 37.9 | -3.7 | -14.9 |  |
| consensus_gap+pin_value | close | 3k+ bets | 87-80 | 52.1 | 3.8 | 5.2 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 7.6 | 7.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 107-126 | 45.9 | -2.8 | 4.6 |  |
| follow_move+money_moving | close | 3k+ bets | 292-368 | 44.2 | -4.4 | -14.0 |  |
| follow_move+pin_move | close | 3k+ bets | 298-311 | 48.9 | -1.2 | -4.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 86-105 | 45.0 | 2.8 | -0.8 |  |
| follow_move+pin_value | close | 3k+ bets | 89-96 | 48.1 | -1.8 | -9.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 130-184 | 41.4 | -0.8 | -10.3 |  |
| follow_move+sharp_gap | close | 3k+ bets | 290-371 | 43.9 | -4.1 | -13.5 |  |
| money_moving+pin_move | close | 3k+ bets | 201-265 | 43.1 | -5.3 | -14.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 93-139 | 40.1 | -0.8 | -10.4 |  |
| money_moving+pin_value | close | 3k+ bets | 112-148 | 43.1 | -5.4 | -13.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 124-176 | 41.3 | -1.0 | -10.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 594-716 | 45.3 | -2.2 | -8.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 92-121 | 43.2 | 0.2 | -4.5 |  |
| pin_move+pin_value | close | 3k+ bets | 113-132 | 46.1 | -3.5 | -13.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 86-102 | 45.7 | 2.1 | -0.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 198-271 | 42.2 | -5.8 | -14.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 24-32 | 42.9 | -4.5 | -18.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 86-105 | 45.0 | 2.8 | -0.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 97-147 | 39.8 | -1.2 | -11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 23-25 | 47.9 | -0.8 | -8.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 113-149 | 43.1 | -5.5 | -13.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 130-184 | 41.4 | -0.8 | -10.3 |  |
| follow_move+money_delta | close | 3k+ bets | 104-151 | 40.8 | -2.8 | -12.6 |  |
| money_level+money_moving | close | 3k+ bets | 390-387 | 50.2 | -2.7 | -8.6 |  |
| money_level+sharp_gap | close | 3k+ bets | 378-382 | 49.7 | -2.6 | -8.4 |  |
| follow_move+money_level | close | 3k+ bets | 321-279 | 53.5 | -3.3 | -9.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 38-42 | 47.5 | 0.9 | -4.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 161-124 | 56.5 | -3.7 | -7.6 |  |
| money_level+pin_move | close | 3k+ bets | 196-197 | 49.9 | -4.6 | -10.9 |  |
| money_level+pin_value | close | 3k+ bets | 122-138 | 46.9 | -3.5 | -12.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 21-29 | 42.0 | 2.0 | -9.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 177-258 | 40.7 | -0.8 | -10.7 |  |
| money_delta+money_moving | close | 3k+ bets | 181-243 | 42.7 | 0.3 | -2.7 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 78-126 | 38.2 | -1.5 | -12.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 96-156 | 38.1 | -2.9 | -15.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 92-151 | 37.9 | -3.4 | -16.1 |  |
| consensus_gap+money_delta | close | 3k+ bets | 36-39 | 48.0 | 8.7 | 28.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 56-88 | 38.9 | -1.6 | -11.2 |  |
| money_delta+sharp_gap | close | 3k+ bets | 177-236 | 42.9 | 0.7 | -2.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 103-126 | 45.0 | 2.4 | -0.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-73 | 40.7 | 0.8 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 26-36 | 41.9 | -7.1 | -20.4 |  |
| money_delta+money_level | close | 3k+ bets | 64-72 | 47.1 | 1.2 | -5.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 26-26 | 50.0 | 5.5 | 3.0 |  |
| money_delta+pin_value | close | 3k+ bets | 50-56 | 47.2 | -0.0 | -7.4 |  |
| money_delta+pin_move | close | 3k+ bets | 85-110 | 43.6 | -1.6 | -6.8 |  |
| money_delta+pin_rlm | close | 3k+ bets | 58-79 | 42.3 | 1.5 | -3.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 70-94 | 42.7 | 0.7 | -4.5 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| money_level+money_moving | close | <1k bets | 240-198 | 54.8 | 1.1 | -7.5 |  |
| money_level+sharp_gap | close | <1k bets | 251-198 | 55.9 | 1.8 | -6.8 |  |
| money_moving+sharp_gap | close | <1k bets | 361-369 | 49.5 | 1.1 | -3.6 |  |
| consensus_gap+money_level | close | <1k bets | 79-66 | 54.5 | -5.7 | -18.1 |  |
| consensus_gap+money_moving | close | <1k bets | 49-73 | 40.2 | -7.9 | -18.5 |  |
| consensus_gap+pin_move | close | <1k bets | 20-23 | 46.5 | -7.0 | -9.4 |  |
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
| follow_move+money_level | close | <1k bets | 214-126 | 62.9 | 4.7 | -1.4 |  |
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
| pin_value+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 13.8 | 23.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 13-4 | 76.5 | 27.9 | 50.1 |  |
| money_delta+money_level | close | <1k bets | 22-33 | 40.0 | -5.3 | -21.3 |  |
| money_level+pin_rlm | close | <1k bets | 17-16 | 51.5 | 6.1 | 0.0 |  |
| money_level+rlm_ratio | close | <1k bets | 25-24 | 51.0 | 5.0 | -0.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.2 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.3 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 110-86 | 56.1 | 1.9 | 1.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 121-130 | 48.2 | -1.5 | 2.2 |  |
| consensus_gap+pin_move | close | pin $1-2k | 110-93 | 54.2 | 1.0 | 6.7 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-25 | 46.8 | 5.1 | 22.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 147-148 | 49.8 | 2.4 | 0.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-19 | 55.8 | 10.7 | 16.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 117-128 | 47.8 | -0.9 | 3.0 |  |
| follow_move+money_moving | close | pin $1-2k | 456-495 | 47.9 | -0.7 | -3.9 |  |
| follow_move+pin_move | close | pin $1-2k | 525-529 | 49.8 | -0.1 | -2.1 |  |
| follow_move+pin_rlm | close | pin $1-2k | 154-170 | 47.5 | 3.0 | 7.2 |  |
| follow_move+pin_value | close | pin $1-2k | 190-178 | 51.6 | 1.8 | -2.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 218-237 | 47.9 | 3.5 | 5.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 459-497 | 48.0 | -0.5 | -3.9 |  |
| money_moving+pin_move | close | pin $1-2k | 401-430 | 48.3 | -0.6 | -0.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 179-206 | 46.5 | 2.8 | 8.0 |  |
| money_moving+pin_value | close | pin $1-2k | 219-243 | 47.4 | -1.0 | -6.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 214-226 | 48.6 | 3.8 | 6.7 |  |
| money_moving+sharp_gap | close | pin $1-2k | 808-914 | 46.9 | -1.3 | -5.2 |  |
| pin_move+pin_rlm | close | pin $1-2k | 178-185 | 49.0 | 4.1 | 12.3 |  |
| pin_move+pin_value | close | pin $1-2k | 238-235 | 50.3 | 0.4 | -4.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 165-165 | 50.0 | 4.1 | 10.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 404-436 | 48.1 | -0.4 | -1.0 |  |
| pin_rlm+pin_value | close | pin $1-2k | 45-54 | 45.5 | -1.9 | -9.5 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 154-170 | 47.5 | 3.0 | 7.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 184-216 | 46.0 | 2.7 | 6.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-45 | 48.9 | -0.4 | -7.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 221-241 | 47.8 | -0.5 | -5.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 218-237 | 47.9 | 3.5 | 5.1 |  |
| follow_move+money_level | close | pin $1-2k | 468-403 | 53.7 | -0.4 | -5.7 |  |
| money_level+rlm_ratio | close | pin $1-2k | 82-70 | 53.9 | 6.6 | 4.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 520-536 | 49.2 | -2.2 | -9.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-24 | 40.0 | -2.8 | -13.3 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 232-310 | 42.8 | -0.7 | -4.8 |  |
| money_level+money_moving | close | pin $1-2k | 525-538 | 49.4 | -2.3 | -9.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 178-139 | 56.2 | -1.5 | -5.0 |  |
| money_level+pin_value | close | pin $1-2k | 259-241 | 51.8 | 1.8 | -3.0 |  |
| money_level+pin_move | close | pin $1-2k | 391-360 | 52.1 | -0.6 | -4.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 139-171 | 44.8 | 1.4 | 5.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 153-189 | 44.7 | -0.1 | 1.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 82-113 | 42.1 | -0.6 | 6.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 110-146 | 43.0 | 0.7 | 5.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 137-176 | 43.8 | 0.7 | 2.6 |  |
| money_level+pin_rlm | close | pin $1-2k | 61-52 | 54.0 | 7.4 | 5.4 |  |
| follow_move+money_delta | close | pin $1-2k | 172-184 | 48.3 | 2.9 | 1.8 |  |
| money_delta+money_moving | close | pin $1-2k | 239-286 | 45.5 | 1.3 | -0.1 |  |
| money_delta+pin_move | close | pin $1-2k | 156-156 | 50.0 | 3.5 | 6.3 |  |
| money_delta+pin_rlm | close | pin $1-2k | 102-124 | 45.1 | 2.1 | 2.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 117-132 | 47.0 | 2.9 | 3.1 |  |
| money_delta+sharp_gap | close | pin $1-2k | 237-282 | 45.7 | 1.5 | 0.3 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 101-91 | 52.6 | 4.9 | 2.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-36 | 50.0 | 8.3 | 29.7 |  |
| money_delta+pin_value | close | pin $1-2k | 94-84 | 52.8 | 4.8 | 5.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 77-109 | 41.4 | -1.0 | -4.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-65 | 38.7 | -10.4 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 94-67 | 58.4 | 0.6 | -4.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 22-54 | 28.9 | -5.9 | -34.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 197-123 | 61.6 | -3.7 | -6.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 104-144 | 41.9 | -6.9 | -9.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 89-81 | 52.4 | -0.9 | -4.9 |  |
| consensus_gap+pin_value | close | pin $2k+ | 99-100 | 49.7 | 4.6 | 9.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-21 | 27.6 | -6.1 | -39.7 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 104-148 | 41.3 | -7.4 | -9.1 |  |
| follow_move+money_delta | close | pin $2k+ | 99-142 | 41.1 | 1.1 | -9.8 |  |
| follow_move+money_level | close | pin $2k+ | 388-257 | 60.2 | 0.3 | -2.9 |  |
| follow_move+money_moving | close | pin $2k+ | 315-360 | 46.7 | 0.5 | -6.7 |  |
| follow_move+pin_move | close | pin $2k+ | 431-411 | 51.2 | 2.2 | -0.1 |  |
| follow_move+pin_value | close | pin $2k+ | 91-78 | 53.8 | 5.5 | 7.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 123-192 | 39.0 | 3.0 | -8.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 309-362 | 46.1 | 0.0 | -7.3 |  |
| money_delta+money_level | close | pin $2k+ | 64-65 | 49.6 | 4.5 | -0.1 |  |
| money_delta+money_moving | close | pin $2k+ | 170-272 | 38.5 | 0.5 | -10.2 |  |
| money_delta+pin_move | close | pin $2k+ | 93-148 | 38.6 | -2.5 | -14.9 |  |
| money_delta+pin_value | close | pin $2k+ | 52-68 | 43.3 | -0.7 | -7.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 59-101 | 36.9 | 0.5 | -12.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 168-269 | 38.4 | 0.5 | -10.1 |  |
| money_level+money_moving | close | pin $2k+ | 464-436 | 51.6 | -1.7 | -6.2 |  |
| money_level+pin_move | close | pin $2k+ | 293-246 | 54.4 | -1.8 | -5.4 |  |
| money_level+pin_value | close | pin $2k+ | 140-139 | 50.2 | -0.2 | -7.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 42-42 | 50.0 | 4.8 | 0.1 |  |
| money_level+sharp_gap | close | pin $2k+ | 459-442 | 50.9 | -2.2 | -6.8 |  |
| money_moving+pin_move | close | pin $2k+ | 291-346 | 45.7 | -0.4 | -6.9 |  |
| money_moving+pin_value | close | pin $2k+ | 149-172 | 46.4 | -0.0 | -1.0 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 123-190 | 39.3 | 3.2 | -7.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 669-821 | 44.9 | -1.1 | -7.6 |  |
| pin_move+pin_value | close | pin $2k+ | 136-135 | 50.2 | 1.5 | -4.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 99-128 | 43.6 | 6.1 | 2.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 287-350 | 45.1 | -1.0 | -7.6 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 18-19 | 48.6 | 5.1 | -4.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 149-176 | 45.8 | -0.7 | -2.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 123-192 | 39.0 | 3.0 | -8.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-44 | 24.1 | -9.0 | -34.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-27 | 30.8 | -2.4 | -34.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 101-147 | 40.7 | 5.6 | -1.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 195-271 | 41.8 | 5.6 | -0.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 126-225 | 35.9 | 1.7 | -10.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 93-154 | 37.7 | 4.3 | -7.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 111-157 | 41.4 | 5.1 | -1.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 138-175 | 44.1 | 6.6 | 3.8 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 61-113 | 35.1 | 3.9 | -6.4 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 101-147 | 40.7 | 5.6 | -1.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 126-228 | 35.6 | 1.2 | -11.0 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 71-133 | 34.8 | 3.6 | -9.2 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 92-155 | 37.2 | 3.7 | -8.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 61-130 | 31.9 | -2.2 | -19.4 |  |
| money_level+pin_rlm | close | pin $2k+ | 41-29 | 58.6 | 14.6 | 16.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 25-34 | 42.4 | 2.1 | -1.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 56-94 | 37.3 | 1.7 | -12.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 19-26 | 42.2 | -1.2 | 4.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 77-75 | 50.7 | 0.7 | -2.7 |  |
| money_level+money_moving | close | pin limit <$1k | 175-179 | 49.4 | -0.6 | -5.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 174-169 | 50.7 | 0.7 | -3.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 318-308 | 50.8 | 1.0 | -0.2 |  |
| consensus_gap+money_level | close | pin limit <$1k | 58-56 | 50.9 | 0.6 | -5.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 40-32 | 55.6 | 6.3 | 11.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 80-68 | 54.1 | 4.5 | 4.9 |  |
| follow_move+money_moving | close | pin limit <$1k | 191-184 | 50.9 | 1.1 | -0.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 201-185 | 52.1 | 2.1 | 1.4 |  |
| money_level+pin_move | close | pin limit <$1k | 145-134 | 52.0 | 1.9 | -1.2 |  |
| money_level+pin_value | close | pin limit <$1k | 151-119 | 55.9 | 5.9 | 5.6 |  |
| pin_move+pin_value | close | pin limit <$1k | 131-92 | 58.7 | 8.8 | 13.5 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 45-25 | 64.3 | 14.5 | 20.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 52-47 | 52.5 | 3.3 | 4.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 53-48 | 52.5 | 3.2 | 3.8 |  |
| follow_move+money_level | close | pin limit <$1k | 163-151 | 51.9 | 1.6 | -1.8 |  |
| follow_move+pin_move | close | pin limit <$1k | 183-173 | 51.4 | 1.5 | 0.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 116-74 | 61.1 | 11.0 | 15.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 167-153 | 52.2 | 2.3 | 3.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 128-92 | 58.2 | 8.3 | 12.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 169-152 | 52.6 | 2.8 | 4.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 130-99 | 56.8 | 6.9 | 9.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 125-114 | 52.3 | 2.5 | 3.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 85-72 | 54.1 | 4.5 | 8.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 117-104 | 52.9 | 3.1 | 3.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 21-12 | 63.6 | 15.0 | 34.3 |  |
| money_delta+money_level | close | pin limit <$1k | 38-39 | 49.4 | -1.0 | -5.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 47-22 | 68.1 | 18.4 | 36.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 115-102 | 53.0 | 3.1 | 3.6 |  |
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
| pin_rlm+sharp_gap | close | pin limit <$1k | 99-73 | 57.6 | 8.0 | 19.8 |  |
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
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.9 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 72-94 | 43.4 | 7.0 | 14.6 | 0.35 |
| rlm_quiet | early | first seen late | 16-30 | 34.8 | -6.7 | -21.1 | 0.4 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.2 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -50.9 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-35 | 43.5 | -6.4 | -15.6 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.9 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.8 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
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
| follow_move | early | <1k bets | 1238-1098 | 53.0 | 2.6 | -1.7 | 0.07 |
| follow_move | early | first seen late | 177-145 | 55.0 | 2.9 | -5.4 | 0.25 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.1 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.7 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| rlm_ratio | early | first seen late | 12-20 | 37.5 | -2.7 | -12.1 | 0.79 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.3 | 25.9 | 0.46 |
| money_level | early | <1k bets | 282-187 | 60.1 | 1.1 | -5.7 | -0.22 |
| money_level | early | first seen late | 113-63 | 64.2 | 7.0 | 5.1 | 0.16 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | -0.2 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.7 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.8 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 234-200 | 53.9 | 4.7 | 3.7 | 0.12 |
| sharp_gap | early | first seen late | 83-85 | 49.4 | 2.1 | 3.4 | 0.41 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.3 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.7 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 164-149 | 52.4 | 2.4 | 3.3 | 0.3 |
| money_moving | early | first seen late | 67-39 | 63.2 | 13.3 | 18.3 | -0.09 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.7 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -0.9 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-62 | 48.3 | -1.5 | -8.6 | 0.1 |
| pin_value | early | first seen late | 37-40 | 48.1 | -0.1 | -9.5 | 0.14 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-37 | 55.4 | 5.4 | 5.1 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.7 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 598-621 | 49.1 | -2.4 | -10.4 | 0.48 |
| consensus_gap | early | first seen late | 84-105 | 44.4 | -4.5 | -13.3 | 0.21 |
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
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.9 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.9 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 96-77 | 55.5 | 1.3 | 1.5 | 0.95 |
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
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.4 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.2 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.3 | 7.8 | 1.52 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.2 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.0 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.1 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.2 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.1 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 24-18 | 57.1 | 20.8 | 90.8 | 0.96 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 12.0 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 16.0 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 13.9 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.6 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 26-16 | 61.9 | 1.5 | -6.5 | 0.44 |
| consensus_gap+money_moving | early | first seen late | 13-13 | 50.0 | 7.5 | 4.4 | 0.08 |
| consensus_gap+pin_value | early | first seen late | 18-23 | 43.9 | -2.7 | -18.2 | 0.46 |
| follow_move+rlm_quiet | early | first seen late | 16-30 | 34.8 | -6.7 | -21.1 | 0.4 |
| follow_move+rlm_ratio | early | first seen late | 12-20 | 37.5 | -2.7 | -12.1 | 0.79 |
| follow_move+sharp_gap | early | first seen late | 42-33 | 56.0 | 6.6 | 1.3 | 0.52 |
| money_level+money_moving | early | first seen late | 46-21 | 68.7 | 13.8 | 18.1 | -0.1 |
| money_level+pin_value | early | first seen late | 11-9 | 55.0 | 5.4 | 3.2 | 0.45 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 5-15 | 25.0 | -12.5 | -27.2 | 0.98 |
| rlm_quiet+sharp_gap | early | first seen late | 7-16 | 30.4 | -8.7 | -19.9 | 1.03 |
| rlm_ratio+sharp_gap | early | first seen late | 12-20 | 37.5 | -2.7 | -12.1 | 0.79 |
| money_level+sharp_gap | early | first seen late | 61-40 | 60.4 | 7.3 | 8.1 | 0.45 |
| money_moving+sharp_gap | early | first seen late | 40-25 | 61.5 | 14.5 | 24.0 | 0.17 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.7 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 6-4 | 60.0 | 16.9 | 57.2 | 0.54 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 6-3 | 66.7 | 24.3 | 76.0 | 0.71 |
| pin_value+sharp_gap | early | first seen late | 13-8 | 61.9 | 12.1 | 16.6 | 0.1 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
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
| follow_move+money_delta | early | first seen late | 4-0 | 100.0 | 50.9 | 91.4 | 0.25 |
| money_delta+rlm_quiet | early | first seen late | 2-0 | 100.0 | 50.9 | 89.2 | 0.5 |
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
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.5 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -5.0 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.5 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.5 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -2.1 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.2 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.5 | -23.3 | 0.99 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 7.8 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.6 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.7 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.5 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.9 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.9 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.9 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.4 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.5 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.5 | -22.1 | -0.62 |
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
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.2 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.6 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.0 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.4 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 19.1 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.2 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 4.0 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.5 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 28.0 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.6 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.9 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.5 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -25.9 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.1 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.2 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.6 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.5 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.1 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.7 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.0 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | -0.1 | -4.5 | 0.5 |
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
| rlm_quiet | close | 1-3k bets | 311-463 | 40.2 | -0.5 | -8.2 |  |
| rlm_quiet | close | 3k+ bets | 131-196 | 40.1 | -1.0 | -12.3 |  |
| rlm_quiet | close | <1k bets | 86-100 | 46.2 | 4.7 | 8.9 |  |
| rlm_quiet | close | pin $1-2k | 185-225 | 45.1 | 1.6 | -0.2 |  |
| rlm_quiet | close | pin $2k+ | 140-206 | 40.5 | 4.7 | 0.0 |  |
| rlm_quiet | close | pin limit <$1k | 88-77 | 53.3 | 3.7 | 7.0 |  |
| pin_move | close | 1-3k bets | 658-611 | 51.9 | 2.9 | 2.3 |  |
| pin_move | close | 3k+ bets | 268-308 | 46.5 | -3.6 | -9.8 |  |
| pin_move | close | <1k bets | 134-108 | 55.4 | 5.7 | 12.8 |  |
| pin_move | close | pin $1-2k | 497-466 | 51.6 | 1.8 | 2.1 |  |
| pin_move | close | pin $2k+ | 388-409 | 48.7 | 0.0 | -3.8 |  |
| pin_move | close | pin limit <$1k | 175-155 | 53.0 | 3.0 | 3.4 |  |
| money_delta | close | 1-3k bets | 355-441 | 44.6 | 1.0 | -6.9 |  |
| money_delta | close | 3k+ bets | 161-194 | 45.4 | 2.1 | -3.1 |  |
| money_delta | close | <1k bets | 71-84 | 45.8 | 2.7 | 14.1 |  |
| money_delta | close | pin $1-2k | 215-233 | 48.0 | 2.9 | 2.5 |  |
| money_delta | close | pin $2k+ | 153-224 | 40.6 | 0.9 | -7.7 |  |
| money_delta | close | pin limit <$1k | 91-70 | 56.5 | 6.6 | 8.4 |  |
| pin_rlm | close | 1-3k bets | 168-218 | 43.5 | 3.0 | -1.4 |  |
| pin_rlm | close | 3k+ bets | 65-99 | 39.6 | -0.7 | -10.9 |  |
| pin_rlm | close | <1k bets | 35-33 | 51.5 | 10.3 | 31.7 |  |
| pin_rlm | close | pin $1-2k | 123-148 | 45.4 | 2.5 | 5.4 |  |
| pin_rlm | close | pin $2k+ | 87-158 | 35.5 | 1.4 | -13.4 |  |
| pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.2 | 16.3 |  |
| follow_move | close | 1-3k bets | 1014-980 | 50.9 | 1.6 | -3.8 |  |
| follow_move | close | 3k+ bets | 385-428 | 47.4 | -2.9 | -10.8 |  |
| follow_move | close | <1k bets | 256-204 | 55.7 | 5.3 | 5.4 |  |
| follow_move | close | pin $1-2k | 552-530 | 51.0 | 1.5 | -1.5 |  |
| follow_move | close | pin $2k+ | 472-440 | 51.8 | 2.1 | -0.6 |  |
| follow_move | close | pin limit <$1k | 207-185 | 52.8 | 2.7 | 2.3 |  |
| rlm_ratio | close | 1-3k bets | 233-311 | 42.8 | 1.4 | -4.2 |  |
| rlm_ratio | close | 3k+ bets | 81-138 | 37.0 | -4.2 | -20.2 |  |
| rlm_ratio | close | <1k bets | 58-55 | 51.3 | 9.2 | 20.8 |  |
| rlm_ratio | close | pin $1-2k | 148-162 | 47.7 | 4.3 | 6.9 |  |
| rlm_ratio | close | pin $2k+ | 83-138 | 37.6 | 2.4 | -9.3 |  |
| rlm_ratio | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 10.5 |  |
| money_level | close | 1-3k bets | 1340-987 | 57.6 | 1.7 | -3.8 |  |
| money_level | close | 3k+ bets | 519-442 | 54.0 | -1.6 | -6.6 |  |
| money_level | close | <1k bets | 311-219 | 58.7 | 2.1 | -4.7 |  |
| money_level | close | pin $1-2k | 651-593 | 52.3 | -1.5 | -7.9 |  |
| money_level | close | pin $2k+ | 610-458 | 57.1 | -1.3 | -5.2 |  |
| money_level | close | pin limit <$1k | 227-223 | 50.4 | 0.1 | -4.6 |  |
| sharp_gap | close | 1-3k bets | 1069-1149 | 48.2 | -0.1 | -7.6 |  |
| sharp_gap | close | 3k+ bets | 403-526 | 43.4 | -4.0 | -13.8 |  |
| sharp_gap | close | <1k bets | 261-234 | 52.7 | 3.7 | 2.3 |  |
| sharp_gap | close | pin $1-2k | 553-634 | 46.6 | -1.2 | -5.8 |  |
| sharp_gap | close | pin $2k+ | 451-577 | 43.9 | -2.1 | -10.3 |  |
| sharp_gap | close | pin limit <$1k | 224-203 | 52.5 | 2.5 | 1.7 |  |
| money_moving | close | 1-3k bets | 1073-1150 | 48.3 | -0.0 | -7.4 |  |
| money_moving | close | 3k+ bets | 411-522 | 44.1 | -4.0 | -14.0 |  |
| money_moving | close | <1k bets | 255-234 | 52.1 | 3.3 | 2.3 |  |
| money_moving | close | pin $1-2k | 561-630 | 47.1 | -1.0 | -5.3 |  |
| money_moving | close | pin $2k+ | 461-569 | 44.8 | -1.3 | -9.0 |  |
| money_moving | close | pin limit <$1k | 222-209 | 51.5 | 1.6 | 0.1 |  |
| pin_value | close | 1-3k bets | 470-403 | 53.8 | 4.8 | 4.3 |  |
| pin_value | close | 3k+ bets | 158-186 | 45.9 | -3.7 | -11.8 |  |
| pin_value | close | <1k bets | 102-80 | 56.0 | 7.0 | 12.7 |  |
| pin_value | close | pin $1-2k | 349-326 | 51.7 | 2.5 | -0.4 |  |
| pin_value | close | pin $2k+ | 205-206 | 49.9 | 1.5 | 0.7 |  |
| pin_value | close | pin limit <$1k | 178-138 | 56.3 | 6.3 | 6.8 |  |
| book_lag | close | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 |  |
| consensus_gap | close | 1-3k bets | 364-302 | 54.7 | 1.3 | -7.9 |  |
| consensus_gap | close | 3k+ bets | 171-133 | 56.2 | 0.6 | -0.9 |  |
| consensus_gap | close | <1k bets | 79-83 | 48.8 | -4.4 | -10.9 |  |
| consensus_gap | close | pin $1-2k | 174-139 | 55.6 | 1.6 | 4.9 |  |
| consensus_gap | close | pin $2k+ | 205-139 | 59.6 | 1.3 | 3.0 |  |
| consensus_gap | close | pin limit <$1k | 53-46 | 53.5 | 3.9 | 1.5 |  |
| follow_move+pin_move | close | 1-3k bets | 480-452 | 51.5 | 2.7 | 1.7 |  |
| money_delta+money_moving | close | 1-3k bets | 267-364 | 42.3 | -0.0 | -9.4 |  |
| money_delta+sharp_gap | close | 1-3k bets | 266-362 | 42.4 | 0.0 | -9.2 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1044-1125 | 48.1 | -0.1 | -7.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 255-133 | 65.7 | 4.2 | 0.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 311-463 | 40.2 | -0.5 | -8.2 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 161-190 | 45.9 | 3.8 | 3.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 104-89 | 53.9 | 1.7 | -5.9 |  |
| follow_move+money_level | close | 1-3k bets | 557-395 | 58.5 | 2.7 | -1.9 |  |
| money_level+money_moving | close | 1-3k bets | 702-588 | 54.4 | 1.1 | -4.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 700-589 | 54.3 | 1.0 | -5.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 151-141 | 51.7 | 0.3 | -8.8 |  |
| consensus_gap+pin_move | close | 1-3k bets | 89-64 | 58.2 | 6.3 | 11.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 116-97 | 54.5 | 6.6 | 6.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 153-141 | 52.0 | 0.7 | -8.4 |  |
| follow_move+money_moving | close | 1-3k bets | 518-549 | 48.5 | 0.9 | -4.0 |  |
| follow_move+pin_value | close | 1-3k bets | 175-126 | 58.1 | 8.3 | 13.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 525-555 | 48.6 | 0.9 | -4.3 |  |
| money_level+pin_move | close | 1-3k bets | 333-273 | 55.0 | 1.8 | -0.1 |  |
| money_level+pin_value | close | 1-3k bets | 243-196 | 55.4 | 5.1 | 3.6 |  |
| money_moving+pin_move | close | 1-3k bets | 362-352 | 50.7 | 3.4 | 3.2 |  |
| money_moving+pin_value | close | 1-3k bets | 214-188 | 53.2 | 4.9 | 4.0 |  |
| pin_move+pin_value | close | 1-3k bets | 215-174 | 55.3 | 5.4 | 4.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 359-356 | 50.2 | 2.9 | 2.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 216-194 | 52.7 | 4.3 | 2.8 |  |
| follow_move+money_delta | close | 1-3k bets | 185-223 | 45.3 | 2.1 | -5.3 |  |
| money_delta+pin_move | close | 1-3k bets | 135-131 | 50.8 | 6.5 | 3.2 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 99-152 | 39.4 | -0.4 | -12.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 233-311 | 42.8 | 1.4 | -4.2 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 170-250 | 40.5 | 0.6 | -4.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 230-304 | 43.1 | 1.6 | -3.5 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 134-221 | 37.7 | -1.1 | -7.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 169-254 | 40.0 | -0.0 | -6.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 233-311 | 42.8 | 1.4 | -4.2 |  |
| money_delta+money_level | close | 1-3k bets | 96-93 | 50.8 | 2.9 | -1.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 18-39 | 31.6 | -5.8 | -36.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 21-23 | 47.7 | 9.0 | -3.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 120-171 | 41.2 | 0.1 | -10.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 16-21 | 43.2 | 4.3 | -8.8 |  |
| money_level+pin_rlm | close | 1-3k bets | 50-34 | 59.5 | 12.1 | 15.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 167-213 | 43.9 | 3.3 | -0.4 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 168-218 | 43.5 | 3.0 | -1.4 |  |
| money_level+rlm_ratio | close | 1-3k bets | 78-70 | 52.7 | 6.1 | 2.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 31-34 | 47.7 | 7.4 | 0.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 138-161 | 46.2 | 4.9 | 5.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 85-122 | 41.1 | 1.1 | -12.9 |  |
| pin_move+pin_rlm | close | 1-3k bets | 163-172 | 48.7 | 6.3 | 9.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 144-149 | 49.1 | 6.1 | 9.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 82-121 | 40.4 | 1.8 | 1.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 138-161 | 46.2 | 4.9 | 5.4 |  |
| money_delta+pin_value | close | 1-3k bets | 76-59 | 56.3 | 9.7 | 14.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 44-42 | 51.2 | 3.0 | 9.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 41-31 | 56.9 | 8.6 | 8.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 42-42 | 50.0 | 4.7 | -3.8 |  |
| money_level+money_moving | close | 3k+ bets | 247-266 | 48.1 | -5.1 | -13.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 236-264 | 47.2 | -5.4 | -13.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 388-504 | 43.5 | -4.1 | -14.0 |  |
| follow_move+money_delta | close | 3k+ bets | 65-103 | 38.7 | -4.2 | -16.9 |  |
| follow_move+money_level | close | 3k+ bets | 201-188 | 51.7 | -5.3 | -12.9 |  |
| follow_move+money_moving | close | 3k+ bets | 188-260 | 42.0 | -6.4 | -19.4 |  |
| follow_move+pin_move | close | 3k+ bets | 205-218 | 48.5 | -1.7 | -5.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 56-72 | 43.8 | 2.7 | -3.7 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 81-138 | 37.0 | -4.2 | -20.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 184-264 | 41.1 | -6.6 | -19.6 |  |
| money_delta+money_level | close | 3k+ bets | 33-50 | 39.8 | -6.2 | -21.3 |  |
| money_delta+money_moving | close | 3k+ bets | 119-159 | 42.8 | 0.3 | -6.0 |  |
| money_delta+pin_move | close | 3k+ bets | 50-67 | 42.7 | -2.4 | -5.8 |  |
| money_delta+pin_rlm | close | 3k+ bets | 37-51 | 42.0 | 1.8 | 0.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 41-69 | 37.3 | -3.6 | -15.8 |  |
| money_delta+sharp_gap | close | 3k+ bets | 117-155 | 43.0 | 0.7 | -5.3 |  |
| money_level+pin_move | close | 3k+ bets | 129-135 | 48.9 | -6.1 | -14.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -5.2 | -24.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 15-30 | 33.3 | -13.0 | -35.9 |  |
| money_moving+pin_move | close | 3k+ bets | 129-180 | 41.7 | -6.9 | -16.7 |  |
| money_moving+pin_rlm | close | 3k+ bets | 62-92 | 40.3 | -0.0 | -9.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 77-132 | 36.8 | -4.5 | -20.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 61-79 | 43.6 | 1.0 | -3.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 53-68 | 43.8 | 1.2 | -5.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 126-186 | 40.4 | -7.8 | -18.3 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 56-72 | 43.8 | 2.7 | -3.7 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 65-99 | 39.6 | -0.7 | -10.9 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 81-138 | 37.0 | -4.2 | -20.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 116-78 | 59.8 | -2.0 | -4.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 76-73 | 51.0 | -2.0 | -2.5 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 72-74 | 49.3 | -2.2 | -3.6 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 131-196 | 40.1 | -1.0 | -12.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 77-94 | 45.0 | 3.0 | -0.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 45-63 | 41.7 | 1.8 | -6.0 |  |
| money_level+pin_value | close | 3k+ bets | 74-95 | 43.8 | -6.8 | -17.9 |  |
| money_moving+pin_value | close | 3k+ bets | 71-99 | 41.8 | -7.3 | -17.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 72-101 | 41.6 | -7.5 | -17.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 69-50 | 58.0 | -0.4 | -3.4 |  |
| consensus_gap+pin_value | close | 3k+ bets | 51-47 | 52.0 | 2.5 | 4.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 69-118 | 36.9 | -4.1 | -19.9 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 71-122 | 36.8 | -3.8 | -19.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-54 | 41.9 | 2.9 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-100 | 36.7 | -2.5 | -17.8 |  |
| pin_move+pin_value | close | 3k+ bets | 79-92 | 46.2 | -3.6 | -12.8 |  |
| follow_move+pin_value | close | 3k+ bets | 55-63 | 46.6 | -3.2 | -11.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 24-16 | 60.0 | 19.9 | 37.4 |  |
| consensus_gap+pin_move | close | 3k+ bets | 52-44 | 54.2 | -2.3 | -5.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 14-17 | 45.2 | 3.8 | -12.7 |  |
| money_delta+pin_value | close | 3k+ bets | 32-37 | 46.4 | -1.5 | -6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | -4.5 | -16.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-12 | 40.0 | -2.3 | -24.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-9 | 52.6 | 12.0 | 3.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 18-17 | 51.4 | 3.3 | -2.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 0.7 | -8.1 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 |  |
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
| follow_move+pin_rlm | close | <1k bets | 29-24 | 54.7 | 13.3 | 47.5 |  |
| follow_move+pin_value | close | <1k bets | 40-18 | 69.0 | 19.4 | 32.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 58-55 | 51.3 | 9.2 | 20.8 |  |
| money_delta+money_moving | close | <1k bets | 52-69 | 43.0 | 1.3 | 15.8 |  |
| money_delta+pin_move | close | <1k bets | 15-21 | 41.7 | -3.2 | 16.1 |  |
| money_delta+pin_rlm | close | <1k bets | 12-20 | 37.5 | -3.8 | 12.8 |  |
| money_delta+pin_value | close | <1k bets | 15-5 | 75.0 | 27.6 | 78.4 |  |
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
| pin_rlm+rlm_ratio | close | <1k bets | 29-24 | 54.7 | 13.3 | 47.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 35-33 | 51.5 | 10.3 | 31.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-6 | 70.0 | 21.1 | 37.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 26.8 | 49.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 44-40 | 52.4 | 12.1 | 30.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 58-55 | 51.3 | 9.2 | 20.8 |  |
| consensus_gap+follow_move | close | <1k bets | 30-10 | 75.0 | 14.2 | 19.1 |  |
| consensus_gap+pin_move | close | <1k bets | 14-10 | 58.3 | 2.1 | 4.1 |  |
| follow_move+money_level | close | <1k bets | 137-66 | 67.5 | 9.4 | 8.1 |  |
| money_delta+money_level | close | <1k bets | 10-15 | 40.0 | -7.2 | -21.0 |  |
| money_level+pin_rlm | close | <1k bets | 8-9 | 47.1 | -0.8 | -10.9 |  |
| money_level+rlm_ratio | close | <1k bets | 12-11 | 52.2 | 5.5 | 0.4 |  |
| consensus_gap+money_delta | close | <1k bets | 8-8 | 50.0 | 8.6 | 67.1 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.3 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.6 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 159-191 | 45.4 | 1.4 | 0.4 |  |
| money_delta+sharp_gap | close | pin $1-2k | 157-189 | 45.4 | 1.4 | 0.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 539-613 | 46.8 | -1.1 | -5.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 68-40 | 63.0 | 7.2 | 9.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 113-82 | 57.9 | -0.4 | -4.6 |  |
| consensus_gap+money_moving | close | pin $1-2k | 66-65 | 50.4 | -0.6 | 6.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 66-49 | 57.4 | 3.6 | 7.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 80-77 | 51.0 | 2.4 | 3.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 64-65 | 49.6 | -0.5 | 7.3 |  |
| follow_move+money_level | close | pin $1-2k | 287-232 | 55.3 | 1.4 | -2.7 |  |
| follow_move+money_moving | close | pin $1-2k | 301-305 | 49.7 | 1.7 | 0.7 |  |
| follow_move+pin_move | close | pin $1-2k | 359-352 | 50.5 | 1.0 | 0.4 |  |
| follow_move+pin_value | close | pin $1-2k | 133-110 | 54.7 | 4.7 | 3.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 301-310 | 49.3 | 1.5 | -0.0 |  |
| money_level+money_moving | close | pin $1-2k | 326-340 | 48.9 | -2.6 | -10.2 |  |
| money_level+pin_move | close | pin $1-2k | 248-223 | 52.7 | 0.1 | -3.5 |  |
| money_level+pin_value | close | pin $1-2k | 183-163 | 52.9 | 2.8 | -0.9 |  |
| money_level+sharp_gap | close | pin $1-2k | 320-342 | 48.3 | -2.9 | -10.8 |  |
| money_moving+pin_move | close | pin $1-2k | 255-263 | 49.2 | 0.7 | 2.0 |  |
| money_moving+pin_value | close | pin $1-2k | 152-145 | 51.2 | 2.5 | 1.0 |  |
| pin_move+pin_value | close | pin $1-2k | 166-144 | 53.5 | 3.4 | 1.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 255-270 | 48.6 | 0.4 | 0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 154-146 | 51.3 | 2.7 | 1.2 |  |
| follow_move+money_delta | close | pin $1-2k | 117-125 | 48.3 | 3.4 | 2.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 185-225 | 45.1 | 1.6 | -0.2 |  |
| money_delta+pin_move | close | pin $1-2k | 97-91 | 51.6 | 5.7 | 9.9 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 65-83 | 43.9 | 1.6 | 0.6 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 119-140 | 45.9 | 1.4 | 4.5 |  |
| follow_move+pin_rlm | close | pin $1-2k | 105-118 | 47.1 | 3.3 | 9.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 148-162 | 47.7 | 4.3 | 6.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 120-123 | 49.4 | 4.7 | 13.9 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 108-109 | 49.8 | 4.6 | 13.7 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 67-86 | 43.8 | 1.7 | 11.6 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 105-118 | 47.1 | 3.3 | 9.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 123-148 | 45.4 | 2.5 | 5.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 90-113 | 44.3 | 2.4 | 8.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 113-134 | 45.7 | 2.9 | 6.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 148-162 | 47.7 | 4.3 | 6.9 |  |
| money_delta+money_level | close | pin $1-2k | 59-53 | 52.7 | 5.1 | 1.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 65-81 | 44.5 | 1.9 | 0.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 75-90 | 45.5 | 2.4 | 2.0 |  |
| money_level+pin_rlm | close | pin $1-2k | 32-28 | 53.3 | 6.9 | 3.4 |  |
| money_level+rlm_ratio | close | pin $1-2k | 42-36 | 53.8 | 7.7 | 3.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 121-140 | 46.4 | 3.0 | 7.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 146-154 | 48.7 | 4.9 | 9.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 116-130 | 47.2 | 4.0 | 9.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-13 | 50.0 | 6.8 | -3.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-42 | 44.0 | -4.9 | -15.6 |  |
| money_delta+pin_value | close | pin $1-2k | 55-41 | 57.3 | 9.7 | 18.4 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-10 | 65.5 | 22.8 | 85.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-5 | 66.7 | 22.6 | 30.4 |  |
| pin_rlm+pin_value | close | pin $1-2k | 30-29 | 50.8 | 4.2 | -1.3 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-24 | 51.0 | 2.2 | -2.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-7 | 56.2 | 13.2 | 15.1 |  |
| follow_move+pin_move | close | pin $2k+ | 297-284 | 51.1 | 2.5 | 1.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 142-75 | 65.4 | -1.1 | -0.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 140-206 | 40.5 | 4.7 | 0.0 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 102-132 | 43.6 | 6.8 | 5.2 |  |
| money_level+money_moving | close | pin $2k+ | 312-299 | 51.1 | -2.4 | -6.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 307-304 | 50.2 | -3.1 | -7.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 447-564 | 44.2 | -1.7 | -9.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 65-54 | 54.6 | 7.2 | 11.1 |  |
| follow_move+money_level | close | pin $2k+ | 248-168 | 59.6 | -0.4 | -3.2 |  |
| follow_move+money_moving | close | pin $2k+ | 205-253 | 44.8 | -0.6 | -8.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 198-254 | 43.8 | -1.4 | -9.6 |  |
| money_level+pin_move | close | pin $2k+ | 192-154 | 55.5 | -1.3 | -4.3 |  |
| money_moving+pin_move | close | pin $2k+ | 194-233 | 45.4 | -0.3 | -6.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 190-236 | 44.6 | -1.1 | -7.8 |  |
| money_delta+money_level | close | pin $2k+ | 39-43 | 47.6 | 1.7 | -4.5 |  |
| money_delta+money_moving | close | pin $2k+ | 113-187 | 37.7 | 0.1 | -9.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 113-185 | 37.9 | 0.3 | -9.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 73-81 | 47.4 | -5.1 | -8.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 71-82 | 46.4 | -5.6 | -8.6 |  |
| money_level+pin_value | close | pin $2k+ | 85-88 | 49.1 | -1.5 | -8.8 |  |
| money_moving+pin_value | close | pin $2k+ | 93-108 | 46.3 | -1.0 | -5.4 |  |
| pin_value+sharp_gap | close | pin $2k+ | 93-111 | 45.6 | -1.9 | -6.8 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-22 | 31.2 | -5.4 | -35.1 |  |
| money_level+pin_rlm | close | pin $2k+ | 26-19 | 57.8 | 12.6 | 11.3 |  |
| money_moving+pin_rlm | close | pin $2k+ | 87-155 | 36.0 | 2.0 | -12.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 87-158 | 35.5 | 1.4 | -13.4 |  |
| follow_move+money_delta | close | pin $2k+ | 68-102 | 40.0 | 1.0 | -10.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 83-138 | 37.6 | 2.4 | -9.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 40-76 | 34.5 | -0.9 | -15.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 83-137 | 37.7 | 2.6 | -8.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 83-138 | 37.6 | 2.4 | -9.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 28-29 | 49.1 | 4.5 | -4.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 67-39 | 63.2 | 2.1 | 2.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 65-47 | 58.0 | 2.3 | 3.6 |  |
| follow_move+pin_value | close | pin $2k+ | 58-47 | 55.2 | 6.3 | 13.7 |  |
| pin_move+pin_value | close | pin $2k+ | 90-90 | 50.0 | 0.8 | -6.0 |  |
| follow_move+pin_rlm | close | pin $2k+ | 73-104 | 41.2 | 7.0 | 1.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 73-104 | 41.2 | 7.0 | 1.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-19 | 44.1 | -1.4 | 13.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 65-116 | 35.9 | 3.3 | -8.4 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 64-116 | 35.6 | 2.6 | -9.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 40-72 | 35.7 | 1.2 | -12.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 49-99 | 33.1 | 2.5 | -9.7 |  |
| money_delta+pin_move | close | pin $2k+ | 62-98 | 38.8 | -1.8 | -11.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 40-90 | 30.8 | -2.9 | -21.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 79-109 | 42.0 | 6.1 | 0.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 71-90 | 44.1 | 7.5 | 4.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 47-84 | 35.9 | 5.0 | -2.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-26 | 36.6 | -0.5 | -12.0 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-14 | 36.4 | -0.7 | -22.0 |  |
| money_delta+pin_value | close | pin $2k+ | 34-46 | 42.5 | -2.2 | -4.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-8 | 50.0 | 13.9 | 9.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 14-12 | 53.8 | 9.7 | 4.1 |  |
| pin_rlm+pin_value | close | pin $2k+ | 19-21 | 47.5 | 5.2 | -8.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 26-15 | 63.4 | 13.9 | 20.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 29-31 | 48.3 | -1.8 | -9.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 29-30 | 49.2 | -0.1 | -6.5 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 43-37 | 53.8 | 4.0 | 1.6 |  |
| follow_move+money_level | close | pin limit <$1k | 108-97 | 52.7 | 2.2 | -0.6 |  |
| follow_move+money_moving | close | pin limit <$1k | 124-110 | 53.0 | 3.0 | 4.4 |  |
| follow_move+pin_value | close | pin limit <$1k | 79-51 | 60.8 | 10.5 | 15.3 |  |
| money_level+money_moving | close | pin limit <$1k | 105-102 | 50.7 | 0.5 | -3.6 |  |
| money_level+pin_value | close | pin limit <$1k | 104-86 | 54.7 | 4.5 | 3.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 91-67 | 57.6 | 7.6 | 9.3 |  |
| follow_move+pin_move | close | pin limit <$1k | 122-113 | 51.9 | 1.9 | 2.3 |  |
| money_level+pin_move | close | pin limit <$1k | 94-86 | 52.2 | 1.9 | -0.9 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 212-195 | 52.1 | 2.2 | 1.3 |  |
| pin_move+pin_value | close | pin limit <$1k | 89-67 | 57.1 | 6.9 | 8.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 88-77 | 53.3 | 3.7 | 7.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 107-91 | 54.0 | 4.1 | 6.9 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-6 | 70.0 | 21.1 | 33.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 24-22 | 52.2 | 2.6 | -1.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.4 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.7 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.7 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 28-30 | 48.3 | -1.0 | -8.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 46-38 | 54.8 | 4.8 | 5.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 45-35 | 56.2 | 6.7 | 17.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 10.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 129-112 | 53.5 | 3.5 | 5.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 74-59 | 55.6 | 5.7 | 6.8 |  |
| money_delta+pin_move | close | pin limit <$1k | 41-30 | 57.7 | 7.8 | 10.9 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 29-22 | 56.9 | 7.0 | 9.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 31-18 | 63.3 | 13.8 | 22.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.6 | 3.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 73-59 | 55.3 | 5.4 | 6.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 56-43 | 56.6 | 6.9 | 15.9 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 57-43 | 57.0 | 7.6 | 16.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 70-58 | 54.7 | 5.0 | 10.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.2 | 16.3 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 51-39 | 56.7 | 7.3 | 17.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 46-38 | 54.8 | 5.2 | 13.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 105-90 | 53.8 | 3.9 | 6.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 30-19 | 61.2 | 12.3 | 32.5 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 45-35 | 56.2 | 6.7 | 17.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 58-44 | 56.9 | 7.2 | 16.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 52-39 | 57.1 | 7.8 | 17.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 59-46 | 56.2 | 6.7 | 14.9 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 10.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 34-14 | 70.8 | 20.9 | 35.0 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 29-11 | 72.5 | 22.6 | 38.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 15.9 | 25.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 91-71 | 56.2 | 6.2 | 6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 104-98 | 51.5 | 1.1 | -2.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 21-13 | 61.8 | 11.9 | 17.9 |  |
| money_delta+money_level | close | pin limit <$1k | 13-20 | 39.4 | -11.2 | -24.6 |  |
| money_level+pin_rlm | close | pin limit <$1k | 11-13 | 45.8 | -5.0 | -12.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 17-19 | 47.2 | -3.3 | -9.8 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.3 | 8.8 | 0.33 |
| rlm_quiet | early | first seen late | 8-13 | 38.1 | -6.4 | -27.5 | 1.26 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.7 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-30 | 44.4 | -6.7 | -13.8 | 0.13 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.2 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -20.2 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.0 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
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
| follow_move | early | <1k bets | 939-842 | 52.7 | 2.8 | -0.5 | 0.04 |
| follow_move | early | first seen late | 56-43 | 56.6 | 6.5 | -1.9 | 0.53 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.6 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.1 | 49.5 | 0.28 |
| rlm_ratio | early | first seen late | 5-12 | 29.4 | -9.8 | -44.0 | 1.78 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.9 | 29.9 | 0.29 |
| money_level | early | <1k bets | 185-118 | 61.1 | 2.2 | -3.5 | -0.09 |
| money_level | early | first seen late | 38-21 | 64.4 | 9.3 | 9.8 | -0.3 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -6.3 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.1 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 149-125 | 54.4 | 4.6 | 6.9 | 0.1 |
| sharp_gap | early | first seen late | 23-37 | 38.3 | -6.0 | -23.1 | 0.39 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -17.0 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.7 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 108-92 | 54.0 | 5.0 | 12.5 | 0.35 |
| money_moving | early | first seen late | 21-13 | 61.8 | 13.8 | 22.5 | 0.18 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-44 | 45.7 | -4.4 | -13.6 | 0.18 |
| pin_value | early | first seen late | 7-9 | 43.8 | -5.8 | -18.1 | -0.06 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.2 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-27 | 53.4 | 3.4 | 1.4 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.0 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 459-441 | 51.0 | -1.7 | -8.6 | 0.52 |
| consensus_gap | early | first seen late | 33-33 | 50.0 | -3.5 | -18.9 | -0.07 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.1 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 5.9 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.1 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 13.0 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.4 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.5 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 40.9 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.5 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.9 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 30.0 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.6 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.6 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.0 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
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
| consensus_gap+follow_move | early | <1k bets | 78-52 | 60.0 | 4.5 | 9.1 | 0.99 |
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
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.4 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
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
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.8 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.4 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 8-13 | 38.1 | -6.4 | -27.5 | 1.26 |
| money_level+money_moving | early | first seen late | 12-7 | 63.2 | 12.3 | 24.8 | 0.13 |
| money_level+sharp_gap | early | first seen late | 16-15 | 51.6 | 2.2 | 3.5 | 0.06 |
| money_moving+sharp_gap | early | first seen late | 11-9 | 55.0 | 12.1 | 25.6 | 0.35 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.2 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 4-3 | 57.1 | 7.7 | 6.6 | -0.29 |
| follow_move+sharp_gap | early | first seen late | 14-16 | 46.7 | 1.0 | -17.0 | 1.04 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.1 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.4 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.9 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 1-2 | 33.3 | -16.6 | -36.4 | -1.0 |
| pin_value+sharp_gap | early | first seen late | 3-2 | 60.0 | 10.7 | 11.0 | 0.2 |
| rlm_quiet+sharp_gap | early | first seen late | 4-10 | 28.6 | -11.7 | -45.7 | 1.96 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.4 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 2-4 | 33.3 | -12.3 | -48.7 | -0.03 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.4 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 4-5 | 44.4 | 2.7 | -17.1 | 0.5 |
| follow_move+money_level | early | first seen late | 18-7 | 72.0 | 15.4 | 12.9 | 0.55 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 19.1 | 102.2 | 0.08 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 4-1 | 80.0 | 39.5 | 141.2 | 0.28 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -0.9 | -33.3 | -1.9 |
| consensus_gap+follow_move | early | first seen late | 9-6 | 60.0 | 2.7 | -2.9 | 1.33 |
| consensus_gap+money_level | early | first seen late | 11-3 | 78.6 | 17.5 | 18.3 | -0.71 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.7 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 4-5 | 44.4 | -4.5 | -18.0 | 0.56 |
| follow_move+money_moving | early | first seen late | 9-3 | 75.0 | 23.5 | 20.0 | 0.85 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 17.9 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 3-1 | 75.0 | 25.9 | 38.8 | 0.25 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.0 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.0 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | 1.33 |
| follow_move+rlm_ratio | early | first seen late | 5-12 | 29.4 | -9.8 | -44.0 | 1.78 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.6 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 5-12 | 29.4 | -9.8 | -44.0 | 1.78 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 97.6 | 0.5 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.3 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 2-3 | 40.0 | 4.0 | -22.5 | 2.1 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 2-1 | 66.7 | 9.2 | 26.5 | 1.97 |
| rlm_quiet+rlm_ratio | early | first seen late | 3-9 | 25.0 | -13.6 | -52.9 | 2.21 |
| money_moving+rlm_quiet | early | first seen late | 1-1 | 50.0 | 11.4 | -6.2 | 3.9 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 50.1 | 95.2 | 1.0 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.7 | -2.2 | -0.09 |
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
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.8 | 5.9 | 0.4 |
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
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.6 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-3 | 70.0 | 18.1 | 22.3 | 0.01 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.5 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-9 | 57.1 | 8.4 | 8.0 | 0.31 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.7 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.3 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.6 | 16.9 | 0.31 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.5 | 26.1 | 0.11 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.1 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 34.7 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.6 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.7 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.7 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.6 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.6 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.8 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.4 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.1 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.0 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.4 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.4 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.4 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.4 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.4 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.4 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.8 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.4 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
