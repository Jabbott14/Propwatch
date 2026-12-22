# CBB scorecard

Generated 2026-12-22 01:03 UTC. 1895 graded games (36 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1196 on or after it (forward).**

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
sample ran **48.0% favourites** (n=1892) and **50.1% overs** (n=1895) and **72.2% moneyline favourites** (n=1691).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1196 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 50-69 | 42.0 | 37.6 | 4.4 | +15.96 | 13.4 | 0.32 | 38.7 | no edge shown yet |
| pin_move | both | 22-37 | 37.3 | 51.7 | -14.4 | -16.83 | -28.5 | 0.31 | 44.1 | DROP: below break-even |
| money_delta | both | 6-7 | 46.2 | 38.6 | 7.5 | +1.34 | 10.3 | 2.18 | 76.9 | keep collecting (13/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 980-903 | 52.0 | 49.7 | 2.3 | -27.7 | -1.5 | 0.04 | 38.0 | no edge shown yet |
| rlm_ratio | both | 27-29 | 48.2 | 37.6 | 10.6 | +31.26 | 55.8 | 0.22 | 46.4 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 179-114 | 61.1 | 58.2 | 2.9 | -5.88 | -2.0 | -0.12 | 37.9 | no edge shown yet |
| sharp_gap | both | 142-123 | 53.6 | 49.7 | 3.9 | +18.44 | 7.0 | 0.06 | 39.6 | no edge shown yet |
| money_moving | both | 103-84 | 55.1 | 49.2 | 5.9 | +31.0 | 16.6 | 0.4 | 46.0 | no edge shown yet |
| pin_value | both | 39-47 | 45.3 | 50.1 | -4.8 | -12.33 | -14.3 | 0.14 | 38.4 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 489-450 | 52.1 | 52.8 | -0.7 | -57.11 | -6.1 | 0.49 | 47.4 | no edge shown yet |
| follow_move+money_level | both | 81-31 | 72.3 | 58.3 | 14.0 | +17.35 | 15.5 | 0.14 | 41.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 71-50 | 58.7 | 48.2 | 10.5 | +33.82 | 28.0 | 0.24 | 41.3 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 102-64 | 61.4 | 56.0 | 5.5 | +0.86 | 0.5 | -0.05 | 37.3 | no edge shown yet |
| follow_move+money_moving | both | 50-36 | 58.1 | 47.5 | 10.6 | +33.91 | 39.4 | 0.56 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 60-35 | 63.2 | 54.9 | 8.3 | +9.46 | 10.0 | 0.37 | 46.3 | no edge shown yet |
| consensus_gap+money_level | both | 53-33 | 61.6 | 63.5 | -1.9 | -9.27 | -10.8 | -0.08 | 37.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 50-69 | 42.0 | 37.6 | 4.4 | +15.96 | 13.4 | 0.32 | 38.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 27-29 | 48.2 | 37.6 | 10.6 | +31.26 | 55.8 | 0.22 | 46.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-20 | 48.7 | 36.1 | 12.6 | +27.87 | 71.5 | -0.04 | 41.0 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | both | 22-26 | 45.8 | 37.3 | 8.5 | +24.78 | 51.6 | 0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 27-29 | 48.2 | 37.6 | 10.6 | +31.26 | 55.8 | 0.22 | 46.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 76-46 | 62.3 | 56.2 | 6.1 | +15.17 | 12.4 | 0.92 | 54.1 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-21 | 46.2 | 39.5 | 6.7 | +22.53 | 57.8 | 0.61 | 43.6 | no edge shown yet |
| money_moving+rlm_ratio | both | 16-12 | 57.1 | 35.4 | 21.8 | +33.53 | 119.7 | 1.21 | 60.7 | keep collecting (28/30) |
| money_moving+sharp_gap | both | 63-50 | 55.8 | 47.0 | 8.8 | +36.3 | 32.1 | 0.47 | 48.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 22-14 | 61.1 | 54.2 | 6.9 | +7.99 | 22.2 | 1.09 | 58.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-27 | 55.0 | 56.8 | -1.8 | -2.33 | -3.9 | -0.04 | 38.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-9 | 43.8 | 40.7 | 3.0 | +2.43 | 15.2 | 0.95 | 62.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 11-17 | 39.3 | 49.9 | -10.7 | -6.02 | -21.5 | 0.16 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 5-4 | 55.6 | 40.8 | 14.8 | +3.43 | 38.1 | 1.64 | 66.7 | keep collecting (9/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.0 | -14.0 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 6-7 | 46.2 | 38.6 | 7.5 | +1.34 | 10.3 | 2.18 | 76.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-4 | 42.9 | 37.5 | 5.3 | +1.56 | 22.3 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+sharp_gap | both | 4-7 | 36.4 | 36.2 | 0.2 | -0.53 | -4.8 | 2.57 | 90.9 | keep collecting (11/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.2 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.3 | 3.7 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.9 | 6.0 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.2 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.7 | 1.7 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 8-16 | 33.3 | 50.6 | -17.3 | -8.76 | -36.5 | 0.47 | 45.8 | keep collecting (24/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.5 | 7.5 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.5 | -30.3 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 35.5 | 64.5 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 39.2 | -39.2 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 39.2 | -39.2 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 46.0 | -36.0 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-3 | 50.0 | 35.9 | 14.1 | +2.56 | 42.6 | 1.97 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 39.2 | 35.8 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.4 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 37.1 | -37.1 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 45.2 | -20.2 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-52 | 33.3 | 31.2 | 2.1 | +10.79 | 13.8 | 0.32 | 35.9 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 15.9 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 22-16 | 57.9 | 49.6 | 8.3 | +4.26 | 11.2 | 0.32 | 44.7 | no edge shown yet |
| pin_move | moneyline | 5-10 | 33.3 | 57.2 | -23.8 | -5.3 | -35.3 | 0.54 | 53.3 | keep collecting (15/30) |
| pin_move | spread | 5-13 | 27.8 | 49.5 | -21.7 | -8.53 | -47.4 | 0.17 | 27.8 | keep collecting (18/30) |
| pin_move | total | 12-14 | 46.2 | 50.1 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-5 | 28.6 | 28.5 | 0.1 | -0.35 | -5.0 | 2.47 | 100.0 | keep collecting (7/30) |
| money_delta | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | keep collecting (4/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 359-314 | 53.3 | 48.9 | 4.5 | -12.32 | -1.8 | -0.07 | 39.7 | no edge shown yet |
| follow_move | spread | 274-259 | 51.4 | 50.4 | 1.0 | -2.6 | -0.5 | -0.03 | 30.0 | no edge shown yet |
| follow_move | total | 347-330 | 51.3 | 50.0 | 1.3 | -12.78 | -1.9 | 0.2 | 42.5 | no edge shown yet |
| rlm_ratio | moneyline | 15-21 | 41.7 | 30.9 | 10.8 | +28.22 | 78.4 | -0.1 | 38.9 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 12-6 | 66.7 | 49.6 | 17.1 | +5.04 | 28.0 | 0.61 | 61.1 | keep collecting (18/30) |
| money_level | moneyline | 107-50 | 68.2 | 65.2 | 2.9 | -7.24 | -4.6 | -0.18 | 38.9 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.0 | -9.0 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 66-55 | 54.5 | 50.3 | 4.2 | +4.84 | 4.0 | -0.08 | 38.0 | no edge shown yet |
| sharp_gap | moneyline | 80-61 | 56.7 | 49.5 | 7.2 | +23.88 | 16.9 | -0.19 | 39.0 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.3 | -29.3 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 59-50 | 54.1 | 50.0 | 4.1 | +3.88 | 3.6 | 0.29 | 39.4 | no edge shown yet |
| money_moving | moneyline | 53-40 | 57.0 | 48.4 | 8.6 | +29.32 | 31.5 | 0.42 | 49.5 | PROMOTE: beats break-even and its own base rate |
| money_moving | spread | 4-8 | 33.3 | 50.4 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 46-36 | 56.1 | 50.0 | 6.1 | +6.03 | 7.4 | 0.32 | 42.7 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 16-25 | 39.0 | 49.5 | -10.5 | -11.06 | -27.0 | 0.22 | 34.1 | DROP: below break-even |
| pin_value | total | 23-19 | 54.8 | 50.2 | 4.6 | +1.73 | 4.1 | -0.12 | 38.1 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 232-218 | 51.6 | 56.1 | -4.6 | -52.45 | -11.7 | 0.52 | 49.6 | DROP: below break-even |
| consensus_gap | spread | 111-91 | 55.0 | 49.3 | 5.6 | +4.72 | 2.3 | 0.29 | 40.6 | no edge shown yet |
| consensus_gap | total | 146-141 | 50.9 | 50.1 | 0.8 | -9.38 | -3.3 | 0.56 | 48.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 67.6 | 2.1 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-52 | 33.3 | 31.2 | 2.1 | +10.79 | 13.8 | 0.32 | 35.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-21 | 41.7 | 30.9 | 10.8 | +28.22 | 78.4 | -0.1 | 38.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 39-25 | 60.9 | 46.6 | 14.3 | +29.5 | 46.1 | -0.08 | 34.4 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+rlm_ratio | moneyline | 11-16 | 40.7 | 30.1 | 10.7 | +24.56 | 91.0 | -0.17 | 37.0 | keep collecting (27/30) |
| rlm_quiet+sharp_gap | moneyline | 12-18 | 40.0 | 29.9 | 10.1 | +23.6 | 78.7 | -0.08 | 36.7 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-21 | 41.7 | 30.9 | 10.8 | +28.22 | 78.4 | -0.1 | 38.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 48-23 | 67.6 | 60.6 | 7.0 | +12.99 | 18.3 | 0.77 | 49.3 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.5 | 13.0 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.0 | 5.9 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 33-14 | 70.2 | 59.6 | 10.6 | +5.92 | 12.6 | 0.49 | 46.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 62-28 | 68.9 | 61.0 | 7.9 | +0.56 | 0.6 | -0.27 | 35.6 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 34-26 | 56.7 | 44.3 | 12.4 | +33.89 | 56.5 | 0.47 | 51.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 47-12 | 79.7 | 65.7 | 14.0 | +5.38 | 9.1 | -0.04 | 35.6 | no edge shown yet |
| follow_move+money_moving | moneyline | 27-19 | 58.7 | 45.3 | 13.4 | +29.82 | 64.8 | 0.44 | 41.3 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | moneyline | 10-15 | 40.0 | 33.6 | 6.4 | +21.17 | 84.7 | 0.74 | 48.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | moneyline | 12-9 | 57.1 | 30.5 | 26.6 | +32.89 | 156.6 | 1.09 | 57.1 | keep collecting (21/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.2 | -39.2 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-5 | 44.4 | 33.3 | 11.2 | +3.66 | 40.7 | 0.13 | 44.4 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 39.2 | -39.2 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-5 | 28.6 | 28.5 | 0.1 | -0.35 | -5.0 | 2.47 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-5 | 28.6 | 28.5 | 0.1 | -0.35 | -5.0 | 2.47 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 28.5 | 21.5 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 39.2 | 35.8 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-4 | 33.3 | 50.0 | -16.7 | -1.28 | -21.3 | -0.58 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.2 | -23.8 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 37.1 | -37.1 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.8 | -26.2 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 71.5 | -4.9 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 28.5 | 71.5 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-4 | 50.0 | 49.5 | 0.5 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | spread | 2-3 | 40.0 | 51.3 | -11.3 | -1.13 | -22.6 | 1.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.3 | -32.6 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 48.9 | -23.9 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 1-7 | 12.5 | 48.9 | -36.4 | -6.17 | -77.1 | 0.5 | 37.5 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.8 | 1.2 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -15.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 3-4 | 42.9 | 50.3 | -7.5 | -1.43 | -20.4 | 0.86 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 15.9 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.1 | -1.1 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 47.8 | -47.8 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 47.8 | -47.8 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.2 | -2.2 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 30-15 | 66.7 | 50.3 | 16.4 | +12.3 | 27.3 | 0.31 | 51.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 30-20 | 60.0 | 49.9 | 10.1 | +7.55 | 15.1 | 0.52 | 50.0 | no edge shown yet |
| money_level+sharp_gap | total | 37-27 | 57.8 | 50.3 | 7.5 | +6.62 | 10.3 | 0.12 | 40.6 | no edge shown yet |
| follow_move+money_moving | total | 21-14 | 60.0 | 49.9 | 10.1 | +5.22 | 14.9 | 0.6 | 51.4 | no edge shown yet |
| money_level+money_moving | total | 26-16 | 61.9 | 50.3 | 11.6 | +7.63 | 18.2 | 0.12 | 45.2 | no edge shown yet |
| follow_move+rlm_quiet | total | 22-16 | 57.9 | 49.6 | 8.3 | +4.26 | 11.2 | 0.32 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 12-6 | 66.7 | 49.6 | 17.1 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.6 | 17.1 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 10-7 | 58.8 | 49.6 | 9.2 | +2.18 | 12.8 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_ratio+sharp_gap | total | 12-6 | 66.7 | 49.6 | 17.1 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.6 | 8.8 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.6 | 17.1 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 28-17 | 62.2 | 50.0 | 12.2 | +8.5 | 18.9 | 0.33 | 42.2 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 25-19 | 56.8 | 49.9 | 6.9 | +3.61 | 8.2 | 1.16 | 63.6 | no edge shown yet |
| consensus_gap+money_level | total | 7-11 | 38.9 | 50.4 | -11.5 | -4.75 | -26.4 | 0.0 | 22.2 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 6-11 | 35.3 | 50.1 | -14.8 | -5.62 | -33.1 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.6 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.6 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.6 | 10.4 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.2 | 24.8 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-6 | 62.5 | 50.2 | 12.3 | +3.02 | 18.9 | 0.06 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.4 | -17.1 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-3 | 70.0 | 50.3 | 19.7 | +3.25 | 32.5 | 0.5 | 40.0 | keep collecting (10/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.1 | -3.5 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.54 | -11.9 | 1.0 | 61.5 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.8 | 35.9 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.2 | -0.2 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.4 | -50.4 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 463-676 | 40.6 | 41.1 | -0.5 | -82.4 | -7.2 |  |  | no edge shown yet |
| pin_move | both | 919-905 | 50.4 | 49.4 | 1.0 | -12.75 | -0.7 |  |  | no edge shown yet |
| money_delta | both | 513-622 | 45.2 | 43.5 | 1.7 | -27.81 | -2.4 |  |  | no edge shown yet |
| pin_rlm | both | 231-309 | 42.8 | 40.6 | 2.2 | -10.92 | -2.0 |  |  | no edge shown yet |
| follow_move | both | 1428-1428 | 50.0 | 49.6 | 0.4 | -137.51 | -4.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 329-447 | 42.4 | 41.5 | 0.9 | -39.15 | -5.0 |  |  | no edge shown yet |
| money_level | both | 1895-1432 | 57.0 | 55.7 | 1.2 | -135.02 | -4.1 |  |  | DROP: below break-even |
| sharp_gap | both | 1519-1652 | 47.9 | 48.1 | -0.2 | -210.68 | -6.6 |  |  | DROP: below break-even |
| money_moving | both | 1525-1648 | 48.1 | 48.3 | -0.2 | -210.85 | -6.6 |  |  | DROP: below break-even |
| pin_value | both | 645-607 | 51.5 | 49.3 | 2.3 | +4.74 | 0.4 |  |  | no edge shown yet |
| consensus_gap | both | 546-443 | 55.2 | 54.2 | 1.0 | -42.67 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 678-663 | 50.6 | 49.3 | 1.3 | +3.81 | 0.3 |  |  | no edge shown yet |
| money_delta+money_moving | both | 386-507 | 43.2 | 42.4 | 0.9 | -32.04 | -3.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 384-501 | 43.4 | 42.3 | 1.1 | -27.69 | -3.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1476-1608 | 47.9 | 48.1 | -0.2 | -199.96 | -6.5 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 384-219 | 63.7 | 61.4 | 2.2 | -8.83 | -1.5 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 463-676 | 40.6 | 41.1 | -0.5 | -82.4 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 241-279 | 46.3 | 42.5 | 3.8 | +30.56 | 5.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 179-129 | 58.1 | 55.4 | 2.7 | -5.5 | -1.8 |  |  | no edge shown yet |
| follow_move+money_level | both | 760-567 | 57.3 | 56.2 | 1.1 | -51.57 | -3.9 |  |  | DROP: below break-even |
| money_level+money_moving | both | 967-831 | 53.8 | 53.3 | 0.5 | -93.09 | -5.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 961-830 | 53.7 | 53.1 | 0.6 | -94.1 | -5.3 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 228-215 | 51.5 | 52.1 | -0.6 | -22.89 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 135-105 | 56.2 | 53.4 | 2.8 | +10.77 | 4.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 165-154 | 51.7 | 48.6 | 3.2 | +11.54 | 3.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 228-217 | 51.2 | 51.5 | -0.3 | -22.24 | -5.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 727-794 | 47.8 | 47.9 | -0.1 | -84.9 | -5.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 234-187 | 55.6 | 49.9 | 5.7 | +32.17 | 7.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 724-802 | 47.4 | 47.7 | -0.2 | -90.58 | -5.9 |  |  | DROP: below break-even |
| money_level+pin_move | both | 460-404 | 53.2 | 53.5 | -0.3 | -34.1 | -3.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 327-303 | 51.9 | 50.4 | 1.5 | -17.84 | -2.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 487-508 | 48.9 | 47.6 | 1.3 | -0.94 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 295-288 | 50.6 | 48.6 | 2.0 | -0.0 | -0.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 300-274 | 52.3 | 49.9 | 2.3 | -5.89 | -1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 480-517 | 48.1 | 47.5 | 0.7 | -13.09 | -1.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 299-296 | 50.3 | 48.7 | 1.5 | -4.56 | -0.8 |  |  | no edge shown yet |
| follow_move+money_delta | both | 251-331 | 43.1 | 43.3 | -0.2 | -49.73 | -8.5 |  |  | no edge shown yet |
| money_delta+pin_move | both | 175-195 | 47.3 | 44.5 | 2.8 | +0.61 | 0.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 148-222 | 40.0 | 40.3 | -0.3 | -36.41 | -9.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 329-447 | 42.4 | 41.5 | 0.9 | -39.15 | -5.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 256-371 | 40.8 | 40.6 | 0.3 | -32.66 | -5.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 323-435 | 42.6 | 41.6 | 1.0 | -33.81 | -4.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 212-323 | 39.6 | 39.4 | 0.2 | -25.53 | -4.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 256-377 | 40.4 | 40.5 | -0.1 | -38.04 | -6.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 329-447 | 42.4 | 41.5 | 0.9 | -39.15 | -5.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 119-131 | 47.6 | 47.0 | 0.6 | -16.54 | -6.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 30-52 | 36.6 | 39.3 | -2.7 | -22.41 | -27.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 30-30 | 50.0 | 39.6 | 10.4 | -0.06 | -0.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 163-240 | 40.4 | 41.2 | -0.7 | -40.68 | -10.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 24-31 | 43.6 | 40.2 | 3.4 | -6.15 | -11.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 55-51 | 51.9 | 46.1 | 5.8 | +0.46 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 228-298 | 43.3 | 40.6 | 2.7 | -3.08 | -0.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 231-309 | 42.8 | 40.6 | 2.2 | -10.92 | -2.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 90-97 | 48.1 | 46.5 | 1.7 | -12.72 | -6.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 57-50 | 53.3 | 40.6 | 12.7 | +28.44 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 194-227 | 46.1 | 41.2 | 4.9 | +29.9 | 7.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 116-168 | 40.8 | 40.2 | 0.6 | -23.31 | -8.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 222-244 | 47.6 | 42.4 | 5.2 | +37.1 | 8.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 198-210 | 48.5 | 42.9 | 5.6 | +41.76 | 10.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 129-169 | 43.3 | 39.1 | 4.2 | +26.55 | 8.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 194-227 | 46.1 | 41.2 | 4.9 | +29.9 | 7.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 112-88 | 56.0 | 47.1 | 8.9 | +34.47 | 17.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 68-66 | 50.7 | 48.4 | 2.4 | +6.41 | 4.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 58-43 | 57.4 | 48.1 | 9.4 | +10.37 | 10.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | both | 62-55 | 53.0 | 46.3 | 6.7 | +2.77 | 2.4 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 138-348 | 28.4 | 29.1 | -0.7 | -55.25 | -11.4 |  |  | no edge shown yet |
| rlm_quiet | spread | 105-110 | 48.8 | 51.1 | -2.3 | -12.38 | -5.8 |  |  | no edge shown yet |
| rlm_quiet | total | 220-218 | 50.2 | 49.6 | 0.6 | -14.77 | -3.4 |  |  | no edge shown yet |
| pin_move | moneyline | 220-239 | 47.9 | 47.0 | 0.9 | +16.69 | 3.6 |  |  | no edge shown yet |
| pin_move | spread | 340-328 | 50.9 | 50.3 | 0.6 | -17.94 | -2.7 |  |  | no edge shown yet |
| pin_move | total | 359-338 | 51.5 | 50.0 | 1.5 | -11.5 | -1.6 |  |  | no edge shown yet |
| money_delta | moneyline | 119-257 | 31.6 | 30.2 | 1.5 | -22.68 | -6.0 |  |  | no edge shown yet |
| money_delta | spread | 163-170 | 48.9 | 50.7 | -1.7 | -21.98 | -6.6 |  |  | no edge shown yet |
| money_delta | total | 231-195 | 54.2 | 49.7 | 4.5 | +16.86 | 4.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 67-182 | 26.9 | 29.7 | -2.8 | -34.3 | -13.8 |  |  | DROP: below break-even |
| pin_rlm | spread | 43-34 | 55.8 | 50.6 | 5.2 | +5.0 | 6.5 |  |  | no edge shown yet |
| pin_rlm | total | 121-93 | 56.5 | 49.6 | 6.9 | +18.38 | 8.6 |  |  | no edge shown yet |
| follow_move | moneyline | 488-523 | 48.3 | 48.6 | -0.3 | -92.88 | -9.2 |  |  | DROP: below break-even |
| follow_move | spread | 421-407 | 50.8 | 50.3 | 0.5 | -19.8 | -2.4 |  |  | no edge shown yet |
| follow_move | total | 519-498 | 51.0 | 50.0 | 1.1 | -24.83 | -2.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 88-230 | 27.7 | 29.4 | -1.8 | -43.21 | -13.6 |  |  | DROP: below break-even |
| rlm_ratio | spread | 56-55 | 50.5 | 50.7 | -0.3 | -3.92 | -3.5 |  |  | no edge shown yet |
| rlm_ratio | total | 185-162 | 53.3 | 49.7 | 3.7 | +7.98 | 2.3 |  |  | no edge shown yet |
| money_level | moneyline | 757-333 | 69.4 | 67.6 | 1.8 | -59.68 | -5.5 |  |  | DROP: below break-even |
| money_level | spread | 555-498 | 52.7 | 49.5 | 3.2 | +2.23 | 0.2 |  |  | no edge shown yet |
| money_level | total | 583-601 | 49.2 | 50.3 | -1.1 | -77.57 | -6.6 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 429-576 | 42.7 | 44.2 | -1.5 | -124.09 | -12.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 518-517 | 50.0 | 49.8 | 0.2 | -48.89 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | total | 572-559 | 50.6 | 49.9 | 0.6 | -37.69 | -3.3 |  |  | no edge shown yet |
| money_moving | moneyline | 434-567 | 43.4 | 44.8 | -1.4 | -120.3 | -12.0 |  |  | DROP: below break-even |
| money_moving | spread | 522-513 | 50.4 | 49.9 | 0.6 | -41.22 | -4.0 |  |  | no edge shown yet |
| money_moving | total | 569-568 | 50.0 | 49.9 | 0.1 | -49.33 | -4.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 26-62 | 29.5 | 38.8 | -9.2 | +2.43 | 2.8 |  |  | no edge shown yet |
| pin_value | spread | 283-264 | 51.7 | 50.0 | 1.8 | -18.13 | -3.3 |  |  | no edge shown yet |
| pin_value | total | 336-281 | 54.5 | 50.1 | 4.4 | +20.44 | 3.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 298-239 | 55.5 | 57.8 | -2.3 | -57.04 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 101-90 | 52.9 | 49.7 | 3.2 | -2.84 | -1.5 |  |  | no edge shown yet |
| consensus_gap | total | 147-114 | 56.3 | 50.1 | 6.2 | +17.21 | 6.6 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 250-103 | 70.8 | 69.6 | 1.3 | -9.98 | -2.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 178-192 | 48.1 | 46.9 | 1.2 | +17.77 | 4.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 138-348 | 28.4 | 29.1 | -0.7 | -55.25 | -11.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 73-117 | 38.4 | 29.2 | 9.3 | +37.15 | 19.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 95-76 | 55.6 | 59.7 | -4.1 | -26.72 | -15.6 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 312-148 | 67.8 | 67.7 | 0.1 | -38.72 | -8.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 406-550 | 42.5 | 44.1 | -1.6 | -113.31 | -11.9 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 208-299 | 41.0 | 43.5 | -2.5 | -63.67 | -12.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 202-299 | 40.3 | 42.8 | -2.5 | -64.12 | -12.8 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 290-174 | 62.5 | 63.1 | -0.6 | -46.53 | -10.0 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 283-173 | 62.1 | 62.6 | -0.6 | -48.44 | -10.6 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 88-230 | 27.7 | 29.4 | -1.8 | -43.21 | -13.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 75-203 | 27.0 | 28.8 | -1.8 | -31.43 | -11.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 86-222 | 27.9 | 29.5 | -1.5 | -38.23 | -12.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 70-191 | 26.8 | 28.5 | -1.7 | -24.51 | -9.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 77-203 | 27.5 | 28.6 | -1.1 | -28.95 | -10.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 88-230 | 27.7 | 29.4 | -1.8 | -43.21 | -13.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 109-119 | 47.8 | 54.2 | -6.3 | -32.19 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-37 | 14.0 | 29.5 | -15.5 | -28.97 | -67.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 6-23 | 20.7 | 28.5 | -7.8 | -14.49 | -50.0 |  |  | keep collecting (29/30) |
| consensus_gap+sharp_gap | moneyline | 106-119 | 47.1 | 53.2 | -6.0 | -32.15 | -14.3 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 30.1 | -4.1 | -10.3 | -38.1 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | moneyline | 10-19 | 34.5 | 35.9 | -1.4 | -8.58 | -29.6 |  |  | keep collecting (29/30) |
| money_moving+pin_rlm | moneyline | 66-174 | 27.5 | 29.6 | -2.1 | -27.6 | -11.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 67-182 | 26.9 | 29.7 | -2.8 | -34.3 | -13.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 14-27 | 34.1 | 39.0 | -4.8 | +5.94 | 14.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 13-30 | 30.2 | 34.5 | -4.3 | -15.69 | -36.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 56-35 | 61.5 | 58.7 | 2.8 | +11.12 | 12.2 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 112-74 | 60.2 | 66.0 | -5.8 | -17.54 | -9.4 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 17-34 | 33.3 | 30.2 | 3.2 | +8.66 | 17.0 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 60-152 | 28.3 | 31.3 | -3.0 | -45.94 | -21.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 59-122 | 32.6 | 29.7 | 2.9 | +10.88 | 6.0 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 103-237 | 30.3 | 29.9 | 0.4 | -20.12 | -5.9 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 35-73 | 32.4 | 30.9 | 1.5 | -4.98 | -4.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 34-105 | 24.5 | 30.0 | -5.6 | -35.48 | -25.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 48-126 | 27.6 | 29.2 | -1.6 | -32.64 | -18.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 46-133 | 25.7 | 30.2 | -4.5 | -40.99 | -22.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 104-234 | 30.8 | 29.8 | 1.0 | -16.08 | -4.8 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 95-146 | 39.4 | 40.1 | -0.7 | +5.11 | 2.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 58-117 | 33.1 | 30.0 | 3.2 | +13.72 | 7.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 51-93 | 35.4 | 30.0 | 5.4 | +23.96 | 16.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 92-151 | 37.9 | 39.5 | -1.6 | +0.55 | 0.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 48-102 | 32.0 | 28.5 | 3.5 | +18.91 | 12.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 59-122 | 32.6 | 29.7 | 2.9 | +10.88 | 6.0 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-14 | 26.3 | 44.3 | -18.0 | +0.94 | 4.9 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 28.5 | -1.2 | +5.6 | 50.9 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 21-30 | 41.2 | 35.2 | 5.9 | -4.21 | -8.3 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 61.7 | -25.4 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-18 | 30.8 | 45.0 | -14.3 | -9.13 | -35.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | moneyline | 7-21 | 25.0 | 28.5 | -3.5 | +7.38 | 26.4 |  |  | keep collecting (28/30) |
| money_moving+pin_value | moneyline | 13-36 | 26.5 | 34.6 | -8.1 | +2.14 | 4.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 13-38 | 25.5 | 36.1 | -10.6 | +0.14 | 0.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-17 | 15.0 | 28.5 | -13.5 | -12.36 | -61.8 |  |  | keep collecting (20/30) |
| pin_value+rlm_ratio | moneyline | 2-7 | 22.2 | 28.5 | -6.3 | -4.0 | -44.4 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 229-212 | 51.9 | 50.4 | 1.5 | -1.91 | -0.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 516-511 | 50.2 | 49.9 | 0.4 | -44.63 | -4.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | spread | 105-110 | 48.8 | 51.1 | -2.3 | -12.38 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 404-374 | 51.9 | 49.6 | 2.3 | -9.37 | -1.2 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 405-379 | 51.7 | 49.6 | 2.1 | -13.54 | -1.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 59-64 | 48.0 | 51.2 | -3.2 | -9.23 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 72-63 | 53.3 | 49.8 | 3.5 | -0.81 | -0.6 |  |  | no edge shown yet |
| follow_move+money_level | spread | 189-163 | 53.7 | 49.9 | 3.8 | +9.71 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 203-185 | 52.3 | 50.3 | 2.0 | +0.38 | 0.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 201-189 | 51.5 | 50.3 | 1.3 | -5.44 | -1.4 |  |  | no edge shown yet |
| money_level+pin_move | spread | 166-145 | 53.4 | 49.9 | 3.5 | +4.97 | 1.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 178-160 | 52.7 | 50.2 | 2.5 | +0.89 | 0.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 176-161 | 52.2 | 50.2 | 2.0 | -1.93 | -0.6 |  |  | no edge shown yet |
| money_delta+money_level | spread | 52-52 | 50.0 | 50.2 | -0.2 | -5.22 | -5.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 104-113 | 47.9 | 50.6 | -2.6 | -19.18 | -8.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 101-111 | 47.6 | 50.5 | -2.9 | -19.86 | -9.4 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 47-42 | 52.8 | 49.2 | 3.6 | -1.51 | -1.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 46-46 | 50.0 | 49.6 | 0.4 | -6.2 | -6.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 47-46 | 50.5 | 49.6 | 0.9 | -5.37 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 134-121 | 52.5 | 49.5 | 3.1 | -5.25 | -2.1 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 130-128 | 50.4 | 49.8 | 0.6 | -15.15 | -5.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 131-129 | 50.4 | 49.8 | 0.6 | -15.31 | -5.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 69-69 | 50.0 | 50.9 | -0.9 | -5.64 | -4.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 56-55 | 50.5 | 50.7 | -0.3 | -3.92 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 22-28 | 44.0 | 51.0 | -7.0 | -8.03 | -16.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 56-55 | 50.5 | 50.7 | -0.3 | -3.92 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 56-55 | 50.5 | 50.7 | -0.3 | -3.92 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 86-61 | 58.5 | 50.3 | 8.2 | +14.6 | 9.9 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 127-115 | 52.5 | 50.3 | 2.2 | -3.95 | -1.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 34-32 | 51.5 | 50.1 | 1.4 | -2.42 | -3.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 28-15 | 65.1 | 49.9 | 15.2 | +9.29 | 21.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | spread | 7-5 | 58.3 | 51.4 | 6.9 | +1.09 | 9.1 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 16-21 | 43.2 | 51.4 | -8.1 | -6.89 | -18.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 29-32 | 47.5 | 51.2 | -3.6 | -5.22 | -8.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 33-36 | 47.8 | 51.2 | -3.4 | -5.8 | -8.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 16-16 | 50.0 | 51.5 | -1.5 | -1.33 | -4.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 31-37 | 45.6 | 51.2 | -5.6 | -8.62 | -12.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-8 | 60.0 | 50.7 | 9.3 | +2.47 | 12.3 |  |  | keep collecting (20/30) |
| money_delta+pin_move | spread | 54-52 | 50.9 | 50.9 | 0.1 | -3.17 | -3.0 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 45-32 | 58.4 | 50.6 | 7.8 | +7.65 | 9.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 43-34 | 55.8 | 50.6 | 5.2 | +5.0 | 6.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 43-34 | 55.8 | 50.6 | 5.2 | +5.0 | 6.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 16-12 | 57.1 | 50.6 | 6.5 | +2.11 | 7.5 |  |  | keep collecting (28/30) |
| pin_rlm+sharp_gap | spread | 43-34 | 55.8 | 50.6 | 5.2 | +5.0 | 6.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-1 | 83.3 | 51.4 | 31.9 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 33-29 | 53.2 | 50.3 | 2.9 | +1.05 | 1.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 41-32 | 56.2 | 50.7 | 5.5 | +5.28 | 7.2 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 13-9 | 59.1 | 50.8 | 8.3 | +2.47 | 11.2 |  |  | keep collecting (22/30) |
| follow_move+pin_rlm | spread | 33-26 | 55.9 | 50.7 | 5.2 | +4.1 | 6.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 20-17 | 54.1 | 51.0 | 3.1 | +1.16 | 3.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 13-10 | 56.5 | 51.4 | 5.1 | +1.93 | 8.4 |  |  | keep collecting (23/30) |
| pin_rlm+rlm_ratio | spread | 33-26 | 55.9 | 50.7 | 5.2 | +4.1 | 6.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 22-14 | 61.1 | 50.1 | 11.0 | +5.95 | 16.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 179-157 | 53.3 | 49.7 | 3.6 | +7.25 | 2.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 179-156 | 53.4 | 49.7 | 3.7 | +8.25 | 2.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 554-547 | 50.3 | 49.9 | 0.4 | -42.02 | -3.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 220-218 | 50.2 | 49.6 | 0.6 | -14.77 | -3.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 56-38 | 59.6 | 50.1 | 9.4 | +11.92 | 12.7 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 87-74 | 54.0 | 50.4 | 3.7 | +2.65 | 1.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 73-50 | 59.3 | 50.1 | 9.3 | +15.51 | 12.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 45-38 | 54.2 | 50.1 | 4.1 | +2.07 | 2.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 79-64 | 55.2 | 50.1 | 5.1 | +6.41 | 4.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 75-52 | 59.1 | 50.1 | 9.0 | +15.28 | 12.0 |  |  | no edge shown yet |
| follow_move+money_level | total | 259-256 | 50.3 | 50.3 | 0.0 | -22.56 | -4.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 316-310 | 50.5 | 49.9 | 0.6 | -21.61 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 271-259 | 51.1 | 50.0 | 1.2 | -12.05 | -2.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 143-112 | 56.1 | 50.1 | 6.0 | +16.63 | 6.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 321-314 | 50.6 | 49.9 | 0.6 | -21.02 | -3.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 273-283 | 49.1 | 50.2 | -1.1 | -37.2 | -6.7 |  |  | DROP: below break-even |
| money_level+pin_move | total | 182-185 | 49.6 | 50.3 | -0.7 | -21.53 | -5.9 |  |  | no edge shown yet |
| money_level+pin_value | total | 185-168 | 52.4 | 50.3 | 2.1 | -3.52 | -1.0 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 273-278 | 49.5 | 50.2 | -0.7 | -32.12 | -5.8 |  |  | no edge shown yet |
| money_moving+pin_move | total | 214-202 | 51.4 | 49.9 | 1.5 | -6.94 | -1.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 152-124 | 55.1 | 50.0 | 5.0 | +13.01 | 4.7 |  |  | no edge shown yet |
| pin_move+pin_value | total | 165-141 | 53.9 | 50.1 | 3.9 | +7.19 | 2.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 212-205 | 50.8 | 49.9 | 0.9 | -11.72 | -2.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 155-129 | 54.6 | 50.0 | 4.5 | +10.62 | 3.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 122-110 | 52.6 | 49.7 | 2.9 | +1.86 | 0.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 86-70 | 55.1 | 49.7 | 5.4 | +8.77 | 5.6 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 71-64 | 52.6 | 49.6 | 3.0 | +1.45 | 1.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 109-98 | 52.7 | 49.6 | 3.0 | +2.64 | 1.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 185-162 | 53.3 | 49.7 | 3.7 | +7.98 | 2.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 95-79 | 54.6 | 49.7 | 4.9 | +8.35 | 4.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 148-132 | 52.9 | 49.6 | 3.3 | +4.57 | 1.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 181-158 | 53.4 | 49.7 | 3.7 | +8.34 | 2.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 126-116 | 52.1 | 49.6 | 2.5 | +0.31 | 0.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 148-137 | 51.9 | 49.6 | 2.3 | -0.47 | -0.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 185-162 | 53.3 | 49.7 | 3.7 | +7.98 | 2.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 28-8 | 77.8 | 49.8 | 28.0 | +17.31 | 48.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 17-10 | 63.0 | 49.6 | 13.3 | +5.47 | 20.3 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | total | 19-6 | 76.0 | 49.7 | 26.3 | +11.12 | 44.5 |  |  | keep collecting (25/30) |
| money_delta+pin_value | total | 60-35 | 63.2 | 49.7 | 13.4 | +19.43 | 20.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 49-37 | 57.0 | 49.6 | 7.4 | +7.7 | 9.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 43-27 | 61.4 | 49.7 | 11.7 | +11.9 | 17.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 102-79 | 56.4 | 49.6 | 6.7 | +14.93 | 8.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 46-49 | 48.4 | 49.9 | -1.4 | -7.11 | -7.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 62-46 | 57.4 | 49.6 | 7.8 | +11.01 | 10.2 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 23-18 | 56.1 | 49.7 | 6.4 | +3.1 | 7.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 44-38 | 53.7 | 49.8 | 3.8 | +1.91 | 2.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 119-90 | 56.9 | 49.6 | 7.3 | +19.52 | 9.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 121-93 | 56.5 | 49.6 | 6.9 | +18.38 | 8.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 106-85 | 55.5 | 49.7 | 5.8 | +12.53 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 102-79 | 56.4 | 49.6 | 6.7 | +14.93 | 8.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 121-93 | 56.5 | 49.6 | 6.9 | +18.38 | 8.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 68-57 | 54.4 | 49.6 | 4.8 | +5.72 | 4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-5 | 68.8 | 49.7 | 19.1 | +4.94 | 30.9 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 43-26 | 62.3 | 49.6 | 12.7 | +13.02 | 18.9 |  |  | PROMOTE: beats break-even and its own base rate |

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
| rlm_quiet | both | 73-89 | 45.1 | 36.7 | 8.4 | +30.4 | 18.8 | 0.35 | 41.4 | PROMOTE: beats break-even and its own base rate |
| pin_move | both | 25-42 | 37.3 | 50.6 | -13.3 | -19.05 | -28.4 | 0.32 | 46.3 | DROP: below break-even |
| money_delta | both | 13-13 | 50.0 | 39.9 | 10.1 | +4.16 | 16.0 | 0.83 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1340-1216 | 52.4 | 50.3 | 2.1 | -65.62 | -2.6 | 0.08 | 39.2 | no edge shown yet |
| rlm_ratio | both | 50-39 | 56.2 | 37.5 | 18.7 | +48.1 | 54.0 | 0.4 | 51.7 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 277-184 | 60.1 | 58.7 | 1.4 | -22.06 | -4.8 | -0.23 | 37.7 | no edge shown yet |
| sharp_gap | both | 229-198 | 53.6 | 49.1 | 4.6 | +17.69 | 4.1 | 0.11 | 41.7 | no edge shown yet |
| money_moving | both | 161-141 | 53.3 | 50.1 | 3.3 | +18.41 | 6.1 | 0.34 | 45.7 | no edge shown yet |
| pin_value | both | 60-65 | 48.0 | 49.8 | -1.8 | -11.63 | -9.3 | 0.08 | 37.6 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.2 | -31.2 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 663-671 | 49.7 | 51.3 | -1.6 | -104.91 | -7.9 | 0.46 | 46.8 | DROP: below break-even |
| consensus_gap+follow_move | both | 95-73 | 56.5 | 54.7 | 1.8 | +4.93 | 2.9 | 0.87 | 54.8 | no edge shown yet |
| consensus_gap+money_level | both | 71-48 | 59.7 | 64.5 | -4.8 | -13.59 | -11.4 | -0.12 | 38.7 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-28 | 50.0 | 53.5 | -3.5 | -2.48 | -4.4 | 0.83 | 53.6 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-54 | 46.5 | 53.0 | -6.5 | -19.59 | -19.4 | 0.26 | 41.6 | DROP: below break-even |
| money_level+money_moving | both | 92-62 | 59.7 | 56.4 | 3.3 | +1.14 | 0.7 | 0.2 | 48.7 | no edge shown yet |
| money_level+sharp_gap | both | 156-100 | 60.9 | 56.1 | 4.8 | -2.1 | -0.8 | -0.1 | 39.5 | no edge shown yet |
| money_moving+sharp_gap | both | 96-83 | 53.6 | 47.6 | 6.0 | +30.77 | 17.2 | 0.41 | 48.6 | no edge shown yet |
| follow_move+money_level | both | 136-56 | 70.8 | 59.2 | 11.6 | +19.06 | 9.9 | 0.04 | 42.7 | no edge shown yet |
| follow_move+money_delta | both | 8-8 | 50.0 | 40.5 | 9.5 | +4.68 | 29.2 | 1.07 | 62.5 | keep collecting (16/30) |
| follow_move+money_moving | both | 84-58 | 59.2 | 49.4 | 9.8 | +39.0 | 27.5 | 0.63 | 50.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 120-72 | 62.5 | 48.4 | 14.1 | +51.97 | 27.1 | 0.33 | 45.3 | !! CHECK: follow_move+sharp_gap early both all sits +14.1 pts from its base (48.4%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.6 | -4.1 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 12-13 | 48.0 | 39.5 | 8.5 | +3.25 | 13.0 | 0.86 | 56.0 | keep collecting (25/30) |
| money_delta+sharp_gap | both | 9-11 | 45.0 | 37.8 | 7.2 | +2.47 | 12.4 | 1.08 | 70.0 | keep collecting (20/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 49.9 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 73-89 | 45.1 | 36.7 | 8.4 | +30.4 | 18.8 | 0.35 | 41.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-30 | 48.3 | 38.1 | 10.1 | +27.56 | 47.5 | 0.53 | 43.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 38-34 | 52.8 | 36.7 | 16.1 | +35.94 | 49.9 | 0.09 | 41.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 50-39 | 56.2 | 37.5 | 18.7 | +48.1 | 54.0 | 0.4 | 51.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-25 | 57.6 | 36.0 | 21.6 | +41.13 | 69.7 | 0.03 | 44.1 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 50-39 | 56.2 | 37.5 | 18.7 | +48.1 | 54.0 | 0.4 | 51.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 25-17 | 59.5 | 36.8 | 22.8 | +40.38 | 96.1 | 0.88 | 57.1 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 8-18 | 30.8 | 50.6 | -19.9 | -10.76 | -41.4 | 0.43 | 42.3 | keep collecting (26/30) |
| follow_move+pin_move | both | 14-17 | 45.2 | 49.2 | -4.1 | -3.23 | -10.4 | 0.23 | 45.2 | no edge shown yet |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 48.6 | 0.3 | -3.94 | -8.4 | 0.24 | 38.3 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.7 | 23.3 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.6 | 40.1 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 35.2 | -18.5 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.8 | -27.8 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 35.2 | -18.5 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.6 | -9.3 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.5 | 24.1 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-9 | 35.7 | 49.9 | -14.1 | -4.49 | -32.1 | 0.14 | 42.9 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-8 | 57.9 | 51.1 | 6.8 | +1.92 | 10.1 | 0.35 | 36.8 | keep collecting (19/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-14 | 48.1 | 39.4 | 8.7 | +4.16 | 15.4 | 1.31 | 74.1 | keep collecting (27/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.6 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 35.2 | -18.5 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.8 | 5.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.6 | -28.0 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-5 | 44.4 | 35.4 | 9.0 | +3.26 | 36.2 | 0.38 | 44.4 | keep collecting (9/30) |
| money_delta+rlm_ratio | both | 5-5 | 50.0 | 36.6 | 13.4 | +4.9 | 49.0 | 1.74 | 80.0 | keep collecting (10/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.4 | 11.3 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 45.0 | -20.0 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-69 | 35.5 | 29.9 | 5.6 | +18.19 | 17.0 | 0.3 | 39.3 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 32-19 | 62.7 | 49.9 | 12.8 | +10.39 | 20.4 | 0.49 | 47.1 | PROMOTE: beats break-even and its own base rate |
| pin_move | moneyline | 6-12 | 33.3 | 52.5 | -19.1 | -6.38 | -35.4 | 0.46 | 55.6 | keep collecting (18/30) |
| pin_move | spread | 5-15 | 25.0 | 49.8 | -24.8 | -10.53 | -52.6 | 0.2 | 30.0 | keep collecting (20/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-8 | 33.3 | 27.8 | 5.5 | +0.99 | 8.2 | 0.38 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 7-5 | 58.3 | 49.9 | 8.4 | +1.3 | 10.8 | 1.42 | 50.0 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 510-418 | 55.0 | 50.7 | 4.2 | -33.44 | -3.6 | 0.01 | 41.5 | no edge shown yet |
| follow_move | spread | 366-363 | 50.2 | 50.2 | -0.0 | -21.09 | -2.9 | -0.05 | 30.9 | no edge shown yet |
| follow_move | total | 464-435 | 51.6 | 50.0 | 1.6 | -11.09 | -1.2 | 0.25 | 43.6 | no edge shown yet |
| rlm_ratio | moneyline | 26-28 | 48.1 | 29.4 | 18.7 | +37.03 | 68.6 | 0.15 | 46.3 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 23-9 | 71.9 | 49.9 | 21.9 | +12.17 | 38.0 | 0.75 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 171-75 | 69.5 | 66.2 | 3.3 | -9.22 | -3.7 | -0.33 | 39.4 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.2 | -5.7 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 96-96 | 50.0 | 50.1 | -0.1 | -9.03 | -4.7 | -0.19 | 34.9 | no edge shown yet |
| sharp_gap | moneyline | 119-106 | 52.9 | 48.3 | 4.6 | +9.49 | 4.2 | -0.07 | 41.8 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.1 | -8.2 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 101-79 | 56.1 | 50.0 | 6.1 | +13.11 | 7.3 | 0.26 | 40.0 | no edge shown yet |
| money_moving | moneyline | 82-69 | 54.3 | 50.1 | 4.2 | +18.29 | 12.1 | 0.26 | 47.0 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.3 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 71-62 | 53.4 | 50.0 | 3.4 | +2.79 | 2.1 | 0.35 | 42.9 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 25-34 | 42.4 | 49.6 | -7.3 | -11.92 | -20.2 | 0.22 | 35.6 | DROP: below break-even |
| pin_value | total | 34-26 | 56.7 | 50.0 | 6.6 | +4.57 | 7.6 | -0.1 | 38.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.0 | -18.7 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 303-345 | 46.8 | 53.0 | -6.3 | -97.86 | -15.1 | 0.41 | 47.4 | DROP: below break-even |
| consensus_gap | spread | 158-137 | 53.6 | 49.3 | 4.2 | +0.03 | 0.0 | 0.28 | 40.3 | no edge shown yet |
| consensus_gap | total | 202-189 | 51.7 | 50.0 | 1.7 | -7.08 | -1.8 | 0.66 | 50.6 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 56-40 | 58.3 | 58.3 | 0.0 | +2.67 | 2.8 | 0.63 | 50.0 | no edge shown yet |
| follow_move+money_level | moneyline | 87-21 | 80.6 | 66.4 | 14.1 | +9.51 | 8.8 | -0.22 | 38.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 68.4 | -3.5 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.1 | -3.8 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-69 | 35.5 | 29.9 | 5.6 | +18.19 | 17.0 | 0.3 | 39.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-28 | 48.1 | 29.4 | 18.7 | +37.03 | 68.6 | 0.15 | 46.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 64-39 | 62.1 | 47.2 | 14.9 | +33.74 | 32.8 | 0.02 | 39.8 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | moneyline | 51-22 | 69.9 | 63.7 | 6.2 | +3.78 | 5.2 | 0.14 | 47.9 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-21 | 46.2 | 28.9 | 17.2 | +30.5 | 78.2 | -0.13 | 41.0 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-26 | 42.2 | 28.8 | 13.4 | +26.54 | 59.0 | -0.15 | 40.0 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-28 | 48.1 | 29.4 | 18.7 | +37.03 | 68.6 | 0.15 | 46.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 48-30 | 61.5 | 48.9 | 12.7 | +33.96 | 43.5 | 0.42 | 44.9 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | moneyline | 15-22 | 40.5 | 31.4 | 9.1 | +23.66 | 63.9 | 0.59 | 45.9 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-11 | 59.3 | 29.4 | 29.8 | +38.11 | 141.1 | 0.78 | 51.9 | keep collecting (27/30) |
| money_moving+sharp_gap | moneyline | 46-43 | 51.7 | 45.3 | 6.4 | +25.2 | 28.3 | 0.29 | 49.4 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.1 | -6.7 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 92-43 | 68.1 | 61.7 | 6.5 | -3.22 | -2.4 | -0.31 | 38.5 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.9 | -13.9 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 33.3 | 16.7 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.8 | 32.2 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.2 | -18.5 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.8 | -27.8 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 35.2 | -18.5 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.4 | -14.4 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.8 | -4.0 | -0.35 | -5.0 | -0.43 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-7 | 53.3 | 30.8 | 22.6 | +6.53 | 43.5 | 0.89 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.2 | -18.5 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.8 | 5.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.5 | -11.9 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.8 | 29.3 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 27.8 | 5.5 | +0.99 | 8.2 | 0.38 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.8 | 22.2 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.8 | 38.9 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 27.8 | 8.6 | +1.99 | 18.1 | 0.42 | 72.7 | keep collecting (11/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.8 | 5.5 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 1-8 | 11.1 | 49.3 | -38.2 | -7.17 | -79.6 | 0.44 | 33.3 | keep collecting (9/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.2 | -3.1 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.3 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.1 | -3.6 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.1 | -12.7 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 48.9 | -7.8 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.5 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 4-10 | 28.6 | 49.4 | -20.9 | -6.44 | -46.0 | 0.86 | 50.0 | keep collecting (14/30) |
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 48.9 | -4.4 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.6 | -29.6 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-2 | 50.0 | 48.0 | 2.0 | -0.26 | -6.5 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 1-3 | 25.0 | 48.0 | -23.0 | -2.09 | -52.3 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.0 | 2.0 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.0 | -1.0 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | total | 9-12 | 42.9 | 50.1 | -7.2 | -4.01 | -19.1 | -0.19 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.67 | -11.1 | 0.73 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | total | 9-12 | 42.9 | 50.0 | -7.2 | -3.85 | -18.4 | 0.1 | 33.3 | keep collecting (21/30) |
| money_level+money_moving | total | 37-33 | 52.9 | 50.0 | 2.8 | +0.69 | 1.0 | 0.09 | 45.7 | no edge shown yet |
| money_level+sharp_gap | total | 57-47 | 54.8 | 50.0 | 4.8 | +4.77 | 4.6 | 0.01 | 39.4 | no edge shown yet |
| money_moving+sharp_gap | total | 45-32 | 58.4 | 50.0 | 8.5 | +8.99 | 11.7 | 0.43 | 44.2 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 49.9 | -21.4 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 43-28 | 60.6 | 50.0 | 10.5 | +11.02 | 15.5 | 0.37 | 49.3 | no edge shown yet |
| follow_move+money_moving | total | 32-23 | 58.2 | 50.0 | 8.2 | +6.32 | 11.5 | 0.85 | 58.2 | no edge shown yet |
| follow_move+sharp_gap | total | 51-27 | 65.4 | 50.0 | 15.4 | +19.69 | 25.2 | 0.68 | 52.6 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 6-5 | 54.5 | 49.9 | 4.6 | +0.39 | 3.6 | 1.55 | 54.5 | keep collecting (11/30) |
| money_delta+sharp_gap | total | 5-4 | 55.6 | 49.9 | 5.6 | +0.48 | 5.4 | 1.89 | 66.7 | keep collecting (9/30) |
| follow_move+rlm_quiet | total | 32-19 | 62.7 | 49.9 | 12.8 | +10.39 | 20.4 | 0.49 | 47.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 49.9 | 11.2 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 18-7 | 72.0 | 49.9 | 22.1 | +9.49 | 38.0 | 0.52 | 44.0 | keep collecting (25/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 35-23 | 60.3 | 50.0 | 10.4 | +8.71 | 15.0 | 1.26 | 63.8 | no edge shown yet |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.6 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 23-9 | 71.9 | 49.9 | 21.9 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.0 | 19.2 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 49.9 | 0.1 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 23-9 | 71.9 | 49.9 | 21.9 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 8-5 | 61.5 | 49.9 | 11.6 | +2.36 | 18.1 | 1.0 | 69.2 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 49.9 | 50.1 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 49.9 | 29.0 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.1 | -21.5 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 50.1 | -50.1 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-1 | 87.5 | 50.0 | 37.5 | +5.37 | 67.1 | 0.5 | 50.0 | keep collecting (8/30) |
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
| rlm_quiet | both | 652-941 | 40.9 | 41.4 | -0.4 | -115.65 | -7.3 |  |  | DROP: below break-even |
| pin_move | both | 1420-1422 | 50.0 | 49.5 | 0.4 | -57.84 | -2.0 |  |  | DROP: below break-even |
| money_delta | both | 835-1054 | 44.2 | 43.7 | 0.5 | -87.26 | -4.6 |  |  | no edge shown yet |
| pin_rlm | both | 372-476 | 43.9 | 41.1 | 2.8 | +12.21 | 1.4 |  |  | no edge shown yet |
| follow_move | both | 2300-2204 | 51.1 | 50.4 | 0.7 | -227.04 | -5.0 |  |  | DROP: below break-even |
| rlm_ratio | both | 532-675 | 44.1 | 42.6 | 1.5 | -35.05 | -2.9 |  |  | no edge shown yet |
| money_level | both | 2996-2256 | 57.0 | 55.6 | 1.4 | -210.19 | -4.0 |  |  | DROP: below break-even |
| sharp_gap | both | 2382-2646 | 47.4 | 47.9 | -0.5 | -330.98 | -6.6 |  |  | DROP: below break-even |
| money_moving | both | 2388-2643 | 47.5 | 48.1 | -0.6 | -340.67 | -6.8 |  |  | DROP: below break-even |
| pin_value | both | 1007-973 | 50.9 | 48.7 | 2.1 | +8.7 | 0.4 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 880-899 | 49.5 | 51.2 | -1.7 | -135.22 | -7.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 308-256 | 54.6 | 53.6 | 1.0 | -18.95 | -3.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 378-460 | 45.1 | 48.5 | -3.4 | -56.08 | -6.7 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 219-193 | 53.2 | 52.3 | 0.9 | +11.49 | 2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 47-73 | 39.2 | 38.6 | 0.6 | +0.88 | 0.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 303-302 | 50.1 | 47.2 | 2.9 | +18.5 | 3.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 55-73 | 43.0 | 39.8 | 3.1 | -1.72 | -1.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 377-466 | 44.7 | 48.0 | -3.3 | -56.42 | -6.7 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1195-1288 | 48.1 | 48.4 | -0.3 | -148.23 | -6.0 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1039-1027 | 50.3 | 49.6 | 0.7 | -32.36 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 303-344 | 46.8 | 42.2 | 4.6 | +33.31 | 5.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 361-309 | 53.9 | 49.5 | 4.4 | +23.3 | 3.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 532-675 | 44.1 | 42.6 | 1.5 | -35.05 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1197-1293 | 48.1 | 48.3 | -0.2 | -143.8 | -5.8 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 790-850 | 48.2 | 48.0 | 0.2 | -35.47 | -2.2 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 363-461 | 44.1 | 41.1 | 3.0 | +18.08 | 2.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 455-475 | 48.9 | 48.1 | 0.8 | -13.51 | -1.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 518-656 | 44.1 | 42.6 | 1.5 | -30.62 | -2.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2303-2563 | 47.3 | 47.9 | -0.6 | -312.75 | -6.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 352-383 | 47.9 | 43.0 | 4.9 | +55.44 | 7.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 460-435 | 51.4 | 49.6 | 1.8 | -13.28 | -1.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 315-326 | 49.1 | 43.9 | 5.3 | +52.85 | 8.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 790-859 | 47.9 | 47.8 | 0.1 | -41.38 | -2.5 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 102-97 | 51.3 | 46.1 | 5.2 | +14.35 | 7.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 303-344 | 46.8 | 42.2 | 4.6 | +33.31 | 5.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 372-476 | 43.9 | 41.1 | 2.8 | +12.21 | 1.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 96-76 | 55.8 | 48.3 | 7.5 | +12.1 | 7.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 461-484 | 48.8 | 48.2 | 0.6 | -17.27 | -1.8 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 532-675 | 44.1 | 42.6 | 1.5 | -35.05 | -2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 404-512 | 44.1 | 44.2 | -0.1 | -73.08 | -8.0 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1571-1372 | 53.4 | 52.9 | 0.5 | -144.51 | -4.9 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1557-1362 | 53.3 | 52.7 | 0.6 | -137.14 | -4.7 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1331-972 | 57.8 | 56.3 | 1.5 | -97.8 | -4.2 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 185-179 | 50.8 | 47.4 | 3.4 | -3.04 | -0.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 590-389 | 60.3 | 60.1 | 0.2 | -34.41 | -3.5 |  |  | no edge shown yet |
| money_level+pin_move | both | 755-681 | 52.6 | 53.3 | -0.7 | -69.16 | -4.8 |  |  | DROP: below break-even |
| money_level+pin_value | both | 505-465 | 52.1 | 50.1 | 1.9 | -25.1 | -2.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 49-99 | 33.1 | 38.1 | -5.0 | -31.48 | -21.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 652-941 | 40.9 | 41.4 | -0.4 | -115.65 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 359-531 | 40.3 | 40.9 | -0.6 | -55.97 | -6.3 |  |  | no edge shown yet |
| money_delta+money_moving | both | 617-847 | 42.1 | 42.4 | -0.3 | -83.41 | -5.7 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 99-162 | 37.9 | 38.5 | -0.6 | -4.33 | -1.7 |  |  | no edge shown yet |
| money_delta+money_level | both | 237-246 | 49.1 | 47.0 | 2.1 | -8.07 | -1.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 182-161 | 53.1 | 47.1 | 6.0 | +28.71 | 8.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+sharp_gap | both | 612-836 | 42.3 | 42.4 | -0.1 | -77.23 | -5.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 294-447 | 39.7 | 39.7 | 0.0 | -33.22 | -4.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 351-523 | 40.2 | 40.9 | -0.7 | -54.5 | -6.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 198-312 | 38.8 | 40.9 | -2.1 | -67.0 | -13.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 331-392 | 45.8 | 42.9 | 2.8 | +22.1 | 3.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 172-235 | 42.3 | 39.5 | 2.8 | +15.91 | 3.9 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 294-340 | 46.4 | 45.3 | 1.1 | -14.41 | -2.3 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 118-97 | 54.9 | 46.3 | 8.6 | +16.71 | 7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 198-268 | 42.5 | 40.9 | 1.5 | -16.88 | -3.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 274-359 | 43.3 | 42.5 | 0.8 | -40.57 | -6.4 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 92-103 | 47.2 | 48.1 | -0.9 | -8.17 | -4.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 192-458 | 29.5 | 28.5 | 1.1 | -57.67 | -8.9 |  |  | no edge shown yet |
| rlm_quiet | spread | 152-157 | 49.2 | 50.9 | -1.7 | -15.86 | -5.1 |  |  | no edge shown yet |
| rlm_quiet | total | 308-326 | 48.6 | 49.9 | -1.4 | -42.13 | -6.6 |  |  | DROP: below break-even |
| pin_move | moneyline | 324-345 | 48.4 | 47.6 | 0.9 | +20.52 | 3.1 |  |  | no edge shown yet |
| pin_move | spread | 535-544 | 49.6 | 50.2 | -0.7 | -56.25 | -5.2 |  |  | DROP: below break-even |
| pin_move | total | 561-533 | 51.3 | 50.0 | 1.3 | -22.11 | -2.0 |  |  | no edge shown yet |
| money_delta | moneyline | 169-426 | 28.4 | 29.4 | -1.0 | -67.41 | -11.3 |  |  | DROP: below break-even |
| money_delta | spread | 288-298 | 49.1 | 50.7 | -1.5 | -36.19 | -6.2 |  |  | DROP: below break-even |
| money_delta | total | 378-330 | 53.4 | 49.9 | 3.4 | +16.34 | 2.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 106-259 | 29.0 | 29.1 | -0.1 | -14.49 | -4.0 |  |  | no edge shown yet |
| pin_rlm | spread | 68-58 | 54.0 | 50.7 | 3.3 | +3.79 | 3.0 |  |  | no edge shown yet |
| pin_rlm | total | 198-159 | 55.5 | 49.9 | 5.5 | +22.91 | 6.4 |  |  | no edge shown yet |
| follow_move | moneyline | 809-728 | 52.6 | 51.2 | 1.5 | -113.01 | -7.4 |  |  | DROP: below break-even |
| follow_move | spread | 671-673 | 49.9 | 50.0 | -0.1 | -58.75 | -4.4 |  |  | DROP: below break-even |
| follow_move | total | 820-803 | 50.5 | 50.0 | 0.5 | -55.28 | -3.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 127-310 | 29.1 | 29.3 | -0.3 | -40.95 | -9.4 |  |  | no edge shown yet |
| rlm_ratio | spread | 98-99 | 49.7 | 50.5 | -0.7 | -9.77 | -5.0 |  |  | no edge shown yet |
| rlm_ratio | total | 307-266 | 53.6 | 49.9 | 3.6 | +15.67 | 2.7 |  |  | no edge shown yet |
| money_level | moneyline | 1180-493 | 70.5 | 68.2 | 2.4 | -84.45 | -5.0 |  |  | DROP: below break-even |
| money_level | spread | 875-833 | 51.2 | 49.5 | 1.8 | -44.21 | -2.6 |  |  | no edge shown yet |
| money_level | total | 941-930 | 50.3 | 50.0 | 0.3 | -81.54 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 635-907 | 41.2 | 43.3 | -2.1 | -177.74 | -11.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 847-835 | 50.4 | 49.8 | 0.6 | -70.03 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | total | 900-904 | 49.9 | 50.0 | -0.1 | -83.21 | -4.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 648-888 | 42.2 | 44.0 | -1.9 | -164.91 | -10.7 |  |  | DROP: below break-even |
| money_moving | spread | 848-834 | 50.4 | 49.8 | 0.6 | -68.22 | -4.1 |  |  | DROP: below break-even |
| money_moving | total | 892-921 | 49.2 | 50.0 | -0.8 | -107.54 | -5.9 |  |  | DROP: below break-even |
| pin_value | moneyline | 44-117 | 27.3 | 35.2 | -7.9 | +12.3 | 7.6 |  |  | no edge shown yet |
| pin_value | spread | 446-414 | 51.9 | 49.9 | 2.0 | -25.86 | -3.0 |  |  | no edge shown yet |
| pin_value | total | 517-442 | 53.9 | 50.0 | 3.9 | +22.26 | 2.3 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 439-518 | 45.9 | 52.4 | -6.5 | -140.97 | -14.7 |  |  | DROP: below break-even |
| consensus_gap | spread | 187-165 | 53.1 | 49.5 | 3.6 | -4.54 | -1.3 |  |  | no edge shown yet |
| consensus_gap | total | 254-216 | 54.0 | 50.0 | 4.0 | +10.3 | 2.2 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 438-258 | 62.9 | 63.1 | -0.2 | -53.77 | -7.7 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 422-255 | 62.3 | 62.7 | -0.4 | -55.3 | -8.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 598-857 | 41.1 | 43.2 | -2.1 | -154.19 | -10.6 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 147-143 | 50.7 | 57.2 | -6.5 | -47.14 | -16.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 13-73 | 15.1 | 29.3 | -14.2 | -37.61 | -43.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 192-458 | 29.5 | 28.5 | 1.1 | -57.67 | -8.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 346-171 | 66.9 | 69.5 | -2.5 | -29.35 | -5.7 |  |  | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 164-276 | 37.3 | 47.5 | -10.2 | -59.94 | -13.6 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 562-227 | 71.2 | 68.8 | 2.5 | -49.92 | -6.3 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 314-408 | 43.5 | 44.8 | -1.3 | -70.83 | -9.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 150-389 | 27.8 | 29.1 | -1.3 | -50.81 | -9.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 149-385 | 27.9 | 29.0 | -1.1 | -47.96 | -9.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 159-281 | 36.1 | 46.4 | -10.2 | -62.78 | -14.3 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 305-407 | 42.8 | 44.1 | -1.2 | -70.69 | -9.9 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 100-270 | 27.0 | 28.3 | -1.2 | -32.31 | -8.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 103-271 | 27.5 | 28.2 | -0.6 | -31.37 | -8.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 84-73 | 53.5 | 56.1 | -2.6 | +13.05 | 8.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-51 | 25.0 | 29.8 | -4.8 | -3.65 | -5.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 10-53 | 15.9 | 29.2 | -13.3 | -21.53 | -34.2 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 262-260 | 50.2 | 48.0 | 2.1 | +24.97 | 4.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 84-162 | 34.1 | 29.4 | 4.7 | +14.18 | 5.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 127-310 | 29.1 | 29.3 | -0.3 | -40.95 | -9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 142-212 | 40.1 | 40.6 | -0.5 | +13.64 | 3.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 104-249 | 29.5 | 29.1 | 0.4 | -7.19 | -2.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 124-298 | 29.4 | 29.4 | 0.0 | -33.37 | -7.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 86-166 | 34.1 | 29.4 | 4.7 | +28.74 | 11.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 97-150 | 39.3 | 28.7 | 10.6 | +47.86 | 19.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 73-124 | 37.1 | 29.8 | 7.2 | +33.07 | 16.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 139-218 | 38.9 | 40.0 | -1.1 | +7.9 | 2.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 63-135 | 31.8 | 28.2 | 3.6 | +15.56 | 7.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 84-162 | 34.1 | 29.4 | 4.7 | +14.18 | 5.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 106-259 | 29.0 | 29.1 | -0.1 | -14.49 | -4.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 95-256 | 27.1 | 28.0 | -1.0 | -25.39 | -7.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 127-310 | 29.1 | 29.3 | -0.3 | -40.95 | -9.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 28-118 | 19.2 | 29.3 | -10.1 | -22.95 | -15.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 27-72 | 27.3 | 34.1 | -6.8 | +7.32 | 7.4 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 51-110 | 31.7 | 30.6 | 1.1 | -6.15 | -3.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 56-152 | 26.9 | 29.5 | -2.6 | -30.85 | -14.8 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-39 | 18.8 | 27.8 | -9.0 | -3.8 | -7.9 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 23-69 | 25.0 | 32.6 | -7.6 | +10.58 | 11.5 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-28 | 33.3 | 40.5 | -7.1 | -2.86 | -6.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-28 | 22.2 | 27.8 | -5.6 | -1.29 | -3.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 23-73 | 24.0 | 33.3 | -9.4 | +6.58 | 6.9 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 84-199 | 29.7 | 30.9 | -1.3 | -52.83 | -18.7 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 35-54 | 39.3 | 33.3 | 6.0 | +0.89 | 1.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 68-171 | 28.5 | 30.0 | -1.6 | -40.79 | -17.1 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 179-117 | 60.5 | 66.2 | -5.7 | -25.31 | -8.5 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 21-29 | 42.0 | 34.0 | 8.0 | -3.81 | -7.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-41 | 38.8 | 35.7 | 3.1 | -9.59 | -14.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 64-161 | 28.4 | 29.0 | -0.5 | -39.4 | -17.5 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.0 | -18.2 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-21 | 25.0 | 40.5 | -15.5 | -3.86 | -13.8 |  |  | keep collecting (28/30) |
| pin_value+rlm_quiet | moneyline | 4-14 | 22.2 | 27.8 | -5.6 | +1.12 | 6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.8 | -4.7 | -5.48 | -42.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 62-42 | 59.6 | 49.2 | 10.4 | +11.2 | 10.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 94-88 | 51.6 | 49.4 | 2.3 | -7.34 | -4.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 59-60 | 49.6 | 49.7 | -0.2 | -9.14 | -7.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 133-108 | 55.2 | 49.5 | 5.6 | +5.97 | 2.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-5 | 64.3 | 50.6 | 13.7 | +2.65 | 18.9 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 94-88 | 51.6 | 49.4 | 2.2 | -7.4 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 363-348 | 51.1 | 49.9 | 1.2 | -17.93 | -2.5 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 352-353 | 49.9 | 50.2 | -0.3 | -30.86 | -4.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 52-46 | 53.1 | 50.7 | 2.4 | +1.45 | 1.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 142-112 | 55.9 | 49.8 | 6.1 | +12.37 | 4.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 98-99 | 49.7 | 50.5 | -0.7 | -9.77 | -5.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 362-351 | 50.8 | 49.9 | 0.9 | -21.61 | -3.0 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 295-291 | 50.3 | 50.0 | 0.3 | -24.11 | -4.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 66-58 | 53.2 | 50.7 | 2.5 | +1.96 | 1.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 210-208 | 50.2 | 49.6 | 0.6 | -26.15 | -6.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 96-98 | 49.5 | 50.4 | -1.0 | -10.7 | -5.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 837-824 | 50.4 | 49.8 | 0.6 | -68.14 | -4.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 68-58 | 54.0 | 50.7 | 3.3 | +3.79 | 3.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 200-196 | 50.5 | 50.1 | 0.4 | -20.66 | -5.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 63-59 | 51.6 | 50.6 | 1.0 | -1.67 | -1.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 296-292 | 50.3 | 50.0 | 0.3 | -24.2 | -4.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 23-22 | 51.1 | 50.6 | 0.5 | -1.77 | -3.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 52-46 | 53.1 | 50.7 | 2.4 | +1.45 | 1.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 68-58 | 54.0 | 50.7 | 3.3 | +3.79 | 3.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-17 | 54.1 | 50.3 | 3.8 | +0.46 | 1.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 211-209 | 50.2 | 49.7 | 0.6 | -26.38 | -6.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 98-99 | 49.7 | 50.5 | -0.7 | -9.77 | -5.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 342-329 | 51.0 | 49.6 | 1.4 | -18.02 | -2.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 54-57 | 48.6 | 50.1 | -1.4 | -8.08 | -7.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 656-628 | 51.1 | 49.5 | 1.6 | -36.43 | -2.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 104-89 | 53.9 | 49.1 | 4.8 | +0.21 | 0.1 |  |  | no edge shown yet |
| money_level+money_moving | spread | 654-624 | 51.2 | 49.5 | 1.7 | -34.18 | -2.7 |  |  | no edge shown yet |
| money_level+pin_move | spread | 273-275 | 49.8 | 49.8 | 0.0 | -28.52 | -5.2 |  |  | no edge shown yet |
| money_level+pin_value | spread | 221-209 | 51.4 | 49.4 | 2.0 | -18.17 | -4.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-22 | 54.2 | 50.5 | 3.7 | +0.38 | 0.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 107-118 | 47.6 | 50.6 | -3.1 | -20.26 | -9.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 93-93 | 50.0 | 50.1 | -0.1 | -9.3 | -5.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 174-190 | 47.8 | 50.5 | -2.7 | -33.03 | -9.1 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 78-59 | 56.9 | 50.5 | 6.4 | +9.44 | 6.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 170-186 | 47.8 | 50.4 | -2.7 | -32.7 | -9.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 152-157 | 49.2 | 50.9 | -1.7 | -15.86 | -5.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 31-21 | 59.6 | 51.2 | 8.5 | +7.36 | 14.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 54-49 | 52.4 | 51.0 | 1.4 | +0.45 | 0.4 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 36-25 | 59.0 | 50.2 | 8.8 | +7.52 | 12.3 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 90-99 | 47.6 | 50.8 | -3.2 | -17.26 | -9.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 38-55 | 40.9 | 50.5 | -9.6 | -20.81 | -22.4 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 33-34 | 49.3 | 50.8 | -1.6 | -4.14 | -6.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 43-51 | 45.7 | 51.0 | -5.3 | -11.29 | -12.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 55-48 | 53.4 | 51.0 | 2.4 | +2.32 | 2.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 85-87 | 49.4 | 51.1 | -1.6 | -8.08 | -4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 19-13 | 59.4 | 51.4 | 8.0 | +4.49 | 14.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-8 | 52.9 | 51.1 | 1.9 | -0.24 | -1.4 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | spread | 20-25 | 44.4 | 50.8 | -6.4 | -7.41 | -16.5 |  |  | no edge shown yet |
| follow_move+money_delta | total | 213-195 | 52.2 | 49.9 | 2.3 | +0.01 | 0.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 479-490 | 49.4 | 50.0 | -0.6 | -56.56 | -5.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 479-479 | 50.0 | 50.0 | -0.0 | -45.41 | -4.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 868-882 | 49.6 | 50.0 | -0.4 | -90.42 | -5.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 140-129 | 52.0 | 50.1 | 2.0 | -5.27 | -2.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 76-60 | 55.9 | 50.0 | 5.9 | +7.59 | 5.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 143-122 | 54.0 | 50.0 | 3.9 | +5.21 | 2.0 |  |  | no edge shown yet |
| follow_move+money_moving | total | 518-532 | 49.3 | 50.0 | -0.7 | -59.48 | -5.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 530-535 | 49.8 | 50.0 | -0.2 | -51.49 | -4.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 303-289 | 51.2 | 50.0 | 1.2 | -15.34 | -2.6 |  |  | no edge shown yet |
| money_level+pin_value | total | 271-240 | 53.0 | 50.1 | 3.0 | +1.45 | 0.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 246-211 | 53.8 | 50.0 | 3.8 | +10.24 | 2.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 308-326 | 48.6 | 49.9 | -1.4 | -42.13 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 353-347 | 50.4 | 50.0 | 0.4 | -25.0 | -3.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 202-211 | 48.9 | 49.9 | -1.0 | -25.06 | -6.1 |  |  | no edge shown yet |
| money_delta+money_moving | total | 293-268 | 52.2 | 49.9 | 2.3 | +0.43 | 0.1 |  |  | no edge shown yet |
| follow_move+money_level | total | 427-416 | 50.7 | 50.0 | 0.6 | -29.85 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_value | total | 212-176 | 54.6 | 50.0 | 4.6 | +14.79 | 3.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 222-198 | 52.9 | 50.0 | 2.9 | +2.06 | 0.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 227-202 | 52.9 | 50.0 | 2.9 | +2.53 | 0.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 120-96 | 55.6 | 50.0 | 5.5 | +11.2 | 5.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 124-97 | 56.1 | 50.0 | 6.1 | +13.76 | 6.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 99-71 | 58.2 | 50.0 | 8.2 | +17.0 | 10.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 45-22 | 67.2 | 50.0 | 17.2 | +18.24 | 27.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 27-18 | 60.0 | 50.0 | 10.0 | +6.37 | 14.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 91-100 | 47.6 | 49.9 | -2.3 | -16.31 | -8.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 293-265 | 52.5 | 49.9 | 2.6 | +3.43 | 0.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 196-205 | 48.9 | 49.9 | -1.1 | -24.51 | -6.1 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 109-99 | 52.4 | 50.0 | 2.4 | +0.33 | 0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 153-131 | 53.9 | 49.9 | 3.9 | +9.0 | 3.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 355-349 | 50.4 | 50.0 | 0.4 | -25.09 | -3.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 425-414 | 50.7 | 50.0 | 0.7 | -26.47 | -3.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 68-64 | 51.5 | 49.9 | 1.6 | -1.88 | -1.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-13 | 61.8 | 50.0 | 11.8 | +5.81 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 36-15 | 70.6 | 50.0 | 20.6 | +17.16 | 33.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 167-136 | 55.1 | 49.9 | 5.2 | +17.68 | 5.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 307-266 | 53.6 | 49.9 | 3.6 | +15.67 | 2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 61-43 | 58.7 | 49.9 | 8.7 | +13.0 | 12.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 105-81 | 56.5 | 50.0 | 6.5 | +14.63 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 193-154 | 55.6 | 49.9 | 5.7 | +23.31 | 6.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 298-260 | 53.4 | 49.9 | 3.5 | +13.44 | 2.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 198-159 | 55.5 | 49.9 | 5.5 | +22.91 | 6.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 179-143 | 55.6 | 49.9 | 5.6 | +21.45 | 6.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 71-47 | 60.2 | 49.9 | 10.2 | +17.42 | 14.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 167-136 | 55.1 | 49.9 | 5.2 | +17.68 | 5.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 198-159 | 55.5 | 49.9 | 5.5 | +22.91 | 6.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 73-49 | 59.8 | 50.0 | 9.9 | +17.12 | 14.0 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 307-266 | 53.6 | 49.9 | 3.6 | +15.67 | 2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 109-82 | 57.1 | 49.9 | 7.1 | +18.12 | 9.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 168-133 | 55.8 | 49.9 | 5.9 | +21.03 | 7.0 |  |  | no edge shown yet |
| money_delta+pin_value | total | 95-63 | 60.1 | 50.0 | 10.2 | +23.07 | 14.6 |  |  | !! IMPLAUSIBLE: money_delta+pin_value close total all 60.1% on n=158. A -110 market outside 40-60% at this sample is a measurement bug until proven otherwise. Recompute from source.  ||  PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 149-155 | 49.0 | 49.9 | -0.9 | -17.68 | -5.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 90-87 | 50.8 | 49.9 | 0.9 | -4.14 | -2.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 168-170 | 49.7 | 49.9 | -0.2 | -15.19 | -4.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 383-577 | 39.9 | -1.3 | -9.3 |  |
| rlm_quiet | close | 3k+ bets | 167-238 | 41.2 | -0.4 | -8.9 |  |
| rlm_quiet | close | <1k bets | 102-126 | 44.7 | 3.1 | 4.1 |  |
| rlm_quiet | close | pin $1-2k | 206-287 | 41.8 | -1.8 | -8.0 |  |
| rlm_quiet | close | pin $2k+ | 182-254 | 41.7 | 4.7 | -0.4 |  |
| rlm_quiet | close | pin limit <$1k | 112-102 | 52.3 | 2.7 | 3.9 |  |
| pin_move | close | 1-3k bets | 880-836 | 51.3 | 2.1 | 0.3 |  |
| pin_move | close | 3k+ bets | 362-411 | 46.8 | -3.1 | -8.7 |  |
| pin_move | close | <1k bets | 178-172 | 50.9 | 0.8 | 2.2 |  |
| pin_move | close | pin $1-2k | 666-650 | 50.6 | 0.6 | -0.9 |  |
| pin_move | close | pin $2k+ | 523-556 | 48.5 | -0.4 | -4.9 |  |
| pin_move | close | pin limit <$1k | 231-216 | 51.7 | 1.8 | 1.3 |  |
| money_delta | close | 1-3k bets | 505-630 | 44.5 | 0.4 | -6.9 |  |
| money_delta | close | 3k+ bets | 227-285 | 44.3 | 1.0 | -1.9 |  |
| money_delta | close | <1k bets | 103-139 | 42.6 | -0.2 | 0.2 |  |
| money_delta | close | pin $1-2k | 303-322 | 48.5 | 3.0 | 1.9 |  |
| money_delta | close | pin $2k+ | 220-314 | 41.2 | 0.8 | -7.4 |  |
| money_delta | close | pin limit <$1k | 129-110 | 54.0 | 4.3 | 5.3 |  |
| pin_rlm | close | 1-3k bets | 228-284 | 44.5 | 3.4 | 2.6 |  |
| pin_rlm | close | 3k+ bets | 93-140 | 39.9 | -1.1 | -10.5 |  |
| pin_rlm | close | <1k bets | 51-52 | 49.5 | 8.4 | 22.6 |  |
| pin_rlm | close | pin $1-2k | 168-198 | 45.9 | 2.4 | 3.8 |  |
| pin_rlm | close | pin $2k+ | 114-214 | 34.8 | 0.1 | -11.2 |  |
| pin_rlm | close | pin limit <$1k | 90-64 | 58.4 | 9.2 | 22.6 |  |
| follow_move | close | 1-3k bets | 1409-1325 | 51.5 | 1.5 | -4.2 |  |
| follow_move | close | 3k+ bets | 543-572 | 48.7 | -2.1 | -8.6 |  |
| follow_move | close | <1k bets | 348-304 | 53.4 | 2.1 | -2.2 |  |
| follow_move | close | pin $1-2k | 739-759 | 49.3 | -0.8 | -6.3 |  |
| follow_move | close | pin $2k+ | 651-584 | 52.7 | 2.1 | -1.5 |  |
| follow_move | close | pin limit <$1k | 280-263 | 51.6 | 1.5 | -0.5 |  |
| rlm_ratio | close | 1-3k bets | 330-423 | 43.8 | 1.2 | -3.8 |  |
| rlm_ratio | close | 3k+ bets | 124-174 | 41.6 | -0.8 | -9.3 |  |
| rlm_ratio | close | <1k bets | 78-78 | 50.0 | 7.5 | 13.5 |  |
| rlm_ratio | close | pin $1-2k | 200-220 | 47.6 | 3.0 | 2.8 |  |
| rlm_ratio | close | pin $2k+ | 113-178 | 38.8 | 2.5 | -7.4 |  |
| rlm_ratio | close | pin limit <$1k | 109-83 | 56.8 | 7.3 | 13.0 |  |
| money_level | close | 1-3k bets | 1858-1324 | 58.4 | 2.8 | -1.9 |  |
| money_level | close | 3k+ bets | 714-606 | 54.1 | -1.2 | -6.2 |  |
| money_level | close | <1k bets | 424-321 | 56.9 | 0.6 | -8.3 |  |
| money_level | close | pin $1-2k | 897-795 | 53.0 | -0.8 | -6.3 |  |
| money_level | close | pin $2k+ | 835-631 | 57.0 | -0.9 | -5.6 |  |
| money_level | close | pin limit <$1k | 314-315 | 49.9 | -0.4 | -5.5 |  |
| sharp_gap | close | 1-3k bets | 1450-1590 | 47.7 | -0.2 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 583-697 | 45.5 | -1.8 | -7.2 |  |
| sharp_gap | close | <1k bets | 349-355 | 49.6 | 1.0 | -4.2 |  |
| sharp_gap | close | pin $1-2k | 765-858 | 47.1 | -1.1 | -5.7 |  |
| sharp_gap | close | pin $2k+ | 632-779 | 44.8 | -1.2 | -7.4 |  |
| sharp_gap | close | pin limit <$1k | 317-287 | 52.5 | 2.7 | 3.0 |  |
| money_moving | close | 1-3k bets | 1460-1587 | 47.9 | -0.2 | -6.8 |  |
| money_moving | close | 3k+ bets | 586-698 | 45.6 | -2.2 | -8.2 |  |
| money_moving | close | <1k bets | 342-354 | 49.1 | 0.7 | -3.6 |  |
| money_moving | close | pin $1-2k | 766-860 | 47.1 | -1.4 | -5.9 |  |
| money_moving | close | pin $2k+ | 643-769 | 45.5 | -0.6 | -6.4 |  |
| money_moving | close | pin limit <$1k | 309-299 | 50.8 | 1.1 | -0.1 |  |
| pin_value | close | 1-3k bets | 635-589 | 51.9 | 3.3 | 2.8 |  |
| pin_value | close | 3k+ bets | 228-260 | 46.7 | -2.6 | -10.1 |  |
| pin_value | close | <1k bets | 142-123 | 53.6 | 5.2 | 8.3 |  |
| pin_value | close | pin $1-2k | 473-480 | 49.6 | 0.7 | -2.6 |  |
| pin_value | close | pin $2k+ | 285-311 | 47.8 | 0.2 | -2.1 |  |
| pin_value | close | pin limit <$1k | 249-182 | 57.8 | 7.8 | 10.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 530-529 | 50.0 | -1.0 | -8.4 |  |
| consensus_gap | close | 3k+ bets | 236-217 | 52.1 | -0.6 | 0.9 |  |
| consensus_gap | close | <1k bets | 113-150 | 43.0 | -6.6 | -18.2 |  |
| consensus_gap | close | pin $1-2k | 263-248 | 51.5 | -0.0 | 1.7 |  |
| consensus_gap | close | pin $2k+ | 274-237 | 53.6 | -1.2 | -1.2 |  |
| consensus_gap | close | pin limit <$1k | 96-80 | 54.5 | 4.6 | 5.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 180-157 | 53.4 | 1.5 | -2.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 366-207 | 63.9 | 3.6 | 2.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 230-270 | 46.0 | -2.2 | -8.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 134-112 | 54.5 | 3.5 | 7.8 |  |
| consensus_gap+pin_value | close | 1-3k bets | 191-188 | 50.4 | 3.5 | 2.8 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 230-274 | 45.6 | -2.1 | -8.3 |  |
| follow_move+money_level | close | 1-3k bets | 840-581 | 59.1 | 3.3 | -1.5 |  |
| follow_move+money_moving | close | 1-3k bets | 753-786 | 48.9 | 0.7 | -4.4 |  |
| follow_move+pin_move | close | 1-3k bets | 638-613 | 51.0 | 1.8 | -0.9 |  |
| follow_move+pin_value | close | 1-3k bets | 230-186 | 55.3 | 5.9 | 6.9 |  |
| follow_move+sharp_gap | close | 1-3k bets | 756-790 | 48.9 | 0.8 | -4.1 |  |
| money_level+money_moving | close | 1-3k bets | 990-816 | 54.8 | 2.0 | -2.2 |  |
| money_level+pin_move | close | 1-3k bets | 484-402 | 54.6 | 1.8 | -0.6 |  |
| money_level+pin_value | close | 1-3k bets | 330-269 | 55.1 | 5.1 | 3.1 |  |
| money_level+sharp_gap | close | 1-3k bets | 975-811 | 54.6 | 1.9 | -2.2 |  |
| money_moving+pin_move | close | 1-3k bets | 510-505 | 50.2 | 2.4 | 1.2 |  |
| money_moving+pin_value | close | 1-3k bets | 290-286 | 50.3 | 2.3 | 0.9 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1408-1540 | 47.8 | -0.2 | -6.4 |  |
| pin_move+pin_value | close | 1-3k bets | 292-254 | 53.5 | 3.9 | 2.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 513-510 | 50.1 | 2.4 | 1.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 295-295 | 50.0 | 2.0 | 0.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 383-577 | 39.9 | -1.3 | -9.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 209-330 | 38.8 | -1.9 | -8.9 |  |
| consensus_gap+money_delta | close | 1-3k bets | 54-98 | 35.5 | -3.3 | -14.8 |  |
| follow_move+money_delta | close | 1-3k bets | 256-307 | 45.5 | 0.8 | -8.0 |  |
| money_delta+money_level | close | 1-3k bets | 157-144 | 52.2 | 4.4 | 4.6 |  |
| money_delta+money_moving | close | 1-3k bets | 371-509 | 42.2 | -0.5 | -9.2 |  |
| money_delta+pin_value | close | 1-3k bets | 113-95 | 54.3 | 7.3 | 10.7 |  |
| money_delta+sharp_gap | close | 1-3k bets | 370-505 | 42.3 | -0.4 | -8.9 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 189-199 | 48.7 | 3.3 | -0.5 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 32-49 | 39.5 | 1.3 | 2.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 79-56 | 58.5 | 11.3 | 13.1 |  |
| pin_move+pin_rlm | close | 1-3k bets | 217-229 | 48.7 | 5.8 | 7.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 64-60 | 51.6 | 5.8 | 10.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 228-284 | 44.5 | 3.4 | 2.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 120-159 | 43.0 | 1.9 | -6.2 |  |
| money_moving+pin_rlm | close | 1-3k bets | 223-276 | 44.7 | 3.5 | 3.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 37-51 | 42.0 | 2.3 | -0.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 330-423 | 43.8 | 1.2 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 168-226 | 42.6 | -0.2 | -11.4 |  |
| money_level+rlm_ratio | close | 1-3k bets | 126-113 | 52.7 | 4.8 | 2.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 322-412 | 43.9 | 1.2 | -3.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 193-196 | 49.6 | 5.8 | 7.3 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 61-48 | 56.0 | 7.8 | 7.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 330-423 | 43.8 | 1.2 | -3.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 28-66 | 29.8 | -7.1 | -24.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 180-209 | 46.3 | 4.1 | 2.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 203-326 | 38.4 | -2.2 | -9.4 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 194-239 | 44.8 | 1.9 | -1.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 97-148 | 39.6 | 0.4 | -3.7 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 180-209 | 46.3 | 4.1 | 2.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 170-282 | 37.6 | -1.8 | -8.2 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 116-192 | 37.7 | -3.5 | -19.5 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 53-59 | 47.3 | -0.1 | -0.2 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 94-71 | 57.0 | 1.1 | 0.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 102-120 | 45.9 | -3.7 | 2.7 |  |
| consensus_gap+pin_move | close | 3k+ bets | 69-59 | 53.9 | -0.5 | -0.9 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -2.3 | -11.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 80-77 | 51.0 | 2.5 | 1.7 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 8.5 | 11.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 102-120 | 45.9 | -2.9 | 4.3 |  |
| follow_move+money_moving | close | 3k+ bets | 276-350 | 44.1 | -4.4 | -13.8 |  |
| follow_move+pin_move | close | 3k+ bets | 280-294 | 48.8 | -1.3 | -4.8 |  |
| follow_move+pin_rlm | close | 3k+ bets | 82-100 | 45.1 | 2.8 | -0.1 |  |
| follow_move+pin_value | close | 3k+ bets | 83-93 | 47.2 | -2.7 | -11.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 124-174 | 41.6 | -0.8 | -9.3 |  |
| follow_move+sharp_gap | close | 3k+ bets | 274-350 | 43.9 | -4.0 | -12.9 |  |
| money_moving+pin_move | close | 3k+ bets | 189-250 | 43.1 | -5.3 | -13.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 89-133 | 40.1 | -0.8 | -9.8 |  |
| money_moving+pin_value | close | 3k+ bets | 106-140 | 43.1 | -5.5 | -14.6 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 118-168 | 41.3 | -1.2 | -10.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 562-672 | 45.5 | -2.0 | -7.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 88-115 | 43.3 | 0.3 | -3.5 |  |
| pin_move+pin_value | close | 3k+ bets | 104-126 | 45.2 | -4.4 | -14.7 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 82-97 | 45.8 | 2.0 | -0.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 186-254 | 42.3 | -5.7 | -14.3 |  |
| pin_rlm+pin_value | close | 3k+ bets | 24-30 | 44.4 | -2.9 | -15.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 82-100 | 45.1 | 2.8 | -0.1 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 93-140 | 39.9 | -1.1 | -10.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 23-24 | 48.9 | 0.3 | -7.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 108-141 | 43.4 | -5.3 | -14.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 124-174 | 41.6 | -0.8 | -9.3 |  |
| follow_move+money_delta | close | 3k+ bets | 96-144 | 40.0 | -3.6 | -13.6 |  |
| money_level+money_moving | close | 3k+ bets | 362-366 | 49.7 | -2.9 | -9.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 353-360 | 49.5 | -2.7 | -8.4 |  |
| follow_move+money_level | close | 3k+ bets | 300-267 | 52.9 | -3.5 | -10.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-42 | 46.2 | -0.4 | -7.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 150-118 | 56.0 | -3.9 | -8.1 |  |
| money_level+pin_move | close | 3k+ bets | 180-188 | 48.9 | -5.3 | -12.3 |  |
| money_level+pin_value | close | 3k+ bets | 114-133 | 46.2 | -4.4 | -13.9 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 19-25 | 43.2 | 2.1 | -6.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 167-238 | 41.2 | -0.4 | -8.9 |  |
| money_delta+money_moving | close | 3k+ bets | 171-228 | 42.9 | 0.5 | -1.6 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 74-118 | 38.5 | -1.3 | -11.3 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 92-145 | 38.8 | -2.3 | -13.5 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 88-143 | 38.1 | -3.2 | -15.1 |  |
| consensus_gap+money_delta | close | 3k+ bets | 34-37 | 47.9 | 8.6 | 30.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 50-83 | 37.6 | -2.7 | -12.6 |  |
| money_delta+sharp_gap | close | 3k+ bets | 167-221 | 43.0 | 0.9 | -0.8 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 96-117 | 45.1 | 2.4 | 0.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 47-69 | 40.5 | 0.6 | -4.7 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 24-34 | 41.4 | -7.6 | -21.4 |  |
| money_delta+money_level | close | 3k+ bets | 60-70 | 46.2 | 0.4 | -7.3 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-26 | 49.0 | 4.5 | 1.3 |  |
| money_delta+pin_value | close | 3k+ bets | 48-53 | 47.5 | 0.4 | -6.5 |  |
| money_delta+pin_move | close | 3k+ bets | 79-102 | 43.6 | -1.7 | -5.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 55-74 | 42.6 | 1.7 | -1.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 66-88 | 42.9 | 1.0 | -3.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 219-186 | 54.1 | 0.4 | -8.6 |  |
| money_level+sharp_gap | close | <1k bets | 229-187 | 55.0 | 1.1 | -8.1 |  |
| money_moving+sharp_gap | close | <1k bets | 333-347 | 49.0 | 0.7 | -3.8 |  |
| consensus_gap+money_level | close | <1k bets | 74-63 | 54.0 | -6.3 | -19.9 |  |
| consensus_gap+money_moving | close | <1k bets | 46-70 | 39.7 | -8.5 | -19.2 |  |
| consensus_gap+pin_move | close | <1k bets | 16-22 | 42.1 | -11.6 | -17.4 |  |
| consensus_gap+pin_value | close | <1k bets | 31-37 | 45.6 | -0.6 | 6.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 45-72 | 38.5 | -9.2 | -20.8 |  |
| money_level+pin_move | close | <1k bets | 91-88 | 50.8 | -2.8 | -8.7 |  |
| money_level+pin_value | close | <1k bets | 61-62 | 49.6 | -0.5 | -6.9 |  |
| money_moving+pin_move | close | <1k bets | 91-92 | 49.7 | 1.9 | 8.7 |  |
| money_moving+pin_value | close | <1k bets | 59-48 | 55.1 | 7.4 | 17.3 |  |
| pin_move+pin_value | close | <1k bets | 64-54 | 54.2 | 4.8 | 6.3 |  |
| pin_move+sharp_gap | close | <1k bets | 91-92 | 49.7 | 1.6 | 6.9 |  |
| pin_value+sharp_gap | close | <1k bets | 58-47 | 55.2 | 7.4 | 17.7 |  |
| follow_move+money_delta | close | <1k bets | 52-61 | 46.0 | 2.3 | 3.8 |  |
| follow_move+money_moving | close | <1k bets | 166-149 | 52.7 | 3.5 | 2.9 |  |
| follow_move+pin_move | close | <1k bets | 121-117 | 50.8 | 0.6 | 3.6 |  |
| follow_move+sharp_gap | close | <1k bets | 167-150 | 52.7 | 3.2 | 1.1 |  |
| money_delta+money_moving | close | <1k bets | 75-110 | 40.5 | -0.6 | 1.9 |  |
| money_delta+pin_move | close | <1k bets | 26-39 | 40.0 | -4.5 | -2.6 |  |
| money_delta+sharp_gap | close | <1k bets | 75-110 | 40.5 | -0.6 | 1.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 102-126 | 44.7 | 3.1 | 4.1 |  |
| follow_move+rlm_ratio | close | <1k bets | 78-78 | 50.0 | 7.5 | 13.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 32-37 | 46.4 | 5.7 | 14.4 |  |
| money_delta+rlm_ratio | close | <1k bets | 40-45 | 47.1 | 4.8 | 11.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 60-54 | 52.6 | 11.0 | 26.5 |  |
| money_moving+rlm_ratio | close | <1k bets | 78-76 | 50.6 | 8.0 | 15.0 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 50-47 | 51.5 | 11.4 | 26.4 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 58-56 | 50.9 | 9.2 | 21.0 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 78-78 | 50.0 | 7.5 | 13.5 |  |
| follow_move+money_level | close | <1k bets | 191-121 | 61.2 | 3.0 | -4.6 |  |
| consensus_gap+money_delta | close | <1k bets | 11-27 | 28.9 | -6.9 | -9.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.7 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 23-35 | 39.7 | -0.6 | 3.7 |  |
| money_moving+pin_rlm | close | <1k bets | 51-52 | 49.5 | 8.4 | 22.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 51-52 | 49.5 | 8.4 | 22.6 |  |
| money_delta+pin_value | close | <1k bets | 21-13 | 61.8 | 14.7 | 38.1 |  |
| consensus_gap+follow_move | close | <1k bets | 34-28 | 54.8 | -1.6 | -15.1 |  |
| follow_move+pin_rlm | close | <1k bets | 41-35 | 53.9 | 11.6 | 34.0 |  |
| follow_move+pin_value | close | <1k bets | 48-29 | 62.3 | 13.1 | 19.4 |  |
| pin_move+pin_rlm | close | <1k bets | 47-39 | 54.7 | 11.0 | 33.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 41-36 | 53.2 | 9.2 | 33.6 |  |
| pin_move+rlm_ratio | close | <1k bets | 40-33 | 54.8 | 10.3 | 34.0 |  |
| pin_rlm+pin_value | close | <1k bets | 14-7 | 66.7 | 22.2 | 46.5 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 28-18 | 60.9 | 21.0 | 66.1 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 41-35 | 53.9 | 11.6 | 34.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 15-10 | 60.0 | 11.0 | 17.9 |  |
| pin_value+rlm_ratio | close | <1k bets | 12-4 | 75.0 | 26.6 | 47.8 |  |
| money_delta+money_level | close | <1k bets | 20-32 | 38.5 | -6.7 | -24.1 |  |
| money_level+pin_rlm | close | <1k bets | 14-15 | 48.3 | 3.1 | -5.8 |  |
| money_level+rlm_ratio | close | <1k bets | 23-24 | 48.9 | 3.0 | -4.6 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.5 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.5 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 100-82 | 54.9 | 1.3 | -0.7 |  |
| consensus_gap+money_moving | close | pin $1-2k | 115-125 | 47.9 | -1.4 | 2.8 |  |
| consensus_gap+pin_move | close | pin $1-2k | 98-87 | 53.0 | 0.4 | 5.6 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-25 | 45.7 | 4.3 | 20.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 138-143 | 49.1 | 1.7 | -0.3 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 113-122 | 48.1 | -0.4 | 4.3 |  |
| follow_move+money_moving | close | pin $1-2k | 416-459 | 47.5 | -1.2 | -5.5 |  |
| follow_move+pin_move | close | pin $1-2k | 479-488 | 49.5 | -0.4 | -3.0 |  |
| follow_move+pin_rlm | close | pin $1-2k | 142-156 | 47.7 | 3.0 | 5.7 |  |
| follow_move+pin_value | close | pin $1-2k | 173-168 | 50.7 | 1.0 | -4.1 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 200-220 | 47.6 | 3.0 | 2.8 |  |
| follow_move+sharp_gap | close | pin $1-2k | 419-460 | 47.7 | -0.9 | -5.3 |  |
| money_moving+pin_move | close | pin $1-2k | 370-398 | 48.2 | -0.7 | -2.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 163-189 | 46.3 | 2.5 | 5.0 |  |
| money_moving+pin_value | close | pin $1-2k | 202-229 | 46.9 | -1.6 | -7.4 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 196-210 | 48.3 | 3.3 | 4.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 741-833 | 47.1 | -1.2 | -5.5 |  |
| pin_move+pin_rlm | close | pin $1-2k | 163-171 | 48.8 | 3.8 | 9.1 |  |
| pin_move+pin_value | close | pin $1-2k | 216-220 | 49.5 | -0.3 | -5.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 154-152 | 50.3 | 4.4 | 9.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 373-403 | 48.1 | -0.5 | -2.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 43-50 | 46.2 | -1.4 | -7.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 142-156 | 47.7 | 3.0 | 5.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 168-198 | 45.9 | 2.4 | 3.8 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-42 | 50.6 | 1.4 | -3.8 |  |
| pin_value+sharp_gap | close | pin $1-2k | 204-227 | 47.3 | -1.1 | -6.6 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 200-220 | 47.6 | 3.0 | 2.8 |  |
| follow_move+money_level | close | pin $1-2k | 429-373 | 53.5 | -0.5 | -6.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 75-66 | 53.2 | 5.9 | 3.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 479-486 | 49.6 | -1.8 | -8.2 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-23 | 36.1 | -6.0 | -19.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 206-287 | 41.8 | -1.8 | -8.0 |  |
| money_level+money_moving | close | pin $1-2k | 483-490 | 49.6 | -2.0 | -8.4 |  |
| consensus_gap+money_level | close | pin $1-2k | 166-132 | 55.7 | -1.6 | -5.5 |  |
| money_level+pin_value | close | pin $1-2k | 240-224 | 51.7 | 1.7 | -3.3 |  |
| money_level+pin_move | close | pin $1-2k | 358-337 | 51.5 | -1.0 | -5.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 123-159 | 43.6 | -0.0 | 0.4 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 141-171 | 45.2 | 0.1 | 1.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 77-104 | 42.5 | -0.6 | 4.0 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 100-136 | 42.4 | -0.3 | 0.6 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 123-163 | 43.0 | -0.4 | -1.3 |  |
| money_level+pin_rlm | close | pin $1-2k | 53-49 | 52.0 | 5.8 | 1.8 |  |
| follow_move+money_delta | close | pin $1-2k | 156-174 | 47.3 | 1.8 | -2.8 |  |
| money_delta+money_moving | close | pin $1-2k | 218-259 | 45.7 | 1.4 | -0.8 |  |
| money_delta+pin_move | close | pin $1-2k | 146-147 | 49.8 | 3.2 | 3.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 95-113 | 45.7 | 2.4 | 0.8 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 106-123 | 46.3 | 2.1 | -1.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 217-255 | 46.0 | 1.8 | -0.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 92-84 | 52.3 | 4.7 | 1.5 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-35 | 48.5 | 7.4 | 29.0 |  |
| money_delta+pin_value | close | pin $1-2k | 90-79 | 53.3 | 5.0 | 6.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 68-104 | 39.5 | -3.2 | -12.6 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 36-62 | 36.7 | -12.2 | -29.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 92-63 | 59.4 | 1.5 | -2.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 22-49 | 31.0 | -4.5 | -29.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 187-118 | 61.3 | -3.4 | -6.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 98-138 | 41.5 | -7.1 | -10.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 84-78 | 51.9 | -1.2 | -5.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 93-98 | 48.7 | 3.3 | 6.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.8 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 98-142 | 40.8 | -7.6 | -10.1 |  |
| follow_move+money_delta | close | pin $2k+ | 91-133 | 40.6 | 0.3 | -9.8 |  |
| follow_move+money_level | close | pin $2k+ | 362-239 | 60.2 | 0.5 | -3.0 |  |
| follow_move+money_moving | close | pin $2k+ | 295-335 | 46.8 | 0.4 | -6.1 |  |
| follow_move+pin_move | close | pin $2k+ | 402-385 | 51.1 | 2.0 | -0.1 |  |
| follow_move+pin_value | close | pin $2k+ | 86-76 | 53.1 | 4.6 | 6.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 113-178 | 38.8 | 2.5 | -7.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 289-337 | 46.2 | -0.1 | -6.8 |  |
| money_delta+money_level | close | pin $2k+ | 60-58 | 50.8 | 5.9 | 2.7 |  |
| money_delta+money_moving | close | pin $2k+ | 159-250 | 38.9 | 0.7 | -8.0 |  |
| money_delta+pin_move | close | pin $2k+ | 87-137 | 38.8 | -2.5 | -13.4 |  |
| money_delta+pin_value | close | pin $2k+ | 48-63 | 43.2 | -0.6 | -6.7 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 54-93 | 36.7 | 0.2 | -11.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 157-247 | 38.9 | 0.7 | -7.9 |  |
| money_level+money_moving | close | pin $2k+ | 433-402 | 51.9 | -1.2 | -5.6 |  |
| money_level+pin_move | close | pin $2k+ | 270-221 | 55.0 | -0.9 | -4.1 |  |
| money_level+pin_value | close | pin $2k+ | 131-136 | 49.1 | -1.3 | -9.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 38-39 | 49.4 | 4.2 | -0.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 427-407 | 51.2 | -1.7 | -6.2 |  |
| money_moving+pin_move | close | pin $2k+ | 269-316 | 46.0 | -0.0 | -5.7 |  |
| money_moving+pin_value | close | pin $2k+ | 138-167 | 45.2 | -1.3 | -3.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 113-176 | 39.1 | 2.7 | -6.7 |  |
| money_moving+sharp_gap | close | pin $2k+ | 624-761 | 45.1 | -0.9 | -6.8 |  |
| pin_move+pin_value | close | pin $2k+ | 127-132 | 49.0 | 0.2 | -6.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 90-121 | 42.7 | 5.0 | 1.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 265-320 | 45.3 | -0.7 | -6.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 15-18 | 45.5 | 1.9 | -10.1 |  |
| pin_value+sharp_gap | close | pin $2k+ | 138-171 | 44.7 | -1.9 | -4.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 113-178 | 38.8 | 2.5 | -7.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-43 | 24.6 | -9.1 | -33.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-24 | 33.3 | -0.8 | -28.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 91-138 | 39.7 | 4.3 | -2.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 182-254 | 41.7 | 4.7 | -0.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 114-211 | 35.1 | 0.6 | -10.3 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 87-145 | 37.5 | 3.5 | -6.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 100-148 | 40.3 | 3.8 | -1.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 130-168 | 43.6 | 5.4 | 2.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 57-105 | 35.2 | 3.4 | -4.6 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 91-138 | 39.7 | 4.3 | -2.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 114-214 | 34.8 | 0.1 | -11.2 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 67-124 | 35.1 | 3.3 | -7.4 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 86-146 | 37.1 | 2.9 | -7.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 56-119 | 32.0 | -2.3 | -17.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 36-27 | 57.1 | 13.4 | 14.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 21-33 | 38.9 | -1.1 | -6.2 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 51-88 | 36.7 | 0.4 | -12.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 18-24 | 42.9 | -0.9 | 7.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 69-69 | 50.0 | 0.3 | -4.0 |  |
| money_level+money_moving | close | pin limit <$1k | 159-162 | 49.5 | -0.4 | -5.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 159-154 | 50.8 | 0.8 | -3.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 294-272 | 51.9 | 2.2 | 2.3 |  |
| consensus_gap+money_level | close | pin limit <$1k | 51-49 | 51.0 | 0.6 | -5.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 37-28 | 56.9 | 7.6 | 14.3 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 72-61 | 54.1 | 4.5 | 5.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 174-166 | 51.2 | 1.4 | 0.2 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 183-166 | 52.4 | 2.6 | 2.3 |  |
| money_level+pin_move | close | pin limit <$1k | 127-123 | 50.8 | 0.7 | -3.4 |  |
| money_level+pin_value | close | pin limit <$1k | 134-105 | 56.1 | 6.0 | 6.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 117-83 | 58.5 | 8.5 | 13.3 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 39-21 | 65.0 | 15.2 | 21.4 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 46-41 | 52.9 | 3.7 | 5.4 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 49-44 | 52.7 | 3.4 | 4.7 |  |
| follow_move+money_level | close | pin limit <$1k | 142-138 | 50.7 | 0.4 | -4.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 158-154 | 50.6 | 0.8 | -0.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 102-65 | 61.1 | 11.0 | 15.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 151-136 | 52.6 | 2.9 | 4.7 |  |
| money_moving+pin_value | close | pin limit <$1k | 115-79 | 59.3 | 9.4 | 14.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 152-136 | 52.8 | 3.1 | 5.0 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 119-86 | 58.0 | 8.2 | 12.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 112-102 | 52.3 | 2.7 | 3.9 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 77-62 | 55.4 | 5.9 | 11.6 |  |
| money_delta+money_moving | close | pin limit <$1k | 108-93 | 53.7 | 4.1 | 5.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 19-12 | 61.3 | 12.7 | 30.8 |  |
| money_delta+money_level | close | pin limit <$1k | 35-36 | 49.3 | -0.6 | -5.6 |  |
| money_delta+pin_value | close | pin limit <$1k | 44-19 | 69.8 | 20.2 | 40.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 106-91 | 53.8 | 4.2 | 5.4 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 61-56 | 52.1 | 2.7 | 3.7 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-5 | 70.6 | 23.2 | 60.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 47-36 | 56.6 | 7.5 | 14.1 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 86-61 | 58.5 | 9.3 | 23.2 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 89-64 | 58.2 | 8.8 | 19.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 38-14 | 73.1 | 23.6 | 48.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 90-64 | 58.4 | 9.2 | 22.6 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 38-17 | 69.1 | 19.1 | 32.2 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 35-31 | 53.0 | 3.7 | 2.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 60-53 | 53.1 | 3.7 | 8.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 70-50 | 58.3 | 8.9 | 18.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 109-83 | 56.8 | 7.3 | 13.0 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 57-48 | 54.3 | 4.8 | 4.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 70-60 | 53.8 | 4.4 | 9.1 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 102-79 | 56.4 | 6.9 | 12.5 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 71-53 | 57.3 | 7.8 | 15.8 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 38-26 | 59.4 | 10.4 | 25.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 70-50 | 58.3 | 8.9 | 18.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 66-49 | 57.4 | 8.0 | 16.5 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 109-83 | 56.8 | 7.3 | 13.0 |  |
| money_level+pin_rlm | close | pin limit <$1k | 29-21 | 58.0 | 8.1 | 11.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 36-29 | 55.4 | 5.8 | 7.0 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 38-16 | 70.4 | 20.4 | 34.5 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-7 | 63.2 | 14.3 | 20.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.3 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 70-86 | 44.9 | 8.4 | 19.5 | 0.34 |
| rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.6 | -22.3 | -0.01 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 2.7 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 25-35 | 41.7 | -8.6 | -20.1 | 0.15 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.7 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.7 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 16-22 | 42.1 | -6.9 | -19.2 | 0.32 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 13-12 | 52.0 | 12.5 | 20.6 | 0.86 |
| money_delta | early | first seen late | 5-3 | 62.5 | 21.1 | 72.7 | 0.42 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.7 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.8 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.0 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1117-1007 | 52.6 | 2.2 | -2.2 | 0.08 |
| follow_move | early | first seen late | 159-134 | 54.3 | 2.1 | -6.8 | 0.2 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 61-44 | 58.1 | 8.8 | 11.7 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.4 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 47-37 | 56.0 | 18.4 | 56.0 | 0.41 |
| rlm_ratio | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.2 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.5 | 25.9 | 0.46 |
| money_level | early | <1k bets | 263-179 | 59.5 | 0.7 | -6.4 | -0.25 |
| money_level | early | first seen late | 90-50 | 64.3 | 7.0 | 5.9 | 0.36 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | 0.3 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.6 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.6 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 220-189 | 53.8 | 4.5 | 4.5 | 0.11 |
| sharp_gap | early | first seen late | 70-61 | 53.4 | 6.0 | 15.1 | 0.38 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.1 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.6 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 153-135 | 53.1 | 3.2 | 6.3 | 0.33 |
| money_moving | early | first seen late | 61-31 | 66.3 | 16.2 | 23.8 | -0.18 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.6 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 57-62 | 47.9 | -1.9 | -9.5 | 0.1 |
| pin_value | early | first seen late | 35-39 | 47.3 | -0.9 | -10.8 | 0.17 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 45-37 | 54.9 | 4.9 | 3.9 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.5 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 554-569 | 49.3 | -2.0 | -9.8 | 0.45 |
| consensus_gap | early | first seen late | 75-98 | 43.4 | -5.5 | -13.5 | 0.26 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-25 | 46.8 | -4.1 | -13.8 | 0.2 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.2 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 38.9 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.3 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.5 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.0 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 22.2 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.3 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.4 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.5 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.4 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.5 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.6 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.1 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.7 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.2 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.2 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.0 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.2 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.2 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 86-70 | 55.1 | 0.8 | 1.6 | 0.94 |
| consensus_gap+money_level | early | <1k bets | 66-47 | 58.4 | -6.3 | -13.7 | -0.14 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -5.3 | -6.0 | 0.92 |
| consensus_gap+sharp_gap | early | <1k bets | 46-53 | 46.5 | -6.8 | -19.9 | 0.27 |
| money_level+money_moving | early | <1k bets | 85-59 | 59.0 | 2.5 | -0.8 | 0.19 |
| money_level+sharp_gap | early | <1k bets | 149-97 | 60.6 | 4.2 | -2.3 | -0.13 |
| money_moving+sharp_gap | early | <1k bets | 91-80 | 53.2 | 5.6 | 16.9 | 0.39 |
| follow_move+money_level | early | <1k bets | 126-55 | 69.6 | 9.9 | 6.5 | 0.0 |
| follow_move+money_delta | early | <1k bets | 8-7 | 53.3 | 13.4 | 37.9 | 1.15 |
| follow_move+money_moving | early | <1k bets | 78-57 | 57.8 | 8.3 | 25.7 | 0.62 |
| follow_move+sharp_gap | early | <1k bets | 112-69 | 61.9 | 13.1 | 26.2 | 0.31 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -4.1 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 12-12 | 50.0 | 11.0 | 17.7 | 0.9 |
| money_delta+sharp_gap | early | <1k bets | 9-10 | 47.4 | 10.2 | 18.3 | 1.14 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.8 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 70-86 | 44.9 | 8.4 | 19.5 | 0.34 |
| money_moving+rlm_quiet | early | <1k bets | 27-29 | 48.2 | 10.1 | 49.1 | 0.54 |
| rlm_quiet+sharp_gap | early | <1k bets | 36-32 | 52.9 | 16.4 | 52.9 | 0.05 |
| follow_move+rlm_ratio | early | <1k bets | 47-37 | 56.0 | 18.4 | 56.0 | 0.41 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-23 | 58.2 | 22.4 | 74.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 47-37 | 56.0 | 18.4 | 56.0 | 0.41 |
| pin_move+pin_value | early | <1k bets | 8-16 | 33.3 | -17.4 | -36.5 | 0.34 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.5 | -7.4 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 22-24 | 47.8 | -0.8 | -10.5 | 0.24 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.3 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.1 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.3 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.1 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.3 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.2 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.6 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 6.3 | 11.9 | 1.45 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.4 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.3 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.8 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.5 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.4 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 23-16 | 59.0 | 22.1 | 100.6 | 0.99 |
| money_delta+rlm_quiet | early | <1k bets | 4-4 | 50.0 | 16.4 | 53.2 | 0.42 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.4 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 14.0 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.0 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 19-14 | 57.6 | -2.6 | -12.2 | 0.83 |
| consensus_gap+money_moving | early | first seen late | 13-10 | 56.5 | 13.7 | 18.0 | 0.04 |
| consensus_gap+pin_value | early | first seen late | 17-23 | 42.5 | -4.1 | -20.7 | 0.44 |
| follow_move+rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.6 | -22.3 | -0.01 |
| follow_move+rlm_ratio | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| follow_move+sharp_gap | early | first seen late | 33-24 | 57.9 | 7.7 | 4.8 | 0.34 |
| money_level+money_moving | early | first seen late | 45-17 | 72.6 | 17.4 | 24.4 | -0.14 |
| money_level+pin_value | early | first seen late | 10-9 | 52.6 | 3.0 | -1.1 | 0.42 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 2-8 | 20.0 | -14.7 | -11.0 | 0.01 |
| rlm_quiet+sharp_gap | early | first seen late | 3-9 | 25.0 | -12.2 | -9.9 | 0.26 |
| rlm_ratio+sharp_gap | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| money_level+sharp_gap | early | first seen late | 53-31 | 63.1 | 10.1 | 13.9 | 0.56 |
| money_moving+sharp_gap | early | first seen late | 37-21 | 63.8 | 16.9 | 29.1 | 0.07 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.5 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 5-3 | 62.5 | 21.1 | 72.7 | 0.42 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 4-3 | 57.1 | 16.6 | 71.1 | 0.49 |
| pin_value+sharp_gap | early | first seen late | 12-8 | 60.0 | 10.1 | 13.3 | 0.05 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 19-20 | 48.7 | -5.3 | -18.1 | 0.85 |
| consensus_gap+rlm_quiet | early | first seen late | 2-4 | 33.3 | -12.6 | -38.0 | 1.37 |
| follow_move+pin_value | early | first seen late | 15-17 | 46.9 | -1.9 | -12.3 | -0.03 |
| pin_value+rlm_quiet | early | first seen late | 1-5 | 16.7 | -29.6 | -69.5 | 0.17 |
| consensus_gap+sharp_gap | early | first seen late | 14-21 | 40.0 | -2.6 | 16.2 | 0.96 |
| follow_move+money_level | early | first seen late | 47-26 | 64.4 | 5.9 | -3.4 | 0.31 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.6 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.6 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 26-11 | 70.3 | 16.4 | 9.2 | -0.15 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.0 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 3-0 | 100.0 | 51.3 | 90.1 | 0.0 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 52.0 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | first seen late | 1-3 | 25.0 | -13.4 | -54.2 | 1.52 |
| money_moving+rlm_ratio | early | first seen late | 4-6 | 40.0 | 1.1 | -21.9 | 1.06 |
| consensus_gap+rlm_ratio | early | first seen late | 1-2 | 33.3 | -9.3 | -37.7 | 0.77 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -17.7 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.7 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.4 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.9 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.3 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.1 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.8 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.0 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.0 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.1 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -4.6 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.0 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.4 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.1 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -1.8 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.7 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 2.7 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.1 | -23.3 | 0.99 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 8.3 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.4 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.3 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.4 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.7 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.7 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.2 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.1 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.1 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-5 | 58.3 | 4.9 | 1.9 | -0.21 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 15.6 | 23.1 | 0.05 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.3 | -33.8 | -0.03 |
| money_level+money_moving | early | pin limit <$1k | 16-7 | 69.6 | 18.6 | 29.9 | -0.03 |
| money_level+sharp_gap | early | pin limit <$1k | 17-12 | 58.6 | 12.0 | 13.6 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 19.1 | 30.1 | 0.08 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.5 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.1 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.3 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.2 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 18.9 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.2 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 7-12 | 36.8 | -14.4 | -29.4 | 0.43 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.1 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 3.9 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 27.9 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.6 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.6 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.8 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.2 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.2 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -26.2 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.8 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.2 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.5 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 38.9 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.1 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.0 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -1.0 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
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
| rlm_quiet | close | 1-3k bets | 264-404 | 39.5 | -1.4 | -9.8 |  |
| rlm_quiet | close | 3k+ bets | 121-176 | 40.7 | -0.6 | -10.0 |  |
| rlm_quiet | close | <1k bets | 78-96 | 44.8 | 3.3 | 7.3 |  |
| rlm_quiet | close | pin $1-2k | 159-202 | 44.0 | 0.3 | -4.0 |  |
| rlm_quiet | close | pin $2k+ | 127-189 | 40.2 | 3.2 | -0.2 |  |
| rlm_quiet | close | pin limit <$1k | 75-65 | 53.6 | 4.2 | 8.3 |  |
| pin_move | close | 1-3k bets | 568-520 | 52.2 | 3.3 | 2.3 |  |
| pin_move | close | 3k+ bets | 240-282 | 46.0 | -4.1 | -10.0 |  |
| pin_move | close | <1k bets | 111-100 | 52.6 | 2.8 | 8.5 |  |
| pin_move | close | pin $1-2k | 431-412 | 51.1 | 1.3 | 0.1 |  |
| pin_move | close | pin $2k+ | 346-362 | 48.9 | 0.2 | -2.7 |  |
| pin_move | close | pin limit <$1k | 142-131 | 52.0 | 2.1 | 1.9 |  |
| money_delta | close | 1-3k bets | 303-370 | 45.0 | 1.3 | -6.5 |  |
| money_delta | close | 3k+ bets | 146-175 | 45.5 | 2.1 | -2.0 |  |
| money_delta | close | <1k bets | 64-77 | 45.4 | 2.4 | 15.9 |  |
| money_delta | close | pin $1-2k | 187-204 | 47.8 | 2.6 | 0.9 |  |
| money_delta | close | pin $2k+ | 137-197 | 41.0 | 1.1 | -4.9 |  |
| money_delta | close | pin limit <$1k | 79-56 | 58.5 | 9.0 | 12.3 |  |
| pin_rlm | close | 1-3k bets | 140-187 | 42.8 | 2.3 | -4.9 |  |
| pin_rlm | close | 3k+ bets | 61-92 | 39.9 | -0.6 | -9.5 |  |
| pin_rlm | close | <1k bets | 30-30 | 50.0 | 8.8 | 32.8 |  |
| pin_rlm | close | pin $1-2k | 107-130 | 45.1 | 2.0 | 0.9 |  |
| pin_rlm | close | pin $2k+ | 75-144 | 34.2 | -0.3 | -13.9 |  |
| pin_rlm | close | pin limit <$1k | 49-35 | 58.3 | 9.2 | 20.7 |  |
| follow_move | close | 1-3k bets | 854-840 | 50.4 | 1.2 | -4.0 |  |
| follow_move | close | 3k+ bets | 350-392 | 47.2 | -3.1 | -10.7 |  |
| follow_move | close | <1k bets | 224-193 | 53.7 | 3.6 | 3.0 |  |
| follow_move | close | pin $1-2k | 477-470 | 50.4 | 0.9 | -3.2 |  |
| follow_move | close | pin $2k+ | 427-398 | 51.8 | 1.8 | -0.4 |  |
| follow_move | close | pin limit <$1k | 172-158 | 52.1 | 2.1 | 1.3 |  |
| rlm_ratio | close | 1-3k bets | 202-267 | 43.1 | 1.6 | -4.3 |  |
| rlm_ratio | close | 3k+ bets | 75-128 | 36.9 | -4.4 | -19.6 |  |
| rlm_ratio | close | <1k bets | 52-52 | 50.0 | 7.8 | 19.8 |  |
| rlm_ratio | close | pin $1-2k | 130-145 | 47.3 | 3.7 | 3.6 |  |
| rlm_ratio | close | pin $2k+ | 73-124 | 37.1 | 1.5 | -8.3 |  |
| rlm_ratio | close | pin limit <$1k | 65-49 | 57.0 | 7.7 | 15.8 |  |
| money_level | close | 1-3k bets | 1153-821 | 58.4 | 2.7 | -1.8 |  |
| money_level | close | 3k+ bets | 467-410 | 53.2 | -2.1 | -7.8 |  |
| money_level | close | <1k bets | 275-197 | 58.3 | 1.6 | -5.8 |  |
| money_level | close | pin $1-2k | 572-512 | 52.8 | -1.0 | -7.1 |  |
| money_level | close | pin $2k+ | 550-409 | 57.4 | -0.7 | -4.7 |  |
| money_level | close | pin limit <$1k | 187-193 | 49.2 | -1.4 | -7.0 |  |
| sharp_gap | close | 1-3k bets | 918-960 | 48.9 | 0.7 | -5.9 |  |
| sharp_gap | close | 3k+ bets | 369-477 | 43.6 | -3.7 | -13.0 |  |
| sharp_gap | close | <1k bets | 232-212 | 52.3 | 3.4 | 2.8 |  |
| sharp_gap | close | pin $1-2k | 484-549 | 46.9 | -1.0 | -6.1 |  |
| sharp_gap | close | pin $2k+ | 405-516 | 44.0 | -1.9 | -9.5 |  |
| sharp_gap | close | pin limit <$1k | 198-165 | 54.5 | 4.7 | 6.1 |  |
| money_moving | close | 1-3k bets | 925-958 | 49.1 | 0.8 | -5.5 |  |
| money_moving | close | 3k+ bets | 373-476 | 43.9 | -4.0 | -13.8 |  |
| money_moving | close | <1k bets | 227-211 | 51.8 | 3.0 | 3.0 |  |
| money_moving | close | pin $1-2k | 489-546 | 47.2 | -1.0 | -5.7 |  |
| money_moving | close | pin $2k+ | 415-508 | 45.0 | -1.1 | -8.0 |  |
| money_moving | close | pin limit <$1k | 196-170 | 53.6 | 3.8 | 4.4 |  |
| pin_value | close | 1-3k bets | 413-354 | 53.8 | 4.7 | 4.7 |  |
| pin_value | close | 3k+ bets | 144-174 | 45.3 | -4.4 | -13.8 |  |
| pin_value | close | <1k bets | 86-78 | 52.4 | 3.5 | 6.6 |  |
| pin_value | close | pin $1-2k | 306-292 | 51.2 | 1.9 | -1.2 |  |
| pin_value | close | pin $2k+ | 184-197 | 48.3 | -0.3 | -2.4 |  |
| pin_value | close | pin limit <$1k | 155-118 | 56.8 | 6.7 | 7.7 |  |
| consensus_gap | close | 1-3k bets | 318-249 | 56.1 | 2.5 | -4.6 |  |
| consensus_gap | close | 3k+ bets | 154-120 | 56.2 | 0.4 | -1.4 |  |
| consensus_gap | close | <1k bets | 73-72 | 50.3 | -3.8 | -8.1 |  |
| consensus_gap | close | pin $1-2k | 152-127 | 54.5 | 1.0 | 3.9 |  |
| consensus_gap | close | pin $2k+ | 190-128 | 59.7 | 1.6 | 3.0 |  |
| consensus_gap | close | pin limit <$1k | 45-37 | 54.9 | 5.3 | 4.2 |  |
| follow_move+pin_move | close | 1-3k bets | 412-387 | 51.6 | 2.8 | 1.4 |  |
| money_delta+money_moving | close | 1-3k bets | 229-299 | 43.4 | 0.9 | -7.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 229-297 | 43.5 | 1.1 | -7.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 900-939 | 48.9 | 0.7 | -5.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 224-110 | 67.1 | 5.7 | 3.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 264-404 | 39.5 | -1.4 | -9.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 140-169 | 45.3 | 2.8 | 1.1 |  |
| consensus_gap+follow_move | close | 1-3k bets | 91-77 | 54.2 | 2.2 | -5.1 |  |
| follow_move+money_level | close | 1-3k bets | 466-327 | 58.8 | 3.1 | -0.4 |  |
| money_level+money_moving | close | 1-3k bets | 607-479 | 55.9 | 2.7 | -1.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 602-480 | 55.6 | 2.6 | -1.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 131-117 | 52.8 | 1.6 | -5.4 |  |
| consensus_gap+pin_move | close | 1-3k bets | 79-56 | 58.5 | 7.4 | 13.2 |  |
| consensus_gap+pin_value | close | 1-3k bets | 103-87 | 54.2 | 6.3 | 6.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 133-118 | 53.0 | 2.0 | -4.9 |  |
| follow_move+money_moving | close | 1-3k bets | 446-465 | 49.0 | 1.4 | -3.0 |  |
| follow_move+pin_value | close | 1-3k bets | 155-109 | 58.7 | 8.7 | 14.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 448-471 | 48.7 | 1.3 | -3.5 |  |
| money_level+pin_move | close | 1-3k bets | 290-225 | 56.3 | 3.3 | 2.3 |  |
| money_level+pin_value | close | 1-3k bets | 218-168 | 56.5 | 6.2 | 5.6 |  |
| money_moving+pin_move | close | 1-3k bets | 315-292 | 51.9 | 4.7 | 4.4 |  |
| money_moving+pin_value | close | 1-3k bets | 188-164 | 53.4 | 5.0 | 4.9 |  |
| pin_move+pin_value | close | 1-3k bets | 191-153 | 55.5 | 5.6 | 5.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 311-298 | 51.1 | 4.0 | 2.8 |  |
| pin_value+sharp_gap | close | 1-3k bets | 191-170 | 52.9 | 4.4 | 3.8 |  |
| follow_move+money_delta | close | 1-3k bets | 160-195 | 45.1 | 1.7 | -7.8 |  |
| money_delta+pin_move | close | 1-3k bets | 118-115 | 50.6 | 6.5 | 0.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 85-137 | 38.3 | -2.1 | -18.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 202-267 | 43.1 | 1.6 | -4.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 146-220 | 39.9 | -0.2 | -6.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 200-261 | 43.4 | 1.9 | -3.4 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 118-194 | 37.8 | -1.3 | -8.4 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 145-224 | 39.3 | -0.9 | -8.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 202-267 | 43.1 | 1.6 | -4.3 |  |
| money_delta+money_level | close | 1-3k bets | 82-69 | 54.3 | 6.7 | 5.8 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 16-36 | 30.8 | -6.9 | -37.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 18-21 | 46.2 | 7.7 | -6.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 102-148 | 40.8 | -0.3 | -13.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 15-20 | 42.9 | 4.0 | -8.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 40-26 | 60.6 | 14.2 | 17.7 |  |
| money_moving+pin_rlm | close | 1-3k bets | 140-182 | 43.5 | 2.8 | -3.4 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 140-187 | 42.8 | 2.3 | -4.9 |  |
| money_level+rlm_ratio | close | 1-3k bets | 67-56 | 54.5 | 8.0 | 5.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 28-30 | 48.3 | 7.6 | 2.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 117-137 | 46.1 | 5.0 | 4.4 |  |
| money_delta+pin_rlm | close | 1-3k bets | 71-102 | 41.0 | 1.1 | -16.7 |  |
| pin_move+pin_rlm | close | 1-3k bets | 137-149 | 47.9 | 5.8 | 5.3 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 125-128 | 49.4 | 6.6 | 9.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 72-106 | 40.4 | 1.4 | -0.2 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 117-137 | 46.1 | 5.0 | 4.4 |  |
| money_delta+pin_value | close | 1-3k bets | 68-49 | 58.1 | 11.4 | 19.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-38 | 50.6 | 2.5 | 9.7 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 36-26 | 58.1 | 9.7 | 10.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 35-36 | 49.3 | 3.8 | -4.6 |  |
| money_level+money_moving | close | 3k+ bets | 219-245 | 47.2 | -5.7 | -14.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 211-242 | 46.6 | -5.8 | -14.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 356-460 | 43.6 | -3.9 | -13.5 |  |
| follow_move+money_delta | close | 3k+ bets | 57-96 | 37.3 | -5.5 | -18.8 |  |
| follow_move+money_level | close | 3k+ bets | 180-176 | 50.6 | -6.0 | -14.7 |  |
| follow_move+money_moving | close | 3k+ bets | 172-242 | 41.5 | -6.7 | -19.6 |  |
| follow_move+pin_move | close | 3k+ bets | 187-201 | 48.2 | -1.9 | -5.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 52-67 | 43.7 | 2.6 | -2.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 75-128 | 36.9 | -4.4 | -19.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 168-243 | 40.9 | -6.7 | -19.3 |  |
| money_delta+money_level | close | 3k+ bets | 29-48 | 37.7 | -8.1 | -25.0 |  |
| money_delta+money_moving | close | 3k+ bets | 109-144 | 43.1 | 0.6 | -4.5 |  |
| money_delta+pin_move | close | 3k+ bets | 44-59 | 42.7 | -2.6 | -4.1 |  |
| money_delta+pin_rlm | close | 3k+ bets | 34-46 | 42.5 | 2.2 | 2.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 37-63 | 37.0 | -3.6 | -14.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 107-140 | 43.3 | 1.0 | -3.7 |  |
| money_level+pin_move | close | 3k+ bets | 113-126 | 47.3 | -7.4 | -16.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-17 | 37.0 | -7.3 | -28.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-30 | 30.2 | -16.0 | -41.8 |  |
| money_moving+pin_move | close | 3k+ bets | 117-165 | 41.5 | -7.0 | -16.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 58-86 | 40.3 | -0.0 | -8.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 71-124 | 36.4 | -5.0 | -20.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 57-73 | 43.8 | 1.3 | -1.7 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 49-63 | 43.8 | 1.1 | -4.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 114-169 | 40.3 | -7.8 | -17.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 52-67 | 43.7 | 2.6 | -2.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 61-92 | 39.9 | -0.6 | -9.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 75-128 | 36.9 | -4.4 | -19.6 |  |
| consensus_gap+money_level | close | 3k+ bets | 105-72 | 59.3 | -2.1 | -4.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 68-68 | 50.0 | -2.9 | -5.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 67-68 | 49.6 | -2.1 | -4.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 121-176 | 40.7 | -0.6 | -10.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 70-85 | 45.2 | 3.0 | 1.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 39-58 | 40.2 | 0.5 | -7.3 |  |
| money_level+pin_value | close | 3k+ bets | 66-90 | 42.3 | -8.4 | -20.8 |  |
| money_moving+pin_value | close | 3k+ bets | 65-91 | 41.7 | -7.5 | -19.2 |  |
| pin_value+sharp_gap | close | 3k+ bets | 67-93 | 41.9 | -7.4 | -18.8 |  |
| consensus_gap+follow_move | close | 3k+ bets | 63-44 | 58.9 | -0.0 | -2.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 44-44 | 50.0 | 0.2 | -2.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 65-110 | 37.1 | -3.9 | -18.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 67-111 | 37.6 | -3.2 | -17.3 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 36-50 | 41.9 | 2.7 | -1.9 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 54-92 | 37.0 | -2.4 | -16.3 |  |
| pin_move+pin_value | close | 3k+ bets | 70-86 | 44.9 | -5.0 | -15.3 |  |
| follow_move+pin_value | close | 3k+ bets | 49-60 | 45.0 | -4.9 | -15.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 22-14 | 61.1 | 21.1 | 42.2 |  |
| consensus_gap+pin_move | close | 3k+ bets | 46-40 | 53.5 | -2.7 | -6.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 12-13 | 48.0 | 4.8 | -6.8 |  |
| money_delta+pin_value | close | 3k+ bets | 30-34 | 46.9 | -0.9 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 17-22 | 43.6 | -5.0 | -17.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-11 | 42.1 | -0.2 | -20.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-8 | 55.6 | 13.8 | 8.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 18-15 | 54.5 | 6.6 | 3.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 2.5 | -4.8 |  |
| consensus_gap+money_level | close | <1k bets | 55-36 | 60.4 | -1.9 | -11.5 |  |
| consensus_gap+money_moving | close | <1k bets | 29-30 | 49.2 | -4.8 | -4.0 |  |
| consensus_gap+pin_value | close | <1k bets | 17-23 | 42.5 | -6.3 | -0.5 |  |
| consensus_gap+sharp_gap | close | <1k bets | 28-31 | 47.5 | -5.8 | -5.9 |  |
| follow_move+pin_move | close | <1k bets | 79-72 | 52.3 | 2.6 | 11.7 |  |
| follow_move+rlm_quiet | close | <1k bets | 78-96 | 44.8 | 3.3 | 7.3 |  |
| money_level+money_moving | close | <1k bets | 141-104 | 57.6 | 3.2 | -3.3 |  |
| money_level+pin_value | close | <1k bets | 43-44 | 49.4 | -0.7 | -6.9 |  |
| money_level+sharp_gap | close | <1k bets | 148-105 | 58.5 | 3.9 | -2.9 |  |
| money_moving+pin_value | close | <1k bets | 42-32 | 56.8 | 8.1 | 18.4 |  |
| money_moving+sharp_gap | close | <1k bets | 220-206 | 51.6 | 3.1 | 3.6 |  |
| pin_move+rlm_quiet | close | <1k bets | 31-25 | 55.4 | 11.7 | 44.6 |  |
| pin_value+sharp_gap | close | <1k bets | 41-32 | 56.2 | 7.5 | 17.4 |  |
| follow_move+money_moving | close | <1k bets | 109-84 | 56.5 | 7.8 | 13.6 |  |
| follow_move+sharp_gap | close | <1k bets | 108-85 | 56.0 | 7.3 | 12.2 |  |
| money_level+pin_move | close | <1k bets | 57-50 | 53.3 | -0.2 | -3.1 |  |
| money_moving+rlm_quiet | close | <1k bets | 45-41 | 52.3 | 10.7 | 29.2 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 44-42 | 51.2 | 9.8 | 26.9 |  |
| follow_move+money_delta | close | <1k bets | 34-40 | 45.9 | 1.8 | 8.9 |  |
| follow_move+pin_rlm | close | <1k bets | 25-23 | 52.1 | 10.3 | 46.2 |  |
| follow_move+pin_value | close | <1k bets | 30-17 | 63.8 | 14.3 | 23.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 52-52 | 50.0 | 7.8 | 19.8 |  |
| money_delta+money_moving | close | <1k bets | 48-64 | 42.9 | 1.2 | 18.2 |  |
| money_delta+pin_move | close | <1k bets | 13-21 | 38.2 | -6.6 | 11.6 |  |
| money_delta+pin_rlm | close | <1k bets | 11-20 | 35.5 | -5.9 | 10.2 |  |
| money_delta+pin_value | close | <1k bets | 14-5 | 73.7 | 26.5 | 77.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 24-27 | 47.1 | 5.9 | 21.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 24-29 | 45.3 | 2.9 | 15.8 |  |
| money_delta+sharp_gap | close | <1k bets | 48-64 | 42.9 | 1.2 | 18.2 |  |
| money_moving+pin_move | close | <1k bets | 55-48 | 53.4 | 5.6 | 21.5 |  |
| money_moving+pin_rlm | close | <1k bets | 30-30 | 50.0 | 8.8 | 32.8 |  |
| money_moving+rlm_ratio | close | <1k bets | 52-50 | 51.0 | 8.5 | 22.2 |  |
| pin_move+pin_rlm | close | <1k bets | 28-22 | 56.0 | 12.3 | 48.3 |  |
| pin_move+pin_value | close | <1k bets | 39-34 | 53.4 | 3.4 | 2.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 24-19 | 55.8 | 11.9 | 54.8 |  |
| pin_move+sharp_gap | close | <1k bets | 55-47 | 53.9 | 6.1 | 22.7 |  |
| pin_rlm+pin_value | close | <1k bets | 9-4 | 69.2 | 23.0 | 37.6 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 21-13 | 61.8 | 22.6 | 83.8 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 25-23 | 52.1 | 10.3 | 46.2 |  |
| pin_rlm+sharp_gap | close | <1k bets | 30-30 | 50.0 | 8.8 | 32.8 |  |
| pin_value+rlm_quiet | close | <1k bets | 12-6 | 66.7 | 18.1 | 31.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 8-3 | 72.7 | 24.8 | 46.0 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 40-37 | 51.9 | 11.6 | 31.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 52-52 | 50.0 | 7.8 | 19.8 |  |
| consensus_gap+follow_move | close | <1k bets | 25-8 | 75.8 | 14.1 | 16.8 |  |
| consensus_gap+pin_move | close | <1k bets | 10-9 | 52.6 | -4.7 | -8.3 |  |
| follow_move+money_level | close | <1k bets | 114-61 | 65.1 | 7.0 | 3.9 |  |
| money_delta+money_level | close | <1k bets | 8-14 | 36.4 | -10.7 | -27.6 |  |
| money_level+pin_rlm | close | <1k bets | 5-8 | 38.5 | -9.3 | -27.2 |  |
| money_level+rlm_ratio | close | <1k bets | 10-11 | 47.6 | 1.0 | -8.0 |  |
| consensus_gap+money_delta | close | <1k bets | 7-6 | 53.8 | 12.2 | 91.0 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.1 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 3.1 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.2 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 138-164 | 45.7 | 1.6 | -0.6 |  |
| money_delta+sharp_gap | close | pin $1-2k | 137-162 | 45.8 | 1.8 | -0.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 472-532 | 47.0 | -1.0 | -5.4 |  |
| consensus_gap+follow_move | close | pin $1-2k | 58-36 | 61.7 | 6.8 | 6.6 |  |
| consensus_gap+money_level | close | pin $1-2k | 101-75 | 57.4 | -0.4 | -5.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 60-60 | 50.0 | -0.3 | 8.3 |  |
| consensus_gap+pin_move | close | pin $1-2k | 54-43 | 55.7 | 3.0 | 5.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 71-72 | 49.7 | 1.1 | 2.2 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 60-59 | 50.4 | 0.7 | 10.1 |  |
| follow_move+money_level | close | pin $1-2k | 248-202 | 55.1 | 1.3 | -2.9 |  |
| follow_move+money_moving | close | pin $1-2k | 261-269 | 49.2 | 1.3 | -1.3 |  |
| follow_move+pin_move | close | pin $1-2k | 313-311 | 50.2 | 0.6 | -0.8 |  |
| follow_move+pin_value | close | pin $1-2k | 116-100 | 53.7 | 3.7 | 1.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 261-273 | 48.9 | 1.1 | -1.8 |  |
| money_level+money_moving | close | pin $1-2k | 284-292 | 49.3 | -2.2 | -9.4 |  |
| money_level+pin_move | close | pin $1-2k | 215-200 | 51.8 | -0.7 | -5.2 |  |
| money_level+pin_value | close | pin $1-2k | 164-146 | 52.9 | 2.7 | -1.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 279-292 | 48.9 | -2.4 | -9.8 |  |
| money_moving+pin_move | close | pin $1-2k | 224-231 | 49.2 | 0.7 | 0.1 |  |
| money_moving+pin_value | close | pin $1-2k | 135-131 | 50.8 | 1.9 | 0.7 |  |
| pin_move+pin_value | close | pin $1-2k | 144-129 | 52.7 | 2.6 | 0.0 |  |
| pin_move+sharp_gap | close | pin $1-2k | 224-237 | 48.6 | 0.4 | -0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 137-132 | 50.9 | 2.1 | 0.9 |  |
| follow_move+money_delta | close | pin $1-2k | 101-115 | 46.8 | 1.7 | -4.0 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 159-202 | 44.0 | 0.3 | -4.0 |  |
| money_delta+pin_move | close | pin $1-2k | 87-82 | 51.5 | 5.5 | 6.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 56-78 | 41.8 | -1.0 | -10.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 107-122 | 46.7 | 1.8 | 4.2 |  |
| follow_move+pin_rlm | close | pin $1-2k | 93-104 | 47.2 | 3.4 | 7.4 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 130-145 | 47.3 | 3.7 | 3.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 105-109 | 49.1 | 4.4 | 9.2 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 97-96 | 50.3 | 5.1 | 12.6 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 62-77 | 44.6 | 1.9 | 9.0 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 93-104 | 47.2 | 3.4 | 7.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 107-130 | 45.1 | 2.0 | 0.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 80-103 | 43.7 | 1.3 | 2.7 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 99-121 | 45.0 | 1.8 | 2.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 130-145 | 47.3 | 3.7 | 3.6 |  |
| money_delta+money_level | close | pin $1-2k | 50-46 | 52.1 | 4.8 | 1.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 58-70 | 45.3 | 2.4 | -3.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 64-81 | 44.1 | 1.0 | -5.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 24-25 | 49.0 | 3.4 | -4.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 35-32 | 52.2 | 6.5 | 1.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 105-123 | 46.1 | 2.5 | 3.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 128-138 | 48.1 | 4.2 | 5.5 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 100-118 | 45.9 | 2.4 | 3.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-12 | 45.5 | 3.2 | -11.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 28-39 | 41.8 | -6.9 | -19.7 |  |
| money_delta+pin_value | close | pin $1-2k | 51-36 | 58.6 | 10.7 | 22.1 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-9 | 64.0 | 22.9 | 92.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.9 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 28-25 | 52.8 | 5.7 | 2.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-21 | 54.3 | 5.7 | 4.0 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-7 | 53.3 | 11.9 | 10.3 |  |
| follow_move+pin_move | close | pin $2k+ | 268-258 | 51.0 | 2.2 | 1.3 |  |
| consensus_gap+money_level | close | pin $2k+ | 132-70 | 65.3 | -0.3 | -0.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 127-189 | 40.2 | 3.2 | -0.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 94-125 | 42.9 | 5.1 | 4.0 |  |
| money_level+money_moving | close | pin $2k+ | 281-265 | 51.5 | -1.6 | -6.1 |  |
| money_level+sharp_gap | close | pin $2k+ | 275-269 | 50.6 | -2.4 | -7.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 402-504 | 44.4 | -1.5 | -8.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 59-52 | 53.2 | 5.3 | 6.5 |  |
| follow_move+money_level | close | pin $2k+ | 222-150 | 59.7 | -0.2 | -3.4 |  |
| follow_move+money_moving | close | pin $2k+ | 185-228 | 44.8 | -0.9 | -7.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 178-229 | 43.7 | -1.7 | -9.0 |  |
| money_level+pin_move | close | pin $2k+ | 169-129 | 56.7 | 0.2 | -2.0 |  |
| money_moving+pin_move | close | pin $2k+ | 172-203 | 45.9 | 0.3 | -4.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 168-206 | 44.9 | -0.6 | -6.0 |  |
| money_delta+money_level | close | pin $2k+ | 35-36 | 49.3 | 3.7 | -0.5 |  |
| money_delta+money_moving | close | pin $2k+ | 102-165 | 38.2 | 0.3 | -6.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 102-163 | 38.5 | 0.6 | -5.8 |  |
| consensus_gap+money_moving | close | pin $2k+ | 67-75 | 47.2 | -5.1 | -9.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 65-76 | 46.1 | -5.7 | -10.3 |  |
| money_level+pin_value | close | pin $2k+ | 76-85 | 47.2 | -3.4 | -12.3 |  |
| money_moving+pin_value | close | pin $2k+ | 82-103 | 44.3 | -3.0 | -9.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 82-106 | 43.6 | -4.0 | -11.3 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-21 | 32.3 | -5.3 | -33.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 21-17 | 55.3 | 10.4 | 6.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 75-141 | 34.7 | 0.4 | -12.7 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 75-144 | 34.2 | -0.3 | -13.9 |  |
| follow_move+money_delta | close | pin $2k+ | 60-93 | 39.2 | -0.2 | -10.0 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 73-124 | 37.1 | 1.5 | -8.3 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 35-68 | 34.0 | -1.5 | -13.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 73-123 | 37.2 | 1.8 | -7.8 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 73-124 | 37.1 | 1.5 | -8.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 24-26 | 48.0 | 3.4 | -6.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 65-35 | 65.0 | 3.8 | 5.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 60-44 | 57.7 | 2.2 | 4.1 |  |
| follow_move+pin_value | close | pin $2k+ | 53-45 | 54.1 | 4.9 | 12.4 |  |
| pin_move+pin_value | close | pin $2k+ | 81-87 | 48.2 | -1.2 | -9.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 63-95 | 39.9 | 5.2 | 0.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 63-95 | 39.9 | 5.2 | 0.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 14-17 | 45.2 | -1.0 | 19.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 59-107 | 35.5 | 2.0 | -7.5 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 58-107 | 35.2 | 1.3 | -8.5 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 35-66 | 34.7 | -0.7 | -12.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 45-90 | 33.3 | 1.8 | -7.2 |  |
| money_delta+pin_move | close | pin $2k+ | 56-87 | 39.2 | -1.7 | -9.1 |  |
| money_delta+pin_rlm | close | pin $2k+ | 35-79 | 30.7 | -3.2 | -18.9 |  |
| pin_move+pin_rlm | close | pin $2k+ | 68-100 | 40.5 | 4.4 | 0.1 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 62-83 | 42.8 | 5.9 | 3.7 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 43-76 | 36.1 | 4.4 | 0.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-21 | 41.7 | 3.3 | 0.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-11 | 42.1 | 2.9 | -9.7 |  |
| money_delta+pin_value | close | pin $2k+ | 30-41 | 42.3 | -2.3 | -2.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 16.0 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 11-11 | 50.0 | 5.7 | -2.0 |  |
| pin_rlm+pin_value | close | pin $2k+ | 15-20 | 42.9 | 0.7 | -16.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 20-11 | 64.5 | 15.0 | 22.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 22-24 | 47.8 | -2.5 | -10.1 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 23-24 | 48.9 | -0.2 | -6.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 35-30 | 53.8 | 4.1 | 1.9 |  |
| follow_move+money_level | close | pin limit <$1k | 87-84 | 50.9 | 0.3 | -4.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 107-92 | 53.8 | 4.0 | 6.6 |  |
| follow_move+pin_value | close | pin limit <$1k | 65-42 | 60.7 | 10.4 | 15.4 |  |
| money_level+money_moving | close | pin limit <$1k | 89-85 | 51.1 | 0.8 | -2.8 |  |
| money_level+pin_value | close | pin limit <$1k | 87-72 | 54.7 | 4.3 | 3.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 78-54 | 59.1 | 9.1 | 12.4 |  |
| follow_move+pin_move | close | pin limit <$1k | 97-94 | 50.8 | 0.9 | 0.9 |  |
| money_level+pin_move | close | pin limit <$1k | 76-75 | 50.3 | -0.0 | -4.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 188-159 | 54.2 | 4.4 | 5.7 |  |
| pin_move+pin_value | close | pin limit <$1k | 75-58 | 56.4 | 6.1 | 7.0 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 75-65 | 53.6 | 4.2 | 8.3 |  |
| money_moving+pin_move | close | pin limit <$1k | 91-74 | 55.2 | 5.4 | 9.8 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-6 | 66.7 | 17.9 | 27.6 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 21-18 | 53.8 | 4.3 | 2.2 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-3 | 66.7 | 19.3 | 28.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.8 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-4 | 63.6 | 15.8 | 22.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 24-26 | 48.0 | -1.2 | -8.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 38-32 | 54.3 | 4.9 | 4.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 38-28 | 57.6 | 8.6 | 21.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 65-49 | 57.0 | 7.7 | 15.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 111-93 | 54.4 | 4.5 | 7.3 |  |
| money_delta+money_moving | close | pin limit <$1k | 65-48 | 57.5 | 8.0 | 10.5 |  |
| money_delta+pin_move | close | pin limit <$1k | 32-26 | 55.2 | 5.8 | 5.9 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 23-19 | 54.8 | 5.7 | 5.4 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 26-14 | 65.0 | 15.9 | 25.4 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 32-27 | 54.2 | 5.0 | 4.5 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 64-48 | 57.1 | 7.7 | 9.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 48-34 | 58.5 | 9.4 | 21.3 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 50-34 | 59.5 | 10.4 | 23.1 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 62-47 | 56.9 | 7.6 | 15.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 49-35 | 58.3 | 9.2 | 20.7 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 40-32 | 55.6 | 6.5 | 16.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 39-31 | 55.7 | 6.7 | 17.3 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 88-74 | 54.3 | 4.6 | 8.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 24-16 | 60.0 | 11.5 | 33.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 38-28 | 57.6 | 8.6 | 21.4 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 49-35 | 58.3 | 9.2 | 20.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 45-31 | 59.2 | 10.2 | 23.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 51-36 | 58.6 | 9.5 | 21.0 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 65-49 | 57.0 | 7.7 | 15.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-11 | 73.8 | 24.0 | 40.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 26-10 | 72.2 | 22.5 | 38.1 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 22-11 | 66.7 | 17.0 | 27.2 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 80-58 | 58.0 | 8.0 | 10.2 |  |
| money_level+sharp_gap | close | pin limit <$1k | 89-83 | 51.7 | 1.3 | -2.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 19-10 | 65.5 | 15.9 | 25.2 |  |
| money_delta+money_level | close | pin limit <$1k | 10-17 | 37.0 | -12.7 | -29.0 |  |
| money_level+pin_rlm | close | pin limit <$1k | 10-9 | 52.6 | 2.9 | 0.5 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 15-15 | 50.0 | 0.2 | -4.4 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.1 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 48-66 | 42.1 | 4.8 | 15.0 | 0.31 |
| rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.9 | -45.8 | 1.11 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.0 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.1 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 22-30 | 42.3 | -9.2 | -18.9 | 0.12 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.4 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -19.8 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 13-20 | 39.4 | -10.1 | -24.5 | 0.3 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 6-6 | 50.0 | 12.3 | 19.5 | 2.36 |
| money_delta | early | first seen late | 2-1 | 66.7 | 31.7 | 173.3 | -0.53 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.8 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.2 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -28.5 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.8 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 818-751 | 52.1 | 2.3 | -0.9 | 0.04 |
| follow_move | early | first seen late | 38-32 | 54.3 | 4.0 | -6.5 | 0.45 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.4 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 41-34 | 54.7 | 5.3 | 5.5 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.0 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 25-27 | 48.1 | 10.5 | 60.2 | 0.24 |
| rlm_ratio | early | first seen late | 2-5 | 28.6 | -8.9 | -44.7 | 1.51 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.5 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 19.0 | 29.9 | 0.29 |
| money_level | early | <1k bets | 166-110 | 60.1 | 1.6 | -4.4 | -0.13 |
| money_level | early | first seen late | 15-8 | 65.2 | 11.5 | 21.8 | 0.17 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -5.8 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.0 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.2 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 135-114 | 54.2 | 4.2 | 8.4 | 0.07 |
| sharp_gap | early | first seen late | 10-13 | 43.5 | 2.9 | 0.8 | 0.14 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -16.7 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.8 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -8.9 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 97-78 | 55.4 | 6.5 | 18.7 | 0.42 |
| money_moving | early | first seen late | 15-5 | 75.0 | 27.4 | 51.0 | -0.07 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.1 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 36-44 | 45.0 | -5.1 | -15.0 | 0.18 |
| pin_value | early | first seen late | 5-8 | 38.5 | -11.2 | -27.9 | 0.08 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.1 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 30-27 | 52.6 | 2.6 | -0.3 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.3 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 415-389 | 51.6 | -1.1 | -7.5 | 0.49 |
| consensus_gap | early | first seen late | 24-26 | 48.0 | -6.5 | -21.4 | 0.02 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.4 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 5.9 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.2 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.2 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 12.9 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.7 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.8 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 41.3 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.1 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.7 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.1 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.6 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 29.9 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.8 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 47.8 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.0 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.0 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.2 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.2 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.0 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 71.5 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.0 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 71.5 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 72-30 | 70.6 | 11.6 | 10.8 | 0.12 |
| follow_move+sharp_gap | early | <1k bets | 65-47 | 58.0 | 9.6 | 27.9 | 0.24 |
| money_level+sharp_gap | early | <1k bets | 96-61 | 61.1 | 4.8 | -1.1 | -0.06 |
| follow_move+money_moving | early | <1k bets | 46-35 | 56.8 | 9.4 | 39.1 | 0.59 |
| money_level+money_moving | early | <1k bets | 54-32 | 62.8 | 8.0 | 9.4 | 0.41 |
| consensus_gap+money_level | early | <1k bets | 48-33 | 59.3 | -4.6 | -15.1 | -0.11 |
| follow_move+rlm_quiet | early | <1k bets | 48-66 | 42.1 | 4.8 | 15.0 | 0.31 |
| follow_move+rlm_ratio | early | <1k bets | 25-27 | 48.1 | 10.5 | 60.2 | 0.24 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-18 | 50.0 | 14.5 | 80.5 | -0.11 |
| rlm_quiet+sharp_gap | early | <1k bets | 21-24 | 46.7 | 9.7 | 57.5 | 0.1 |
| rlm_ratio+sharp_gap | early | <1k bets | 25-27 | 48.1 | 10.5 | 60.2 | 0.24 |
| consensus_gap+follow_move | early | <1k bets | 68-45 | 60.2 | 4.3 | 10.4 | 0.98 |
| money_moving+rlm_quiet | early | <1k bets | 18-20 | 47.4 | 8.1 | 61.9 | 0.62 |
| money_moving+rlm_ratio | early | <1k bets | 15-11 | 57.7 | 22.6 | 128.7 | 1.38 |
| money_moving+sharp_gap | early | <1k bets | 60-47 | 56.1 | 9.3 | 34.1 | 0.47 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.3 | 23.0 | 1.25 |
| consensus_gap+sharp_gap | early | <1k bets | 32-26 | 55.2 | -2.2 | -4.1 | -0.02 |
| money_level+rlm_ratio | early | <1k bets | 6-9 | 40.0 | -1.5 | 9.1 | 1.16 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-3 | 62.5 | 22.8 | 55.4 | 1.85 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.0 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 6-6 | 50.0 | 12.3 | 19.5 | 2.36 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.5 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.2 | 4.7 | 2.83 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.7 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-14 | 53.3 | 4.5 | 0.2 | 0.22 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.6 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 8-14 | 36.4 | -14.3 | -30.7 | 0.37 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.7 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.5 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.0 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.8 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.8 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.2 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.7 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-2 | 60.0 | 26.8 | 71.2 | 2.36 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.8 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.5 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.4 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.8 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.9 | -45.8 | 1.11 |
| money_level+money_moving | early | first seen late | 11-3 | 78.6 | 27.2 | 55.5 | 0.04 |
| money_level+sharp_gap | early | first seen late | 8-6 | 57.1 | 11.8 | 33.2 | 0.28 |
| money_moving+sharp_gap | early | first seen late | 8-5 | 61.5 | 21.7 | 49.2 | 0.01 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.4 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 2-2 | 50.0 | 0.2 | -7.1 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 5-7 | 41.7 | -2.5 | -28.1 | 0.97 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.2 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.0 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.9 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.2 | -7.1 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-3 | 0.0 | -35.8 | -100.0 | 2.3 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 2-1 | 66.7 | 17.4 | 2.7 | -0.5 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 2-2 | 50.0 | 11.2 | -7.1 | 0.27 |
| follow_move+money_level | early | first seen late | 9-5 | 64.3 | 8.5 | -2.7 | 0.84 |
| money_delta+money_moving | early | first seen late | 2-1 | 66.7 | 31.7 | 173.3 | -0.53 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 2-1 | 66.7 | 31.7 | 173.3 | -0.53 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| consensus_gap+follow_move | early | first seen late | 6-5 | 54.5 | -3.1 | -11.5 | 1.12 |
| consensus_gap+money_level | early | first seen late | 4-1 | 80.0 | 17.4 | 25.1 | -0.2 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 40.3 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 3-5 | 37.5 | -11.5 | -30.6 | 0.5 |
| follow_move+money_moving | early | first seen late | 6-3 | 66.7 | 14.8 | -3.7 | 1.02 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 18.0 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 2-1 | 66.7 | 17.1 | 23.9 | 0.0 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.2 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.2 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | first seen late | 2-5 | 28.6 | -8.9 | -44.7 | 1.51 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -1.1 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 2-5 | 28.6 | -8.9 | -44.7 | 1.51 |
| follow_move+money_delta | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 61.8 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 1-3 | 25.0 | -8.3 | -50.0 | 2.62 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-2 | 0.0 | -28.5 | -100.0 | 3.45 |
| money_moving+rlm_quiet | early | first seen late | 0-1 | 0.0 | -28.5 | -100.0 | 7.8 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.8 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.0 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -17.9 | -31.2 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 8-9 | 47.1 | -13.2 | -26.6 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.6 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -21.7 | -38.8 | 0.51 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.6 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.3 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -8.2 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -27.8 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.5 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.7 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.3 | -39.4 | -0.41 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 19.0 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 17.1 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -10.8 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.0 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.8 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.8 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-3 | 70.0 | 18.2 | 22.3 | 0.01 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.4 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-9 | 57.1 | 8.2 | 8.0 | 0.31 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.6 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.7 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.4 | 16.9 | 0.31 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.4 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.4 | 26.1 | 0.11 |
| pin_move+pin_value | early | pin limit <$1k | 7-10 | 41.2 | -10.1 | -21.1 | 0.48 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 29.9 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 35.0 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.0 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.7 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.5 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.5 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.6 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.1 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.4 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.9 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.0 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.1 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.5 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.6 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.5 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.5 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -28.5 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -28.5 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.7 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.8 | 90.9 | 0.0 |
