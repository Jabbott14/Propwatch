# CBB scorecard

Generated 2027-01-01 21:11 UTC. 2164 graded games (13 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1465 on or after it (forward).**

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
sample ran **48.2% favourites** (n=2161) and **50.0% overs** (n=2164) and **72.8% moneyline favourites** (n=1923).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1465 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 53-79 | 40.2 | 37.2 | 3.0 | +9.55 | 7.2 | 0.33 | 39.4 | no edge shown yet |
| pin_move | both | 24-38 | 38.7 | 51.0 | -12.3 | -15.43 | -24.9 | 0.32 | 45.2 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.2 | 3.0 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1167-1058 | 52.4 | 49.8 | 2.7 | -31.17 | -1.4 | 0.05 | 38.1 | no edge shown yet |
| rlm_ratio | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | no edge shown yet |
| money_level | both | 201-124 | 61.8 | 58.8 | 3.1 | -4.74 | -1.5 | -0.05 | 38.5 | no edge shown yet |
| sharp_gap | both | 159-136 | 53.9 | 49.9 | 4.0 | +15.86 | 5.4 | 0.12 | 40.3 | no edge shown yet |
| money_moving | both | 116-100 | 53.7 | 49.6 | 4.1 | +22.31 | 10.3 | 0.37 | 44.0 | no edge shown yet |
| pin_value | both | 40-48 | 45.5 | 50.1 | -4.7 | -12.35 | -14.0 | 0.21 | 38.6 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 580-544 | 51.6 | 52.6 | -1.0 | -69.17 | -6.2 | 0.48 | 46.9 | DROP: below break-even |
| follow_move+money_level | both | 92-36 | 71.9 | 59.0 | 12.9 | +16.82 | 13.1 | 0.26 | 43.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 80-57 | 58.4 | 48.5 | 9.9 | +31.56 | 23.0 | 0.34 | 43.1 | no edge shown yet |
| money_level+sharp_gap | both | 115-69 | 62.5 | 56.6 | 5.9 | +2.61 | 1.4 | 0.05 | 39.1 | no edge shown yet |
| follow_move+money_moving | both | 54-41 | 56.8 | 48.2 | 8.7 | +30.7 | 32.3 | 0.61 | 46.3 | no edge shown yet |
| money_level+money_moving | both | 71-43 | 62.3 | 55.8 | 6.5 | +6.95 | 6.1 | 0.4 | 45.6 | no edge shown yet |
| consensus_gap+money_level | both | 53-34 | 60.9 | 64.0 | -3.1 | -10.27 | -11.8 | -0.01 | 37.9 | no edge shown yet |
| follow_move+rlm_quiet | both | 53-79 | 40.2 | 37.2 | 3.0 | +9.55 | 7.2 | 0.33 | 39.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-23 | 45.2 | 34.9 | 10.3 | +24.87 | 59.2 | -0.04 | 40.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-30 | 44.4 | 37.0 | 7.4 | +22.64 | 41.9 | 0.2 | 40.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 28-33 | 45.9 | 36.7 | 9.2 | +28.17 | 46.2 | 0.26 | 45.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 89-53 | 62.7 | 55.8 | 6.9 | +17.44 | 12.3 | 0.92 | 54.2 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 38.8 | 6.2 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 17-14 | 54.8 | 34.8 | 20.1 | +32.43 | 104.6 | 1.14 | 58.1 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 73-59 | 55.3 | 47.6 | 7.7 | +33.34 | 25.3 | 0.5 | 48.5 | no edge shown yet |
| consensus_gap+money_moving | both | 22-15 | 59.5 | 54.3 | 5.2 | +6.99 | 18.9 | 1.22 | 59.5 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-28 | 54.1 | 57.0 | -2.9 | -3.33 | -5.5 | 0.06 | 39.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-10 | 41.2 | 39.6 | 1.6 | +1.43 | 8.4 | 1.09 | 64.7 | keep collecting (17/30) |
| follow_move+pin_move | both | 11-18 | 37.9 | 49.2 | -11.2 | -7.02 | -24.2 | 0.17 | 41.4 | keep collecting (29/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 39.1 | 10.9 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 38.6 | -13.6 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.2 | 3.0 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 35.8 | 1.7 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 35.4 | 0.3 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.1 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.6 | 3.4 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-15 | 53.1 | 48.9 | 4.2 | -0.08 | -0.2 | 0.39 | 34.4 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.2 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-8 | 50.0 | 51.5 | -1.5 | -0.8 | -5.0 | 0.79 | 43.8 | keep collecting (16/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-5 | 54.5 | 52.3 | 2.2 | +0.46 | 4.2 | 1.34 | 72.7 | keep collecting (11/30) |
| pin_value+sharp_gap | both | 2-8 | 20.0 | 52.3 | -32.3 | -6.22 | -62.2 | 1.27 | 60.0 | keep collecting (10/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 34.9 | 65.1 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.8 | -35.8 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.2 | 8.7 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.5 | -36.5 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-4 | 20.0 | 41.4 | -21.4 | -3.09 | -61.8 | -0.98 | 40.0 | keep collecting (5/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 27-58 | 31.8 | 30.1 | 1.6 | +6.51 | 7.7 | 0.28 | 35.3 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-20 | 54.5 | 49.8 | 4.8 | +2.12 | 4.8 | 0.41 | 47.7 | no edge shown yet |
| pin_move | moneyline | 6-11 | 35.3 | 54.0 | -18.7 | -4.88 | -28.7 | 0.56 | 58.8 | keep collecting (17/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.5 | -5.3 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 427-360 | 54.3 | 49.1 | 5.1 | -16.65 | -2.1 | -0.0 | 41.6 | no edge shown yet |
| follow_move | spread | 320-315 | 50.4 | 50.3 | 0.1 | -15.71 | -2.5 | -0.04 | 28.8 | no edge shown yet |
| follow_move | total | 420-383 | 52.3 | 50.0 | 2.3 | +1.19 | 0.1 | 0.17 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 15-25 | 37.5 | 29.7 | 7.8 | +24.22 | 60.5 | 0.0 | 40.0 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 13-6 | 68.4 | 49.8 | 18.7 | +5.95 | 31.3 | 0.58 | 57.9 | keep collecting (19/30) |
| money_level | moneyline | 121-53 | 69.5 | 66.3 | 3.2 | -6.3 | -3.6 | -0.07 | 39.7 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.1 | -9.1 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 74-62 | 54.4 | 50.2 | 4.2 | +5.03 | 3.7 | -0.05 | 38.2 | no edge shown yet |
| sharp_gap | moneyline | 88-69 | 56.1 | 49.9 | 6.2 | +18.16 | 11.6 | -0.12 | 39.5 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.4 | -29.4 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 68-55 | 55.3 | 50.0 | 5.3 | +7.02 | 5.7 | 0.35 | 40.7 | no edge shown yet |
| money_moving | moneyline | 60-48 | 55.6 | 49.2 | 6.4 | +23.25 | 21.5 | 0.37 | 46.3 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.3 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 52-44 | 54.2 | 50.0 | 4.2 | +3.4 | 3.5 | 0.3 | 41.7 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.6 | -9.2 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-20 | 53.5 | 50.1 | 3.4 | +0.73 | 1.7 | 0.02 | 39.5 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 263-255 | 50.8 | 55.8 | -5.0 | -60.37 | -11.7 | 0.53 | 49.2 | DROP: below break-even |
| consensus_gap | spread | 140-110 | 56.0 | 49.5 | 6.5 | +10.85 | 4.3 | 0.3 | 39.2 | no edge shown yet |
| consensus_gap | total | 177-179 | 49.7 | 50.0 | -0.3 | -19.66 | -5.5 | 0.54 | 48.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.4 | 1.3 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 27-58 | 31.8 | 30.1 | 1.6 | +6.51 | 7.7 | 0.28 | 35.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-25 | 37.5 | 29.7 | 7.8 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 44-29 | 60.3 | 47.2 | 13.0 | +26.59 | 36.4 | 0.09 | 37.0 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 29.0 | 7.7 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 28.9 | 7.5 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-25 | 37.5 | 29.7 | 7.8 | +24.22 | 60.5 | 0.0 | 40.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 52-25 | 67.5 | 60.8 | 6.7 | +12.22 | 15.9 | 0.93 | 53.2 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.8 | 12.7 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.4 | 5.4 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 40-17 | 70.2 | 61.4 | 8.7 | +4.85 | 8.5 | 0.55 | 45.6 | no edge shown yet |
| money_level+sharp_gap | moneyline | 70-30 | 70.0 | 62.2 | 7.8 | +0.84 | 0.8 | -0.12 | 38.0 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 39-31 | 55.7 | 45.5 | 10.2 | +30.43 | 43.5 | 0.48 | 50.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 55-14 | 79.7 | 66.6 | 13.1 | +5.12 | 7.4 | 0.18 | 37.7 | no edge shown yet |
| follow_move+money_moving | moneyline | 30-22 | 57.7 | 46.5 | 11.2 | +27.71 | 53.3 | 0.54 | 42.3 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 32.7 | 5.8 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 12-11 | 52.2 | 29.5 | 22.7 | +30.89 | 134.3 | 1.06 | 56.5 | keep collecting (23/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-6 | 40.0 | 32.0 | 8.0 | +2.66 | 26.6 | 0.46 | 50.0 | keep collecting (10/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 38.7 | -38.7 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-7 | 22.2 | 27.5 | -5.3 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-7 | 22.2 | 27.5 | -5.3 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-3 | 40.0 | 27.5 | 12.5 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 27.5 | 12.5 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 2-3 | 40.0 | 27.5 | 12.5 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 38.7 | 36.3 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-5 | 28.6 | 46.8 | -18.2 | -2.28 | -32.5 | -0.44 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.5 | -24.2 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 36.5 | -36.5 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.5 | -25.8 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 72.5 | -5.8 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 27.5 | 72.5 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -1.95 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.5 | -27.5 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 27.5 | -27.5 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 72.5 | -72.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-4 | 50.0 | 49.5 | 0.5 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | spread | 2-3 | 40.0 | 51.1 | -11.1 | -1.13 | -22.6 | 1.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.7 | -21.2 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.4 | -32.7 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 49.1 | -24.1 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.4 | -27.2 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.9 | 1.1 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.2 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.4 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.64 | -28.0 | 0.38 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.6 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 50.9 | -0.9 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 48.1 | -48.1 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 48.1 | -48.1 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 51.9 | -1.9 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 33-18 | 64.7 | 50.1 | 14.6 | +12.03 | 23.6 | 0.33 | 52.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 34-23 | 59.6 | 50.0 | 9.7 | +8.19 | 14.4 | 0.56 | 50.9 | no edge shown yet |
| money_level+sharp_gap | total | 42-30 | 58.3 | 50.2 | 8.2 | +8.09 | 11.2 | 0.19 | 41.7 | no edge shown yet |
| follow_move+money_moving | total | 22-16 | 57.9 | 50.0 | 7.9 | +4.13 | 10.9 | 0.61 | 52.6 | no edge shown yet |
| money_level+money_moving | total | 30-21 | 58.8 | 50.2 | 8.6 | +6.19 | 12.1 | 0.14 | 45.1 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-20 | 54.5 | 49.8 | 4.8 | +2.12 | 4.8 | 0.41 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-6 | 68.4 | 49.8 | 18.7 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.8 | 16.9 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.8 | 10.2 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 13-6 | 68.4 | 49.8 | 18.7 | +5.95 | 31.3 | 0.58 | 57.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.8 | 8.6 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 49.8 | 21.7 | +2.54 | 36.4 | 0.86 | 57.1 | keep collecting (7/30) |
| money_moving+sharp_gap | total | 33-21 | 61.1 | 50.0 | 11.1 | +9.0 | 16.7 | 0.41 | 44.4 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 32-20 | 61.5 | 50.0 | 11.5 | +8.86 | 17.0 | 1.04 | 61.5 | no edge shown yet |
| consensus_gap+money_level | total | 7-12 | 36.8 | 50.2 | -13.4 | -5.75 | -30.3 | 0.32 | 26.3 | keep collecting (19/30) |
| consensus_gap+sharp_gap | total | 6-12 | 33.3 | 50.1 | -16.7 | -6.62 | -36.8 | 0.44 | 38.9 | keep collecting (18/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.8 | -16.4 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.8 | 0.2 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.8 | -16.4 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.1 | 24.9 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-7 | 58.8 | 50.1 | 8.7 | +2.02 | 11.9 | 0.41 | 41.2 | keep collecting (17/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.2 | -16.9 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-4 | 63.6 | 50.2 | 13.4 | +2.25 | 20.4 | 1.0 | 45.5 | keep collecting (11/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.1 | -3.4 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-8 | 42.9 | 50.0 | -7.1 | -2.54 | -18.2 | 1.36 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-2 | 75.0 | 49.9 | 25.1 | +3.46 | 43.2 | 1.38 | 62.5 | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-3 | 40.0 | 50.1 | -10.1 | -1.22 | -24.4 | 1.8 | 60.0 | keep collecting (5/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.2 | -50.2 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 565-795 | 41.5 | 40.8 | 0.7 | -74.4 | -5.5 |  |  | no edge shown yet |
| pin_move | both | 1144-1091 | 51.2 | 49.4 | 1.8 | +18.29 | 0.8 |  |  | no edge shown yet |
| money_delta | both | 646-786 | 45.1 | 43.6 | 1.5 | -40.42 | -2.8 |  |  | no edge shown yet |
| pin_rlm | both | 288-366 | 44.0 | 40.5 | 3.5 | +9.18 | 1.4 |  |  | no edge shown yet |
| follow_move | both | 1780-1707 | 51.0 | 49.7 | 1.3 | -119.17 | -3.4 |  |  | no edge shown yet |
| rlm_ratio | both | 403-528 | 43.3 | 41.5 | 1.7 | -27.89 | -3.0 |  |  | no edge shown yet |
| money_level | both | 2316-1771 | 56.7 | 55.9 | 0.8 | -198.23 | -4.9 |  |  | DROP: below break-even |
| sharp_gap | both | 1867-2042 | 47.8 | 48.2 | -0.5 | -288.24 | -7.4 |  |  | DROP: below break-even |
| money_moving | both | 1873-2039 | 47.9 | 48.4 | -0.5 | -287.92 | -7.4 |  |  | DROP: below break-even |
| pin_value | both | 777-714 | 52.1 | 49.1 | 3.0 | +17.62 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | both | 648-543 | 54.4 | 53.8 | 0.6 | -73.66 | -6.2 |  |  | no edge shown yet |
| follow_move+pin_move | both | 838-792 | 51.4 | 49.2 | 2.2 | +25.35 | 1.6 |  |  | no edge shown yet |
| money_delta+money_moving | both | 478-644 | 42.6 | 42.4 | 0.2 | -55.86 | -5.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 475-638 | 42.7 | 42.3 | 0.4 | -52.42 | -4.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1814-1990 | 47.7 | 48.2 | -0.5 | -274.37 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 451-262 | 63.3 | 61.6 | 1.6 | -16.77 | -2.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 565-795 | 41.5 | 40.8 | 0.7 | -74.4 | -5.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 287-327 | 46.7 | 41.9 | 4.8 | +42.66 | 6.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 217-160 | 57.6 | 55.0 | 2.6 | -9.66 | -2.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 966-698 | 58.1 | 56.4 | 1.6 | -50.82 | -3.1 |  |  | no edge shown yet |
| money_level+money_moving | both | 1198-1045 | 53.4 | 53.5 | -0.1 | -146.36 | -6.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1193-1044 | 53.3 | 53.4 | -0.0 | -147.83 | -6.6 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 273-260 | 51.2 | 52.1 | -0.8 | -35.54 | -6.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 167-126 | 57.0 | 53.6 | 3.4 | +13.05 | 4.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 197-177 | 52.7 | 48.4 | 4.3 | +19.58 | 5.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 270-261 | 50.8 | 51.5 | -0.7 | -36.08 | -6.8 |  |  | no edge shown yet |
| follow_move+money_moving | both | 901-956 | 48.5 | 48.1 | 0.5 | -86.44 | -4.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 287-219 | 56.7 | 49.7 | 7.1 | +47.96 | 9.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 904-967 | 48.3 | 47.9 | 0.4 | -93.97 | -5.0 |  |  | DROP: below break-even |
| money_level+pin_move | both | 583-497 | 54.0 | 53.7 | 0.3 | -30.21 | -2.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 401-367 | 52.2 | 50.3 | 1.9 | -16.67 | -2.2 |  |  | no edge shown yet |
| money_moving+pin_move | both | 603-622 | 49.2 | 47.8 | 1.5 | +9.52 | 0.8 |  |  | no edge shown yet |
| money_moving+pin_value | both | 362-349 | 50.9 | 48.5 | 2.4 | +0.89 | 0.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 372-319 | 53.8 | 49.8 | 4.0 | +13.69 | 2.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 597-631 | 48.6 | 47.6 | 1.0 | -1.69 | -0.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 364-357 | 50.5 | 48.6 | 1.9 | -5.4 | -0.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 317-390 | 44.8 | 43.4 | 1.5 | -27.6 | -3.9 |  |  | no edge shown yet |
| money_delta+pin_move | both | 221-235 | 48.5 | 44.5 | 4.0 | +17.55 | 3.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 188-253 | 42.6 | 40.1 | 2.5 | -9.96 | -2.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 403-528 | 43.3 | 41.5 | 1.7 | -27.89 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 312-431 | 42.0 | 40.4 | 1.5 | -16.82 | -2.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 396-513 | 43.6 | 41.6 | 1.9 | -20.5 | -2.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 256-376 | 40.5 | 39.2 | 1.3 | -13.79 | -2.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 312-440 | 41.5 | 40.4 | 1.1 | -25.17 | -3.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 403-528 | 43.3 | 41.5 | 1.7 | -27.89 | -3.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 152-177 | 46.2 | 47.4 | -1.2 | -32.14 | -9.8 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 37-66 | 35.9 | 38.1 | -2.2 | -29.78 | -28.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 34-36 | 48.6 | 38.8 | 9.8 | -1.91 | -2.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 205-283 | 42.0 | 41.3 | 0.7 | -25.53 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 26-37 | 41.3 | 39.6 | 1.6 | -10.06 | -16.0 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 72-64 | 52.9 | 46.7 | 6.3 | +2.92 | 2.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 284-354 | 44.5 | 40.5 | 4.0 | +17.07 | 2.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 288-366 | 44.0 | 40.5 | 3.5 | +9.18 | 1.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 115-119 | 49.1 | 46.7 | 2.5 | -11.64 | -5.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 69-61 | 53.1 | 40.4 | 12.7 | +28.83 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 238-267 | 47.1 | 41.1 | 6.0 | +44.78 | 8.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_rlm | both | 146-203 | 41.8 | 40.0 | 1.8 | -15.02 | -4.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 276-287 | 49.0 | 42.4 | 6.6 | +67.18 | 11.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | both | 241-245 | 49.6 | 42.8 | 6.8 | +59.43 | 12.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_quiet | both | 155-196 | 44.2 | 38.6 | 5.6 | +38.14 | 10.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 238-267 | 47.1 | 41.1 | 6.0 | +44.78 | 8.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_value | both | 134-115 | 53.8 | 46.9 | 6.9 | +27.16 | 10.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 80-73 | 52.3 | 48.0 | 4.3 | +10.91 | 7.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 68-51 | 57.1 | 47.6 | 9.5 | +11.45 | 9.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | both | 75-67 | 52.8 | 45.9 | 6.9 | +2.57 | 1.8 |  |  | no edge shown yet |
| book_lag+money_delta | both | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | both | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | both | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 166-414 | 28.6 | 28.2 | 0.4 | -62.86 | -10.8 |  |  | no edge shown yet |
| rlm_quiet | spread | 134-130 | 50.8 | 51.0 | -0.2 | -5.35 | -2.0 |  |  | no edge shown yet |
| rlm_quiet | total | 265-251 | 51.4 | 49.8 | 1.6 | -6.19 | -1.2 |  |  | no edge shown yet |
| pin_move | moneyline | 272-283 | 49.0 | 47.2 | 1.8 | +32.55 | 5.9 |  |  | no edge shown yet |
| pin_move | spread | 421-401 | 51.2 | 50.2 | 1.0 | -17.17 | -2.1 |  |  | no edge shown yet |
| pin_move | total | 451-407 | 52.6 | 50.0 | 2.6 | +2.91 | 0.3 |  |  | no edge shown yet |
| money_delta | moneyline | 143-312 | 31.4 | 29.4 | 2.1 | -25.46 | -5.6 |  |  | no edge shown yet |
| money_delta | spread | 220-218 | 50.2 | 50.6 | -0.4 | -18.31 | -4.2 |  |  | no edge shown yet |
| money_delta | total | 283-256 | 52.5 | 49.8 | 2.7 | +3.35 | 0.6 |  |  | no edge shown yet |
| pin_rlm | moneyline | 81-215 | 27.4 | 29.0 | -1.7 | -29.37 | -9.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 62-42 | 59.6 | 50.4 | 9.2 | +14.19 | 13.6 |  |  | no edge shown yet |
| pin_rlm | total | 145-109 | 57.1 | 49.8 | 7.3 | +24.36 | 9.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | moneyline | 612-613 | 50.0 | 49.0 | 0.9 | -93.61 | -7.6 |  |  | DROP: below break-even |
| follow_move | spread | 522-500 | 51.1 | 50.3 | 0.8 | -20.18 | -2.0 |  |  | no edge shown yet |
| follow_move | total | 646-594 | 52.1 | 50.0 | 2.1 | -5.38 | -0.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 106-268 | 28.3 | 28.9 | -0.6 | -40.11 | -10.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 77-72 | 51.7 | 50.5 | 1.1 | -1.91 | -1.3 |  |  | no edge shown yet |
| rlm_ratio | total | 220-188 | 53.9 | 49.8 | 4.1 | +14.13 | 3.5 |  |  | no edge shown yet |
| money_level | moneyline | 926-394 | 70.2 | 68.5 | 1.6 | -71.41 | -5.4 |  |  | DROP: below break-even |
| money_level | spread | 677-640 | 51.4 | 49.6 | 1.8 | -30.34 | -2.3 |  |  | no edge shown yet |
| money_level | total | 713-737 | 49.2 | 50.2 | -1.0 | -96.48 | -6.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 538-689 | 43.8 | 44.6 | -0.7 | -140.58 | -11.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 643-654 | 49.6 | 49.8 | -0.2 | -73.4 | -5.7 |  |  | DROP: below break-even |
| sharp_gap | total | 686-699 | 49.5 | 50.0 | -0.4 | -74.26 | -5.4 |  |  | DROP: below break-even |
| money_moving | moneyline | 543-679 | 44.4 | 45.0 | -0.6 | -134.14 | -11.0 |  |  | DROP: below break-even |
| money_moving | spread | 647-650 | 49.9 | 49.8 | 0.1 | -65.72 | -5.1 |  |  | DROP: below break-even |
| money_moving | total | 683-710 | 49.0 | 50.0 | -0.9 | -88.06 | -6.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 29-72 | 28.7 | 36.9 | -8.1 | -1.2 | -1.2 |  |  | no edge shown yet |
| pin_value | spread | 343-302 | 53.2 | 50.0 | 3.2 | -4.21 | -0.7 |  |  | no edge shown yet |
| pin_value | total | 405-340 | 54.4 | 50.1 | 4.3 | +23.03 | 3.1 |  |  | no edge shown yet |
| book_lag | spread | 0-2 | 0.0 | 51.9 | -51.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 354-290 | 55.0 | 57.1 | -2.1 | -78.95 | -12.3 |  |  | no edge shown yet |
| consensus_gap | spread | 119-108 | 52.4 | 49.6 | 2.8 | -5.62 | -2.5 |  |  | no edge shown yet |
| consensus_gap | total | 175-145 | 54.7 | 50.1 | 4.6 | +10.91 | 3.4 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 297-113 | 72.4 | 70.3 | 2.1 | -2.28 | -0.6 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 219-227 | 49.1 | 46.9 | 2.2 | +24.89 | 5.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 166-414 | 28.6 | 28.2 | 0.4 | -62.86 | -10.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 88-142 | 38.3 | 28.1 | 10.2 | +43.7 | 19.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+follow_move | moneyline | 117-92 | 56.0 | 58.9 | -3.0 | -29.97 | -14.3 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 401-169 | 70.4 | 68.7 | 1.6 | -33.52 | -5.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 510-659 | 43.6 | 44.4 | -0.8 | -126.0 | -10.8 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 263-341 | 43.5 | 44.0 | -0.4 | -53.21 | -8.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 262-344 | 43.2 | 43.6 | -0.4 | -56.45 | -9.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 370-205 | 64.3 | 64.1 | 0.2 | -52.24 | -9.1 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 364-205 | 64.0 | 63.8 | 0.2 | -55.75 | -9.8 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 106-268 | 28.3 | 28.9 | -0.6 | -40.11 | -10.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 91-233 | 28.1 | 28.1 | 0.0 | -22.38 | -6.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 104-258 | 28.7 | 29.0 | -0.3 | -33.13 | -9.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 84-221 | 27.5 | 27.8 | -0.3 | -17.44 | -5.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 93-235 | 28.4 | 27.9 | 0.4 | -21.9 | -6.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 106-268 | 28.3 | 28.9 | -0.6 | -40.11 | -10.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 134-135 | 49.8 | 54.3 | -4.5 | -33.25 | -12.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 8-49 | 14.0 | 28.3 | -14.3 | -38.75 | -68.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 9-28 | 24.3 | 28.7 | -4.4 | -16.21 | -43.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 130-136 | 48.9 | 53.2 | -4.3 | -34.66 | -13.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 9-24 | 27.3 | 30.2 | -3.0 | -12.22 | -37.0 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 12-22 | 35.3 | 36.8 | -1.5 | -9.75 | -28.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 80-206 | 28.0 | 28.9 | -0.9 | -21.67 | -7.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 81-215 | 27.4 | 29.0 | -1.7 | -29.37 | -9.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 16-30 | 34.8 | 37.3 | -2.5 | +7.99 | 17.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 17-36 | 32.1 | 35.1 | -3.1 | -17.66 | -33.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 73-42 | 63.5 | 59.2 | 4.3 | +14.33 | 12.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | moneyline | 141-87 | 61.8 | 67.6 | -5.7 | -18.66 | -8.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 21-41 | 33.9 | 29.7 | 4.2 | +6.02 | 9.7 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 76-173 | 30.5 | 30.8 | -0.2 | -31.65 | -12.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 71-145 | 32.9 | 29.2 | 3.7 | +13.61 | 6.3 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 123-290 | 29.8 | 29.1 | 0.6 | -25.58 | -6.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 43-88 | 32.8 | 30.2 | 2.6 | +2.16 | 1.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 43-128 | 25.1 | 29.6 | -4.5 | -34.27 | -20.0 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 62-142 | 30.4 | 28.4 | 2.0 | -15.25 | -7.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 57-154 | 27.0 | 29.8 | -2.8 | -32.13 | -15.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 124-287 | 30.2 | 29.0 | 1.1 | -21.54 | -5.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 118-171 | 40.8 | 40.4 | 0.4 | +20.44 | 7.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 69-136 | 33.7 | 29.3 | 4.4 | +28.62 | 14.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 60-110 | 35.3 | 29.4 | 5.9 | +28.66 | 16.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 115-178 | 39.2 | 39.9 | -0.7 | +13.88 | 4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 58-122 | 32.2 | 27.7 | 4.5 | +22.81 | 12.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 71-145 | 32.9 | 29.2 | 3.7 | +13.61 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 7-17 | 29.2 | 40.6 | -11.5 | +0.46 | 1.9 |  |  | keep collecting (24/30) |
| pin_value+rlm_quiet | moneyline | 5-10 | 33.3 | 27.5 | 5.8 | +6.12 | 40.8 |  |  | keep collecting (15/30) |
| money_delta+money_level | moneyline | 24-38 | 38.7 | 35.5 | 3.2 | -9.03 | -14.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.3 | -25.9 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 10-20 | 33.3 | 42.5 | -9.2 | -8.61 | -28.7 |  |  | no edge shown yet |
| money_delta+pin_value | moneyline | 8-28 | 22.2 | 27.5 | -5.3 | +1.58 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 15-45 | 25.0 | 32.7 | -7.7 | -1.81 | -3.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 15-47 | 24.2 | 34.0 | -9.8 | -3.81 | -6.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 4-22 | 15.4 | 27.5 | -12.1 | -16.16 | -62.2 |  |  | keep collecting (26/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.5 | -4.4 | -5.8 | -44.6 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 282-256 | 52.4 | 50.3 | 2.1 | +2.64 | 0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 639-646 | 49.7 | 49.8 | -0.1 | -69.01 | -5.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 134-130 | 50.8 | 51.0 | -0.2 | -5.35 | -2.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 493-479 | 50.7 | 49.6 | 1.1 | -34.42 | -3.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 496-486 | 50.5 | 49.6 | 0.9 | -38.72 | -3.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 68-72 | 48.6 | 51.0 | -2.4 | -8.93 | -6.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 84-69 | 54.9 | 49.7 | 5.2 | +3.41 | 2.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 237-217 | 52.2 | 49.9 | 2.3 | -0.84 | -0.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 253-240 | 51.3 | 50.1 | 1.2 | -9.14 | -1.9 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 250-243 | 50.7 | 50.1 | 0.6 | -14.92 | -3.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 208-186 | 52.8 | 49.9 | 2.9 | +2.22 | 0.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 221-202 | 52.2 | 50.1 | 2.2 | -2.02 | -0.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 219-202 | 52.0 | 50.1 | 1.9 | -3.84 | -0.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 70-74 | 48.6 | 50.3 | -1.7 | -10.8 | -7.5 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 141-148 | 48.8 | 50.5 | -1.7 | -20.54 | -7.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 137-146 | 48.4 | 50.5 | -2.1 | -22.14 | -7.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 52-51 | 50.5 | 49.2 | 1.3 | -6.23 | -6.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 52-55 | 48.6 | 49.5 | -0.9 | -10.09 | -9.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 53-56 | 48.6 | 49.5 | -0.8 | -10.26 | -9.4 |  |  | no edge shown yet |
| money_level+pin_value | spread | 163-143 | 53.3 | 49.5 | 3.7 | -2.14 | -0.7 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 160-148 | 51.9 | 49.8 | 2.1 | -9.34 | -3.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 161-149 | 51.9 | 49.8 | 2.1 | -9.51 | -3.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 92-86 | 51.7 | 50.9 | 0.8 | -1.58 | -0.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 77-72 | 51.7 | 50.5 | 1.1 | -1.91 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 33-35 | 48.5 | 50.8 | -2.2 | -5.07 | -7.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 77-72 | 51.7 | 50.5 | 1.1 | -1.91 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 77-72 | 51.7 | 50.5 | 1.1 | -1.91 | -1.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 102-70 | 59.3 | 50.2 | 9.1 | +19.61 | 11.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 156-133 | 54.0 | 50.2 | 3.8 | +3.47 | 1.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 40-37 | 51.9 | 50.0 | 1.9 | -2.28 | -3.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 30-21 | 58.8 | 50.0 | 8.9 | +5.03 | 9.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 8-7 | 53.3 | 51.1 | 2.2 | -0.07 | -0.5 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.1 | -5.8 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 41-36 | 53.2 | 51.0 | 2.2 | +1.84 | 2.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 46-43 | 51.7 | 51.0 | 0.7 | -0.85 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 23-20 | 53.5 | 51.0 | 2.5 | +1.07 | 2.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 42-44 | 48.8 | 51.0 | -2.1 | -5.54 | -6.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 13-11 | 54.2 | 50.5 | 3.7 | +0.3 | 1.2 |  |  | keep collecting (24/30) |
| money_delta+pin_move | spread | 69-64 | 51.9 | 50.8 | 1.1 | -1.44 | -1.1 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 54-41 | 56.8 | 50.6 | 6.2 | +6.44 | 6.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 62-42 | 59.6 | 50.4 | 9.2 | +14.19 | 13.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 62-42 | 59.6 | 50.4 | 9.2 | +14.19 | 13.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 22-13 | 62.9 | 50.6 | 12.3 | +6.34 | 18.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 62-42 | 59.6 | 50.4 | 9.2 | +14.19 | 13.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.8 | 20.6 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 45-40 | 52.9 | 50.2 | 2.7 | +0.99 | 1.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 56-39 | 58.9 | 50.5 | 8.5 | +11.79 | 12.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 17-10 | 63.0 | 50.8 | 12.2 | +4.92 | 18.2 |  |  | keep collecting (27/30) |
| follow_move+pin_rlm | spread | 47-32 | 59.5 | 50.5 | 8.9 | +10.7 | 13.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 28-21 | 57.1 | 50.8 | 6.3 | +4.37 | 8.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 17-11 | 60.7 | 51.1 | 9.6 | +4.52 | 16.1 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_ratio | spread | 47-32 | 59.5 | 50.5 | 8.9 | +10.7 | 13.5 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 33-20 | 62.3 | 50.1 | 12.2 | +9.98 | 18.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 214-206 | 51.0 | 49.8 | 1.1 | -9.74 | -2.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 214-205 | 51.1 | 49.8 | 1.2 | -8.74 | -2.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 665-685 | 49.3 | 50.0 | -0.7 | -79.36 | -5.9 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 265-251 | 51.4 | 49.8 | 1.6 | -6.19 | -1.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 70-47 | 59.8 | 50.1 | 9.7 | +15.28 | 13.1 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 102-98 | 51.0 | 50.2 | 0.8 | -8.26 | -4.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 87-70 | 55.4 | 50.1 | 5.4 | +7.81 | 5.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 54-47 | 53.5 | 50.1 | 3.4 | +1.0 | 1.0 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 97-78 | 55.4 | 50.1 | 5.3 | +8.18 | 4.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 87-69 | 55.8 | 50.0 | 5.7 | +8.85 | 5.7 |  |  | no edge shown yet |
| follow_move+money_level | total | 328-312 | 51.2 | 50.2 | 1.1 | -16.46 | -2.6 |  |  | no edge shown yet |
| follow_move+money_moving | total | 385-375 | 50.7 | 50.0 | 0.7 | -24.08 | -3.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 337-309 | 52.2 | 50.0 | 2.2 | -2.18 | -0.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 178-132 | 57.4 | 50.1 | 7.4 | +27.89 | 9.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 392-380 | 50.8 | 50.0 | 0.8 | -22.59 | -2.9 |  |  | no edge shown yet |
| money_level+money_moving | total | 335-361 | 48.1 | 50.1 | -2.0 | -59.7 | -8.6 |  |  | DROP: below break-even |
| money_level+pin_move | total | 234-224 | 51.1 | 50.2 | 0.9 | -13.77 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | total | 230-210 | 52.3 | 50.2 | 2.1 | -5.47 | -1.2 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 333-353 | 48.5 | 50.1 | -1.6 | -53.36 | -7.8 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 264-249 | 51.5 | 50.0 | 1.5 | -8.91 | -1.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 187-156 | 54.5 | 50.0 | 4.5 | +12.05 | 3.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 206-166 | 55.4 | 50.0 | 5.3 | +18.83 | 5.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 263-251 | 51.2 | 50.0 | 1.2 | -11.73 | -2.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 188-161 | 53.9 | 50.0 | 3.8 | +7.92 | 2.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 149-131 | 53.2 | 49.8 | 3.4 | +5.63 | 2.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 109-83 | 56.8 | 49.8 | 6.9 | +16.82 | 8.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 85-75 | 53.1 | 49.8 | 3.4 | +3.45 | 2.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 131-113 | 53.7 | 49.8 | 3.9 | +7.9 | 3.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 220-188 | 53.9 | 49.8 | 4.1 | +14.13 | 3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 115-94 | 55.0 | 49.8 | 5.2 | +11.68 | 5.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 175-155 | 53.0 | 49.8 | 3.3 | +6.41 | 1.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 215-183 | 54.0 | 49.8 | 4.2 | +14.54 | 3.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 149-135 | 52.5 | 49.8 | 2.7 | +2.59 | 0.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 177-161 | 52.4 | 49.8 | 2.6 | +2.27 | 0.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 220-188 | 53.9 | 49.8 | 4.1 | +14.13 | 3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 35-9 | 79.5 | 49.9 | 29.7 | +22.51 | 51.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.8 | 18.0 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 20-6 | 76.9 | 49.9 | 27.1 | +11.99 | 46.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | total | 72-46 | 61.0 | 49.9 | 11.1 | +19.14 | 16.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 56-40 | 58.3 | 49.8 | 8.6 | +11.01 | 11.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 48-31 | 60.8 | 49.8 | 10.9 | +12.33 | 15.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 120-90 | 57.1 | 49.8 | 7.4 | +20.47 | 9.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 58-65 | 47.2 | 49.9 | -2.8 | -12.31 | -10.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 75-54 | 58.1 | 49.8 | 8.4 | +14.88 | 11.5 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 27-22 | 55.1 | 49.8 | 5.3 | +2.69 | 5.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 53-43 | 55.2 | 49.9 | 5.3 | +5.02 | 5.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 142-106 | 57.3 | 49.8 | 7.5 | +24.55 | 9.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_rlm | total | 145-109 | 57.1 | 49.8 | 7.3 | +24.36 | 9.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 125-96 | 56.6 | 49.8 | 6.8 | +18.98 | 8.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 120-90 | 57.1 | 49.8 | 7.4 | +20.47 | 9.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 145-109 | 57.1 | 49.8 | 7.3 | +24.36 | 9.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 80-63 | 55.9 | 49.8 | 6.2 | +10.8 | 7.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-7 | 61.1 | 49.8 | 11.3 | +2.94 | 16.3 |  |  | keep collecting (18/30) |
| pin_rlm+pin_value | total | 49-32 | 60.5 | 49.8 | 10.7 | +12.4 | 15.3 |  |  | no edge shown yet |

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
| rlm_quiet | both | 76-99 | 43.4 | 36.4 | 7.0 | +23.98 | 13.7 | 0.35 | 41.7 | no edge shown yet |
| pin_move | both | 27-43 | 38.6 | 50.0 | -11.4 | -17.65 | -25.2 | 0.33 | 47.1 | DROP: below break-even |
| money_delta | both | 14-16 | 46.7 | 39.5 | 7.2 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1527-1371 | 52.7 | 50.3 | 2.4 | -69.09 | -2.4 | 0.08 | 39.1 | no edge shown yet |
| rlm_ratio | both | 51-43 | 54.3 | 36.9 | 17.3 | +45.01 | 47.9 | 0.41 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 299-194 | 60.6 | 59.0 | 1.7 | -20.92 | -4.2 | -0.18 | 38.1 | no edge shown yet |
| sharp_gap | both | 246-211 | 53.8 | 49.2 | 4.6 | +15.12 | 3.3 | 0.14 | 42.0 | no edge shown yet |
| money_moving | both | 174-157 | 52.6 | 50.3 | 2.3 | +9.72 | 2.9 | 0.32 | 44.4 | no edge shown yet |
| pin_value | both | 61-66 | 48.0 | 49.9 | -1.8 | -11.65 | -9.2 | 0.13 | 37.8 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.1 | -31.1 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 754-765 | 49.6 | 51.3 | -1.6 | -116.97 | -7.7 | 0.46 | 46.5 | DROP: below break-even |
| consensus_gap+follow_move | both | 108-80 | 57.4 | 54.5 | 2.9 | +7.2 | 3.8 | 0.87 | 54.8 | no edge shown yet |
| consensus_gap+money_level | both | 71-49 | 59.2 | 64.8 | -5.6 | -14.59 | -12.2 | -0.07 | 39.2 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-29 | 49.1 | 53.5 | -4.4 | -3.48 | -6.1 | 0.92 | 54.4 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-55 | 46.1 | 53.1 | -7.0 | -20.59 | -20.2 | 0.31 | 42.2 | DROP: below break-even |
| money_level+money_moving | both | 103-70 | 59.5 | 56.9 | 2.6 | -1.36 | -0.8 | 0.24 | 48.0 | no edge shown yet |
| money_level+sharp_gap | both | 169-105 | 61.7 | 56.5 | 5.2 | -0.36 | -0.1 | -0.03 | 40.5 | no edge shown yet |
| money_moving+sharp_gap | both | 106-92 | 53.5 | 48.0 | 5.5 | +27.82 | 14.0 | 0.43 | 48.5 | no edge shown yet |
| follow_move+money_level | both | 147-61 | 70.7 | 59.6 | 11.1 | +18.52 | 8.9 | 0.12 | 43.8 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.5 | 7.6 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 88-63 | 58.3 | 49.7 | 8.6 | +35.8 | 23.7 | 0.65 | 51.0 | no edge shown yet |
| follow_move+sharp_gap | both | 129-79 | 62.0 | 48.6 | 13.4 | +49.7 | 23.9 | 0.39 | 46.2 | !! CHECK: follow_move+sharp_gap early both all sits +13.4 pts from its base (48.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.4 | -3.9 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.1 | 5.7 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.1 | 6.4 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 49.9 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 76-99 | 43.4 | 36.4 | 7.0 | +23.98 | 13.7 | 0.35 | 41.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 37.7 | 9.8 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-38 | 51.3 | 36.6 | 14.7 | +33.8 | 43.3 | 0.13 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 51-43 | 54.3 | 36.9 | 17.3 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-28 | 54.8 | 35.3 | 19.6 | +38.13 | 61.5 | 0.03 | 43.5 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 51-43 | 54.3 | 36.9 | 17.3 | +45.01 | 47.9 | 0.41 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 26-19 | 57.8 | 36.3 | 21.5 | +39.29 | 87.3 | 0.86 | 55.6 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-18 | 43.8 | 48.5 | -4.8 | -4.23 | -13.2 | 0.23 | 46.9 | no edge shown yet |
| consensus_gap+pin_value | both | 23-25 | 47.9 | 48.7 | -0.8 | -4.94 | -10.3 | 0.36 | 39.6 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.3 | 23.7 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.3 | 40.4 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.2 | -27.2 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.4 | -9.1 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.4 | 24.3 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-10 | 33.3 | 49.9 | -16.5 | -5.49 | -36.6 | 0.53 | 46.7 | keep collecting (15/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-9 | 55.0 | 51.0 | 4.0 | +0.92 | 4.6 | 0.64 | 40.0 | keep collecting (20/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-15 | 46.4 | 38.7 | 7.7 | +3.16 | 11.3 | 1.39 | 75.0 | keep collecting (28/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.5 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.2 | 6.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.5 | -27.8 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.2 | 5.8 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.5 | 10.0 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-5 | 58.3 | 52.2 | 6.1 | +1.37 | 11.4 | 1.14 | 66.7 | keep collecting (12/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-4 | 20.0 | 41.2 | -21.2 | -3.09 | -61.8 | -0.98 | 40.0 | keep collecting (5/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.8 | 48.2 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 39-75 | 34.2 | 29.2 | 5.0 | +13.91 | 12.2 | 0.28 | 38.6 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-23 | 59.6 | 50.0 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | no edge shown yet |
| pin_move | moneyline | 7-13 | 35.0 | 50.0 | -15.0 | -5.96 | -29.8 | 0.49 | 60.0 | keep collecting (20/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.2 | 1.4 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 50.0 | 7.1 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 578-464 | 55.5 | 50.7 | 4.7 | -37.77 | -3.6 | 0.06 | 42.7 | no edge shown yet |
| follow_move | spread | 412-419 | 49.6 | 50.2 | -0.6 | -34.2 | -4.1 | -0.05 | 29.8 | no edge shown yet |
| follow_move | total | 537-488 | 52.4 | 50.0 | 2.4 | +2.89 | 0.3 | 0.22 | 43.0 | no edge shown yet |
| rlm_ratio | moneyline | 26-32 | 44.8 | 28.8 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 24-9 | 72.7 | 50.0 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 185-78 | 70.3 | 66.9 | 3.4 | -8.28 | -3.1 | -0.25 | 39.9 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.3 | -5.8 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 104-103 | 50.2 | 50.0 | 0.2 | -8.83 | -4.3 | -0.16 | 35.3 | no edge shown yet |
| sharp_gap | moneyline | 127-114 | 52.7 | 48.6 | 4.1 | +3.76 | 1.6 | -0.04 | 41.9 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.2 | -8.3 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 110-84 | 56.7 | 50.0 | 6.7 | +16.26 | 8.4 | 0.29 | 40.7 | no edge shown yet |
| money_moving | moneyline | 89-77 | 53.6 | 50.5 | 3.1 | +12.23 | 7.4 | 0.24 | 45.2 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.4 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 77-70 | 52.4 | 50.0 | 2.4 | +0.17 | 0.1 | 0.34 | 42.2 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.4 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-27 | 55.7 | 50.0 | 5.7 | +3.57 | 5.9 | 0.0 | 39.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.8 | -18.5 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 334-382 | 46.6 | 53.0 | -6.3 | -105.78 | -14.8 | 0.43 | 47.3 | DROP: below break-even |
| consensus_gap | spread | 187-156 | 54.5 | 49.4 | 5.1 | +6.16 | 1.8 | 0.29 | 39.4 | no edge shown yet |
| consensus_gap | total | 233-227 | 50.7 | 50.0 | 0.7 | -17.35 | -3.8 | 0.63 | 50.4 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 60-42 | 58.8 | 58.5 | 0.3 | +1.9 | 1.9 | 0.76 | 52.9 | no edge shown yet |
| follow_move+money_level | moneyline | 95-23 | 80.5 | 67.0 | 13.5 | +9.24 | 7.8 | -0.08 | 39.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 68.9 | -4.0 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.3 | -4.0 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 39-75 | 34.2 | 29.2 | 5.0 | +13.91 | 12.2 | 0.28 | 38.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-32 | 44.8 | 28.8 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 69-43 | 61.6 | 47.6 | 14.1 | +30.83 | 27.5 | 0.13 | 41.1 | no edge shown yet |
| money_level+money_moving | moneyline | 58-25 | 69.9 | 64.6 | 5.3 | +2.72 | 3.3 | 0.22 | 47.0 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-24 | 42.9 | 28.3 | 14.6 | +27.5 | 65.5 | -0.12 | 40.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.1 | 11.4 | +23.54 | 49.0 | -0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-32 | 44.8 | 28.8 | 16.1 | +33.03 | 56.9 | 0.2 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 51-33 | 60.7 | 49.5 | 11.3 | +31.85 | 37.9 | 0.48 | 45.2 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 30.8 | 8.7 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-13 | 55.2 | 28.8 | 26.4 | +36.11 | 124.5 | 0.78 | 51.7 | keep collecting (29/30) |
| money_moving+sharp_gap | moneyline | 51-48 | 51.5 | 46.1 | 5.4 | +21.74 | 22.0 | 0.32 | 48.5 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.2 | -6.8 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 100-45 | 69.0 | 62.4 | 6.5 | -2.95 | -2.0 | -0.2 | 40.0 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.6 | -13.6 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 32.9 | 17.1 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.2 | 32.8 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.2 | -27.2 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.6 | -14.6 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-5 | 37.5 | 44.3 | -6.8 | -1.35 | -16.9 | -0.32 | 50.0 | keep collecting (8/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-8 | 50.0 | 30.0 | 20.0 | +5.53 | 34.5 | 1.05 | 62.5 | keep collecting (16/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.2 | 6.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.2 | -11.7 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.2 | 22.8 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.2 | 1.4 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.2 | 15.7 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.2 | 29.9 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.2 | 3.6 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.2 | 6.1 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-2 | 0.0 | 27.2 | -27.2 | -2.0 | -100.0 | -1.95 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.6 | -29.6 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.3 | -3.1 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.4 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.2 | -3.7 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.2 | -12.8 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.0 | -7.9 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 6-14 | 30.0 | 49.3 | -19.3 | -8.66 | -43.3 | 0.55 | 40.0 | keep collecting (20/30) |
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 49.0 | -4.5 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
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
| consensus_gap+money_level | total | 9-13 | 40.9 | 50.0 | -9.1 | -5.01 | -22.8 | 0.09 | 22.7 | keep collecting (22/30) |
| consensus_gap+money_moving | total | 7-9 | 43.8 | 50.0 | -6.2 | -2.67 | -16.7 | 1.06 | 56.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | total | 9-13 | 40.9 | 50.0 | -9.1 | -4.85 | -22.1 | 0.36 | 36.4 | keep collecting (22/30) |
| money_level+money_moving | total | 41-38 | 51.9 | 50.0 | 1.9 | -0.75 | -0.9 | 0.1 | 45.6 | no edge shown yet |
| money_level+sharp_gap | total | 62-50 | 55.4 | 50.0 | 5.4 | +6.23 | 5.6 | 0.06 | 40.2 | no edge shown yet |
| money_moving+sharp_gap | total | 50-36 | 58.1 | 50.0 | 8.1 | +9.5 | 11.0 | 0.47 | 45.3 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.0 | -21.4 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.0 | 9.7 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 33-25 | 56.9 | 50.0 | 6.9 | +5.23 | 9.0 | 0.84 | 58.6 | no edge shown yet |
| follow_move+sharp_gap | total | 55-30 | 64.7 | 50.0 | 14.7 | +20.33 | 23.9 | 0.69 | 52.9 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 50.0 | 3.8 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 50.0 | 10.0 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-23 | 59.6 | 50.0 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.0 | 11.1 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 50.0 | 21.4 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-12 | 53.8 | 50.0 | 3.8 | +0.54 | 2.1 | 0.5 | 46.2 | keep collecting (26/30) |
| consensus_gap+follow_move | total | 42-24 | 63.6 | 50.0 | 13.6 | +13.96 | 21.1 | 1.15 | 62.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.7 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 24-9 | 72.7 | 50.0 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-5 | 64.3 | 50.0 | 14.3 | +3.06 | 21.9 | 0.79 | 42.9 | keep collecting (14/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 50.0 | 0.0 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.4 | -5.0 | 1.12 | 50.0 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | total | 24-9 | 72.7 | 50.0 | 22.7 | +13.07 | 39.6 | 0.73 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 9-5 | 64.3 | 50.0 | 14.3 | +3.27 | 23.3 | 0.93 | 64.3 | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 50.0 | 50.0 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 50.0 | 28.9 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.0 | -21.4 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.2 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-2 | 77.8 | 50.0 | 27.8 | +4.37 | 48.5 | 1.11 | 55.6 | keep collecting (9/30) |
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
| rlm_quiet | both | 754-1060 | 41.6 | 41.1 | 0.4 | -107.65 | -5.9 |  |  | no edge shown yet |
| pin_move | both | 1645-1608 | 50.6 | 49.5 | 1.0 | -26.8 | -0.8 |  |  | no edge shown yet |
| money_delta | both | 968-1218 | 44.3 | 43.7 | 0.6 | -99.88 | -4.6 |  |  | no edge shown yet |
| pin_rlm | both | 429-533 | 44.6 | 41.0 | 3.6 | +32.31 | 3.4 |  |  | no edge shown yet |
| follow_move | both | 2652-2483 | 51.6 | 50.4 | 1.2 | -208.69 | -4.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 606-756 | 44.5 | 42.5 | 2.0 | -23.79 | -1.7 |  |  | no edge shown yet |
| money_level | both | 3417-2595 | 56.8 | 55.8 | 1.1 | -273.4 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | both | 2730-3036 | 47.3 | 48.0 | -0.6 | -408.54 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 2736-3034 | 47.4 | 48.2 | -0.8 | -417.74 | -7.2 |  |  | DROP: below break-even |
| pin_value | both | 1139-1080 | 51.3 | 48.7 | 2.6 | +21.58 | 1.0 |  |  | no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 51.1 | -11.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| consensus_gap | both | 982-999 | 49.6 | 51.2 | -1.6 | -166.21 | -8.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 346-287 | 54.7 | 53.5 | 1.2 | -23.11 | -3.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 423-505 | 45.6 | 48.8 | -3.2 | -68.73 | -7.4 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 251-214 | 54.0 | 52.5 | 1.5 | +13.77 | 3.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 49-79 | 38.3 | 38.3 | 0.0 | -3.03 | -2.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 335-325 | 50.8 | 47.2 | 3.6 | +26.54 | 4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 59-79 | 42.8 | 39.3 | 3.5 | -3.57 | -2.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 419-510 | 45.1 | 48.2 | -3.1 | -70.26 | -7.6 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1369-1450 | 48.6 | 48.5 | 0.0 | -149.77 | -5.3 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1199-1156 | 50.9 | 49.5 | 1.4 | -10.82 | -0.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 347-384 | 47.5 | 42.1 | 5.4 | +48.19 | 6.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | both | 414-341 | 54.8 | 49.4 | 5.4 | +39.09 | 5.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 606-756 | 44.5 | 42.5 | 2.0 | -23.79 | -1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1377-1458 | 48.6 | 48.4 | 0.2 | -147.18 | -5.2 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 906-964 | 48.4 | 48.0 | 0.4 | -25.01 | -1.3 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 419-517 | 44.8 | 41.0 | 3.8 | +38.23 | 4.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 522-536 | 49.3 | 48.1 | 1.3 | -12.62 | -1.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 591-734 | 44.6 | 42.6 | 2.0 | -17.32 | -1.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2641-2945 | 47.3 | 48.0 | -0.7 | -387.16 | -6.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 406-426 | 48.8 | 43.0 | 5.8 | +85.51 | 10.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 532-480 | 52.6 | 49.5 | 3.0 | +6.3 | 0.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 358-361 | 49.8 | 43.7 | 6.1 | +70.53 | 9.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+sharp_gap | both | 907-973 | 48.2 | 47.9 | 0.3 | -29.98 | -1.6 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 115-109 | 51.3 | 45.9 | 5.5 | +14.16 | 6.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | both | 347-384 | 47.5 | 42.1 | 5.4 | +48.19 | 6.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+sharp_gap | both | 429-533 | 44.6 | 41.0 | 3.6 | +32.31 | 3.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 106-84 | 55.8 | 48.0 | 7.8 | +13.18 | 6.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 526-545 | 49.1 | 48.1 | 1.0 | -18.11 | -1.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 606-756 | 44.5 | 42.5 | 2.0 | -23.79 | -1.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 470-571 | 45.1 | 44.2 | 0.9 | -50.95 | -4.9 |  |  | no edge shown yet |
| money_level+money_moving | both | 1802-1586 | 53.2 | 53.1 | 0.1 | -197.77 | -5.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1789-1576 | 53.2 | 53.0 | 0.2 | -190.88 | -5.7 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1537-1103 | 58.2 | 56.5 | 1.7 | -97.05 | -3.7 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 210-201 | 51.1 | 47.4 | 3.7 | -1.96 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 657-432 | 60.3 | 60.3 | -0.0 | -42.35 | -3.9 |  |  | DROP: below break-even |
| money_level+pin_move | both | 878-774 | 53.1 | 53.5 | -0.3 | -65.27 | -4.0 |  |  | DROP: below break-even |
| money_level+pin_value | both | 579-529 | 52.3 | 50.1 | 2.2 | -23.94 | -2.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 56-113 | 33.1 | 37.4 | -4.3 | -38.85 | -23.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 754-1060 | 41.6 | 41.1 | 0.4 | -107.65 | -5.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 415-594 | 41.1 | 40.8 | 0.3 | -43.1 | -4.3 |  |  | no edge shown yet |
| money_delta+money_moving | both | 709-984 | 41.9 | 42.4 | -0.5 | -107.23 | -6.3 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 111-173 | 39.1 | 38.4 | 0.6 | -3.94 | -1.4 |  |  | no edge shown yet |
| money_delta+money_level | both | 270-292 | 48.0 | 47.2 | 0.9 | -23.67 | -4.2 |  |  | no edge shown yet |
| money_delta+pin_value | both | 204-188 | 52.0 | 47.0 | 5.1 | +21.41 | 5.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 703-973 | 41.9 | 42.4 | -0.4 | -101.95 | -6.1 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 338-500 | 40.3 | 39.5 | 0.8 | -21.47 | -2.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 407-583 | 41.1 | 40.8 | 0.3 | -38.65 | -3.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 238-343 | 41.0 | 40.7 | 0.2 | -40.55 | -7.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 377-440 | 46.1 | 42.5 | 3.7 | +34.21 | 4.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 198-262 | 43.0 | 39.1 | 4.0 | +27.49 | 6.0 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| book_lag+sharp_gap | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_delta+pin_move | both | 340-380 | 47.2 | 45.2 | 2.1 | +2.52 | 0.4 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 135-110 | 55.1 | 46.6 | 8.5 | +19.17 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 228-303 | 42.9 | 40.7 | 2.2 | -8.59 | -1.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 316-402 | 44.0 | 42.5 | 1.5 | -25.42 | -3.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 104-110 | 48.6 | 47.8 | 0.8 | -3.66 | -1.7 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 220-524 | 29.6 | 27.9 | 1.6 | -65.27 | -8.8 |  |  | no edge shown yet |
| rlm_quiet | spread | 181-177 | 50.6 | 50.9 | -0.3 | -8.82 | -2.5 |  |  | no edge shown yet |
| rlm_quiet | total | 353-359 | 49.6 | 50.0 | -0.4 | -33.56 | -4.7 |  |  | no edge shown yet |
| pin_move | moneyline | 376-389 | 49.2 | 47.6 | 1.5 | +36.39 | 4.8 |  |  | no edge shown yet |
| pin_move | spread | 616-617 | 50.0 | 50.2 | -0.2 | -55.49 | -4.5 |  |  | DROP: below break-even |
| pin_move | total | 653-602 | 52.0 | 50.0 | 2.0 | -7.7 | -0.6 |  |  | no edge shown yet |
| money_delta | moneyline | 193-481 | 28.6 | 29.0 | -0.3 | -70.18 | -10.4 |  |  | DROP: below break-even |
| money_delta | spread | 345-346 | 49.9 | 50.6 | -0.7 | -32.52 | -4.7 |  |  | no edge shown yet |
| money_delta | total | 430-391 | 52.4 | 50.0 | 2.4 | +2.83 | 0.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 120-292 | 29.1 | 28.7 | 0.4 | -9.56 | -2.3 |  |  | no edge shown yet |
| pin_rlm | spread | 87-66 | 56.9 | 50.5 | 6.3 | +12.98 | 8.5 |  |  | no edge shown yet |
| pin_rlm | total | 222-175 | 55.9 | 50.0 | 5.9 | +28.88 | 7.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | moneyline | 933-818 | 53.3 | 51.2 | 2.1 | -113.74 | -6.5 |  |  | DROP: below break-even |
| follow_move | spread | 772-766 | 50.2 | 50.0 | 0.1 | -59.13 | -3.8 |  |  | DROP: below break-even |
| follow_move | total | 947-899 | 51.3 | 50.0 | 1.3 | -35.83 | -1.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 145-348 | 29.4 | 29.0 | 0.4 | -37.84 | -7.7 |  |  | no edge shown yet |
| rlm_ratio | spread | 119-116 | 50.6 | 50.4 | 0.2 | -7.76 | -3.3 |  |  | no edge shown yet |
| rlm_ratio | total | 342-292 | 53.9 | 50.0 | 3.9 | +21.82 | 3.4 |  |  | no edge shown yet |
| money_level | moneyline | 1349-554 | 70.9 | 68.7 | 2.2 | -96.18 | -5.1 |  |  | DROP: below break-even |
| money_level | spread | 997-975 | 50.6 | 49.5 | 1.0 | -76.78 | -3.9 |  |  | DROP: below break-even |
| money_level | total | 1071-1066 | 50.1 | 50.0 | 0.1 | -100.44 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 744-1020 | 42.2 | 43.7 | -1.5 | -194.23 | -11.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 972-972 | 50.0 | 49.8 | 0.2 | -94.54 | -4.9 |  |  | DROP: below break-even |
| sharp_gap | total | 1014-1044 | 49.3 | 50.0 | -0.7 | -119.77 | -5.8 |  |  | DROP: below break-even |
| money_moving | moneyline | 757-1000 | 43.1 | 44.3 | -1.2 | -178.74 | -10.2 |  |  | DROP: below break-even |
| money_moving | spread | 973-971 | 50.1 | 49.8 | 0.3 | -92.72 | -4.8 |  |  | DROP: below break-even |
| money_moving | total | 1006-1063 | 48.6 | 50.0 | -1.4 | -146.27 | -7.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 47-127 | 27.0 | 34.3 | -7.3 | +8.67 | 5.0 |  |  | no edge shown yet |
| pin_value | spread | 506-452 | 52.8 | 49.9 | 2.9 | -11.94 | -1.2 |  |  | no edge shown yet |
| pin_value | total | 586-501 | 53.9 | 50.0 | 3.9 | +24.85 | 2.3 |  |  | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.8 | -18.5 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 495-569 | 46.5 | 52.4 | -5.8 | -162.88 | -15.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 205-183 | 52.8 | 49.5 | 3.3 | -7.33 | -1.9 |  |  | no edge shown yet |
| consensus_gap | total | 282-247 | 53.3 | 50.0 | 3.3 | +4.0 | 0.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 518-289 | 64.2 | 63.9 | 0.3 | -59.48 | -7.4 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 503-287 | 63.7 | 63.5 | 0.2 | -62.6 | -7.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 702-966 | 42.1 | 43.5 | -1.5 | -166.89 | -10.0 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 169-159 | 51.5 | 57.0 | -5.4 | -50.4 | -15.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 15-85 | 15.0 | 28.6 | -13.6 | -47.39 | -47.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 220-524 | 29.6 | 27.9 | 1.6 | -65.27 | -8.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 393-181 | 68.5 | 69.9 | -1.5 | -21.65 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 189-292 | 39.3 | 48.0 | -8.7 | -61.0 | -12.7 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 651-248 | 72.4 | 69.4 | 3.1 | -44.73 | -5.0 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 369-450 | 45.1 | 45.1 | -0.0 | -60.37 | -7.4 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 170-442 | 27.8 | 28.7 | -0.9 | -56.27 | -9.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 169-438 | 27.8 | 28.6 | -0.8 | -53.42 | -8.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 183-298 | 38.0 | 46.8 | -8.8 | -65.29 | -13.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 365-452 | 44.7 | 44.6 | 0.1 | -63.03 | -7.7 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 116-300 | 27.9 | 27.9 | 0.0 | -23.25 | -5.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 119-303 | 28.2 | 27.7 | 0.5 | -24.31 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 101-80 | 55.8 | 56.7 | -0.9 | +16.26 | 9.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 19-55 | 25.7 | 29.7 | -4.0 | -5.57 | -7.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 13-58 | 18.3 | 29.1 | -10.8 | -23.24 | -32.7 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 303-295 | 50.7 | 47.9 | 2.7 | +32.08 | 5.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 96-185 | 34.2 | 29.1 | 5.0 | +16.91 | 6.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 145-348 | 29.4 | 29.0 | 0.4 | -37.84 | -7.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 165-237 | 41.0 | 40.8 | 0.2 | +28.97 | 7.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 118-281 | 29.6 | 28.7 | 0.9 | -1.26 | -0.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 142-334 | 29.8 | 29.1 | 0.7 | -28.26 | -5.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 97-185 | 34.4 | 29.0 | 5.4 | +43.65 | 15.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 112-175 | 39.0 | 28.0 | 11.0 | +54.41 | 19.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 82-141 | 36.8 | 29.4 | 7.3 | +37.78 | 16.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 162-245 | 39.8 | 40.3 | -0.5 | +21.23 | 5.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 73-155 | 32.0 | 27.8 | 4.2 | +19.47 | 8.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 96-185 | 34.2 | 29.1 | 5.0 | +16.91 | 6.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 120-292 | 29.1 | 28.7 | 0.4 | -9.56 | -2.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 109-286 | 27.6 | 27.7 | -0.1 | -18.31 | -4.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 145-348 | 29.4 | 29.0 | 0.4 | -37.84 | -7.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 32-125 | 20.4 | 28.9 | -8.6 | -25.6 | -16.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | moneyline | 29-75 | 27.9 | 33.3 | -5.5 | +9.37 | 9.0 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 59-125 | 32.1 | 30.2 | 1.9 | +1.0 | 0.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 65-175 | 27.1 | 29.3 | -2.2 | -29.64 | -12.3 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 10-46 | 17.9 | 27.2 | -9.3 | -9.6 | -17.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 25-78 | 24.3 | 31.6 | -7.4 | +6.63 | 6.4 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 16-30 | 34.8 | 39.1 | -4.3 | -2.34 | -5.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 9-33 | 21.4 | 27.2 | -5.8 | -5.09 | -12.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 25-82 | 23.4 | 32.3 | -8.9 | +2.63 | 2.5 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 100-220 | 31.2 | 30.6 | 0.6 | -38.54 | -12.0 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 38-62 | 38.0 | 33.6 | 4.4 | -3.92 | -3.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 79-192 | 29.2 | 29.9 | -0.7 | -31.93 | -11.8 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 208-130 | 61.5 | 67.3 | -5.7 | -26.42 | -7.8 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-32 | 41.8 | 34.7 | 7.2 | -4.99 | -9.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 30-47 | 39.0 | 36.1 | 2.9 | -11.56 | -15.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 78-177 | 30.6 | 28.4 | 2.1 | -22.0 | -8.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.4 | -18.5 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 9-24 | 27.3 | 38.3 | -11.0 | -4.34 | -13.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | moneyline | 6-16 | 27.3 | 27.2 | 0.1 | +1.64 | 7.5 |  |  | keep collecting (22/30) |
| pin_value+rlm_ratio | moneyline | 4-13 | 23.5 | 27.2 | -3.7 | -7.28 | -42.8 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | spread | 64-48 | 57.1 | 49.3 | 7.8 | +6.94 | 6.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 100-97 | 50.8 | 49.4 | 1.4 | -11.23 | -5.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 65-65 | 50.0 | 49.7 | 0.3 | -9.01 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 145-114 | 56.0 | 49.6 | 6.4 | +10.19 | 3.9 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 100-98 | 50.5 | 49.4 | 1.1 | -12.29 | -6.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 413-403 | 50.6 | 49.9 | 0.8 | -27.45 | -3.4 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 405-397 | 50.5 | 50.2 | 0.3 | -26.31 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 66-52 | 55.9 | 50.6 | 5.4 | +8.06 | 6.8 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 158-121 | 56.6 | 49.8 | 6.8 | +17.38 | 6.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 119-116 | 50.6 | 50.4 | 0.2 | -7.76 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 411-405 | 50.4 | 49.9 | 0.5 | -31.09 | -3.8 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 338-333 | 50.4 | 50.0 | 0.4 | -27.02 | -4.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 85-66 | 56.3 | 50.5 | 5.8 | +11.15 | 7.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 240-228 | 51.3 | 49.7 | 1.6 | -20.34 | -4.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 117-115 | 50.4 | 50.4 | 0.1 | -8.7 | -3.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 960-959 | 50.0 | 49.8 | 0.3 | -92.51 | -4.8 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 87-66 | 56.9 | 50.5 | 6.3 | +12.98 | 8.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 229-214 | 51.7 | 50.1 | 1.6 | -13.23 | -3.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 78-66 | 54.2 | 50.5 | 3.7 | +4.85 | 3.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 339-333 | 50.4 | 50.0 | 0.4 | -26.11 | -3.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 29-23 | 55.8 | 50.6 | 5.2 | +2.46 | 4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 66-52 | 55.9 | 50.6 | 5.4 | +8.06 | 6.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 87-66 | 56.9 | 50.5 | 6.3 | +12.98 | 8.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 24-18 | 57.1 | 50.3 | 6.8 | +2.91 | 6.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 241-229 | 51.3 | 49.7 | 1.6 | -20.57 | -4.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 119-116 | 50.6 | 50.4 | 0.2 | -7.76 | -3.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 390-383 | 50.5 | 49.6 | 0.9 | -28.58 | -3.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 66-68 | 49.3 | 50.1 | -0.9 | -8.13 | -6.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 747-735 | 50.4 | 49.5 | 0.9 | -61.62 | -4.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 109-98 | 52.7 | 49.1 | 3.5 | -4.51 | -2.2 |  |  | no edge shown yet |
| money_level+money_moving | spread | 743-729 | 50.5 | 49.5 | 0.9 | -59.23 | -4.0 |  |  | DROP: below break-even |
| money_level+pin_move | spread | 315-316 | 49.9 | 49.8 | 0.1 | -31.27 | -5.0 |  |  | no edge shown yet |
| money_level+pin_value | spread | 250-231 | 52.0 | 49.4 | 2.5 | -15.06 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 27-25 | 51.9 | 50.4 | 1.5 | -1.79 | -3.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 130-135 | 49.1 | 50.6 | -1.6 | -16.19 | -6.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 111-115 | 49.1 | 50.2 | -1.1 | -14.88 | -6.6 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 211-225 | 48.4 | 50.5 | -2.1 | -34.39 | -7.9 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 87-68 | 56.1 | 50.5 | 5.6 | +8.22 | 5.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 206-221 | 48.2 | 50.4 | -2.2 | -34.97 | -8.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 181-177 | 50.6 | 50.9 | -0.3 | -8.82 | -2.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 38-25 | 60.3 | 50.9 | 9.4 | +9.75 | 15.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 65-56 | 53.7 | 50.9 | 2.8 | +3.53 | 2.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 47-31 | 60.3 | 50.2 | 10.1 | +11.55 | 14.8 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 105-111 | 48.6 | 50.8 | -2.2 | -15.52 | -7.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 49-62 | 44.1 | 50.5 | -6.3 | -17.85 | -16.1 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 41-38 | 51.9 | 50.7 | 1.2 | -0.94 | -1.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 55-55 | 50.0 | 51.0 | -1.0 | -4.23 | -3.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 68-55 | 55.3 | 50.9 | 4.4 | +7.26 | 5.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 94-95 | 49.7 | 51.0 | -1.2 | -7.78 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 23-14 | 62.2 | 51.1 | 11.0 | +7.08 | 19.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 10-10 | 50.0 | 50.9 | -0.9 | -1.41 | -7.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.7 | -4.7 | -6.74 | -13.5 |  |  | no edge shown yet |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_delta | total | 240-216 | 52.6 | 50.0 | 2.6 | +3.78 | 0.8 |  |  | no edge shown yet |
| money_level+money_moving | total | 541-568 | 48.8 | 50.0 | -1.2 | -79.06 | -7.1 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 539-554 | 49.3 | 50.0 | -0.7 | -66.65 | -6.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 979-1020 | 49.0 | 50.0 | -1.0 | -127.76 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 155-153 | 50.3 | 50.0 | 0.3 | -16.18 | -5.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 85-69 | 55.2 | 50.0 | 5.2 | +6.52 | 4.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 161-136 | 54.2 | 50.0 | 4.2 | +6.98 | 2.3 |  |  | no edge shown yet |
| follow_move+money_moving | total | 587-597 | 49.6 | 50.0 | -0.4 | -61.95 | -5.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 601-601 | 50.0 | 50.0 | 0.0 | -53.06 | -4.4 |  |  | DROP: below break-even |
| money_level+pin_move | total | 355-328 | 52.0 | 50.0 | 2.0 | -7.57 | -1.1 |  |  | no edge shown yet |
| money_level+pin_value | total | 316-282 | 52.8 | 50.0 | 2.8 | -0.5 | -0.1 |  |  | no edge shown yet |
| pin_move+pin_value | total | 287-236 | 54.9 | 50.0 | 4.9 | +21.88 | 4.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 353-359 | 49.6 | 50.0 | -0.4 | -33.56 | -4.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 403-394 | 50.6 | 50.0 | 0.6 | -26.97 | -3.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 231-235 | 49.6 | 50.0 | -0.4 | -22.31 | -4.8 |  |  | no edge shown yet |
| money_delta+money_moving | total | 328-317 | 50.9 | 50.0 | 0.9 | -16.56 | -2.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 496-472 | 51.2 | 50.0 | 1.2 | -23.75 | -2.5 |  |  | no edge shown yet |
| follow_move+pin_value | total | 247-196 | 55.8 | 50.0 | 5.8 | +26.05 | 5.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 257-230 | 52.8 | 50.0 | 2.8 | +1.1 | 0.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 260-234 | 52.6 | 50.0 | 2.6 | -0.17 | -0.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 134-116 | 53.6 | 50.0 | 3.6 | +3.5 | 1.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 136-114 | 54.4 | 50.0 | 4.4 | +7.33 | 2.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 113-80 | 58.5 | 50.0 | 8.5 | +20.36 | 10.5 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | total | 52-23 | 69.3 | 50.0 | 19.3 | +23.45 | 31.3 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 50.0 | 13.3 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 105-111 | 48.6 | 50.0 | -1.4 | -14.32 | -6.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 328-314 | 51.1 | 50.0 | 1.1 | -13.56 | -2.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 223-228 | 49.4 | 50.0 | -0.6 | -22.67 | -5.0 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 121-115 | 51.3 | 50.0 | 1.3 | -4.88 | -2.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 176-144 | 55.0 | 50.0 | 5.0 | +17.05 | 5.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 406-395 | 50.7 | 50.0 | 0.7 | -25.11 | -3.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 491-464 | 51.4 | 50.0 | 1.4 | -16.6 | -1.7 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 75-67 | 52.8 | 50.0 | 2.8 | +1.43 | 1.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-15 | 58.3 | 50.0 | 8.3 | +3.81 | 10.6 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 37-15 | 71.2 | 50.0 | 21.2 | +18.03 | 34.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 185-147 | 55.7 | 50.0 | 5.7 | +23.23 | 7.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 342-292 | 53.9 | 50.0 | 3.9 | +21.82 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 65-47 | 58.0 | 50.0 | 8.0 | +12.6 | 11.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 114-86 | 57.0 | 50.0 | 7.0 | +17.74 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 216-170 | 56.0 | 50.0 | 6.0 | +28.33 | 7.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_ratio | total | 332-285 | 53.8 | 50.0 | 3.8 | +19.65 | 3.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 222-175 | 55.9 | 50.0 | 5.9 | +28.88 | 7.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 198-154 | 56.2 | 50.0 | 6.2 | +27.9 | 7.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | total | 77-53 | 59.2 | 50.0 | 9.2 | +16.79 | 12.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 185-147 | 55.7 | 50.0 | 5.7 | +23.23 | 7.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 222-175 | 55.9 | 50.0 | 5.9 | +28.88 | 7.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 78-53 | 59.5 | 50.0 | 9.5 | +17.55 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 342-292 | 53.9 | 50.0 | 3.9 | +21.82 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 122-90 | 57.5 | 50.0 | 7.5 | +21.99 | 10.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | total | 188-148 | 56.0 | 50.0 | 6.0 | +24.35 | 7.2 |  |  | no edge shown yet |
| money_delta+pin_value | total | 107-74 | 59.1 | 50.0 | 9.1 | +22.79 | 12.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 171-170 | 50.1 | 50.0 | 0.1 | -12.42 | -3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 102-93 | 52.3 | 50.0 | 2.3 | +0.95 | 0.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 191-189 | 50.3 | 50.0 | 0.3 | -12.91 | -3.4 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 460-667 | 40.8 | -0.1 | -6.8 |  |
| rlm_quiet | close | 3k+ bets | 182-262 | 41.0 | -0.4 | -10.2 |  |
| rlm_quiet | close | <1k bets | 112-131 | 46.1 | 4.3 | 5.8 |  |
| rlm_quiet | close | pin $1-2k | 246-317 | 43.7 | 0.2 | -3.0 |  |
| rlm_quiet | close | pin $2k+ | 203-289 | 41.3 | 5.1 | -1.8 |  |
| rlm_quiet | close | pin limit <$1k | 126-115 | 52.3 | 2.5 | 3.5 |  |
| pin_move | close | 1-3k bets | 1038-972 | 51.6 | 2.4 | 1.5 |  |
| pin_move | close | 3k+ bets | 402-451 | 47.1 | -2.8 | -8.8 |  |
| pin_move | close | <1k bets | 205-182 | 53.0 | 3.0 | 5.7 |  |
| pin_move | close | pin $1-2k | 767-729 | 51.3 | 1.3 | 1.1 |  |
| pin_move | close | pin $2k+ | 608-633 | 49.0 | 0.1 | -4.4 |  |
| pin_move | close | pin limit <$1k | 270-246 | 52.3 | 2.4 | 2.2 |  |
| money_delta | close | 1-3k bets | 606-754 | 44.6 | 0.6 | -5.9 |  |
| money_delta | close | 3k+ bets | 250-315 | 44.2 | 1.0 | -3.2 |  |
| money_delta | close | <1k bets | 112-149 | 42.9 | -0.2 | -0.5 |  |
| money_delta | close | pin $1-2k | 348-372 | 48.3 | 2.8 | 2.0 |  |
| money_delta | close | pin $2k+ | 255-368 | 40.9 | 0.8 | -8.4 |  |
| money_delta | close | pin limit <$1k | 145-128 | 53.1 | 3.2 | 3.4 |  |
| pin_rlm | close | 1-3k bets | 269-327 | 45.1 | 4.3 | 5.5 |  |
| pin_rlm | close | 3k+ bets | 101-150 | 40.2 | -0.8 | -10.9 |  |
| pin_rlm | close | <1k bets | 59-56 | 51.3 | 9.8 | 23.4 |  |
| pin_rlm | close | pin $1-2k | 195-221 | 46.9 | 3.5 | 8.1 |  |
| pin_rlm | close | pin $2k+ | 133-239 | 35.8 | 1.4 | -10.0 |  |
| pin_rlm | close | pin limit <$1k | 101-73 | 58.0 | 8.6 | 20.6 |  |
| follow_move | close | 1-3k bets | 1668-1543 | 51.9 | 1.9 | -3.3 |  |
| follow_move | close | 3k+ bets | 598-618 | 49.2 | -1.6 | -8.1 |  |
| follow_move | close | <1k bets | 386-319 | 54.8 | 3.3 | -0.2 |  |
| follow_move | close | pin $1-2k | 848-847 | 50.0 | -0.0 | -4.3 |  |
| follow_move | close | pin $2k+ | 741-660 | 52.9 | 2.5 | -1.4 |  |
| follow_move | close | pin limit <$1k | 321-297 | 51.9 | 1.9 | 0.1 |  |
| rlm_ratio | close | 1-3k bets | 385-489 | 44.1 | 1.5 | -2.3 |  |
| rlm_ratio | close | 3k+ bets | 135-185 | 42.2 | -0.1 | -9.0 |  |
| rlm_ratio | close | <1k bets | 86-82 | 51.2 | 8.6 | 14.7 |  |
| rlm_ratio | close | pin $1-2k | 230-243 | 48.6 | 4.1 | 6.4 |  |
| rlm_ratio | close | pin $2k+ | 130-202 | 39.2 | 3.0 | -8.1 |  |
| rlm_ratio | close | pin limit <$1k | 119-96 | 55.3 | 5.7 | 9.8 |  |
| money_level | close | 1-3k bets | 2164-1585 | 57.7 | 1.9 | -3.4 |  |
| money_level | close | 3k+ bets | 786-656 | 54.5 | -0.9 | -5.6 |  |
| money_level | close | <1k bets | 467-349 | 57.2 | 0.9 | -7.4 |  |
| money_level | close | pin $1-2k | 1007-920 | 52.3 | -1.6 | -7.6 |  |
| money_level | close | pin $2k+ | 957-715 | 57.2 | -0.9 | -5.3 |  |
| money_level | close | pin limit <$1k | 361-353 | 50.6 | 0.3 | -4.2 |  |
| sharp_gap | close | 1-3k bets | 1709-1885 | 47.6 | -0.5 | -7.3 |  |
| sharp_gap | close | 3k+ bets | 636-765 | 45.4 | -2.1 | -8.2 |  |
| sharp_gap | close | <1k bets | 385-382 | 50.2 | 1.5 | -3.6 |  |
| sharp_gap | close | pin $1-2k | 872-978 | 47.1 | -1.0 | -5.2 |  |
| sharp_gap | close | pin $2k+ | 724-890 | 44.9 | -1.3 | -7.9 |  |
| sharp_gap | close | pin limit <$1k | 349-335 | 51.0 | 1.2 | -0.1 |  |
| money_moving | close | 1-3k bets | 1716-1885 | 47.7 | -0.5 | -7.4 |  |
| money_moving | close | 3k+ bets | 643-763 | 45.7 | -2.3 | -8.8 |  |
| money_moving | close | <1k bets | 377-382 | 49.7 | 1.2 | -3.3 |  |
| money_moving | close | pin $1-2k | 876-979 | 47.2 | -1.2 | -5.2 |  |
| money_moving | close | pin $2k+ | 735-880 | 45.5 | -0.7 | -7.0 |  |
| money_moving | close | pin limit <$1k | 341-348 | 49.5 | -0.3 | -3.0 |  |
| pin_value | close | 1-3k bets | 725-674 | 51.8 | 3.2 | 2.1 |  |
| pin_value | close | 3k+ bets | 252-279 | 47.5 | -1.8 | -8.3 |  |
| pin_value | close | <1k bets | 160-126 | 55.9 | 7.5 | 12.2 |  |
| pin_value | close | pin $1-2k | 540-535 | 50.2 | 1.3 | -1.8 |  |
| pin_value | close | pin $2k+ | 323-338 | 48.9 | 1.4 | -0.5 |  |
| pin_value | close | pin limit <$1k | 276-207 | 57.1 | 7.2 | 9.2 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-2 | 33.3 | -18.5 | -37.4 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.2 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 602-601 | 50.0 | -1.0 | -9.6 |  |
| consensus_gap | close | 3k+ bets | 259-233 | 52.6 | -0.0 | 1.2 |  |
| consensus_gap | close | <1k bets | 120-162 | 42.6 | -6.7 | -19.3 |  |
| consensus_gap | close | pin $1-2k | 292-266 | 52.3 | 0.6 | 2.6 |  |
| consensus_gap | close | pin $2k+ | 307-253 | 54.8 | -0.1 | 0.1 |  |
| consensus_gap | close | pin limit <$1k | 105-91 | 53.6 | 3.6 | 3.0 |  |
| consensus_gap+follow_move | close | 1-3k bets | 204-179 | 53.3 | 1.3 | -4.0 |  |
| consensus_gap+money_level | close | 1-3k bets | 414-239 | 63.4 | 2.8 | 1.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 260-304 | 46.1 | -2.4 | -9.8 |  |
| consensus_gap+pin_move | close | 1-3k bets | 154-126 | 55.0 | 3.6 | 7.0 |  |
| consensus_gap+pin_value | close | 1-3k bets | 212-205 | 50.8 | 4.0 | 2.9 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 260-307 | 45.9 | -2.3 | -10.0 |  |
| follow_move+money_level | close | 1-3k bets | 987-687 | 59.0 | 2.9 | -2.1 |  |
| follow_move+money_moving | close | 1-3k bets | 876-917 | 48.9 | 0.6 | -4.3 |  |
| follow_move+pin_move | close | 1-3k bets | 755-712 | 51.5 | 2.2 | 0.3 |  |
| follow_move+pin_value | close | 1-3k bets | 263-213 | 55.3 | 5.9 | 6.6 |  |
| follow_move+sharp_gap | close | 1-3k bets | 884-921 | 49.0 | 0.7 | -4.0 |  |
| money_level+money_moving | close | 1-3k bets | 1154-981 | 54.1 | 1.0 | -4.2 |  |
| money_level+pin_move | close | 1-3k bets | 568-476 | 54.4 | 1.3 | -1.3 |  |
| money_level+pin_value | close | 1-3k bets | 378-321 | 54.1 | 4.1 | 1.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 1142-976 | 53.9 | 1.0 | -4.2 |  |
| money_moving+pin_move | close | 1-3k bets | 594-590 | 50.2 | 2.3 | 2.0 |  |
| money_moving+pin_value | close | 1-3k bets | 334-333 | 50.1 | 2.2 | -0.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1660-1832 | 47.5 | -0.5 | -7.0 |  |
| pin_move+pin_value | close | 1-3k bets | 337-288 | 53.9 | 4.4 | 3.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 598-593 | 50.2 | 2.4 | 2.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 338-342 | 49.7 | 1.8 | -1.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 460-667 | 40.8 | -0.1 | -6.8 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 253-377 | 40.2 | -0.4 | -4.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 61-105 | 36.7 | -1.9 | -13.6 |  |
| follow_move+money_delta | close | 1-3k bets | 304-354 | 46.2 | 1.7 | -4.2 |  |
| money_delta+money_level | close | 1-3k bets | 181-183 | 49.7 | 1.7 | -0.7 |  |
| money_delta+money_moving | close | 1-3k bets | 442-618 | 41.7 | -0.9 | -9.1 |  |
| money_delta+pin_value | close | 1-3k bets | 129-118 | 52.2 | 5.5 | 5.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 440-614 | 41.7 | -0.9 | -8.9 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 222-227 | 49.4 | 4.2 | 3.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 34-53 | 39.1 | 1.4 | 0.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 90-66 | 57.7 | 9.9 | 11.4 |  |
| pin_move+pin_rlm | close | 1-3k bets | 256-260 | 49.6 | 6.8 | 12.1 |  |
| pin_rlm+pin_value | close | 1-3k bets | 72-69 | 51.1 | 5.8 | 8.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 269-327 | 45.1 | 4.3 | 5.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 142-187 | 43.2 | 2.5 | -2.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 263-319 | 45.2 | 4.3 | 6.0 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 41-56 | 42.3 | 3.1 | -1.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 385-489 | 44.1 | 1.5 | -2.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 200-261 | 43.4 | 0.8 | -6.7 |  |
| money_level+rlm_ratio | close | 1-3k bets | 143-134 | 51.6 | 3.7 | -0.1 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 376-477 | 44.1 | 1.5 | -1.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 223-224 | 49.9 | 6.2 | 9.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 67-55 | 54.9 | 7.3 | 5.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 385-489 | 44.1 | 1.5 | -2.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 32-75 | 29.9 | -6.4 | -25.9 |  |
| follow_move+pin_rlm | close | 1-3k bets | 211-242 | 46.6 | 4.7 | 3.8 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 247-373 | 39.8 | -0.6 | -5.2 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 227-272 | 45.5 | 3.2 | 2.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 116-170 | 40.6 | 2.0 | 0.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 211-242 | 46.6 | 4.7 | 3.8 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 204-323 | 38.7 | -0.6 | -4.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 145-216 | 40.2 | -0.6 | -10.3 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 59-64 | 48.0 | 0.9 | 0.4 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 102-77 | 57.0 | 1.4 | 0.1 |  |
| consensus_gap+money_moving | close | 3k+ bets | 113-127 | 47.1 | -2.7 | 4.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 77-64 | 54.6 | 0.1 | -0.5 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-19 | 36.7 | -5.2 | -17.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 88-81 | 52.1 | 3.7 | 5.1 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 7.5 | 7.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 110-128 | 46.2 | -2.5 | 4.6 |  |
| follow_move+money_moving | close | 3k+ bets | 302-372 | 44.8 | -3.9 | -13.2 |  |
| follow_move+pin_move | close | 3k+ bets | 308-319 | 49.1 | -0.9 | -4.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 89-106 | 45.6 | 3.4 | 0.1 |  |
| follow_move+pin_value | close | 3k+ bets | 92-96 | 48.9 | -0.8 | -7.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 135-185 | 42.2 | -0.1 | -9.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 300-375 | 44.4 | -3.6 | -12.7 |  |
| money_moving+pin_move | close | 3k+ bets | 209-273 | 43.4 | -5.1 | -13.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 97-142 | 40.6 | -0.4 | -9.8 |  |
| money_moving+pin_value | close | 3k+ bets | 119-153 | 43.8 | -4.8 | -12.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 129-177 | 42.2 | -0.3 | -9.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 613-735 | 45.5 | -2.2 | -8.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 96-123 | 43.8 | 0.8 | -3.6 |  |
| pin_move+pin_value | close | 3k+ bets | 118-136 | 46.5 | -3.2 | -12.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 90-103 | 46.6 | 2.9 | 0.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 206-279 | 42.5 | -5.6 | -14.7 |  |
| pin_rlm+pin_value | close | 3k+ bets | 27-33 | 45.0 | -2.6 | -14.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 89-106 | 45.6 | 3.4 | 0.1 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 101-150 | 40.2 | -0.8 | -10.9 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 25-25 | 50.0 | 1.3 | -4.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 120-154 | 43.8 | -4.9 | -12.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 135-185 | 42.2 | -0.1 | -9.0 |  |
| follow_move+money_delta | close | 3k+ bets | 109-155 | 41.3 | -2.3 | -12.0 |  |
| money_level+money_moving | close | 3k+ bets | 405-401 | 50.2 | -2.6 | -8.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 393-396 | 49.8 | -2.6 | -8.5 |  |
| follow_move+money_level | close | 3k+ bets | 332-284 | 53.9 | -2.8 | -8.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 42-43 | 49.4 | 2.9 | -1.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 163-125 | 56.6 | -3.5 | -7.4 |  |
| money_level+pin_move | close | 3k+ bets | 202-204 | 49.8 | -4.6 | -11.1 |  |
| money_level+pin_value | close | 3k+ bets | 128-143 | 47.2 | -3.2 | -11.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 22-29 | 43.1 | 3.3 | -7.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 182-262 | 41.0 | -0.4 | -10.2 |  |
| money_delta+money_moving | close | 3k+ bets | 186-250 | 42.7 | 0.3 | -3.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 78-126 | 38.2 | -1.5 | -12.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 97-157 | 38.2 | -2.8 | -15.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 93-152 | 38.0 | -3.3 | -16.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 38-39 | 49.4 | 10.0 | 30.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 58-89 | 39.5 | -0.9 | -10.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 182-243 | 42.8 | 0.6 | -2.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 105-130 | 44.7 | 2.3 | -1.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-73 | 40.7 | 0.8 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 27-36 | 42.9 | -5.8 | -18.0 |  |
| money_delta+money_level | close | 3k+ bets | 67-76 | 46.9 | 1.1 | -6.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 28-28 | 50.0 | 5.8 | 2.5 |  |
| money_delta+pin_value | close | 3k+ bets | 53-57 | 48.2 | 0.9 | -5.7 |  |
| money_delta+pin_move | close | 3k+ bets | 89-114 | 43.8 | -1.3 | -6.6 |  |
| money_delta+pin_rlm | close | 3k+ bets | 60-81 | 42.6 | 1.8 | -3.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 73-95 | 43.5 | 1.4 | -3.4 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.2 | 87.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.8 | -100.0 |  |
| money_level+money_moving | close | <1k bets | 243-200 | 54.9 | 1.2 | -7.4 |  |
| money_level+sharp_gap | close | <1k bets | 254-200 | 55.9 | 1.9 | -6.7 |  |
| money_moving+sharp_gap | close | <1k bets | 368-374 | 49.6 | 1.2 | -3.3 |  |
| consensus_gap+money_level | close | <1k bets | 80-67 | 54.4 | -5.7 | -18.3 |  |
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
| money_delta+money_moving | close | <1k bets | 81-116 | 41.1 | -0.4 | 1.6 |  |
| money_delta+pin_move | close | <1k bets | 29-39 | 42.6 | -2.0 | 1.6 |  |
| money_delta+sharp_gap | close | <1k bets | 81-116 | 41.1 | -0.4 | 1.6 |  |
| follow_move+rlm_quiet | close | <1k bets | 112-131 | 46.1 | 4.3 | 5.8 |  |
| follow_move+rlm_ratio | close | <1k bets | 86-82 | 51.2 | 8.6 | 14.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 35-38 | 47.9 | 6.6 | 16.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 43-46 | 48.3 | 5.6 | 12.5 |  |
| money_moving+rlm_quiet | close | <1k bets | 67-58 | 53.6 | 11.8 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 86-80 | 51.8 | 9.0 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 56-51 | 52.3 | 11.9 | 25.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 65-60 | 52.0 | 10.2 | 21.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 86-82 | 51.2 | 8.6 | 14.7 |  |
| follow_move+money_level | close | <1k bets | 218-129 | 62.8 | 4.6 | -1.5 |  |
| consensus_gap+money_delta | close | <1k bets | 12-29 | 29.3 | -6.7 | -11.3 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 3.1 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 26-35 | 42.6 | 1.7 | 8.0 |  |
| money_moving+pin_rlm | close | <1k bets | 59-56 | 51.3 | 9.8 | 23.4 |  |
| pin_rlm+sharp_gap | close | <1k bets | 59-56 | 51.3 | 9.8 | 23.4 |  |
| money_delta+pin_value | close | <1k bets | 22-13 | 62.9 | 15.8 | 39.6 |  |
| consensus_gap+follow_move | close | <1k bets | 40-31 | 56.3 | -0.1 | -11.2 |  |
| follow_move+pin_rlm | close | <1k bets | 47-36 | 56.6 | 14.1 | 36.9 |  |
| follow_move+pin_value | close | <1k bets | 59-31 | 65.6 | 16.2 | 25.2 |  |
| pin_move+pin_rlm | close | <1k bets | 54-43 | 55.7 | 11.9 | 32.1 |  |
| pin_move+rlm_quiet | close | <1k bets | 45-38 | 54.2 | 10.4 | 33.7 |  |
| pin_move+rlm_ratio | close | <1k bets | 45-34 | 57.0 | 12.8 | 36.4 |  |
| pin_rlm+pin_value | close | <1k bets | 16-7 | 69.6 | 24.7 | 50.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 32-19 | 62.7 | 22.5 | 65.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 47-36 | 56.6 | 14.1 | 36.9 |  |
| pin_value+rlm_quiet | close | <1k bets | 18-10 | 64.3 | 15.2 | 25.8 |  |
| pin_value+rlm_ratio | close | <1k bets | 14-4 | 77.8 | 29.1 | 52.4 |  |
| money_delta+money_level | close | <1k bets | 22-33 | 40.0 | -5.3 | -21.3 |  |
| money_level+pin_rlm | close | <1k bets | 17-16 | 51.5 | 6.0 | 0.0 |  |
| money_level+rlm_ratio | close | <1k bets | 25-24 | 51.0 | 5.0 | -0.8 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.2 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.4 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 112-91 | 55.2 | 1.4 | -0.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 125-134 | 48.3 | -1.4 | 1.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 112-99 | 53.1 | 0.2 | 4.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-26 | 45.8 | 4.4 | 19.6 |  |
| consensus_gap+pin_value | close | pin $1-2k | 152-153 | 49.8 | 2.4 | 0.4 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-20 | 54.5 | 9.8 | 13.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 121-132 | 47.8 | -0.8 | 2.7 |  |
| follow_move+money_moving | close | pin $1-2k | 477-514 | 48.1 | -0.5 | -3.6 |  |
| follow_move+pin_move | close | pin $1-2k | 549-545 | 50.2 | 0.4 | -1.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 163-173 | 48.5 | 4.0 | 9.2 |  |
| follow_move+pin_value | close | pin $1-2k | 200-184 | 52.1 | 2.3 | -1.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 230-243 | 48.6 | 4.1 | 6.4 |  |
| follow_move+sharp_gap | close | pin $1-2k | 480-516 | 48.2 | -0.3 | -3.6 |  |
| money_moving+pin_move | close | pin $1-2k | 424-444 | 48.8 | 0.0 | 0.3 |  |
| money_moving+pin_rlm | close | pin $1-2k | 190-211 | 47.4 | 3.6 | 9.5 |  |
| money_moving+pin_value | close | pin $1-2k | 234-256 | 47.8 | -0.7 | -6.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 226-232 | 49.3 | 4.5 | 8.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 846-949 | 47.1 | -1.1 | -4.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 188-189 | 49.9 | 4.9 | 13.8 |  |
| pin_move+pin_value | close | pin $1-2k | 254-245 | 50.9 | 1.1 | -3.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 173-167 | 50.9 | 5.1 | 12.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 427-450 | 48.7 | 0.1 | -0.1 |  |
| pin_rlm+pin_value | close | pin $1-2k | 47-56 | 45.6 | -1.6 | -9.4 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 163-173 | 48.5 | 4.0 | 9.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 195-221 | 46.9 | 3.5 | 8.1 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 44-46 | 48.9 | -0.1 | -7.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 236-254 | 48.2 | -0.2 | -5.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 230-243 | 48.6 | 4.1 | 6.4 |  |
| follow_move+money_level | close | pin $1-2k | 483-422 | 53.4 | -0.7 | -6.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 83-73 | 53.2 | 5.6 | 3.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 540-560 | 49.1 | -2.4 | -9.3 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-25 | 39.0 | -3.4 | -15.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 246-317 | 43.7 | 0.2 | -3.0 |  |
| money_level+money_moving | close | pin $1-2k | 545-562 | 49.2 | -2.5 | -9.4 |  |
| consensus_gap+money_level | close | pin $1-2k | 182-143 | 56.0 | -1.6 | -5.1 |  |
| money_level+pin_value | close | pin $1-2k | 275-258 | 51.6 | 1.6 | -3.4 |  |
| money_level+pin_move | close | pin $1-2k | 411-378 | 52.1 | -0.5 | -4.6 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 149-175 | 46.0 | 2.6 | 7.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 161-192 | 45.6 | 0.9 | 3.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 89-114 | 43.8 | 1.1 | 9.8 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 120-148 | 44.8 | 2.4 | 8.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 147-180 | 45.0 | 1.8 | 4.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 62-54 | 53.4 | 6.8 | 4.3 |  |
| follow_move+money_delta | close | pin $1-2k | 181-193 | 48.4 | 2.9 | 1.6 |  |
| money_delta+money_moving | close | pin $1-2k | 249-303 | 45.1 | 0.7 | -1.5 |  |
| money_delta+pin_move | close | pin $1-2k | 164-162 | 50.3 | 3.8 | 6.5 |  |
| money_delta+pin_rlm | close | pin $1-2k | 107-128 | 45.5 | 2.4 | 3.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 124-138 | 47.3 | 3.1 | 3.3 |  |
| money_delta+sharp_gap | close | pin $1-2k | 247-299 | 45.2 | 0.8 | -1.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.2 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 104-99 | 51.2 | 3.2 | -0.7 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-37 | 49.3 | 7.8 | 27.9 |  |
| money_delta+pin_value | close | pin $1-2k | 100-90 | 52.6 | 4.6 | 4.6 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 82-112 | 42.3 | -0.2 | -2.9 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-65 | 38.7 | -10.3 | -25.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 102-69 | 59.6 | 2.1 | -2.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 26-55 | 32.1 | -2.9 | -28.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 207-124 | 62.5 | -2.9 | -4.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 111-148 | 42.9 | -6.1 | -8.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 99-83 | 54.4 | 1.0 | -2.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 102-103 | 49.8 | 4.7 | 8.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 9-23 | 28.1 | -5.0 | -38.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 111-152 | 42.2 | -6.6 | -8.4 |  |
| follow_move+money_delta | close | pin $2k+ | 106-152 | 41.1 | 1.1 | -9.6 |  |
| follow_move+money_level | close | pin $2k+ | 418-268 | 60.9 | 1.0 | -1.7 |  |
| follow_move+money_moving | close | pin $2k+ | 334-379 | 46.8 | 0.5 | -6.6 |  |
| follow_move+pin_move | close | pin $2k+ | 465-434 | 51.7 | 2.7 | 0.4 |  |
| follow_move+pin_value | close | pin $2k+ | 96-80 | 54.5 | 6.6 | 9.1 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 130-202 | 39.2 | 3.0 | -8.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 328-381 | 46.3 | 0.1 | -7.2 |  |
| money_delta+money_level | close | pin $2k+ | 68-71 | 48.9 | 3.7 | -1.8 |  |
| money_delta+money_moving | close | pin $2k+ | 183-293 | 38.4 | 0.5 | -9.5 |  |
| money_delta+pin_move | close | pin $2k+ | 103-157 | 39.6 | -1.5 | -11.2 |  |
| money_delta+pin_value | close | pin $2k+ | 56-75 | 42.7 | -1.1 | -9.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 63-105 | 37.5 | 1.2 | -11.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 181-290 | 38.4 | 0.5 | -9.4 |  |
| money_level+money_moving | close | pin $2k+ | 497-458 | 52.0 | -1.3 | -5.5 |  |
| money_level+pin_move | close | pin $2k+ | 320-258 | 55.4 | -0.9 | -4.1 |  |
| money_level+pin_value | close | pin $2k+ | 151-148 | 50.5 | 0.2 | -6.4 |  |
| money_level+rlm_ratio | close | pin $2k+ | 46-44 | 51.1 | 5.8 | 2.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 492-464 | 51.5 | -1.8 | -6.0 |  |
| money_moving+pin_move | close | pin $2k+ | 313-365 | 46.2 | 0.0 | -5.6 |  |
| money_moving+pin_value | close | pin $2k+ | 159-185 | 46.2 | -0.1 | -2.1 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 130-200 | 39.4 | 3.3 | -7.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 715-871 | 45.1 | -1.0 | -7.4 |  |
| pin_move+pin_value | close | pin $2k+ | 145-141 | 50.7 | 2.1 | -3.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 106-134 | 44.2 | 6.8 | 3.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 309-369 | 45.6 | -0.6 | -6.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 20-20 | 50.0 | 7.1 | -1.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 159-189 | 45.7 | -0.8 | -3.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 130-202 | 39.2 | 3.0 | -8.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 15-47 | 24.2 | -8.9 | -35.1 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 14-29 | 32.6 | -0.1 | -30.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 106-154 | 40.8 | 5.8 | -1.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 203-289 | 41.3 | 5.1 | -1.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 133-236 | 36.0 | 1.9 | -9.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 97-164 | 37.2 | 3.8 | -8.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 118-164 | 41.8 | 5.6 | 1.0 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 144-188 | 43.4 | 6.0 | 2.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 64-119 | 35.0 | 3.9 | -6.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 106-154 | 40.8 | 5.8 | -1.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 133-239 | 35.8 | 1.4 | -10.0 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 74-141 | 34.4 | 3.2 | -10.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 96-165 | 36.8 | 3.2 | -9.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 67-136 | 33.0 | -1.0 | -15.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 43-31 | 58.1 | 14.4 | 15.9 |  |
| pin_rlm+pin_value | close | pin $2k+ | 27-36 | 42.9 | 2.7 | -1.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 61-100 | 37.9 | 2.2 | -10.7 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 21-27 | 43.8 | 1.3 | 7.0 |  |
| follow_move+money_delta | close | pin limit <$1k | 77-76 | 50.3 | 0.5 | -3.3 |  |
| money_level+money_moving | close | pin limit <$1k | 177-184 | 49.0 | -1.0 | -6.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 176-174 | 50.3 | 0.2 | -4.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 324-318 | 50.5 | 0.7 | -0.9 |  |
| consensus_gap+money_level | close | pin limit <$1k | 59-57 | 50.9 | 0.6 | -5.2 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 40-32 | 55.6 | 6.2 | 11.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 81-69 | 54.0 | 4.4 | 4.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 194-189 | 50.7 | 0.8 | -1.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 204-190 | 51.8 | 1.9 | 0.8 |  |
| money_level+pin_move | close | pin limit <$1k | 147-138 | 51.6 | 1.5 | -1.9 |  |
| money_level+pin_value | close | pin limit <$1k | 153-123 | 55.4 | 5.4 | 4.7 |  |
| pin_move+pin_value | close | pin limit <$1k | 133-94 | 58.6 | 8.6 | 13.1 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 45-25 | 64.3 | 14.4 | 20.2 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 52-49 | 51.5 | 2.2 | 1.9 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 53-50 | 51.5 | 2.2 | 1.8 |  |
| follow_move+money_level | close | pin limit <$1k | 168-157 | 51.7 | 1.3 | -2.2 |  |
| follow_move+pin_move | close | pin limit <$1k | 185-177 | 51.1 | 1.2 | -0.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 118-77 | 60.5 | 10.5 | 14.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 169-155 | 52.2 | 2.3 | 3.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 129-95 | 57.6 | 7.7 | 11.3 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 171-154 | 52.6 | 2.8 | 4.1 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 131-102 | 56.2 | 6.3 | 8.6 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 126-115 | 52.3 | 2.5 | 3.5 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 86-73 | 54.1 | 4.5 | 8.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 119-108 | 52.4 | 2.6 | 2.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 21-12 | 63.6 | 15.0 | 34.3 |  |
| money_delta+money_level | close | pin limit <$1k | 38-40 | 48.7 | -1.6 | -6.7 |  |
| money_delta+pin_value | close | pin limit <$1k | 48-23 | 67.6 | 17.9 | 34.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 117-106 | 52.5 | 2.7 | 2.6 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 73-61 | 54.5 | 4.8 | 7.8 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-6 | 66.7 | 19.2 | 51.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 54-39 | 58.1 | 8.5 | 16.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 96-70 | 57.8 | 8.4 | 20.6 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 100-73 | 57.8 | 8.2 | 17.6 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 41-17 | 70.7 | 21.1 | 42.5 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 101-73 | 58.0 | 8.6 | 20.6 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 42-18 | 70.0 | 20.0 | 33.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 40-35 | 53.3 | 3.9 | 2.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 72-60 | 54.5 | 5.0 | 10.3 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 78-57 | 57.8 | 8.1 | 16.3 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 119-96 | 55.3 | 5.7 | 9.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 63-54 | 53.8 | 4.0 | 3.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 78-70 | 52.7 | 3.1 | 6.1 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 111-91 | 55.0 | 5.3 | 9.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 79-60 | 56.8 | 7.2 | 14.4 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 45-29 | 60.8 | 11.7 | 26.6 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 78-57 | 57.8 | 8.1 | 16.3 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 74-58 | 56.1 | 6.6 | 13.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 119-96 | 55.3 | 5.7 | 9.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 30-25 | 54.5 | 4.2 | 4.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.5 | 3.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 42-18 | 70.0 | 20.0 | 33.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 13-7 | 65.0 | 16.1 | 24.0 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.0 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 73-96 | 43.2 | 6.9 | 14.2 | 0.35 |
| rlm_quiet | early | first seen late | 16-31 | 34.0 | -7.2 | -22.8 | 0.43 |
| rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | 0.6 | -26.6 | -0.36 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -50.9 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-36 | 42.9 | -6.7 | -16.9 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.9 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-21 | 30.0 | -22.0 | -42.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 14-15 | 48.3 | 9.2 | 10.6 | 0.6 |
| money_delta | early | first seen late | 7-4 | 63.6 | 19.9 | 60.7 | 0.58 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.7 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.4 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -0.9 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.2 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.1 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1262-1122 | 52.9 | 2.5 | -1.9 | 0.08 |
| follow_move | early | first seen late | 177-146 | 54.8 | 2.8 | -5.6 | 0.26 |
| follow_move | early | pin $1-2k | 42-38 | 52.5 | 3.7 | -2.6 | -0.51 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.2 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.7 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| rlm_ratio | early | first seen late | 12-21 | 36.4 | -3.4 | -14.8 | 0.82 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.3 | 25.9 | 0.46 |
| money_level | early | <1k bets | 285-189 | 60.1 | 1.0 | -5.7 | -0.2 |
| money_level | early | first seen late | 115-63 | 64.6 | 7.4 | 5.6 | 0.14 |
| money_level | early | pin $1-2k | 21-11 | 65.6 | 0.7 | 0.6 | 0.04 |
| money_level | early | pin limit <$1k | 30-21 | 58.8 | 9.4 | 11.0 | 0.17 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.7 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 237-202 | 54.0 | 4.6 | 3.6 | 0.14 |
| sharp_gap | early | first seen late | 83-87 | 48.8 | 1.6 | 2.2 | 0.42 |
| sharp_gap | early | pin $1-2k | 15-16 | 48.4 | -9.0 | -27.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-24 | 48.9 | 2.5 | -3.9 | 0.41 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 166-151 | 52.4 | 2.2 | 3.0 | 0.32 |
| money_moving | early | first seen late | 68-39 | 63.6 | 13.4 | 18.3 | -0.11 |
| money_moving | early | pin $1-2k | 8-11 | 42.1 | -11.5 | -33.1 | 0.83 |
| money_moving | early | pin limit <$1k | 27-13 | 67.5 | 16.2 | 26.8 | 0.3 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -0.9 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-63 | 47.9 | -1.9 | -9.4 | 0.15 |
| pin_value | early | first seen late | 37-40 | 48.1 | -0.2 | -9.5 | 0.14 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-38 | 54.8 | 4.7 | 3.8 | 0.14 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.1 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.7 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 612-635 | 49.1 | -2.2 | -10.2 | 0.47 |
| consensus_gap | early | first seen late | 85-105 | 44.7 | -4.3 | -13.1 | 0.19 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-26 | 45.8 | -5.0 | -15.6 | 0.32 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.2 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 39.0 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.4 | 41.9 | 0.58 |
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
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.4 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.8 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.8 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.8 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.2 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.8 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.8 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 98-77 | 56.0 | 1.9 | 2.5 | 0.94 |
| consensus_gap+money_level | early | <1k bets | 66-48 | 57.9 | -7.0 | -14.5 | -0.09 |
| consensus_gap+money_moving | early | <1k bets | 25-28 | 47.2 | -6.2 | -7.8 | 1.01 |
| consensus_gap+sharp_gap | early | <1k bets | 46-54 | 46.0 | -7.3 | -20.7 | 0.33 |
| money_level+money_moving | early | <1k bets | 96-67 | 58.9 | 1.8 | -2.2 | 0.23 |
| money_level+sharp_gap | early | <1k bets | 162-102 | 61.4 | 4.6 | -1.5 | -0.05 |
| money_moving+sharp_gap | early | <1k bets | 101-89 | 53.2 | 5.1 | 13.7 | 0.41 |
| follow_move+money_level | early | <1k bets | 137-60 | 69.5 | 9.5 | 5.7 | 0.09 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 11.2 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 82-62 | 56.9 | 7.1 | 21.9 | 0.65 |
| follow_move+sharp_gap | early | <1k bets | 121-76 | 61.4 | 12.5 | 22.9 | 0.38 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -3.9 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.7 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 8.9 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.8 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 73-96 | 43.2 | 6.9 | 14.2 | 0.35 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.7 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-36 | 51.4 | 14.9 | 45.7 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-26 | 55.2 | 20.1 | 65.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 48-41 | 53.9 | 17.0 | 49.4 | 0.43 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.8 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-17 | 45.2 | -3.3 | -10.4 | 0.21 |
| consensus_gap+pin_value | early | <1k bets | 22-25 | 46.8 | -1.8 | -12.4 | 0.37 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.7 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.4 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.4 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.1 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.3 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-9 | 30.8 | -18.9 | -41.3 | 0.61 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-8 | 50.0 | -1.1 | -4.8 | 0.86 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.6 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-15 | 44.4 | 5.3 | 7.8 | 1.52 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.3 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.1 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.2 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.1 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.2 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 24-18 | 57.1 | 20.7 | 90.8 | 0.96 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 12.0 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 16.0 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-4 | 60.0 | 7.5 | 15.0 | 1.37 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -14.1 | -52.3 | -1.47 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.2 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 27-16 | 62.8 | 2.1 | -5.8 | 0.37 |
| consensus_gap+money_moving | early | first seen late | 14-13 | 51.9 | 8.2 | 5.0 | -0.01 |
| consensus_gap+pin_value | early | first seen late | 18-23 | 43.9 | -2.7 | -18.2 | 0.46 |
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
| money_delta+money_moving | early | first seen late | 6-4 | 60.0 | 16.8 | 57.2 | 0.54 |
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
| follow_move+money_delta | early | first seen late | 4-0 | 100.0 | 50.9 | 91.4 | 0.25 |
| money_delta+rlm_quiet | early | first seen late | 2-0 | 100.0 | 50.9 | 89.2 | 0.5 |
| money_moving+rlm_quiet | early | first seen late | 2-3 | 40.0 | -0.5 | -25.8 | 1.22 |
| money_moving+rlm_ratio | early | first seen late | 5-6 | 45.5 | 5.8 | -11.9 | 0.96 |
| consensus_gap+rlm_ratio | early | first seen late | 2-3 | 40.0 | -5.4 | -24.4 | 1.26 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -18.0 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.9 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.4 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.6 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.2 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.4 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.2 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -0.9 | -33.3 | -1.9 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.8 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.8 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.5 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.4 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 15-10 | 60.0 | -3.7 | -10.6 | -0.12 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.5 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.4 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -2.0 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-8 | 33.3 | 0.6 | -26.6 | -0.36 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 7-6 | 53.8 | -8.4 | -16.7 | 0.89 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.2 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.2 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 7.9 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.6 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.7 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 5-8 | 38.5 | -18.7 | -36.9 | 0.65 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.9 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.8 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-9 | 25.0 | -24.7 | -44.5 | -0.34 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.4 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.2 | -100.0 | -1.95 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-6 | 53.8 | 0.6 | -5.9 | 0.27 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-4 | 63.6 | 9.5 | 11.9 | 0.59 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -17.6 | -43.3 | 0.83 |
| money_level+money_moving | early | pin limit <$1k | 16-8 | 66.7 | 15.8 | 24.5 | 0.22 |
| money_level+sharp_gap | early | pin limit <$1k | 17-13 | 56.7 | 10.0 | 9.8 | 0.47 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-7 | 63.2 | 15.6 | 23.2 | 0.39 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.6 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.0 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.5 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 19.1 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.2 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-16 | 51.5 | 2.3 | -2.7 | 0.62 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 28.0 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-7 | 58.8 | 8.9 | 11.9 | 0.59 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.9 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-6 | 40.0 | -9.6 | -24.0 | 0.9 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.1 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.6 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.8 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.1 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.8 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -25.9 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.1 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.2 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.3 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-2 | 77.8 | 27.8 | 48.5 | 1.11 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.1 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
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
| rlm_quiet | close | 1-3k bets | 341-494 | 40.8 | 0.3 | -6.3 |  |
| rlm_quiet | close | 3k+ bets | 136-200 | 40.5 | -0.5 | -11.6 |  |
| rlm_quiet | close | <1k bets | 88-101 | 46.6 | 4.9 | 9.2 |  |
| rlm_quiet | close | pin $1-2k | 199-232 | 46.2 | 2.7 | 1.9 |  |
| rlm_quiet | close | pin $2k+ | 148-224 | 39.8 | 4.0 | -2.1 |  |
| rlm_quiet | close | pin limit <$1k | 89-78 | 53.3 | 3.8 | 6.9 |  |
| pin_move | close | 1-3k bets | 726-656 | 52.5 | 3.5 | 3.5 |  |
| pin_move | close | 3k+ bets | 280-322 | 46.5 | -3.5 | -9.9 |  |
| pin_move | close | <1k bets | 138-110 | 55.6 | 5.9 | 13.0 |  |
| pin_move | close | pin $1-2k | 532-491 | 52.0 | 2.3 | 2.8 |  |
| pin_move | close | pin $2k+ | 431-439 | 49.5 | 0.8 | -2.5 |  |
| pin_move | close | pin limit <$1k | 181-161 | 52.9 | 2.9 | 3.1 |  |
| money_delta | close | 1-3k bets | 404-494 | 45.0 | 1.3 | -5.2 |  |
| money_delta | close | 3k+ bets | 169-205 | 45.2 | 1.8 | -3.9 |  |
| money_delta | close | <1k bets | 73-87 | 45.6 | 2.1 | 13.0 |  |
| money_delta | close | pin $1-2k | 232-254 | 47.7 | 2.3 | 1.2 |  |
| money_delta | close | pin $2k+ | 172-251 | 40.7 | 0.9 | -6.9 |  |
| money_delta | close | pin limit <$1k | 95-74 | 56.2 | 6.4 | 7.8 |  |
| pin_rlm | close | 1-3k bets | 181-230 | 44.0 | 3.8 | 0.7 |  |
| pin_rlm | close | 3k+ bets | 69-102 | 40.4 | -0.1 | -10.1 |  |
| pin_rlm | close | <1k bets | 38-34 | 52.8 | 10.8 | 32.4 |  |
| pin_rlm | close | pin $1-2k | 134-153 | 46.7 | 3.6 | 7.6 |  |
| pin_rlm | close | pin $2k+ | 94-169 | 35.7 | 1.7 | -11.8 |  |
| pin_rlm | close | pin limit <$1k | 60-44 | 57.7 | 8.1 | 17.7 |  |
| follow_move | close | 1-3k bets | 1113-1058 | 51.3 | 1.9 | -2.7 |  |
| follow_move | close | 3k+ bets | 405-438 | 48.0 | -2.2 | -9.7 |  |
| follow_move | close | <1k bets | 262-208 | 55.7 | 5.3 | 5.4 |  |
| follow_move | close | pin $1-2k | 586-558 | 51.2 | 1.7 | -0.9 |  |
| follow_move | close | pin $2k+ | 517-474 | 52.2 | 2.4 | -0.5 |  |
| follow_move | close | pin limit <$1k | 213-192 | 52.6 | 2.5 | 1.9 |  |
| rlm_ratio | close | 1-3k bets | 257-333 | 43.6 | 2.1 | -1.9 |  |
| rlm_ratio | close | 3k+ bets | 86-139 | 38.2 | -3.1 | -18.1 |  |
| rlm_ratio | close | <1k bets | 60-56 | 51.7 | 9.4 | 21.0 |  |
| rlm_ratio | close | pin $1-2k | 160-168 | 48.8 | 5.2 | 8.8 |  |
| rlm_ratio | close | pin $2k+ | 90-148 | 37.8 | 2.6 | -9.2 |  |
| rlm_ratio | close | pin limit <$1k | 75-62 | 54.7 | 5.1 | 10.3 |  |
| money_level | close | 1-3k bets | 1459-1082 | 57.4 | 1.5 | -4.0 |  |
| money_level | close | 3k+ bets | 539-460 | 54.0 | -1.6 | -6.7 |  |
| money_level | close | <1k bets | 318-225 | 58.6 | 2.0 | -4.8 |  |
| money_level | close | pin $1-2k | 682-637 | 51.7 | -2.1 | -8.8 |  |
| money_level | close | pin $2k+ | 672-493 | 57.7 | -0.8 | -4.4 |  |
| money_level | close | pin limit <$1k | 234-231 | 50.3 | -0.1 | -4.8 |  |
| sharp_gap | close | 1-3k bets | 1177-1255 | 48.4 | 0.1 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 422-545 | 43.6 | -3.9 | -13.8 |  |
| sharp_gap | close | <1k bets | 268-239 | 52.9 | 3.8 | 2.7 |  |
| sharp_gap | close | pin $1-2k | 591-669 | 46.9 | -1.0 | -5.2 |  |
| sharp_gap | close | pin $2k+ | 497-627 | 44.2 | -1.9 | -9.8 |  |
| sharp_gap | close | pin limit <$1k | 230-213 | 51.9 | 2.0 | 0.7 |  |
| money_moving | close | 1-3k bets | 1181-1256 | 48.5 | 0.1 | -6.7 |  |
| money_moving | close | 3k+ bets | 430-541 | 44.3 | -3.9 | -14.0 |  |
| money_moving | close | <1k bets | 262-239 | 52.3 | 3.4 | 2.7 |  |
| money_moving | close | pin $1-2k | 599-665 | 47.4 | -0.8 | -4.7 |  |
| money_moving | close | pin $2k+ | 507-619 | 45.0 | -1.2 | -8.6 |  |
| money_moving | close | pin limit <$1k | 228-219 | 51.0 | 1.1 | -0.9 |  |
| pin_value | close | 1-3k bets | 503-439 | 53.4 | 4.4 | 3.2 |  |
| pin_value | close | 3k+ bets | 168-193 | 46.5 | -3.0 | -10.6 |  |
| pin_value | close | <1k bets | 104-81 | 56.2 | 7.2 | 12.9 |  |
| pin_value | close | pin $1-2k | 373-347 | 51.8 | 2.5 | -0.4 |  |
| pin_value | close | pin $2k+ | 222-224 | 49.8 | 1.6 | 0.0 |  |
| pin_value | close | pin limit <$1k | 182-143 | 56.0 | 5.9 | 6.2 |  |
| book_lag | close | 3k+ bets | 0-2 | 0.0 | -51.9 | -100.0 |  |
| consensus_gap | close | 1-3k bets | 390-321 | 54.9 | 1.6 | -7.3 |  |
| consensus_gap | close | 3k+ bets | 177-136 | 56.5 | 1.1 | -0.6 |  |
| consensus_gap | close | <1k bets | 80-84 | 48.8 | -4.5 | -11.2 |  |
| consensus_gap | close | pin $1-2k | 181-145 | 55.5 | 1.9 | 5.1 |  |
| consensus_gap | close | pin $2k+ | 223-144 | 60.8 | 2.7 | 4.4 |  |
| consensus_gap | close | pin limit <$1k | 54-48 | 52.9 | 3.3 | 0.3 |  |
| follow_move+pin_move | close | 1-3k bets | 529-486 | 52.1 | 3.3 | 2.5 |  |
| money_delta+money_moving | close | 1-3k bets | 300-408 | 42.4 | -0.0 | -8.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 299-406 | 42.4 | 0.0 | -7.9 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1152-1231 | 48.3 | 0.1 | -6.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 272-142 | 65.7 | 4.1 | 0.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 341-494 | 40.8 | 0.3 | -6.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 173-202 | 46.1 | 4.4 | 4.7 |  |
| consensus_gap+follow_move | close | 1-3k bets | 115-99 | 53.7 | 1.7 | -6.6 |  |
| follow_move+money_level | close | 1-3k bets | 613-433 | 58.6 | 2.7 | -1.6 |  |
| money_level+money_moving | close | 1-3k bets | 771-644 | 54.5 | 1.1 | -4.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 769-645 | 54.4 | 1.0 | -4.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 161-151 | 51.6 | 0.2 | -9.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 99-70 | 58.6 | 6.8 | 10.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 124-104 | 54.4 | 6.7 | 6.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 163-151 | 51.9 | 0.6 | -8.8 |  |
| follow_move+money_moving | close | 1-3k bets | 569-596 | 48.8 | 1.2 | -3.1 |  |
| follow_move+pin_value | close | 1-3k bets | 188-136 | 58.0 | 8.3 | 12.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 576-602 | 48.9 | 1.1 | -3.3 |  |
| money_level+pin_move | close | 1-3k bets | 374-299 | 55.6 | 2.2 | 0.5 |  |
| money_level+pin_value | close | 1-3k bets | 266-220 | 54.7 | 4.5 | 2.4 |  |
| money_moving+pin_move | close | 1-3k bets | 399-377 | 51.4 | 4.0 | 4.9 |  |
| money_moving+pin_value | close | 1-3k bets | 232-211 | 52.4 | 4.2 | 2.0 |  |
| pin_move+pin_value | close | 1-3k bets | 236-187 | 55.8 | 6.0 | 5.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 396-381 | 51.0 | 3.6 | 4.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 234-217 | 51.9 | 3.7 | 1.0 |  |
| follow_move+money_delta | close | 1-3k bets | 208-242 | 46.2 | 2.9 | -2.2 |  |
| money_delta+pin_move | close | 1-3k bets | 151-143 | 51.4 | 7.2 | 6.1 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 114-161 | 41.5 | 1.5 | -6.2 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 257-333 | 43.6 | 2.1 | -1.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 190-267 | 41.6 | 1.6 | -1.7 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 254-326 | 43.8 | 2.3 | -1.2 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 152-235 | 39.3 | 0.3 | -3.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 189-271 | 41.1 | 1.1 | -2.8 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 257-333 | 43.6 | 2.1 | -1.9 |  |
| money_delta+money_level | close | 1-3k bets | 106-108 | 49.5 | 1.5 | -3.6 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 20-45 | 30.8 | -5.8 | -37.9 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 22-26 | 45.8 | 8.0 | -6.9 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 134-183 | 42.3 | 1.2 | -6.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 17-24 | 41.5 | 3.6 | -12.3 |  |
| money_level+pin_rlm | close | 1-3k bets | 51-36 | 58.6 | 11.1 | 13.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 180-225 | 44.4 | 4.1 | 1.8 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 181-230 | 44.0 | 3.8 | 0.7 |  |
| money_level+rlm_ratio | close | 1-3k bets | 84-77 | 52.2 | 5.4 | 1.1 |  |
| consensus_gap+money_delta | close | 1-3k bets | 35-37 | 48.6 | 8.3 | 1.8 |  |
| follow_move+pin_rlm | close | 1-3k bets | 148-170 | 46.5 | 5.7 | 6.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 93-130 | 41.7 | 2.1 | -9.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 176-180 | 49.4 | 7.3 | 12.1 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 155-156 | 49.8 | 7.1 | 11.5 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 91-128 | 41.6 | 3.3 | 4.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 148-170 | 46.5 | 5.7 | 6.5 |  |
| money_delta+pin_value | close | 1-3k bets | 84-72 | 53.8 | 7.5 | 9.4 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 45-43 | 51.1 | 3.5 | 9.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 42-33 | 56.0 | 8.5 | 6.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 43-45 | 48.9 | 4.1 | -5.6 |  |
| money_level+money_moving | close | 3k+ bets | 262-280 | 48.3 | -4.9 | -13.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 251-278 | 47.4 | -5.2 | -13.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 407-523 | 43.8 | -4.0 | -14.0 |  |
| follow_move+money_delta | close | 3k+ bets | 70-107 | 39.5 | -3.3 | -15.6 |  |
| follow_move+money_level | close | 3k+ bets | 212-193 | 52.3 | -4.5 | -11.7 |  |
| follow_move+money_moving | close | 3k+ bets | 198-264 | 42.9 | -5.6 | -18.1 |  |
| follow_move+pin_move | close | 3k+ bets | 215-226 | 48.8 | -1.3 | -5.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 59-73 | 44.7 | 3.5 | -2.2 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 86-139 | 38.2 | -3.1 | -18.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 194-268 | 42.0 | -5.8 | -18.4 |  |
| money_delta+money_level | close | 3k+ bets | 36-54 | 40.0 | -5.7 | -21.3 |  |
| money_delta+money_moving | close | 3k+ bets | 124-166 | 42.8 | 0.3 | -6.6 |  |
| money_delta+pin_move | close | 3k+ bets | 54-71 | 43.2 | -1.9 | -5.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 39-53 | 42.4 | 2.2 | -0.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 44-70 | 38.6 | -2.4 | -13.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 122-162 | 43.0 | 0.7 | -5.9 |  |
| money_level+pin_move | close | 3k+ bets | 135-142 | 48.7 | -6.0 | -14.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 13-19 | 40.6 | -3.1 | -21.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 19-31 | 38.0 | -8.3 | -27.2 |  |
| money_moving+pin_move | close | 3k+ bets | 137-188 | 42.2 | -6.5 | -16.3 |  |
| money_moving+pin_rlm | close | 3k+ bets | 66-95 | 41.0 | 0.6 | -8.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 82-133 | 38.1 | -3.4 | -18.5 |  |
| pin_move+pin_rlm | close | 3k+ bets | 65-81 | 44.5 | 1.8 | -2.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 57-69 | 45.2 | 2.5 | -3.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 134-194 | 40.9 | -7.4 | -17.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 59-73 | 44.7 | 3.5 | -2.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 69-102 | 40.4 | -0.1 | -10.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 86-139 | 38.2 | -3.1 | -18.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 118-79 | 59.9 | -1.7 | -4.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 79-75 | 51.3 | -1.5 | -2.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 75-76 | 49.7 | -1.7 | -3.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 136-200 | 40.5 | -0.5 | -11.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 79-98 | 44.6 | 2.8 | -1.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 47-64 | 42.3 | 2.6 | -5.0 |  |
| money_level+pin_value | close | 3k+ bets | 80-100 | 44.4 | -6.2 | -16.7 |  |
| money_moving+pin_value | close | 3k+ bets | 78-104 | 42.9 | -6.3 | -15.7 |  |
| pin_value+sharp_gap | close | 3k+ bets | 79-106 | 42.7 | -6.5 | -16.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 71-50 | 58.7 | 0.5 | -2.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 52-48 | 52.0 | 2.5 | 3.9 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 70-119 | 37.0 | -3.9 | -19.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 72-123 | 36.9 | -3.6 | -19.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-54 | 41.9 | 2.9 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-100 | 36.7 | -2.5 | -17.8 |  |
| pin_move+pin_value | close | 3k+ bets | 84-96 | 46.7 | -3.0 | -11.6 |  |
| follow_move+pin_value | close | 3k+ bets | 58-63 | 47.9 | -1.8 | -9.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 26-16 | 61.9 | 21.9 | 40.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 54-45 | 54.5 | -1.7 | -5.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 15-17 | 46.9 | 5.9 | -9.1 |  |
| money_delta+pin_value | close | 3k+ bets | 35-38 | 47.9 | -0.1 | -4.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 20-24 | 45.5 | -2.7 | -13.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-13 | 38.1 | -4.6 | -27.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-9 | 52.6 | 12.0 | 3.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 21-18 | 53.8 | 5.6 | 2.2 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 16-15 | 51.6 | 3.9 | -1.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| consensus_gap+money_level | close | <1k bets | 61-40 | 60.4 | -1.7 | -9.9 |  |
| consensus_gap+money_moving | close | <1k bets | 33-34 | 49.3 | -4.4 | -5.1 |  |
| consensus_gap+pin_value | close | <1k bets | 20-25 | 44.4 | -4.5 | 1.0 |  |
| consensus_gap+sharp_gap | close | <1k bets | 32-34 | 48.5 | -4.6 | -5.3 |  |
| follow_move+pin_move | close | <1k bets | 94-77 | 55.0 | 5.5 | 15.5 |  |
| follow_move+rlm_quiet | close | <1k bets | 88-101 | 46.6 | 4.9 | 9.2 |  |
| money_level+money_moving | close | <1k bets | 165-118 | 58.3 | 4.0 | -2.1 |  |
| money_level+pin_value | close | <1k bets | 55-46 | 54.5 | 4.4 | 2.5 |  |
| money_level+sharp_gap | close | <1k bets | 173-118 | 59.5 | 4.8 | -1.4 |  |
| money_moving+pin_value | close | <1k bets | 52-33 | 61.2 | 12.4 | 25.2 |  |
| money_moving+sharp_gap | close | <1k bets | 255-233 | 52.3 | 3.6 | 3.4 |  |
| pin_move+rlm_quiet | close | <1k bets | 35-27 | 56.5 | 13.2 | 43.6 |  |
| pin_value+sharp_gap | close | <1k bets | 51-33 | 60.7 | 11.9 | 24.4 |  |
| follow_move+money_moving | close | <1k bets | 134-93 | 59.0 | 10.0 | 15.8 |  |
| follow_move+sharp_gap | close | <1k bets | 134-94 | 58.8 | 9.7 | 14.6 |  |
| money_level+pin_move | close | <1k bets | 74-53 | 58.3 | 5.1 | 6.6 |  |
| money_moving+rlm_quiet | close | <1k bets | 52-45 | 53.6 | 11.8 | 28.8 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 51-46 | 52.6 | 11.0 | 26.8 |  |
| follow_move+money_delta | close | <1k bets | 39-41 | 48.8 | 4.1 | 12.7 |  |
| follow_move+pin_rlm | close | <1k bets | 31-24 | 56.4 | 14.3 | 49.0 |  |
| follow_move+pin_value | close | <1k bets | 41-19 | 68.3 | 18.8 | 30.9 |  |
| follow_move+rlm_ratio | close | <1k bets | 60-56 | 51.7 | 9.4 | 21.0 |  |
| money_delta+money_moving | close | <1k bets | 54-70 | 43.5 | 1.5 | 16.1 |  |
| money_delta+pin_move | close | <1k bets | 16-21 | 43.2 | -1.7 | 18.2 |  |
| money_delta+pin_rlm | close | <1k bets | 14-20 | 41.2 | -1.3 | 17.5 |  |
| money_delta+pin_value | close | <1k bets | 15-5 | 75.0 | 27.7 | 78.4 |  |
| money_delta+rlm_quiet | close | <1k bets | 27-28 | 49.1 | 7.3 | 22.7 |  |
| money_delta+rlm_ratio | close | <1k bets | 27-30 | 47.4 | 4.3 | 17.8 |  |
| money_delta+sharp_gap | close | <1k bets | 54-70 | 43.5 | 1.5 | 16.1 |  |
| money_moving+pin_move | close | <1k bets | 67-54 | 55.4 | 7.7 | 22.5 |  |
| money_moving+pin_rlm | close | <1k bets | 38-34 | 52.8 | 10.8 | 32.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 60-54 | 52.6 | 10.1 | 23.1 |  |
| pin_move+pin_rlm | close | <1k bets | 35-26 | 57.4 | 13.6 | 44.1 |  |
| pin_move+pin_value | close | <1k bets | 52-35 | 59.8 | 9.7 | 14.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 29-20 | 59.2 | 15.7 | 56.0 |  |
| pin_move+sharp_gap | close | <1k bets | 67-53 | 55.8 | 8.2 | 23.6 |  |
| pin_rlm+pin_value | close | <1k bets | 11-4 | 73.3 | 26.6 | 44.5 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 25-14 | 64.1 | 24.5 | 80.8 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 31-24 | 56.4 | 14.3 | 49.0 |  |
| pin_rlm+sharp_gap | close | <1k bets | 38-34 | 52.8 | 10.8 | 32.4 |  |
| pin_value+rlm_quiet | close | <1k bets | 15-6 | 71.4 | 22.6 | 40.2 |  |
| pin_value+rlm_ratio | close | <1k bets | 10-3 | 76.9 | 28.7 | 52.6 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 46-41 | 52.9 | 12.3 | 30.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 60-56 | 51.7 | 9.4 | 21.0 |  |
| consensus_gap+follow_move | close | <1k bets | 31-11 | 73.8 | 13.1 | 16.6 |  |
| consensus_gap+pin_move | close | <1k bets | 14-11 | 56.0 | 0.1 | -0.1 |  |
| follow_move+money_level | close | <1k bets | 141-69 | 67.1 | 9.0 | 7.6 |  |
| money_delta+money_level | close | <1k bets | 10-15 | 40.0 | -7.2 | -21.0 |  |
| money_level+pin_rlm | close | <1k bets | 8-9 | 47.1 | -0.8 | -10.9 |  |
| money_level+rlm_ratio | close | <1k bets | 12-11 | 52.2 | 5.5 | 0.4 |  |
| consensus_gap+money_delta | close | <1k bets | 8-8 | 50.0 | 8.6 | 67.1 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.3 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.6 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 51.9 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 169-208 | 44.8 | 0.5 | -1.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 167-206 | 44.8 | 0.5 | -1.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 577-648 | 47.1 | -0.9 | -4.5 |  |
| consensus_gap+follow_move | close | pin $1-2k | 70-45 | 60.9 | 5.9 | 5.6 |  |
| consensus_gap+money_level | close | pin $1-2k | 117-86 | 57.6 | -0.5 | -4.8 |  |
| consensus_gap+money_moving | close | pin $1-2k | 70-69 | 50.4 | -0.4 | 5.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 68-55 | 55.3 | 2.1 | 3.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 85-82 | 50.9 | 2.4 | 3.2 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 68-69 | 49.6 | -0.3 | 6.5 |  |
| follow_move+money_level | close | pin $1-2k | 302-251 | 54.6 | 0.7 | -3.6 |  |
| follow_move+money_moving | close | pin $1-2k | 322-324 | 49.8 | 1.9 | 0.9 |  |
| follow_move+pin_move | close | pin $1-2k | 383-368 | 51.0 | 1.5 | 1.4 |  |
| follow_move+pin_value | close | pin $1-2k | 143-116 | 55.2 | 5.3 | 4.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 322-329 | 49.5 | 1.6 | 0.2 |  |
| money_level+money_moving | close | pin $1-2k | 346-364 | 48.7 | -2.9 | -10.6 |  |
| money_level+pin_move | close | pin $1-2k | 268-241 | 52.7 | 0.1 | -3.4 |  |
| money_level+pin_value | close | pin $1-2k | 199-180 | 52.5 | 2.3 | -1.6 |  |
| money_level+sharp_gap | close | pin $1-2k | 340-366 | 48.2 | -3.1 | -11.2 |  |
| money_moving+pin_move | close | pin $1-2k | 278-277 | 50.1 | 1.5 | 3.4 |  |
| money_moving+pin_value | close | pin $1-2k | 167-158 | 51.4 | 2.6 | 0.9 |  |
| pin_move+pin_value | close | pin $1-2k | 182-154 | 54.2 | 4.1 | 2.7 |  |
| pin_move+sharp_gap | close | pin $1-2k | 278-284 | 49.5 | 1.2 | 2.3 |  |
| pin_value+sharp_gap | close | pin $1-2k | 169-159 | 51.5 | 2.8 | 1.1 |  |
| follow_move+money_delta | close | pin $1-2k | 126-134 | 48.5 | 3.4 | 2.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 199-232 | 46.2 | 2.7 | 1.9 |  |
| money_delta+pin_move | close | pin $1-2k | 105-97 | 52.0 | 6.0 | 10.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 70-86 | 44.9 | 2.5 | 1.7 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 127-143 | 47.0 | 2.6 | 7.0 |  |
| follow_move+pin_rlm | close | pin $1-2k | 114-121 | 48.5 | 4.7 | 12.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 160-168 | 48.8 | 5.2 | 8.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 130-127 | 50.6 | 5.9 | 16.1 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 116-111 | 51.1 | 6.1 | 16.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 74-87 | 46.0 | 3.8 | 15.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 114-121 | 48.5 | 4.7 | 12.1 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 134-153 | 46.7 | 3.6 | 7.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 100-115 | 46.5 | 4.5 | 12.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 123-138 | 47.1 | 4.3 | 9.2 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 160-168 | 48.8 | 5.2 | 8.8 |  |
| money_delta+money_level | close | pin $1-2k | 62-61 | 50.4 | 2.4 | -2.6 |  |
| money_delta+pin_rlm | close | pin $1-2k | 70-85 | 45.2 | 2.4 | 1.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 82-96 | 46.1 | 2.7 | 2.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 33-30 | 52.4 | 5.7 | 1.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 43-39 | 52.4 | 5.8 | 1.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 132-145 | 47.7 | 4.2 | 10.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 158-160 | 49.7 | 5.8 | 10.9 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 126-134 | 48.5 | 5.3 | 11.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-14 | 48.1 | 5.5 | -7.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-42 | 44.0 | -4.9 | -15.6 |  |
| money_delta+pin_value | close | pin $1-2k | 61-47 | 56.5 | 8.8 | 15.8 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-11 | 63.3 | 21.1 | 78.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-6 | 62.5 | 19.5 | 22.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 32-31 | 50.8 | 4.3 | -1.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 26-25 | 51.0 | 2.6 | -2.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-8 | 52.9 | 10.8 | 8.4 |  |
| follow_move+pin_move | close | pin $2k+ | 331-307 | 51.9 | 3.2 | 1.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 152-76 | 66.7 | 0.0 | 0.6 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 148-224 | 39.8 | 4.0 | -2.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 108-145 | 42.7 | 6.0 | 2.9 |  |
| money_level+money_moving | close | pin $2k+ | 345-321 | 51.8 | -1.8 | -5.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 340-326 | 51.1 | -2.4 | -6.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 493-614 | 44.5 | -1.5 | -9.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 68-57 | 54.4 | 7.2 | 10.5 |  |
| follow_move+money_level | close | pin $2k+ | 278-179 | 60.8 | 0.8 | -1.3 |  |
| follow_move+money_moving | close | pin $2k+ | 224-272 | 45.2 | -0.5 | -8.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 217-273 | 44.3 | -1.1 | -9.2 |  |
| money_level+pin_move | close | pin $2k+ | 219-166 | 56.9 | 0.0 | -2.3 |  |
| money_moving+pin_move | close | pin $2k+ | 216-252 | 46.2 | 0.3 | -4.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 212-255 | 45.4 | -0.5 | -5.8 |  |
| money_delta+money_level | close | pin $2k+ | 43-49 | 46.7 | 0.9 | -6.5 |  |
| money_delta+money_moving | close | pin $2k+ | 126-208 | 37.7 | 0.0 | -8.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 126-206 | 38.0 | 0.3 | -8.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 80-85 | 48.5 | -3.9 | -7.3 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 78-86 | 47.6 | -4.5 | -7.6 |  |
| money_level+pin_value | close | pin $2k+ | 96-97 | 49.7 | -0.7 | -7.6 |  |
| money_moving+pin_value | close | pin $2k+ | 103-121 | 46.0 | -1.0 | -6.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 103-124 | 45.4 | -1.8 | -7.9 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 11-25 | 30.6 | -5.7 | -36.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 28-21 | 57.1 | 12.4 | 10.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 94-166 | 36.2 | 2.3 | -10.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 94-169 | 35.7 | 1.7 | -11.8 |  |
| follow_move+money_delta | close | pin $2k+ | 75-112 | 40.1 | 1.0 | -9.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 90-148 | 37.8 | 2.6 | -9.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 44-80 | 35.5 | 0.2 | -12.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 90-147 | 38.0 | 2.8 | -8.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 90-148 | 37.8 | 2.6 | -9.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 32-31 | 50.8 | 5.9 | -0.9 |  |
| consensus_gap+follow_move | close | pin $2k+ | 75-41 | 64.7 | 4.2 | 4.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 75-49 | 60.5 | 4.9 | 7.1 |  |
| follow_move+pin_value | close | pin $2k+ | 63-49 | 56.2 | 7.9 | 15.7 |  |
| pin_move+pin_value | close | pin $2k+ | 99-96 | 50.8 | 1.8 | -4.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 78-111 | 41.3 | 7.1 | 1.0 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 78-111 | 41.3 | 7.1 | 1.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 17-20 | 45.9 | 1.9 | 16.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 69-126 | 35.4 | 2.7 | -9.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 68-126 | 35.1 | 2.1 | -10.7 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 45-78 | 36.6 | 1.8 | -10.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 52-107 | 32.7 | 2.1 | -11.0 |  |
| money_delta+pin_move | close | pin $2k+ | 72-107 | 40.2 | -0.4 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 46-96 | 32.4 | -1.1 | -15.8 |  |
| pin_move+pin_rlm | close | pin $2k+ | 86-116 | 42.6 | 6.7 | 3.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 78-96 | 44.8 | 8.3 | 5.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 50-90 | 35.7 | 5.0 | -2.9 |  |
| consensus_gap+money_delta | close | pin $2k+ | 19-27 | 41.3 | 4.3 | -3.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 10-16 | 38.5 | 2.8 | -17.8 |  |
| money_delta+pin_value | close | pin $2k+ | 38-53 | 41.8 | -2.7 | -7.2 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 9-10 | 47.4 | 12.6 | 3.6 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 16-13 | 55.2 | 11.9 | 7.6 |  |
| pin_rlm+pin_value | close | pin $2k+ | 21-23 | 47.7 | 5.7 | -7.8 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 26-15 | 63.4 | 13.8 | 20.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 30-32 | 48.4 | -1.8 | -9.1 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 29-32 | 47.5 | -1.8 | -9.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 44-38 | 53.7 | 3.8 | 1.4 |  |
| follow_move+money_level | close | pin limit <$1k | 113-103 | 52.3 | 1.8 | -1.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 127-115 | 52.5 | 2.5 | 3.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 81-54 | 60.0 | 9.7 | 13.9 |  |
| money_level+money_moving | close | pin limit <$1k | 107-107 | 50.0 | -0.3 | -5.0 |  |
| money_level+pin_value | close | pin limit <$1k | 106-90 | 54.1 | 3.8 | 2.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 92-70 | 56.8 | 6.8 | 7.8 |  |
| follow_move+pin_move | close | pin limit <$1k | 124-117 | 51.5 | 1.5 | 1.3 |  |
| money_level+pin_move | close | pin limit <$1k | 96-90 | 51.6 | 1.3 | -2.0 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 218-205 | 51.5 | 1.7 | 0.2 |  |
| pin_move+pin_value | close | pin limit <$1k | 91-69 | 56.9 | 6.7 | 7.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 89-78 | 53.3 | 3.8 | 6.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 109-93 | 54.0 | 4.0 | 6.6 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 14-6 | 70.0 | 21.1 | 33.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 24-22 | 52.2 | 2.6 | -1.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.4 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.8 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 8-4 | 66.7 | 18.6 | 27.7 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 28-32 | 46.7 | -2.6 | -11.2 |  |
| follow_move+money_delta | close | pin limit <$1k | 46-39 | 54.1 | 4.3 | 4.0 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 46-35 | 56.8 | 7.3 | 17.9 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 75-62 | 54.7 | 5.1 | 10.3 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 132-117 | 53.0 | 3.0 | 3.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 76-63 | 54.7 | 4.9 | 4.9 |  |
| money_delta+pin_move | close | pin limit <$1k | 44-31 | 58.7 | 8.8 | 12.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 30-22 | 57.7 | 7.9 | 11.0 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 31-18 | 63.3 | 13.9 | 22.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 38-33 | 53.5 | 3.7 | 3.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 75-63 | 54.3 | 4.5 | 4.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 58-43 | 57.4 | 7.9 | 17.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 58-44 | 56.9 | 7.5 | 16.4 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 71-59 | 54.6 | 5.0 | 10.4 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 60-44 | 57.7 | 8.1 | 17.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 52-39 | 57.1 | 7.8 | 17.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 47-38 | 55.3 | 5.8 | 14.6 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 107-92 | 53.8 | 3.8 | 6.4 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 31-19 | 62.0 | 13.1 | 33.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 46-35 | 56.8 | 7.3 | 17.9 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 60-44 | 57.7 | 8.1 | 17.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 53-40 | 57.0 | 7.7 | 17.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 60-47 | 56.1 | 6.7 | 14.5 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 75-62 | 54.7 | 5.1 | 10.3 |  |
| money_delta+pin_value | close | pin limit <$1k | 35-15 | 70.0 | 20.1 | 33.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 30-11 | 73.2 | 23.3 | 39.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 26-13 | 66.7 | 16.8 | 27.0 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 92-74 | 55.4 | 5.4 | 5.2 |  |
| money_level+sharp_gap | close | pin limit <$1k | 106-103 | 50.7 | 0.3 | -4.0 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 22-13 | 62.9 | 13.1 | 20.0 |  |
| money_delta+money_level | close | pin limit <$1k | 13-21 | 38.2 | -12.3 | -26.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 11-13 | 45.8 | -4.9 | -12.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 17-19 | 47.2 | -3.3 | -9.8 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 51-76 | 40.2 | 3.3 | 8.4 | 0.32 |
| rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.3 | -30.8 | 1.28 |
| rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 5.9 | -11.9 | -0.04 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.7 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -50.9 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-31 | 43.6 | -7.1 | -15.3 | 0.14 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.2 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-18 | 33.3 | -20.4 | -36.1 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.0 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 6.2 | 1.6 | 1.51 |
| money_delta | early | first seen late | 4-2 | 66.7 | 24.2 | 101.0 | 0.23 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -27.5 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.9 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 963-866 | 52.7 | 2.7 | -0.7 | 0.04 |
| follow_move | early | first seen late | 56-44 | 56.0 | 6.1 | -2.9 | 0.55 |
| follow_move | early | pin $1-2k | 30-30 | 50.0 | 4.0 | -1.4 | -0.61 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.0 | 49.5 | 0.28 |
| rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.8 | -47.1 | 1.77 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.9 | 29.9 | 0.29 |
| money_level | early | <1k bets | 188-120 | 61.0 | 2.0 | -3.6 | -0.06 |
| money_level | early | first seen late | 40-21 | 65.6 | 10.3 | 11.3 | -0.35 |
| money_level | early | pin $1-2k | 12-9 | 57.1 | -4.6 | -6.7 | -0.24 |
| money_level | early | pin limit <$1k | 26-16 | 61.9 | 12.5 | 16.4 | 0.3 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 152-127 | 54.5 | 4.3 | 6.6 | 0.13 |
| sharp_gap | early | first seen late | 23-39 | 37.1 | -7.1 | -25.6 | 0.42 |
| sharp_gap | early | pin $1-2k | 9-12 | 42.9 | -14.8 | -32.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-21 | 44.7 | -2.0 | -13.4 | 0.48 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 110-94 | 53.9 | 4.6 | 11.7 | 0.38 |
| money_moving | early | first seen late | 22-13 | 62.9 | 14.2 | 22.5 | 0.1 |
| money_moving | early | pin $1-2k | 5-8 | 38.5 | -13.3 | -30.8 | 0.69 |
| money_moving | early | pin limit <$1k | 23-11 | 67.6 | 16.8 | 26.6 | 0.35 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -0.9 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-45 | 45.1 | -5.0 | -14.7 | 0.25 |
| pin_value | early | first seen late | 7-9 | 43.8 | -5.8 | -18.1 | -0.06 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.2 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-28 | 52.5 | 2.5 | -0.3 | 0.15 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.0 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 473-455 | 51.0 | -1.5 | -8.4 | 0.51 |
| consensus_gap | early | first seen late | 34-33 | 50.7 | -3.1 | -18.3 | -0.1 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.1 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-14 | 54.8 | 4.1 | 0.3 | 0.41 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.1 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 12.9 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.4 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.5 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 41.0 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.6 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 30.0 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.5 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.5 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.1 | 95.2 | -1.0 |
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
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.5 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.5 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 83-35 | 70.3 | 10.7 | 8.8 | 0.25 |
| follow_move+sharp_gap | early | <1k bets | 74-54 | 57.8 | 9.0 | 22.6 | 0.35 |
| money_level+sharp_gap | early | <1k bets | 109-66 | 62.3 | 5.3 | 0.0 | 0.05 |
| follow_move+money_moving | early | <1k bets | 50-40 | 55.6 | 7.5 | 31.6 | 0.64 |
| money_level+money_moving | early | <1k bets | 65-40 | 61.9 | 6.1 | 5.3 | 0.43 |
| consensus_gap+money_level | early | <1k bets | 48-34 | 58.5 | -5.7 | -16.1 | -0.04 |
| follow_move+rlm_quiet | early | <1k bets | 51-76 | 40.2 | 3.3 | 8.4 | 0.32 |
| follow_move+rlm_ratio | early | <1k bets | 26-31 | 45.6 | 9.0 | 49.5 | 0.28 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-21 | 46.2 | 11.8 | 66.6 | -0.09 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-28 | 45.1 | 8.4 | 46.5 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 26-31 | 45.6 | 9.0 | 49.5 | 0.28 |
| consensus_gap+follow_move | early | <1k bets | 80-52 | 60.6 | 5.2 | 10.3 | 0.98 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.7 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 16-13 | 55.2 | 20.7 | 111.6 | 1.3 |
| money_moving+sharp_gap | early | <1k bets | 70-56 | 55.6 | 8.1 | 26.6 | 0.5 |
| consensus_gap+money_moving | early | <1k bets | 19-14 | 57.6 | 3.5 | 19.3 | 1.39 |
| consensus_gap+sharp_gap | early | <1k bets | 32-27 | 54.2 | -3.4 | -5.8 | 0.08 |
| money_level+rlm_ratio | early | <1k bets | 6-10 | 37.5 | -2.8 | 2.3 | 1.3 |
| follow_move+pin_move | early | <1k bets | 11-17 | 39.3 | -9.9 | -21.5 | 0.14 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.7 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -13.6 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 6.2 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 9.0 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 4.1 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.4 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-15 | 51.6 | 2.8 | -3.1 | 0.4 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.5 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-7 | 41.7 | -10.0 | -20.8 | 1.14 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.7 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-4 | 55.6 | 2.9 | 6.5 | 1.63 |
| pin_value+sharp_gap | early | <1k bets | 1-7 | 12.5 | -40.1 | -76.1 | 1.59 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.4 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.5 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.5 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -38.7 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.4 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.4 | 42.6 | 1.67 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 36.3 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -27.5 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -27.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-3 | 25.0 | -14.3 | -52.3 | -1.47 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 8-14 | 36.4 | -7.3 | -30.8 | 1.28 |
| money_level+money_moving | early | first seen late | 13-7 | 65.0 | 13.0 | 24.7 | 0.01 |
| money_level+sharp_gap | early | first seen late | 16-15 | 51.6 | 2.2 | 3.5 | 0.06 |
| money_moving+sharp_gap | early | first seen late | 11-9 | 55.0 | 12.1 | 25.6 | 0.35 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.2 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 4-3 | 57.1 | 7.6 | 6.6 | -0.29 |
| follow_move+sharp_gap | early | first seen late | 14-17 | 45.2 | 0.0 | -19.6 | 1.06 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.2 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.4 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.8 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 1-2 | 33.3 | -16.6 | -36.4 | -1.0 |
| pin_value+sharp_gap | early | first seen late | 3-2 | 60.0 | 10.6 | 11.0 | 0.2 |
| rlm_quiet+sharp_gap | early | first seen late | 4-11 | 26.7 | -12.7 | -49.3 | 1.95 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 3-4 | 42.9 | -6.6 | -38.5 | -0.37 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.5 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 4-5 | 44.4 | 2.6 | -17.1 | 0.5 |
| follow_move+money_level | early | first seen late | 18-7 | 72.0 | 15.4 | 12.9 | 0.55 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 19.0 | 102.2 | 0.08 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 4-1 | 80.0 | 39.5 | 141.2 | 0.28 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| consensus_gap+follow_move | early | first seen late | 9-6 | 60.0 | 2.8 | -2.9 | 1.33 |
| consensus_gap+money_level | early | first seen late | 12-3 | 80.0 | 18.2 | 18.5 | -0.83 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.7 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 4-5 | 44.4 | -4.6 | -18.0 | 0.56 |
| follow_move+money_moving | early | first seen late | 9-3 | 75.0 | 23.5 | 20.0 | 0.85 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 17.8 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 3-1 | 75.0 | 25.8 | 38.8 | 0.25 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.9 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 51.9 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | 1.33 |
| follow_move+rlm_ratio | early | first seen late | 5-13 | 27.8 | -10.8 | -47.1 | 1.77 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.7 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 5-13 | 27.8 | -10.8 | -47.1 | 1.77 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 97.6 | 0.5 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.2 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 2-3 | 40.0 | 3.9 | -22.5 | 2.1 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 2-1 | 66.7 | 9.3 | 26.5 | 1.97 |
| rlm_quiet+rlm_ratio | early | first seen late | 3-10 | 23.1 | -14.7 | -56.5 | 2.17 |
| money_moving+rlm_quiet | early | first seen late | 1-1 | 50.0 | 11.4 | -6.2 | 3.9 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 50.2 | 95.2 | 1.0 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 5.9 | -11.9 | -0.04 |
| money_level+money_moving | early | pin $1-2k | 4-5 | 44.4 | -13.1 | -20.9 | 0.37 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 9-9 | 50.0 | -11.4 | -21.7 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -16.9 | -28.8 | 0.43 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.1 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -8.9 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -28.2 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.5 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.6 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.5 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-9 | 25.0 | -24.7 | -44.5 | -0.34 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 18.3 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 16.5 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.3 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.8 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.5 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.5 | -100.0 | -1.95 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.5 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.2 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -72.5 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.7 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-4 | 63.6 | 11.8 | 11.2 | 0.55 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.5 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-10 | 54.5 | 5.6 | 3.1 | 0.57 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.7 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.7 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.4 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-6 | 57.1 | 7.1 | 8.6 | 0.71 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.5 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-6 | 60.0 | 13.0 | 17.6 | 0.5 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.1 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-2 | 77.8 | 25.3 | 36.8 | 1.01 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.3 | -33.8 | 0.97 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.7 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.0 | 30.1 | 0.39 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.6 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-10 | 56.5 | 9.8 | 9.7 | 0.67 |
| money_moving+pin_value | early | pin limit <$1k | 6-2 | 75.0 | 25.1 | 43.2 | 1.38 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.4 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-5 | 28.6 | -21.0 | -46.0 | 1.29 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.8 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.1 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.5 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.5 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.5 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.5 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.5 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.5 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.8 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.8 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.5 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
