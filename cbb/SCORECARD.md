# CBB scorecard

Generated 2027-01-02 00:15 UTC. 2173 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1474 on or after it (forward).**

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
sample ran **48.3% favourites** (n=2170) and **50.1% overs** (n=2173) and **72.9% moneyline favourites** (n=1932).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1474 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 53-80 | 39.8 | 37.1 | 2.7 | +8.55 | 6.4 | 0.32 | 39.1 | no edge shown yet |
| pin_move | both | 24-38 | 38.7 | 51.0 | -12.3 | -15.43 | -24.9 | 0.32 | 45.2 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.1 | 3.1 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1176-1060 | 52.6 | 49.8 | 2.8 | -26.8 | -1.2 | 0.05 | 38.1 | no edge shown yet |
| rlm_ratio | both | 28-33 | 45.9 | 36.6 | 9.3 | +28.17 | 46.2 | 0.26 | 45.9 | no edge shown yet |
| money_level | both | 207-124 | 62.5 | 58.9 | 3.6 | -0.01 | -0.0 | -0.06 | 38.1 | no edge shown yet |
| sharp_gap | both | 161-140 | 53.5 | 49.8 | 3.7 | +13.22 | 4.4 | 0.15 | 40.9 | no edge shown yet |
| money_moving | both | 119-101 | 54.1 | 49.8 | 4.3 | +23.49 | 10.7 | 0.36 | 43.6 | no edge shown yet |
| pin_value | both | 40-48 | 45.5 | 50.2 | -4.7 | -12.35 | -14.0 | 0.21 | 38.6 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 582-547 | 51.6 | 52.6 | -1.0 | -70.35 | -6.2 | 0.49 | 46.9 | DROP: below break-even |
| follow_move+money_level | both | 95-36 | 72.5 | 59.4 | 13.1 | +18.83 | 14.4 | 0.22 | 42.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 81-58 | 58.3 | 48.7 | 9.6 | +31.0 | 22.3 | 0.35 | 43.2 | no edge shown yet |
| money_level+sharp_gap | both | 117-69 | 62.9 | 56.7 | 6.2 | +3.96 | 2.1 | 0.07 | 39.2 | no edge shown yet |
| follow_move+money_moving | both | 56-41 | 57.7 | 48.6 | 9.1 | +31.97 | 33.0 | 0.6 | 46.4 | no edge shown yet |
| money_level+money_moving | both | 74-43 | 63.2 | 56.1 | 7.1 | +9.13 | 7.8 | 0.38 | 45.3 | no edge shown yet |
| consensus_gap+money_level | both | 55-34 | 61.8 | 63.8 | -2.0 | -8.45 | -9.5 | -0.01 | 37.1 | no edge shown yet |
| follow_move+rlm_quiet | both | 53-80 | 39.8 | 37.1 | 2.7 | +8.55 | 6.4 | 0.32 | 39.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 28-33 | 45.9 | 36.6 | 9.3 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-23 | 45.2 | 34.8 | 10.5 | +24.87 | 59.2 | -0.04 | 40.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-31 | 43.6 | 37.1 | 6.5 | +21.64 | 39.3 | 0.19 | 40.0 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 28-33 | 45.9 | 36.6 | 9.3 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 89-53 | 62.7 | 55.9 | 6.8 | +17.44 | 12.3 | 0.92 | 54.2 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 38.6 | 6.4 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 17-14 | 54.8 | 34.6 | 20.2 | +32.43 | 104.6 | 1.14 | 58.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 74-59 | 55.6 | 47.8 | 7.9 | +33.79 | 25.4 | 0.51 | 48.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 23-15 | 60.5 | 54.2 | 6.3 | +7.9 | 20.8 | 1.19 | 57.9 | no edge shown yet |
| consensus_gap+sharp_gap | both | 34-30 | 53.1 | 56.0 | -2.9 | -4.42 | -6.9 | 0.16 | 40.6 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 39.4 | 1.8 | +1.43 | 8.4 | 1.09 | 64.7 | keep collecting (17/30) |
| follow_move+pin_move | both | 11-18 | 37.9 | 49.2 | -11.2 | -7.02 | -24.2 | 0.17 | 41.4 | keep collecting (29/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 38.9 | 11.1 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 38.5 | -13.5 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.1 | 3.1 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 35.7 | 1.8 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 35.3 | 0.4 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.2 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.7 | 3.3 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-15 | 53.1 | 49.0 | 4.2 | -0.08 | -0.2 | 0.39 | 34.4 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.2 | -15.9 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-8 | 50.0 | 51.6 | -1.6 | -0.8 | -5.0 | 0.79 | 43.8 | keep collecting (16/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.8 | -14.8 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-5 | 54.5 | 52.3 | 2.2 | +0.46 | 4.2 | 1.34 | 72.7 | keep collecting (11/30) |
| pin_value+sharp_gap | both | 2-8 | 20.0 | 52.4 | -32.4 | -6.22 | -62.2 | 1.27 | 60.0 | keep collecting (10/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 34.8 | 65.2 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.6 | -57.6 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.7 | -35.7 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.0 | 8.9 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.4 | -36.4 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-4 | 20.0 | 41.3 | -21.3 | -3.09 | -61.8 | -0.98 | 40.0 | keep collecting (5/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.3 | -27.3 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 27-58 | 31.8 | 30.0 | 1.8 | +6.51 | 7.7 | 0.28 | 35.3 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.1 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-21 | 53.3 | 49.7 | 3.6 | +1.12 | 2.5 | 0.4 | 46.7 | no edge shown yet |
| pin_move | moneyline | 6-11 | 35.3 | 54.0 | -18.7 | -4.88 | -28.7 | 0.56 | 58.8 | keep collecting (17/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.2 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.1 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.3 | -5.1 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.7 | 0.3 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.3 | -40.3 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 432-360 | 54.5 | 49.3 | 5.3 | -13.96 | -1.8 | 0.0 | 41.7 | no edge shown yet |
| follow_move | spread | 323-315 | 50.6 | 50.3 | 0.4 | -12.9 | -2.0 | -0.04 | 28.8 | no edge shown yet |
| follow_move | total | 421-385 | 52.2 | 50.0 | 2.3 | +0.06 | 0.0 | 0.17 | 41.9 | no edge shown yet |
| rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 13-6 | 68.4 | 49.7 | 18.8 | +5.95 | 31.3 | 0.58 | 57.9 | keep collecting (19/30) |
| money_level | moneyline | 124-53 | 70.1 | 66.5 | 3.5 | -4.29 | -2.4 | -0.1 | 39.5 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 77-62 | 55.4 | 50.3 | 5.1 | +7.76 | 5.6 | -0.06 | 37.4 | no edge shown yet |
| sharp_gap | moneyline | 89-71 | 55.6 | 49.7 | 5.9 | +16.6 | 10.4 | -0.06 | 40.6 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.4 | -29.4 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 69-57 | 54.8 | 50.0 | 4.8 | +5.93 | 4.7 | 0.35 | 40.5 | no edge shown yet |
| money_moving | moneyline | 62-48 | 56.4 | 49.6 | 6.8 | +24.52 | 22.3 | 0.36 | 46.4 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.3 | -16.9 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 53-45 | 54.1 | 50.0 | 4.1 | +3.31 | 3.4 | 0.3 | 40.8 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.6 | -57.6 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.7 | -9.2 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-20 | 53.5 | 50.1 | 3.4 | +0.73 | 1.7 | 0.02 | 39.5 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 263-257 | 50.6 | 55.8 | -5.2 | -62.37 | -12.0 | 0.54 | 49.4 | DROP: below break-even |
| consensus_gap | spread | 140-111 | 55.8 | 49.5 | 6.3 | +9.85 | 3.9 | 0.3 | 39.4 | no edge shown yet |
| consensus_gap | total | 179-179 | 50.0 | 50.1 | -0.1 | -17.84 | -5.0 | 0.54 | 48.6 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.6 | 1.1 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 27-58 | 31.8 | 30.0 | 1.8 | +6.51 | 7.7 | 0.28 | 35.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 45-29 | 60.8 | 47.5 | 13.3 | +27.03 | 36.5 | 0.12 | 37.8 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 28.8 | 7.8 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 28.7 | 7.7 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-25 | 37.5 | 29.6 | 7.9 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 52-25 | 67.5 | 60.9 | 6.6 | +12.22 | 15.9 | 0.93 | 53.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.9 | 12.7 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-16 | 62.8 | 59.0 | 3.8 | +3.29 | 7.7 | 0.06 | 44.2 | no edge shown yet |
| money_level+money_moving | moneyline | 42-17 | 71.2 | 61.9 | 9.3 | +6.12 | 10.4 | 0.53 | 45.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 71-30 | 70.3 | 62.4 | 7.9 | +1.28 | 1.3 | -0.1 | 38.6 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 40-31 | 56.3 | 45.8 | 10.5 | +30.88 | 43.5 | 0.5 | 50.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 58-14 | 80.6 | 67.0 | 13.5 | +7.12 | 9.9 | 0.11 | 37.5 | no edge shown yet |
| follow_move+money_moving | moneyline | 32-22 | 59.3 | 47.5 | 11.8 | +28.97 | 53.7 | 0.52 | 42.6 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 32.5 | 5.9 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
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
| follow_move+money_level | spread | 4-4 | 50.0 | 49.6 | 0.4 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | spread | 2-3 | 40.0 | 51.0 | -11.0 | -1.13 | -22.6 | 1.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.8 | -21.2 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.4 | -32.8 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 49.2 | -24.2 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.3 | -10.3 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.4 | -27.2 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 49.0 | 1.0 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.8 | -21.2 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.64 | -28.0 | 0.38 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.1 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 50.8 | -0.8 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 48.3 | -48.3 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 48.3 | -48.3 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 51.7 | -1.7 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 33-18 | 64.7 | 50.2 | 14.5 | +12.03 | 23.6 | 0.33 | 52.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 34-24 | 58.6 | 49.9 | 8.7 | +7.19 | 12.4 | 0.55 | 50.0 | no edge shown yet |
| money_level+sharp_gap | total | 43-30 | 58.9 | 50.2 | 8.7 | +9.0 | 12.3 | 0.19 | 41.1 | no edge shown yet |
| follow_move+money_moving | total | 22-16 | 57.9 | 50.0 | 7.9 | +4.13 | 10.9 | 0.61 | 52.6 | no edge shown yet |
| money_level+money_moving | total | 31-21 | 59.6 | 50.3 | 9.4 | +7.1 | 13.7 | 0.13 | 44.2 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-21 | 53.3 | 49.7 | 3.6 | +1.12 | 2.5 | 0.4 | 46.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-6 | 68.4 | 49.7 | 18.8 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.7 | 17.0 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-9 | 57.1 | 49.7 | 7.5 | +2.04 | 9.7 | 0.52 | 42.9 | keep collecting (21/30) |
| rlm_ratio+sharp_gap | total | 13-6 | 68.4 | 49.7 | 18.8 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.7 | 8.7 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 49.7 | 21.8 | +2.54 | 36.4 | 0.86 | 57.1 | keep collecting (7/30) |
| money_moving+sharp_gap | total | 33-21 | 61.1 | 50.0 | 11.1 | +9.0 | 16.7 | 0.41 | 44.4 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 32-20 | 61.5 | 50.0 | 11.6 | +8.86 | 17.0 | 1.04 | 61.5 | no edge shown yet |
| consensus_gap+money_level | total | 9-12 | 42.9 | 50.3 | -7.4 | -3.94 | -18.7 | 0.29 | 23.8 | keep collecting (21/30) |
| consensus_gap+sharp_gap | total | 7-12 | 36.8 | 50.1 | -13.3 | -5.71 | -30.1 | 0.42 | 36.8 | keep collecting (19/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.7 | -16.3 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.7 | 0.3 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.7 | 0.3 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.7 | -16.3 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.7 | 10.3 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.7 | 10.3 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.2 | 24.8 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-7 | 58.8 | 50.2 | 8.6 | +2.02 | 11.9 | 0.41 | 41.2 | keep collecting (17/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.3 | -17.0 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-4 | 63.6 | 50.3 | 13.4 | +2.25 | 20.4 | 1.0 | 45.5 | keep collecting (11/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.1 | -3.4 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.63 | -10.9 | 1.27 | 60.0 | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-2 | 75.0 | 49.9 | 25.1 | +3.46 | 43.2 | 1.38 | 62.5 | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.7 | 50.3 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-3 | 40.0 | 50.2 | -10.2 | -1.22 | -24.4 | 1.8 | 60.0 | keep collecting (5/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.3 | -50.3 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.7 | -49.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 566-801 | 41.4 | 40.7 | 0.7 | -79.49 | -5.8 |  |  | no edge shown yet |
| pin_move | both | 1151-1102 | 51.1 | 49.4 | 1.7 | +11.68 | 0.5 |  |  | no edge shown yet |
| money_delta | both | 648-792 | 45.0 | 43.5 | 1.5 | -44.64 | -3.1 |  |  | no edge shown yet |
| pin_rlm | both | 288-369 | 43.8 | 40.4 | 3.4 | +6.18 | 0.9 |  |  | no edge shown yet |
| follow_move | both | 1788-1717 | 51.0 | 49.7 | 1.3 | -124.38 | -3.5 |  |  | no edge shown yet |
| rlm_ratio | both | 404-532 | 43.2 | 41.4 | 1.7 | -30.98 | -3.3 |  |  | no edge shown yet |
| money_level | both | 2337-1776 | 56.8 | 56.0 | 0.8 | -188.26 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | both | 1882-2054 | 47.8 | 48.2 | -0.4 | -289.05 | -7.3 |  |  | DROP: below break-even |
| money_moving | both | 1888-2051 | 47.9 | 48.4 | -0.4 | -288.73 | -7.3 |  |  | DROP: below break-even |
| pin_value | both | 783-719 | 52.1 | 49.1 | 3.0 | +17.86 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | both | 654-549 | 54.4 | 53.8 | 0.6 | -76.03 | -6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 844-797 | 51.4 | 49.3 | 2.2 | +23.83 | 1.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 480-648 | 42.6 | 42.3 | 0.3 | -58.08 | -5.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 477-642 | 42.6 | 42.2 | 0.4 | -54.64 | -4.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1828-2001 | 47.7 | 48.2 | -0.5 | -275.05 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 457-264 | 63.4 | 61.8 | 1.6 | -15.14 | -2.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 566-801 | 41.4 | 40.7 | 0.7 | -79.49 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 287-329 | 46.6 | 41.8 | 4.8 | +40.66 | 6.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 220-163 | 57.4 | 55.0 | 2.4 | -11.08 | -2.9 |  |  | no edge shown yet |
| follow_move+money_level | both | 973-701 | 58.1 | 56.5 | 1.6 | -49.94 | -3.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 1211-1048 | 53.6 | 53.6 | 0.0 | -139.95 | -6.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1206-1047 | 53.5 | 53.4 | 0.1 | -141.42 | -6.3 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 276-263 | 51.2 | 52.1 | -0.9 | -36.79 | -6.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 170-128 | 57.0 | 53.8 | 3.3 | +12.63 | 4.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 198-179 | 52.5 | 48.3 | 4.2 | +18.45 | 4.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 273-264 | 50.8 | 51.6 | -0.7 | -37.33 | -7.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 906-961 | 48.5 | 48.1 | 0.5 | -87.74 | -4.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 288-220 | 56.7 | 49.7 | 7.0 | +47.87 | 9.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 909-973 | 48.3 | 47.9 | 0.4 | -96.27 | -5.1 |  |  | DROP: below break-even |
| money_level+pin_move | both | 590-501 | 54.1 | 53.8 | 0.2 | -29.82 | -2.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 405-368 | 52.4 | 50.3 | 2.1 | -14.21 | -1.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 606-628 | 49.1 | 47.8 | 1.3 | +5.9 | 0.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 366-352 | 51.0 | 48.5 | 2.5 | +1.35 | 0.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 373-322 | 53.7 | 49.8 | 3.9 | +11.6 | 1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 600-636 | 48.5 | 47.6 | 0.9 | -4.3 | -0.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 368-360 | 50.5 | 48.5 | 2.0 | -4.94 | -0.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 318-391 | 44.9 | 43.2 | 1.6 | -27.69 | -3.9 |  |  | no edge shown yet |
| money_delta+pin_move | both | 221-236 | 48.4 | 44.4 | 4.0 | +16.55 | 3.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 189-253 | 42.8 | 40.0 | 2.8 | -9.05 | -2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 404-532 | 43.2 | 41.4 | 1.7 | -30.98 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 313-433 | 42.0 | 40.4 | 1.6 | -17.91 | -2.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 397-516 | 43.5 | 41.5 | 1.9 | -22.59 | -2.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 257-379 | 40.4 | 39.2 | 1.2 | -15.88 | -2.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 313-443 | 41.4 | 40.3 | 1.1 | -27.26 | -3.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 404-532 | 43.2 | 41.4 | 1.7 | -30.98 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 152-178 | 46.1 | 47.3 | -1.2 | -33.14 | -10.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 37-67 | 35.6 | 37.8 | -2.3 | -30.78 | -29.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 34-37 | 47.9 | 38.5 | 9.4 | -2.91 | -4.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 206-284 | 42.0 | 41.2 | 0.9 | -25.62 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 26-37 | 41.3 | 39.5 | 1.7 | -10.06 | -16.0 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 72-64 | 52.9 | 46.6 | 6.3 | +2.92 | 2.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 284-357 | 44.3 | 40.5 | 3.8 | +14.07 | 2.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 288-369 | 43.8 | 40.4 | 3.4 | +6.18 | 0.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 115-120 | 48.9 | 46.6 | 2.4 | -12.64 | -5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 69-62 | 52.7 | 40.2 | 12.5 | +27.83 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 238-268 | 47.0 | 41.0 | 6.0 | +43.78 | 8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 146-204 | 41.7 | 39.9 | 1.8 | -16.02 | -4.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 276-290 | 48.8 | 42.4 | 6.4 | +64.18 | 11.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | both | 241-246 | 49.5 | 42.7 | 6.8 | +58.43 | 12.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_quiet | both | 155-197 | 44.0 | 38.5 | 5.6 | +37.14 | 10.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 238-268 | 47.0 | 41.0 | 6.0 | +43.78 | 8.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 135-117 | 53.6 | 46.9 | 6.7 | +26.03 | 10.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 80-73 | 52.3 | 47.8 | 4.4 | +10.91 | 7.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 68-51 | 57.1 | 47.5 | 9.6 | +11.45 | 9.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | both | 75-68 | 52.4 | 45.8 | 6.6 | +1.57 | 1.1 |  |  | no edge shown yet |
| book_lag+money_delta | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 166-417 | 28.5 | 28.0 | 0.5 | -65.86 | -11.3 |  |  | no edge shown yet |
| rlm_quiet | spread | 134-130 | 50.8 | 50.9 | -0.1 | -5.35 | -2.0 |  |  | no edge shown yet |
| rlm_quiet | total | 266-254 | 51.2 | 49.7 | 1.5 | -8.29 | -1.6 |  |  | no edge shown yet |
| pin_move | moneyline | 276-285 | 49.2 | 47.3 | 1.9 | +32.22 | 5.7 |  |  | no edge shown yet |
| pin_move | spread | 423-404 | 51.1 | 50.2 | 0.9 | -18.36 | -2.2 |  |  | no edge shown yet |
| pin_move | total | 452-413 | 52.3 | 50.0 | 2.3 | -2.18 | -0.3 |  |  | no edge shown yet |
| money_delta | moneyline | 143-315 | 31.2 | 29.2 | 2.0 | -28.46 | -6.2 |  |  | no edge shown yet |
| money_delta | spread | 221-220 | 50.1 | 50.6 | -0.5 | -19.44 | -4.4 |  |  | no edge shown yet |
| money_delta | total | 284-257 | 52.5 | 49.7 | 2.7 | +3.26 | 0.6 |  |  | no edge shown yet |
| pin_rlm | moneyline | 81-215 | 27.4 | 28.8 | -1.5 | -29.37 | -9.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 62-43 | 59.0 | 50.4 | 8.6 | +13.19 | 12.6 |  |  | no edge shown yet |
| pin_rlm | total | 145-111 | 56.6 | 49.7 | 6.9 | +22.36 | 8.7 |  |  | no edge shown yet |
| follow_move | moneyline | 617-617 | 50.0 | 49.0 | 1.0 | -95.55 | -7.7 |  |  | DROP: below break-even |
| follow_move | spread | 524-501 | 51.1 | 50.2 | 0.9 | -19.37 | -1.9 |  |  | no edge shown yet |
| follow_move | total | 647-599 | 51.9 | 50.0 | 2.0 | -9.47 | -0.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 106-269 | 28.3 | 28.8 | -0.5 | -41.11 | -11.0 |  |  | DROP: below break-even |
| rlm_ratio | spread | 77-72 | 51.7 | 50.5 | 1.2 | -1.91 | -1.3 |  |  | no edge shown yet |
| rlm_ratio | total | 221-191 | 53.6 | 49.7 | 3.9 | +12.04 | 2.9 |  |  | no edge shown yet |
| money_level | moneyline | 934-395 | 70.3 | 68.7 | 1.6 | -69.1 | -5.2 |  |  | DROP: below break-even |
| money_level | spread | 684-641 | 51.6 | 49.6 | 2.0 | -25.01 | -1.9 |  |  | no edge shown yet |
| money_level | total | 719-740 | 49.3 | 50.3 | -1.0 | -94.14 | -6.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 543-693 | 43.9 | 44.6 | -0.6 | -142.37 | -11.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 651-655 | 49.8 | 49.8 | 0.0 | -67.2 | -5.1 |  |  | DROP: below break-even |
| sharp_gap | total | 688-706 | 49.4 | 49.9 | -0.6 | -79.48 | -5.7 |  |  | DROP: below break-even |
| money_moving | moneyline | 548-683 | 44.5 | 45.0 | -0.5 | -135.93 | -11.0 |  |  | DROP: below break-even |
| money_moving | spread | 655-651 | 50.2 | 49.8 | 0.3 | -59.52 | -4.6 |  |  | DROP: below break-even |
| money_moving | total | 685-717 | 48.9 | 49.9 | -1.1 | -93.28 | -6.7 |  |  | DROP: below break-even |
| pin_value | moneyline | 29-74 | 28.2 | 36.6 | -8.4 | -3.2 | -3.1 |  |  | no edge shown yet |
| pin_value | spread | 348-303 | 53.5 | 50.0 | 3.5 | -0.85 | -0.1 |  |  | no edge shown yet |
| pin_value | total | 406-342 | 54.3 | 50.1 | 4.2 | +21.9 | 2.9 |  |  | no edge shown yet |
| book_lag | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 359-294 | 55.0 | 57.1 | -2.1 | -80.18 | -12.3 |  |  | no edge shown yet |
| consensus_gap | spread | 119-109 | 52.2 | 49.7 | 2.5 | -6.62 | -2.9 |  |  | no edge shown yet |
| consensus_gap | total | 176-146 | 54.7 | 50.1 | 4.5 | +10.78 | 3.3 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 302-114 | 72.6 | 70.4 | 2.2 | -0.52 | -0.1 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 223-228 | 49.4 | 47.0 | 2.4 | +25.55 | 5.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 166-417 | 28.5 | 28.0 | 0.5 | -65.86 | -11.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 88-143 | 38.1 | 27.9 | 10.2 | +42.7 | 18.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 120-94 | 56.1 | 58.9 | -2.8 | -30.39 | -14.2 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 406-170 | 70.5 | 68.8 | 1.7 | -32.45 | -5.6 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 515-663 | 43.7 | 44.4 | -0.7 | -127.79 | -10.8 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 265-342 | 43.7 | 44.0 | -0.3 | -53.25 | -8.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 264-345 | 43.3 | 43.6 | -0.3 | -56.48 | -9.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 375-206 | 64.5 | 64.3 | 0.3 | -51.03 | -8.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 369-206 | 64.2 | 63.9 | 0.2 | -54.54 | -9.5 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 106-269 | 28.3 | 28.8 | -0.5 | -41.11 | -11.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 91-233 | 28.1 | 27.9 | 0.2 | -22.38 | -6.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 104-259 | 28.7 | 28.8 | -0.2 | -34.13 | -9.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 84-221 | 27.5 | 27.6 | -0.1 | -17.44 | -5.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 93-235 | 28.4 | 27.7 | 0.6 | -21.9 | -6.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 106-269 | 28.3 | 28.8 | -0.5 | -41.11 | -11.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 137-137 | 50.0 | 54.3 | -4.3 | -33.5 | -12.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 8-50 | 13.8 | 28.1 | -14.3 | -39.75 | -68.5 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-29 | 23.7 | 28.5 | -4.8 | -17.21 | -45.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 133-138 | 49.1 | 53.3 | -4.2 | -34.91 | -12.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 9-24 | 27.3 | 30.1 | -2.8 | -12.22 | -37.0 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 12-22 | 35.3 | 36.7 | -1.4 | -9.75 | -28.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 80-206 | 28.0 | 28.7 | -0.8 | -21.67 | -7.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 81-215 | 27.4 | 28.8 | -1.5 | -29.37 | -9.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 16-32 | 33.3 | 36.8 | -3.4 | +5.99 | 12.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 17-37 | 31.5 | 34.9 | -3.4 | -18.66 | -34.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 76-43 | 63.9 | 59.3 | 4.5 | +14.91 | 12.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | moneyline | 145-87 | 62.5 | 67.8 | -5.3 | -16.99 | -7.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | moneyline | 21-42 | 33.3 | 29.5 | 3.9 | +5.02 | 8.0 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 76-174 | 30.4 | 30.6 | -0.2 | -32.65 | -13.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 71-145 | 32.9 | 29.0 | 3.9 | +13.61 | 6.3 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 123-293 | 29.6 | 28.9 | 0.6 | -28.58 | -6.9 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 43-88 | 32.8 | 30.1 | 2.7 | +2.16 | 1.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 43-128 | 25.1 | 29.4 | -4.3 | -34.27 | -20.0 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 62-142 | 30.4 | 28.2 | 2.2 | -15.25 | -7.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 57-155 | 26.9 | 29.7 | -2.8 | -33.13 | -15.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 124-290 | 30.0 | 28.8 | 1.1 | -24.54 | -5.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 119-171 | 41.0 | 40.5 | 0.6 | +21.01 | 7.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 69-136 | 33.7 | 29.1 | 4.6 | +28.62 | 14.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 60-110 | 35.3 | 29.2 | 6.1 | +28.66 | 16.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 116-178 | 39.5 | 40.0 | -0.5 | +14.45 | 4.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 58-122 | 32.2 | 27.6 | 4.7 | +22.81 | 12.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 71-145 | 32.9 | 29.0 | 3.9 | +13.61 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 7-17 | 29.2 | 40.5 | -11.4 | +0.46 | 1.9 |  |  | keep collecting (24/30) |
| pin_value+rlm_quiet | moneyline | 5-10 | 33.3 | 27.3 | 6.0 | +6.12 | 40.8 |  |  | keep collecting (15/30) |
| money_delta+money_level | moneyline | 24-39 | 38.1 | 35.2 | 2.9 | -10.03 | -15.9 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.4 | -26.0 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 10-21 | 32.3 | 41.9 | -9.7 | -9.61 | -31.0 |  |  | no edge shown yet |
| money_delta+pin_value | moneyline | 8-28 | 22.2 | 27.3 | -5.1 | +1.58 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 15-46 | 24.6 | 32.5 | -7.9 | -2.81 | -4.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 15-48 | 23.8 | 33.8 | -10.0 | -4.81 | -7.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 4-22 | 15.4 | 27.3 | -11.9 | -16.16 | -62.2 |  |  | keep collecting (26/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.3 | -4.2 | -5.8 | -44.6 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 284-257 | 52.5 | 50.3 | 2.2 | +3.46 | 0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 647-647 | 50.0 | 49.8 | 0.2 | -62.81 | -4.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 134-130 | 50.8 | 50.9 | -0.1 | -5.35 | -2.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 500-479 | 51.1 | 49.6 | 1.4 | -28.09 | -2.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 503-486 | 50.9 | 49.6 | 1.2 | -32.39 | -3.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 68-72 | 48.6 | 50.9 | -2.3 | -8.93 | -6.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 84-69 | 54.9 | 49.8 | 5.1 | +3.41 | 2.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 239-217 | 52.4 | 49.9 | 2.5 | +0.97 | 0.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 255-240 | 51.5 | 50.1 | 1.4 | -7.33 | -1.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 252-243 | 50.9 | 50.1 | 0.8 | -13.1 | -2.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 210-187 | 52.9 | 49.9 | 3.0 | +3.04 | 0.8 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 223-203 | 52.3 | 50.1 | 2.3 | -1.2 | -0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 221-203 | 52.1 | 50.1 | 2.1 | -3.02 | -0.7 |  |  | no edge shown yet |
| money_delta+money_level | spread | 70-74 | 48.6 | 50.3 | -1.6 | -10.8 | -7.5 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 142-148 | 49.0 | 50.5 | -1.5 | -19.67 | -6.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 138-146 | 48.6 | 50.4 | -1.9 | -21.27 | -7.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 52-51 | 50.5 | 49.3 | 1.2 | -6.23 | -6.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 52-55 | 48.6 | 49.5 | -0.9 | -10.09 | -9.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 53-56 | 48.6 | 49.5 | -0.9 | -10.26 | -9.4 |  |  | no edge shown yet |
| money_level+pin_value | spread | 166-143 | 53.7 | 49.6 | 4.2 | +0.45 | 0.1 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 164-148 | 52.6 | 49.8 | 2.7 | -5.88 | -1.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 165-149 | 52.5 | 49.8 | 2.7 | -6.05 | -1.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 92-86 | 51.7 | 50.8 | 0.9 | -1.58 | -0.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 77-72 | 51.7 | 50.5 | 1.2 | -1.91 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 33-35 | 48.5 | 50.7 | -2.2 | -5.07 | -7.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 77-72 | 51.7 | 50.5 | 1.2 | -1.91 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 77-72 | 51.7 | 50.5 | 1.2 | -1.91 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 103-70 | 59.5 | 50.2 | 9.4 | +20.52 | 11.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 157-133 | 54.1 | 50.2 | 4.0 | +4.38 | 1.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 40-37 | 51.9 | 50.0 | 1.9 | -2.28 | -3.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 30-21 | 58.8 | 50.0 | 8.9 | +5.03 | 9.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 8-7 | 53.3 | 51.0 | 2.3 | -0.07 | -0.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.0 | -5.7 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 41-36 | 53.2 | 50.9 | 2.3 | +1.84 | 2.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 46-43 | 51.7 | 50.9 | 0.8 | -0.85 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 23-20 | 53.5 | 50.9 | 2.6 | +1.07 | 2.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 42-44 | 48.8 | 50.9 | -2.0 | -5.54 | -6.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 13-11 | 54.2 | 50.4 | 3.7 | +0.3 | 1.2 |  |  | keep collecting (24/30) |
| money_delta+pin_move | spread | 69-64 | 51.9 | 50.7 | 1.2 | -1.44 | -1.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 55-42 | 56.7 | 50.6 | 6.1 | +6.31 | 6.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 62-43 | 59.0 | 50.4 | 8.6 | +13.19 | 12.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 62-43 | 59.0 | 50.4 | 8.6 | +13.19 | 12.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 22-13 | 62.9 | 50.5 | 12.3 | +6.34 | 18.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 62-43 | 59.0 | 50.4 | 8.6 | +13.19 | 12.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.7 | 20.7 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 45-40 | 52.9 | 50.2 | 2.7 | +0.99 | 1.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 56-39 | 58.9 | 50.4 | 8.5 | +11.79 | 12.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 17-10 | 63.0 | 50.7 | 12.3 | +4.92 | 18.2 |  |  | keep collecting (27/30) |
| follow_move+pin_rlm | spread | 47-32 | 59.5 | 50.5 | 9.0 | +10.7 | 13.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 28-21 | 57.1 | 50.7 | 6.4 | +4.37 | 8.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 17-11 | 60.7 | 51.0 | 9.7 | +4.52 | 16.1 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_ratio | spread | 47-32 | 59.5 | 50.5 | 9.0 | +10.7 | 13.5 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 33-20 | 62.3 | 50.1 | 12.2 | +9.98 | 18.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 215-207 | 50.9 | 49.8 | 1.2 | -9.83 | -2.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 215-206 | 51.1 | 49.8 | 1.3 | -8.83 | -2.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 666-691 | 49.1 | 49.9 | -0.9 | -84.45 | -6.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 266-254 | 51.2 | 49.7 | 1.5 | -8.29 | -1.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 70-48 | 59.3 | 50.1 | 9.2 | +14.28 | 12.1 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 103-99 | 51.0 | 50.3 | 0.7 | -8.39 | -4.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 87-71 | 55.1 | 50.1 | 5.0 | +6.81 | 4.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 54-48 | 52.9 | 50.1 | 2.8 | -0.0 | -0.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 98-78 | 55.7 | 50.1 | 5.6 | +9.05 | 5.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 87-70 | 55.4 | 50.1 | 5.4 | +7.85 | 5.0 |  |  | no edge shown yet |
| follow_move+money_level | total | 328-314 | 51.1 | 50.2 | 0.9 | -18.46 | -2.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 386-379 | 50.5 | 49.9 | 0.5 | -27.17 | -3.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 337-312 | 51.9 | 50.0 | 1.9 | -5.18 | -0.8 |  |  | no edge shown yet |
| follow_move+pin_value | total | 178-133 | 57.2 | 50.1 | 7.2 | +26.89 | 8.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 393-385 | 50.5 | 49.9 | 0.6 | -26.69 | -3.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 336-363 | 48.1 | 50.2 | -2.1 | -60.83 | -8.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 235-227 | 50.9 | 50.2 | 0.6 | -15.86 | -3.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 231-211 | 52.3 | 50.3 | 2.0 | -5.6 | -1.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 334-355 | 48.5 | 50.2 | -1.7 | -54.49 | -7.9 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 264-254 | 51.0 | 50.0 | 1.0 | -13.91 | -2.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 187-158 | 54.2 | 50.0 | 4.2 | +10.05 | 2.9 |  |  | no edge shown yet |
| pin_move+pin_value | total | 206-168 | 55.1 | 50.1 | 5.0 | +16.83 | 4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 263-255 | 50.8 | 49.9 | 0.8 | -15.73 | -3.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 188-163 | 53.6 | 50.0 | 3.5 | +5.92 | 1.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 150-131 | 53.4 | 49.8 | 3.6 | +6.54 | 2.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 109-84 | 56.5 | 49.8 | 6.7 | +15.82 | 8.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 86-75 | 53.4 | 49.7 | 3.7 | +4.35 | 2.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 131-114 | 53.5 | 49.7 | 3.8 | +6.9 | 2.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 221-191 | 53.6 | 49.7 | 3.9 | +12.04 | 2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 116-94 | 55.2 | 49.7 | 5.5 | +12.59 | 6.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 176-157 | 52.9 | 49.7 | 3.2 | +5.32 | 1.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 216-185 | 53.9 | 49.7 | 4.1 | +13.45 | 3.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 150-138 | 52.1 | 49.7 | 2.4 | +0.5 | 0.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 178-164 | 52.0 | 49.7 | 2.4 | +0.18 | 0.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 221-191 | 53.6 | 49.7 | 3.9 | +12.04 | 2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 35-9 | 79.5 | 49.8 | 29.7 | +22.51 | 51.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.7 | 18.0 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 20-6 | 76.9 | 49.8 | 27.1 | +11.99 | 46.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | total | 72-47 | 60.5 | 49.8 | 10.7 | +18.14 | 15.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 56-40 | 58.3 | 49.7 | 8.6 | +11.01 | 11.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 48-31 | 60.8 | 49.8 | 11.0 | +12.33 | 15.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 120-91 | 56.9 | 49.7 | 7.2 | +19.47 | 9.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 58-65 | 47.2 | 49.9 | -2.7 | -12.31 | -10.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 75-55 | 57.7 | 49.7 | 8.0 | +13.88 | 10.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 27-22 | 55.1 | 49.8 | 5.3 | +2.69 | 5.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 53-43 | 55.2 | 49.9 | 5.3 | +5.02 | 5.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 142-108 | 56.8 | 49.7 | 7.1 | +22.55 | 9.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_rlm | total | 145-111 | 56.6 | 49.7 | 6.9 | +22.36 | 8.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 125-97 | 56.3 | 49.7 | 6.6 | +17.98 | 8.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 120-91 | 56.9 | 49.7 | 7.2 | +19.47 | 9.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 145-111 | 56.6 | 49.7 | 6.9 | +22.36 | 8.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 80-64 | 55.6 | 49.7 | 5.9 | +9.8 | 6.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-7 | 61.1 | 49.7 | 11.4 | +2.94 | 16.3 |  |  | keep collecting (18/30) |
| pin_rlm+pin_value | total | 49-33 | 59.8 | 49.7 | 10.0 | +11.4 | 13.9 |  |  | no edge shown yet |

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
| rlm_quiet | both | 76-100 | 43.2 | 36.4 | 6.8 | +22.98 | 13.1 | 0.35 | 41.5 | no edge shown yet |
| pin_move | both | 27-43 | 38.6 | 50.0 | -11.4 | -17.65 | -25.2 | 0.33 | 47.1 | DROP: below break-even |
| money_delta | both | 14-16 | 46.7 | 39.4 | 7.3 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.2 | -26.2 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1536-1373 | 52.8 | 50.4 | 2.4 | -64.72 | -2.2 | 0.09 | 39.2 | no edge shown yet |
| rlm_ratio | both | 51-43 | 54.3 | 36.8 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 305-194 | 61.1 | 59.1 | 2.0 | -16.18 | -3.2 | -0.19 | 37.9 | no edge shown yet |
| sharp_gap | both | 248-215 | 53.6 | 49.2 | 4.4 | +12.47 | 2.7 | 0.16 | 42.3 | no edge shown yet |
| money_moving | both | 177-158 | 52.8 | 50.4 | 2.4 | +10.9 | 3.3 | 0.32 | 44.2 | no edge shown yet |
| pin_value | both | 61-66 | 48.0 | 49.9 | -1.8 | -11.65 | -9.2 | 0.13 | 37.8 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.0 | -31.0 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 756-768 | 49.6 | 51.3 | -1.7 | -118.15 | -7.8 | 0.46 | 46.5 | DROP: below break-even |
| consensus_gap+follow_move | both | 108-80 | 57.4 | 54.6 | 2.9 | +7.2 | 3.8 | 0.87 | 54.8 | no edge shown yet |
| consensus_gap+money_level | both | 73-49 | 59.8 | 64.6 | -4.8 | -12.77 | -10.5 | -0.06 | 38.5 | no edge shown yet |
| consensus_gap+money_moving | both | 29-29 | 50.0 | 53.5 | -3.5 | -2.57 | -4.4 | 0.91 | 53.4 | no edge shown yet |
| consensus_gap+sharp_gap | both | 48-57 | 45.7 | 52.6 | -6.8 | -21.69 | -20.7 | 0.37 | 42.9 | DROP: below break-even |
| money_level+money_moving | both | 106-70 | 60.2 | 57.1 | 3.1 | +0.81 | 0.5 | 0.23 | 47.7 | no edge shown yet |
| money_level+sharp_gap | both | 171-105 | 62.0 | 56.6 | 5.4 | +1.0 | 0.4 | -0.02 | 40.6 | no edge shown yet |
| money_moving+sharp_gap | both | 107-92 | 53.8 | 48.1 | 5.6 | +28.26 | 14.2 | 0.44 | 48.7 | no edge shown yet |
| follow_move+money_level | both | 150-61 | 71.1 | 59.9 | 11.2 | +20.53 | 9.7 | 0.1 | 43.6 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.4 | 7.7 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 90-63 | 58.8 | 50.0 | 8.8 | +37.06 | 24.2 | 0.64 | 51.0 | no edge shown yet |
| follow_move+sharp_gap | both | 130-80 | 61.9 | 48.8 | 13.2 | +49.14 | 23.4 | 0.4 | 46.2 | !! CHECK: follow_move+sharp_gap early both all sits +13.2 pts from its base (48.8%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.4 | -3.9 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.0 | 5.8 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.0 | 6.5 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 50.0 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 76-100 | 43.2 | 36.4 | 6.8 | +22.98 | 13.1 | 0.35 | 41.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 37.6 | 9.9 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-39 | 50.6 | 36.6 | 14.0 | +32.8 | 41.5 | 0.13 | 41.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 51-43 | 54.3 | 36.8 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-28 | 54.8 | 35.2 | 19.7 | +38.13 | 61.5 | 0.03 | 43.5 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 51-43 | 54.3 | 36.8 | 17.4 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 26-19 | 57.8 | 36.2 | 21.6 | +39.29 | 87.3 | 0.86 | 55.6 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-18 | 43.8 | 48.5 | -4.8 | -4.23 | -13.2 | 0.23 | 46.9 | no edge shown yet |
| consensus_gap+pin_value | both | 23-25 | 47.9 | 48.7 | -0.8 | -4.94 | -10.3 | 0.36 | 39.6 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.2 | 23.8 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.2 | 40.5 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.0 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.1 | -27.1 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 34.7 | -18.0 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.2 | -26.2 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.4 | -9.0 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.3 | 24.4 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-10 | 33.3 | 49.9 | -16.6 | -5.49 | -36.6 | 0.53 | 46.7 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.8 | -1.8 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-9 | 55.0 | 51.1 | 3.9 | +0.92 | 4.6 | 0.64 | 40.0 | keep collecting (20/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-15 | 46.4 | 38.6 | 7.8 | +3.16 | 11.3 | 1.39 | 75.0 | keep collecting (28/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.6 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.7 | -18.0 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.1 | 6.3 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.4 | -27.8 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.1 | 5.9 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.4 | 10.1 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-5 | 58.3 | 52.2 | 6.2 | +1.37 | 11.4 | 1.14 | 66.7 | keep collecting (12/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-4 | 20.0 | 41.2 | -21.2 | -3.09 | -61.8 | -0.98 | 40.0 | keep collecting (5/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 39-75 | 34.2 | 29.1 | 5.1 | +13.91 | 12.2 | 0.28 | 38.6 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-24 | 58.6 | 49.9 | 8.7 | +7.25 | 12.5 | 0.53 | 48.3 | no edge shown yet |
| pin_move | moneyline | 7-13 | 35.0 | 50.0 | -15.0 | -5.96 | -29.8 | 0.49 | 60.0 | keep collecting (20/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 49.9 | 7.2 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.2 | -26.2 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 583-464 | 55.7 | 50.9 | 4.8 | -35.08 | -3.4 | 0.06 | 42.8 | no edge shown yet |
| follow_move | spread | 415-419 | 49.8 | 50.2 | -0.4 | -31.39 | -3.8 | -0.05 | 29.9 | no edge shown yet |
| follow_move | total | 538-490 | 52.3 | 50.0 | 2.3 | +1.76 | 0.2 | 0.22 | 43.0 | no edge shown yet |
| rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.2 | +33.03 | 56.9 | 0.2 | 46.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.2 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 24-9 | 72.7 | 49.9 | 22.8 | +13.07 | 39.6 | 0.73 | 60.6 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 188-78 | 70.7 | 67.1 | 3.6 | -6.27 | -2.4 | -0.26 | 39.8 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.3 | -5.9 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 107-103 | 51.0 | 50.0 | 0.9 | -6.1 | -2.9 | -0.17 | 34.8 | no edge shown yet |
| sharp_gap | moneyline | 128-116 | 52.5 | 48.5 | 4.0 | +2.21 | 0.9 | -0.0 | 42.6 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.2 | -8.3 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 111-86 | 56.3 | 50.0 | 6.4 | +15.17 | 7.7 | 0.29 | 40.6 | no edge shown yet |
| money_moving | moneyline | 91-77 | 54.2 | 50.8 | 3.3 | +13.49 | 8.0 | 0.24 | 45.2 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.4 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 78-71 | 52.3 | 50.0 | 2.4 | +0.08 | 0.1 | 0.34 | 41.6 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.4 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-27 | 55.7 | 50.0 | 5.7 | +3.57 | 5.9 | 0.0 | 39.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 334-384 | 46.5 | 52.9 | -6.4 | -107.78 | -15.0 | 0.44 | 47.5 | DROP: below break-even |
| consensus_gap | spread | 187-157 | 54.4 | 49.5 | 4.9 | +5.16 | 1.5 | 0.29 | 39.5 | no edge shown yet |
| consensus_gap | total | 235-227 | 50.9 | 50.0 | 0.9 | -15.54 | -3.4 | 0.63 | 50.2 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 60-42 | 58.8 | 58.5 | 0.3 | +1.9 | 1.9 | 0.76 | 52.9 | no edge shown yet |
| follow_move+money_level | moneyline | 98-23 | 81.0 | 67.2 | 13.7 | +11.25 | 9.3 | -0.11 | 39.7 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 69.0 | -4.1 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.3 | -4.0 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 39-75 | 34.2 | 29.1 | 5.1 | +13.91 | 12.2 | 0.28 | 38.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-32 | 44.8 | 28.7 | 16.2 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 70-43 | 61.9 | 47.8 | 14.2 | +31.28 | 27.7 | 0.14 | 41.6 | no edge shown yet |
| money_level+money_moving | moneyline | 60-25 | 70.6 | 64.8 | 5.8 | +3.98 | 4.7 | 0.22 | 47.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-24 | 42.9 | 28.2 | 14.7 | +27.5 | 65.5 | -0.12 | 40.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.0 | 11.6 | +23.54 | 49.0 | -0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-32 | 44.8 | 28.7 | 16.2 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 53-33 | 61.6 | 50.0 | 11.6 | +33.11 | 38.5 | 0.47 | 45.3 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 30.7 | 8.8 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-13 | 55.2 | 28.7 | 26.5 | +36.11 | 124.5 | 0.78 | 51.7 | keep collecting (29/30) |
| money_moving+sharp_gap | moneyline | 52-48 | 52.0 | 46.3 | 5.7 | +22.19 | 22.2 | 0.34 | 49.0 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-42 | 46.2 | 53.5 | -7.4 | -17.48 | -22.4 | 0.34 | 44.9 | DROP: below break-even |
| money_level+sharp_gap | moneyline | 101-45 | 69.2 | 62.6 | 6.6 | -2.5 | -1.7 | -0.18 | 40.4 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.5 | -13.5 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 32.8 | 17.2 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.1 | 32.9 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.7 | -18.0 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.1 | -27.1 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 34.7 | -18.0 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.2 | -26.2 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.1 | -27.1 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.6 | -14.6 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-5 | 37.5 | 44.3 | -6.8 | -1.35 | -16.9 | -0.32 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-8 | 50.0 | 29.9 | 20.1 | +5.53 | 34.5 | 1.05 | 62.5 | keep collecting (16/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.7 | -18.0 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.1 | 6.3 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.2 | -11.6 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.1 | 22.9 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.1 | 1.5 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.1 | 15.8 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.1 | 30.1 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.1 | 3.7 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.1 | 6.3 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-2 | 0.0 | 27.1 | -27.1 | -2.0 | -100.0 | -1.95 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.9 | -72.9 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.7 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.7 | -29.7 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.3 | -3.2 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.4 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.2 | -3.8 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.2 | -12.9 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 6-14 | 30.0 | 49.3 | -19.3 | -8.66 | -43.3 | 0.55 | 40.0 | keep collecting (20/30) |
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 49.1 | -4.6 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.7 | -9.7 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.7 | -29.7 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.2 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.1 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.6 | -17.2 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.26 | -6.5 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 1-3 | 25.0 | 48.3 | -23.3 | -2.09 | -52.3 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.8 | -21.2 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 50.9 | -0.9 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | total | 11-13 | 45.8 | 50.1 | -4.2 | -3.19 | -13.3 | 0.08 | 20.8 | keep collecting (24/30) |
| consensus_gap+money_moving | total | 8-9 | 47.1 | 50.0 | -3.0 | -1.76 | -10.3 | 1.0 | 52.9 | keep collecting (17/30) |
| consensus_gap+sharp_gap | total | 10-13 | 43.5 | 50.0 | -6.5 | -3.95 | -17.2 | 0.35 | 34.8 | keep collecting (23/30) |
| money_level+money_moving | total | 42-38 | 52.5 | 50.0 | 2.5 | +0.16 | 0.2 | 0.1 | 45.0 | no edge shown yet |
| money_level+sharp_gap | total | 63-50 | 55.8 | 50.0 | 5.7 | +7.14 | 6.3 | 0.06 | 39.8 | no edge shown yet |
| money_moving+sharp_gap | total | 50-36 | 58.1 | 50.0 | 8.1 | +9.5 | 11.0 | 0.47 | 45.3 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.0 | -21.4 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.0 | 9.7 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 33-25 | 56.9 | 50.0 | 6.9 | +5.23 | 9.0 | 0.84 | 58.6 | no edge shown yet |
| follow_move+sharp_gap | total | 55-31 | 64.0 | 50.0 | 14.0 | +19.33 | 22.5 | 0.69 | 52.3 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 49.9 | 3.9 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 49.9 | 10.1 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-24 | 58.6 | 49.9 | 8.7 | +7.25 | 12.5 | 0.53 | 48.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 49.9 | 11.2 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-9 | 69.0 | 49.9 | 19.0 | +9.35 | 32.2 | 0.59 | 44.8 | keep collecting (29/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-12 | 53.8 | 50.0 | 3.8 | +0.54 | 2.1 | 0.5 | 46.2 | keep collecting (26/30) |
| consensus_gap+follow_move | total | 42-24 | 63.6 | 50.0 | 13.6 | +13.96 | 21.1 | 1.15 | 62.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.6 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 24-9 | 72.7 | 49.9 | 22.8 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-5 | 64.3 | 50.0 | 14.2 | +3.06 | 21.9 | 0.79 | 42.9 | keep collecting (14/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 49.9 | 0.1 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-4 | 50.0 | 50.0 | -0.0 | -0.4 | -5.0 | 1.12 | 50.0 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | total | 24-9 | 72.7 | 49.9 | 22.8 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 9-5 | 64.3 | 49.9 | 14.3 | +3.27 | 23.3 | 0.93 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 49.9 | 50.1 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 49.9 | 29.0 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.1 | -21.5 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 50.1 | -50.1 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-2 | 77.8 | 50.0 | 27.8 | +4.37 | 48.5 | 1.11 | 55.6 | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 49.9 | -24.9 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 755-1066 | 41.5 | 41.0 | 0.4 | -112.74 | -6.2 |  |  | no edge shown yet |
| pin_move | both | 1652-1619 | 50.5 | 49.5 | 1.0 | -33.41 | -1.0 |  |  | no edge shown yet |
| money_delta | both | 970-1224 | 44.2 | 43.6 | 0.6 | -104.1 | -4.7 |  |  | DROP: below break-even |
| pin_rlm | both | 429-536 | 44.5 | 40.9 | 3.5 | +29.31 | 3.0 |  |  | no edge shown yet |
| follow_move | both | 2660-2493 | 51.6 | 50.4 | 1.2 | -213.9 | -4.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 607-760 | 44.4 | 42.4 | 2.0 | -26.88 | -2.0 |  |  | no edge shown yet |
| money_level | both | 3438-2600 | 56.9 | 55.8 | 1.1 | -263.43 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | both | 2745-3048 | 47.4 | 48.0 | -0.6 | -409.35 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 2751-3046 | 47.5 | 48.2 | -0.7 | -418.55 | -7.2 |  |  | DROP: below break-even |
| pin_value | both | 1145-1085 | 51.3 | 48.7 | 2.6 | +21.82 | 1.0 |  |  | no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 51.0 | -11.0 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| consensus_gap | both | 988-1005 | 49.6 | 51.2 | -1.6 | -168.58 | -8.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 349-290 | 54.6 | 53.5 | 1.1 | -24.53 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 426-508 | 45.6 | 48.8 | -3.2 | -69.98 | -7.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 254-216 | 54.0 | 52.6 | 1.4 | +13.35 | 2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 49-79 | 38.3 | 38.2 | 0.1 | -3.03 | -2.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 336-327 | 50.7 | 47.2 | 3.5 | +25.41 | 3.8 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 59-80 | 42.4 | 39.1 | 3.3 | -4.57 | -3.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 422-513 | 45.1 | 48.3 | -3.1 | -71.5 | -7.6 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1374-1455 | 48.6 | 48.5 | 0.0 | -151.07 | -5.3 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1205-1161 | 50.9 | 49.6 | 1.4 | -12.34 | -0.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 347-385 | 47.4 | 42.0 | 5.4 | +47.19 | 6.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | both | 415-342 | 54.8 | 49.4 | 5.4 | +39.0 | 5.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 607-760 | 44.4 | 42.4 | 2.0 | -26.88 | -2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1382-1464 | 48.6 | 48.4 | 0.2 | -149.49 | -5.3 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 909-970 | 48.4 | 48.0 | 0.3 | -28.63 | -1.5 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 419-520 | 44.6 | 40.9 | 3.7 | +35.23 | 3.8 |  |  | no edge shown yet |
| money_moving+pin_value | both | 526-539 | 49.4 | 48.1 | 1.3 | -12.16 | -1.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 592-737 | 44.5 | 42.5 | 2.0 | -19.41 | -1.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2655-2956 | 47.3 | 48.0 | -0.7 | -387.84 | -6.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 406-429 | 48.6 | 42.9 | 5.7 | +82.51 | 9.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 533-483 | 52.5 | 49.5 | 3.0 | +4.21 | 0.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 358-362 | 49.7 | 43.7 | 6.1 | +69.53 | 9.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+sharp_gap | both | 910-978 | 48.2 | 47.9 | 0.3 | -32.59 | -1.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 115-110 | 51.1 | 45.8 | 5.3 | +13.16 | 5.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 347-385 | 47.4 | 42.0 | 5.4 | +47.19 | 6.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+sharp_gap | both | 429-536 | 44.5 | 40.9 | 3.5 | +29.31 | 3.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 106-84 | 55.8 | 48.0 | 7.8 | +13.18 | 6.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 530-548 | 49.2 | 48.1 | 1.1 | -17.65 | -1.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 607-760 | 44.4 | 42.4 | 2.0 | -26.88 | -2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 471-572 | 45.2 | 44.1 | 1.0 | -51.05 | -4.9 |  |  | no edge shown yet |
| money_level+money_moving | both | 1815-1589 | 53.3 | 53.2 | 0.2 | -191.36 | -5.6 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1802-1579 | 53.3 | 53.0 | 0.3 | -184.46 | -5.5 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1544-1106 | 58.3 | 56.5 | 1.7 | -96.17 | -3.6 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 210-202 | 51.0 | 47.3 | 3.6 | -2.96 | -0.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 663-434 | 60.4 | 60.4 | -0.0 | -40.71 | -3.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 885-778 | 53.2 | 53.5 | -0.3 | -64.88 | -3.9 |  |  | DROP: below break-even |
| money_level+pin_value | both | 583-530 | 52.4 | 50.1 | 2.2 | -21.48 | -1.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 56-114 | 32.9 | 37.3 | -4.3 | -39.85 | -23.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 755-1066 | 41.5 | 41.0 | 0.4 | -112.74 | -6.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 416-597 | 41.1 | 40.7 | 0.3 | -45.19 | -4.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 711-988 | 41.8 | 42.3 | -0.5 | -109.45 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 111-174 | 38.9 | 38.3 | 0.6 | -4.94 | -1.7 |  |  | no edge shown yet |
| money_delta+money_level | both | 270-293 | 48.0 | 47.1 | 0.9 | -24.67 | -4.4 |  |  | no edge shown yet |
| money_delta+pin_value | both | 205-190 | 51.9 | 46.9 | 5.0 | +20.28 | 5.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 705-977 | 41.9 | 42.3 | -0.4 | -104.18 | -6.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 339-503 | 40.3 | 39.5 | 0.8 | -23.56 | -2.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 408-585 | 41.1 | 40.7 | 0.3 | -39.74 | -4.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 239-343 | 41.1 | 40.7 | 0.4 | -39.64 | -6.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 377-442 | 46.0 | 42.4 | 3.6 | +32.21 | 3.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 198-263 | 43.0 | 39.0 | 3.9 | +26.49 | 5.7 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-2 | 33.3 | 50.6 | -17.2 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-2 | 33.3 | 50.6 | -17.2 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| book_lag+sharp_gap | both | 1-2 | 33.3 | 50.6 | -17.2 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_delta+pin_move | both | 340-381 | 47.2 | 45.1 | 2.1 | +1.52 | 0.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 135-110 | 55.1 | 46.6 | 8.5 | +19.17 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 228-304 | 42.9 | 40.7 | 2.2 | -9.59 | -1.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 317-403 | 44.0 | 42.4 | 1.6 | -25.52 | -3.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 104-110 | 48.6 | 47.8 | 0.8 | -3.66 | -1.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 220-527 | 29.5 | 27.8 | 1.6 | -68.27 | -9.1 |  |  | no edge shown yet |
| rlm_quiet | spread | 181-177 | 50.6 | 50.8 | -0.2 | -8.82 | -2.5 |  |  | no edge shown yet |
| rlm_quiet | total | 354-362 | 49.4 | 49.9 | -0.5 | -35.65 | -5.0 |  |  | no edge shown yet |
| pin_move | moneyline | 380-391 | 49.3 | 47.7 | 1.6 | +36.05 | 4.7 |  |  | no edge shown yet |
| pin_move | spread | 618-620 | 49.9 | 50.2 | -0.3 | -56.67 | -4.6 |  |  | DROP: below break-even |
| pin_move | total | 654-608 | 51.8 | 50.0 | 1.8 | -12.79 | -1.0 |  |  | no edge shown yet |
| money_delta | moneyline | 193-484 | 28.5 | 28.8 | -0.3 | -73.18 | -10.8 |  |  | DROP: below break-even |
| money_delta | spread | 346-348 | 49.9 | 50.6 | -0.7 | -33.65 | -4.8 |  |  | no edge shown yet |
| money_delta | total | 431-392 | 52.4 | 50.0 | 2.4 | +2.74 | 0.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 120-292 | 29.1 | 28.6 | 0.5 | -9.56 | -2.3 |  |  | no edge shown yet |
| pin_rlm | spread | 87-67 | 56.5 | 50.5 | 6.0 | +11.98 | 7.8 |  |  | no edge shown yet |
| pin_rlm | total | 222-177 | 55.6 | 49.9 | 5.7 | +26.88 | 6.7 |  |  | no edge shown yet |
| follow_move | moneyline | 938-822 | 53.3 | 51.2 | 2.1 | -115.67 | -6.6 |  |  | DROP: below break-even |
| follow_move | spread | 774-767 | 50.2 | 50.0 | 0.2 | -58.31 | -3.8 |  |  | DROP: below break-even |
| follow_move | total | 948-904 | 51.2 | 50.0 | 1.2 | -39.92 | -2.2 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 145-349 | 29.4 | 28.9 | 0.4 | -38.84 | -7.9 |  |  | no edge shown yet |
| rlm_ratio | spread | 119-116 | 50.6 | 50.4 | 0.3 | -7.76 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | total | 343-295 | 53.8 | 50.0 | 3.8 | +19.73 | 3.1 |  |  | no edge shown yet |
| money_level | moneyline | 1357-555 | 71.0 | 68.8 | 2.1 | -93.87 | -4.9 |  |  | DROP: below break-even |
| money_level | spread | 1004-976 | 50.7 | 49.5 | 1.2 | -71.45 | -3.6 |  |  | DROP: below break-even |
| money_level | total | 1077-1069 | 50.2 | 50.0 | 0.1 | -98.11 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 749-1024 | 42.2 | 43.7 | -1.4 | -196.02 | -11.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 980-973 | 50.2 | 49.8 | 0.4 | -88.34 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | total | 1016-1051 | 49.2 | 50.0 | -0.8 | -124.99 | -6.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 762-1004 | 43.1 | 44.3 | -1.2 | -180.53 | -10.2 |  |  | DROP: below break-even |
| money_moving | spread | 981-972 | 50.2 | 49.8 | 0.4 | -86.52 | -4.4 |  |  | DROP: below break-even |
| money_moving | total | 1008-1070 | 48.5 | 50.0 | -1.5 | -151.49 | -7.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 47-129 | 26.7 | 34.1 | -7.4 | +6.67 | 3.8 |  |  | no edge shown yet |
| pin_value | spread | 511-453 | 53.0 | 49.9 | 3.1 | -8.58 | -0.9 |  |  | no edge shown yet |
| pin_value | total | 587-503 | 53.9 | 50.0 | 3.8 | +23.72 | 2.2 |  |  | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 500-573 | 46.6 | 52.4 | -5.8 | -164.12 | -15.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 205-184 | 52.7 | 49.6 | 3.1 | -8.33 | -2.1 |  |  | no edge shown yet |
| consensus_gap | total | 283-248 | 53.3 | 50.0 | 3.3 | +3.87 | 0.7 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 523-290 | 64.3 | 64.0 | 0.4 | -58.27 | -7.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 508-288 | 63.8 | 63.6 | 0.2 | -61.39 | -7.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 707-970 | 42.2 | 43.6 | -1.4 | -168.68 | -10.1 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 172-161 | 51.7 | 57.0 | -5.3 | -50.82 | -15.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 15-86 | 14.9 | 28.4 | -13.6 | -48.39 | -47.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 220-527 | 29.5 | 27.8 | 1.6 | -68.27 | -9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 398-182 | 68.6 | 70.0 | -1.4 | -19.89 | -3.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 192-294 | 39.5 | 48.0 | -8.5 | -61.25 | -12.6 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 656-249 | 72.5 | 69.4 | 3.1 | -43.66 | -4.8 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 371-451 | 45.1 | 45.1 | 0.0 | -60.4 | -7.3 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 170-445 | 27.6 | 28.6 | -0.9 | -59.27 | -9.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 169-441 | 27.7 | 28.5 | -0.8 | -56.42 | -9.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 186-300 | 38.3 | 46.9 | -8.6 | -65.54 | -13.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 367-453 | 44.8 | 44.6 | 0.2 | -63.06 | -7.7 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 116-300 | 27.9 | 27.7 | 0.2 | -23.25 | -5.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 119-303 | 28.2 | 27.6 | 0.6 | -24.31 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 104-81 | 56.2 | 56.8 | -0.6 | +16.84 | 9.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 19-55 | 25.7 | 29.5 | -3.9 | -5.57 | -7.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 13-59 | 18.1 | 29.0 | -10.9 | -24.24 | -33.7 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 307-296 | 50.9 | 48.1 | 2.9 | +32.74 | 5.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 96-185 | 34.2 | 29.0 | 5.1 | +16.91 | 6.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 145-349 | 29.4 | 28.9 | 0.4 | -38.84 | -7.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 166-237 | 41.2 | 40.8 | 0.4 | +29.54 | 7.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 118-281 | 29.6 | 28.6 | 1.0 | -1.26 | -0.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 142-335 | 29.8 | 29.0 | 0.8 | -29.26 | -6.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 97-185 | 34.4 | 28.9 | 5.5 | +43.65 | 15.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 112-176 | 38.9 | 27.9 | 11.0 | +53.41 | 18.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 82-141 | 36.8 | 29.3 | 7.4 | +37.78 | 16.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 163-245 | 40.0 | 40.3 | -0.4 | +21.8 | 5.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 73-155 | 32.0 | 27.7 | 4.3 | +19.47 | 8.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 96-185 | 34.2 | 29.0 | 5.1 | +16.91 | 6.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 120-292 | 29.1 | 28.6 | 0.5 | -9.56 | -2.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 109-286 | 27.6 | 27.5 | 0.1 | -18.31 | -4.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 145-349 | 29.4 | 28.9 | 0.4 | -38.84 | -7.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 32-126 | 20.3 | 28.8 | -8.6 | -26.6 | -16.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | moneyline | 29-77 | 27.4 | 33.1 | -5.8 | +7.37 | 7.0 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 59-125 | 32.1 | 30.1 | 2.0 | +1.0 | 0.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 65-175 | 27.1 | 29.2 | -2.1 | -29.64 | -12.3 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 10-46 | 17.9 | 27.1 | -9.2 | -9.6 | -17.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 25-79 | 24.0 | 31.5 | -7.4 | +5.63 | 5.4 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 16-31 | 34.0 | 38.8 | -4.7 | -3.34 | -7.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 9-33 | 21.4 | 27.1 | -5.6 | -5.09 | -12.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 25-83 | 23.1 | 32.2 | -9.0 | +1.63 | 1.5 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 100-221 | 31.2 | 30.5 | 0.7 | -39.54 | -12.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 38-63 | 37.6 | 33.4 | 4.2 | -4.92 | -4.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 79-193 | 29.0 | 29.8 | -0.7 | -32.93 | -12.1 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 212-130 | 62.0 | 67.4 | -5.4 | -24.76 | -7.2 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-32 | 41.8 | 34.6 | 7.2 | -4.99 | -9.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 30-48 | 38.5 | 35.9 | 2.6 | -12.56 | -16.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 78-177 | 30.6 | 28.3 | 2.3 | -22.0 | -8.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.4 | -18.6 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 9-24 | 27.3 | 38.2 | -10.9 | -4.34 | -13.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | moneyline | 6-16 | 27.3 | 27.1 | 0.2 | +1.64 | 7.5 |  |  | keep collecting (22/30) |
| pin_value+rlm_ratio | moneyline | 4-13 | 23.5 | 27.1 | -3.5 | -7.28 | -42.8 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | spread | 64-48 | 57.1 | 49.4 | 7.8 | +6.94 | 6.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 100-97 | 50.8 | 49.4 | 1.4 | -11.23 | -5.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 65-65 | 50.0 | 49.8 | 0.2 | -9.01 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 145-114 | 56.0 | 49.6 | 6.4 | +10.19 | 3.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.3 | 9.7 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 100-98 | 50.5 | 49.4 | 1.1 | -12.29 | -6.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 415-403 | 50.7 | 49.9 | 0.9 | -25.63 | -3.1 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 407-398 | 50.6 | 50.2 | 0.4 | -25.49 | -3.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 66-52 | 55.9 | 50.5 | 5.4 | +8.06 | 6.8 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 159-121 | 56.8 | 49.8 | 7.0 | +18.29 | 6.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 119-116 | 50.6 | 50.4 | 0.3 | -7.76 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 413-405 | 50.5 | 49.9 | 0.6 | -29.27 | -3.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 340-334 | 50.4 | 50.0 | 0.5 | -26.2 | -3.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 85-67 | 55.9 | 50.5 | 5.4 | +10.15 | 6.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 244-228 | 51.7 | 49.7 | 2.0 | -16.88 | -3.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 117-115 | 50.4 | 50.4 | 0.1 | -8.7 | -3.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 968-960 | 50.2 | 49.8 | 0.4 | -86.31 | -4.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 87-67 | 56.5 | 50.5 | 6.0 | +11.98 | 7.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 230-214 | 51.8 | 50.0 | 1.8 | -12.32 | -2.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 78-66 | 54.2 | 50.4 | 3.7 | +4.85 | 3.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 341-334 | 50.5 | 50.0 | 0.5 | -25.29 | -3.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 29-23 | 55.8 | 50.5 | 5.2 | +2.46 | 4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 66-52 | 55.9 | 50.5 | 5.4 | +8.06 | 6.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 87-67 | 56.5 | 50.5 | 6.0 | +11.98 | 7.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 24-18 | 57.1 | 50.3 | 6.8 | +2.91 | 6.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 245-229 | 51.7 | 49.7 | 2.0 | -17.11 | -3.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 119-116 | 50.6 | 50.4 | 0.3 | -7.76 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 392-383 | 50.6 | 49.6 | 1.0 | -26.76 | -3.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 66-68 | 49.3 | 50.1 | -0.8 | -8.13 | -6.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 754-735 | 50.6 | 49.6 | 1.1 | -55.29 | -3.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 109-98 | 52.7 | 49.2 | 3.5 | -4.51 | -2.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 750-729 | 50.7 | 49.6 | 1.1 | -52.9 | -3.6 |  |  | no edge shown yet |
| money_level+pin_move | spread | 317-317 | 50.0 | 49.8 | 0.2 | -30.45 | -4.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 253-231 | 52.3 | 49.5 | 2.8 | -12.47 | -2.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 27-25 | 51.9 | 50.4 | 1.5 | -1.79 | -3.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 130-135 | 49.1 | 50.6 | -1.5 | -16.19 | -6.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 111-115 | 49.1 | 50.2 | -1.1 | -14.88 | -6.6 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 212-225 | 48.5 | 50.4 | -1.9 | -33.52 | -7.7 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 88-69 | 56.1 | 50.5 | 5.5 | +8.09 | 5.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 207-221 | 48.4 | 50.4 | -2.0 | -34.1 | -8.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 181-177 | 50.6 | 50.8 | -0.2 | -8.82 | -2.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 38-25 | 60.3 | 50.8 | 9.5 | +9.75 | 15.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 65-56 | 53.7 | 50.8 | 2.9 | +3.53 | 2.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 47-31 | 60.3 | 50.2 | 10.1 | +11.55 | 14.8 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 105-111 | 48.6 | 50.7 | -2.1 | -15.52 | -7.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 49-62 | 44.1 | 50.4 | -6.3 | -17.85 | -16.1 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 41-38 | 51.9 | 50.7 | 1.2 | -0.94 | -1.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 55-55 | 50.0 | 50.9 | -0.9 | -4.23 | -3.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 68-55 | 55.3 | 50.8 | 4.4 | +7.26 | 5.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 94-95 | 49.7 | 50.9 | -1.2 | -7.78 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 23-14 | 62.2 | 51.1 | 11.1 | +7.08 | 19.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 10-10 | 50.0 | 50.9 | -0.9 | -1.41 | -7.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.7 | -4.7 | -6.74 | -13.5 |  |  | no edge shown yet |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_delta | total | 241-216 | 52.7 | 50.0 | 2.8 | +4.69 | 1.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 542-570 | 48.7 | 50.0 | -1.3 | -80.19 | -7.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 540-556 | 49.3 | 50.0 | -0.8 | -67.78 | -6.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 980-1026 | 48.9 | 50.0 | -1.1 | -132.85 | -6.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 156-154 | 50.3 | 50.1 | 0.3 | -16.31 | -5.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 85-70 | 54.8 | 50.0 | 4.8 | +5.52 | 3.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 162-136 | 54.4 | 50.0 | 4.3 | +7.85 | 2.6 |  |  | no edge shown yet |
| follow_move+money_moving | total | 588-601 | 49.5 | 50.0 | -0.5 | -65.04 | -5.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 602-606 | 49.8 | 50.0 | -0.2 | -57.16 | -4.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 356-331 | 51.8 | 50.0 | 1.8 | -9.67 | -1.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 317-283 | 52.8 | 50.0 | 2.8 | -0.63 | -0.1 |  |  | no edge shown yet |
| pin_move+pin_value | total | 287-238 | 54.7 | 50.0 | 4.7 | +19.88 | 3.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 354-362 | 49.4 | 49.9 | -0.5 | -35.65 | -5.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 403-399 | 50.2 | 50.0 | 0.3 | -31.97 | -4.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 232-238 | 49.4 | 49.9 | -0.6 | -24.4 | -5.2 |  |  | no edge shown yet |
| money_delta+money_moving | total | 329-318 | 50.9 | 50.0 | 0.9 | -16.65 | -2.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 496-474 | 51.1 | 50.0 | 1.1 | -25.75 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_value | total | 247-197 | 55.6 | 50.0 | 5.6 | +25.05 | 5.6 |  |  | no edge shown yet |
| money_moving+pin_value | total | 257-232 | 52.6 | 50.0 | 2.6 | -0.9 | -0.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 260-236 | 52.4 | 50.0 | 2.4 | -2.17 | -0.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 134-117 | 53.4 | 50.0 | 3.4 | +2.5 | 1.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 136-115 | 54.2 | 50.0 | 4.2 | +6.33 | 2.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 113-81 | 58.2 | 50.0 | 8.2 | +19.36 | 10.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 52-23 | 69.3 | 50.0 | 19.3 | +23.45 | 31.3 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 50.0 | 13.3 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 106-111 | 48.8 | 49.9 | -1.1 | -13.41 | -6.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 329-315 | 51.1 | 50.0 | 1.1 | -13.65 | -2.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 224-230 | 49.3 | 49.9 | -0.6 | -23.76 | -5.2 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 121-115 | 51.3 | 50.0 | 1.3 | -4.88 | -2.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 176-145 | 54.8 | 50.0 | 4.9 | +16.05 | 5.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 406-399 | 50.4 | 50.0 | 0.4 | -29.11 | -3.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 491-467 | 51.3 | 50.0 | 1.3 | -19.6 | -2.0 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 75-67 | 52.8 | 49.9 | 2.9 | +1.43 | 1.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-15 | 58.3 | 50.0 | 8.4 | +3.81 | 10.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 37-15 | 71.2 | 50.0 | 21.2 | +18.03 | 34.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 185-148 | 55.6 | 49.9 | 5.6 | +22.23 | 6.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 343-295 | 53.8 | 50.0 | 3.8 | +19.73 | 3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 65-47 | 58.0 | 50.0 | 8.1 | +12.6 | 11.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 114-86 | 57.0 | 50.0 | 7.0 | +17.74 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 216-172 | 55.7 | 49.9 | 5.7 | +26.33 | 6.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 333-287 | 53.7 | 50.0 | 3.8 | +18.55 | 3.0 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 222-177 | 55.6 | 49.9 | 5.7 | +26.88 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 198-155 | 56.1 | 49.9 | 6.1 | +26.9 | 7.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | total | 77-54 | 58.8 | 50.0 | 8.8 | +15.79 | 12.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 185-148 | 55.6 | 49.9 | 5.6 | +22.23 | 6.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 222-177 | 55.6 | 49.9 | 5.7 | +26.88 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 78-53 | 59.5 | 50.0 | 9.6 | +17.55 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 343-295 | 53.8 | 50.0 | 3.8 | +19.73 | 3.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 122-91 | 57.3 | 49.9 | 7.3 | +20.99 | 9.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | total | 189-148 | 56.1 | 49.9 | 6.1 | +25.26 | 7.5 |  |  | no edge shown yet |
| money_delta+pin_value | total | 107-75 | 58.8 | 50.0 | 8.8 | +21.79 | 12.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 171-171 | 50.0 | 49.9 | 0.1 | -13.42 | -3.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 102-94 | 52.0 | 49.9 | 2.1 | -0.05 | -0.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 192-192 | 50.0 | 49.9 | 0.1 | -15.0 | -3.9 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 461-673 | 40.7 | -0.1 | -7.2 |  |
| rlm_quiet | close | 3k+ bets | 182-262 | 41.0 | -0.3 | -10.2 |  |
| rlm_quiet | close | <1k bets | 112-131 | 46.1 | 4.4 | 5.8 |  |
| rlm_quiet | close | pin $1-2k | 247-319 | 43.6 | 0.2 | -3.2 |  |
| rlm_quiet | close | pin $2k+ | 203-291 | 41.1 | 5.0 | -2.2 |  |
| rlm_quiet | close | pin limit <$1k | 126-116 | 52.1 | 2.4 | 3.1 |  |
| pin_move | close | 1-3k bets | 1045-983 | 51.5 | 2.3 | 1.1 |  |
| pin_move | close | 3k+ bets | 402-451 | 47.1 | -2.8 | -8.8 |  |
| pin_move | close | <1k bets | 205-182 | 53.0 | 3.0 | 5.7 |  |
| pin_move | close | pin $1-2k | 770-734 | 51.2 | 1.3 | 0.9 |  |
| pin_move | close | pin $2k+ | 612-637 | 49.0 | 0.1 | -4.5 |  |
| pin_move | close | pin limit <$1k | 270-248 | 52.1 | 2.2 | 1.8 |  |
| money_delta | close | 1-3k bets | 608-760 | 44.4 | 0.5 | -6.2 |  |
| money_delta | close | 3k+ bets | 250-315 | 44.2 | 1.1 | -3.2 |  |
| money_delta | close | <1k bets | 112-149 | 42.9 | -0.1 | -0.5 |  |
| money_delta | close | pin $1-2k | 349-374 | 48.3 | 2.8 | 1.8 |  |
| money_delta | close | pin $2k+ | 256-370 | 40.9 | 0.8 | -8.6 |  |
| money_delta | close | pin limit <$1k | 145-129 | 52.9 | 3.1 | 3.1 |  |
| pin_rlm | close | 1-3k bets | 269-330 | 44.9 | 4.1 | 4.9 |  |
| pin_rlm | close | 3k+ bets | 101-150 | 40.2 | -0.7 | -10.9 |  |
| pin_rlm | close | <1k bets | 59-56 | 51.3 | 9.8 | 23.4 |  |
| pin_rlm | close | pin $1-2k | 195-222 | 46.8 | 3.4 | 7.8 |  |
| pin_rlm | close | pin $2k+ | 133-240 | 35.7 | 1.4 | -10.2 |  |
| pin_rlm | close | pin limit <$1k | 101-74 | 57.7 | 8.3 | 19.9 |  |
| follow_move | close | 1-3k bets | 1676-1553 | 51.9 | 1.8 | -3.4 |  |
| follow_move | close | 3k+ bets | 598-618 | 49.2 | -1.6 | -8.1 |  |
| follow_move | close | <1k bets | 386-319 | 54.8 | 3.3 | -0.2 |  |
| follow_move | close | pin $1-2k | 852-851 | 50.0 | -0.0 | -4.4 |  |
| follow_move | close | pin $2k+ | 745-663 | 52.9 | 2.5 | -1.5 |  |
| follow_move | close | pin limit <$1k | 321-298 | 51.9 | 1.8 | -0.0 |  |
| rlm_ratio | close | 1-3k bets | 386-493 | 43.9 | 1.4 | -2.6 |  |
| rlm_ratio | close | 3k+ bets | 135-185 | 42.2 | -0.0 | -9.0 |  |
| rlm_ratio | close | <1k bets | 86-82 | 51.2 | 8.7 | 14.7 |  |
| rlm_ratio | close | pin $1-2k | 231-244 | 48.6 | 4.2 | 6.4 |  |
| rlm_ratio | close | pin $2k+ | 130-202 | 39.2 | 3.1 | -8.1 |  |
| rlm_ratio | close | pin limit <$1k | 119-97 | 55.1 | 5.5 | 9.3 |  |
| money_level | close | 1-3k bets | 2185-1590 | 57.9 | 2.0 | -3.1 |  |
| money_level | close | 3k+ bets | 786-656 | 54.5 | -0.9 | -5.6 |  |
| money_level | close | <1k bets | 467-349 | 57.2 | 0.9 | -7.4 |  |
| money_level | close | pin $1-2k | 1015-923 | 52.4 | -1.5 | -7.4 |  |
| money_level | close | pin $2k+ | 965-716 | 57.4 | -0.8 | -5.1 |  |
| money_level | close | pin limit <$1k | 364-353 | 50.8 | 0.5 | -3.8 |  |
| sharp_gap | close | 1-3k bets | 1724-1897 | 47.6 | -0.4 | -7.3 |  |
| sharp_gap | close | 3k+ bets | 636-765 | 45.4 | -2.1 | -8.2 |  |
| sharp_gap | close | <1k bets | 385-382 | 50.2 | 1.5 | -3.6 |  |
| sharp_gap | close | pin $1-2k | 878-983 | 47.2 | -1.0 | -5.2 |  |
| sharp_gap | close | pin $2k+ | 731-893 | 45.0 | -1.2 | -7.7 |  |
| sharp_gap | close | pin limit <$1k | 350-337 | 50.9 | 1.1 | -0.3 |  |
| money_moving | close | 1-3k bets | 1731-1897 | 47.7 | -0.5 | -7.3 |  |
| money_moving | close | 3k+ bets | 643-763 | 45.7 | -2.3 | -8.8 |  |
| money_moving | close | <1k bets | 377-382 | 49.7 | 1.2 | -3.3 |  |
| money_moving | close | pin $1-2k | 882-984 | 47.3 | -1.2 | -5.2 |  |
| money_moving | close | pin $2k+ | 742-883 | 45.7 | -0.6 | -6.9 |  |
| money_moving | close | pin limit <$1k | 341-351 | 49.3 | -0.5 | -3.4 |  |
| pin_value | close | 1-3k bets | 731-679 | 51.8 | 3.3 | 2.1 |  |
| pin_value | close | 3k+ bets | 252-279 | 47.5 | -1.8 | -8.3 |  |
| pin_value | close | <1k bets | 160-126 | 55.9 | 7.5 | 12.2 |  |
| pin_value | close | pin $1-2k | 542-538 | 50.2 | 1.3 | -2.0 |  |
| pin_value | close | pin $2k+ | 326-339 | 49.0 | 1.5 | -0.2 |  |
| pin_value | close | pin limit <$1k | 277-208 | 57.1 | 7.2 | 9.2 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-2 | 33.3 | -18.4 | -37.4 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.3 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 608-607 | 50.0 | -1.1 | -9.7 |  |
| consensus_gap | close | 3k+ bets | 259-233 | 52.6 | -0.1 | 1.2 |  |
| consensus_gap | close | <1k bets | 120-162 | 42.6 | -6.7 | -19.3 |  |
| consensus_gap | close | pin $1-2k | 294-268 | 52.3 | 0.5 | 2.5 |  |
| consensus_gap | close | pin $2k+ | 310-255 | 54.9 | -0.1 | -0.0 |  |
| consensus_gap | close | pin limit <$1k | 106-91 | 53.8 | 3.8 | 3.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 207-182 | 53.2 | 1.2 | -4.3 |  |
| consensus_gap+money_level | close | 1-3k bets | 420-241 | 63.5 | 2.9 | 1.3 |  |
| consensus_gap+money_moving | close | 1-3k bets | 263-307 | 46.1 | -2.5 | -9.9 |  |
| consensus_gap+pin_move | close | 1-3k bets | 157-128 | 55.1 | 3.5 | 6.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 213-207 | 50.7 | 3.9 | 2.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 263-310 | 45.9 | -2.3 | -10.1 |  |
| follow_move+money_level | close | 1-3k bets | 994-690 | 59.0 | 2.9 | -2.0 |  |
| follow_move+money_moving | close | 1-3k bets | 881-922 | 48.9 | 0.6 | -4.3 |  |
| follow_move+pin_move | close | 1-3k bets | 761-717 | 51.5 | 2.2 | 0.2 |  |
| follow_move+pin_value | close | 1-3k bets | 264-214 | 55.2 | 5.9 | 6.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 889-927 | 49.0 | 0.7 | -4.1 |  |
| money_level+money_moving | close | 1-3k bets | 1167-984 | 54.3 | 1.1 | -3.9 |  |
| money_level+pin_move | close | 1-3k bets | 575-480 | 54.5 | 1.3 | -1.2 |  |
| money_level+pin_value | close | 1-3k bets | 382-322 | 54.3 | 4.3 | 1.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 1155-979 | 54.1 | 1.1 | -3.9 |  |
| money_moving+pin_move | close | 1-3k bets | 597-596 | 50.0 | 2.1 | 1.7 |  |
| money_moving+pin_value | close | 1-3k bets | 338-336 | 50.1 | 2.3 | -0.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1674-1843 | 47.6 | -0.4 | -7.0 |  |
| pin_move+pin_value | close | 1-3k bets | 338-291 | 53.7 | 4.3 | 2.9 |  |
| pin_move+sharp_gap | close | 1-3k bets | 601-598 | 50.1 | 2.3 | 2.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 342-345 | 49.8 | 1.9 | -1.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 461-673 | 40.7 | -0.1 | -7.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 254-380 | 40.1 | -0.4 | -5.2 |  |
| consensus_gap+money_delta | close | 1-3k bets | 61-106 | 36.5 | -2.0 | -14.1 |  |
| follow_move+money_delta | close | 1-3k bets | 305-355 | 46.2 | 1.8 | -4.2 |  |
| money_delta+money_level | close | 1-3k bets | 181-184 | 49.6 | 1.7 | -1.0 |  |
| money_delta+money_moving | close | 1-3k bets | 444-622 | 41.7 | -0.9 | -9.3 |  |
| money_delta+pin_value | close | 1-3k bets | 130-120 | 52.0 | 5.2 | 5.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 442-618 | 41.7 | -0.8 | -9.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 222-228 | 49.3 | 4.1 | 3.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 34-53 | 39.1 | 1.5 | 0.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 90-66 | 57.7 | 10.0 | 11.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 256-263 | 49.3 | 6.6 | 11.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 72-70 | 50.7 | 5.5 | 7.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 269-330 | 44.9 | 4.1 | 4.9 |  |
| money_delta+pin_rlm | close | 1-3k bets | 142-188 | 43.0 | 2.4 | -3.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 263-322 | 45.0 | 4.1 | 5.4 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 41-57 | 41.8 | 2.8 | -2.4 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 386-493 | 43.9 | 1.4 | -2.6 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 201-262 | 43.4 | 0.9 | -6.7 |  |
| money_level+rlm_ratio | close | 1-3k bets | 143-135 | 51.4 | 3.6 | -0.5 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 377-480 | 44.0 | 1.5 | -2.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 223-225 | 49.8 | 6.2 | 8.9 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 67-55 | 54.9 | 7.3 | 5.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 386-493 | 43.9 | 1.4 | -2.6 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 32-76 | 29.6 | -6.5 | -26.6 |  |
| follow_move+pin_rlm | close | 1-3k bets | 211-243 | 46.5 | 4.6 | 3.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 248-375 | 39.8 | -0.6 | -5.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 227-274 | 45.3 | 3.1 | 1.6 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 116-171 | 40.4 | 1.9 | -0.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 211-243 | 46.5 | 4.6 | 3.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 205-326 | 38.6 | -0.6 | -4.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 146-216 | 40.3 | -0.4 | -10.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 59-64 | 48.0 | 0.9 | 0.4 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 102-77 | 57.0 | 1.4 | 0.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 113-127 | 47.1 | -2.7 | 4.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 77-64 | 54.6 | 0.1 | -0.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-19 | 36.7 | -5.1 | -17.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 88-81 | 52.1 | 3.7 | 5.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 7.6 | 7.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 110-128 | 46.2 | -2.5 | 4.6 |  |
| follow_move+money_moving | close | 3k+ bets | 302-372 | 44.8 | -3.9 | -13.2 |  |
| follow_move+pin_move | close | 3k+ bets | 308-319 | 49.1 | -0.9 | -4.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 89-106 | 45.6 | 3.4 | 0.1 |  |
| follow_move+pin_value | close | 3k+ bets | 92-96 | 48.9 | -0.8 | -7.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 135-185 | 42.2 | -0.0 | -9.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 300-375 | 44.4 | -3.6 | -12.7 |  |
| money_moving+pin_move | close | 3k+ bets | 209-273 | 43.4 | -5.1 | -13.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 97-142 | 40.6 | -0.3 | -9.8 |  |
| money_moving+pin_value | close | 3k+ bets | 119-153 | 43.8 | -4.8 | -12.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 129-177 | 42.2 | -0.2 | -9.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 613-735 | 45.5 | -2.2 | -8.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 96-123 | 43.8 | 0.9 | -3.6 |  |
| pin_move+pin_value | close | 3k+ bets | 118-136 | 46.5 | -3.1 | -12.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 90-103 | 46.6 | 3.0 | 0.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 206-279 | 42.5 | -5.6 | -14.7 |  |
| pin_rlm+pin_value | close | 3k+ bets | 27-33 | 45.0 | -2.5 | -14.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 89-106 | 45.6 | 3.4 | 0.1 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 101-150 | 40.2 | -0.7 | -10.9 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 25-25 | 50.0 | 1.3 | -4.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 120-154 | 43.8 | -4.9 | -12.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 135-185 | 42.2 | -0.0 | -9.0 |  |
| follow_move+money_delta | close | 3k+ bets | 109-155 | 41.3 | -2.2 | -12.0 |  |
| money_level+money_moving | close | 3k+ bets | 405-401 | 50.2 | -2.6 | -8.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 393-396 | 49.8 | -2.6 | -8.5 |  |
| follow_move+money_level | close | 3k+ bets | 332-284 | 53.9 | -2.8 | -8.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 42-43 | 49.4 | 2.9 | -1.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 163-125 | 56.6 | -3.5 | -7.4 |  |
| money_level+pin_move | close | 3k+ bets | 202-204 | 49.8 | -4.6 | -11.1 |  |
| money_level+pin_value | close | 3k+ bets | 128-143 | 47.2 | -3.3 | -11.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 22-29 | 43.1 | 3.4 | -7.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 182-262 | 41.0 | -0.3 | -10.2 |  |
| money_delta+money_moving | close | 3k+ bets | 186-250 | 42.7 | 0.4 | -3.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 78-126 | 38.2 | -1.4 | -12.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 97-157 | 38.2 | -2.7 | -15.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 93-152 | 38.0 | -3.2 | -16.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 38-39 | 49.4 | 10.1 | 30.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 58-89 | 39.5 | -0.8 | -10.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 182-243 | 42.8 | 0.7 | -2.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 105-130 | 44.7 | 2.3 | -1.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-73 | 40.7 | 0.9 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 27-36 | 42.9 | -5.8 | -18.0 |  |
| money_delta+money_level | close | 3k+ bets | 67-76 | 46.9 | 1.1 | -6.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 28-28 | 50.0 | 5.9 | 2.5 |  |
| money_delta+pin_value | close | 3k+ bets | 53-57 | 48.2 | 0.9 | -5.7 |  |
| money_delta+pin_move | close | 3k+ bets | 89-114 | 43.8 | -1.2 | -6.6 |  |
| money_delta+pin_rlm | close | 3k+ bets | 60-81 | 42.6 | 1.9 | -3.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 73-95 | 43.5 | 1.5 | -3.4 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.3 | 87.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 |  |
| money_level+money_moving | close | <1k bets | 243-200 | 54.9 | 1.1 | -7.4 |  |
| money_level+sharp_gap | close | <1k bets | 254-200 | 55.9 | 1.9 | -6.7 |  |
| money_moving+sharp_gap | close | <1k bets | 368-374 | 49.6 | 1.2 | -3.3 |  |
| consensus_gap+money_level | close | <1k bets | 80-67 | 54.4 | -5.8 | -18.3 |  |
| consensus_gap+money_moving | close | <1k bets | 50-74 | 40.3 | -7.9 | -18.8 |  |
| consensus_gap+pin_move | close | <1k bets | 20-24 | 45.5 | -7.9 | -11.5 |  |
| consensus_gap+pin_value | close | <1k bets | 34-39 | 46.6 | 0.2 | 6.6 |  |
| consensus_gap+sharp_gap | close | <1k bets | 49-75 | 39.5 | -8.2 | -19.7 |  |
| money_level+pin_move | close | <1k bets | 108-91 | 54.3 | 0.8 | -2.0 |  |
| money_level+pin_value | close | <1k bets | 73-64 | 53.3 | 3.2 | 0.0 |  |
| money_moving+pin_move | close | <1k bets | 103-98 | 51.2 | 3.5 | 10.5 |  |
| money_moving+pin_value | close | <1k bets | 69-49 | 58.5 | 10.6 | 22.3 |  |
| pin_move+pin_value | close | <1k bets | 77-55 | 58.3 | 8.9 | 13.6 |  |
| pin_move+sharp_gap | close | <1k bets | 103-98 | 51.2 | 3.3 | 8.9 |  |
| pin_value+sharp_gap | close | <1k bets | 68-48 | 58.6 | 10.6 | 22.8 |  |
| follow_move+money_delta | close | <1k bets | 57-62 | 47.9 | 3.9 | 6.7 |  |
| follow_move+money_moving | close | <1k bets | 191-158 | 54.7 | 5.3 | 5.4 |  |
| follow_move+pin_move | close | <1k bets | 136-122 | 52.7 | 2.7 | 6.7 |  |
| follow_move+sharp_gap | close | <1k bets | 193-159 | 54.8 | 5.1 | 3.7 |  |
| money_delta+money_moving | close | <1k bets | 81-116 | 41.1 | -0.3 | 1.6 |  |
| money_delta+pin_move | close | <1k bets | 29-39 | 42.6 | -1.9 | 1.6 |  |
| money_delta+sharp_gap | close | <1k bets | 81-116 | 41.1 | -0.3 | 1.6 |  |
| follow_move+rlm_quiet | close | <1k bets | 112-131 | 46.1 | 4.4 | 5.8 |  |
| follow_move+rlm_ratio | close | <1k bets | 86-82 | 51.2 | 8.7 | 14.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 35-38 | 47.9 | 6.7 | 16.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 43-46 | 48.3 | 5.7 | 12.5 |  |
| money_moving+rlm_quiet | close | <1k bets | 67-58 | 53.6 | 11.9 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 86-80 | 51.8 | 9.1 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 56-51 | 52.3 | 12.0 | 25.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 65-60 | 52.0 | 10.3 | 21.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 86-82 | 51.2 | 8.7 | 14.7 |  |
| follow_move+money_level | close | <1k bets | 218-129 | 62.8 | 4.6 | -1.5 |  |
| consensus_gap+money_delta | close | <1k bets | 12-29 | 29.3 | -6.6 | -11.3 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 3.2 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 26-35 | 42.6 | 1.8 | 8.0 |  |
| money_moving+pin_rlm | close | <1k bets | 59-56 | 51.3 | 9.8 | 23.4 |  |
| pin_rlm+sharp_gap | close | <1k bets | 59-56 | 51.3 | 9.8 | 23.4 |  |
| money_delta+pin_value | close | <1k bets | 22-13 | 62.9 | 15.8 | 39.6 |  |
| consensus_gap+follow_move | close | <1k bets | 40-31 | 56.3 | -0.2 | -11.2 |  |
| follow_move+pin_rlm | close | <1k bets | 47-36 | 56.6 | 14.2 | 36.9 |  |
| follow_move+pin_value | close | <1k bets | 59-31 | 65.6 | 16.2 | 25.2 |  |
| pin_move+pin_rlm | close | <1k bets | 54-43 | 55.7 | 12.0 | 32.1 |  |
| pin_move+rlm_quiet | close | <1k bets | 45-38 | 54.2 | 10.5 | 33.7 |  |
| pin_move+rlm_ratio | close | <1k bets | 45-34 | 57.0 | 12.9 | 36.4 |  |
| pin_rlm+pin_value | close | <1k bets | 16-7 | 69.6 | 24.7 | 50.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 32-19 | 62.7 | 22.6 | 65.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 47-36 | 56.6 | 14.2 | 36.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 18-10 | 64.3 | 15.2 | 25.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 14-4 | 77.8 | 29.2 | 52.4 |  |
| money_delta+money_level | close | <1k bets | 22-33 | 40.0 | -5.3 | -21.3 |  |
| money_level+pin_rlm | close | <1k bets | 17-16 | 51.5 | 6.1 | 0.0 |  |
| money_level+rlm_ratio | close | <1k bets | 25-24 | 51.0 | 5.1 | -0.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.1 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.3 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 113-92 | 55.1 | 1.2 | -0.8 |  |
| consensus_gap+money_moving | close | pin $1-2k | 126-135 | 48.3 | -1.5 | 1.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 113-101 | 52.8 | -0.0 | 3.7 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-26 | 45.8 | 4.4 | 19.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 152-154 | 49.7 | 2.3 | 0.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-20 | 54.5 | 9.8 | 13.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 122-133 | 47.8 | -0.9 | 2.7 |  |
| follow_move+money_moving | close | pin $1-2k | 480-517 | 48.1 | -0.5 | -3.7 |  |
| follow_move+pin_move | close | pin $1-2k | 551-548 | 50.1 | 0.3 | -1.4 |  |
| follow_move+pin_rlm | close | pin $1-2k | 163-174 | 48.4 | 3.9 | 8.9 |  |
| follow_move+pin_value | close | pin $1-2k | 201-185 | 52.1 | 2.3 | -1.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 231-244 | 48.6 | 4.2 | 6.4 |  |
| follow_move+sharp_gap | close | pin $1-2k | 483-519 | 48.2 | -0.3 | -3.6 |  |
| money_moving+pin_move | close | pin $1-2k | 425-447 | 48.7 | -0.1 | 0.1 |  |
| money_moving+pin_rlm | close | pin $1-2k | 190-212 | 47.3 | 3.6 | 9.3 |  |
| money_moving+pin_value | close | pin $1-2k | 236-257 | 47.9 | -0.6 | -6.1 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 227-233 | 49.3 | 4.5 | 8.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 852-954 | 47.2 | -1.1 | -4.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 188-190 | 49.7 | 4.8 | 13.5 |  |
| pin_move+pin_value | close | pin $1-2k | 255-247 | 50.8 | 1.0 | -3.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 173-168 | 50.7 | 5.0 | 12.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 428-453 | 48.6 | 0.0 | -0.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 47-56 | 45.6 | -1.5 | -9.4 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 163-174 | 48.4 | 3.9 | 8.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 195-222 | 46.8 | 3.4 | 7.8 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 44-46 | 48.9 | -0.1 | -7.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 238-255 | 48.3 | -0.1 | -5.3 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 231-244 | 48.6 | 4.2 | 6.4 |  |
| follow_move+money_level | close | pin $1-2k | 486-424 | 53.4 | -0.7 | -6.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 83-73 | 53.2 | 5.6 | 3.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 545-562 | 49.2 | -2.3 | -9.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-25 | 39.0 | -3.3 | -15.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 247-319 | 43.6 | 0.2 | -3.2 |  |
| money_level+money_moving | close | pin $1-2k | 550-564 | 49.4 | -2.4 | -9.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 184-144 | 56.1 | -1.6 | -5.0 |  |
| money_level+pin_value | close | pin $1-2k | 277-259 | 51.7 | 1.6 | -3.2 |  |
| money_level+pin_move | close | pin $1-2k | 414-381 | 52.1 | -0.6 | -4.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 150-176 | 46.0 | 2.6 | 7.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 161-193 | 45.5 | 0.8 | 3.5 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 89-115 | 43.6 | 1.0 | 9.3 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 121-149 | 44.8 | 2.5 | 8.2 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 148-181 | 45.0 | 1.9 | 4.7 |  |
| money_level+pin_rlm | close | pin $1-2k | 62-54 | 53.4 | 6.8 | 4.3 |  |
| follow_move+money_delta | close | pin $1-2k | 182-193 | 48.5 | 3.1 | 1.8 |  |
| money_delta+money_moving | close | pin $1-2k | 250-304 | 45.1 | 0.8 | -1.5 |  |
| money_delta+pin_move | close | pin $1-2k | 164-162 | 50.3 | 3.8 | 6.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 107-128 | 45.5 | 2.5 | 3.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 125-138 | 47.5 | 3.3 | 3.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 248-300 | 45.3 | 0.9 | -1.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.3 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 104-99 | 51.2 | 3.2 | -0.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-37 | 49.3 | 7.8 | 27.9 |  |
| money_delta+pin_value | close | pin $1-2k | 100-91 | 52.4 | 4.3 | 4.1 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 83-112 | 42.6 | 0.1 | -2.4 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-65 | 38.7 | -10.3 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 104-70 | 59.8 | 2.2 | -2.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 26-55 | 32.1 | -2.8 | -28.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 210-124 | 62.9 | -2.7 | -4.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 113-149 | 43.1 | -5.9 | -8.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 101-83 | 54.9 | 1.2 | -1.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 102-104 | 49.5 | 4.5 | 8.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 9-23 | 28.1 | -4.9 | -38.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 113-153 | 42.5 | -6.4 | -8.4 |  |
| follow_move+money_delta | close | pin $2k+ | 106-152 | 41.1 | 1.2 | -9.6 |  |
| follow_move+money_level | close | pin $2k+ | 422-268 | 61.2 | 1.2 | -1.4 |  |
| follow_move+money_moving | close | pin $2k+ | 336-379 | 47.0 | 0.7 | -6.3 |  |
| follow_move+pin_move | close | pin $2k+ | 469-436 | 51.8 | 2.8 | 0.4 |  |
| follow_move+pin_value | close | pin $2k+ | 96-80 | 54.5 | 6.6 | 9.1 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 130-202 | 39.2 | 3.1 | -8.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 330-381 | 46.4 | 0.2 | -6.9 |  |
| money_delta+money_level | close | pin $2k+ | 68-71 | 48.9 | 3.8 | -1.8 |  |
| money_delta+money_moving | close | pin $2k+ | 184-294 | 38.5 | 0.6 | -9.5 |  |
| money_delta+pin_move | close | pin $2k+ | 103-157 | 39.6 | -1.4 | -11.2 |  |
| money_delta+pin_value | close | pin $2k+ | 57-75 | 43.2 | -0.7 | -8.6 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 63-105 | 37.5 | 1.3 | -11.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 182-291 | 38.5 | 0.6 | -9.4 |  |
| money_level+money_moving | close | pin $2k+ | 503-458 | 52.3 | -1.1 | -5.1 |  |
| money_level+pin_move | close | pin $2k+ | 324-259 | 55.6 | -0.8 | -3.8 |  |
| money_level+pin_value | close | pin $2k+ | 152-148 | 50.7 | 0.4 | -6.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 46-44 | 51.1 | 5.8 | 2.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 498-464 | 51.8 | -1.6 | -5.6 |  |
| money_moving+pin_move | close | pin $2k+ | 315-366 | 46.3 | 0.1 | -5.5 |  |
| money_moving+pin_value | close | pin $2k+ | 161-186 | 46.4 | 0.1 | -1.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 130-200 | 39.4 | 3.4 | -7.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 722-874 | 45.2 | -0.9 | -7.2 |  |
| pin_move+pin_value | close | pin $2k+ | 145-141 | 50.7 | 2.1 | -3.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 106-134 | 44.2 | 6.9 | 3.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 311-370 | 45.7 | -0.5 | -6.2 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 20-20 | 50.0 | 7.2 | -1.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 161-190 | 45.9 | -0.5 | -3.0 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 130-202 | 39.2 | 3.1 | -8.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 15-47 | 24.2 | -8.8 | -35.1 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 14-30 | 31.8 | -0.6 | -32.0 |  |
| follow_move+pin_rlm | close | pin $2k+ | 106-154 | 40.8 | 5.9 | -1.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 203-291 | 41.1 | 5.0 | -2.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 133-237 | 35.9 | 1.8 | -9.5 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 97-164 | 37.2 | 3.9 | -8.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 118-165 | 41.7 | 5.5 | 0.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 144-189 | 43.2 | 6.0 | 1.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 64-119 | 35.0 | 4.1 | -6.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 106-154 | 40.8 | 5.9 | -1.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 133-240 | 35.7 | 1.4 | -10.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 74-141 | 34.4 | 3.3 | -10.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 96-165 | 36.8 | 3.3 | -9.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 67-136 | 33.0 | -0.9 | -15.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 43-31 | 58.1 | 14.4 | 15.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 27-36 | 42.9 | 2.8 | -1.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 61-100 | 37.9 | 2.3 | -10.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 21-27 | 43.8 | 1.4 | 7.0 |  |
| follow_move+money_delta | close | pin limit <$1k | 77-76 | 50.3 | 0.5 | -3.3 |  |
| money_level+money_moving | close | pin limit <$1k | 177-184 | 49.0 | -1.0 | -6.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 177-174 | 50.4 | 0.3 | -4.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 324-320 | 50.3 | 0.5 | -1.2 |  |
| consensus_gap+money_level | close | pin limit <$1k | 60-57 | 51.3 | 0.9 | -4.4 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 40-32 | 55.6 | 6.2 | 11.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 82-69 | 54.3 | 4.6 | 5.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 194-190 | 50.5 | 0.7 | -1.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 204-191 | 51.6 | 1.7 | 0.5 |  |
| money_level+pin_move | close | pin limit <$1k | 147-138 | 51.6 | 1.4 | -1.9 |  |
| money_level+pin_value | close | pin limit <$1k | 154-123 | 55.6 | 5.5 | 5.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 133-95 | 58.3 | 8.3 | 12.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 45-25 | 64.3 | 14.4 | 20.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 52-49 | 51.5 | 2.2 | 1.9 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 53-50 | 51.5 | 2.1 | 1.8 |  |
| follow_move+money_level | close | pin limit <$1k | 168-157 | 51.7 | 1.3 | -2.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 185-177 | 51.1 | 1.2 | -0.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 118-77 | 60.5 | 10.4 | 14.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 169-157 | 51.8 | 2.0 | 2.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 129-96 | 57.3 | 7.5 | 10.8 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 171-155 | 52.5 | 2.6 | 3.8 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 131-103 | 56.0 | 6.1 | 8.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 126-116 | 52.1 | 2.4 | 3.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 86-74 | 53.8 | 4.2 | 7.7 |  |
| money_delta+money_moving | close | pin limit <$1k | 119-109 | 52.2 | 2.4 | 2.0 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 21-12 | 63.6 | 15.0 | 34.3 |  |
| money_delta+money_level | close | pin limit <$1k | 38-40 | 48.7 | -1.5 | -6.7 |  |
| money_delta+pin_value | close | pin limit <$1k | 48-24 | 66.7 | 17.0 | 33.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 117-107 | 52.2 | 2.5 | 2.1 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 73-62 | 54.1 | 4.4 | 7.0 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-6 | 66.7 | 19.2 | 51.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 54-40 | 57.4 | 8.0 | 15.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 96-71 | 57.5 | 8.1 | 19.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 100-74 | 57.5 | 7.9 | 16.9 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 41-18 | 69.5 | 19.9 | 40.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 101-74 | 57.7 | 8.3 | 19.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.4 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 42-18 | 70.0 | 20.0 | 33.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 40-35 | 53.3 | 3.9 | 2.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 72-60 | 54.5 | 5.1 | 10.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 78-57 | 57.8 | 8.2 | 16.3 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 119-97 | 55.1 | 5.5 | 9.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 63-54 | 53.8 | 4.1 | 3.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 78-71 | 52.3 | 2.8 | 5.4 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 111-92 | 54.7 | 5.1 | 8.8 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 79-60 | 56.8 | 7.2 | 14.4 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 45-29 | 60.8 | 11.8 | 26.6 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 78-57 | 57.8 | 8.2 | 16.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 74-59 | 55.6 | 6.2 | 12.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 119-97 | 55.1 | 5.5 | 9.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 30-25 | 54.5 | 4.2 | 4.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.6 | 3.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 42-18 | 70.0 | 20.0 | 33.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 13-7 | 65.0 | 16.2 | 24.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 73-97 | 42.9 | 6.7 | 13.5 | 0.35 |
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
| follow_move | early | <1k bets | 1268-1123 | 53.0 | 2.6 | -1.8 | 0.08 |
| follow_move | early | first seen late | 177-146 | 54.8 | 2.8 | -5.6 | 0.26 |
| follow_move | early | pin $1-2k | 42-38 | 52.5 | 3.7 | -2.6 | -0.51 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.2 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.8 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.1 | 49.4 | 0.43 |
| rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.5 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.3 | 25.9 | 0.46 |
| money_level | early | <1k bets | 291-189 | 60.6 | 1.4 | -4.7 | -0.21 |
| money_level | early | first seen late | 115-63 | 64.6 | 7.3 | 5.6 | 0.14 |
| money_level | early | pin $1-2k | 21-11 | 65.6 | 0.6 | 0.6 | 0.04 |
| money_level | early | pin limit <$1k | 30-21 | 58.8 | 9.4 | 11.0 | 0.17 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.8 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 239-206 | 53.7 | 4.4 | 2.9 | 0.16 |
| sharp_gap | early | first seen late | 83-87 | 48.8 | 1.6 | 2.2 | 0.42 |
| sharp_gap | early | pin $1-2k | 15-16 | 48.4 | -9.1 | -27.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-24 | 48.9 | 2.5 | -3.9 | 0.41 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 169-152 | 52.6 | 2.3 | 3.3 | 0.31 |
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
| consensus_gap | early | <1k bets | 614-638 | 49.0 | -2.2 | -10.3 | 0.48 |
| consensus_gap | early | first seen late | 85-105 | 44.7 | -4.3 | -13.1 | 0.19 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-26 | 45.8 | -5.1 | -15.6 | 0.32 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.1 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 39.0 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.5 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.4 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.0 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.2 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 21.9 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.8 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 32.0 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.8 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.3 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.5 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.9 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.9 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.3 | 95.2 | -1.0 |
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
| consensus_gap+follow_move | early | <1k bets | 98-77 | 56.0 | 1.9 | 2.5 | 0.94 |
| consensus_gap+money_level | early | <1k bets | 68-48 | 58.6 | -6.2 | -12.7 | -0.09 |
| consensus_gap+money_moving | early | <1k bets | 26-28 | 48.1 | -5.2 | -5.9 | 0.99 |
| consensus_gap+sharp_gap | early | <1k bets | 47-56 | 45.6 | -7.2 | -21.1 | 0.39 |
| money_level+money_moving | early | <1k bets | 99-67 | 59.6 | 2.4 | -0.9 | 0.23 |
| money_level+sharp_gap | early | <1k bets | 164-102 | 61.7 | 4.8 | -0.9 | -0.04 |
| money_moving+sharp_gap | early | <1k bets | 102-89 | 53.4 | 5.2 | 13.8 | 0.42 |
| follow_move+money_level | early | <1k bets | 140-60 | 70.0 | 9.7 | 6.6 | 0.07 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 11.3 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 84-62 | 57.5 | 7.4 | 22.5 | 0.64 |
| follow_move+sharp_gap | early | <1k bets | 122-77 | 61.3 | 12.3 | 22.4 | 0.39 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -3.9 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.8 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 9.0 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.8 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 73-97 | 42.9 | 6.7 | 13.5 | 0.35 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.8 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-37 | 50.7 | 14.1 | 43.7 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.1 | 49.4 | 0.43 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-26 | 55.2 | 20.2 | 65.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 48-41 | 53.9 | 17.1 | 49.4 | 0.43 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.8 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-17 | 45.2 | -3.3 | -10.4 | 0.21 |
| consensus_gap+pin_value | early | <1k bets | 22-25 | 46.8 | -1.9 | -12.4 | 0.37 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.8 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.5 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.2 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.2 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.3 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.0 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.4 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-9 | 30.8 | -19.0 | -41.3 | 0.61 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.8 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-8 | 50.0 | -1.1 | -4.8 | 0.86 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.5 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.4 | 7.8 | 1.52 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.3 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.0 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.1 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.3 | -35.8 | -1.27 |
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
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.3 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 27-16 | 62.8 | 2.0 | -5.8 | 0.37 |
| consensus_gap+money_moving | early | first seen late | 14-13 | 51.9 | 8.2 | 5.0 | -0.01 |
| consensus_gap+pin_value | early | first seen late | 18-23 | 43.9 | -2.7 | -18.2 | 0.46 |
| follow_move+rlm_quiet | early | first seen late | 16-31 | 34.0 | -7.1 | -22.8 | 0.43 |
| follow_move+rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| follow_move+sharp_gap | early | first seen late | 42-34 | 55.3 | 6.1 | 0.0 | 0.54 |
| money_level+money_moving | early | first seen late | 47-21 | 69.1 | 13.9 | 18.1 | -0.13 |
| money_level+pin_value | early | first seen late | 11-9 | 55.0 | 5.3 | 3.2 | 0.45 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 5-16 | 23.8 | -13.1 | -30.7 | 1.02 |
| rlm_quiet+sharp_gap | early | first seen late | 7-17 | 29.2 | -9.4 | -23.3 | 1.06 |
| rlm_ratio+sharp_gap | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| money_level+sharp_gap | early | first seen late | 61-40 | 60.4 | 7.2 | 8.1 | 0.45 |
| money_moving+sharp_gap | early | first seen late | 40-25 | 61.5 | 14.5 | 24.0 | 0.17 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.7 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 6-4 | 60.0 | 16.9 | 57.2 | 0.54 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 6-3 | 66.7 | 24.3 | 76.0 | 0.71 |
| pin_value+sharp_gap | early | first seen late | 13-8 | 61.9 | 12.1 | 16.6 | 0.1 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 22-21 | 51.2 | -3.2 | -14.5 | 0.95 |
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
| money_delta+rlm_quiet | early | first seen late | 2-0 | 100.0 | 50.9 | 89.2 | 0.5 |
| money_moving+rlm_quiet | early | first seen late | 2-3 | 40.0 | -0.5 | -25.8 | 1.22 |
| money_moving+rlm_ratio | early | first seen late | 5-6 | 45.5 | 5.9 | -11.9 | 0.96 |
| consensus_gap+rlm_ratio | early | first seen late | 2-3 | 40.0 | -5.4 | -24.4 | 1.26 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -18.1 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -6.0 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.6 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.5 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.1 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.5 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.1 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -0.8 | -33.3 | -1.9 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.7 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.6 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.5 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 15-10 | 60.0 | -3.8 | -10.6 | -0.12 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.6 | -27.0 | -0.22 |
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
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.3 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -44.7 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 7.8 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.6 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.8 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 5-8 | 38.5 | -18.7 | -36.9 | 0.65 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.9 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -35.0 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.9 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-9 | 25.0 | -24.7 | -44.5 | -0.34 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.5 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.1 | -100.0 | -1.95 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.3 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.1 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-6 | 53.8 | 0.6 | -5.9 | 0.27 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-4 | 63.6 | 9.5 | 11.9 | 0.59 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -17.7 | -43.3 | 0.83 |
| money_level+money_moving | early | pin limit <$1k | 16-8 | 66.7 | 15.7 | 24.5 | 0.22 |
| money_level+sharp_gap | early | pin limit <$1k | 17-13 | 56.7 | 10.0 | 9.8 | 0.47 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-7 | 63.2 | 15.6 | 23.2 | 0.39 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.8 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.2 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.6 | 27.4 | 0.4 |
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
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.3 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.6 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.3 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.9 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -25.9 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.3 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.1 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.4 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 27.8 | 48.5 | 1.11 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.2 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.5 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.2 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.8 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.1 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.3 | 90.9 | 0.0 |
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
| rlm_quiet | close | 1-3k bets | 342-500 | 40.6 | 0.2 | -6.9 |  |
| rlm_quiet | close | 3k+ bets | 136-200 | 40.5 | -0.4 | -11.6 |  |
| rlm_quiet | close | <1k bets | 88-101 | 46.6 | 5.0 | 9.2 |  |
| rlm_quiet | close | pin $1-2k | 200-234 | 46.1 | 2.7 | 1.7 |  |
| rlm_quiet | close | pin $2k+ | 148-226 | 39.6 | 4.0 | -2.6 |  |
| rlm_quiet | close | pin limit <$1k | 89-79 | 53.0 | 3.5 | 6.3 |  |
| pin_move | close | 1-3k bets | 733-667 | 52.4 | 3.3 | 3.0 |  |
| pin_move | close | 3k+ bets | 280-322 | 46.5 | -3.5 | -9.9 |  |
| pin_move | close | <1k bets | 138-110 | 55.6 | 5.9 | 13.0 |  |
| pin_move | close | pin $1-2k | 535-496 | 51.9 | 2.2 | 2.5 |  |
| pin_move | close | pin $2k+ | 435-443 | 49.5 | 0.8 | -2.7 |  |
| pin_move | close | pin limit <$1k | 181-163 | 52.6 | 2.6 | 2.5 |  |
| money_delta | close | 1-3k bets | 406-500 | 44.8 | 1.2 | -5.6 |  |
| money_delta | close | 3k+ bets | 169-205 | 45.2 | 2.0 | -3.9 |  |
| money_delta | close | <1k bets | 73-87 | 45.6 | 2.2 | 13.0 |  |
| money_delta | close | pin $1-2k | 233-256 | 47.6 | 2.3 | 1.0 |  |
| money_delta | close | pin $2k+ | 173-253 | 40.6 | 0.9 | -7.2 |  |
| money_delta | close | pin limit <$1k | 95-75 | 55.9 | 6.1 | 7.2 |  |
| pin_rlm | close | 1-3k bets | 181-233 | 43.7 | 3.5 | 0.0 |  |
| pin_rlm | close | 3k+ bets | 69-102 | 40.4 | 0.0 | -10.1 |  |
| pin_rlm | close | <1k bets | 38-34 | 52.8 | 10.9 | 32.4 |  |
| pin_rlm | close | pin $1-2k | 134-154 | 46.5 | 3.5 | 7.2 |  |
| pin_rlm | close | pin $2k+ | 94-170 | 35.6 | 1.6 | -12.2 |  |
| pin_rlm | close | pin limit <$1k | 60-45 | 57.1 | 7.7 | 16.6 |  |
| follow_move | close | 1-3k bets | 1121-1068 | 51.2 | 1.9 | -3.0 |  |
| follow_move | close | 3k+ bets | 405-438 | 48.0 | -2.2 | -9.7 |  |
| follow_move | close | <1k bets | 262-208 | 55.7 | 5.3 | 5.4 |  |
| follow_move | close | pin $1-2k | 590-562 | 51.2 | 1.7 | -1.0 |  |
| follow_move | close | pin $2k+ | 521-477 | 52.2 | 2.5 | -0.6 |  |
| follow_move | close | pin limit <$1k | 213-193 | 52.5 | 2.4 | 1.6 |  |
| rlm_ratio | close | 1-3k bets | 258-337 | 43.4 | 2.0 | -2.4 |  |
| rlm_ratio | close | 3k+ bets | 86-139 | 38.2 | -3.0 | -18.1 |  |
| rlm_ratio | close | <1k bets | 60-56 | 51.7 | 9.5 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 161-169 | 48.8 | 5.3 | 8.7 |  |
| rlm_ratio | close | pin $2k+ | 90-148 | 37.8 | 2.7 | -9.2 |  |
| rlm_ratio | close | pin limit <$1k | 75-63 | 54.3 | 4.8 | 9.5 |  |
| money_level | close | 1-3k bets | 1480-1087 | 57.7 | 1.6 | -3.6 |  |
| money_level | close | 3k+ bets | 539-460 | 54.0 | -1.7 | -6.7 |  |
| money_level | close | <1k bets | 318-225 | 58.6 | 1.9 | -4.8 |  |
| money_level | close | pin $1-2k | 690-640 | 51.9 | -2.0 | -8.5 |  |
| money_level | close | pin $2k+ | 680-494 | 57.9 | -0.7 | -4.1 |  |
| money_level | close | pin limit <$1k | 237-231 | 50.6 | 0.1 | -4.2 |  |
| sharp_gap | close | 1-3k bets | 1192-1267 | 48.5 | 0.2 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 422-545 | 43.6 | -3.9 | -13.8 |  |
| sharp_gap | close | <1k bets | 268-239 | 52.9 | 3.8 | 2.7 |  |
| sharp_gap | close | pin $1-2k | 597-674 | 47.0 | -0.9 | -5.2 |  |
| sharp_gap | close | pin $2k+ | 504-630 | 44.4 | -1.7 | -9.5 |  |
| sharp_gap | close | pin limit <$1k | 231-215 | 51.8 | 1.9 | 0.4 |  |
| money_moving | close | 1-3k bets | 1196-1268 | 48.5 | 0.2 | -6.6 |  |
| money_moving | close | 3k+ bets | 430-541 | 44.3 | -3.9 | -14.0 |  |
| money_moving | close | <1k bets | 262-239 | 52.3 | 3.4 | 2.7 |  |
| money_moving | close | pin $1-2k | 605-670 | 47.5 | -0.8 | -4.6 |  |
| money_moving | close | pin $2k+ | 514-622 | 45.2 | -1.0 | -8.4 |  |
| money_moving | close | pin limit <$1k | 228-222 | 50.7 | 0.8 | -1.6 |  |
| pin_value | close | 1-3k bets | 509-444 | 53.4 | 4.4 | 3.2 |  |
| pin_value | close | 3k+ bets | 168-193 | 46.5 | -3.0 | -10.6 |  |
| pin_value | close | <1k bets | 104-81 | 56.2 | 7.1 | 12.9 |  |
| pin_value | close | pin $1-2k | 375-350 | 51.7 | 2.5 | -0.5 |  |
| pin_value | close | pin $2k+ | 225-225 | 50.0 | 1.8 | 0.4 |  |
| pin_value | close | pin limit <$1k | 183-144 | 56.0 | 5.9 | 6.1 |  |
| book_lag | close | 3k+ bets | 0-2 | 0.0 | -51.7 | -100.0 |  |
| consensus_gap | close | 1-3k bets | 396-327 | 54.8 | 1.5 | -7.6 |  |
| consensus_gap | close | 3k+ bets | 177-136 | 56.5 | 1.0 | -0.6 |  |
| consensus_gap | close | <1k bets | 80-84 | 48.8 | -4.6 | -11.2 |  |
| consensus_gap | close | pin $1-2k | 183-147 | 55.5 | 1.7 | 4.8 |  |
| consensus_gap | close | pin $2k+ | 226-146 | 60.8 | 2.7 | 4.2 |  |
| consensus_gap | close | pin limit <$1k | 55-48 | 53.4 | 3.7 | 1.2 |  |
| follow_move+pin_move | close | 1-3k bets | 535-491 | 52.1 | 3.2 | 2.4 |  |
| money_delta+money_moving | close | 1-3k bets | 302-412 | 42.3 | 0.0 | -8.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 301-410 | 42.3 | 0.1 | -8.1 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1166-1242 | 48.4 | 0.1 | -6.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 278-144 | 65.9 | 4.1 | 1.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 342-500 | 40.6 | 0.2 | -6.9 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 173-204 | 45.9 | 4.3 | 4.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 118-102 | 53.6 | 1.5 | -7.0 |  |
| follow_move+money_level | close | 1-3k bets | 620-436 | 58.7 | 2.7 | -1.5 |  |
| money_level+money_moving | close | 1-3k bets | 784-647 | 54.8 | 1.3 | -4.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 782-648 | 54.7 | 1.2 | -4.4 |  |
| consensus_gap+money_moving | close | 1-3k bets | 164-154 | 51.6 | 0.1 | -9.4 |  |
| consensus_gap+pin_move | close | 1-3k bets | 102-72 | 58.6 | 6.6 | 10.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 125-106 | 54.1 | 6.5 | 5.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 166-154 | 51.9 | 0.5 | -9.0 |  |
| follow_move+money_moving | close | 1-3k bets | 574-601 | 48.9 | 1.2 | -3.1 |  |
| follow_move+pin_value | close | 1-3k bets | 189-137 | 58.0 | 8.3 | 12.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 581-608 | 48.9 | 1.1 | -3.5 |  |
| money_level+pin_move | close | 1-3k bets | 381-303 | 55.7 | 2.2 | 0.6 |  |
| money_level+pin_value | close | 1-3k bets | 270-221 | 55.0 | 4.7 | 2.9 |  |
| money_moving+pin_move | close | 1-3k bets | 402-383 | 51.2 | 3.8 | 4.4 |  |
| money_moving+pin_value | close | 1-3k bets | 236-214 | 52.4 | 4.3 | 2.1 |  |
| pin_move+pin_value | close | 1-3k bets | 237-190 | 55.5 | 5.8 | 5.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 399-386 | 50.8 | 3.5 | 3.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 238-220 | 52.0 | 3.8 | 1.1 |  |
| follow_move+money_delta | close | 1-3k bets | 209-243 | 46.2 | 3.0 | -2.3 |  |
| money_delta+pin_move | close | 1-3k bets | 151-144 | 51.2 | 7.1 | 5.7 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 115-161 | 41.7 | 1.9 | -5.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 258-337 | 43.4 | 2.0 | -2.4 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 191-269 | 41.5 | 1.7 | -1.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 255-329 | 43.7 | 2.3 | -1.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 153-238 | 39.1 | 0.2 | -3.6 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 190-274 | 40.9 | 1.0 | -3.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 258-337 | 43.4 | 2.0 | -2.4 |  |
| money_delta+money_level | close | 1-3k bets | 106-109 | 49.3 | 1.4 | -4.1 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 20-46 | 30.3 | -6.0 | -38.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 22-27 | 44.9 | 7.4 | -8.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 135-184 | 42.3 | 1.4 | -6.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 17-24 | 41.5 | 3.7 | -12.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 51-36 | 58.6 | 11.2 | 13.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 180-228 | 44.1 | 3.8 | 1.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 181-233 | 43.7 | 3.5 | 0.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 84-78 | 51.9 | 5.2 | 0.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-38 | 47.9 | 7.9 | 0.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 148-171 | 46.4 | 5.6 | 6.2 |  |
| money_delta+pin_rlm | close | 1-3k bets | 93-131 | 41.5 | 2.0 | -9.8 |  |
| pin_move+pin_rlm | close | 1-3k bets | 176-183 | 49.0 | 7.0 | 11.2 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 155-157 | 49.7 | 7.1 | 11.1 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 91-129 | 41.4 | 3.2 | 3.9 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 148-171 | 46.4 | 5.6 | 6.2 |  |
| money_delta+pin_value | close | 1-3k bets | 85-74 | 53.5 | 7.1 | 8.5 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 45-43 | 51.1 | 3.6 | 9.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 42-33 | 56.0 | 8.6 | 6.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 43-46 | 48.3 | 3.6 | -6.7 |  |
| money_level+money_moving | close | 3k+ bets | 262-280 | 48.3 | -4.9 | -13.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 251-278 | 47.4 | -5.2 | -13.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 407-523 | 43.8 | -4.0 | -14.0 |  |
| follow_move+money_delta | close | 3k+ bets | 70-107 | 39.5 | -3.2 | -15.6 |  |
| follow_move+money_level | close | 3k+ bets | 212-193 | 52.3 | -4.6 | -11.7 |  |
| follow_move+money_moving | close | 3k+ bets | 198-264 | 42.9 | -5.6 | -18.1 |  |
| follow_move+pin_move | close | 3k+ bets | 215-226 | 48.8 | -1.3 | -5.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 59-73 | 44.7 | 3.6 | -2.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 86-139 | 38.2 | -3.0 | -18.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 194-268 | 42.0 | -5.8 | -18.4 |  |
| money_delta+money_level | close | 3k+ bets | 36-54 | 40.0 | -5.7 | -21.3 |  |
| money_delta+money_moving | close | 3k+ bets | 124-166 | 42.8 | 0.4 | -6.6 |  |
| money_delta+pin_move | close | 3k+ bets | 54-71 | 43.2 | -1.8 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 39-53 | 42.4 | 2.3 | -0.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 44-70 | 38.6 | -2.3 | -13.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 122-162 | 43.0 | 0.8 | -5.9 |  |
| money_level+pin_move | close | 3k+ bets | 135-142 | 48.7 | -6.1 | -14.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 13-19 | 40.6 | -3.0 | -21.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 19-31 | 38.0 | -8.2 | -27.2 |  |
| money_moving+pin_move | close | 3k+ bets | 137-188 | 42.2 | -6.4 | -16.3 |  |
| money_moving+pin_rlm | close | 3k+ bets | 66-95 | 41.0 | 0.7 | -8.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 82-133 | 38.1 | -3.3 | -18.5 |  |
| pin_move+pin_rlm | close | 3k+ bets | 65-81 | 44.5 | 1.9 | -2.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 57-69 | 45.2 | 2.6 | -3.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 134-194 | 40.9 | -7.3 | -17.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 59-73 | 44.7 | 3.6 | -2.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 69-102 | 40.4 | 0.0 | -10.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 86-139 | 38.2 | -3.0 | -18.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 118-79 | 59.9 | -1.8 | -4.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 79-75 | 51.3 | -1.5 | -2.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 75-76 | 49.7 | -1.7 | -3.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 136-200 | 40.5 | -0.4 | -11.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 79-98 | 44.6 | 2.9 | -1.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 47-64 | 42.3 | 2.8 | -5.0 |  |
| money_level+pin_value | close | 3k+ bets | 80-100 | 44.4 | -6.2 | -16.7 |  |
| money_moving+pin_value | close | 3k+ bets | 78-104 | 42.9 | -6.2 | -15.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 79-106 | 42.7 | -6.5 | -16.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 71-50 | 58.7 | 0.4 | -2.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 52-48 | 52.0 | 2.5 | 3.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 70-119 | 37.0 | -3.8 | -19.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 72-123 | 36.9 | -3.5 | -19.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-54 | 41.9 | 3.0 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-100 | 36.7 | -2.4 | -17.8 |  |
| pin_move+pin_value | close | 3k+ bets | 84-96 | 46.7 | -3.0 | -11.6 |  |
| follow_move+pin_value | close | 3k+ bets | 58-63 | 47.9 | -1.7 | -9.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 26-16 | 61.9 | 22.0 | 40.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 54-45 | 54.5 | -1.7 | -5.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 15-17 | 46.9 | 6.0 | -9.1 |  |
| money_delta+pin_value | close | 3k+ bets | 35-38 | 47.9 | 0.0 | -4.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 20-24 | 45.5 | -2.6 | -13.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-13 | 38.1 | -4.5 | -27.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-9 | 52.6 | 12.1 | 3.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 21-18 | 53.8 | 5.6 | 2.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 16-15 | 51.6 | 3.9 | -1.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 |  |
| consensus_gap+money_level | close | <1k bets | 61-40 | 60.4 | -1.8 | -9.9 |  |
| consensus_gap+money_moving | close | <1k bets | 33-34 | 49.3 | -4.5 | -5.1 |  |
| consensus_gap+pin_value | close | <1k bets | 20-25 | 44.4 | -4.6 | 1.0 |  |
| consensus_gap+sharp_gap | close | <1k bets | 32-34 | 48.5 | -4.6 | -5.3 |  |
| follow_move+pin_move | close | <1k bets | 94-77 | 55.0 | 5.5 | 15.5 |  |
| follow_move+rlm_quiet | close | <1k bets | 88-101 | 46.6 | 5.0 | 9.2 |  |
| money_level+money_moving | close | <1k bets | 165-118 | 58.3 | 3.9 | -2.1 |  |
| money_level+pin_value | close | <1k bets | 55-46 | 54.5 | 4.3 | 2.5 |  |
| money_level+sharp_gap | close | <1k bets | 173-118 | 59.5 | 4.7 | -1.4 |  |
| money_moving+pin_value | close | <1k bets | 52-33 | 61.2 | 12.4 | 25.2 |  |
| money_moving+sharp_gap | close | <1k bets | 255-233 | 52.3 | 3.6 | 3.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-27 | 56.5 | 13.3 | 43.6 |  |
| pin_value+sharp_gap | close | <1k bets | 51-33 | 60.7 | 11.9 | 24.4 |  |
| follow_move+money_moving | close | <1k bets | 134-93 | 59.0 | 10.0 | 15.8 |  |
| follow_move+sharp_gap | close | <1k bets | 134-94 | 58.8 | 9.7 | 14.6 |  |
| money_level+pin_move | close | <1k bets | 74-53 | 58.3 | 5.0 | 6.6 |  |
| money_moving+rlm_quiet | close | <1k bets | 52-45 | 53.6 | 11.9 | 28.8 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 51-46 | 52.6 | 11.1 | 26.8 |  |
| follow_move+money_delta | close | <1k bets | 39-41 | 48.8 | 4.2 | 12.7 |  |
| follow_move+pin_rlm | close | <1k bets | 31-24 | 56.4 | 14.4 | 49.0 |  |
| follow_move+pin_value | close | <1k bets | 41-19 | 68.3 | 18.8 | 30.9 |  |
| follow_move+rlm_ratio | close | <1k bets | 60-56 | 51.7 | 9.5 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 54-70 | 43.5 | 1.6 | 16.1 |  |
| money_delta+pin_move | close | <1k bets | 16-21 | 43.2 | -1.7 | 18.2 |  |
| money_delta+pin_rlm | close | <1k bets | 14-20 | 41.2 | -1.2 | 17.5 |  |
| money_delta+pin_value | close | <1k bets | 15-5 | 75.0 | 27.7 | 78.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 27-28 | 49.1 | 7.4 | 22.7 |  |
| money_delta+rlm_ratio | close | <1k bets | 27-30 | 47.4 | 4.4 | 17.8 |  |
| money_delta+sharp_gap | close | <1k bets | 54-70 | 43.5 | 1.6 | 16.1 |  |
| money_moving+pin_move | close | <1k bets | 67-54 | 55.4 | 7.7 | 22.5 |  |
| money_moving+pin_rlm | close | <1k bets | 38-34 | 52.8 | 10.9 | 32.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 60-54 | 52.6 | 10.2 | 23.1 |  |
| pin_move+pin_rlm | close | <1k bets | 35-26 | 57.4 | 13.6 | 44.1 |  |
| pin_move+pin_value | close | <1k bets | 52-35 | 59.8 | 9.7 | 14.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 29-20 | 59.2 | 15.8 | 56.0 |  |
| pin_move+sharp_gap | close | <1k bets | 67-53 | 55.8 | 8.2 | 23.6 |  |
| pin_rlm+pin_value | close | <1k bets | 11-4 | 73.3 | 26.7 | 44.5 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 25-14 | 64.1 | 24.6 | 80.8 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 31-24 | 56.4 | 14.4 | 49.0 |  |
| pin_rlm+sharp_gap | close | <1k bets | 38-34 | 52.8 | 10.9 | 32.4 |  |
| pin_value+rlm_quiet | close | <1k bets | 15-6 | 71.4 | 22.7 | 40.2 |  |
| pin_value+rlm_ratio | close | <1k bets | 10-3 | 76.9 | 28.8 | 52.6 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 46-41 | 52.9 | 12.4 | 30.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 60-56 | 51.7 | 9.5 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 31-11 | 73.8 | 13.0 | 16.6 |  |
| consensus_gap+pin_move | close | <1k bets | 14-11 | 56.0 | -0.0 | -0.1 |  |
| follow_move+money_level | close | <1k bets | 141-69 | 67.1 | 8.9 | 7.6 |  |
| money_delta+money_level | close | <1k bets | 10-15 | 40.0 | -7.1 | -21.0 |  |
| money_level+pin_rlm | close | <1k bets | 8-9 | 47.1 | -0.8 | -10.9 |  |
| money_level+rlm_ratio | close | <1k bets | 12-11 | 52.2 | 5.5 | 0.4 |  |
| consensus_gap+money_delta | close | <1k bets | 8-8 | 50.0 | 8.7 | 67.1 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.5 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.5 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 51.7 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 170-209 | 44.9 | 0.6 | -1.7 |  |
| money_delta+sharp_gap | close | pin $1-2k | 168-207 | 44.8 | 0.6 | -1.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 583-653 | 47.2 | -0.8 | -4.4 |  |
| consensus_gap+follow_move | close | pin $1-2k | 71-46 | 60.7 | 5.6 | 5.1 |  |
| consensus_gap+money_level | close | pin $1-2k | 119-87 | 57.8 | -0.6 | -4.6 |  |
| consensus_gap+money_moving | close | pin $1-2k | 71-70 | 50.4 | -0.6 | 5.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 69-57 | 54.8 | 1.6 | 2.5 |  |
| consensus_gap+pin_value | close | pin $1-2k | 85-83 | 50.6 | 2.2 | 2.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 69-70 | 49.6 | -0.5 | 6.3 |  |
| follow_move+money_level | close | pin $1-2k | 305-253 | 54.7 | 0.7 | -3.6 |  |
| follow_move+money_moving | close | pin $1-2k | 325-327 | 49.8 | 1.9 | 0.8 |  |
| follow_move+pin_move | close | pin $1-2k | 385-371 | 50.9 | 1.5 | 1.2 |  |
| follow_move+pin_value | close | pin $1-2k | 144-117 | 55.2 | 5.3 | 4.4 |  |
| follow_move+sharp_gap | close | pin $1-2k | 325-332 | 49.5 | 1.6 | 0.1 |  |
| money_level+money_moving | close | pin $1-2k | 351-366 | 49.0 | -2.7 | -10.3 |  |
| money_level+pin_move | close | pin $1-2k | 271-244 | 52.6 | -0.1 | -3.5 |  |
| money_level+pin_value | close | pin $1-2k | 201-181 | 52.6 | 2.4 | -1.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 345-368 | 48.4 | -3.0 | -10.8 |  |
| money_moving+pin_move | close | pin $1-2k | 279-280 | 49.9 | 1.4 | 3.0 |  |
| money_moving+pin_value | close | pin $1-2k | 169-159 | 51.5 | 2.8 | 1.2 |  |
| pin_move+pin_value | close | pin $1-2k | 183-156 | 54.0 | 4.0 | 2.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 279-287 | 49.3 | 1.1 | 1.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 171-160 | 51.7 | 2.9 | 1.4 |  |
| follow_move+money_delta | close | pin $1-2k | 127-134 | 48.7 | 3.6 | 2.8 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 200-234 | 46.1 | 2.7 | 1.7 |  |
| money_delta+pin_move | close | pin $1-2k | 105-97 | 52.0 | 6.1 | 10.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 71-86 | 45.2 | 2.9 | 2.3 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 127-144 | 46.9 | 2.6 | 6.7 |  |
| follow_move+pin_rlm | close | pin $1-2k | 114-122 | 48.3 | 4.6 | 11.6 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 161-169 | 48.8 | 5.3 | 8.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 130-128 | 50.4 | 5.8 | 15.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 116-112 | 50.9 | 5.9 | 15.9 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 74-88 | 45.7 | 3.6 | 15.0 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 114-122 | 48.3 | 4.6 | 11.6 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 134-154 | 46.5 | 3.5 | 7.2 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 101-116 | 46.5 | 4.6 | 11.9 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 124-139 | 47.1 | 4.4 | 9.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 161-169 | 48.8 | 5.3 | 8.7 |  |
| money_delta+money_level | close | pin $1-2k | 62-61 | 50.4 | 2.4 | -2.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 70-85 | 45.2 | 2.5 | 1.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 83-96 | 46.4 | 3.1 | 2.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 33-30 | 52.4 | 5.8 | 1.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 43-39 | 52.4 | 5.8 | 1.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 132-146 | 47.5 | 4.1 | 9.6 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 159-161 | 49.7 | 5.8 | 10.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 127-135 | 48.5 | 5.4 | 11.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-14 | 48.1 | 5.6 | -7.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-42 | 44.0 | -4.8 | -15.6 |  |
| money_delta+pin_value | close | pin $1-2k | 61-48 | 56.0 | 8.3 | 14.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-11 | 63.3 | 21.2 | 78.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-6 | 62.5 | 19.6 | 22.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 32-31 | 50.8 | 4.4 | -1.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 26-25 | 51.0 | 2.7 | -2.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-8 | 52.9 | 10.9 | 8.4 |  |
| follow_move+pin_move | close | pin $2k+ | 335-309 | 52.0 | 3.3 | 1.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 155-76 | 67.1 | 0.3 | 1.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 148-226 | 39.6 | 4.0 | -2.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 108-146 | 42.5 | 6.1 | 2.5 |  |
| money_level+money_moving | close | pin $2k+ | 351-321 | 52.2 | -1.5 | -5.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 346-326 | 51.5 | -2.1 | -6.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 500-617 | 44.8 | -1.4 | -8.9 |  |
| consensus_gap+pin_value | close | pin $2k+ | 68-58 | 54.0 | 7.0 | 9.6 |  |
| follow_move+money_level | close | pin $2k+ | 282-179 | 61.2 | 1.0 | -0.8 |  |
| follow_move+money_moving | close | pin $2k+ | 226-272 | 45.4 | -0.3 | -7.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 219-273 | 44.5 | -0.9 | -8.8 |  |
| money_level+pin_move | close | pin $2k+ | 223-167 | 57.2 | 0.2 | -2.0 |  |
| money_moving+pin_move | close | pin $2k+ | 218-253 | 46.3 | 0.4 | -4.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 214-256 | 45.5 | -0.4 | -5.7 |  |
| money_delta+money_level | close | pin $2k+ | 43-49 | 46.7 | 1.0 | -6.5 |  |
| money_delta+money_moving | close | pin $2k+ | 127-209 | 37.8 | 0.2 | -8.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 127-207 | 38.0 | 0.5 | -8.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 82-86 | 48.8 | -3.7 | -7.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 80-87 | 47.9 | -4.2 | -7.5 |  |
| money_level+pin_value | close | pin $2k+ | 97-97 | 50.0 | -0.5 | -7.1 |  |
| money_moving+pin_value | close | pin $2k+ | 105-122 | 46.3 | -0.6 | -6.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 105-125 | 45.7 | -1.5 | -7.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 11-25 | 30.6 | -5.6 | -36.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 28-21 | 57.1 | 12.5 | 10.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 94-167 | 36.0 | 2.2 | -11.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 94-170 | 35.6 | 1.6 | -12.2 |  |
| follow_move+money_delta | close | pin $2k+ | 75-112 | 40.1 | 1.1 | -9.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 90-148 | 37.8 | 2.7 | -9.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 44-80 | 35.5 | 0.3 | -12.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 90-147 | 38.0 | 2.9 | -8.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 90-148 | 37.8 | 2.7 | -9.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 32-31 | 50.8 | 6.0 | -0.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 77-42 | 64.7 | 4.2 | 4.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 77-49 | 61.1 | 5.2 | 7.9 |  |
| follow_move+pin_value | close | pin $2k+ | 63-49 | 56.2 | 7.9 | 15.7 |  |
| pin_move+pin_value | close | pin $2k+ | 99-96 | 50.8 | 1.8 | -4.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 78-111 | 41.3 | 7.3 | 1.0 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 78-111 | 41.3 | 7.3 | 1.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 17-20 | 45.9 | 2.0 | 16.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 69-126 | 35.4 | 2.8 | -9.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 68-126 | 35.1 | 2.2 | -10.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 45-78 | 36.6 | 2.0 | -10.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 52-107 | 32.7 | 2.2 | -11.0 |  |
| money_delta+pin_move | close | pin $2k+ | 72-107 | 40.2 | -0.3 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 46-96 | 32.4 | -1.0 | -15.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 86-117 | 42.4 | 6.6 | 3.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 78-96 | 44.8 | 8.4 | 5.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 50-90 | 35.7 | 5.1 | -2.9 |  |
| consensus_gap+money_delta | close | pin $2k+ | 19-27 | 41.3 | 4.5 | -3.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-17 | 37.0 | 1.9 | -20.8 |  |
| money_delta+pin_value | close | pin $2k+ | 39-53 | 42.4 | -2.0 | -6.2 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 9-10 | 47.4 | 12.7 | 3.6 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 16-13 | 55.2 | 12.0 | 7.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 21-23 | 47.7 | 5.8 | -7.8 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 26-15 | 63.4 | 13.8 | 20.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 31-32 | 49.2 | -1.1 | -7.6 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 29-32 | 47.5 | -1.8 | -9.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 45-38 | 54.2 | 4.4 | 2.4 |  |
| follow_move+money_level | close | pin limit <$1k | 113-103 | 52.3 | 1.7 | -1.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 127-116 | 52.3 | 2.3 | 2.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 81-54 | 60.0 | 9.7 | 13.9 |  |
| money_level+money_moving | close | pin limit <$1k | 107-107 | 50.0 | -0.4 | -5.0 |  |
| money_level+pin_value | close | pin limit <$1k | 107-90 | 54.3 | 3.9 | 2.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 92-71 | 56.4 | 6.4 | 7.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 124-117 | 51.5 | 1.5 | 1.3 |  |
| money_level+pin_move | close | pin limit <$1k | 96-90 | 51.6 | 1.2 | -2.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 218-207 | 51.3 | 1.4 | -0.3 |  |
| pin_move+pin_value | close | pin limit <$1k | 91-70 | 56.5 | 6.3 | 7.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 89-79 | 53.0 | 3.5 | 6.3 |  |
| money_moving+pin_move | close | pin limit <$1k | 109-95 | 53.4 | 3.5 | 5.6 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-6 | 70.0 | 21.2 | 33.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 24-22 | 52.2 | 2.6 | -1.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.5 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.9 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-4 | 66.7 | 18.7 | 27.7 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 28-32 | 46.7 | -2.6 | -11.2 |  |
| follow_move+money_delta | close | pin limit <$1k | 46-39 | 54.1 | 4.4 | 4.0 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 46-35 | 56.8 | 7.4 | 17.9 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 75-63 | 54.3 | 4.8 | 9.5 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 132-118 | 52.8 | 2.8 | 3.5 |  |
| money_delta+money_moving | close | pin limit <$1k | 76-64 | 54.3 | 4.5 | 4.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 44-32 | 57.9 | 8.1 | 11.1 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 30-23 | 56.6 | 6.9 | 8.9 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 31-18 | 63.3 | 14.0 | 22.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.8 | 3.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 75-64 | 54.0 | 4.2 | 3.5 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 58-44 | 56.9 | 7.4 | 16.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 58-45 | 56.3 | 7.1 | 15.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 71-60 | 54.2 | 4.7 | 9.5 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 60-45 | 57.1 | 7.7 | 16.6 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 52-39 | 57.1 | 7.9 | 17.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 47-38 | 55.3 | 5.8 | 14.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 107-93 | 53.5 | 3.6 | 5.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 31-19 | 62.0 | 13.2 | 33.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 46-35 | 56.8 | 7.4 | 17.9 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 60-45 | 57.1 | 7.7 | 16.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 53-41 | 56.4 | 7.2 | 16.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 60-48 | 55.6 | 6.3 | 13.4 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 75-63 | 54.3 | 4.8 | 9.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 35-16 | 68.6 | 18.8 | 30.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 30-11 | 73.2 | 23.4 | 39.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 26-13 | 66.7 | 16.9 | 27.0 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 92-75 | 55.1 | 5.1 | 4.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 107-103 | 51.0 | 0.5 | -3.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 22-14 | 61.1 | 11.4 | 16.7 |  |
| money_delta+money_level | close | pin limit <$1k | 13-21 | 38.2 | -12.3 | -26.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 11-13 | 45.8 | -4.9 | -12.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 17-19 | 47.2 | -3.2 | -9.8 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.3 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 51-77 | 39.8 | 3.0 | 7.5 | 0.32 |
| rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.3 | -30.8 | 1.28 |
| rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 6.1 | -11.9 | -0.04 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.6 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -50.8 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-31 | 43.6 | -7.1 | -15.3 | 0.14 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.0 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-18 | 33.3 | -20.5 | -36.1 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.0 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 6.4 | 1.6 | 1.51 |
| money_delta | early | first seen late | 4-2 | 66.7 | 24.3 | 101.0 | 0.23 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.3 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -27.3 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.8 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 969-867 | 52.8 | 2.8 | -0.5 | 0.04 |
| follow_move | early | first seen late | 56-44 | 56.0 | 6.1 | -2.9 | 0.55 |
| follow_move | early | pin $1-2k | 30-30 | 50.0 | 4.1 | -1.4 | -0.61 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.2 | 49.5 | 0.28 |
| rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.7 | -47.1 | 1.77 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.9 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.8 | 29.9 | 0.29 |
| money_level | early | <1k bets | 194-120 | 61.8 | 2.6 | -2.0 | -0.07 |
| money_level | early | first seen late | 40-21 | 65.6 | 10.2 | 11.3 | -0.35 |
| money_level | early | pin $1-2k | 12-9 | 57.1 | -4.7 | -6.7 | -0.24 |
| money_level | early | pin limit <$1k | 26-16 | 61.9 | 12.5 | 16.4 | 0.3 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 154-131 | 54.0 | 4.0 | 5.5 | 0.16 |
| sharp_gap | early | first seen late | 23-39 | 37.1 | -7.1 | -25.6 | 0.42 |
| sharp_gap | early | pin $1-2k | 9-12 | 42.9 | -14.9 | -32.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-21 | 44.7 | -2.0 | -13.4 | 0.48 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 113-95 | 54.3 | 4.8 | 12.1 | 0.37 |
| money_moving | early | first seen late | 22-13 | 62.9 | 14.2 | 22.5 | 0.1 |
| money_moving | early | pin $1-2k | 5-8 | 38.5 | -13.3 | -30.8 | 0.69 |
| money_moving | early | pin limit <$1k | 23-11 | 67.6 | 16.8 | 26.6 | 0.35 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -0.8 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-45 | 45.1 | -5.0 | -14.7 | 0.25 |
| pin_value | early | first seen late | 7-9 | 43.8 | -5.9 | -18.1 | -0.06 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.3 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-28 | 52.5 | 2.4 | -0.3 | 0.15 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.0 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 475-458 | 50.9 | -1.6 | -8.5 | 0.52 |
| consensus_gap | early | first seen late | 34-33 | 50.7 | -3.1 | -18.3 | -0.1 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.0 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-14 | 54.8 | 4.1 | 0.3 | 0.41 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.0 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 12.8 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.4 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 40.9 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.3 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.5 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.4 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.7 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.3 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 29.9 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.3 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.7 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.7 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -8.9 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -8.9 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.5 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.7 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.5 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.7 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 86-35 | 71.1 | 11.1 | 10.3 | 0.21 |
| follow_move+sharp_gap | early | <1k bets | 75-55 | 57.7 | 8.7 | 21.8 | 0.36 |
| money_level+sharp_gap | early | <1k bets | 111-66 | 62.7 | 5.6 | 0.8 | 0.06 |
| follow_move+money_moving | early | <1k bets | 52-40 | 56.5 | 8.0 | 32.3 | 0.62 |
| money_level+money_moving | early | <1k bets | 68-40 | 63.0 | 6.8 | 7.2 | 0.42 |
| consensus_gap+money_level | early | <1k bets | 50-34 | 59.5 | -4.6 | -13.6 | -0.04 |
| follow_move+rlm_quiet | early | <1k bets | 51-77 | 39.8 | 3.0 | 7.5 | 0.32 |
| follow_move+rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.2 | 49.5 | 0.28 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-21 | 46.2 | 11.9 | 66.6 | -0.09 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-29 | 44.2 | 7.4 | 43.7 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 26-31 | 45.6 | 9.2 | 49.5 | 0.28 |
| consensus_gap+follow_move | early | <1k bets | 80-52 | 60.6 | 5.1 | 10.3 | 0.98 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.8 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 16-13 | 55.2 | 20.8 | 111.6 | 1.3 |
| money_moving+sharp_gap | early | <1k bets | 71-56 | 55.9 | 8.2 | 26.7 | 0.51 |
| consensus_gap+money_moving | early | <1k bets | 20-14 | 58.8 | 4.8 | 21.4 | 1.35 |
| consensus_gap+sharp_gap | early | <1k bets | 33-29 | 53.2 | -3.3 | -7.2 | 0.19 |
| money_level+rlm_ratio | early | <1k bets | 6-10 | 37.5 | -2.7 | 2.3 | 1.3 |
| follow_move+pin_move | early | <1k bets | 11-17 | 39.3 | -9.9 | -21.5 | 0.14 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.9 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -13.5 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 6.4 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 9.2 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 4.3 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.3 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-15 | 51.6 | 2.7 | -3.1 | 0.4 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.6 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-7 | 41.7 | -10.1 | -20.8 | 1.14 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.7 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 3.0 | 6.5 | 1.63 |
| pin_value+sharp_gap | early | <1k bets | 1-7 | 12.5 | -40.2 | -76.1 | 1.59 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.5 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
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
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.7 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.3 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.3 | -30.8 | 1.28 |
| money_level+money_moving | early | first seen late | 13-7 | 65.0 | 13.0 | 24.7 | 0.01 |
| money_level+sharp_gap | early | first seen late | 16-15 | 51.6 | 2.1 | 3.5 | 0.06 |
| money_moving+sharp_gap | early | first seen late | 11-9 | 55.0 | 12.1 | 25.6 | 0.35 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.0 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 4-3 | 57.1 | 7.6 | 6.6 | -0.29 |
| follow_move+sharp_gap | early | first seen late | 14-17 | 45.2 | 0.0 | -19.6 | 1.06 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.3 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.5 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.7 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 1-2 | 33.3 | -16.6 | -36.4 | -1.0 |
| pin_value+sharp_gap | early | first seen late | 3-2 | 60.0 | 10.5 | 11.0 | 0.2 |
| rlm_quiet+sharp_gap | early | first seen late | 4-11 | 26.7 | -12.6 | -49.3 | 1.95 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.3 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 3-4 | 42.9 | -6.7 | -38.5 | -0.37 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.3 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 4-5 | 44.4 | 2.6 | -17.1 | 0.5 |
| follow_move+money_level | early | first seen late | 18-7 | 72.0 | 15.3 | 12.9 | 0.55 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 19.1 | 102.2 | 0.08 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 4-1 | 80.0 | 39.5 | 141.2 | 0.28 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| consensus_gap+follow_move | early | first seen late | 9-6 | 60.0 | 2.7 | -2.9 | 1.33 |
| consensus_gap+money_level | early | first seen late | 12-3 | 80.0 | 18.0 | 18.5 | -0.83 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.5 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 4-5 | 44.4 | -4.7 | -18.0 | 0.56 |
| follow_move+money_moving | early | first seen late | 9-3 | 75.0 | 23.4 | 20.0 | 0.85 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 17.7 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 3-1 | 75.0 | 25.7 | 38.8 | 0.25 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.7 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 51.7 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.8 | 26.0 | 1.33 |
| follow_move+rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.7 | -47.1 | 1.77 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.7 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.7 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 5-13 | 27.8 | -10.7 | -47.1 | 1.77 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.0 | 97.6 | 0.5 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.2 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 2-3 | 40.0 | 4.0 | -22.5 | 2.1 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.7 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 2-1 | 66.7 | 9.3 | 26.5 | 1.97 |
| rlm_quiet+rlm_ratio | early | first seen late | 3-10 | 23.1 | -14.6 | -56.5 | 2.17 |
| money_moving+rlm_quiet | early | first seen late | 1-1 | 50.0 | 11.5 | -6.2 | 3.9 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 50.3 | 95.2 | 1.0 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -35.0 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 6.1 | -11.9 | -0.04 |
| money_level+money_moving | early | pin $1-2k | 4-5 | 44.4 | -13.1 | -20.9 | 0.37 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 9-9 | 50.0 | -11.4 | -21.7 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.7 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -17.0 | -28.8 | 0.43 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.7 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.0 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -9.1 | -16.2 | -0.96 |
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
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.3 | -76.6 | -0.4 |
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
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.7 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.5 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-6 | 57.1 | 7.0 | 8.6 | 0.71 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.3 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-6 | 60.0 | 13.0 | 17.6 | 0.5 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.9 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 29.9 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-2 | 77.8 | 25.3 | 36.8 | 1.01 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.5 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.3 | -33.8 | 0.97 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.3 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.6 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.9 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.3 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.3 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 19.9 | 30.1 | 0.39 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.7 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-10 | 56.5 | 9.7 | 9.7 | 0.67 |
| money_moving+pin_value | early | pin limit <$1k | 6-2 | 75.0 | 25.1 | 43.2 | 1.38 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.5 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.3 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -21.1 | -46.0 | 1.29 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.9 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.1 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.3 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.3 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.3 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.3 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.2 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.7 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.9 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.3 | 90.9 | 0.0 |
