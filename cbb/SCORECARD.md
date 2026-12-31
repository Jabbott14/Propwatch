# CBB scorecard

Generated 2026-12-31 07:27 UTC. 2123 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1424 on or after it (forward).**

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
sample ran **48.2% favourites** (n=2120) and **50.1% overs** (n=2123) and **72.9% moneyline favourites** (n=1883).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1424 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-78 | 40.0 | 37.2 | 2.8 | +8.83 | 6.8 | 0.33 | 40.0 | no edge shown yet |
| pin_move | both | 24-38 | 38.7 | 51.0 | -12.3 | -15.43 | -24.9 | 0.32 | 45.2 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.1 | 3.1 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1139-1028 | 52.6 | 49.8 | 2.8 | -25.4 | -1.2 | 0.03 | 37.9 | no edge shown yet |
| rlm_ratio | both | 28-33 | 45.9 | 36.6 | 9.3 | +28.17 | 46.2 | 0.26 | 45.9 | no edge shown yet |
| money_level | both | 199-123 | 61.8 | 58.8 | 3.0 | -4.61 | -1.4 | -0.06 | 38.2 | no edge shown yet |
| sharp_gap | both | 157-135 | 53.8 | 49.7 | 4.1 | +16.0 | 5.5 | 0.12 | 40.1 | no edge shown yet |
| money_moving | both | 115-99 | 53.7 | 49.4 | 4.4 | +22.98 | 10.7 | 0.36 | 43.9 | no edge shown yet |
| pin_value | both | 40-48 | 45.5 | 50.2 | -4.7 | -12.35 | -14.0 | 0.21 | 38.6 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 550-518 | 51.5 | 52.8 | -1.3 | -75.38 | -7.1 | 0.53 | 47.9 | DROP: below break-even |
| follow_move+money_level | both | 91-36 | 71.7 | 59.0 | 12.7 | +16.49 | 13.0 | 0.25 | 42.5 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 79-57 | 58.1 | 48.3 | 9.8 | +31.22 | 23.0 | 0.33 | 42.6 | no edge shown yet |
| money_level+sharp_gap | both | 113-68 | 62.4 | 56.4 | 6.0 | +2.74 | 1.5 | 0.04 | 38.7 | no edge shown yet |
| follow_move+money_moving | both | 53-41 | 56.4 | 47.9 | 8.5 | +30.37 | 32.3 | 0.6 | 45.7 | no edge shown yet |
| money_level+money_moving | both | 70-42 | 62.5 | 55.6 | 6.9 | +7.62 | 6.8 | 0.39 | 45.5 | no edge shown yet |
| consensus_gap+money_level | both | 53-34 | 60.9 | 64.1 | -3.2 | -10.27 | -11.8 | -0.01 | 37.9 | no edge shown yet |
| follow_move+rlm_quiet | both | 52-78 | 40.0 | 37.2 | 2.8 | +8.83 | 6.8 | 0.33 | 40.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 28-33 | 45.9 | 36.6 | 9.3 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-23 | 45.2 | 34.8 | 10.5 | +24.87 | 59.2 | -0.04 | 40.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-30 | 44.4 | 36.9 | 7.6 | +22.64 | 41.9 | 0.2 | 40.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 28-33 | 45.9 | 36.6 | 9.3 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 88-53 | 62.4 | 55.9 | 6.5 | +16.53 | 11.7 | 0.93 | 54.6 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 38.6 | 6.4 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 17-14 | 54.8 | 34.6 | 20.2 | +32.43 | 104.6 | 1.14 | 58.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 72-58 | 55.4 | 47.2 | 8.2 | +34.01 | 26.2 | 0.49 | 48.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 22-15 | 59.5 | 54.3 | 5.2 | +6.99 | 18.9 | 1.22 | 59.5 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-28 | 54.1 | 57.0 | -2.9 | -3.33 | -5.5 | 0.06 | 39.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 39.4 | 1.7 | +1.43 | 8.4 | 1.09 | 64.7 | keep collecting (17/30) |
| follow_move+pin_move | both | 11-18 | 37.9 | 49.2 | -11.2 | -7.02 | -24.2 | 0.17 | 41.4 | keep collecting (29/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 38.9 | 11.1 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 38.5 | -13.5 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.1 | 3.1 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 35.7 | 1.8 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 35.3 | 0.4 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.2 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.7 | 3.3 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-15 | 53.1 | 49.0 | 4.2 | -0.08 | -0.2 | 0.39 | 34.4 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.3 | -15.9 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-8 | 50.0 | 51.7 | -1.7 | -0.8 | -5.0 | 0.79 | 43.8 | keep collecting (16/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.8 | -14.8 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-5 | 54.5 | 52.3 | 2.2 | +0.46 | 4.2 | 1.34 | 72.7 | keep collecting (11/30) |
| pin_value+sharp_gap | both | 2-8 | 20.0 | 52.4 | -32.4 | -6.22 | -62.2 | 1.27 | 60.0 | keep collecting (10/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 34.8 | 65.2 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.6 | -57.6 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.8 | -35.8 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.0 | 8.8 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.4 | -36.4 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-4 | 20.0 | 41.3 | -21.3 | -3.09 | -61.8 | -0.98 | 40.0 | keep collecting (5/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-57 | 31.3 | 30.1 | 1.3 | +5.79 | 7.0 | 0.29 | 36.1 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.1 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-20 | 54.5 | 49.6 | 4.9 | +2.12 | 4.8 | 0.41 | 47.7 | no edge shown yet |
| pin_move | moneyline | 6-11 | 35.3 | 54.0 | -18.7 | -4.88 | -28.7 | 0.56 | 58.8 | keep collecting (17/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.1 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.3 | -5.1 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.6 | 0.4 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 415-349 | 54.3 | 49.1 | 5.2 | -14.95 | -2.0 | -0.05 | 40.6 | no edge shown yet |
| follow_move | spread | 315-304 | 50.9 | 50.3 | 0.6 | -9.43 | -1.5 | -0.04 | 29.2 | no edge shown yet |
| follow_move | total | 409-375 | 52.2 | 50.0 | 2.2 | -1.01 | -0.1 | 0.17 | 42.2 | no edge shown yet |
| rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 13-6 | 68.4 | 49.6 | 18.8 | +5.95 | 31.3 | 0.58 | 57.9 | keep collecting (19/30) |
| money_level | moneyline | 119-52 | 69.6 | 66.3 | 3.3 | -6.17 | -3.6 | -0.09 | 39.2 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.1 | -9.1 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 74-62 | 54.4 | 50.3 | 4.1 | +5.03 | 3.7 | -0.05 | 38.2 | no edge shown yet |
| sharp_gap | moneyline | 86-68 | 55.8 | 49.4 | 6.4 | +18.29 | 11.9 | -0.14 | 39.0 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.4 | -29.4 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 68-55 | 55.3 | 50.0 | 5.3 | +7.02 | 5.7 | 0.35 | 40.7 | no edge shown yet |
| money_moving | moneyline | 59-47 | 55.7 | 48.7 | 6.9 | +23.92 | 22.6 | 0.36 | 46.2 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.3 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 52-44 | 54.2 | 50.0 | 4.2 | +3.4 | 3.5 | 0.3 | 41.7 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.6 | -57.6 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.7 | -9.2 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-20 | 53.5 | 50.2 | 3.3 | +0.73 | 1.7 | 0.02 | 39.5 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 250-244 | 50.6 | 56.3 | -5.7 | -66.58 | -13.5 | 0.59 | 50.6 | DROP: below break-even |
| consensus_gap | spread | 133-108 | 55.2 | 49.4 | 5.8 | +6.83 | 2.8 | 0.29 | 39.8 | no edge shown yet |
| consensus_gap | total | 167-166 | 50.2 | 50.1 | 0.1 | -15.63 | -4.7 | 0.61 | 49.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.5 | 1.2 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-57 | 31.3 | 30.1 | 1.3 | +5.79 | 7.0 | 0.29 | 36.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 43-29 | 59.7 | 46.9 | 12.9 | +26.26 | 36.5 | 0.07 | 36.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 28.9 | 7.8 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 28.7 | 7.6 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 52-25 | 67.5 | 60.9 | 6.6 | +12.22 | 15.9 | 0.93 | 53.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.9 | 12.7 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.5 | 5.4 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 39-16 | 70.9 | 61.1 | 9.8 | +5.52 | 10.0 | 0.53 | 45.5 | no edge shown yet |
| money_level+sharp_gap | moneyline | 68-29 | 70.1 | 61.9 | 8.2 | +0.97 | 1.0 | -0.15 | 37.1 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 38-30 | 55.9 | 44.7 | 11.2 | +31.1 | 45.7 | 0.47 | 50.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 54-14 | 79.4 | 66.7 | 12.8 | +4.78 | 7.0 | 0.16 | 36.8 | no edge shown yet |
| follow_move+money_moving | moneyline | 29-22 | 56.9 | 46.0 | 10.9 | +27.37 | 53.7 | 0.52 | 41.2 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 32.6 | 5.9 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 12-11 | 52.2 | 29.3 | 22.9 | +30.89 | 134.3 | 1.06 | 56.5 | keep collecting (23/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.6 | -57.6 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-6 | 40.0 | 31.9 | 8.1 | +2.66 | 26.6 | 0.46 | 50.0 | keep collecting (10/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-7 | 22.2 | 27.3 | -5.1 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-7 | 22.2 | 27.3 | -5.1 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-3 | 40.0 | 27.3 | 12.7 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 27.3 | 12.7 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 2-3 | 40.0 | 27.3 | 12.7 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-5 | 28.6 | 46.8 | -18.2 | -2.28 | -32.5 | -0.44 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.6 | -24.2 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 36.4 | -36.4 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.4 | -25.8 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 72.7 | -6.0 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 27.3 | 72.7 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -1.95 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-4 | 50.0 | 49.5 | 0.5 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | spread | 2-3 | 40.0 | 51.1 | -11.1 | -1.13 | -22.6 | 1.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.7 | -21.2 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.4 | -32.7 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 49.1 | -24.1 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.4 | -27.2 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 49.0 | 1.0 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.2 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.64 | -28.0 | 0.38 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.1 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 50.9 | -0.9 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 48.2 | -48.2 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 48.2 | -48.2 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 51.8 | -1.8 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 33-18 | 64.7 | 50.3 | 14.4 | +12.03 | 23.6 | 0.33 | 52.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 34-23 | 59.6 | 49.9 | 9.7 | +8.19 | 14.4 | 0.56 | 50.9 | no edge shown yet |
| money_level+sharp_gap | total | 42-30 | 58.3 | 50.3 | 8.1 | +8.09 | 11.2 | 0.19 | 41.7 | no edge shown yet |
| follow_move+money_moving | total | 22-16 | 57.9 | 50.0 | 7.9 | +4.13 | 10.9 | 0.61 | 52.6 | no edge shown yet |
| money_level+money_moving | total | 30-21 | 58.8 | 50.3 | 8.5 | +6.19 | 12.1 | 0.14 | 45.1 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-20 | 54.5 | 49.6 | 4.9 | +2.12 | 4.8 | 0.41 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-6 | 68.4 | 49.6 | 18.8 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.6 | 17.1 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.6 | 10.4 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 13-6 | 68.4 | 49.6 | 18.8 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.6 | 8.8 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 49.6 | 21.8 | +2.54 | 36.4 | 0.86 | 57.1 | keep collecting (7/30) |
| money_moving+sharp_gap | total | 33-21 | 61.1 | 50.0 | 11.1 | +9.0 | 16.7 | 0.41 | 44.4 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 31-20 | 60.8 | 50.0 | 10.8 | +7.95 | 15.6 | 1.08 | 62.7 | no edge shown yet |
| consensus_gap+money_level | total | 7-12 | 36.8 | 50.4 | -13.5 | -5.75 | -30.3 | 0.32 | 26.3 | keep collecting (19/30) |
| consensus_gap+sharp_gap | total | 6-12 | 33.3 | 50.1 | -16.8 | -6.62 | -36.8 | 0.44 | 38.9 | keep collecting (18/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.6 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.6 | 0.4 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.6 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.6 | 10.4 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.6 | 10.4 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.2 | 24.8 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-7 | 58.8 | 50.2 | 8.6 | +2.02 | 11.9 | 0.41 | 41.2 | keep collecting (17/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.4 | -17.1 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-4 | 63.6 | 50.3 | 13.3 | +2.25 | 20.4 | 1.0 | 45.5 | keep collecting (11/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.1 | -3.5 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-8 | 42.9 | 50.0 | -7.1 | -2.54 | -18.2 | 1.36 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-2 | 75.0 | 49.9 | 25.1 | +3.46 | 43.2 | 1.38 | 62.5 | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-3 | 40.0 | 50.3 | -10.3 | -1.22 | -24.4 | 1.8 | 60.0 | keep collecting (5/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.4 | -50.4 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 544-777 | 41.2 | 40.7 | 0.5 | -86.89 | -6.6 |  |  | no edge shown yet |
| pin_move | both | 1100-1065 | 50.8 | 49.3 | 1.5 | +5.33 | 0.2 |  |  | no edge shown yet |
| money_delta | both | 619-759 | 44.9 | 43.4 | 1.5 | -49.54 | -3.6 |  |  | no edge shown yet |
| pin_rlm | both | 274-360 | 43.2 | 40.3 | 2.9 | -1.13 | -0.2 |  |  | no edge shown yet |
| follow_move | both | 1722-1665 | 50.8 | 49.7 | 1.1 | -135.43 | -4.0 |  |  | DROP: below break-even |
| rlm_ratio | both | 384-515 | 42.7 | 41.3 | 1.4 | -42.29 | -4.7 |  |  | no edge shown yet |
| money_level | both | 2258-1711 | 56.9 | 56.0 | 0.9 | -178.82 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | both | 1807-1985 | 47.7 | 48.2 | -0.5 | -296.28 | -7.8 |  |  | DROP: below break-even |
| money_moving | both | 1813-1982 | 47.8 | 48.3 | -0.6 | -295.96 | -7.8 |  |  | DROP: below break-even |
| pin_value | both | 760-693 | 52.3 | 49.2 | 3.1 | +23.3 | 1.6 |  |  | no edge shown yet |
| book_lag | both | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | both | 636-534 | 54.4 | 53.8 | 0.5 | -73.77 | -6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 803-773 | 51.0 | 49.2 | 1.7 | +13.06 | 0.8 |  |  | no edge shown yet |
| money_delta+money_moving | both | 458-619 | 42.5 | 42.2 | 0.3 | -60.16 | -5.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 455-613 | 42.6 | 42.2 | 0.4 | -56.71 | -5.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1754-1933 | 47.6 | 48.1 | -0.6 | -282.4 | -7.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 442-257 | 63.2 | 61.7 | 1.5 | -16.36 | -2.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 544-777 | 41.2 | 40.7 | 0.5 | -86.89 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 277-319 | 46.5 | 41.9 | 4.5 | +37.24 | 6.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 211-155 | 57.7 | 55.1 | 2.6 | -8.61 | -2.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 936-678 | 58.0 | 56.5 | 1.5 | -52.13 | -3.2 |  |  | no edge shown yet |
| money_level+money_moving | both | 1169-1015 | 53.5 | 53.5 | 0.0 | -137.46 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1164-1014 | 53.4 | 53.4 | 0.1 | -138.94 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 269-257 | 51.1 | 52.1 | -0.9 | -35.7 | -6.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 160-122 | 56.7 | 53.7 | 3.1 | +12.23 | 4.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 193-174 | 52.6 | 48.4 | 4.2 | +18.77 | 5.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 266-258 | 50.8 | 51.5 | -0.8 | -36.24 | -6.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 868-928 | 48.3 | 48.0 | 0.3 | -95.84 | -5.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 278-214 | 56.5 | 49.7 | 6.8 | +44.6 | 9.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 871-939 | 48.1 | 47.9 | 0.3 | -103.37 | -5.7 |  |  | DROP: below break-even |
| money_level+pin_move | both | 558-481 | 53.7 | 53.7 | 0.0 | -31.49 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 391-352 | 52.6 | 50.4 | 2.2 | -10.5 | -1.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 578-605 | 48.9 | 47.7 | 1.2 | +2.24 | 0.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 354-339 | 51.1 | 48.5 | 2.6 | +3.48 | 0.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 359-311 | 53.6 | 49.9 | 3.7 | +9.77 | 1.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 572-614 | 48.2 | 47.5 | 0.7 | -8.96 | -0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 356-347 | 50.6 | 48.6 | 2.1 | -2.82 | -0.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 302-378 | 44.4 | 43.2 | 1.2 | -37.89 | -5.6 |  |  | no edge shown yet |
| money_delta+pin_move | both | 211-228 | 48.1 | 44.4 | 3.7 | +13.82 | 3.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 178-248 | 41.8 | 40.0 | 1.8 | -22.53 | -5.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 384-515 | 42.7 | 41.3 | 1.4 | -42.29 | -4.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 296-420 | 41.3 | 40.2 | 1.2 | -30.39 | -4.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 377-500 | 43.0 | 41.4 | 1.6 | -34.91 | -4.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 241-367 | 39.6 | 39.0 | 0.7 | -28.44 | -4.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 296-429 | 40.8 | 40.1 | 0.7 | -38.73 | -5.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 384-515 | 42.7 | 41.3 | 1.4 | -42.29 | -4.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 148-169 | 46.7 | 47.3 | -0.6 | -28.31 | -8.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 36-64 | 36.0 | 38.3 | -2.3 | -28.98 | -29.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 33-36 | 47.8 | 38.8 | 9.0 | -3.11 | -4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 194-275 | 41.4 | 41.1 | 0.3 | -35.67 | -7.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 25-37 | 40.3 | 39.7 | 0.6 | -11.26 | -18.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 71-63 | 53.0 | 46.5 | 6.5 | +2.94 | 2.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 270-348 | 43.7 | 40.3 | 3.4 | +6.76 | 1.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 274-360 | 43.2 | 40.3 | 2.9 | -1.13 | -0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 112-115 | 49.3 | 46.5 | 2.8 | -10.44 | -4.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 68-61 | 52.7 | 40.4 | 12.4 | +27.63 | 21.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 227-262 | 46.4 | 40.9 | 5.5 | +36.22 | 7.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 138-199 | 40.9 | 39.8 | 1.1 | -19.83 | -5.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 263-282 | 48.3 | 42.3 | 6.0 | +56.75 | 10.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 231-241 | 48.9 | 42.7 | 6.2 | +50.75 | 10.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 146-192 | 43.2 | 38.4 | 4.8 | +30.5 | 9.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 227-262 | 46.4 | 40.9 | 5.5 | +36.22 | 7.4 |  |  | no edge shown yet |
| money_delta+pin_value | both | 130-111 | 53.9 | 46.9 | 7.0 | +27.27 | 11.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 78-73 | 51.7 | 47.9 | 3.7 | +8.8 | 5.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 66-51 | 56.4 | 47.7 | 8.7 | +9.34 | 8.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | both | 73-67 | 52.1 | 45.9 | 6.2 | +0.46 | 0.3 |  |  | no edge shown yet |
| book_lag+money_delta | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 159-400 | 28.4 | 27.9 | 0.5 | -66.34 | -11.9 |  |  | no edge shown yet |
| rlm_quiet | spread | 128-128 | 50.0 | 50.9 | -0.9 | -8.95 | -3.5 |  |  | no edge shown yet |
| rlm_quiet | total | 257-249 | 50.8 | 49.6 | 1.2 | -11.6 | -2.3 |  |  | no edge shown yet |
| pin_move | moneyline | 258-275 | 48.4 | 47.0 | 1.4 | +29.09 | 5.5 |  |  | no edge shown yet |
| pin_move | spread | 409-390 | 51.2 | 50.3 | 0.9 | -17.32 | -2.2 |  |  | no edge shown yet |
| pin_move | total | 433-400 | 52.0 | 50.0 | 2.0 | -6.45 | -0.8 |  |  | no edge shown yet |
| money_delta | moneyline | 135-303 | 30.8 | 29.2 | 1.6 | -34.98 | -8.0 |  |  | no edge shown yet |
| money_delta | spread | 210-209 | 50.1 | 50.6 | -0.5 | -18.68 | -4.5 |  |  | no edge shown yet |
| money_delta | total | 274-247 | 52.6 | 49.7 | 2.9 | +4.12 | 0.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 77-211 | 26.7 | 28.8 | -2.0 | -32.37 | -11.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 59-41 | 59.0 | 50.4 | 8.6 | +12.35 | 12.4 |  |  | no edge shown yet |
| pin_rlm | total | 138-108 | 56.1 | 49.6 | 6.5 | +18.89 | 7.7 |  |  | no edge shown yet |
| follow_move | moneyline | 592-595 | 49.9 | 49.0 | 0.9 | -98.89 | -8.3 |  |  | DROP: below break-even |
| follow_move | spread | 505-486 | 51.0 | 50.3 | 0.7 | -22.03 | -2.2 |  |  | no edge shown yet |
| follow_move | total | 625-584 | 51.7 | 50.0 | 1.7 | -14.52 | -1.2 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 101-261 | 27.9 | 28.6 | -0.7 | -47.51 | -13.1 |  |  | DROP: below break-even |
| rlm_ratio | spread | 72-69 | 51.1 | 50.5 | 0.6 | -3.56 | -2.5 |  |  | no edge shown yet |
| rlm_ratio | total | 211-185 | 53.3 | 49.7 | 3.6 | +8.78 | 2.2 |  |  | no edge shown yet |
| money_level | moneyline | 898-382 | 70.2 | 68.7 | 1.5 | -72.81 | -5.7 |  |  | DROP: below break-even |
| money_level | spread | 665-614 | 52.0 | 49.6 | 2.4 | -15.32 | -1.2 |  |  | no edge shown yet |
| money_level | total | 695-715 | 49.3 | 50.3 | -1.0 | -90.69 | -6.4 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 515-674 | 43.3 | 44.4 | -1.1 | -156.68 | -13.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 625-633 | 49.7 | 49.8 | -0.1 | -69.04 | -5.5 |  |  | DROP: below break-even |
| sharp_gap | total | 667-678 | 49.6 | 49.9 | -0.3 | -70.56 | -5.2 |  |  | DROP: below break-even |
| money_moving | moneyline | 520-664 | 43.9 | 44.9 | -1.0 | -150.24 | -12.7 |  |  | DROP: below break-even |
| money_moving | spread | 629-629 | 50.0 | 49.8 | 0.2 | -61.35 | -4.9 |  |  | DROP: below break-even |
| money_moving | total | 664-689 | 49.1 | 49.9 | -0.9 | -84.36 | -6.2 |  |  | DROP: below break-even |
| pin_value | moneyline | 28-71 | 28.3 | 37.0 | -8.7 | -1.4 | -1.4 |  |  | no edge shown yet |
| pin_value | spread | 337-291 | 53.7 | 50.0 | 3.7 | +1.61 | 0.3 |  |  | no edge shown yet |
| pin_value | total | 395-331 | 54.4 | 50.1 | 4.3 | +23.1 | 3.2 |  |  | no edge shown yet |
| book_lag | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 345-285 | 54.8 | 57.1 | -2.4 | -80.44 | -12.8 |  |  | no edge shown yet |
| consensus_gap | spread | 118-107 | 52.4 | 49.7 | 2.8 | -5.49 | -2.4 |  |  | no edge shown yet |
| consensus_gap | total | 173-142 | 54.9 | 50.1 | 4.8 | +12.17 | 3.9 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 290-111 | 72.3 | 70.4 | 1.9 | -3.13 | -0.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 206-220 | 48.4 | 46.7 | 1.7 | +20.89 | 4.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 159-400 | 28.4 | 27.9 | 0.5 | -66.34 | -11.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 84-136 | 38.2 | 28.0 | 10.2 | +41.86 | 19.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 112-89 | 55.7 | 59.1 | -3.4 | -30.05 | -15.0 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 388-166 | 70.0 | 68.7 | 1.3 | -36.31 | -6.6 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 487-644 | 43.1 | 44.3 | -1.2 | -142.1 | -12.6 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 252-334 | 43.0 | 43.8 | -0.8 | -63.39 | -10.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 251-337 | 42.7 | 43.4 | -0.8 | -66.62 | -11.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 356-203 | 63.7 | 64.1 | -0.4 | -57.68 | -10.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 350-203 | 63.3 | 63.7 | -0.4 | -61.18 | -11.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 101-261 | 27.9 | 28.6 | -0.7 | -47.51 | -13.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 86-226 | 27.6 | 27.6 | -0.1 | -29.78 | -9.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 99-251 | 28.3 | 28.6 | -0.4 | -40.53 | -11.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 79-214 | 27.0 | 27.3 | -0.4 | -24.84 | -8.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 88-228 | 27.8 | 27.5 | 0.4 | -29.3 | -9.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 101-261 | 27.9 | 28.6 | -0.7 | -47.51 | -13.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 131-135 | 49.2 | 54.3 | -5.0 | -35.55 | -13.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-47 | 13.0 | 28.2 | -15.2 | -37.95 | -70.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 8-28 | 22.2 | 28.6 | -6.4 | -17.41 | -48.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 127-136 | 48.3 | 53.2 | -4.9 | -36.96 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 8-24 | 25.0 | 30.2 | -5.2 | -13.42 | -41.9 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 12-22 | 35.3 | 36.7 | -1.4 | -9.75 | -28.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 76-202 | 27.3 | 28.6 | -1.3 | -24.68 | -8.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 77-211 | 26.7 | 28.8 | -2.0 | -32.37 | -11.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-30 | 33.3 | 37.4 | -4.1 | +6.79 | 15.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 17-36 | 32.1 | 35.0 | -3.0 | -17.66 | -33.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 68-41 | 62.4 | 59.4 | 3.0 | +12.25 | 11.2 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 131-85 | 60.6 | 67.4 | -6.8 | -20.28 | -9.4 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 20-41 | 32.8 | 29.6 | 3.2 | +4.82 | 7.9 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 71-169 | 29.6 | 30.6 | -1.0 | -40.52 | -16.9 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 67-141 | 32.2 | 28.9 | 3.3 | +10.6 | 5.1 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 116-281 | 29.2 | 28.9 | 0.3 | -33.75 | -8.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 41-86 | 32.3 | 30.2 | 2.1 | +0.94 | 0.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 40-125 | 24.2 | 29.3 | -5.0 | -35.38 | -21.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 57-138 | 29.2 | 28.0 | 1.2 | -24.11 | -12.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 53-150 | 26.1 | 29.6 | -3.5 | -39.64 | -19.5 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 117-278 | 29.6 | 28.8 | 0.8 | -29.71 | -7.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 111-168 | 39.8 | 40.2 | -0.4 | +15.64 | 5.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 66-133 | 33.2 | 29.2 | 4.0 | +25.5 | 12.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 57-107 | 34.8 | 29.3 | 5.5 | +25.54 | 15.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 108-175 | 38.2 | 39.7 | -1.5 | +9.07 | 3.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 54-118 | 31.4 | 27.3 | 4.1 | +19.81 | 11.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 67-141 | 32.2 | 28.9 | 3.3 | +10.6 | 5.1 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 6-17 | 26.1 | 41.1 | -15.0 | -0.74 | -3.2 |  |  | keep collecting (23/30) |
| pin_value+rlm_quiet | moneyline | 4-10 | 28.6 | 27.3 | 1.2 | +4.92 | 35.1 |  |  | keep collecting (14/30) |
| money_delta+money_level | moneyline | 23-38 | 37.7 | 35.5 | 2.2 | -10.33 | -16.9 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.4 | -26.0 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 9-20 | 31.0 | 43.0 | -11.9 | -9.81 | -33.8 |  |  | keep collecting (29/30) |
| money_delta+pin_value | moneyline | 7-27 | 20.6 | 27.3 | -6.8 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 14-44 | 24.1 | 32.8 | -8.7 | -2.01 | -3.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-46 | 23.3 | 34.1 | -10.8 | -4.01 | -6.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-22 | 12.0 | 27.3 | -15.3 | -17.36 | -69.4 |  |  | keep collecting (25/30) |
| pin_value+rlm_ratio | moneyline | 2-10 | 16.7 | 27.3 | -10.7 | -7.0 | -58.3 |  |  | keep collecting (12/30) |
| follow_move+pin_move | spread | 272-249 | 52.2 | 50.3 | 1.9 | +0.31 | 0.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 621-625 | 49.8 | 49.8 | 0.0 | -64.64 | -5.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 128-128 | 50.0 | 50.9 | -0.9 | -8.95 | -3.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 486-463 | 51.2 | 49.6 | 1.6 | -24.98 | -2.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 489-470 | 51.0 | 49.6 | 1.4 | -29.28 | -3.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 66-70 | 48.5 | 51.0 | -2.4 | -8.79 | -6.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 83-68 | 55.0 | 49.8 | 5.2 | +3.54 | 2.3 |  |  | no edge shown yet |
| follow_move+money_level | spread | 230-208 | 52.5 | 49.9 | 2.6 | +1.65 | 0.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 244-228 | 51.7 | 50.1 | 1.6 | -5.47 | -1.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 241-231 | 51.1 | 50.1 | 0.9 | -11.25 | -2.4 |  |  | no edge shown yet |
| money_level+pin_move | spread | 202-178 | 53.2 | 49.9 | 3.2 | +4.62 | 1.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 215-193 | 52.7 | 50.1 | 2.6 | +1.37 | 0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 213-193 | 52.5 | 50.1 | 2.4 | -0.45 | -0.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 68-69 | 49.6 | 50.3 | -0.6 | -7.76 | -5.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 134-140 | 48.9 | 50.5 | -1.6 | -19.13 | -7.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 130-138 | 48.5 | 50.4 | -1.9 | -20.72 | -7.7 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 52-50 | 51.0 | 49.2 | 1.7 | -5.23 | -5.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 52-54 | 49.1 | 49.5 | -0.5 | -9.09 | -8.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 53-55 | 49.1 | 49.5 | -0.4 | -9.26 | -8.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 159-136 | 53.9 | 49.6 | 4.3 | +1.37 | 0.5 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 158-143 | 52.5 | 49.8 | 2.7 | -6.13 | -2.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 159-144 | 52.5 | 49.8 | 2.7 | -6.3 | -2.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 88-81 | 52.1 | 50.8 | 1.2 | -0.43 | -0.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 72-69 | 51.1 | 50.5 | 0.6 | -3.56 | -2.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 31-32 | 49.2 | 50.7 | -1.5 | -4.03 | -6.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 72-69 | 51.1 | 50.5 | 0.6 | -3.56 | -2.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 72-69 | 51.1 | 50.5 | 0.6 | -3.56 | -2.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 99-68 | 59.3 | 50.3 | 9.0 | +18.96 | 11.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 152-128 | 54.3 | 50.3 | 4.0 | +4.95 | 1.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 39-36 | 52.0 | 50.1 | 1.9 | -2.15 | -2.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 30-20 | 60.0 | 50.0 | 10.0 | +6.03 | 12.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 8-7 | 53.3 | 51.1 | 2.2 | -0.07 | -0.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.0 | -5.8 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 39-35 | 52.7 | 51.0 | 1.7 | +0.95 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 42-41 | 50.6 | 50.9 | -0.3 | -2.52 | -3.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 20-20 | 50.0 | 50.9 | -0.9 | -1.69 | -4.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 38-42 | 47.5 | 50.9 | -3.4 | -7.21 | -9.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 13-11 | 54.2 | 50.5 | 3.7 | +0.3 | 1.2 |  |  | keep collecting (24/30) |
| money_delta+pin_move | spread | 66-61 | 52.0 | 50.8 | 1.2 | -1.35 | -1.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 54-39 | 58.1 | 50.6 | 7.5 | +8.44 | 9.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 59-41 | 59.0 | 50.4 | 8.6 | +12.35 | 12.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 59-41 | 59.0 | 50.4 | 8.6 | +12.35 | 12.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 22-13 | 62.9 | 50.6 | 12.3 | +6.34 | 18.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 59-41 | 59.0 | 50.4 | 8.6 | +12.35 | 12.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.8 | 20.6 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 43-37 | 53.8 | 50.2 | 3.6 | +2.11 | 2.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 54-38 | 58.7 | 50.4 | 8.3 | +10.9 | 11.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 17-10 | 63.0 | 50.7 | 12.2 | +4.92 | 18.2 |  |  | keep collecting (27/30) |
| follow_move+pin_rlm | spread | 45-31 | 59.2 | 50.5 | 8.7 | +9.81 | 12.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 26-20 | 56.5 | 50.8 | 5.7 | +3.44 | 7.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 16-11 | 59.3 | 51.0 | 8.2 | +3.61 | 13.4 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_ratio | spread | 45-31 | 59.2 | 50.5 | 8.7 | +9.81 | 12.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 32-19 | 62.7 | 50.0 | 12.7 | +10.0 | 19.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 208-198 | 51.2 | 49.7 | 1.5 | -7.28 | -1.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 208-197 | 51.4 | 49.7 | 1.7 | -6.28 | -1.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 646-664 | 49.3 | 49.9 | -0.6 | -75.66 | -5.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 257-249 | 50.8 | 49.6 | 1.2 | -11.6 | -2.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 69-46 | 60.0 | 50.2 | 9.8 | +15.41 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | total | 100-96 | 51.0 | 50.4 | 0.6 | -8.0 | -4.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 86-68 | 55.8 | 50.1 | 5.8 | +8.94 | 5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 53-45 | 54.1 | 50.1 | 4.0 | +2.13 | 2.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 95-76 | 55.6 | 50.1 | 5.4 | +8.44 | 4.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 86-67 | 56.2 | 50.1 | 6.1 | +9.98 | 6.5 |  |  | no edge shown yet |
| follow_move+money_level | total | 318-304 | 51.1 | 50.3 | 0.9 | -17.47 | -2.8 |  |  | no edge shown yet |
| follow_move+money_moving | total | 372-366 | 50.4 | 49.9 | 0.5 | -26.99 | -3.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 325-304 | 51.7 | 50.0 | 1.7 | -8.14 | -1.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 173-129 | 57.3 | 50.1 | 7.2 | +26.38 | 8.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 379-371 | 50.5 | 49.9 | 0.6 | -25.5 | -3.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 327-349 | 48.4 | 50.2 | -1.9 | -54.81 | -8.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 225-218 | 50.8 | 50.3 | 0.5 | -15.84 | -3.6 |  |  | no edge shown yet |
| money_level+pin_value | total | 224-202 | 52.6 | 50.3 | 2.2 | -2.81 | -0.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 325-341 | 48.8 | 50.2 | -1.4 | -48.47 | -7.3 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 252-244 | 50.8 | 49.9 | 0.9 | -14.77 | -3.0 |  |  | no edge shown yet |
| money_moving+pin_value | total | 182-152 | 54.5 | 50.0 | 4.4 | +11.62 | 3.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 198-163 | 54.8 | 50.1 | 4.8 | +14.63 | 4.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 251-246 | 50.5 | 49.9 | 0.6 | -17.59 | -3.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 183-157 | 53.8 | 50.0 | 3.8 | +7.49 | 2.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 143-128 | 52.8 | 49.7 | 3.1 | +3.05 | 1.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 104-81 | 56.2 | 49.7 | 6.5 | +14.23 | 7.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 82-75 | 52.2 | 49.6 | 2.6 | +0.63 | 0.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 127-113 | 52.9 | 49.6 | 3.3 | +4.18 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 211-185 | 53.3 | 49.7 | 3.6 | +8.78 | 2.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 110-93 | 54.2 | 49.7 | 4.5 | +8.0 | 3.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 168-153 | 52.3 | 49.6 | 2.7 | +1.92 | 0.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 206-180 | 53.4 | 49.7 | 3.7 | +9.18 | 2.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 142-133 | 51.6 | 49.6 | 2.0 | -1.9 | -0.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 170-159 | 51.7 | 49.6 | 2.1 | -2.22 | -0.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 211-185 | 53.3 | 49.7 | 3.6 | +8.78 | 2.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 35-9 | 79.5 | 49.8 | 29.7 | +22.51 | 51.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.6 | 18.1 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 20-6 | 76.9 | 49.8 | 27.1 | +11.99 | 46.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | total | 69-45 | 60.5 | 49.8 | 10.7 | +17.46 | 15.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 55-40 | 57.9 | 49.6 | 8.3 | +10.11 | 10.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 47-31 | 60.3 | 49.7 | 10.5 | +11.42 | 14.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 115-90 | 56.1 | 49.6 | 6.5 | +15.8 | 7.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 57-62 | 47.9 | 49.9 | -2.0 | -10.22 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 72-54 | 57.1 | 49.6 | 7.5 | +12.11 | 9.6 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 27-22 | 55.1 | 49.7 | 5.4 | +2.69 | 5.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 52-42 | 55.3 | 49.8 | 5.5 | +5.11 | 5.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 135-105 | 56.2 | 49.6 | 6.6 | +19.08 | 7.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 138-108 | 56.1 | 49.6 | 6.5 | +18.89 | 7.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 120-96 | 55.6 | 49.7 | 5.9 | +14.31 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 115-90 | 56.1 | 49.6 | 6.5 | +15.8 | 7.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 138-108 | 56.1 | 49.6 | 6.5 | +18.89 | 7.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 76-63 | 54.7 | 49.6 | 5.1 | +7.08 | 5.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-7 | 61.1 | 49.7 | 11.4 | +2.94 | 16.3 |  |  | keep collecting (18/30) |
| pin_rlm+pin_value | total | 48-32 | 60.0 | 49.6 | 10.4 | +11.49 | 14.4 |  |  | no edge shown yet |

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
| rlm_quiet | both | 75-98 | 43.4 | 36.5 | 6.9 | +23.26 | 13.4 | 0.36 | 42.2 | no edge shown yet |
| pin_move | both | 27-43 | 38.6 | 50.0 | -11.4 | -17.65 | -25.2 | 0.33 | 47.1 | DROP: below break-even |
| money_delta | both | 14-16 | 46.7 | 39.4 | 7.3 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1499-1341 | 52.8 | 50.3 | 2.4 | -63.31 | -2.2 | 0.07 | 39.0 | no edge shown yet |
| rlm_ratio | both | 51-43 | 54.3 | 36.8 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 297-193 | 60.6 | 59.0 | 1.6 | -20.78 | -4.2 | -0.18 | 38.0 | no edge shown yet |
| sharp_gap | both | 244-210 | 53.7 | 49.0 | 4.7 | +15.25 | 3.4 | 0.14 | 41.9 | no edge shown yet |
| money_moving | both | 173-156 | 52.6 | 50.1 | 2.5 | +10.39 | 3.2 | 0.32 | 44.4 | no edge shown yet |
| pin_value | both | 61-66 | 48.0 | 49.9 | -1.8 | -11.65 | -9.2 | 0.13 | 37.8 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.0 | -31.0 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 724-739 | 49.5 | 51.4 | -1.9 | -123.18 | -8.4 | 0.49 | 47.2 | DROP: below break-even |
| consensus_gap+follow_move | both | 107-80 | 57.2 | 54.6 | 2.6 | +6.29 | 3.4 | 0.88 | 55.1 | no edge shown yet |
| consensus_gap+money_level | both | 71-49 | 59.2 | 64.9 | -5.7 | -14.59 | -12.2 | -0.07 | 39.2 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-29 | 49.1 | 53.6 | -4.4 | -3.48 | -6.1 | 0.92 | 54.4 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-55 | 46.1 | 53.1 | -7.0 | -20.59 | -20.2 | 0.31 | 42.2 | DROP: below break-even |
| money_level+money_moving | both | 102-69 | 59.6 | 56.8 | 2.8 | -0.7 | -0.4 | 0.23 | 48.0 | no edge shown yet |
| money_level+sharp_gap | both | 167-104 | 61.6 | 56.4 | 5.2 | -0.22 | -0.1 | -0.04 | 40.2 | no edge shown yet |
| money_moving+sharp_gap | both | 105-91 | 53.6 | 47.7 | 5.8 | +28.48 | 14.5 | 0.43 | 48.5 | no edge shown yet |
| follow_move+money_level | both | 146-61 | 70.5 | 59.6 | 10.9 | +18.19 | 8.8 | 0.12 | 43.5 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.4 | 7.7 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 87-63 | 58.0 | 49.5 | 8.5 | +35.47 | 23.6 | 0.65 | 50.7 | no edge shown yet |
| follow_move+sharp_gap | both | 128-79 | 61.8 | 48.5 | 13.3 | +49.37 | 23.8 | 0.38 | 45.9 | !! CHECK: follow_move+sharp_gap early both all sits +13.3 pts from its base (48.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.4 | -3.9 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.0 | 5.8 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.0 | 6.5 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 50.0 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 75-98 | 43.4 | 36.5 | 6.9 | +23.26 | 13.4 | 0.36 | 42.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 37.6 | 9.9 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-38 | 51.3 | 36.4 | 14.8 | +33.8 | 43.3 | 0.13 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 51-43 | 54.3 | 36.8 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-28 | 54.8 | 35.2 | 19.7 | +38.13 | 61.5 | 0.03 | 43.5 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 51-43 | 54.3 | 36.8 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 26-19 | 57.8 | 36.2 | 21.6 | +39.29 | 87.3 | 0.86 | 55.6 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-18 | 43.8 | 48.5 | -4.8 | -4.23 | -13.2 | 0.23 | 46.9 | no edge shown yet |
| consensus_gap+pin_value | both | 23-25 | 47.9 | 48.7 | -0.8 | -4.94 | -10.3 | 0.36 | 39.6 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.2 | 23.8 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.2 | 40.6 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.1 | -27.1 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.4 | -9.0 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.3 | 24.4 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-10 | 33.3 | 49.9 | -16.6 | -5.49 | -36.6 | 0.53 | 46.7 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.8 | -1.8 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-9 | 55.0 | 51.1 | 3.9 | +0.92 | 4.6 | 0.64 | 40.0 | keep collecting (20/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-15 | 46.4 | 38.6 | 7.8 | +3.16 | 11.3 | 1.39 | 75.0 | keep collecting (28/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.1 | -11.6 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.1 | 6.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.5 | -27.8 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.1 | 5.9 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.4 | 10.1 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-5 | 58.3 | 52.2 | 6.2 | +1.37 | 11.4 | 1.14 | 66.7 | keep collecting (12/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-4 | 20.0 | 41.2 | -21.2 | -3.09 | -61.8 | -0.98 | 40.0 | keep collecting (5/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-74 | 33.9 | 29.1 | 4.8 | +13.19 | 11.8 | 0.28 | 39.3 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-23 | 59.6 | 49.9 | 9.8 | +8.25 | 14.5 | 0.54 | 49.1 | no edge shown yet |
| pin_move | moneyline | 7-13 | 35.0 | 50.0 | -15.0 | -5.96 | -29.8 | 0.49 | 60.0 | keep collecting (20/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 49.9 | 7.2 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 566-453 | 55.5 | 50.8 | 4.8 | -36.07 | -3.5 | 0.02 | 42.0 | no edge shown yet |
| follow_move | spread | 407-408 | 49.9 | 50.2 | -0.2 | -27.92 | -3.4 | -0.05 | 30.2 | no edge shown yet |
| follow_move | total | 526-480 | 52.3 | 50.0 | 2.3 | +0.68 | 0.1 | 0.22 | 43.2 | no edge shown yet |
| rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.2 | +33.03 | 56.9 | 0.2 | 46.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 24-9 | 72.7 | 49.9 | 22.8 | +13.07 | 39.6 | 0.73 | 60.6 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 183-77 | 70.4 | 66.9 | 3.5 | -8.15 | -3.1 | -0.26 | 39.6 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.3 | -5.8 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 104-103 | 50.2 | 50.1 | 0.2 | -8.83 | -4.3 | -0.16 | 35.3 | no edge shown yet |
| sharp_gap | moneyline | 125-113 | 52.5 | 48.3 | 4.3 | +3.9 | 1.6 | -0.05 | 41.6 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.2 | -8.3 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 110-84 | 56.7 | 50.0 | 6.7 | +16.26 | 8.4 | 0.29 | 40.7 | no edge shown yet |
| money_moving | moneyline | 88-76 | 53.7 | 50.3 | 3.4 | +12.89 | 7.9 | 0.24 | 45.1 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.4 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 77-70 | 52.4 | 50.0 | 2.4 | +0.17 | 0.1 | 0.34 | 42.2 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.4 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-27 | 55.7 | 50.0 | 5.7 | +3.57 | 5.9 | 0.0 | 39.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.8 | -18.5 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 321-371 | 46.4 | 53.2 | -6.9 | -111.99 | -16.2 | 0.46 | 48.3 | DROP: below break-even |
| consensus_gap | spread | 180-154 | 53.9 | 49.4 | 4.5 | +2.14 | 0.6 | 0.28 | 39.8 | no edge shown yet |
| consensus_gap | total | 223-214 | 51.0 | 50.0 | 1.0 | -13.33 | -3.0 | 0.68 | 51.3 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 60-42 | 58.8 | 58.5 | 0.3 | +1.9 | 1.9 | 0.76 | 52.9 | no edge shown yet |
| follow_move+money_level | moneyline | 94-23 | 80.3 | 67.0 | 13.3 | +8.91 | 7.6 | -0.09 | 39.3 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 69.0 | -4.1 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.3 | -4.0 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-74 | 33.9 | 29.1 | 4.8 | +13.19 | 11.8 | 0.28 | 39.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.2 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 68-43 | 61.3 | 47.3 | 13.9 | +30.5 | 27.5 | 0.11 | 40.5 | no edge shown yet |
| money_level+money_moving | moneyline | 57-24 | 70.4 | 64.4 | 5.9 | +3.38 | 4.2 | 0.21 | 46.9 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-24 | 42.9 | 28.2 | 14.7 | +27.5 | 65.5 | -0.12 | 40.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.0 | 11.5 | +23.54 | 49.0 | -0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-32 | 44.8 | 28.7 | 16.2 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 50-33 | 60.2 | 49.2 | 11.1 | +31.52 | 38.0 | 0.47 | 44.6 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 30.7 | 8.8 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-13 | 55.2 | 28.7 | 26.5 | +36.11 | 124.5 | 0.78 | 51.7 | keep collecting (29/30) |
| money_moving+sharp_gap | moneyline | 50-47 | 51.5 | 45.5 | 6.0 | +22.41 | 23.1 | 0.31 | 48.5 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.2 | -6.9 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 98-44 | 69.0 | 62.3 | 6.7 | -2.81 | -2.0 | -0.22 | 39.4 | no edge shown yet |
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
| follow_move+pin_move | moneyline | 3-5 | 37.5 | 44.3 | -6.8 | -1.35 | -16.9 | -0.32 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-8 | 50.0 | 29.9 | 20.1 | +5.53 | 34.5 | 1.05 | 62.5 | keep collecting (16/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.7 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.1 | 6.2 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.2 | -11.6 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.1 | 22.9 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.1 | 15.8 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.1 | 30.1 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.1 | 3.7 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.1 | 6.2 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-2 | 0.0 | 27.1 | -27.1 | -2.0 | -100.0 | -1.95 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.6 | -29.6 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.3 | -3.2 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.4 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.2 | -3.7 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.2 | -12.8 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 6-14 | 30.0 | 49.3 | -19.3 | -8.66 | -43.3 | 0.55 | 40.0 | keep collecting (20/30) |
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 49.0 | -4.6 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.6 | -29.6 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.1 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.26 | -6.5 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 1-3 | 25.0 | 48.2 | -23.2 | -2.09 | -52.3 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.2 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 51.8 | -51.8 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 50.9 | -0.9 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | total | 9-13 | 40.9 | 50.1 | -9.2 | -5.01 | -22.8 | 0.09 | 22.7 | keep collecting (22/30) |
| consensus_gap+money_moving | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.67 | -16.7 | 1.06 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | total | 9-13 | 40.9 | 50.0 | -9.1 | -4.85 | -22.1 | 0.36 | 36.4 | keep collecting (22/30) |
| money_level+money_moving | total | 41-38 | 51.9 | 50.1 | 1.8 | -0.75 | -0.9 | 0.1 | 45.6 | no edge shown yet |
| money_level+sharp_gap | total | 62-50 | 55.4 | 50.1 | 5.3 | +6.23 | 5.6 | 0.06 | 40.2 | no edge shown yet |
| money_moving+sharp_gap | total | 50-36 | 58.1 | 50.0 | 8.2 | +9.5 | 11.0 | 0.47 | 45.3 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 49.9 | -21.3 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.1 | 9.7 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 33-25 | 56.9 | 50.0 | 6.9 | +5.23 | 9.0 | 0.84 | 58.6 | no edge shown yet |
| follow_move+sharp_gap | total | 55-30 | 64.7 | 50.0 | 14.7 | +20.33 | 23.9 | 0.69 | 52.9 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 49.9 | -9.9 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 49.9 | 3.9 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 49.9 | 10.1 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-23 | 59.6 | 49.9 | 9.8 | +8.25 | 14.5 | 0.54 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 49.9 | 11.2 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 49.9 | 21.5 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-12 | 53.8 | 50.1 | 3.8 | +0.54 | 2.1 | 0.5 | 46.2 | keep collecting (26/30) |
| consensus_gap+follow_move | total | 41-24 | 63.1 | 50.0 | 13.1 | +13.05 | 20.1 | 1.18 | 63.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.6 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 24-9 | 72.7 | 49.9 | 22.8 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.06 | 21.9 | 0.79 | 42.9 | keep collecting (14/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 49.9 | 0.1 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-4 | 50.0 | 50.0 | -0.0 | -0.4 | -5.0 | 1.12 | 50.0 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | total | 24-9 | 72.7 | 49.9 | 22.8 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 9-5 | 64.3 | 49.9 | 14.4 | +3.27 | 23.3 | 0.93 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 49.9 | 50.1 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 49.9 | 29.1 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.1 | -21.5 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 50.1 | -50.1 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-2 | 77.8 | 50.0 | 27.8 | +4.37 | 48.5 | 1.11 | 55.6 | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 49.9 | -24.9 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.1 | 24.9 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 733-1042 | 41.3 | 41.0 | 0.2 | -120.14 | -6.8 |  |  | no edge shown yet |
| pin_move | both | 1601-1582 | 50.3 | 49.5 | 0.8 | -39.76 | -1.2 |  |  | DROP: below break-even |
| money_delta | both | 941-1191 | 44.1 | 43.6 | 0.5 | -109.0 | -5.1 |  |  | DROP: below break-even |
| pin_rlm | both | 415-527 | 44.1 | 40.8 | 3.2 | +21.99 | 2.3 |  |  | no edge shown yet |
| follow_move | both | 2594-2441 | 51.5 | 50.4 | 1.1 | -224.96 | -4.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 587-743 | 44.1 | 42.4 | 1.8 | -38.19 | -2.9 |  |  | no edge shown yet |
| money_level | both | 3359-2535 | 57.0 | 55.8 | 1.2 | -253.99 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | both | 2670-2979 | 47.3 | 47.9 | -0.7 | -416.58 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 2676-2977 | 47.3 | 48.2 | -0.8 | -425.77 | -7.5 |  |  | DROP: below break-even |
| pin_value | both | 1122-1059 | 51.4 | 48.7 | 2.7 | +27.26 | 1.3 |  |  | no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 51.1 | -11.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| consensus_gap | both | 970-990 | 49.5 | 51.2 | -1.7 | -166.32 | -8.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 340-282 | 54.7 | 53.5 | 1.1 | -22.06 | -3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 419-502 | 45.5 | 48.8 | -3.3 | -68.89 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 244-210 | 53.7 | 52.5 | 1.2 | +12.95 | 2.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 48-79 | 37.8 | 38.3 | -0.5 | -4.23 | -3.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 331-322 | 50.7 | 47.2 | 3.5 | +25.73 | 3.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 58-79 | 42.3 | 39.3 | 3.0 | -4.77 | -3.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 415-507 | 45.0 | 48.2 | -3.2 | -70.42 | -7.6 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1336-1422 | 48.4 | 48.5 | -0.1 | -159.17 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1164-1137 | 50.6 | 49.5 | 1.1 | -23.11 | -1.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 336-379 | 47.0 | 42.0 | 5.0 | +39.62 | 5.5 |  |  | no edge shown yet |
| follow_move+pin_value | both | 405-336 | 54.7 | 49.5 | 5.2 | +35.73 | 4.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 587-743 | 44.1 | 42.4 | 1.8 | -38.19 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1344-1430 | 48.4 | 48.4 | 0.1 | -156.58 | -5.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 881-947 | 48.2 | 48.0 | 0.2 | -32.29 | -1.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 405-511 | 44.2 | 40.9 | 3.4 | +27.91 | 3.0 |  |  | no edge shown yet |
| money_moving+pin_value | both | 514-526 | 49.4 | 48.1 | 1.3 | -10.03 | -1.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 572-721 | 44.2 | 42.4 | 1.8 | -31.72 | -2.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2581-2888 | 47.2 | 48.0 | -0.8 | -395.2 | -7.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 393-421 | 48.3 | 42.9 | 5.4 | +75.08 | 9.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 519-472 | 52.4 | 49.6 | 2.8 | +2.38 | 0.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 348-357 | 49.4 | 43.7 | 5.7 | +61.84 | 8.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 882-956 | 48.0 | 47.9 | 0.1 | -37.25 | -2.0 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 113-109 | 50.9 | 45.8 | 5.1 | +12.05 | 5.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 336-379 | 47.0 | 42.0 | 5.0 | +39.62 | 5.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 415-527 | 44.1 | 40.8 | 3.2 | +21.99 | 2.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 104-84 | 55.3 | 48.1 | 7.2 | +11.07 | 5.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 518-535 | 49.2 | 48.1 | 1.1 | -15.53 | -1.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 587-743 | 44.1 | 42.4 | 1.8 | -38.19 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 455-559 | 44.9 | 44.1 | 0.7 | -61.25 | -6.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 1773-1556 | 53.3 | 53.1 | 0.2 | -188.88 | -5.7 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1760-1546 | 53.2 | 53.0 | 0.3 | -181.98 | -5.5 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1507-1083 | 58.2 | 56.5 | 1.7 | -98.36 | -3.8 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 207-197 | 51.2 | 47.3 | 3.9 | -0.76 | -0.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 648-427 | 60.3 | 60.4 | -0.1 | -41.93 | -3.9 |  |  | DROP: below break-even |
| money_level+pin_move | both | 853-758 | 52.9 | 53.4 | -0.5 | -66.55 | -4.1 |  |  | DROP: below break-even |
| money_level+pin_value | both | 569-514 | 52.5 | 50.2 | 2.4 | -17.77 | -1.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 55-111 | 33.1 | 37.5 | -4.4 | -38.05 | -22.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 733-1042 | 41.3 | 41.0 | 0.2 | -120.14 | -6.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 399-583 | 40.6 | 40.6 | 0.0 | -56.66 | -5.8 |  |  | no edge shown yet |
| money_delta+money_moving | both | 689-959 | 41.8 | 42.3 | -0.5 | -111.52 | -6.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 110-173 | 38.9 | 38.4 | 0.5 | -5.14 | -1.8 |  |  | no edge shown yet |
| money_delta+money_level | both | 266-284 | 48.4 | 47.1 | 1.3 | -19.84 | -3.6 |  |  | no edge shown yet |
| money_delta+pin_value | both | 200-184 | 52.1 | 47.0 | 5.1 | +21.52 | 5.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 683-948 | 41.9 | 42.3 | -0.4 | -106.25 | -6.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 323-491 | 39.7 | 39.3 | 0.3 | -36.13 | -4.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 391-572 | 40.6 | 40.6 | -0.0 | -52.22 | -5.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 228-338 | 40.3 | 40.7 | -0.4 | -53.12 | -9.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 367-432 | 45.9 | 42.5 | 3.4 | +28.78 | 3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 189-258 | 42.3 | 39.0 | 3.3 | +19.86 | 4.4 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| book_lag+sharp_gap | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_delta+pin_move | both | 330-373 | 46.9 | 45.1 | 1.8 | -1.2 | -0.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 134-109 | 55.1 | 46.5 | 8.6 | +19.19 | 7.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 220-299 | 42.4 | 40.6 | 1.8 | -13.4 | -2.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 305-394 | 43.6 | 42.4 | 1.2 | -35.56 | -5.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 102-110 | 48.1 | 47.8 | 0.3 | -5.77 | -2.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 213-510 | 29.5 | 27.7 | 1.7 | -68.76 | -9.5 |  |  | no edge shown yet |
| rlm_quiet | spread | 175-175 | 50.0 | 50.8 | -0.8 | -12.42 | -3.5 |  |  | no edge shown yet |
| rlm_quiet | total | 345-357 | 49.1 | 49.9 | -0.8 | -38.96 | -5.5 |  |  | DROP: below break-even |
| pin_move | moneyline | 362-381 | 48.7 | 47.5 | 1.2 | +32.93 | 4.4 |  |  | no edge shown yet |
| pin_move | spread | 604-606 | 49.9 | 50.2 | -0.3 | -55.64 | -4.6 |  |  | DROP: below break-even |
| pin_move | total | 635-595 | 51.6 | 50.0 | 1.6 | -17.06 | -1.4 |  |  | no edge shown yet |
| money_delta | moneyline | 185-472 | 28.2 | 28.8 | -0.7 | -79.71 | -12.1 |  |  | DROP: below break-even |
| money_delta | spread | 335-337 | 49.9 | 50.6 | -0.7 | -32.89 | -4.9 |  |  | no edge shown yet |
| money_delta | total | 421-382 | 52.4 | 49.9 | 2.5 | +3.6 | 0.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 116-288 | 28.7 | 28.6 | 0.2 | -12.56 | -3.1 |  |  | no edge shown yet |
| pin_rlm | spread | 84-65 | 56.4 | 50.5 | 5.9 | +11.14 | 7.5 |  |  | no edge shown yet |
| pin_rlm | total | 215-174 | 55.3 | 49.9 | 5.4 | +23.41 | 6.0 |  |  | no edge shown yet |
| follow_move | moneyline | 913-800 | 53.3 | 51.2 | 2.1 | -119.01 | -6.9 |  |  | DROP: below break-even |
| follow_move | spread | 755-752 | 50.1 | 50.0 | 0.1 | -60.97 | -4.0 |  |  | DROP: below break-even |
| follow_move | total | 926-889 | 51.0 | 50.0 | 1.0 | -44.97 | -2.5 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 140-341 | 29.1 | 28.8 | 0.3 | -45.25 | -9.4 |  |  | no edge shown yet |
| rlm_ratio | spread | 114-113 | 50.2 | 50.4 | -0.1 | -9.41 | -4.1 |  |  | no edge shown yet |
| rlm_ratio | total | 333-289 | 53.5 | 49.9 | 3.6 | +16.47 | 2.6 |  |  | no edge shown yet |
| money_level | moneyline | 1321-542 | 70.9 | 68.8 | 2.1 | -97.58 | -5.2 |  |  | DROP: below break-even |
| money_level | spread | 985-949 | 50.9 | 49.5 | 1.4 | -61.76 | -3.2 |  |  | no edge shown yet |
| money_level | total | 1053-1044 | 50.2 | 50.1 | 0.1 | -94.65 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 721-1005 | 41.8 | 43.5 | -1.8 | -210.33 | -12.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 954-951 | 50.1 | 49.8 | 0.3 | -90.17 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | total | 995-1023 | 49.3 | 50.0 | -0.7 | -116.07 | -5.8 |  |  | DROP: below break-even |
| money_moving | moneyline | 734-985 | 42.7 | 44.2 | -1.5 | -194.84 | -11.3 |  |  | DROP: below break-even |
| money_moving | spread | 955-950 | 50.1 | 49.8 | 0.4 | -88.36 | -4.6 |  |  | DROP: below break-even |
| money_moving | total | 987-1042 | 48.6 | 50.0 | -1.3 | -142.57 | -7.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 46-126 | 26.7 | 34.3 | -7.5 | +8.47 | 4.9 |  |  | no edge shown yet |
| pin_value | spread | 500-441 | 53.1 | 49.9 | 3.2 | -6.12 | -0.7 |  |  | no edge shown yet |
| pin_value | total | 576-492 | 53.9 | 50.0 | 3.9 | +24.91 | 2.3 |  |  | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.8 | -18.5 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 486-564 | 46.3 | 52.3 | -6.0 | -164.38 | -15.7 |  |  | DROP: below break-even |
| consensus_gap | spread | 204-182 | 52.8 | 49.5 | 3.3 | -7.2 | -1.9 |  |  | no edge shown yet |
| consensus_gap | total | 280-244 | 53.4 | 50.0 | 3.4 | +5.26 | 1.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 504-287 | 63.7 | 63.8 | -0.1 | -64.92 | -8.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 489-285 | 63.2 | 63.4 | -0.3 | -68.04 | -8.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 679-951 | 41.7 | 43.4 | -1.8 | -182.99 | -11.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 164-156 | 51.2 | 57.0 | -5.8 | -50.48 | -15.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 14-83 | 14.4 | 28.5 | -14.1 | -46.59 | -48.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 213-510 | 29.5 | 27.7 | 1.7 | -68.76 | -9.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 386-179 | 68.3 | 70.0 | -1.7 | -22.5 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 186-292 | 38.9 | 47.9 | -9.0 | -63.3 | -13.2 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 638-245 | 72.3 | 69.4 | 2.9 | -47.52 | -5.4 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 358-443 | 44.7 | 45.0 | -0.3 | -70.54 | -8.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 163-433 | 27.3 | 28.5 | -1.2 | -64.44 | -10.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 162-429 | 27.4 | 28.5 | -1.1 | -61.59 | -10.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 180-298 | 37.7 | 46.7 | -9.1 | -67.58 | -14.1 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 354-445 | 44.3 | 44.5 | -0.2 | -73.2 | -9.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 111-293 | 27.5 | 27.5 | -0.1 | -30.66 | -7.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 114-296 | 27.8 | 27.4 | 0.4 | -31.72 | -7.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 96-79 | 54.9 | 56.7 | -1.8 | +14.18 | 8.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 18-55 | 24.7 | 29.6 | -4.9 | -6.77 | -9.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 12-58 | 17.1 | 29.0 | -11.9 | -24.44 | -34.9 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 290-288 | 50.2 | 47.9 | 2.3 | +28.08 | 4.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 92-181 | 33.7 | 28.9 | 4.8 | +13.91 | 5.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 140-341 | 29.1 | 28.8 | 0.3 | -45.25 | -9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 158-234 | 40.3 | 40.6 | -0.3 | +24.17 | 6.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 114-277 | 29.2 | 28.5 | 0.7 | -4.26 | -1.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 137-327 | 29.5 | 28.9 | 0.7 | -35.67 | -7.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 94-182 | 34.1 | 28.9 | 5.1 | +40.53 | 14.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 108-169 | 39.0 | 27.9 | 11.1 | +52.57 | 19.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 79-138 | 36.4 | 29.4 | 7.0 | +34.66 | 16.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 155-242 | 39.0 | 40.1 | -1.1 | +16.43 | 4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 69-151 | 31.4 | 27.5 | 3.9 | +16.46 | 7.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 92-181 | 33.7 | 28.9 | 4.8 | +13.91 | 5.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 116-288 | 28.7 | 28.6 | 0.2 | -12.56 | -3.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 104-279 | 27.2 | 27.3 | -0.2 | -25.72 | -6.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 140-341 | 29.1 | 28.8 | 0.3 | -45.25 | -9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 31-125 | 19.9 | 28.8 | -9.0 | -26.8 | -17.2 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-75 | 27.2 | 33.3 | -6.1 | +8.17 | 7.9 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 57-123 | 31.7 | 30.1 | 1.5 | -0.22 | -0.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 62-172 | 26.5 | 29.0 | -2.5 | -30.74 | -13.1 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-45 | 16.7 | 27.1 | -10.4 | -9.8 | -18.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-77 | 23.8 | 31.6 | -7.9 | +6.43 | 6.4 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 15-30 | 33.3 | 39.3 | -6.0 | -3.54 | -7.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-33 | 19.5 | 27.1 | -7.6 | -6.29 | -15.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-81 | 22.9 | 32.3 | -9.5 | +2.43 | 2.3 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 95-216 | 30.5 | 30.5 | 0.1 | -47.41 | -15.2 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 37-62 | 37.4 | 33.6 | 3.8 | -5.22 | -5.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 75-188 | 28.5 | 29.7 | -1.2 | -39.44 | -15.0 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 198-128 | 60.7 | 67.2 | -6.4 | -28.05 | -8.6 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-32 | 41.8 | 34.6 | 7.2 | -4.99 | -9.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 30-47 | 39.0 | 36.0 | 2.9 | -11.56 | -15.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 73-173 | 29.7 | 28.2 | 1.5 | -30.86 | -12.5 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.4 | -18.6 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 8-24 | 25.0 | 38.5 | -13.5 | -5.54 | -17.3 |  |  | no edge shown yet |
| pin_value+rlm_quiet | moneyline | 5-16 | 23.8 | 27.1 | -3.3 | +0.44 | 2.1 |  |  | keep collecting (21/30) |
| pin_value+rlm_ratio | moneyline | 3-13 | 18.8 | 27.1 | -8.3 | -8.48 | -53.0 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | spread | 64-47 | 57.7 | 49.4 | 8.3 | +7.94 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 100-96 | 51.0 | 49.4 | 1.6 | -10.23 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 64-64 | 50.0 | 49.8 | 0.2 | -8.88 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 144-113 | 56.0 | 49.6 | 6.5 | +10.32 | 4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 100-97 | 50.8 | 49.4 | 1.3 | -11.29 | -5.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 404-391 | 50.8 | 49.8 | 1.0 | -23.77 | -3.0 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 395-390 | 50.3 | 50.2 | 0.1 | -28.64 | -3.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 64-51 | 55.7 | 50.5 | 5.1 | +7.17 | 6.2 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 155-119 | 56.6 | 49.9 | 6.7 | +16.73 | 6.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 114-113 | 50.2 | 50.4 | -0.1 | -9.41 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 402-393 | 50.6 | 49.8 | 0.7 | -27.42 | -3.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 332-324 | 50.6 | 50.0 | 0.6 | -23.63 | -3.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 82-65 | 55.8 | 50.5 | 5.3 | +9.31 | 6.3 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 238-223 | 51.6 | 49.7 | 1.9 | -17.13 | -3.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 112-112 | 50.0 | 50.3 | -0.3 | -10.34 | -4.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 942-938 | 50.1 | 49.8 | 0.3 | -88.14 | -4.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 84-65 | 56.4 | 50.5 | 5.9 | +11.14 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 225-209 | 51.8 | 50.1 | 1.8 | -11.76 | -2.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 76-65 | 53.9 | 50.4 | 3.5 | +3.96 | 2.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 333-324 | 50.7 | 50.0 | 0.7 | -22.71 | -3.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 29-23 | 55.8 | 50.6 | 5.2 | +2.46 | 4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 64-51 | 55.7 | 50.5 | 5.1 | +7.17 | 6.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 84-65 | 56.4 | 50.5 | 5.9 | +11.14 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 24-18 | 57.1 | 50.3 | 6.8 | +2.91 | 6.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 239-224 | 51.6 | 49.7 | 1.9 | -17.36 | -3.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 114-113 | 50.2 | 50.4 | -0.1 | -9.41 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 383-374 | 50.6 | 49.6 | 1.0 | -26.09 | -3.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 64-65 | 49.6 | 50.1 | -0.5 | -7.02 | -5.4 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 740-719 | 50.7 | 49.5 | 1.2 | -52.18 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 109-97 | 52.9 | 49.1 | 3.8 | -3.51 | -1.7 |  |  | no edge shown yet |
| money_level+money_moving | spread | 736-713 | 50.8 | 49.5 | 1.2 | -49.79 | -3.4 |  |  | no edge shown yet |
| money_level+pin_move | spread | 309-308 | 50.1 | 49.8 | 0.3 | -28.87 | -4.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 246-224 | 52.3 | 49.5 | 2.9 | -11.55 | -2.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 27-25 | 51.9 | 50.4 | 1.5 | -1.79 | -3.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 126-130 | 49.2 | 50.6 | -1.4 | -15.04 | -5.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 109-110 | 49.8 | 50.2 | -0.4 | -11.84 | -5.4 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 204-217 | 48.5 | 50.4 | -2.0 | -32.98 | -7.8 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 87-66 | 56.9 | 50.5 | 6.4 | +10.22 | 6.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 199-213 | 48.3 | 50.4 | -2.1 | -33.56 | -8.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 175-175 | 50.0 | 50.8 | -0.8 | -12.42 | -3.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 35-25 | 58.3 | 50.8 | 7.5 | +6.99 | 11.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 61-54 | 53.0 | 50.8 | 2.2 | +1.86 | 1.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 46-30 | 60.5 | 50.1 | 10.4 | +11.57 | 15.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 102-108 | 48.6 | 50.8 | -2.2 | -15.44 | -7.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 47-59 | 44.3 | 50.4 | -6.1 | -16.81 | -15.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 39-37 | 51.3 | 50.7 | 0.6 | -1.87 | -2.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 53-54 | 49.5 | 50.9 | -1.4 | -5.12 | -4.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 64-53 | 54.7 | 50.8 | 3.9 | +5.6 | 4.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 92-93 | 49.7 | 50.9 | -1.2 | -7.64 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 22-14 | 61.1 | 51.1 | 10.0 | +6.17 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 10-10 | 50.0 | 50.9 | -0.9 | -1.41 | -7.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.7 | -4.7 | -6.74 | -13.5 |  |  | no edge shown yet |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_delta | total | 234-213 | 52.3 | 49.9 | 2.4 | +1.2 | 0.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 533-556 | 48.9 | 50.0 | -1.1 | -74.17 | -6.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 531-542 | 49.5 | 50.0 | -0.6 | -61.76 | -5.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 960-999 | 49.0 | 50.0 | -1.0 | -124.06 | -6.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 153-151 | 50.3 | 50.1 | 0.2 | -15.92 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 84-67 | 55.6 | 50.0 | 5.6 | +7.65 | 5.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 159-134 | 54.3 | 50.0 | 4.2 | +7.24 | 2.5 |  |  | no edge shown yet |
| follow_move+money_moving | total | 574-588 | 49.4 | 50.0 | -0.6 | -64.86 | -5.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 588-592 | 49.8 | 50.0 | -0.1 | -55.97 | -4.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 346-322 | 51.8 | 50.1 | 1.7 | -9.64 | -1.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 310-274 | 53.1 | 50.1 | 3.0 | +2.16 | 0.4 |  |  | no edge shown yet |
| pin_move+pin_value | total | 279-233 | 54.5 | 50.0 | 4.5 | +17.68 | 3.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 345-357 | 49.1 | 49.9 | -0.8 | -38.96 | -5.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 391-389 | 50.1 | 50.0 | 0.2 | -32.83 | -4.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 224-233 | 49.0 | 49.9 | -0.9 | -26.8 | -5.9 |  |  | no edge shown yet |
| money_delta+money_moving | total | 322-309 | 51.0 | 49.9 | 1.1 | -14.11 | -2.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 486-464 | 51.2 | 50.1 | 1.1 | -24.76 | -2.6 |  |  | no edge shown yet |
| follow_move+pin_value | total | 242-193 | 55.6 | 50.0 | 5.6 | +24.54 | 5.6 |  |  | no edge shown yet |
| money_moving+pin_value | total | 252-226 | 52.7 | 50.0 | 2.7 | +0.67 | 0.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 255-230 | 52.6 | 50.0 | 2.6 | -0.6 | -0.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 133-114 | 53.8 | 50.0 | 3.8 | +4.63 | 1.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 135-112 | 54.7 | 50.0 | 4.6 | +8.46 | 3.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 112-79 | 58.6 | 50.1 | 8.6 | +20.49 | 10.7 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | total | 52-23 | 69.3 | 50.0 | 19.4 | +23.45 | 31.3 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 49.9 | 13.3 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 102-111 | 47.9 | 49.9 | -2.0 | -17.13 | -8.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 322-306 | 51.3 | 49.9 | 1.4 | -11.11 | -1.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 216-226 | 48.9 | 49.9 | -1.0 | -27.16 | -6.1 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 120-112 | 51.7 | 50.0 | 1.8 | -2.78 | -1.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 171-142 | 54.6 | 49.9 | 4.7 | +14.46 | 4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 394-390 | 50.3 | 50.0 | 0.3 | -30.97 | -3.9 |  |  | no edge shown yet |
| follow_move+pin_move | total | 479-459 | 51.1 | 50.0 | 1.1 | -22.56 | -2.4 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 74-67 | 52.5 | 49.9 | 2.6 | +0.53 | 0.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-15 | 58.3 | 50.0 | 8.4 | +3.81 | 10.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 37-15 | 71.2 | 50.0 | 21.2 | +18.03 | 34.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 180-147 | 55.0 | 49.9 | 5.1 | +18.55 | 5.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 333-289 | 53.5 | 49.9 | 3.6 | +16.47 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 65-47 | 58.0 | 49.9 | 8.1 | +12.6 | 11.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 113-85 | 57.1 | 50.0 | 7.1 | +17.83 | 9.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 209-169 | 55.3 | 49.9 | 5.4 | +22.86 | 6.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 323-282 | 53.4 | 49.9 | 3.5 | +14.29 | 2.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 215-174 | 55.3 | 49.9 | 5.4 | +23.41 | 6.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 193-154 | 55.6 | 49.9 | 5.7 | +23.23 | 6.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 76-53 | 58.9 | 49.9 | 9.0 | +15.88 | 12.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 180-147 | 55.0 | 49.9 | 5.1 | +18.55 | 5.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 215-174 | 55.3 | 49.9 | 5.4 | +23.41 | 6.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 77-53 | 59.2 | 49.9 | 9.3 | +16.64 | 12.8 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 333-289 | 53.5 | 49.9 | 3.6 | +16.47 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 119-90 | 56.9 | 49.9 | 7.0 | +19.21 | 9.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 183-147 | 55.5 | 49.9 | 5.5 | +20.68 | 6.3 |  |  | no edge shown yet |
| money_delta+pin_value | total | 104-73 | 58.8 | 49.9 | 8.8 | +21.1 | 11.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 167-170 | 49.6 | 49.9 | -0.4 | -16.14 | -4.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 98-93 | 51.3 | 49.9 | 1.4 | -2.78 | -1.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 184-187 | 49.6 | 49.9 | -0.3 | -17.4 | -4.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 441-650 | 40.4 | -0.4 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 182-262 | 41.0 | -0.3 | -10.2 |  |
| rlm_quiet | close | <1k bets | 110-130 | 45.8 | 4.2 | 5.6 |  |
| rlm_quiet | close | pin $1-2k | 236-315 | 42.8 | -0.5 | -4.9 |  |
| rlm_quiet | close | pin $2k+ | 200-280 | 41.7 | 5.5 | -0.9 |  |
| rlm_quiet | close | pin limit <$1k | 125-114 | 52.3 | 2.6 | 3.5 |  |
| pin_move | close | 1-3k bets | 1001-949 | 51.3 | 2.1 | 1.0 |  |
| pin_move | close | 3k+ bets | 399-450 | 47.0 | -2.9 | -9.0 |  |
| pin_move | close | <1k bets | 201-180 | 52.8 | 2.8 | 5.4 |  |
| pin_move | close | pin $1-2k | 749-717 | 51.1 | 1.2 | 0.7 |  |
| pin_move | close | pin $2k+ | 587-621 | 48.6 | -0.2 | -4.8 |  |
| pin_move | close | pin limit <$1k | 265-244 | 52.1 | 2.2 | 1.7 |  |
| money_delta | close | 1-3k bets | 582-731 | 44.3 | 0.4 | -6.9 |  |
| money_delta | close | 3k+ bets | 249-312 | 44.4 | 1.2 | -2.8 |  |
| money_delta | close | <1k bets | 110-148 | 42.6 | -0.2 | -0.8 |  |
| money_delta | close | pin $1-2k | 340-365 | 48.2 | 2.8 | 1.9 |  |
| money_delta | close | pin $2k+ | 247-357 | 40.9 | 0.8 | -8.7 |  |
| money_delta | close | pin limit <$1k | 143-126 | 53.2 | 3.4 | 3.6 |  |
| pin_rlm | close | 1-3k bets | 259-322 | 44.6 | 3.8 | 4.3 |  |
| pin_rlm | close | 3k+ bets | 100-150 | 40.0 | -0.9 | -11.3 |  |
| pin_rlm | close | <1k bets | 56-55 | 50.5 | 9.5 | 22.7 |  |
| pin_rlm | close | pin $1-2k | 187-218 | 46.2 | 3.0 | 6.7 |  |
| pin_rlm | close | pin $2k+ | 129-236 | 35.3 | 1.1 | -10.8 |  |
| pin_rlm | close | pin limit <$1k | 99-73 | 57.6 | 8.2 | 19.8 |  |
| follow_move | close | 1-3k bets | 1618-1505 | 51.8 | 1.7 | -3.8 |  |
| follow_move | close | 3k+ bets | 592-618 | 48.9 | -1.8 | -8.6 |  |
| follow_move | close | <1k bets | 384-315 | 54.9 | 3.5 | 0.1 |  |
| follow_move | close | pin $1-2k | 828-835 | 49.8 | -0.3 | -4.9 |  |
| follow_move | close | pin $2k+ | 719-648 | 52.6 | 2.2 | -1.8 |  |
| follow_move | close | pin limit <$1k | 319-292 | 52.2 | 2.1 | 0.6 |  |
| rlm_ratio | close | 1-3k bets | 369-477 | 43.6 | 1.2 | -3.8 |  |
| rlm_ratio | close | 3k+ bets | 134-185 | 42.0 | -0.2 | -9.3 |  |
| rlm_ratio | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| rlm_ratio | close | pin $1-2k | 221-240 | 47.9 | 3.6 | 5.0 |  |
| rlm_ratio | close | pin $2k+ | 127-198 | 39.1 | 2.9 | -8.4 |  |
| rlm_ratio | close | pin limit <$1k | 118-95 | 55.4 | 5.8 | 9.9 |  |
| money_level | close | 1-3k bets | 2113-1533 | 58.0 | 2.1 | -3.0 |  |
| money_level | close | 3k+ bets | 782-654 | 54.5 | -1.0 | -5.7 |  |
| money_level | close | <1k bets | 464-343 | 57.5 | 1.1 | -7.0 |  |
| money_level | close | pin $1-2k | 994-894 | 52.6 | -1.2 | -6.9 |  |
| money_level | close | pin $2k+ | 931-702 | 57.0 | -1.1 | -5.6 |  |
| money_level | close | pin limit <$1k | 358-348 | 50.7 | 0.4 | -3.9 |  |
| sharp_gap | close | 1-3k bets | 1655-1836 | 47.4 | -0.6 | -7.8 |  |
| sharp_gap | close | 3k+ bets | 634-762 | 45.4 | -2.0 | -8.1 |  |
| sharp_gap | close | <1k bets | 381-377 | 50.3 | 1.5 | -3.7 |  |
| sharp_gap | close | pin $1-2k | 851-962 | 46.9 | -1.2 | -5.7 |  |
| sharp_gap | close | pin $2k+ | 705-871 | 44.7 | -1.4 | -8.1 |  |
| sharp_gap | close | pin limit <$1k | 346-329 | 51.3 | 1.4 | 0.3 |  |
| money_moving | close | 1-3k bets | 1662-1836 | 47.5 | -0.6 | -7.9 |  |
| money_moving | close | 3k+ bets | 641-760 | 45.8 | -2.3 | -8.7 |  |
| money_moving | close | <1k bets | 373-377 | 49.7 | 1.2 | -3.4 |  |
| money_moving | close | pin $1-2k | 855-963 | 47.0 | -1.4 | -5.7 |  |
| money_moving | close | pin $2k+ | 716-861 | 45.4 | -0.8 | -7.2 |  |
| money_moving | close | pin limit <$1k | 338-342 | 49.7 | -0.1 | -2.5 |  |
| pin_value | close | 1-3k bets | 710-657 | 51.9 | 3.3 | 2.4 |  |
| pin_value | close | 3k+ bets | 252-276 | 47.7 | -1.5 | -7.8 |  |
| pin_value | close | <1k bets | 158-125 | 55.8 | 7.4 | 12.1 |  |
| pin_value | close | pin $1-2k | 531-525 | 50.3 | 1.4 | -1.7 |  |
| pin_value | close | pin $2k+ | 318-329 | 49.1 | 1.6 | 0.2 |  |
| pin_value | close | pin limit <$1k | 273-205 | 57.1 | 7.1 | 9.2 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-2 | 33.3 | -18.5 | -37.4 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.2 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 590-594 | 49.8 | -1.2 | -9.9 |  |
| consensus_gap | close | 3k+ bets | 259-232 | 52.7 | -0.0 | 1.4 |  |
| consensus_gap | close | <1k bets | 120-161 | 42.7 | -6.6 | -19.1 |  |
| consensus_gap | close | pin $1-2k | 289-262 | 52.5 | 0.6 | 2.7 |  |
| consensus_gap | close | pin $2k+ | 299-252 | 54.3 | -0.6 | -0.5 |  |
| consensus_gap | close | pin limit <$1k | 104-90 | 53.6 | 3.6 | 3.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 198-175 | 53.1 | 1.2 | -4.1 |  |
| consensus_gap+money_level | close | 1-3k bets | 405-235 | 63.3 | 2.7 | 1.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 256-302 | 45.9 | -2.6 | -10.1 |  |
| consensus_gap+pin_move | close | 1-3k bets | 147-123 | 54.4 | 3.1 | 6.5 |  |
| consensus_gap+pin_value | close | 1-3k bets | 208-203 | 50.6 | 3.7 | 2.5 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 256-305 | 45.6 | -2.5 | -10.3 |  |
| follow_move+money_level | close | 1-3k bets | 961-670 | 58.9 | 2.8 | -2.2 |  |
| follow_move+money_moving | close | 1-3k bets | 847-892 | 48.7 | 0.5 | -4.9 |  |
| follow_move+pin_move | close | 1-3k bets | 724-694 | 51.1 | 1.9 | -0.4 |  |
| follow_move+pin_value | close | 1-3k bets | 255-209 | 55.0 | 5.6 | 6.0 |  |
| follow_move+sharp_gap | close | 1-3k bets | 855-896 | 48.8 | 0.6 | -4.6 |  |
| money_level+money_moving | close | 1-3k bets | 1126-954 | 54.1 | 1.1 | -4.0 |  |
| money_level+pin_move | close | 1-3k bets | 547-462 | 54.2 | 1.2 | -1.4 |  |
| money_level+pin_value | close | 1-3k bets | 368-309 | 54.4 | 4.3 | 1.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 1114-949 | 54.0 | 1.1 | -4.0 |  |
| money_moving+pin_move | close | 1-3k bets | 573-576 | 49.9 | 2.0 | 1.4 |  |
| money_moving+pin_value | close | 1-3k bets | 327-325 | 50.2 | 2.2 | -0.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1606-1783 | 47.4 | -0.6 | -7.5 |  |
| pin_move+pin_value | close | 1-3k bets | 325-282 | 53.5 | 4.0 | 2.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 577-579 | 49.9 | 2.1 | 1.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 331-334 | 49.8 | 1.9 | -1.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 441-650 | 40.4 | -0.4 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 239-367 | 39.4 | -0.9 | -7.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 60-105 | 36.4 | -2.3 | -14.4 |  |
| follow_move+money_delta | close | 1-3k bets | 291-342 | 46.0 | 1.5 | -5.7 |  |
| money_delta+money_level | close | 1-3k bets | 177-175 | 50.3 | 2.3 | 0.3 |  |
| money_delta+money_moving | close | 1-3k bets | 425-596 | 41.6 | -0.9 | -9.9 |  |
| money_delta+pin_value | close | 1-3k bets | 125-115 | 52.1 | 5.3 | 5.4 |  |
| money_delta+sharp_gap | close | 1-3k bets | 423-592 | 41.7 | -0.9 | -9.7 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 214-220 | 49.3 | 4.1 | 3.0 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 33-53 | 38.4 | 0.7 | -1.1 |  |
| money_level+pin_rlm | close | 1-3k bets | 89-65 | 57.8 | 10.2 | 11.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 246-256 | 49.0 | 6.2 | 10.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 71-69 | 50.7 | 5.4 | 7.2 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 259-322 | 44.6 | 3.8 | 4.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 137-183 | 42.8 | 2.1 | -3.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 253-314 | 44.6 | 3.8 | 4.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 40-56 | 41.7 | 2.4 | -2.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 369-477 | 43.6 | 1.2 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 191-253 | 43.0 | 0.4 | -8.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 140-130 | 51.9 | 4.0 | 0.3 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 360-465 | 43.6 | 1.2 | -3.5 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 215-220 | 49.4 | 5.7 | 7.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 66-55 | 54.5 | 6.8 | 4.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 369-477 | 43.6 | 1.2 | -3.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 31-73 | 29.8 | -6.6 | -25.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 203-237 | 46.1 | 4.2 | 2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 233-363 | 39.1 | -1.1 | -7.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 218-264 | 45.2 | 2.8 | 1.1 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 109-166 | 39.6 | 1.1 | -1.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 203-237 | 46.1 | 4.2 | 2.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 191-315 | 37.7 | -1.3 | -7.3 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 136-211 | 39.2 | -1.6 | -14.1 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 58-64 | 47.5 | 0.4 | -0.6 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 102-77 | 57.0 | 1.4 | 0.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 113-127 | 47.1 | -2.7 | 4.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 77-64 | 54.6 | 0.1 | -0.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-19 | 36.7 | -5.2 | -17.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 88-81 | 52.1 | 3.7 | 5.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 7.6 | 7.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 110-128 | 46.2 | -2.5 | 4.6 |  |
| follow_move+money_moving | close | 3k+ bets | 300-372 | 44.6 | -4.0 | -13.4 |  |
| follow_move+pin_move | close | 3k+ bets | 305-319 | 48.9 | -1.1 | -5.0 |  |
| follow_move+pin_rlm | close | 3k+ bets | 88-106 | 45.4 | 3.2 | -0.4 |  |
| follow_move+pin_value | close | 3k+ bets | 92-96 | 48.9 | -0.8 | -7.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 134-185 | 42.0 | -0.2 | -9.3 |  |
| follow_move+sharp_gap | close | 3k+ bets | 298-375 | 44.3 | -3.7 | -12.9 |  |
| money_moving+pin_move | close | 3k+ bets | 207-272 | 43.2 | -5.2 | -14.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 96-142 | 40.3 | -0.5 | -10.2 |  |
| money_moving+pin_value | close | 3k+ bets | 119-152 | 43.9 | -4.7 | -12.4 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 128-177 | 42.0 | -0.4 | -9.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 611-732 | 45.5 | -2.1 | -8.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 95-123 | 43.6 | 0.6 | -4.1 |  |
| pin_move+pin_value | close | 3k+ bets | 118-135 | 46.6 | -3.0 | -11.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 89-103 | 46.4 | 2.7 | -0.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 204-278 | 42.3 | -5.7 | -14.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 27-33 | 45.0 | -2.5 | -14.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 88-106 | 45.4 | 3.2 | -0.4 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 100-150 | 40.0 | -0.9 | -11.3 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 25-25 | 50.0 | 1.3 | -4.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 120-153 | 44.0 | -4.7 | -12.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 134-185 | 42.0 | -0.2 | -9.3 |  |
| follow_move+money_delta | close | 3k+ bets | 108-155 | 41.1 | -2.4 | -12.4 |  |
| money_level+money_moving | close | 3k+ bets | 404-400 | 50.2 | -2.6 | -8.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 392-395 | 49.8 | -2.6 | -8.5 |  |
| follow_move+money_level | close | 3k+ bets | 328-284 | 53.6 | -3.1 | -9.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 42-43 | 49.4 | 2.9 | -1.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 163-125 | 56.6 | -3.5 | -7.4 |  |
| money_level+pin_move | close | 3k+ bets | 200-203 | 49.6 | -4.7 | -11.2 |  |
| money_level+pin_value | close | 3k+ bets | 128-141 | 47.6 | -2.9 | -11.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 22-29 | 43.1 | 3.4 | -7.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 182-262 | 41.0 | -0.3 | -10.2 |  |
| money_delta+money_moving | close | 3k+ bets | 185-248 | 42.7 | 0.4 | -3.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 78-126 | 38.2 | -1.4 | -12.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 97-157 | 38.2 | -2.7 | -15.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 93-152 | 38.0 | -3.2 | -16.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 38-39 | 49.4 | 10.1 | 30.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 58-89 | 39.5 | -0.8 | -10.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 181-241 | 42.9 | 0.8 | -2.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 105-130 | 44.7 | 2.3 | -1.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-73 | 40.7 | 0.9 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 27-36 | 42.9 | -5.8 | -18.0 |  |
| money_delta+money_level | close | 3k+ bets | 67-76 | 46.9 | 1.1 | -6.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 28-28 | 50.0 | 5.9 | 2.5 |  |
| money_delta+pin_value | close | 3k+ bets | 53-56 | 48.6 | 1.4 | -4.8 |  |
| money_delta+pin_move | close | 3k+ bets | 88-114 | 43.6 | -1.5 | -7.1 |  |
| money_delta+pin_rlm | close | 3k+ bets | 59-81 | 42.1 | 1.5 | -3.7 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 72-95 | 43.1 | 1.2 | -4.0 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.2 | 87.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| money_level+money_moving | close | <1k bets | 243-198 | 55.1 | 1.4 | -7.0 |  |
| money_level+sharp_gap | close | <1k bets | 254-198 | 56.2 | 2.1 | -6.3 |  |
| money_moving+sharp_gap | close | <1k bets | 364-369 | 49.7 | 1.2 | -3.3 |  |
| consensus_gap+money_level | close | <1k bets | 80-66 | 54.8 | -5.5 | -17.7 |  |
| consensus_gap+money_moving | close | <1k bets | 50-73 | 40.7 | -7.6 | -18.1 |  |
| consensus_gap+pin_move | close | <1k bets | 20-23 | 46.5 | -7.0 | -9.4 |  |
| consensus_gap+pin_value | close | <1k bets | 34-38 | 47.2 | 0.9 | 8.0 |  |
| consensus_gap+sharp_gap | close | <1k bets | 49-74 | 39.8 | -7.9 | -19.0 |  |
| money_level+pin_move | close | <1k bets | 106-90 | 54.1 | 0.7 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 73-63 | 53.7 | 3.5 | 0.8 |  |
| money_moving+pin_move | close | <1k bets | 101-96 | 51.3 | 3.6 | 10.8 |  |
| money_moving+pin_value | close | <1k bets | 68-48 | 58.6 | 10.8 | 22.8 |  |
| pin_move+pin_value | close | <1k bets | 76-54 | 58.5 | 9.0 | 13.9 |  |
| pin_move+sharp_gap | close | <1k bets | 101-96 | 51.3 | 3.4 | 9.1 |  |
| pin_value+sharp_gap | close | <1k bets | 67-47 | 58.8 | 10.8 | 23.2 |  |
| follow_move+money_delta | close | <1k bets | 56-62 | 47.5 | 3.7 | 6.0 |  |
| follow_move+money_moving | close | <1k bets | 189-155 | 54.9 | 5.6 | 5.8 |  |
| follow_move+pin_move | close | <1k bets | 135-121 | 52.7 | 2.7 | 6.8 |  |
| follow_move+sharp_gap | close | <1k bets | 191-156 | 55.0 | 5.3 | 4.1 |  |
| money_delta+money_moving | close | <1k bets | 79-115 | 40.7 | -0.4 | 1.2 |  |
| money_delta+pin_move | close | <1k bets | 28-39 | 41.8 | -2.7 | 0.2 |  |
| money_delta+sharp_gap | close | <1k bets | 79-115 | 40.7 | -0.4 | 1.2 |  |
| follow_move+rlm_quiet | close | <1k bets | 110-130 | 45.8 | 4.2 | 5.6 |  |
| follow_move+rlm_ratio | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 34-38 | 47.2 | 6.4 | 15.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 42-46 | 47.7 | 5.5 | 11.6 |  |
| money_moving+rlm_quiet | close | <1k bets | 65-57 | 53.3 | 11.8 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 84-79 | 51.5 | 9.0 | 15.9 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 54-50 | 51.9 | 11.9 | 25.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 63-59 | 51.6 | 10.1 | 21.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 84-81 | 50.9 | 8.5 | 14.5 |  |
| follow_move+money_level | close | <1k bets | 218-126 | 63.4 | 5.1 | -0.6 |  |
| consensus_gap+money_delta | close | <1k bets | 12-29 | 29.3 | -6.6 | -11.3 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 3.2 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 24-35 | 40.7 | 0.6 | 5.2 |  |
| money_moving+pin_rlm | close | <1k bets | 56-55 | 50.5 | 9.5 | 22.7 |  |
| pin_rlm+sharp_gap | close | <1k bets | 56-55 | 50.5 | 9.5 | 22.7 |  |
| money_delta+pin_value | close | <1k bets | 22-13 | 62.9 | 15.8 | 39.6 |  |
| consensus_gap+follow_move | close | <1k bets | 40-30 | 57.1 | 0.5 | -9.9 |  |
| follow_move+pin_rlm | close | <1k bets | 45-36 | 55.6 | 13.6 | 35.6 |  |
| follow_move+pin_value | close | <1k bets | 58-30 | 65.9 | 16.6 | 25.9 |  |
| pin_move+pin_rlm | close | <1k bets | 52-42 | 55.3 | 11.8 | 32.2 |  |
| pin_move+rlm_quiet | close | <1k bets | 44-38 | 53.7 | 10.0 | 33.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 44-34 | 56.4 | 12.4 | 35.7 |  |
| pin_rlm+pin_value | close | <1k bets | 15-7 | 68.2 | 23.6 | 48.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 30-19 | 61.2 | 22.0 | 64.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 45-36 | 55.6 | 13.6 | 35.6 |  |
| pin_value+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 14.0 | 23.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 13-4 | 76.5 | 28.0 | 50.1 |  |
| money_delta+money_level | close | <1k bets | 22-33 | 40.0 | -5.2 | -21.3 |  |
| money_level+pin_rlm | close | <1k bets | 17-16 | 51.5 | 6.1 | 0.0 |  |
| money_level+rlm_ratio | close | <1k bets | 25-24 | 51.0 | 5.1 | -0.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.1 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.3 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 111-88 | 55.8 | 1.7 | 0.6 |  |
| consensus_gap+money_moving | close | pin $1-2k | 124-132 | 48.4 | -1.2 | 2.4 |  |
| consensus_gap+pin_move | close | pin $1-2k | 111-95 | 53.9 | 0.8 | 6.1 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-26 | 45.8 | 4.4 | 19.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 151-150 | 50.2 | 2.7 | 1.2 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-20 | 54.5 | 9.8 | 13.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 120-130 | 48.0 | -0.7 | 3.2 |  |
| follow_move+money_moving | close | pin $1-2k | 463-505 | 47.8 | -0.8 | -4.2 |  |
| follow_move+pin_move | close | pin $1-2k | 534-537 | 49.9 | 0.0 | -2.0 |  |
| follow_move+pin_rlm | close | pin $1-2k | 156-171 | 47.7 | 3.4 | 7.5 |  |
| follow_move+pin_value | close | pin $1-2k | 195-181 | 51.9 | 2.1 | -1.9 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 221-240 | 47.9 | 3.6 | 5.0 |  |
| follow_move+sharp_gap | close | pin $1-2k | 466-507 | 47.9 | -0.6 | -4.2 |  |
| money_moving+pin_move | close | pin $1-2k | 410-437 | 48.4 | -0.4 | -0.5 |  |
| money_moving+pin_rlm | close | pin $1-2k | 182-208 | 46.7 | 3.1 | 8.2 |  |
| money_moving+pin_value | close | pin $1-2k | 229-251 | 47.7 | -0.7 | -6.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 217-229 | 48.7 | 4.0 | 6.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 825-933 | 46.9 | -1.3 | -5.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 181-187 | 49.2 | 4.4 | 12.4 |  |
| pin_move+pin_value | close | pin $1-2k | 247-241 | 50.6 | 0.8 | -3.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 167-166 | 50.2 | 4.5 | 10.7 |  |
| pin_move+sharp_gap | close | pin $1-2k | 413-443 | 48.2 | -0.3 | -0.9 |  |
| pin_rlm+pin_value | close | pin $1-2k | 47-56 | 45.6 | -1.5 | -9.4 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 156-171 | 47.7 | 3.4 | 7.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 187-218 | 46.2 | 3.0 | 6.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 44-46 | 48.9 | -0.1 | -7.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 231-249 | 48.1 | -0.3 | -5.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 221-240 | 47.9 | 3.6 | 5.0 |  |
| follow_move+money_level | close | pin $1-2k | 475-412 | 53.6 | -0.6 | -5.9 |  |
| money_level+rlm_ratio | close | pin $1-2k | 83-71 | 53.9 | 6.4 | 4.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 532-548 | 49.3 | -2.2 | -8.9 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-24 | 40.0 | -2.7 | -13.3 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 236-315 | 42.8 | -0.5 | -4.9 |  |
| money_level+money_moving | close | pin $1-2k | 537-550 | 49.4 | -2.3 | -9.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 180-140 | 56.2 | -1.4 | -4.7 |  |
| money_level+pin_value | close | pin $1-2k | 269-249 | 51.9 | 1.8 | -2.8 |  |
| money_level+pin_move | close | pin $1-2k | 402-368 | 52.2 | -0.5 | -4.4 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 141-174 | 44.8 | 1.6 | 4.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 155-191 | 44.8 | 0.1 | 1.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 83-113 | 42.3 | -0.1 | 6.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 112-147 | 43.2 | 1.2 | 5.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 139-179 | 43.7 | 0.8 | 2.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 62-53 | 53.9 | 7.3 | 5.2 |  |
| follow_move+money_delta | close | pin $1-2k | 175-189 | 48.1 | 2.8 | 1.2 |  |
| money_delta+money_moving | close | pin $1-2k | 244-297 | 45.1 | 0.9 | -1.3 |  |
| money_delta+pin_move | close | pin $1-2k | 161-160 | 50.2 | 3.8 | 6.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 104-126 | 45.2 | 2.4 | 2.9 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 119-135 | 46.9 | 2.9 | 2.7 |  |
| money_delta+sharp_gap | close | pin $1-2k | 242-293 | 45.2 | 1.0 | -0.9 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.2 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 104-96 | 52.0 | 4.1 | 0.8 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-37 | 49.3 | 7.8 | 27.9 |  |
| money_delta+pin_value | close | pin $1-2k | 98-89 | 52.4 | 4.4 | 4.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 78-111 | 41.3 | -0.9 | -4.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-65 | 38.7 | -10.3 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 97-69 | 58.4 | 1.0 | -4.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 25-55 | 31.2 | -3.7 | -30.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 201-124 | 61.8 | -3.5 | -5.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 108-148 | 42.2 | -6.6 | -9.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 93-83 | 52.8 | -0.3 | -4.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 100-103 | 49.3 | 4.1 | 7.9 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-23 | 25.8 | -7.4 | -43.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 108-152 | 41.5 | -7.1 | -9.4 |  |
| follow_move+money_delta | close | pin $2k+ | 102-148 | 40.8 | 0.8 | -10.3 |  |
| follow_move+money_level | close | pin $2k+ | 403-267 | 60.1 | 0.3 | -3.0 |  |
| follow_move+money_moving | close | pin $2k+ | 325-371 | 46.7 | 0.4 | -6.8 |  |
| follow_move+pin_move | close | pin $2k+ | 447-425 | 51.3 | 2.3 | -0.1 |  |
| follow_move+pin_value | close | pin $2k+ | 93-80 | 53.8 | 5.7 | 7.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 127-198 | 39.1 | 2.9 | -8.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 319-373 | 46.1 | -0.0 | -7.4 |  |
| money_delta+money_level | close | pin $2k+ | 66-70 | 48.5 | 3.5 | -2.5 |  |
| money_delta+money_moving | close | pin $2k+ | 176-283 | 38.3 | 0.5 | -9.9 |  |
| money_delta+pin_move | close | pin $2k+ | 98-153 | 39.0 | -2.1 | -12.5 |  |
| money_delta+pin_value | close | pin $2k+ | 55-72 | 43.3 | -0.7 | -8.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 60-103 | 36.8 | 0.4 | -12.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 174-280 | 38.3 | 0.5 | -9.8 |  |
| money_level+money_moving | close | pin $2k+ | 486-453 | 51.8 | -1.5 | -5.9 |  |
| money_level+pin_move | close | pin $2k+ | 306-254 | 54.6 | -1.5 | -4.9 |  |
| money_level+pin_value | close | pin $2k+ | 148-144 | 50.7 | 0.4 | -6.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 45-44 | 50.6 | 5.3 | 0.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 481-459 | 51.2 | -2.0 | -6.4 |  |
| money_moving+pin_move | close | pin $2k+ | 304-356 | 46.1 | -0.0 | -5.7 |  |
| money_moving+pin_value | close | pin $2k+ | 157-181 | 46.4 | 0.0 | -1.5 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 127-196 | 39.3 | 3.2 | -7.8 |  |
| money_moving+sharp_gap | close | pin $2k+ | 696-852 | 45.0 | -1.1 | -7.5 |  |
| pin_move+pin_value | close | pin $2k+ | 141-138 | 50.5 | 1.9 | -3.4 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 103-131 | 44.0 | 6.6 | 3.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 300-360 | 45.5 | -0.6 | -6.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 19-20 | 48.7 | 5.5 | -4.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 157-185 | 45.9 | -0.6 | -2.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 127-198 | 39.1 | 2.9 | -8.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-47 | 23.0 | -10.2 | -37.6 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 13-29 | 31.0 | -1.8 | -34.0 |  |
| follow_move+pin_rlm | close | pin $2k+ | 103-151 | 40.6 | 5.6 | -2.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 200-280 | 41.7 | 5.5 | -0.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 129-233 | 35.6 | 1.5 | -10.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 95-158 | 37.5 | 4.2 | -7.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 114-161 | 41.5 | 5.2 | 0.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 141-181 | 43.8 | 6.4 | 3.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 62-116 | 34.8 | 3.8 | -7.0 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 103-151 | 40.6 | 5.6 | -2.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 129-236 | 35.3 | 1.1 | -10.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 72-137 | 34.4 | 3.2 | -10.0 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 94-159 | 37.2 | 3.6 | -8.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 63-134 | 32.0 | -1.9 | -17.4 |  |
| money_level+pin_rlm | close | pin $2k+ | 42-31 | 57.5 | 14.0 | 14.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 26-36 | 41.9 | 1.6 | -3.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 59-97 | 37.8 | 2.1 | -11.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 20-27 | 42.6 | -0.1 | 4.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 77-75 | 50.7 | 0.9 | -2.7 |  |
| money_level+money_moving | close | pin limit <$1k | 177-181 | 49.4 | -0.6 | -5.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 176-171 | 50.7 | 0.6 | -3.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 321-312 | 50.7 | 0.9 | -0.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 58-57 | 50.4 | 0.0 | -6.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 40-32 | 55.6 | 6.2 | 11.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 80-69 | 53.7 | 4.0 | 4.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 193-185 | 51.1 | 1.2 | -0.3 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 203-186 | 52.2 | 2.3 | 1.6 |  |
| money_level+pin_move | close | pin limit <$1k | 145-136 | 51.6 | 1.4 | -1.9 |  |
| money_level+pin_value | close | pin limit <$1k | 152-121 | 55.7 | 5.6 | 5.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 131-93 | 58.5 | 8.5 | 12.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 45-25 | 64.3 | 14.4 | 20.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 52-48 | 52.0 | 2.7 | 3.0 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 53-49 | 52.0 | 2.6 | 2.8 |  |
| follow_move+money_level | close | pin limit <$1k | 167-153 | 52.2 | 1.8 | -1.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 183-175 | 51.1 | 1.2 | -0.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 117-75 | 60.9 | 10.8 | 15.6 |  |
| money_moving+pin_move | close | pin limit <$1k | 167-154 | 52.0 | 2.2 | 3.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 128-94 | 57.7 | 7.8 | 11.4 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 169-153 | 52.5 | 2.7 | 3.9 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 130-101 | 56.3 | 6.4 | 8.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 125-114 | 52.3 | 2.6 | 3.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 85-72 | 54.1 | 4.6 | 8.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 118-106 | 52.7 | 2.9 | 3.0 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 21-12 | 63.6 | 15.0 | 34.3 |  |
| money_delta+money_level | close | pin limit <$1k | 38-39 | 49.4 | -0.9 | -5.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 47-23 | 67.1 | 17.5 | 34.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 116-104 | 52.7 | 3.0 | 3.1 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 71-60 | 54.2 | 4.6 | 7.3 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-6 | 66.7 | 19.2 | 51.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 53-39 | 57.6 | 8.2 | 15.5 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 94-70 | 57.3 | 8.0 | 19.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 98-73 | 57.3 | 7.8 | 16.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 40-17 | 70.2 | 20.6 | 41.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 99-73 | 57.6 | 8.2 | 19.8 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.4 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 41-18 | 69.5 | 19.5 | 32.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 40-35 | 53.3 | 4.0 | 2.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 71-60 | 54.2 | 4.8 | 9.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 77-57 | 57.5 | 7.9 | 15.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 118-95 | 55.4 | 5.8 | 9.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 63-54 | 53.8 | 4.1 | 3.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 77-69 | 52.7 | 3.3 | 6.3 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 110-90 | 55.0 | 5.4 | 9.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 78-60 | 56.5 | 6.9 | 13.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 44-29 | 60.3 | 11.3 | 25.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 77-57 | 57.5 | 7.9 | 15.8 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 73-57 | 56.2 | 6.8 | 13.4 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 118-95 | 55.4 | 5.8 | 9.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 30-25 | 54.5 | 4.2 | 4.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.6 | 3.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 41-18 | 69.5 | 19.6 | 32.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 13-7 | 65.0 | 16.2 | 24.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.6 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 72-95 | 43.1 | 6.9 | 13.9 | 0.35 |
| rlm_quiet | early | first seen late | 16-31 | 34.0 | -7.1 | -22.8 | 0.43 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | 0.7 | -26.6 | -0.36 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.2 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -50.9 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-36 | 42.9 | -6.7 | -16.9 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -10.0 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-21 | 30.0 | -22.0 | -42.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 14-15 | 48.3 | 9.3 | 10.6 | 0.6 |
| money_delta | early | first seen late | 7-4 | 63.6 | 19.9 | 60.7 | 0.58 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.8 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.3 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -0.8 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.1 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.1 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1249-1114 | 52.9 | 2.5 | -2.1 | 0.07 |
| follow_move | early | first seen late | 177-146 | 54.8 | 2.8 | -5.6 | 0.26 |
| follow_move | early | pin $1-2k | 42-38 | 52.5 | 3.7 | -2.6 | -0.51 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.2 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.8 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.1 | 49.4 | 0.43 |
| rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.3 | 25.9 | 0.46 |
| money_level | early | <1k bets | 283-188 | 60.1 | 0.9 | -5.7 | -0.2 |
| money_level | early | first seen late | 115-63 | 64.6 | 7.3 | 5.6 | 0.14 |
| money_level | early | pin $1-2k | 21-11 | 65.6 | 0.6 | 0.6 | 0.04 |
| money_level | early | pin limit <$1k | 30-21 | 58.8 | 9.4 | 11.0 | 0.17 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.8 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 235-201 | 53.9 | 4.7 | 3.6 | 0.14 |
| sharp_gap | early | first seen late | 83-87 | 48.8 | 1.6 | 2.2 | 0.42 |
| sharp_gap | early | pin $1-2k | 15-16 | 48.4 | -9.1 | -27.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-24 | 48.9 | 2.5 | -3.9 | 0.41 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 165-150 | 52.4 | 2.3 | 3.2 | 0.31 |
| money_moving | early | first seen late | 68-39 | 63.6 | 13.4 | 18.3 | -0.11 |
| money_moving | early | pin $1-2k | 8-11 | 42.1 | -11.5 | -33.1 | 0.83 |
| money_moving | early | pin limit <$1k | 27-13 | 67.5 | 16.2 | 26.8 | 0.3 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -0.9 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-63 | 47.9 | -1.9 | -9.4 | 0.15 |
| pin_value | early | first seen late | 37-40 | 48.1 | -0.2 | -9.5 | 0.14 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.7 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-38 | 54.8 | 4.7 | 3.8 | 0.14 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.0 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.7 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 606-626 | 49.2 | -2.2 | -10.1 | 0.49 |
| consensus_gap | early | first seen late | 85-105 | 44.7 | -4.3 | -13.1 | 0.19 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-26 | 45.8 | -5.1 | -15.6 | 0.32 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.1 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 39.0 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.5 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.3 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.2 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 21.9 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.6 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.8 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 32.0 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.8 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.3 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.4 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.4 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.9 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.9 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.2 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.9 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.9 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 97-77 | 55.7 | 1.6 | 2.0 | 0.95 |
| consensus_gap+money_level | early | <1k bets | 66-48 | 57.9 | -7.1 | -14.5 | -0.09 |
| consensus_gap+money_moving | early | <1k bets | 25-28 | 47.2 | -6.2 | -7.8 | 1.01 |
| consensus_gap+sharp_gap | early | <1k bets | 46-54 | 46.0 | -7.4 | -20.7 | 0.33 |
| money_level+money_moving | early | <1k bets | 95-66 | 59.0 | 2.1 | -1.8 | 0.22 |
| money_level+sharp_gap | early | <1k bets | 160-101 | 61.3 | 4.7 | -1.4 | -0.06 |
| money_moving+sharp_gap | early | <1k bets | 100-88 | 53.2 | 5.4 | 14.2 | 0.41 |
| follow_move+money_level | early | <1k bets | 136-60 | 69.4 | 9.3 | 5.5 | 0.08 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 11.3 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 81-62 | 56.6 | 7.0 | 21.8 | 0.64 |
| follow_move+sharp_gap | early | <1k bets | 120-76 | 61.2 | 12.4 | 22.8 | 0.37 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -3.9 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.8 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 9.0 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.8 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 72-95 | 43.1 | 6.9 | 13.9 | 0.35 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.8 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-36 | 51.4 | 15.0 | 45.7 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.1 | 49.4 | 0.43 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-26 | 55.2 | 20.3 | 65.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 48-41 | 53.9 | 17.1 | 49.4 | 0.43 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.8 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-17 | 45.2 | -3.3 | -10.4 | 0.21 |
| consensus_gap+pin_value | early | <1k bets | 22-25 | 46.8 | -1.9 | -12.4 | 0.37 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.8 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.5 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.3 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.0 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.4 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-9 | 30.8 | -19.0 | -41.3 | 0.61 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.8 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-8 | 50.0 | -1.1 | -4.8 | 0.86 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.5 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.4 | 7.8 | 1.52 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.4 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.0 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.1 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.2 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.2 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 24-18 | 57.1 | 20.8 | 90.8 | 0.96 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 12.1 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 16.1 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-4 | 60.0 | 7.6 | 15.0 | 1.37 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -14.0 | -52.3 | -1.47 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.2 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 27-16 | 62.8 | 2.0 | -5.8 | 0.37 |
| consensus_gap+money_moving | early | first seen late | 14-13 | 51.9 | 8.2 | 5.0 | -0.01 |
| consensus_gap+pin_value | early | first seen late | 18-23 | 43.9 | -2.7 | -18.2 | 0.46 |
| follow_move+rlm_quiet | early | first seen late | 16-31 | 34.0 | -7.1 | -22.8 | 0.43 |
| follow_move+rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| follow_move+sharp_gap | early | first seen late | 42-34 | 55.3 | 6.2 | 0.0 | 0.54 |
| money_level+money_moving | early | first seen late | 47-21 | 69.1 | 13.9 | 18.1 | -0.13 |
| money_level+pin_value | early | first seen late | 11-9 | 55.0 | 5.4 | 3.2 | 0.45 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 5-16 | 23.8 | -13.1 | -30.7 | 1.02 |
| rlm_quiet+sharp_gap | early | first seen late | 7-17 | 29.2 | -9.4 | -23.3 | 1.06 |
| rlm_ratio+sharp_gap | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| money_level+sharp_gap | early | first seen late | 61-40 | 60.4 | 7.3 | 8.1 | 0.45 |
| money_moving+sharp_gap | early | first seen late | 40-25 | 61.5 | 14.5 | 24.0 | 0.17 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.7 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 6-4 | 60.0 | 16.9 | 57.2 | 0.54 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 6-3 | 66.7 | 24.3 | 76.0 | 0.71 |
| pin_value+sharp_gap | early | first seen late | 13-8 | 61.9 | 12.1 | 16.6 | 0.1 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 22-21 | 51.2 | -3.1 | -14.5 | 0.95 |
| consensus_gap+rlm_quiet | early | first seen late | 3-5 | 37.5 | -9.4 | -29.7 | 1.52 |
| follow_move+pin_value | early | first seen late | 17-18 | 48.6 | -0.3 | -9.2 | -0.09 |
| pin_value+rlm_quiet | early | first seen late | 2-6 | 25.0 | -22.1 | -53.2 | -0.25 |
| consensus_gap+sharp_gap | early | first seen late | 16-24 | 40.0 | -2.7 | 11.1 | 0.92 |
| follow_move+money_level | early | first seen late | 56-28 | 66.7 | 8.0 | 1.3 | 0.3 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.8 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.6 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 29-11 | 72.5 | 18.8 | 15.3 | -0.11 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.1 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 4-0 | 100.0 | 50.9 | 91.4 | 0.25 |
| money_delta+rlm_quiet | early | first seen late | 2-0 | 100.0 | 51.0 | 89.2 | 0.5 |
| money_moving+rlm_quiet | early | first seen late | 2-3 | 40.0 | -0.5 | -25.8 | 1.22 |
| money_moving+rlm_ratio | early | first seen late | 5-6 | 45.5 | 5.9 | -11.9 | 0.96 |
| consensus_gap+rlm_ratio | early | first seen late | 2-3 | 40.0 | -5.4 | -24.4 | 1.26 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -18.1 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -6.0 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.5 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.5 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.1 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.5 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.1 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.4 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.4 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -0.8 | -33.3 | -1.9 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.8 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.5 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.5 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 15-10 | 60.0 | -3.7 | -10.6 | -0.12 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.5 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.5 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -2.1 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | 0.7 | -26.6 | -0.36 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 7-6 | 53.8 | -8.5 | -16.7 | 0.89 |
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
| money_moving+sharp_gap | early | pin $1-2k | 5-8 | 38.5 | -18.7 | -36.9 | 0.65 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.9 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.9 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.4 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-9 | 25.0 | -24.7 | -44.5 | -0.34 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.5 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -1.95 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-6 | 53.8 | 0.6 | -5.9 | 0.27 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-4 | 63.6 | 9.5 | 11.9 | 0.59 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -17.6 | -43.3 | 0.83 |
| money_level+money_moving | early | pin limit <$1k | 16-8 | 66.7 | 15.7 | 24.5 | 0.22 |
| money_level+sharp_gap | early | pin limit <$1k | 17-13 | 56.7 | 10.0 | 9.8 | 0.47 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-7 | 63.2 | 15.6 | 23.2 | 0.39 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.8 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.2 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.7 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.1 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.6 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 19.2 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.3 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.2 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-16 | 51.5 | 2.3 | -2.7 | 0.62 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 28.0 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-7 | 58.8 | 8.9 | 11.9 | 0.59 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 49.0 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-6 | 40.0 | -9.7 | -24.0 | 0.9 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.7 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -26.0 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.2 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.1 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.4 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 27.8 | 48.5 | 1.11 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.2 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.5 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.8 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.2 | 90.9 | 0.0 |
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
| rlm_quiet | close | 1-3k bets | 322-477 | 40.3 | -0.1 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 136-200 | 40.5 | -0.4 | -11.6 |  |
| rlm_quiet | close | <1k bets | 86-100 | 46.2 | 4.9 | 8.9 |  |
| rlm_quiet | close | pin $1-2k | 189-230 | 45.1 | 1.8 | -0.4 |  |
| rlm_quiet | close | pin $2k+ | 145-215 | 40.3 | 4.6 | -0.8 |  |
| rlm_quiet | close | pin limit <$1k | 88-77 | 53.3 | 4.0 | 7.0 |  |
| pin_move | close | 1-3k bets | 689-633 | 52.1 | 3.1 | 2.9 |  |
| pin_move | close | 3k+ bets | 277-321 | 46.3 | -3.7 | -10.2 |  |
| pin_move | close | <1k bets | 134-108 | 55.4 | 5.7 | 12.8 |  |
| pin_move | close | pin $1-2k | 514-479 | 51.8 | 2.0 | 2.3 |  |
| pin_move | close | pin $2k+ | 410-427 | 49.0 | 0.4 | -3.0 |  |
| pin_move | close | pin limit <$1k | 176-159 | 52.5 | 2.6 | 2.5 |  |
| money_delta | close | 1-3k bets | 380-471 | 44.7 | 1.0 | -6.7 |  |
| money_delta | close | 3k+ bets | 168-202 | 45.4 | 2.2 | -3.4 |  |
| money_delta | close | <1k bets | 71-86 | 45.2 | 2.1 | 12.7 |  |
| money_delta | close | pin $1-2k | 224-247 | 47.6 | 2.4 | 1.2 |  |
| money_delta | close | pin $2k+ | 164-240 | 40.6 | 0.9 | -7.3 |  |
| money_delta | close | pin limit <$1k | 93-72 | 56.4 | 6.7 | 8.1 |  |
| pin_rlm | close | 1-3k bets | 171-225 | 43.2 | 3.1 | -1.2 |  |
| pin_rlm | close | 3k+ bets | 68-102 | 40.0 | -0.3 | -10.7 |  |
| pin_rlm | close | <1k bets | 35-33 | 51.5 | 10.4 | 31.7 |  |
| pin_rlm | close | pin $1-2k | 126-150 | 45.7 | 2.9 | 5.6 |  |
| pin_rlm | close | pin $2k+ | 90-166 | 35.2 | 1.2 | -13.0 |  |
| pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.5 | 16.3 |  |
| follow_move | close | 1-3k bets | 1063-1020 | 51.0 | 1.7 | -3.5 |  |
| follow_move | close | 3k+ bets | 399-438 | 47.7 | -2.5 | -10.3 |  |
| follow_move | close | <1k bets | 260-204 | 56.0 | 5.6 | 5.9 |  |
| follow_move | close | pin $1-2k | 566-546 | 50.9 | 1.4 | -1.7 |  |
| follow_move | close | pin $2k+ | 495-462 | 51.7 | 2.0 | -1.1 |  |
| follow_move | close | pin limit <$1k | 211-187 | 53.0 | 2.9 | 2.7 |  |
| rlm_ratio | close | 1-3k bets | 241-321 | 42.9 | 1.6 | -4.3 |  |
| rlm_ratio | close | 3k+ bets | 85-139 | 37.9 | -3.2 | -18.6 |  |
| rlm_ratio | close | <1k bets | 58-55 | 51.3 | 9.4 | 20.8 |  |
| rlm_ratio | close | pin $1-2k | 151-165 | 47.8 | 4.5 | 6.8 |  |
| rlm_ratio | close | pin $2k+ | 87-144 | 37.7 | 2.4 | -9.6 |  |
| rlm_ratio | close | pin limit <$1k | 74-61 | 54.8 | 5.3 | 10.5 |  |
| money_level | close | 1-3k bets | 1408-1030 | 57.8 | 1.8 | -3.5 |  |
| money_level | close | 3k+ bets | 535-458 | 53.9 | -1.7 | -6.8 |  |
| money_level | close | <1k bets | 315-219 | 59.0 | 2.3 | -4.2 |  |
| money_level | close | pin $1-2k | 669-611 | 52.3 | -1.6 | -7.9 |  |
| money_level | close | pin $2k+ | 646-480 | 57.4 | -1.1 | -4.8 |  |
| money_level | close | pin limit <$1k | 231-226 | 50.5 | -0.0 | -4.4 |  |
| sharp_gap | close | 1-3k bets | 1123-1206 | 48.2 | -0.0 | -7.5 |  |
| sharp_gap | close | 3k+ bets | 420-542 | 43.7 | -3.8 | -13.6 |  |
| sharp_gap | close | <1k bets | 264-234 | 53.0 | 4.0 | 2.7 |  |
| sharp_gap | close | pin $1-2k | 570-653 | 46.6 | -1.2 | -6.0 |  |
| sharp_gap | close | pin $2k+ | 478-608 | 44.0 | -2.0 | -10.1 |  |
| sharp_gap | close | pin limit <$1k | 227-207 | 52.3 | 2.4 | 1.4 |  |
| money_moving | close | 1-3k bets | 1127-1207 | 48.3 | 0.0 | -7.4 |  |
| money_moving | close | 3k+ bets | 428-538 | 44.3 | -3.8 | -13.8 |  |
| money_moving | close | <1k bets | 258-234 | 52.4 | 3.5 | 2.7 |  |
| money_moving | close | pin $1-2k | 578-649 | 47.1 | -1.0 | -5.4 |  |
| money_moving | close | pin $2k+ | 488-600 | 44.9 | -1.3 | -8.9 |  |
| money_moving | close | pin limit <$1k | 225-213 | 51.4 | 1.5 | -0.2 |  |
| pin_value | close | 1-3k bets | 488-422 | 53.6 | 4.6 | 3.7 |  |
| pin_value | close | 3k+ bets | 168-190 | 46.9 | -2.6 | -9.9 |  |
| pin_value | close | <1k bets | 102-80 | 56.0 | 7.0 | 12.7 |  |
| pin_value | close | pin $1-2k | 364-337 | 51.9 | 2.6 | -0.1 |  |
| pin_value | close | pin $2k+ | 217-215 | 50.2 | 2.0 | 1.0 |  |
| pin_value | close | pin limit <$1k | 179-141 | 55.9 | 5.8 | 6.1 |  |
| book_lag | close | 3k+ bets | 0-2 | 0.0 | -51.8 | -100.0 |  |
| consensus_gap | close | 1-3k bets | 378-314 | 54.6 | 1.4 | -7.9 |  |
| consensus_gap | close | 3k+ bets | 177-135 | 56.7 | 1.1 | -0.3 |  |
| consensus_gap | close | <1k bets | 80-83 | 49.1 | -4.3 | -10.7 |  |
| consensus_gap | close | pin $1-2k | 178-141 | 55.8 | 2.0 | 5.3 |  |
| consensus_gap | close | pin $2k+ | 215-143 | 60.1 | 2.0 | 3.6 |  |
| consensus_gap | close | pin limit <$1k | 53-47 | 53.0 | 3.3 | 0.5 |  |
| follow_move+pin_move | close | 1-3k bets | 498-468 | 51.6 | 2.7 | 1.6 |  |
| money_delta+money_moving | close | 1-3k bets | 283-386 | 42.3 | -0.0 | -9.2 |  |
| money_delta+sharp_gap | close | 1-3k bets | 282-384 | 42.3 | 0.1 | -9.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1098-1182 | 48.2 | -0.0 | -7.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 263-138 | 65.6 | 4.0 | 0.6 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 322-477 | 40.3 | -0.1 | -8.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 164-194 | 45.8 | 4.0 | 3.7 |  |
| consensus_gap+follow_move | close | 1-3k bets | 109-95 | 53.4 | 1.5 | -6.9 |  |
| follow_move+money_level | close | 1-3k bets | 587-416 | 58.5 | 2.6 | -1.8 |  |
| money_level+money_moving | close | 1-3k bets | 743-617 | 54.6 | 1.2 | -4.4 |  |
| money_level+sharp_gap | close | 1-3k bets | 741-618 | 54.5 | 1.2 | -4.6 |  |
| consensus_gap+money_moving | close | 1-3k bets | 157-149 | 51.3 | -0.0 | -9.7 |  |
| consensus_gap+pin_move | close | 1-3k bets | 92-67 | 57.9 | 6.2 | 10.2 |  |
| consensus_gap+pin_value | close | 1-3k bets | 120-102 | 54.1 | 6.3 | 5.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 159-149 | 51.6 | 0.4 | -9.3 |  |
| follow_move+money_moving | close | 1-3k bets | 540-571 | 48.6 | 1.0 | -4.1 |  |
| follow_move+pin_value | close | 1-3k bets | 180-132 | 57.7 | 7.9 | 12.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 547-577 | 48.7 | 1.0 | -4.3 |  |
| money_level+pin_move | close | 1-3k bets | 353-285 | 55.3 | 2.0 | 0.5 |  |
| money_level+pin_value | close | 1-3k bets | 256-208 | 55.2 | 4.8 | 3.2 |  |
| money_moving+pin_move | close | 1-3k bets | 378-363 | 51.0 | 3.7 | 4.2 |  |
| money_moving+pin_value | close | 1-3k bets | 225-203 | 52.6 | 4.4 | 2.4 |  |
| pin_move+pin_value | close | 1-3k bets | 224-181 | 55.3 | 5.4 | 4.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 375-367 | 50.5 | 3.3 | 3.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 227-209 | 52.1 | 3.8 | 1.4 |  |
| follow_move+money_delta | close | 1-3k bets | 195-230 | 45.9 | 2.6 | -4.4 |  |
| money_delta+pin_move | close | 1-3k bets | 143-136 | 51.3 | 7.2 | 5.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 105-156 | 40.2 | 0.3 | -11.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 241-321 | 42.9 | 1.6 | -4.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 176-257 | 40.6 | 1.0 | -4.7 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 238-314 | 43.1 | 1.9 | -3.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 139-227 | 38.0 | -0.6 | -7.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 175-261 | 40.1 | 0.4 | -5.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 241-321 | 42.9 | 1.6 | -4.3 |  |
| money_delta+money_level | close | 1-3k bets | 102-100 | 50.5 | 2.5 | -1.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 19-43 | 30.6 | -6.2 | -38.4 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 21-26 | 44.7 | 6.8 | -9.6 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 125-175 | 41.7 | 0.7 | -9.4 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 16-24 | 40.0 | 2.0 | -15.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 50-35 | 58.8 | 11.5 | 13.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 170-220 | 43.6 | 3.4 | -0.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 171-225 | 43.2 | 3.1 | -1.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 81-73 | 52.6 | 6.0 | 2.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 34-37 | 47.9 | 7.5 | 0.1 |  |
| follow_move+pin_rlm | close | 1-3k bets | 140-165 | 45.9 | 5.1 | 4.9 |  |
| money_delta+pin_rlm | close | 1-3k bets | 88-126 | 41.1 | 1.6 | -10.7 |  |
| pin_move+pin_rlm | close | 1-3k bets | 166-176 | 48.5 | 6.5 | 10.1 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 147-152 | 49.2 | 6.5 | 9.7 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 84-124 | 40.4 | 2.2 | 1.8 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 140-165 | 45.9 | 5.1 | 4.9 |  |
| money_delta+pin_value | close | 1-3k bets | 80-69 | 53.7 | 7.3 | 9.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 44-43 | 50.6 | 2.8 | 8.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 41-33 | 55.4 | 7.8 | 5.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 42-45 | 48.3 | 3.5 | -7.1 |  |
| money_level+money_moving | close | 3k+ bets | 261-279 | 48.3 | -4.9 | -13.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 250-277 | 47.4 | -5.2 | -13.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 405-520 | 43.8 | -3.9 | -13.9 |  |
| follow_move+money_delta | close | 3k+ bets | 69-107 | 39.2 | -3.5 | -16.3 |  |
| follow_move+money_level | close | 3k+ bets | 208-193 | 51.9 | -5.1 | -12.5 |  |
| follow_move+money_moving | close | 3k+ bets | 196-264 | 42.6 | -5.8 | -18.5 |  |
| follow_move+pin_move | close | 3k+ bets | 212-226 | 48.4 | -1.6 | -5.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 58-73 | 44.3 | 3.3 | -3.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 85-139 | 37.9 | -3.2 | -18.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 192-268 | 41.7 | -6.0 | -18.7 |  |
| money_delta+money_level | close | 3k+ bets | 36-54 | 40.0 | -5.7 | -21.3 |  |
| money_delta+money_moving | close | 3k+ bets | 123-164 | 42.9 | 0.5 | -6.3 |  |
| money_delta+pin_move | close | 3k+ bets | 53-71 | 42.7 | -2.2 | -6.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 38-53 | 41.8 | 1.8 | -1.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 43-70 | 38.1 | -2.7 | -14.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 121-160 | 43.1 | 0.9 | -5.6 |  |
| money_level+pin_move | close | 3k+ bets | 133-141 | 48.5 | -6.3 | -14.4 |  |
| money_level+pin_rlm | close | 3k+ bets | 13-19 | 40.6 | -3.0 | -21.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 19-31 | 38.0 | -8.2 | -27.2 |  |
| money_moving+pin_move | close | 3k+ bets | 135-187 | 41.9 | -6.6 | -16.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 65-95 | 40.6 | 0.4 | -8.9 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 81-133 | 37.9 | -3.5 | -19.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 64-81 | 44.1 | 1.6 | -2.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 56-69 | 44.8 | 2.2 | -3.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 132-193 | 40.6 | -7.5 | -18.0 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 58-73 | 44.3 | 3.3 | -3.0 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 68-102 | 40.0 | -0.3 | -10.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 85-139 | 37.9 | -3.2 | -18.6 |  |
| consensus_gap+money_level | close | 3k+ bets | 118-79 | 59.9 | -1.8 | -4.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 79-75 | 51.3 | -1.5 | -2.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 75-76 | 49.7 | -1.7 | -3.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 136-200 | 40.5 | -0.4 | -11.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 79-98 | 44.6 | 2.9 | -1.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 47-64 | 42.3 | 2.8 | -5.0 |  |
| money_level+pin_value | close | 3k+ bets | 80-98 | 44.9 | -5.8 | -15.8 |  |
| money_moving+pin_value | close | 3k+ bets | 78-103 | 43.1 | -6.0 | -15.2 |  |
| pin_value+sharp_gap | close | 3k+ bets | 79-105 | 42.9 | -6.3 | -15.5 |  |
| consensus_gap+follow_move | close | 3k+ bets | 71-50 | 58.7 | 0.4 | -2.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 52-48 | 52.0 | 2.5 | 3.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 70-119 | 37.0 | -3.8 | -19.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 72-123 | 36.9 | -3.5 | -19.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-54 | 41.9 | 3.1 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-100 | 36.7 | -2.4 | -17.8 |  |
| pin_move+pin_value | close | 3k+ bets | 84-95 | 46.9 | -2.7 | -11.1 |  |
| follow_move+pin_value | close | 3k+ bets | 58-63 | 47.9 | -1.7 | -9.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 26-16 | 61.9 | 22.0 | 40.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 54-45 | 54.5 | -1.7 | -5.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 15-17 | 46.9 | 6.0 | -9.1 |  |
| money_delta+pin_value | close | 3k+ bets | 35-37 | 48.6 | 0.7 | -3.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 20-24 | 45.5 | -2.6 | -13.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-13 | 38.1 | -4.5 | -27.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-9 | 52.6 | 12.1 | 3.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 21-18 | 53.8 | 5.7 | 2.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 16-15 | 51.6 | 4.0 | -1.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| consensus_gap+money_level | close | <1k bets | 61-39 | 61.0 | -1.3 | -9.0 |  |
| consensus_gap+money_moving | close | <1k bets | 33-33 | 50.0 | -3.8 | -3.6 |  |
| consensus_gap+pin_value | close | <1k bets | 20-24 | 45.5 | -3.6 | 3.3 |  |
| consensus_gap+sharp_gap | close | <1k bets | 32-33 | 49.2 | -3.9 | -3.9 |  |
| follow_move+pin_move | close | <1k bets | 93-76 | 55.0 | 5.6 | 15.7 |  |
| follow_move+rlm_quiet | close | <1k bets | 86-100 | 46.2 | 4.9 | 8.9 |  |
| money_level+money_moving | close | <1k bets | 165-116 | 58.7 | 4.3 | -1.4 |  |
| money_level+pin_value | close | <1k bets | 55-45 | 55.0 | 4.8 | 3.5 |  |
| money_level+sharp_gap | close | <1k bets | 173-116 | 59.9 | 5.1 | -0.7 |  |
| money_moving+pin_value | close | <1k bets | 51-32 | 61.4 | 12.7 | 25.9 |  |
| money_moving+sharp_gap | close | <1k bets | 251-228 | 52.4 | 3.7 | 3.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 34-27 | 55.7 | 12.7 | 42.9 |  |
| pin_value+sharp_gap | close | <1k bets | 50-32 | 61.0 | 12.2 | 25.1 |  |
| follow_move+money_moving | close | <1k bets | 132-90 | 59.5 | 10.5 | 16.7 |  |
| follow_move+sharp_gap | close | <1k bets | 132-91 | 59.2 | 10.1 | 15.4 |  |
| money_level+pin_move | close | <1k bets | 72-52 | 58.1 | 4.9 | 6.5 |  |
| money_moving+rlm_quiet | close | <1k bets | 50-44 | 53.2 | 11.8 | 28.8 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 11.0 | 26.8 |  |
| follow_move+money_delta | close | <1k bets | 38-41 | 48.1 | 3.9 | 11.8 |  |
| follow_move+pin_rlm | close | <1k bets | 29-24 | 54.7 | 13.5 | 47.5 |  |
| follow_move+pin_value | close | <1k bets | 40-18 | 69.0 | 19.4 | 32.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 58-55 | 51.3 | 9.4 | 20.8 |  |
| money_delta+money_moving | close | <1k bets | 52-69 | 43.0 | 1.4 | 15.8 |  |
| money_delta+pin_move | close | <1k bets | 15-21 | 41.7 | -3.1 | 16.1 |  |
| money_delta+pin_rlm | close | <1k bets | 12-20 | 37.5 | -3.7 | 12.8 |  |
| money_delta+pin_value | close | <1k bets | 15-5 | 75.0 | 27.8 | 78.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 26-28 | 48.1 | 7.0 | 21.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 26-30 | 46.4 | 4.0 | 16.5 |  |
| money_delta+sharp_gap | close | <1k bets | 52-69 | 43.0 | 1.4 | 15.8 |  |
| money_moving+pin_move | close | <1k bets | 65-52 | 55.6 | 8.0 | 23.4 |  |
| money_moving+pin_rlm | close | <1k bets | 35-33 | 51.5 | 10.4 | 31.7 |  |
| money_moving+rlm_ratio | close | <1k bets | 58-53 | 52.3 | 10.0 | 23.0 |  |
| pin_move+pin_rlm | close | <1k bets | 33-25 | 56.9 | 13.5 | 44.9 |  |
| pin_move+pin_value | close | <1k bets | 51-34 | 60.0 | 9.9 | 14.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 28-20 | 58.3 | 15.1 | 55.3 |  |
| pin_move+sharp_gap | close | <1k bets | 65-51 | 56.0 | 8.5 | 24.5 |  |
| pin_rlm+pin_value | close | <1k bets | 10-4 | 71.4 | 25.1 | 41.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 23-14 | 62.2 | 23.9 | 80.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 29-24 | 54.7 | 13.5 | 47.5 |  |
| pin_rlm+sharp_gap | close | <1k bets | 35-33 | 51.5 | 10.4 | 31.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-6 | 70.0 | 21.4 | 37.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 27.1 | 49.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 44-40 | 52.4 | 12.3 | 30.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 58-55 | 51.3 | 9.4 | 20.8 |  |
| consensus_gap+follow_move | close | <1k bets | 31-10 | 75.6 | 14.5 | 19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 14-10 | 58.3 | 2.0 | 4.1 |  |
| follow_move+money_level | close | <1k bets | 141-66 | 68.1 | 9.9 | 9.2 |  |
| money_delta+money_level | close | <1k bets | 10-15 | 40.0 | -7.1 | -21.0 |  |
| money_level+pin_rlm | close | <1k bets | 8-9 | 47.1 | -0.8 | -10.9 |  |
| money_level+rlm_ratio | close | <1k bets | 12-11 | 52.2 | 5.6 | 0.4 |  |
| consensus_gap+money_delta | close | <1k bets | 8-8 | 50.0 | 8.7 | 67.1 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.5 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.5 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 51.8 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 164-202 | 44.8 | 0.7 | -1.3 |  |
| money_delta+sharp_gap | close | pin $1-2k | 162-200 | 44.8 | 0.8 | -1.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 556-632 | 46.8 | -1.1 | -5.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 69-42 | 62.2 | 6.8 | 7.8 |  |
| consensus_gap+money_level | close | pin $1-2k | 115-83 | 58.1 | -0.3 | -4.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 69-67 | 50.7 | -0.1 | 6.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 67-51 | 56.8 | 3.2 | 6.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 84-79 | 51.5 | 3.0 | 4.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 67-67 | 50.0 | 0.0 | 7.5 |  |
| follow_move+money_level | close | pin $1-2k | 294-241 | 55.0 | 1.0 | -3.1 |  |
| follow_move+money_moving | close | pin $1-2k | 308-315 | 49.4 | 1.6 | 0.1 |  |
| follow_move+pin_move | close | pin $1-2k | 368-360 | 50.5 | 1.1 | 0.4 |  |
| follow_move+pin_value | close | pin $1-2k | 138-113 | 55.0 | 5.0 | 4.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 308-320 | 49.0 | 1.3 | -0.6 |  |
| money_level+money_moving | close | pin $1-2k | 338-352 | 49.0 | -2.6 | -10.1 |  |
| money_level+pin_move | close | pin $1-2k | 259-231 | 52.9 | 0.2 | -3.0 |  |
| money_level+pin_value | close | pin $1-2k | 193-171 | 53.0 | 2.7 | -0.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 332-354 | 48.4 | -2.9 | -10.7 |  |
| money_moving+pin_move | close | pin $1-2k | 264-270 | 49.4 | 1.0 | 2.2 |  |
| money_moving+pin_value | close | pin $1-2k | 162-153 | 51.4 | 2.7 | 1.2 |  |
| pin_move+pin_value | close | pin $1-2k | 175-150 | 53.8 | 3.8 | 2.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 264-277 | 48.8 | 0.6 | 1.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 164-154 | 51.6 | 2.9 | 1.4 |  |
| follow_move+money_delta | close | pin $1-2k | 120-130 | 48.0 | 3.2 | 1.9 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 189-230 | 45.1 | 1.8 | -0.4 |  |
| money_delta+pin_move | close | pin $1-2k | 102-95 | 51.8 | 6.0 | 9.8 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 66-85 | 43.7 | 1.7 | -0.1 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 121-142 | 46.0 | 1.6 | 4.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 107-119 | 47.3 | 3.9 | 9.7 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 151-165 | 47.8 | 4.5 | 6.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 123-125 | 49.6 | 5.1 | 14.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 110-110 | 50.0 | 5.1 | 13.9 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 68-86 | 44.2 | 2.3 | 12.2 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 107-119 | 47.3 | 3.9 | 9.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 126-150 | 45.7 | 2.9 | 5.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 92-114 | 44.7 | 3.0 | 8.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 115-137 | 45.6 | 3.1 | 6.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 151-165 | 47.8 | 4.5 | 6.8 |  |
| money_delta+money_level | close | pin $1-2k | 62-58 | 51.7 | 3.8 | -0.2 |  |
| money_delta+pin_rlm | close | pin $1-2k | 67-83 | 44.7 | 2.3 | 0.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 77-93 | 45.3 | 2.4 | 1.4 |  |
| money_level+pin_rlm | close | pin $1-2k | 33-29 | 53.2 | 6.8 | 3.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 43-37 | 53.8 | 7.3 | 3.5 |  |
| money_moving+pin_rlm | close | pin $1-2k | 124-142 | 46.6 | 3.5 | 8.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 149-157 | 48.7 | 5.1 | 8.9 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 118-133 | 47.0 | 4.1 | 8.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-13 | 50.0 | 6.9 | -3.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-42 | 44.0 | -4.7 | -15.6 |  |
| money_delta+pin_value | close | pin $1-2k | 59-46 | 56.2 | 8.7 | 15.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-11 | 63.3 | 21.2 | 78.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-6 | 62.5 | 19.6 | 22.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 32-31 | 50.8 | 4.5 | -1.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 26-25 | 51.0 | 2.7 | -2.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-8 | 52.9 | 10.9 | 8.4 |  |
| follow_move+pin_move | close | pin $2k+ | 313-298 | 51.2 | 2.6 | 1.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 146-76 | 65.8 | -0.8 | -0.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 145-215 | 40.3 | 4.6 | -0.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 105-138 | 43.2 | 6.6 | 4.2 |  |
| money_level+money_moving | close | pin $2k+ | 334-316 | 51.4 | -2.1 | -6.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 329-321 | 50.6 | -2.8 | -7.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 474-595 | 44.3 | -1.7 | -9.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 66-57 | 53.7 | 6.3 | 9.0 |  |
| follow_move+money_level | close | pin $2k+ | 263-178 | 59.6 | -0.4 | -3.2 |  |
| follow_move+money_moving | close | pin $2k+ | 215-264 | 44.9 | -0.6 | -8.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 208-265 | 44.0 | -1.3 | -9.6 |  |
| money_level+pin_move | close | pin $2k+ | 205-162 | 55.9 | -0.8 | -3.6 |  |
| money_moving+pin_move | close | pin $2k+ | 207-243 | 46.0 | 0.2 | -4.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 203-246 | 45.2 | -0.6 | -5.9 |  |
| money_delta+money_level | close | pin $2k+ | 41-48 | 46.1 | 0.4 | -7.8 |  |
| money_delta+money_moving | close | pin $2k+ | 119-198 | 37.5 | -0.0 | -9.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 119-196 | 37.8 | 0.2 | -9.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 77-85 | 47.5 | -4.8 | -8.8 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 75-86 | 46.6 | -5.3 | -9.1 |  |
| money_level+pin_value | close | pin $2k+ | 93-93 | 50.0 | -0.5 | -7.2 |  |
| money_moving+pin_value | close | pin $2k+ | 101-117 | 46.3 | -0.8 | -5.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 101-120 | 45.7 | -1.6 | -7.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-25 | 28.6 | -7.9 | -40.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 27-21 | 56.2 | 11.7 | 8.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 90-163 | 35.6 | 1.8 | -12.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 90-166 | 35.2 | 1.2 | -13.0 |  |
| follow_move+money_delta | close | pin $2k+ | 71-108 | 39.7 | 0.7 | -10.8 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 87-144 | 37.7 | 2.4 | -9.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 41-78 | 34.5 | -0.9 | -15.3 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 87-143 | 37.8 | 2.6 | -9.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 87-144 | 37.7 | 2.4 | -9.6 |  |
| money_level+rlm_ratio | close | pin $2k+ | 31-31 | 50.0 | 5.3 | -2.5 |  |
| consensus_gap+follow_move | close | pin $2k+ | 70-41 | 63.1 | 2.7 | 2.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 69-49 | 58.5 | 3.1 | 4.1 |  |
| follow_move+pin_value | close | pin $2k+ | 60-49 | 55.0 | 6.5 | 13.4 |  |
| pin_move+pin_value | close | pin $2k+ | 95-93 | 50.5 | 1.4 | -4.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 75-108 | 41.0 | 6.9 | 0.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 75-108 | 41.0 | 6.9 | 0.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 16-20 | 44.4 | 0.0 | 14.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 67-120 | 35.8 | 3.3 | -8.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 66-120 | 35.5 | 2.7 | -9.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 43-75 | 36.4 | 1.7 | -10.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 50-103 | 32.7 | 2.1 | -10.9 |  |
| money_delta+pin_move | close | pin $2k+ | 67-103 | 39.4 | -1.1 | -8.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 42-94 | 30.9 | -2.4 | -18.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 82-113 | 42.1 | 6.2 | 2.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 75-93 | 44.6 | 8.0 | 5.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 48-87 | 35.6 | 4.8 | -3.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 18-27 | 40.0 | 2.9 | -6.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 9-16 | 36.0 | 0.2 | -23.3 |  |
| money_delta+pin_value | close | pin $2k+ | 37-50 | 42.5 | -2.0 | -5.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-10 | 44.4 | 9.4 | -2.9 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 15-13 | 53.6 | 9.8 | 3.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 20-23 | 46.5 | 4.2 | -10.8 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 26-15 | 63.4 | 13.7 | 20.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 29-32 | 47.5 | -2.8 | -10.7 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 29-31 | 48.3 | -1.0 | -8.1 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 43-38 | 53.1 | 3.2 | 0.4 |  |
| follow_move+money_level | close | pin limit <$1k | 112-99 | 53.1 | 2.4 | 0.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 126-111 | 53.2 | 3.3 | 4.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 80-52 | 60.6 | 10.3 | 15.0 |  |
| money_level+money_moving | close | pin limit <$1k | 107-104 | 50.7 | 0.3 | -3.6 |  |
| money_level+pin_value | close | pin limit <$1k | 105-88 | 54.4 | 3.9 | 2.7 |  |
| money_moving+pin_value | close | pin limit <$1k | 91-69 | 56.9 | 6.8 | 8.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 122-115 | 51.5 | 1.5 | 1.4 |  |
| money_level+pin_move | close | pin limit <$1k | 94-88 | 51.6 | 1.2 | -2.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 215-199 | 51.9 | 2.1 | 1.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 89-68 | 56.7 | 6.4 | 7.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 88-77 | 53.3 | 4.0 | 7.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 107-92 | 53.8 | 3.9 | 6.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-6 | 70.0 | 21.2 | 33.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 24-22 | 52.2 | 2.5 | -1.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.6 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 25.0 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-4 | 66.7 | 18.7 | 27.7 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 28-31 | 47.5 | -1.8 | -9.7 |  |
| follow_move+money_delta | close | pin limit <$1k | 46-38 | 54.8 | 5.1 | 5.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 45-35 | 56.2 | 6.9 | 17.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 74-61 | 54.8 | 5.3 | 10.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 131-113 | 53.7 | 3.7 | 5.3 |  |
| money_delta+money_moving | close | pin limit <$1k | 75-61 | 55.1 | 5.5 | 5.9 |  |
| money_delta+pin_move | close | pin limit <$1k | 42-30 | 58.3 | 8.6 | 12.0 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 29-22 | 56.9 | 7.2 | 9.5 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 31-18 | 63.3 | 14.1 | 22.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.9 | 3.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 74-61 | 54.8 | 5.1 | 5.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 56-43 | 56.6 | 7.2 | 15.9 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 57-43 | 57.0 | 7.8 | 16.8 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 70-58 | 54.7 | 5.2 | 10.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.5 | 16.3 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 51-39 | 56.7 | 7.5 | 17.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 46-38 | 54.8 | 5.4 | 13.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 105-91 | 53.6 | 3.7 | 6.1 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 30-19 | 61.2 | 12.5 | 32.5 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 45-35 | 56.2 | 6.9 | 17.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 58-44 | 56.9 | 7.5 | 16.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 52-39 | 57.1 | 8.0 | 17.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 59-46 | 56.2 | 7.0 | 14.9 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 74-61 | 54.8 | 5.3 | 10.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 34-15 | 69.4 | 19.6 | 32.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 29-11 | 72.5 | 22.8 | 38.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 25-13 | 65.8 | 16.0 | 25.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 91-73 | 55.5 | 5.5 | 5.4 |  |
| money_level+sharp_gap | close | pin limit <$1k | 106-100 | 51.5 | 1.0 | -2.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 21-13 | 61.8 | 12.1 | 17.9 |  |
| money_delta+money_level | close | pin limit <$1k | 13-20 | 39.4 | -11.1 | -24.6 |  |
| money_level+pin_rlm | close | pin limit <$1k | 11-13 | 45.8 | -4.8 | -12.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 17-19 | 47.2 | -3.2 | -9.8 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.3 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 50-75 | 40.0 | 3.1 | 7.9 | 0.33 |
| rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.2 | -30.8 | 1.28 |
| rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 6.0 | -11.9 | -0.04 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.6 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -50.9 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-31 | 43.6 | -7.1 | -15.3 | 0.14 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.0 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-18 | 33.3 | -20.5 | -36.1 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.1 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 6.4 | 1.6 | 1.51 |
| money_delta | early | first seen late | 4-2 | 66.7 | 24.4 | 101.0 | 0.23 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.3 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -27.3 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.8 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 950-858 | 52.5 | 2.6 | -0.9 | 0.04 |
| follow_move | early | first seen late | 56-44 | 56.0 | 6.1 | -2.9 | 0.55 |
| follow_move | early | pin $1-2k | 30-30 | 50.0 | 4.1 | -1.4 | -0.61 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 6.0 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.2 | 49.5 | 0.28 |
| rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.7 | -47.1 | 1.77 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 27.0 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.8 | 29.9 | 0.29 |
| money_level | early | <1k bets | 186-119 | 61.0 | 2.0 | -3.6 | -0.07 |
| money_level | early | first seen late | 40-21 | 65.6 | 10.2 | 11.3 | -0.35 |
| money_level | early | pin $1-2k | 12-9 | 57.1 | -4.7 | -6.7 | -0.24 |
| money_level | early | pin limit <$1k | 26-16 | 61.9 | 12.4 | 16.4 | 0.3 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 150-126 | 54.3 | 4.4 | 6.7 | 0.12 |
| sharp_gap | early | first seen late | 23-39 | 37.1 | -7.1 | -25.6 | 0.42 |
| sharp_gap | early | pin $1-2k | 9-12 | 42.9 | -14.9 | -32.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-21 | 44.7 | -2.0 | -13.4 | 0.48 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 109-93 | 54.0 | 4.9 | 12.2 | 0.37 |
| money_moving | early | first seen late | 22-13 | 62.9 | 14.2 | 22.5 | 0.1 |
| money_moving | early | pin $1-2k | 5-8 | 38.5 | -13.3 | -30.8 | 0.69 |
| money_moving | early | pin limit <$1k | 23-11 | 67.6 | 16.8 | 26.6 | 0.35 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -0.9 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-45 | 45.1 | -5.0 | -14.7 | 0.25 |
| pin_value | early | first seen late | 7-9 | 43.8 | -5.8 | -18.1 | -0.06 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.2 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-28 | 52.5 | 2.4 | -0.3 | 0.15 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.0 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 467-446 | 51.2 | -1.5 | -8.2 | 0.54 |
| consensus_gap | early | first seen late | 34-33 | 50.7 | -3.1 | -18.3 | -0.1 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.1 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-14 | 54.8 | 4.1 | 0.3 | 0.41 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.0 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 12.9 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.4 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 40.9 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.3 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.4 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 29.9 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.2 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -8.8 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -8.8 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.7 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.7 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 82-35 | 70.1 | 10.5 | 8.6 | 0.24 |
| follow_move+sharp_gap | early | <1k bets | 73-54 | 57.5 | 8.9 | 22.5 | 0.34 |
| money_level+sharp_gap | early | <1k bets | 107-65 | 62.2 | 5.4 | 0.1 | 0.04 |
| follow_move+money_moving | early | <1k bets | 49-40 | 55.1 | 7.3 | 31.6 | 0.63 |
| money_level+money_moving | early | <1k bets | 64-39 | 62.1 | 6.5 | 6.1 | 0.42 |
| consensus_gap+money_level | early | <1k bets | 48-34 | 58.5 | -5.9 | -16.1 | -0.04 |
| follow_move+rlm_quiet | early | <1k bets | 50-75 | 40.0 | 3.1 | 7.9 | 0.33 |
| follow_move+rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.2 | 49.5 | 0.28 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-21 | 46.2 | 11.9 | 66.6 | -0.09 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-28 | 45.1 | 8.5 | 46.5 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 26-31 | 45.6 | 9.2 | 49.5 | 0.28 |
| consensus_gap+follow_move | early | <1k bets | 79-52 | 60.3 | 4.8 | 9.7 | 1.0 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.8 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 16-13 | 55.2 | 20.8 | 111.6 | 1.3 |
| money_moving+sharp_gap | early | <1k bets | 69-55 | 55.6 | 8.6 | 27.6 | 0.5 |
| consensus_gap+money_moving | early | <1k bets | 19-14 | 57.6 | 3.4 | 19.3 | 1.39 |
| consensus_gap+sharp_gap | early | <1k bets | 32-27 | 54.2 | -3.4 | -5.8 | 0.08 |
| money_level+rlm_ratio | early | <1k bets | 6-10 | 37.5 | -2.7 | 2.3 | 1.3 |
| follow_move+pin_move | early | <1k bets | 11-17 | 39.3 | -9.9 | -21.5 | 0.14 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.8 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -13.5 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 6.4 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 9.2 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 4.3 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.3 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-15 | 51.6 | 2.7 | -3.1 | 0.4 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.6 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-7 | 41.7 | -10.2 | -20.8 | 1.14 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.7 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 3.0 | 6.5 | 1.63 |
| pin_value+sharp_gap | early | <1k bets | 1-7 | 12.5 | -40.2 | -76.1 | 1.59 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.5 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.4 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.4 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.4 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.6 | 42.6 | 1.67 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 36.3 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -27.3 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -27.3 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -14.2 | -52.3 | -1.47 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.2 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.2 | -30.8 | 1.28 |
| money_level+money_moving | early | first seen late | 13-7 | 65.0 | 13.0 | 24.7 | 0.01 |
| money_level+sharp_gap | early | first seen late | 16-15 | 51.6 | 2.1 | 3.5 | 0.06 |
| money_moving+sharp_gap | early | first seen late | 11-9 | 55.0 | 12.1 | 25.6 | 0.35 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.0 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 4-3 | 57.1 | 7.6 | 6.6 | -0.29 |
| follow_move+sharp_gap | early | first seen late | 14-17 | 45.2 | 0.1 | -19.6 | 1.06 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.3 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.5 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.7 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 1-2 | 33.3 | -16.5 | -36.4 | -1.0 |
| pin_value+sharp_gap | early | first seen late | 3-2 | 60.0 | 10.5 | 11.0 | 0.2 |
| rlm_quiet+sharp_gap | early | first seen late | 4-11 | 26.7 | -12.6 | -49.3 | 1.95 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.3 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 3-4 | 42.9 | -6.7 | -38.5 | -0.37 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.3 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 4-5 | 44.4 | 2.7 | -17.1 | 0.5 |
| follow_move+money_level | early | first seen late | 18-7 | 72.0 | 15.3 | 12.9 | 0.55 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 19.1 | 102.2 | 0.08 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 4-1 | 80.0 | 39.6 | 141.2 | 0.28 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| consensus_gap+follow_move | early | first seen late | 9-6 | 60.0 | 2.7 | -2.9 | 1.33 |
| consensus_gap+money_level | early | first seen late | 12-3 | 80.0 | 18.0 | 18.5 | -0.83 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.6 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 4-5 | 44.4 | -4.6 | -18.0 | 0.56 |
| follow_move+money_moving | early | first seen late | 9-3 | 75.0 | 23.5 | 20.0 | 0.85 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 17.7 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 3-1 | 75.0 | 25.7 | 38.8 | 0.25 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.8 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 51.8 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.8 | 26.0 | 1.33 |
| follow_move+rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.7 | -47.1 | 1.77 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.7 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 5-13 | 27.8 | -10.7 | -47.1 | 1.77 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 97.6 | 0.5 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.2 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 2-3 | 40.0 | 4.0 | -22.5 | 2.1 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 2-1 | 66.7 | 9.4 | 26.5 | 1.97 |
| rlm_quiet+rlm_ratio | early | first seen late | 3-10 | 23.1 | -14.5 | -56.5 | 2.17 |
| money_moving+rlm_quiet | early | first seen late | 1-1 | 50.0 | 11.5 | -6.2 | 3.9 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 50.4 | 95.2 | 1.0 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 6.0 | -11.9 | -0.04 |
| money_level+money_moving | early | pin $1-2k | 4-5 | 44.4 | -13.1 | -20.9 | 0.37 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 9-9 | 50.0 | -11.4 | -21.7 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -17.0 | -28.8 | 0.43 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.1 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -9.0 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -28.3 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.7 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.5 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-9 | 25.0 | -24.7 | -44.5 | -0.34 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 18.2 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 16.4 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.3 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.9 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.3 | -100.0 | -1.95 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.2 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.7 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-4 | 63.6 | 11.8 | 11.2 | 0.55 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.5 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-10 | 54.5 | 5.6 | 3.1 | 0.57 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 21.0 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.6 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.8 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.6 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-6 | 57.1 | 7.0 | 8.6 | 0.71 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.3 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-6 | 60.0 | 13.0 | 17.6 | 0.5 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.9 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 29.9 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-2 | 77.8 | 25.4 | 36.8 | 1.01 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.5 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.2 | -33.8 | 0.97 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.3 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.6 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 27.0 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.3 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 19.9 | 30.1 | 0.39 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.8 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-10 | 56.5 | 9.7 | 9.7 | 0.67 |
| money_moving+pin_value | early | pin limit <$1k | 6-2 | 75.0 | 25.1 | 43.2 | 1.38 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.5 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -21.1 | -46.0 | 1.29 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 27.0 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.2 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.3 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.3 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.3 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.3 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.7 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 6.0 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.2 | 90.9 | 0.0 |
